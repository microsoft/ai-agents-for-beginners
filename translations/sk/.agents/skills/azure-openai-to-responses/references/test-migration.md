# Migrácia testovacej infraštruktúry

Pri migrácii kódovej základne z Chat Completions na Responses API, **testy zlyhávajú predvídateľným spôsobom**. Táto príručka uvádza, čo treba opraviť.

---

## Mockovanie streamovaných odpovedí (Python pytest)

### Základné mockovacie triedy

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

### Smerovanie mockovacích odpovedí podľa obsahu správy

Skutočné aplikácie poskytujú rôzne odpovede podľa promptu. Smerujte podľa `input` (nie `messages`):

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

### Cesty monkeypatch

| Typ klienta | Cesta monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synchronizovaná) | `openai.resources.responses.Responses.create` |

> **Predtým** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Potom** (Responses): `openai.resources.responses.AsyncResponses.create`

### Úplný príklad fixture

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

## 1. Aktualizácia mockovacích fixture

Nahraďte `ChatCompletionChunk`-ové mocky vzorom `MockResponseEvent` / `AsyncResponseIterator` uvedeným vyššie. Kľúčové zmeny:

| Predtým (Mock Chat Completions) | Potom (Mock Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` v časti | `event.type == "response.completed"` |
| Špecifické pre Azure `prompt_filter_results` časť | Úplne odstrániť |
| Špecifické pre Azure `content_filter_results` na jednu možnosť | Úplne odstrániť |
| `kwargs.get("messages")` v mocku | `kwargs.get("input")` v mocku |

---

## 2. Aktualizácia snímok / referenčných súborov

Ak testovacia sada používa testovanie pomocou snímok (napr., `pytest-snapshot`, syrupy alebo ručne vytvorené snímky JSONL), zmení sa očakávaný tvar výstupu:

**Predtým** (Streamované JSONL Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Potom** (Streamované JSONL Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Nový tvar je výrazne jednoduchší — neobsahuje `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, ani `content_filter_results` polia. Aktualizujte alebo znova vygenerujte všetky súbory so snímkami.

> **Tip**: Spustite testy pomocou `--snapshot-update` (pytest-snapshot) alebo `--update-snapshots` (syrupy) po migrácii, aby sa snímky automaticky znova vygenerovali.

---

## 3. Aktualizácia testovacích kontrol

Časté problémy s kontrolami:

| Stará kontrola | Problém | Nová kontrola |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` nemá `_azure_ad_token_provider` atribút | `isinstance(client, AsyncOpenAI)` a `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Žiadne `api_version` na `OpenAI`/`AsyncOpenAI` | Úplne odstrániť |
| `isinstance(client, AsyncAzureOpenAI)` | Typ klienta sa zmenil | `isinstance(client, AsyncOpenAI)` |

---

## 4. Aktualizácia premenných prostredia v testovacích fixture

Testy často nastavujú premenné prostredia pomocou `monkeypatch.setenv`. Aktualizujte tieto premenné:

| Stará premenná prostredia | Nová premenná prostredia | Poznámky |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Štandardná konvencia Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Odstrániť | Žiadne `api_version` potrebné |
| `AZURE_OPENAI_API_VERSION` | Odstrániť | Žiadne `api_version` potrebné |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Ponechať (stále potrebné pre `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Ponechať (názov nasadenia pre `model` parameter) |

---

## 5. Vyhľadajte testovací kód, ktorý treba migrovať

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
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->