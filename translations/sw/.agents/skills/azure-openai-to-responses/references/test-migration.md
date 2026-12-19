# Uhamishaji wa Miundombinu ya Majaribio

Unapohamisha codebase kutoka Chat Completions hadi Responses API, **majaribio huvunjika kwa njia zinazotabirika**. Mwongozo huu unaeleza mambo ya kurekebisha.

---

## Kutengeneza mock za Majibu ya Utiririshaji (Python pytest)

### Madarasa ya msingi ya mock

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

### Kuelekeza majibu ya mock kulingana na maudhui ya ujumbe

Programu halisi hutoa majibu tofauti kulingana na prompt. Elekeza kulingana na `input` (si `messages`):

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

### Njia za monkeypatch

| Aina ya mteja | Njia ya monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (sync) | `openai.resources.responses.Responses.create` |

> **Kabla** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Baada** (Responses): `openai.resources.responses.AsyncResponses.create`

### Mfano kamili wa fixture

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

## 1. Sasisha fixtures za mock

Badilisha `ChatCompletionChunk`za mock zinazotegemea `MockResponseEvent` / `AsyncResponseIterator` muundo ulio hapo juu. Mabadiliko muhimu:

| Kabla (Mock ya Chat Completions) | Baada (Mock ya Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` katika chunk | `event.type == "response.completed"` |
| Mahususi kwa Azure `prompt_filter_results` chunk | Ondoa kabisa |
| Mahususi kwa Azure `content_filter_results` kwa kila choice | Ondoa kabisa |
| `kwargs.get("messages")` kwenye mock | `kwargs.get("input")` kwenye mock |

---

## 2. Sasisha snapshot / faili za golden

Ikiwa suite ya majaribio hutumia snapshot testing (kwa mfano, `pytest-snapshot`, syrupy, au snapshots za JSONL zilizotengenezwa kwa mkono), umbo la matokeo yanayotarajiwa hubadilika:

**Kabla** (JSONL ya utiririshaji ya Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Baada** (JSONL ya utiririshaji ya Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Umbo jipya ni rahisi zaidi kwa kiasi kikubwa — hakuna `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, au `content_filter_results` sehemu. Sasisha au zalisha upya faili zote za snapshot.

> **Kidokezo**: Endesha majaribio kwa kutumia `--snapshot-update` (pytest-snapshot) au `--update-snapshots` (syrupy) baada ya kuhamia ili kuzalisha upya kiotomatiki.

---

## 3. Sasisha madai ya majaribio

Mabadiliko yanayosababisha madai kuvunjika mara nyingi:

| Dai la zamani | Tatizo | Dai jipya |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` haina `_azure_ad_token_provider` sifa | `isinstance(client, AsyncOpenAI)` na `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Hakuna `api_version` kwenye `OpenAI`/`AsyncOpenAI` | Ondoa kabisa |
| `isinstance(client, AsyncAzureOpenAI)` | Aina ya mteja imebadilika | `isinstance(client, AsyncOpenAI)` |

---

## 4. Sasisha vigeu vya mazingira kwenye fixtures za majaribio

Mara nyingi majaribio huweka vigeu vya env kupitia `monkeypatch.setenv`. Sasisha hivi:

| Kigeu cha zamani cha env | Kigeu kipya cha env | Maelezo |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Mkataba wa kawaida wa Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | Ondoa | Hakuna `api_version` kinachohitajika |
| `AZURE_OPENAI_API_VERSION` | Ondoa | Hakuna `api_version` kinachohitajika |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Weka (bado kinahitajika kwa `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Weka (jina la deployment kwa `model` param) |

---

## 5. Tafuta code ya majaribio inayohitaji kuhamishwa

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
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->