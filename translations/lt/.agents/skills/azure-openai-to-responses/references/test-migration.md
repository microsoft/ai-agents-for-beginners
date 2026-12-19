# Testų infrastruktūros migravimas

Perkeliant kodo bazę iš Chat Completions į Responses API, **testai sugenda nuspėjamais būdais**. Šiame žinyne aptariama, ką reikia pataisyti.

---

## Srautinių atsakymų imitavimas (Python pytest)

### Pagrindinės imitavimo klasės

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

### Imituojamų atsakymų parinkimas pagal pranešimo turinį

Realios programos pateikia skirtingus atsakymus pagal užklausą. Parinkite pagal `input` (o ne `messages`):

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

### Monkeypatch keliai

| Kliento tipas | Monkeypatch kelias |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (sinchroninis) | `openai.resources.responses.Responses.create` |

> **Prieš** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Po** (Responses): `openai.resources.responses.AsyncResponses.create`

### Visas fixture pavyzdys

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

## 1. Atnaujinkite imitavimo fixture'us

Pakeiskite `ChatCompletionChunk`pagrįstas imitacijas į `MockResponseEvent` / `AsyncResponseIterator` aukščiau pateiktą šabloną. Pagrindiniai pakeitimai:

| Prieš (Chat Completions imitacija) | Po (Responses imitacija) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` fragmento dalyje | `event.type == "response.completed"` |
| Tik Azure skirta `prompt_filter_results` fragmento dalis | Pašalinkite visiškai |
| Tik Azure skirtą `content_filter_results` kiekvienam pasirinkimui | Pašalinkite visiškai |
| `kwargs.get("messages")` imitacijoje | `kwargs.get("input")` imitacijoje |

---

## 2. Atnaujinkite snapshot / etaloninius failus

Jei testų rinkinyje naudojamas snapshot testavimas (pvz., `pytest-snapshot`, syrupy arba rankiniu būdu sukurti JSONL snapshot failai), numatoma išvesties struktūra pasikeičia:

**Prieš** (Chat Completions srautinis JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Po** (Responses API srautinis JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Naujoji struktūra gerokai paprastesnė – joje nėra `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`arba `content_filter_results` laukų. Atnaujinkite arba iš naujo sugeneruokite visus snapshot failus.

> **Patarimas**: Paleiskite testus su `--snapshot-update` (pytest-snapshot) arba `--update-snapshots` (syrupy) po migravimo, kad failai būtų sugeneruoti iš naujo automatiškai.

---

## 3. Atnaujinkite testų patikras

Dažniausios patikrų problemos:

| Sena patikra | Problema | Nauja patikra |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` neturi `_azure_ad_token_provider` atributo | `isinstance(client, AsyncOpenAI)` ir `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | nėra `api_version` lauke `OpenAI`/`AsyncOpenAI` | Pašalinkite visiškai |
| `isinstance(client, AsyncAzureOpenAI)` | Pasikeitė kliento tipas | `isinstance(client, AsyncOpenAI)` |

---

## 4. Atnaujinkite testų fixture'uose naudojamus aplinkos kintamuosius

Testuose aplinkos kintamieji dažnai nustatomi per `monkeypatch.setenv`. Atnaujinkite šiuos:

| Senas aplinkos kintamasis | Naujas aplinkos kintamasis | Pastabos |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Standartinė Azure Identity SDK konvencija |
| `AZURE_OPENAI_VERSION` | Pašalinkite | Nereikia `api_version` reikalingo |
| `AZURE_OPENAI_API_VERSION` | Pašalinkite | Nereikia `api_version` reikalingo |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Palikite (vis dar reikalingas `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Palikite (diegimo pavadinimo `model` parametras) |

---

## 5. Ieškokite testų kode vietų, kurias reikia perkelti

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
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->