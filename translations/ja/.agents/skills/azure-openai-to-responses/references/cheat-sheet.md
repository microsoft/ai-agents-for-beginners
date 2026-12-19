# Responses API移行チートシート (Python + Azure OpenAI)

> 以下のすべてのスニペットでは `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` および `client` はすでに初期化済みであることを前提とします (クライアントのセットアップを参照).

## 基本リクエスト
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## クライアントのセットアップ — EntraID (推奨)
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = OpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## クライアントのセットアップ — APIキー
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## 非同期クライアントのセットアップ — EntraID
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AsyncOpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## 明示的なテナントを指定した非同期クライアントのセットアップ — EntraID (マルチテナント)

Azure OpenAIリソースがデフォルトとは <strong>異なるテナント</strong> にある場合は、資格情報に `tenant_id` を明示的に渡します。これは、開発者のホームテナントとリソースのテナントが異なる開発環境や/テスト環境でよくあるケースです。

```python
import os
from azure.identity.aio import (
    AzureDeveloperCliCredential,
    ChainedTokenCredential,
    ManagedIdentityCredential,
    get_bearer_token_provider,
)
from openai import AsyncOpenAI

# ManagedIdentityCredential for production (Azure Container Apps, App Service, etc.)
managed_identity_cred = ManagedIdentityCredential(
    client_id=os.getenv("AZURE_CLIENT_ID")  # user-assigned managed identity
)
# AzureDeveloperCliCredential for local dev — explicit tenant_id is critical
azd_cred = AzureDeveloperCliCredential(
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    process_timeout=60,
)
# Chain: try managed identity first, fall back to azd CLI
azure_credential = ChainedTokenCredential(managed_identity_cred, azd_cred)

token_provider = get_bearer_token_provider(
    azure_credential, "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## 非同期クライアントの移行 — 移行前/移行後

移行前 (非推奨):
```python
from openai import AsyncAzureOpenAI

client = AsyncAzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_ad_token_provider=token_provider,
)

resp = await client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

移行後：
```python
from openai import AsyncOpenAI

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)

resp = await client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## 同期処理の全面的な移行 — 移行前/移行後

移行前 (従来の形式 — Azure OpenAI Chat Completions):
```python
from openai import AzureOpenAI
import os

client = AzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
)

resp = client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

移行後 (Responses API — Azure OpenAI v1エンドポイント):
```python
from openai import OpenAI
import os

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## ストリーミング (同期)
```python
stream = client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()  # newline at end
```

## ストリーミング (非同期)
```python
stream = await client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
async for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

## Webアプリのストリーミング — バックエンドからフロントエンドへの形式

SSEをストリーミングするWebアプリを移行し、/JSONLをフロントエンドに送る場合、 <strong>バックエンドのシリアライズ形式</strong> が変わります。フロントエンドに変更を加えずに済むよう、新しいバックエンドの出力は既存のアクセスパターンを維持する形に設計してください。

<strong>移行前</strong> — Chat Completionsのバックエンドでは通常、各チャンクの `choices[0]` dictをシリアライズしていました：
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
フロントエンドでの読み取り： `response.delta.content` (choiceオブジェクト内の深いパス).

<strong>移行後</strong> — Responses APIのバックエンドは、同じフロントエンドのアクセスパスを維持する最小限の形式を出力します：
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
フロントエンドは引き続き `response.delta.content` — <strong>フロントエンドの変更は不要</strong>.

> <strong>重要なポイント</strong>: Responses APIのストリーミング形式は (`event.type` + `event.delta`) Chat Completionsとは根本的に異なります (`chunk.choices[0].delta.content`)。ただし、バックエンドからフロントエンドへの契約は自由に定義できます。バックエンドの出力形式を、フロントエンドがすでに期待している形式に合わせてください。

## ストリーミングイベントの順序

の場合 `stream: true`、APIは次の順序でイベントを出力します：
1. `response.created` – responseオブジェクトの初期化
2. `response.in_progress` – 生成の開始
3. `response.output_item.added` – 出力アイテムの作成
4. `response.content_part.added` – コンテンツパートの開始
5. `response.output_text.delta` – テキストチャンク (（複数。各チャンクには `delta: string`)
6. `response.output_text.done` – テキスト生成の完了
7. `response.content_part.done` – コンテンツパートの完了
8. `response.output_item.done` – 出力アイテムの完了
9. `response.completed` – レスポンス全体の完了

基本的なテキストのストリーミングでは、処理するのは `response.output_text.delta` (テキストチャンク用の) と `response.completed` (完了用の).

## Webアプリでのストリーミングエラー処理

Webアプリでストリーミングする場合は、非同期イテレーションを `try/except` でラップし、エラーをJSONとして返すことで、フロントエンドで適切に表示できるようにします (（例：レート制限、一時的な障害）):

```python
@stream_with_context
async def response_stream():
    chat_coroutine = client.responses.create(
        model=deployment,
        input=all_messages,
        max_output_tokens=1000,
        stream=True,
        store=False,
    )
    try:
        async for event in await chat_coroutine:
            if event.type == "response.output_text.delta":
                yield json.dumps({"delta": {"content": event.delta}}) + "\n"
            elif event.type == "response.completed":
                yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
    except Exception as e:
        current_app.logger.error(e)
        yield json.dumps({"error": str(e)}) + "\n"
```

> <strong>これが重要な理由</strong>: Azure OpenAIはレート制限時に `429 Too Many Requests` を返します。これがないと、 `try/except`ストリーミングレスポンスは何も通知されずに終了します。これがあれば、フロントエンドは `{"error": "Too Many Requests"}` を受け取り、再試行を促すメッセージを表示できます。

## ストリーミングイベントの種類 (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## 会話形式
```python
# The Responses API supports conversation format via input array
response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are an Azure cloud architect."},
        {"role": "user", "content": "Design a scalable web application architecture."},
    ],
    max_output_tokens=1000,
)
print(response.output_text)
```

## コンテンツフィルターエラーの処理

エラーボディの構造がChat CompletionsからResponses APIへの移行で変わりました。

移行前 (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

移行後 (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

主な違い：
- `innererror` ラッパーが <strong>なくなりました</strong> — コンテンツフィルターの詳細は、 `error.body`.
- `content_filter_result` (単数形の) → `content_filters` (複数形の配列) に含まれ、 `content_filter_results` (複数形の) 各エントリ内にあります。
- の各エントリには `content_filters` が含まれます `blocked`, `source_type`、また `content_filter_results` カテゴリごとの詳細も含まれます (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses APIのコンテンツフィルターエラーボディ全体の形式：
```json
{
  "message": "The response was filtered...",
  "type": "invalid_request_error",
  "param": "prompt",
  "code": "content_filter",
  "content_filters": [
    {
      "blocked": true,
      "source_type": "prompt",
      "content_filter_results": {
        "jailbreak": { "detected": true, "filtered": true },
        "hate": { "filtered": false, "severity": "safe" },
        "sexual": { "filtered": false, "severity": "safe" },
        "violence": { "filtered": false, "severity": "safe" },
        "self_harm": { "filtered": false, "severity": "safe" }
      }
    }
  ]
}
```

## HTTPを直接使った移行 (requests/httpx)

SDKを使わず、アプリからAzure OpenAI REST APIを直接呼び出している場合：

移行前 (Chat Completions):
```python
endpoint = f"{azure_endpoint}/openai/deployments/{deployment}/chat/completions?api-version=2024-03-01-preview"
data = {
    "messages": [{"role": "user", "content": query}],
    "model": model_name,
    "temperature": 0,
}
response = requests.post(endpoint, headers=headers, json=data)
message = response.json()["choices"][0]["message"]["content"]
```

移行後 (Responses API):
```python
endpoint = f"{azure_endpoint}/openai/v1/responses"
data = {
    "model": deployment,
    "input": [{"role": "user", "content": query}],
    "temperature": 0,
    "max_output_tokens": 1000,
    "store": False,
}
response = requests.post(endpoint, headers=headers, json=data)
output_text = response.json()["output"][0]["content"][0]["text"]
```

> <strong>注</strong>: `output_text` はPython SDKの `Response` オブジェクトにある便利なプロパティです。RESTの生のJSONレスポンスにはトップレベルの `output_text` フィールドはありません — テキストは `output[0].content[0].text`.

## 複数ターンの会話
```python
# Build a conversation with Responses API
messages = [
    {"role": "system", "content": "You are a helpful coding assistant."},
    {"role": "user", "content": "Write a Python function to calculate factorial"},
]

response = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)

# Add assistant's response to conversation
messages.append({"role": "assistant", "content": response.output_text})

# Continue the conversation
messages.append({"role": "user", "content": "Now optimize it with memoization"})

response2 = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)
print(response2.output_text)
```

コンテンツ型の複数ターン会話 (明示的な `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### による複数ターン会話 `previous_response_id` (代替手段)

会話配列を自分で管理する代わりに、レスポンスを連鎖させることができます
を使ってサーバー側で `previous_response_id`。APIは各レスポンスを保存し、
以前のターンを自動的に先頭に追加します。

```python
# First turn
response = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Write a Python function to calculate factorial"}],
)
print(response.output_text)

# Subsequent turns — just pass the new user message + previous response ID
response2 = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Now optimize it with memoization"}],
    previous_response_id=response.id,
)
print(response2.output_text)
```

**どちらを使うべきか:**

| 方法 | 利点 | 欠点 |
|---|---|---|
| `input` 配列 (手動) | 履歴を完全に制御できる。履歴の一部を削除したり/要約したりできる。サーバー側の保存は不要 (`store=False`) | コードが増える。配列は自分で管理する |
| `previous_response_id` | コードが簡潔。自動的に連鎖する | が必要 `store=True` (デフォルト)。会話はサーバー側に保存される。ターン間で履歴を変更できない |

> **移行に関する注意:** Chat Completionsを使うアプリの多くはすでに独自のメッセージ配列を管理しているため、 `input` 配列への変換が最も直接的な1対1の移行方法です。 `previous_response_id` は、新しいコードや会話履歴を操作する必要がない場合に使用してください。

## Oシリーズの推論モデル (o1、o3-mini、o3、o4-mini)

Oシリーズのモデルには、Responses APIへの移行時に固有のパラメーター制約があります。

### Oシリーズのパラメーター対応表

| Chat Completions (Oシリーズ) | Responses API | 注意事項 |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | 大きな値を設定 (4096+) — 推論トークンは上限に含まれます |
| `reasoning_effort` | `reasoning.effort` | 存在する場合はそのままにする (低/中/高) |
| `temperature` | 削除するか、 `1` | に設定 `1` |
| `top_p` | 削除 | Oシリーズでは未対応 |
| `seed` | 削除 | Responses APIでは未対応 |

### Oシリーズ：移行前/移行後

移行前 (OシリーズでのChat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

移行後 (Responses API):
```python
resp = client.responses.create(
    model=deployment,
    input="Solve this step by step: 2x + 5 = 13",
    max_output_tokens=4096,
    reasoning={"effort": "medium"},
    store=False,
)
print(resp.output_text)
```

> <strong>注</strong>: Oシリーズのモデルは、テキストの差分を出力する前に、推論中の出力をバッファリングする場合があります。ストリーミングは引き続き動作しますが、最初の `response.output_text.delta` イベントが届くまでの時間は、GPTモデルより長くなることがあります。

## 推論トークンへのアクセス
```python
# Reasoning models use internal reasoning — you can see how many reasoning tokens were used
response = client.responses.create(
    model=deployment,
    input="Explain quantum computing in simple terms",
    max_output_tokens=1000,
)
print(response.output_text)
print(f"Status: {response.status}")
print(f"Reasoning tokens: {response.usage.output_tokens_details.reasoning_tokens}")
print(f"Output tokens: {response.usage.output_tokens}")
```

> <strong>重要</strong>: を使用してください `max_output_tokens=1000` (50～200ではなく) 推論モデルの内部推論プロセスを考慮してください。最終出力を生成する前に、モデルは内部で推論トークンを使用します。

## 構造化出力 — JSON Schema
```python
resp = client.responses.create(
    model=deployment,
    input="What is the capital of France?",
    max_output_tokens=500,
    text={
        "format": {
            "type": "json_schema",
            "name": "Output",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {"answer": {"type": "string"}},
                "required": ["answer"],
                "additionalProperties": False,
            },
        }
    },
    store=False,
)
import json
data = json.loads(resp.output_text)
print(data["answer"])
```

## ツールの使用

- 関数は `tools` を使い、 **Responses APIのフラット形式** — `name`, `description`で定義します。また、 `parameters` トップレベルに配置します (の下にネストするのではなく `function`).
- モデルがツールの呼び出しを要求したら、アプリで実行し、次のリクエストにツールの結果を `function_call_output` アイテムとして含めます `input`.
- スキーマは最小限に保ち、実行前に入力を検証してください。
- を使用する場合は `strict: true`、すべてのプロパティを `required` に列挙する必要があり、 `additionalProperties: false` は必須です。

> **⚠️ `pydantic_function_tool()` には互換性がありません**: この `openai.pydantic_function_tool()` ヘルパーは、古いChat Completionsのネスト形式を引き続き生成します (`{"type": "function", "function": {"name": ...}}`)。これを `responses.create()`と一緒に使用しないでください。ツールスキーマを手動で定義するか、出力をフラット化するラッパーを作成してください。

### ツール定義の形式

Responses APIでは <strong>フラットな</strong> ツール形式が使われます — `name`, `description`, `parameters` がトップレベルのキーです (の下にネストされるのではなく `function`).

**移行前 (Chat Completions — ネスト形式):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**移行後 (Responses API — フラット形式):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

全体の例：
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],
            "additionalProperties": False,
        },
    }
]

response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are a weather chatbot."},
        {"role": "user", "content": "What's the weather in Berkeley?"},
    ],
    tools=tools,
    tool_choice="auto",
    store=False,
)
```

を使った `strict: true` (スキーマの強制):
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],       # All properties MUST be listed
            "additionalProperties": False,   # Required for strict mode
        },
    }
]
```

### ツール呼び出しの往復処理 (実行して結果を返す)

モデルがツール呼び出しを要求したら、 `response.output` アイテムと `function_call_output` — <strong>ではなく</strong> Chat Completionsの `role: assistant` + `role: tool` パターンを使用します。

```python
import json

messages = [
    {"role": "system", "content": "You are a weather chatbot."},
    {"role": "user", "content": "Is it sunny in Berkeley?"},
]

response = client.responses.create(
    model=deployment, input=messages, tools=tools, store=False,
)

tool_calls = [item for item in response.output if item.type == "function_call"]
if tool_calls:
    # Add the model's function_call items to conversation
    messages.extend(response.output)

    # Execute each tool and add results
    for tc in tool_calls:
        result = execute_tool(tc.name, json.loads(tc.arguments))
        messages.append({
            "type": "function_call_output",
            "call_id": tc.call_id,
            "output": json.dumps(result),
        })

    # Get final response with tool results
    response = client.responses.create(
        model=deployment, input=messages, tools=tools, store=False,
    )
    print(response.output_text)
```

### Few-shotのツール呼び出し例

でツール呼び出しのFew-shot例を示す場合は、 `input`と `function_call` を使い、 `function_call_output` アイテムを使います。IDは次の値から始める必要があります： `fc_`.

```python
messages = [
    {"role": "system", "content": "You are a product search assistant."},
    {"role": "user", "content": "Find climbing gear for outdoors"},
    {
        "type": "function_call",
        "id": "fc_example1",
        "call_id": "call_example1",
        "name": "search_database",
        "arguments": '{"search_query": "climbing gear outdoor"}',
    },
    {
        "type": "function_call_output",
        "call_id": "call_example1",
        "output": "Results: ...",
    },
    {"role": "user", "content": "Now find shoes under $50"},
]
```

```python
# Built-in web search example
resp = client.responses.create(
    model=deployment,
    tools=[{"type": "web_search_preview"}],
    input="What was a positive news story from today?",
    store=False,
)
print(resp.output_text)
```

## 画像入力

画像コンテンツアイテムの型は `image_url` から `input_image`に変わり、URLはネストされたオブジェクトからフラットな文字列に変わります。

### 画像入力 — 移行前 (Chat Completions)
```python
resp = client.chat.completions.create(
    model=deployment,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/image.jpg"},
                },
            ],
        }
    ],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

### 画像入力 — 移行後 (Responses API、URL)
```python
resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": "https://example.com/image.jpg",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

### 画像入力 — 移行後 (Responses API、base64)
```python
import base64

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

base64_image = encode_image("path_to_your_image.jpg")

resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{base64_image}",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

> <strong>主な変更点</strong>: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (ネストされたオブジェクト) → `"image_url": "..."` (フラットな文字列 — HTTPS URLまたは `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) の移行

**まずMAFのバージョンを確認してください** — 移行方法は、MAF 1.0.0以降を使用しているか、1.0.0より前のベータ版を使用しているかによって異なります/RC版。

確認方法： `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0以降 (agent-framework-openai >= 1.0.0)

MAF 1.0.0以降では、 `OpenAIChatClient` **はすでにResponses APIを使用しています** — 移行は不要です。

コードベースで従来の `OpenAIChatCompletionClient` (を使用している場合（これは `chat.completions.create`)を使用します）、これを `OpenAIChatClient`:

移行前：
```python
from agent_framework.openai import OpenAIChatCompletionClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatCompletionClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

移行後：
```python
from agent_framework.openai import OpenAIChatClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

### MAF 1.0.0より前 (ベータ版/RCリリース)

1.0.0より前のMAFでは、 `OpenAIChatClient` はChat Completionsを使用していました。 `agent-framework-openai>=1.0.0` にアップグレードしてください。ここでは `OpenAIChatClient` がデフォルトでResponses APIを使用します。

> <strong>注</strong>: この `Agent`, `MCPStreamableHTTPTool`など、その他のMAF APIに変更はありません — 変更されるのはクライアントクラスのインポートとインスタンス化だけです。

## LangChain (`langchain-openai`) の移行

を追加 `use_responses_api=True` に `ChatOpenAI()`。また、メッセージのコンテンツへのアクセスを `.content` から `.text`.

移行前：
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].content)
```

移行後：
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
    use_responses_api=True,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].text)
```

> <strong>主な変更点</strong>: (1) `use_responses_api=True` コンストラクターで、 (2) `.content` → `.text` レスポンスメッセージ上で。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->