---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions から Responses API への Python アプリの移行

> **権威あるガイダンス — 必ず厳守してください**
>
> このスキルは、Azure OpenAI Chat Completions を使用する Python コードベースを
> 統合 Responses API に移行します。以下の指示に正確に従ってください。
> パラメーターの対応関係を独自に判断したり、API の形を創作したりしないでください。

---

## 発動条件

ユーザーが次のことを希望した場合に、このスキルを有効にします:
- Python アプリを Azure OpenAI Chat Completions から Responses API に移行する
- Azure OpenAI に対する Python OpenAI SDK の使用方法を最新の API 形式に更新する
- Azure で Responses が必要となる GPT-5 以降のモデル向けに Python コードを準備する
- から切り替える `AzureOpenAI`/`AsyncAzureOpenAI` 標準の `OpenAI`/`AsyncOpenAI` クライアントに v1 エンドポイントを使用する
- に関連する非推奨警告を修正する `AzureOpenAI` コンストラクターまたは `api_version`

---

## ⚠️ モデルの互換性 — まず確認

> **移行前に、Azure OpenAI のデプロイが Responses API に対応していることを確認してください.**

### 1. デプロイをスモークテストする (最速)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> <strong>注意</strong>: `max_output_tokens` には Azure OpenAI で **最低 16 の値が必要です** 。16 未満の値を指定すると 400 エラーが返されます。スモークテストでは 50 以上を使用してください。

404 が返された場合、そのデプロイのモデルはまだ Responses に対応していません — 下記のリファレンスを確認するか、対応モデルで再デプロイしてください。

### 2. リージョンで利用可能なモデルを確認する (推奨)

組み込みのモデル互換性ツールを実行して、特定のリージョンで Responses API に対応するモデルを確認します:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Azure ARM にリアルタイムで問い合わせ、互換性マトリックス（Responses、構造化出力、ツールなどに対応するモデル）を表示します。 `--filter gpt-5.1,gpt-5.2` で結果を絞り込むか、 `--json` スクリプトで使用します。

### 3. モデルの完全な対応状況リファレンス

- <strong>ライブクエリ</strong>: `python migrate.py models` (上記を参照 — リージョン固有で常に最新)
- <strong>提供状況を確認</strong>: [モデルの概要表とリージョン別の提供状況](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- <strong>クイックスタートとガイダンス</strong>: **https://aka.ms/openai/start**

### ⚠️ 古いモデルの制限

> <strong>警告</strong>: 古いモデル (より前のモデルは `gpt-4.1`) Responses API のすべての機能に完全には対応していない場合があります。
>
> 古いモデルに関する既知の制限:
> - **`reasoning` パラメーター**: 多くの非推論モデルではサポートされていません。移行するのは、 `reasoning` 元のコードにすでに含まれていた場合に限ってください。
> - **`seed` パラメーター**: Responses API では一切サポートされていません — すべてのリクエストから削除してください。
> - **による構造化出力 `text.format`**: 古いモデルでは `strict: true` JSON スキーマが確実に適用されない場合があります。
> - <strong>ツールのオーケストレーション</strong>: GPT-5 以降は、内部推論の一部としてツール呼び出しをオーケストレーションします。Responses を使う古いモデルも動作しますが、この深い統合はありません。
> - **Temperature の制約**: に移行する場合、temperature は省略するか、 `gpt-5`に設定する必要があります `1`。古いモデルにはこの制約はありません。

### O シリーズの推論モデル (o1、o3-mini、o3、o4-mini)

O シリーズのモデルには固有のパラメーター制約があります。O シリーズのモデルを対象とするアプリを移行する場合:

- **`temperature`**: である必要があります `1` (または省略してください)。O シリーズのモデルは他の値を受け付けません。
- **`max_completion_tokens` → `max_output_tokens`**: Azure 固有の `max_completion_tokens` を使用するアプリは、 `max_output_tokens`に切り替える必要があります。高い値を設定してください (4096+) 。推論トークンも上限に算入されるためです。
- **`reasoning_effort`**: アプリが `reasoning_effort` (low/medium/high)を使用している場合は、そのままにしてください — Responses API は O シリーズモデルでこのパラメーターに対応しています。
- <strong>ストリーミングの動作</strong>: O シリーズのモデルでは、推論が完了するまで出力がバッファリングされ、その後にテキストの差分イベントが出力される場合があります。ストリーミング自体は機能しますが、最初の `response.output_text.delta` は GPT モデルの場合より遅れて届くことがあります。
- **`top_p`**: O シリーズではサポートされていません — 指定されている場合は削除してください。
- <strong>ツールの使用</strong>: O シリーズのモデルは Responses API 経由で GPT モデルと同様にツールをサポートしますが、ツール呼び出しのオーケストレーション品質はモデルによって異なります。

**対応 — モデルに関する事前アドバイス**: スキャン段階で、アプリが対象とするモデルを確認します (デプロイ名、環境変数、設定)。モデルが `gpt-4.1` (（gpt-4.1 以降ではない）)より古い場合は、事前にユーザーへ伝えてください:
- 現在のモデルでも、基本的なテキスト、チャット、ストリーミング、ツールに関する移行は機能します。
- 新しいモデル (`gpt-5.1`, `gpt-5.2`) では、より優れたツールオーケストレーション、構造化出力の適用、推論、リージョンをまたいだ利用が可能です。
- 準備ができた段階でデプロイのアップグレードを検討してください — 移行を妨げるものではありません。

モデルのバージョンを理由に移行を止めたり拒否したりしないでください。このアドバイスは参考情報です。

### GitHub Models は Responses API に対応していません

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) は Responses API に対応していません.**

コードベースに GitHub Models のコードパスがある場合は (を探し、 `base_url` を参照しているものを `models.github.ai` または `models.inference.ai.azure.com`), **移行中に完全に削除してください。** Responses API には Azure OpenAI、OpenAI、または互換性のあるローカルエンドポイントが必要です (（Responses に対応する Ollama など）).

スキャン中の対応:
- GitHub Models のコードパスがあれば、削除対象として指摘してください。

---

## フレームワークの移行

多くのアプリは OpenAI の上位レイヤーとしてフレームワークを使用しています。これらを移行する場合、基盤となる OpenAI 呼び出しだけでなく、フレームワーク独自の API も変更されます。

### Microsoft Agent Framework (MAF)

**まず MAF のバージョンを確認してください** — 移行方法は MAF 1.0.0 以降か、1.0.0 より前のベータ版かによって異なります/または RC 版

#### MAF 1.0.0 以降 (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **はすでに Responses API を使用しています** — 移行は不要です。コードベースで従来の `OpenAIChatCompletionClient` (（Chat Completions を使用） `chat.completions.create`)を使用している場合は、これに置き換えてください `OpenAIChatClient`.

| 移行前 | 移行後 |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

バージョンを確認するには: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 より前 (のベータ版/または RC リリース)

では、1.0.0 より前の MAF で `OpenAIChatClient` は Chat Completions を使用していました。次にアップグレードしてください: `agent-framework-openai>=1.0.0` このバージョンでは `OpenAIChatClient` がデフォルトで Responses API を使用します。

他に変更は不要です — `Agent` とツールの API はそのままです。

### LangChain (`langchain-openai`)

を追加 `use_responses_api=True` に `ChatOpenAI()`。また、レスポンスへのアクセス方法を次のように更新します: `.content` から `.text`.

| 移行前 | 移行後 |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

完全な移行前後の/コード例は、 [cheat-sheet.md](./references/cheat-sheet.md).

---

## フロントエンドの移行ガイダンス

> **Responses API はサーバー側の仕様です.** Python バックエンドを移行してください。バックエンドが単なるパススルーでない限り、フロントエンドの HTTP 契約は変更しないでください。単なるパススルーの場合は、変換レイヤーをなくすため Responses のリクエスト形式を採用することを検討してください。フロントエンドがクライアント側のキーで OpenAI を直接呼び出している場合は、まずその呼び出しをバックエンドに移してください。

### `@microsoft/ai-chat-protocol` 非推奨

この `@microsoft/ai-chat-protocol` npm パッケージは非推奨のため、次のものに置き換えてください: [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)。フロントエンドで見つかった場合:

1. CDN の script タグを置き換える:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
を削除する `AIChatProtocolClient` のインスタンス化 (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. を置き換える `client.getStreamedCompletion(messages)` を使った直接の `fetch()` バックエンドのストリーミングエンドポイントへの呼び出しにする。
4. を置き換える `for await (const response of result)` を使って `for await (const chunk of readNDJSONStream(response.body))`.
5. プロパティへのアクセスを次のように更新する: `response.delta.content` / `response.error` から `chunk.delta.content` / `chunk.error`.

---

## 目標

- Azure OpenAI に対して Chat Completions または従来の Completions を使用している Python の呼び出し箇所をすべて列挙する。
- Python コードベースの移行計画と実施順序を提案する。
- Responses API に切り替えるため、安全で最小限の編集を適用する。
- Responses の出力スキーマを利用するよう呼び出し側を更新する。後方互換性ラッパーは作成しない。
- テストと/lint を実行し、移行によって生じた軽微な問題を修正する。
- 小さくレビューしやすい変更セットを準備し、差分を含む最終サマリーを提示する (コミットしない).

---

## ガードレール

- git ワークスペース内のファイルのみを変更してください。外部には絶対に書き込まないでください。
- 後方互換性のためのシムは残さず、新しい API 形式にコードを移行してください。
- 削除済みコードの残骸となる/移行コメントやバックアップファイルを残さないでください。
- 以前ストリーミングを使用していた場合は、その動作を維持してください。それ以外の場合は非ストリーミングを使用してください。
- 承認モードの場合、コマンドやネットワーク呼び出しを実行する前に承認を求めてください。
- を実行しないでください `git add`/`git commit`/`git push`。ワーキングツリーの編集のみを行ってください。

---

## ステップ 0: Azure OpenAI クライアントの移行 (前提条件)

コードベースで `AzureOpenAI` または `AsyncAzureOpenAI` コンストラクターを使用している場合は、まず標準の `OpenAI` / `AsyncOpenAI` コンストラクターに移行してください。Azure 固有のコンストラクターは非推奨です `openai>=1.108.1`.

### v1 API パスを使う理由

新しい `/openai/v1` エンドポイントでは、標準の `OpenAI()` クライアントを使用し、 `AzureOpenAI()`は不要で、 `api_version` OpenAI と Azure OpenAI の両方で同じように動作します。同じクライアントコードを将来もそのまま使えます — バージョン管理は不要です。

### 主な変更点

| 移行前 | 移行後 |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | 完全に削除 |

### クリーンアップのチェックリスト

- 削除する `api_version` クライアントの構築時に指定する引数。
- 削除する `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` からの環境変数、およびアプリ設定と Bicep `.env`インフラファイル内の環境変数。/名前を変更する
- を次のように変更する `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` 、アプリ設定、Bicep `.env`インフラ、テストフィクスチャ内で/へ変更する (（Azure Identity SDK の標準規約）).
- 次を確認する `openai>=1.108.1` において、 `requirements.txt` または `pyproject.toml`.

### 環境変数の移行

| 以前の環境変数 | 対応 | 備考 |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | <strong>削除</strong> | v1 エンドポイントでは `api_version` は不要 |
| `AZURE_OPENAI_API_VERSION` | <strong>削除</strong> | 上記と同じ |
| `AZURE_OPENAI_CLIENT_ID` | <strong>名前を変更</strong> → `AZURE_CLIENT_ID` | （Azure Identity SDK の標準規約） `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | <strong>維持</strong> | の構築に引き続き必要 `base_url` を構築する際 |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | <strong>維持</strong> | として使用 `model` のパラメーターとして `responses.create` |
| `AZURE_OPENAI_API_KEY` | <strong>維持</strong> | として使用 `api_key` キー認証用の |

クライアント設定のコード例は、 (同期、非同期、Entra ID、API キー、マルチテナント)を参照してください: [cheat-sheet.md](./references/cheat-sheet.md).

---

## ステップ 1: 従来の呼び出し箇所を検出

を実行します [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) スクリプトを実行して、移行が必要なすべての呼び出し箇所を見つけます:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

または、次の検索を手動で実行してください — 該当するものはすべて移行対象です:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### 判定のヒント (検出と書き換え)

- **Chat Completions クライアント**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure クライアントのコンストラクター**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- <strong>ツール</strong>: 関数呼び出しツール定義をネスト形式から (`{"type": "function", "function": {"name": ...}}`) Responses のフラット形式に変換する (`{"type": "function", "name": ...}`)。 `tool_choice`を使い、ツールの結果は `{"type": "function_call_output", "call_id": ..., "output": ...}` 項目として返す (ではなく `{"role": "tool", ...}`).
- <strong>ツール呼び出しの往復処理</strong>: モデルが関数呼び出しを返したら、 `response.output` 項目を会話に追加し (手動の `{"role": "assistant", "tool_calls": [...]}` 辞書)その後、 `function_call_output` 各結果の項目を追加します。
- **Few-shotのツール例**: 会話にハードコードされたツール呼び出しの例が含まれている場合は、次の形式に変換します。 `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` 項目。IDは次の値で始める必要があります。 `fc_`.
- **`pydantic_function_tool()`**: このヘルパーは引き続き古いネスト形式を生成するため、 <strong>互換性がありません</strong> との `responses.create()`手動のツール定義またはフラット化するラッパーに置き換えてください。
- <strong>複数ターン</strong>: アプリ内で会話履歴を保持し、以前のターンを次の `input` 項目経由で渡します。
- <strong>書式設定</strong>: Chatのトップレベルの `response_format` を `text.format` Responsesでは次の形式に置き換えます。標準的な形： `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- <strong>コンテンツ項目</strong>: Chatの `content[].type: "text"` をResponsesの `content[].type: "input_text"` ユーザー/とシステムのターンで置き換えます。
- <strong>画像コンテンツ項目</strong>: Chatの `content[].type: "image_url"` をResponsesの `content[].type: "input_image"`に置き換えます。 `image_url` フィールドはネストされたオブジェクトから `{"url": "..."}` フラットな文字列に変わります。置き換え前後の例はチートシートを参照してください。/置き換え後の例。
- <strong>推論の強度</strong>: **移行するのは `reasoning` 元のコードですでに使用されている場合に限ります。**.
- <strong>コンテンツフィルターエラーの処理</strong>: エラー本文の構造が変わりました。Chat Completionsでは `error.body["innererror"]["content_filter_result"]` (単数形)でしたが、Responses APIでは `error.body["content_filters"][0]["content_filter_results"]` (配列内の複数形)となります。これにアクセスするコードは `innererror` を発生させます `KeyError`。新しいパスを使うように書き換えてください。
- **生のHTTP呼び出し**: アプリがAzure OpenAI REST APIを直接呼び出す場合、 (経由で `requests`, `httpx`など) を使用している箇所を `/openai/deployments/{name}/chat/completions?api-version=...`に書き換えます。 `/openai/v1/responses`リクエスト本文の変更点： `messages` → `input`を追加し、 `max_output_tokens` と `store: false`を削除します。 `api-version` クエリパラメーター。レスポンス本文の変更点： `choices[0].message.content` → `output[0].content[0].text` (注： `output_text` はSDKの利便性を高めるプロパティで、生のREST JSONには存在しません).

---

## ステップ2：移行を適用する

### 移行に関する注意事項 (Chat Completions → Responses)

- <strong>移行する理由</strong>: Responsesはテキスト、ツール、ストリーミングの統合APIです。Chat Completionsはレガシーです。GPT-5で最高のパフォーマンスを得るにはResponsesが必須です。
- **HTTP**: Azureのエンドポイントを `/openai/deployments/{name}/chat/completions` から `/openai/v1/responses`.
- <strong>フィールド</strong>: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` はそのままです。
- <strong>書式設定</strong>: `response_format` → `text.format` 適切なオブジェクトを使用します。
- <strong>コンテンツ項目</strong>: Chatの `content[].type: "text"` をResponsesの `content[].type: "input_text"` システム/ユーザーのターンで置き換えます。
- <strong>画像コンテンツ項目</strong>: Chatの `content[].type: "image_url"` をResponsesの `content[].type: "input_image"`に置き換えます。 `image_url` フィールドを `{"image_url": {"url": "..."}}` から `{"image_url": "..."}` (HTTPS URLまたは `data:image/...;base64,...` データURIのプレーンな文字列にフラット化します。).

### パラメーター対応表

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (項目の配列) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (オブジェクト) |
| `temperature` | `temperature` (変更なし) |
| `stop` | `stop` (変更なし) |
| `frequency_penalty` | `frequency_penalty` (変更なし) |
| `presence_penalty` | `presence_penalty` (変更なし) |
| `tools` / 関数呼び出し | `tools` (変更なし) |
| `seed` | <strong>削除</strong> (サポート対象外) |
| `store` | `store` (に設定 `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (フラットな文字列) |

置き換え前後のコード例の完全版は、/を参照してください。 [cheat-sheet.md](./references/cheat-sheet.md).

テスト基盤の移行については、 (モック、スナップショット、アサーション)を参照してください： [test-migration.md](./references/test-migration.md).

エラーや注意点のトラブルシューティングについては、 [troubleshooting.md](./references/troubleshooting.md).

---

## データ保持と状態管理

- をすべてのResponsesリクエストに設定します。 `store: false` 。
- 以前のメッセージIDやサーバー保存のコンテキストに依存しないでください。状態はクライアント側で管理し、メタデータを最小限に抑えます。

---

## 受け入れ基準

### コードレベルのゲート (すべて合格すること)

- [ ] 移行対象ファイル内に `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` が一件もないこと。
- [ ] が一件もないこと `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — すべてのコンストラクターが `OpenAI`/`AsyncOpenAI` をv1エンドポイントとともに使用すること。
- [ ] が一件もないこと `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Modelsのコードパスを削除すること。
- [ ] が一件もないこと `rg "OpenAIChatCompletionClient"` — MAF 1.0.0以降のコードでは、Responses APIを使用する `OpenAIChatClient` (を使用すること)。1.0.0未満の場合は、次にアップグレードしてください： `agent-framework-openai>=1.0.0`.
- [ ] すべての `ChatOpenAI(...)` 呼び出しに含まれていること `use_responses_api=True`.
- [ ] が一件もないこと `rg "choices\[0\]"` — すべてのレスポンス参照が `resp.output_text` またはResponsesの出力スキーマを使用すること。
- [ ] トップレベルに `response_format` がないこと。構造化出力はすべて `text={"format": {...}}`.
- [ ] `openai>=1.108.1` と `azure-identity` を使用すること `requirements.txt` または `pyproject.toml`。依存関係を再インストールすること。
- [ ] `store=False` すべての `responses.create` 呼び出しに設定すること。
- [ ] がないこと `api_version` クライアントの構築時に `AZURE_OPENAI_API_VERSION` を使用しないこと。環境ファイルとインフラストラクチャから削除すること。

### テスト基盤のゲート (すべて合格すること)

- [ ] が一件もないこと `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] が一件もないこと `rg "_azure_ad_token_provider" tests/` — アサーションを更新し、 `isinstance(client, AsyncOpenAI)` または `base_url`.
- [ ] が一件もないこと `rg "prompt_filter_results|content_filter_results" tests/` — Azure固有のフィルターモックを削除すること。
- [ ] モックフィクスチャでは `kwargs.get("input")` ではなく `kwargs.get("messages")`.
- [ ] スナップショット / ゴールデンファイルをResponsesのストリーミング形式に更新すること (なし `choices[0]`, `function_call`, `logprobs`など).
- [ ] `pytest` すべてのテスト更新後、失敗ゼロで成功すること。

### 動作確認のゲート (手動またはテストハーネスで確認すること)

- [ ] <strong>基本的な完了</strong>: 非ストリーミングの `responses.create` が空でない値を返すこと `output_text`.
- [ ] <strong>ストリーミングの同等性</strong>: 元のコードがストリーミングを使用していた場合、移行後のコードもストリーミングを行い、 `response.output_text.delta` 空でない差分を含むイベントを生成すること。
- [ ] <strong>構造化出力</strong>: を使用している場合、 `text.format` を指定した `json_schema`, `json.loads(resp.output_text)` が成功し、スキーマと一致すること。
- [ ] <strong>ツール呼び出しループ</strong>: ツールを使用している場合、モデルがツール呼び出しを行い、アプリがそれを実行し、後続のリクエストが最終結果を返すこと `output_text` (無限ループがないこと).
- [ ] <strong>非同期処理の同等性</strong>: を使用していた場合、 `AsyncAzureOpenAI` と同等の機能が `AsyncOpenAI` で動作すること `await`.
- [ ] <strong>エラー率</strong>: 移行前のベースラインと比較して、新たな400または/401/404エラーがないこと。

### 成果物

- 概要に編集したファイル、レガシー呼び出し箇所の移行前後の/件数、および次のステップを記載すること。
- 変更は作業ツリー内の編集のみであること (コミットなし).

---

## SDKのバージョン要件

| パッケージ | 最小バージョン |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | 最新 (EntraID認証用) |

---

## 参考資料

- [チートシート — すべてのコードスニペット](./references/cheat-sheet.md)
- [テストの移行 — モック、スナップショット、アサーション](./references/test-migration.md)
- [トラブルシューティング — エラー、リスク表、注意点](./references/troubleshooting.md)
- [detect_legacy.py — 自動スキャナー](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAIスターターキット](https://aka.ms/openai/start)
- [Azure OpenAI Responses APIドキュメント](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI APIバージョンのライフサイクル](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses APIリファレンス](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->