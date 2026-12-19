# ការផ្លាស់ប្តូរហេដ្ឋារចនាសម្ព័ន្ធតេស្ត

នៅពេលផ្លាស់ប្តូរមូលដ្ឋានកូដពី Chat Completions ទៅ Responses API, **តេស្តនឹងបរាជ័យតាមរបៀបដែលអាចព្យាករណ៍បាន**. ឯកសារយោងនេះរៀបរាប់អំពីអ្វីដែលត្រូវកែ។

---

## ការបង្កើត Mock សម្រាប់ការឆ្លើយតបជាស្ទ្រីម (Python pytest)

### ថ្នាក់ Mock ស្នូល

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

### កំណត់ផ្លូវចម្លើយ Mock តាមខ្លឹមសារសារ

កម្មវិធីពិតផ្តល់ចម្លើយខុសៗគ្នាតាម prompt។ កំណត់ផ្លូវតាម `input` (មិនមែន `messages`):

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

### ផ្លូវ Monkeypatch

| ប្រភេទ Client | ផ្លូវ Monkeypatch |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (សមកាលកម្ម) | `openai.resources.responses.Responses.create` |

> **មុន** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **ក្រោយ** (Responses): `openai.resources.responses.AsyncResponses.create`

### ឧទាហរណ៍ Fixture ពេញលេញ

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

## ១. ធ្វើបច្ចុប្បន្នភាព Fixture របស់ Mock

ជំនួស `ChatCompletionChunk`ដែលផ្អែកលើសម្រាប់ Mock ដោយប្រើ `MockResponseEvent` / `AsyncResponseIterator` តាមលំនាំខាងលើ។ ការផ្លាស់ប្តូរសំខាន់ៗ៖

| មុន (Mock របស់ Chat Completions) | ក្រោយ (Mock របស់ Responses) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` ក្នុង Chunk | `event.type == "response.completed"` |
| ជាក់លាក់សម្រាប់ Azure `prompt_filter_results` Chunk | លុបចេញទាំងស្រុង |
| ជាក់លាក់សម្រាប់ Azure `content_filter_results` ក្នុងមួយ Choice | លុបចេញទាំងស្រុង |
| `kwargs.get("messages")` ក្នុង Mock | `kwargs.get("input")` ក្នុង Mock |

---

## ២. ធ្វើបច្ចុប្បន្នភាព Snapshot / ឯកសារ Golden

ប្រសិនបើឈុតតេស្តប្រើការធ្វើតេស្ត Snapshot (ឧទាហរណ៍ `pytest-snapshot`សម្រាប់ syrupy ឬ Snapshot JSONL ដែលបង្កើតដោយខ្លួនឯង)នោះ រចនាសម្ព័ន្ធលទ្ធផលដែលរំពឹងទុកនឹងផ្លាស់ប្តូរ៖

**មុន** (JSONL ស្ទ្រីមរបស់ Chat Completions):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**ក្រោយ** (JSONL ស្ទ្រីមរបស់ Responses API):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

រចនាសម្ព័ន្ធថ្មីសាមញ្ញជាងមុនយ៉ាងខ្លាំង — គ្មាន `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`ឬ `content_filter_results` ទេ។ ធ្វើបច្ចុប្បន្នភាព ឬបង្កើតឯកសារ Snapshot ទាំងអស់ឡើងវិញ។

> **គន្លឹះ**: ដំណើរការតេស្តជាមួយ `--snapshot-update` (pytest-snapshot) ឬ `--update-snapshots` (syrupy) ក្រោយពេលផ្លាស់ប្តូរ ដើម្បីបង្កើតឡើងវិញដោយស្វ័យប្រវត្តិ។

---

## ៣. ធ្វើបច្ចុប្បន្នភាពការអះអាងក្នុងតេស្ត

បញ្ហាការអះអាងដែលជួបញឹកញាប់៖

| ការអះអាងចាស់ | បញ្ហា | ការអះអាងថ្មី |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` មិនមាន `_azure_ad_token_provider` គុណលក្ខណៈ | `isinstance(client, AsyncOpenAI)` និង `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | គ្មាន `api_version` លើ `OpenAI`/`AsyncOpenAI` | លុបចេញទាំងស្រុង |
| `isinstance(client, AsyncAzureOpenAI)` | ប្រភេទ Client បានផ្លាស់ប្តូរ | `isinstance(client, AsyncOpenAI)` |

---

## ៤. ធ្វើបច្ចុប្បន្នភាពអថេរបរិស្ថានក្នុង Fixture តេស្ត

តេស្តជាញឹកញាប់កំណត់អថេរ env តាមរយៈ `monkeypatch.setenv`។ ធ្វើបច្ចុប្បន្នភាពអថេរទាំងនេះ៖

| អថេរ env ចាស់ | អថេរ env ថ្មី | ចំណាំ |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | អនុសញ្ញាស្តង់ដាររបស់ Azure Identity SDK |
| `AZURE_OPENAI_VERSION` | លុបចេញ | គ្មាន `api_version` ចាំបាច់ |
| `AZURE_OPENAI_API_VERSION` | លុបចេញ | គ្មាន `api_version` ចាំបាច់ |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | រក្សាទុក (នៅតែចាំបាច់សម្រាប់ `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | រក្សាទុក (ឈ្មោះ Deployment សម្រាប់ `model` ប៉ារ៉ាម៉ែត្រ) |

---

## ៥. ស្វែងរកកូដតេស្តដែលត្រូវការផ្លាស់ប្តូរ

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
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->