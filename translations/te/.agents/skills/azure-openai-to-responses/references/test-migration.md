# పరీక్షా మౌలిక సదుపాయాల వలస

Chat Completions నుండి Responses APIకి కోడ్‌బేస్‌ను వలస చేస్తున్నప్పుడు, **పరీక్షలు ఊహించదగిన రీతుల్లో విఫలమవుతాయి**. ఏమి సరిచేయాలో ఈ సూచిక వివరిస్తుంది.

---

## స్ట్రీమింగ్ ప్రతిస్పందనలను మాక్ చేయడం (Python pytest)

### ప్రధాన మాక్ క్లాసులు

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

### సందేశంలోని కంటెంట్ ఆధారంగా మాక్ ప్రతిస్పందనలను రూట్ చేయడం

నిజమైన యాప్‌లు ప్రాంప్ట్ ఆధారంగా వేర్వేరు సమాధానాలు ఇస్తాయి. దీని ఆధారంగా రూట్ చేయండి `input` (కాదు `messages`):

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

### మంకీప్యాచ్ మార్గాలు

| క్లయింట్ రకం | మంకీప్యాచ్ మార్గం |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (సింక్) | `openai.resources.responses.Responses.create` |

> **ముందు** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **తర్వాత** (Responses): `openai.resources.responses.AsyncResponses.create`

### పూర్తి ఫిక్చర్ ఉదాహరణ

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

## 1. మాక్ ఫిక్చర్‌లను నవీకరించండి

మార్చండి `ChatCompletionChunk`ఆధారిత మాక్‌లను పై `MockResponseEvent` / `AsyncResponseIterator` నమూనాతో. ముఖ్యమైన మార్పులు:

| ముందు (Chat Completions మాక్) | తర్వాత (Responses మాక్) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` చంక్‌లో | `event.type == "response.completed"` |
| Azure-నిర్దిష్ట `prompt_filter_results` చంక్ | పూర్తిగా తొలగించండి |
| Azure-నిర్దిష్ట `content_filter_results` ప్రతి ఎంపికకు | పూర్తిగా తొలగించండి |
| `kwargs.get("messages")` మాక్‌లో | `kwargs.get("input")` మాక్‌లో |

---

## 2. స్నాప్‌షాట్ / గోల్డెన్ ఫైళ్లను నవీకరించండి

పరీక్షల సూట్ స్నాప్‌షాట్ టెస్టింగ్‌ను ఉపయోగిస్తే (ఉదా., `pytest-snapshot`, syrupy లేదా చేతితో రూపొందించిన JSONL స్నాప్‌షాట్‌లు), ఆశించిన అవుట్‌పుట్ రూపం మారుతుంది:

**ముందు** (Chat Completions స్ట్రీమింగ్ JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**తర్వాత** (Responses API స్ట్రీమింగ్ JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

కొత్త రూపం చాలా సరళంగా ఉంటుంది — ఇందులో `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`, లేదా `content_filter_results` ఫీల్డ్‌లు ఉండవు. అన్ని స్నాప్‌షాట్ ఫైళ్లను నవీకరించండి లేదా మళ్లీ రూపొందించండి.

> **చిట్కా**: దీనితో పరీక్షలను నడపండి `--snapshot-update` (pytest-snapshot) లేదా `--update-snapshots` (syrupy) వలస చేసిన తర్వాత స్వయంచాలకంగా మళ్లీ రూపొందించడానికి.

---

## 3. పరీక్ష అసర్షన్‌లను నవీకరించండి

సాధారణ అసర్షన్ వైఫల్యాలు:

| పాత అసర్షన్ | సమస్య | కొత్త అసర్షన్ |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` లేదు `_azure_ad_token_provider` అట్రిబ్యూట్ | `isinstance(client, AsyncOpenAI)` మరియు `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | ఏదీ లేదు `api_version` పై `OpenAI`/`AsyncOpenAI` | పూర్తిగా తొలగించండి |
| `isinstance(client, AsyncAzureOpenAI)` | క్లయింట్ రకం మారింది | `isinstance(client, AsyncOpenAI)` |

---

## 4. పరీక్ష ఫిక్చర్‌లలో పర్యావరణ వేరియబుల్స్‌ను నవీకరించండి

పరీక్షలు తరచుగా env vars‌ను సెట్ చేయడానికి `monkeypatch.setenv`. వీటిని నవీకరించండి:

| పాత env var | కొత్త env var | గమనికలు |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | ప్రామాణిక Azure Identity SDK సంప్రదాయం |
| `AZURE_OPENAI_VERSION` | తొలగించండి | అవసరం లేదు `api_version` అవసరం |
| `AZURE_OPENAI_API_VERSION` | తొలగించండి | అవసరం లేదు `api_version` అవసరం |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | ఉంచండి (దీనికి ఇంకా అవసరం `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | ఉంచండి (దీని deployment name కోసం `model` పరామితి) |

---

## 5. వలస అవసరమైన పరీక్ష కోడ్ కోసం వెతకండి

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
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->