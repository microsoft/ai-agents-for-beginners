# テストインフラストラクチャの移行

コードベースを Chat Completions から Responses API に移行すると、 <strong>テストは予測可能な形で失敗します</strong>. 修正すべき点をこのリファレンスで説明します。

---

## ストリーミングレスポンスのモック (Python pytest)

### 基本となるモッククラス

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

### メッセージの内容に応じたモックレスポンスの振り分け

実際のアプリでは、プロンプトに応じて異なる回答を返します。次の方法で振り分けます。 `input` (ではなく `messages`):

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

### モンキーパッチのパス

| クライアントの種類 | モンキーパッチのパス |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (同期) | `openai.resources.responses.Responses.create` |

> <strong>変更前</strong> (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> <strong>変更後</strong> (Responses): `openai.resources.responses.AsyncResponses.create`

### フィクスチャの全体例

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

## 1. モックフィクスチャを更新する

置き換えます `ChatCompletionChunk`ベースのモックを上記の `MockResponseEvent` / `AsyncResponseIterator` パターンにします。主な変更点:

| 変更前 (Chat Completions のモック) | 変更後 (Responses のモック) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` チャンク内 | `event.type == "response.completed"` |
| Azure 固有の `prompt_filter_results` チャンク | 完全に削除 |
| Azure 固有の `content_filter_results` 選択肢ごと | 完全に削除 |
| `kwargs.get("messages")` モック内 | `kwargs.get("input")` モック内 |

---

## 2. スナップショット / ゴールデンファイルを更新する

テストスイートでスナップショットテストを使用している場合 (例: `pytest-snapshot`、syrupy、または独自形式の JSONL スナップショット)、期待される出力形式が変わります:

<strong>変更前</strong> (Chat Completions のストリーミング JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

<strong>変更後</strong> (Responses API のストリーミング JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

新しい形式は大幅にシンプルです。 `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`も `content_filter_results` フィールドもありません。すべてのスナップショットファイルを更新または再生成してください。

> <strong>ヒント</strong>: テストを実行する際は `--snapshot-update` (pytest-snapshot) または `--update-snapshots` (syrupy) を使うと、移行後に自動で再生成できます。

---

## 3. テストのアサーションを更新する

よくあるアサーションの破損:

| 古いアサーション | 問題 | 新しいアサーション |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` にはありません `_azure_ad_token_provider` 属性 | `isinstance(client, AsyncOpenAI)` および `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | なし `api_version` の `OpenAI`/`AsyncOpenAI` | 完全に削除 |
| `isinstance(client, AsyncAzureOpenAI)` | クライアントの種類が変更された | `isinstance(client, AsyncOpenAI)` |

---

## 4. テストフィクスチャの環境変数を更新する

テストでは多くの場合、環境変数を `monkeypatch.setenv`経由で設定します。次の項目を更新してください:

| 古い環境変数 | 新しい環境変数 | 備考 |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK の標準的な規約 |
| `AZURE_OPENAI_VERSION` | 削除 | 不要 `api_version` 不要 |
| `AZURE_OPENAI_API_VERSION` | 削除 | 不要 `api_version` 不要 |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | 維持 (に引き続き必要 `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | 維持 (のデプロイ名 `model` パラメーター) |

---

## 5. 移行が必要なテストコードを検索する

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
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->