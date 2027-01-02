# Test Altyapısının Taşınması

Bir kod tabanını Chat Completions'tan Responses API'ye taşırken, **testler öngörülebilir şekillerde bozulur**. Bu başvuru belgesi nelerin düzeltilmesi gerektiğini ele alır.

---

## Akış Yanıtlarını Mocklama (Python pytest)

### Temel mock sınıfları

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

### Mock yanıtlarını mesaj içeriğine göre yönlendirme

Gerçek uygulamalar isteme bağlı olarak farklı yanıtlar verir. Şuna göre yönlendirin: `input` (değil `messages`):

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

### Monkeypatch yolları

| İstemci türü | Monkeypatch yolu |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (eşzamanlı) | `openai.resources.responses.Responses.create` |

> **Önce** (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> **Sonra** (Responses): `openai.resources.responses.AsyncResponses.create`

### Eksiksiz fikstür örneği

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

## 1. Mock fikstürlerini güncelleyin

Yerine koyun `ChatCompletionChunk`tabanlı mock'ları yukarıdaki `MockResponseEvent` / `AsyncResponseIterator` örüntüsüyle. Temel değişiklikler:

| Önce (Chat Completions mock'u) | Sonra (Responses mock'u) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` parçada | `event.type == "response.completed"` |
| Azure'a özgü `prompt_filter_results` parça | Tamamen kaldırın |
| Azure'a özgü `content_filter_results` seçim başına | Tamamen kaldırın |
| `kwargs.get("messages")` mock'ta | `kwargs.get("input")` mock'ta |

---

## 2. Snapshot / golden dosyalarını güncelleyin

Test paketi snapshot testi kullanıyorsa (ör. `pytest-snapshot`, syrupy veya elle hazırlanmış JSONL snapshot'ları), beklenen çıktı biçimi değişir:

**Önce** (Chat Completions akış JSONL'i):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

**Sonra** (Responses API akış JSONL'i):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

Yeni biçim çok daha yalındır — artık şunlar yoktur: `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`veya `content_filter_results` alanları. Tüm snapshot dosyalarını güncelleyin ya da yeniden oluşturun.

> **İpucu**: Testleri şununla çalıştırın: `--snapshot-update` (pytest-snapshot) veya `--update-snapshots` (syrupy) taşıma sonrasında otomatik olarak yeniden oluşturmak için.

---

## 3. Test doğrulamalarını güncelleyin

Yaygın doğrulama bozulmaları:

| Eski doğrulama | Sorun | Yeni doğrulama |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` şunlara sahip değil `_azure_ad_token_provider` öznitelik | `isinstance(client, AsyncOpenAI)` ve `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | Yok `api_version` üzerinde `OpenAI`/`AsyncOpenAI` | Tamamen kaldırın |
| `isinstance(client, AsyncAzureOpenAI)` | İstemci türü değişti | `isinstance(client, AsyncOpenAI)` |

---

## 4. Test fikstürlerindeki ortam değişkenlerini güncelleyin

Testler genellikle ortam değişkenlerini şununla ayarlar: `monkeypatch.setenv`. Bunları güncelleyin:

| Eski ortam değişkeni | Yeni ortam değişkeni | Notlar |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Standart Azure Identity SDK kuralı |
| `AZURE_OPENAI_VERSION` | Kaldırın | Yok `api_version` gerekli |
| `AZURE_OPENAI_API_VERSION` | Kaldırın | Yok `api_version` gerekli |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | Tutun (için hâlâ gerekli `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | Tutun (için dağıtım adı `model` parametresi) |

---

## Taşınması gereken test kodlarını arayın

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
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->