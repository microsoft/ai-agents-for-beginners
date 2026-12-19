# Migrarea infrastructurii de testare

La migrarea unei baze de cod de la Chat Completions la Responses API, **testele se defectează în mod previzibil**. Această referință prezintă ce trebuie corectat.

---

## Simularea răspunsurilor în flux (pytest pentru Python)

### Clasele de bază pentru simulări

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

### Direcționarea răspunsurilor simulate în funcție de conținutul mesajului

Aplicațiile reale oferă răspunsuri diferite în funcție de prompt. Direcționează în funcție de `input` (nu `messages`):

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

### Căile pentru monkeypatch

| Tipul de client | Calea pentru monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (sincron) | `openai.resources.responses.Responses.create` |

> **Înainte** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **După** (Responses): `openai.resources.responses.AsyncResponses.create`

### Exemplu complet de fixture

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

## 1. Actualizează fixture-urile simulate

Înlocuiește simulările `ChatCompletionChunk`-based cu modelul `MockResponseEvent` / `AsyncResponseIterator` de mai sus. Schimbări esențiale:

| Înainte (Simulare Chat Completions) | După (Simulare Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` în fragmentul | `event.type == "response.completed"` |
| Specifice Azure `prompt_filter_results` fragment | Elimină complet |
| Specifice Azure `content_filter_results` per alegere | Elimină complet |
| `kwargs.get("messages")` în simulare | `kwargs.get("input")` în simulare |

---

## 2. Actualizează fișierele / de referință

Dacă suita de teste folosește testarea cu snapshot-uri (de exemplu, `pytest-snapshot`, syrupy sau snapshot-uri JSONL create manual), forma rezultatului așteptat se schimbă:

**Înainte** (JSONL pentru fluxul Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**După** (JSONL pentru fluxul Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Noua structură este mult mai simplă — fără `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, sau `content_filter_results` câmpuri. Actualizează sau regenerează toate fișierele snapshot.

> **Sfat**: Rulează testele cu `--snapshot-update` (pytest-snapshot) sau `--update-snapshots` (syrupy) după migrare pentru a le regenera automat.

---

## 3. Actualizează verificările testelor

Probleme frecvente cu verificările:

| Verificarea veche | Problemă | Verificarea nouă |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` nu are `_azure_ad_token_provider` atributul | `isinstance(client, AsyncOpenAI)` și `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Fără `api_version` pentru `OpenAI`/`AsyncOpenAI` | Elimină complet |
| `isinstance(client, AsyncAzureOpenAI)` | Tipul clientului s-a schimbat | `isinstance(client, AsyncOpenAI)` |

---

## 4. Actualizează variabilele de mediu din fixture-urile de testare

Testele setează adesea variabilele de mediu prin `monkeypatch.setenv`. Actualizează-le:

| Variabilă de mediu veche | Variabilă de mediu nouă | Note |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Convenția standard a SDK-ului Azure Identity |
| `AZURE_OPENAI_VERSION` | Elimină | Nu este `api_version` necesar |
| `AZURE_OPENAI_API_VERSION` | Elimină | Nu este `api_version` necesar |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Păstrează (este încă necesar pentru `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Păstrează (numele implementării pentru parametrul `model` param) |

---

## 5. Caută codul de testare care trebuie migrat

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
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->