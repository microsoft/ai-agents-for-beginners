# စမ်းသပ်မှုအခြေခံအဆောက်အအုံ ပြောင်းရွှေ့ခြင်း

Codebase တစ်ခုကို Chat Completions မှ Responses API သို့ ပြောင်းရွှေ့သည့်အခါ၊ **စမ်းသပ်မှုများသည် ကြိုတင်ခန့်မှန်းနိုင်သည့် ပုံစံများအတိုင်း ပျက်သွားတတ်သည်**. ဤကိုးကားချက်တွင် ပြင်ဆင်ရမည့်အရာများကို ဖော်ပြထားသည်။

---

## Streaming Responses များကို Mock လုပ်ခြင်း (Python pytest)

### အဓိက mock class များ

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

### မက်ဆေ့ချ်အကြောင်းအရာအလိုက် mock response များကို လမ်းကြောင်းခွဲခြင်း

လက်တွေ့အက်ပ်များသည် prompt အလိုက် မတူညီသောအဖြေများကို ပေးသည်။ အကြောင်းအရာအလိုက် လမ်းကြောင်းခွဲပါ `input` (မဟုတ်ဘဲ `messages`):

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

### Monkeypatch လမ်းကြောင်းများ

| Client အမျိုးအစား | Monkeypatch လမ်းကြောင်း |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (synchronous) | `openai.resources.responses.Responses.create` |

> **အရင်** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **ပြီးနောက်** (Responses): `openai.resources.responses.AsyncResponses.create`

### Fixture အပြည့်အစုံ ဥပမာ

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

## ၁။ Mock fixture များကို အပ်ဒိတ်လုပ်ပါ

အစားထိုးပါ `ChatCompletionChunk`ကို အခြေခံထားသော mock များကို အထက်ပါ `MockResponseEvent` / `AsyncResponseIterator` ပုံစံဖြင့် အစားထိုးပါ။ အဓိကပြောင်းလဲမှုများမှာ-

| အရင် (Chat Completions mock) | ပြီးနောက် (Responses mock) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` chunk ထဲတွင် | `event.type == "response.completed"` |
| Azure သီးသန့် `prompt_filter_results` chunk | လုံးဝဖယ်ရှားပါ |
| Azure သီးသန့် `content_filter_results` choice တစ်ခုစီအတွက် | လုံးဝဖယ်ရှားပါ |
| `kwargs.get("messages")` mock ထဲတွင် | `kwargs.get("input")` mock ထဲတွင် |

---

## ၂။ Snapshot / golden ဖိုင်များကို အပ်ဒိတ်လုပ်ပါ

စမ်းသပ်မှုစုတွင် snapshot testing ကို အသုံးပြုထားပါက (ဥပမာ၊ `pytest-snapshot`, syrupy သို့မဟုတ် ကိုယ်တိုင်ရေးထားသော JSONL snapshot များ)မျှော်မှန်းထားသည့် output ပုံစံ ပြောင်းလဲသွားမည်ဖြစ်သည်-

**အရင်** (Chat Completions streaming JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**ပြီးနောက်** (Responses API streaming JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

ပုံစံအသစ်သည် သိသိသာသာ ပိုရိုးရှင်းသည် — `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`သို့မဟုတ် `content_filter_results` field များ မပါဝင်တော့ပါ။ Snapshot ဖိုင်အားလုံးကို အပ်ဒိတ်လုပ်ပါ သို့မဟုတ် အသစ်ပြန်ထုတ်ပါ။

> **အကြံပြုချက်**: စမ်းသပ်မှုများကို `--snapshot-update` (pytest-snapshot) သို့မဟုတ် `--update-snapshots` (syrupy) ဖြင့် လုပ်ဆောင်ပြီး အလိုအလျောက် ပြန်ထုတ်ပါ။

---

## ၃။ စမ်းသပ်မှု assertion များကို အပ်ဒိတ်လုပ်ပါ

မကြာခဏ ကြုံရသော assertion ပျက်ယွင်းမှုများ-

| အဟောင်း assertion | ပြဿနာ | အသစ် assertion |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` တွင် မရှိတော့ပါ `_azure_ad_token_provider` attribute | `isinstance(client, AsyncOpenAI)` နှင့် `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | မရှိပါ `api_version` တွင် `OpenAI`/`AsyncOpenAI` | လုံးဝဖယ်ရှားပါ |
| `isinstance(client, AsyncAzureOpenAI)` | Client အမျိုးအစား ပြောင်းလဲသွားသည် | `isinstance(client, AsyncOpenAI)` |

---

## ၄။ စမ်းသပ်မှု fixture များရှိ environment variable များကို အပ်ဒိတ်လုပ်ပါ

စမ်းသပ်မှုများတွင် env var များကို အောက်ပါအတိုင်း သတ်မှတ်လေ့ရှိသည် `monkeypatch.setenv`။ ဤအရာများကို အပ်ဒိတ်လုပ်ပါ-

| အဟောင်း env var | အသစ် env var | မှတ်ချက်များ |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | ပုံမှန် Azure Identity SDK သဘောတူညီချက် |
| `AZURE_OPENAI_VERSION` | ဖယ်ရှားပါ | မရှိပါ `api_version` လိုအပ်သည် |
| `AZURE_OPENAI_API_VERSION` | ဖယ်ရှားပါ | မရှိပါ `api_version` လိုအပ်သည် |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | ဆက်ထားပါ (အတွက် လိုအပ်နေဆဲဖြစ်သည် `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | ဆက်ထားပါ (အတွက် deployment name `model` param) |

---

## ပြောင်းရွှေ့ရန်လိုအပ်သည့် စမ်းသပ်မှုကုဒ်များကို ရှာဖွေပါ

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
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->