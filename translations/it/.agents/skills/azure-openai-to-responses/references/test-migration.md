# Migrazione dell'infrastruttura di test

Quando si migra una codebase da Chat Completions all'API Responses, **i test si rompono in modi prevedibili**. Questa guida spiega cosa correggere.

---

## Simulare le risposte in streaming (pytest per Python)

### Classi mock principali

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

### Instradare le risposte mock in base al contenuto del messaggio

Le app reali forniscono risposte diverse in base al prompt. Instrada in base a `input` (non `messages`):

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

### Percorsi di monkeypatch

| Tipo di client | Percorso di monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (sincrono) | `openai.resources.responses.Responses.create` |

> **Prima** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Dopo** (Responses): `openai.resources.responses.AsyncResponses.create`

### Esempio completo di fixture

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

## 1. Aggiornare le fixture mock

Sostituisci `ChatCompletionChunk`-basati con il `MockResponseEvent` / `AsyncResponseIterator` modello descritto sopra. Modifiche principali:

| Prima (Mock di Chat Completions) | Dopo (Mock di Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` nel chunk | `event.type == "response.completed"` |
| specifico di Azure `prompt_filter_results` chunk | Rimuovi completamente |
| specifico di Azure `content_filter_results` per scelta | Rimuovi completamente |
| `kwargs.get("messages")` nel mock | `kwargs.get("input")` nel mock |

---

## 2. Aggiornare i file snapshot / di riferimento

Se la suite di test utilizza test basati su snapshot (ad es., `pytest-snapshot`, syrupy o snapshot JSONL creati manualmente), cambia la struttura dell'output previsto:

**Prima** (JSONL in streaming di Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Dopo** (JSONL in streaming dell'API Responses):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

La nuova struttura è molto più semplice: non ci sono `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, né `content_filter_results` campi. Aggiorna o rigenera tutti i file snapshot.

> **Suggerimento**: Esegui i test con `--snapshot-update` (pytest-snapshot) oppure `--update-snapshots` (syrupy) dopo la migrazione per rigenerarli automaticamente.

---

## 3. Aggiornare le asserzioni dei test

Problemi comuni con le asserzioni:

| Asserzione precedente | Problema | Nuova asserzione |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` non ha alcun `_azure_ad_token_provider` attributo | `isinstance(client, AsyncOpenAI)` e `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Nessun `api_version` su `OpenAI`/`AsyncOpenAI` | Rimuovi completamente |
| `isinstance(client, AsyncAzureOpenAI)` | Il tipo di client è cambiato | `isinstance(client, AsyncOpenAI)` |

---

## 4. Aggiornare le variabili d'ambiente nelle fixture di test

I test spesso impostano le variabili d'ambiente tramite `monkeypatch.setenv`. Aggiorna queste:

| Vecchia variabile d'ambiente | Nuova variabile d'ambiente | Note |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Convenzione standard di Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Rimuovi | Non `api_version` necessario |
| `AZURE_OPENAI_API_VERSION` | Rimuovi | Non `api_version` necessario |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Mantieni (ancora necessario per `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Mantieni (nome della distribuzione per `model` parametro) |

---

## 5. Cerca il codice di test da migrare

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
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->