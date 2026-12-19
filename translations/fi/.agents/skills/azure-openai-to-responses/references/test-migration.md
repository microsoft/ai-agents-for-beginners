# Testi-infrastruktuurin siirto

Kun siirrät koodikantaa Chat Completionsista Responses APIin, **testit rikkoutuvat ennakoitavilla tavoilla**. Tämä viite kattaa korjattavat asiat.

---

## Suoratoistovastausten mockaus (Python pytest)

### Keskeiset mock-luokat

```python
class MockResponseEvent:
    """Simulates a Responses API streaming event."""
    def __init__(self, event_type: str, delta: str | None = None):
        self.type = event_type
        self.delta = delta

class AsyncResponseIterator:
    """Async iterator that yields Responses API streaming events from a string answer."""
    def __init__(self, answer: str):
        self.event_index = 0
        self.events = []
        for i, word in enumerate(answer.split(" ")):
            # Preserve whitespace: prepend space to all words except the first
            if i > 0:
                word = " " + word
            self.events.append(MockResponseEvent("response.output_text.delta", delta=word))
        self.events.append(MockResponseEvent("response.completed"))

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.event_index < len(self.events):
            event = self.events[self.event_index]
            self.event_index += 1
            return event
        raise StopAsyncIteration
```

### Mock-vastausten reitittäminen viestin sisällön mukaan

Todelliset sovellukset antavat eri vastauksia kehotteen perusteella. Reititä `input` (ei `messages`):

```python
async def mock_acreate(*args, **kwargs):
    # Responses API uses 'input' not 'messages'
    last_message = kwargs.get("input", [])[-1]["content"]
    if last_message == "What is the capital of France?":
        return AsyncResponseIterator("The capital of France is Paris.")
    elif last_message == "What is the capital of Germany?":
        return AsyncResponseIterator("The capital of Germany is Berlin.")
    else:
        raise ValueError(f"Unexpected message: {last_message}")
```

### Monkeypatch-polut

| Asiakastyyppi | Monkeypatch-polku |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synkroninen) | `openai.resources.responses.Responses.create` |

> **Ennen** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Jälkeen** (Responses): `openai.resources.responses.AsyncResponses.create`

### Täydellinen fixture-esimerkki

```python
@pytest.fixture
def mock_openai_responses(monkeypatch):
    # ... MockResponseEvent and AsyncResponseIterator classes here ...

    async def mock_acreate(*args, **kwargs):
        last_message = kwargs.get("input", [])[-1]["content"]
        if last_message == "What is the capital of France?":
            return AsyncResponseIterator("The capital of France is Paris.")
        else:
            raise ValueError(f"Unexpected message: {last_message}")

    monkeypatch.setattr("openai.resources.responses.AsyncResponses.create", mock_acreate)
```

---

## 1. Päivitä mock-fixturet

Korvaa `ChatCompletionChunk`-pohjaiset mockit yllä kuvatulla `MockResponseEvent` / `AsyncResponseIterator` mallilla. Keskeiset muutokset:

| Ennen (Chat Completions -mock) | Jälkeen (Responses-mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` osassa | `event.type == "response.completed"` |
| Azure-kohtainen `prompt_filter_results` osan | Poista kokonaan |
| Azure-kohtainen `content_filter_results` valintaa kohti | Poista kokonaan |
| `kwargs.get("messages")` mockissa | `kwargs.get("input")` mockissa |

---

## 2. Päivitä snapshot- / golden-tiedostot

Jos testipaketti käyttää snapshot-testausta (esim., `pytest-snapshot`- tai itse tehtyjä JSONL-snapshotteja), odotetun tulosteen rakenne muuttuu:

**Ennen** (Chat Completions -suoratoiston JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Jälkeen** (Responses API -suoratoiston JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Uusi rakenne on huomattavasti yksinkertaisempi — ei `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, eikä `content_filter_results` -kenttiä. Päivitä tai luo uudelleen kaikki snapshot-tiedostot.

> **Vinkki**: Suorita testit komennolla `--snapshot-update` (pytest-snapshot) tai `--update-snapshots` (syrupy) migraation jälkeen, jotta ne luodaan uudelleen automaattisesti.

---

## 3. Päivitä testiväitteet

Yleisiä väitteiden rikkoutumisia:

| Vanha väite | Ongelma | Uusi väite |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` ei ole `_azure_ad_token_provider` ominaisuutta | `isinstance(client, AsyncOpenAI)` ja `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Ei `api_version` kohteessa `OpenAI`/`AsyncOpenAI` | Poista kokonaan |
| `isinstance(client, AsyncAzureOpenAI)` | Asiakastyyppi muuttui | `isinstance(client, AsyncOpenAI)` |

---

## 4. Päivitä testi-fixturejen ympäristömuuttujat

Testit asettavat usein ympäristömuuttujia komennolla `monkeypatch.setenv`. Päivitä nämä:

| Vanha ympäristömuuttuja | Uusi ympäristömuuttuja | Huomautukset |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK:n tavanomainen käytäntö |
| `AZURE_OPENAI_VERSION` | Poista | Ei `api_version` tarvita |
| `AZURE_OPENAI_API_VERSION` | Poista | Ei `api_version` tarvita |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Säilytä (tarvitaan edelleen kohteelle `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Säilytä (käyttöönoton nimi `model` parametrille) |

---

## 5. Etsi testikoodista migraatiota vaativat kohdat

```bash
# Test-specific legacy patterns
rg "ChatCompletionChunk" tests/
rg "AsyncCompletions\.create" tests/
rg "chat\.completions" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results" tests/
rg "content_filter_results" tests/
rg "AZURE_OPENAI_VERSION|AZURE_OPENAI_API_VERSION" tests/
rg "AZURE_OPENAI_CLIENT_ID" tests/
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->