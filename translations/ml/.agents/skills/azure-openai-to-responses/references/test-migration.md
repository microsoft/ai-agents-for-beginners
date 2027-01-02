# ടെസ്റ്റ് ഇൻഫ്രാസ്ട്രക്ചർ മൈഗ്രേഷൻ

ഒരു കോഡ്ബേസ് Chat Completions-ൽ നിന്ന് Responses API-യിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുമ്പോൾ, **ടെസ്റ്റുകൾ മുൻകൂട്ടി കണക്കാക്കാവുന്ന രീതിയിൽ പരാജയപ്പെടും**. എന്തൊക്കെയാണ് പരിഹരിക്കേണ്ടതെന്ന് ഈ റഫറൻസ് വിശദീകരിക്കുന്നു.

---

## സ്ട്രീമിംഗ് പ്രതികരണങ്ങൾ മോക് ചെയ്യൽ (Python pytest)

### പ്രധാന മോക് ക്ലാസുകൾ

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

### സന്ദേശത്തിന്റെ ഉള്ളടക്കമനുസരിച്ച് മോക് പ്രതികരണങ്ങൾ റൂട്ട് ചെയ്യൽ

യഥാർത്ഥ ആപ്പുകൾ പ്രോംപ്റ്റിനെ ആശ്രയിച്ച് വ്യത്യസ്ത ഉത്തരങ്ങൾ നൽകുന്നു. റൂട്ട് ചെയ്യേണ്ടത് `input` (അല്ല `messages`):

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

### മങ്കിപാച്ച് പാതകൾ

| ക്ലയന്റ് തരം | മങ്കിപാച്ച് പാത |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (സിങ്ക്) | `openai.resources.responses.Responses.create` |

> **മുമ്പ്** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **ശേഷം** (Responses): `openai.resources.responses.AsyncResponses.create`

### പൂർണ്ണ ഫിക്‌ചർ ഉദാഹരണം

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

## 1. മോക് ഫിക്‌ചറുകൾ അപ്‌ഡേറ്റ് ചെയ്യുക

ഇവയ്ക്ക് പകരം `ChatCompletionChunk`അടിസ്ഥാനമാക്കിയുള്ള മോക്‌സുകൾക്ക് മുകളിലെ `MockResponseEvent` / `AsyncResponseIterator` മാതൃക ഉപയോഗിക്കുക. പ്രധാന മാറ്റങ്ങൾ:

| മുമ്പ് (Chat Completions മോക്) | ശേഷം (Responses മോക്) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` ചങ്കിൽ | `event.type == "response.completed"` |
| Azure-നിർദ്ദിഷ്ട `prompt_filter_results` ചങ്ക് | പൂർണ്ണമായും നീക്കം ചെയ്യുക |
| Azure-നിർദ്ദിഷ്ട `content_filter_results` ഓരോ ചോയ്സിനും | പൂർണ്ണമായും നീക്കം ചെയ്യുക |
| `kwargs.get("messages")` മോകിൽ | `kwargs.get("input")` മോകിൽ |

---

## 2. സ്നാപ്ഷോട്ട് / ഗോൾഡൻ ഫയലുകൾ അപ്‌ഡേറ്റ് ചെയ്യുക

ടെസ്റ്റ് സ്യൂട്ട് സ്നാപ്ഷോട്ട് ടെസ്റ്റിങ് ഉപയോഗിക്കുന്നുവെങ്കിൽ (ഉദാ., `pytest-snapshot`, syrupy, അല്ലെങ്കിൽ കൈകൊണ്ട് തയ്യാറാക്കിയ JSONL സ്നാപ്ഷോട്ടുകൾ), പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ടിന്റെ ഘടന മാറും:

**മുമ്പ്** (Chat Completions സ്ട്രീമിങ് JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**ശേഷം** (Responses API സ്ട്രീമിങ് JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

പുതിയ ഘടന വളരെ ലളിതമാണ് — ഇതൊന്നുമില്ല `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, അല്ലെങ്കിൽ `content_filter_results` ഫീൽഡുകൾ. എല്ലാ സ്നാപ്ഷോട്ട് ഫയലുകളും അപ്‌ഡേറ്റ് ചെയ്യുകയോ വീണ്ടും സൃഷ്ടിക്കുകയോ ചെയ്യുക.

> **നുറുങ്ങ്**: ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക `--snapshot-update` (pytest-snapshot) അല്ലെങ്കിൽ `--update-snapshots` (syrupy) മൈഗ്രേറ്റ് ചെയ്തശേഷം സ്വയമേവ വീണ്ടും സൃഷ്ടിക്കാൻ.

---

## 3. ടെസ്റ്റ് അസർഷനുകൾ അപ്‌ഡേറ്റ് ചെയ്യുക

സാധാരണയായി തകരുന്ന അസർഷനുകൾ:

| പഴയ അസർഷൻ | പ്രശ്നം | പുതിയ അസർഷൻ |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` ഇതിന് ഇല്ല `_azure_ad_token_provider` ആട്രിബ്യൂട്ട് | `isinstance(client, AsyncOpenAI)` കൂടാതെ `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | ഇല്ല `api_version` ഇതിൽ `OpenAI`/`AsyncOpenAI` | പൂർണ്ണമായും നീക്കം ചെയ്യുക |
| `isinstance(client, AsyncAzureOpenAI)` | ക്ലയന്റ് തരം മാറി | `isinstance(client, AsyncOpenAI)` |

---

## 4. ടെസ്റ്റ് ഫിക്‌ചറുകളിലെ പരിസ്ഥിതി വേരിയബിളുകൾ അപ്‌ഡേറ്റ് ചെയ്യുക

ടെസ്റ്റുകൾ പലപ്പോഴും പരിസ്ഥിതി വേരിയബിളുകൾ സജ്ജമാക്കുന്നത് `monkeypatch.setenv`ഉപയോഗിച്ചാണ്. ഇവ അപ്‌ഡേറ്റ് ചെയ്യുക:

| പഴയ പരിസ്ഥിതി വേരിയബിൾ | പുതിയ പരിസ്ഥിതി വേരിയബിൾ | കുറിപ്പുകൾ |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK-യുടെ സാധാരണ കൺവെൻഷൻ |
| `AZURE_OPENAI_VERSION` | നീക്കം ചെയ്യുക | ഇല്ല `api_version` ആവശ്യമില്ല |
| `AZURE_OPENAI_API_VERSION` | നീക്കം ചെയ്യുക | ഇല്ല `api_version` ആവശ്യമില്ല |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | നിലനിർത്തുക (ഇപ്പോഴും ആവശ്യമാണ് `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | നിലനിർത്തുക (ഇതിനുള്ള ഡിപ്ലോയ്‌മെന്റ് പേര് `model` പാരാം) |

---

## 5. മൈഗ്രേഷൻ ആവശ്യമായ ടെസ്റ്റ് കോഡ് തിരയുക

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
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->