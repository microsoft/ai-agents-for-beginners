# トラブルシューティング、リスク表、注意点

## 400エラーのトラブルシューティング

| エラー | 修正方法 |
|-------|-----|
| `missing_required_parameter: tools[0].name` | ツール定義で古いChat Completionsのネスト形式を使用している | 次の形式から `{"type": "function", "function": {"name": ...}}` 次の形式へ `{"type": "function", "name": ..., "parameters": ...}` — name、description、parametersをトップレベルに配置する |
| `unknown_parameter: input[N].tool_calls` | 複数ターンのツール結果が古いChat Completions形式を使用している | 次のものを置き換える `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` 次のものに `response.output` itemsと `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` toolがない `required` 配列 | の場合 `strict: true`すべてのプロパティを `required` に列挙し、 `additionalProperties: false` に設定する必要がある |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` toolがない `additionalProperties: false` | 次を追加する `"additionalProperties": false` parametersオブジェクトに |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call IDのプレフィックスが誤っている | 関数呼び出しIDは次で始まる必要がある `fc_` (例： `fc_example1`)ではなく `call_` |
| `missing_required_parameter: text.format.name` | 次を追加する `"name"` format dictにkeyを (例： `"name": "Output"`) |
| `invalid_type: text.format` | 次を確認する `text.format` は次を持つdictであること `type`, `name`, `strict`, `schema` キー — 文字列ではない |
| `invalid input content type` | 次を使用する `input_text`/`output_text` Chatではなくcontent types `text` |
| `invalid input content type` (image) | 画像コンテンツも引き続き次を使用する `"type": "image_url"` | 次のように変更する `"type": "input_image"` |
| `Expected object, got string` の `image_url` | `image_url` は依然としてネストされたオブジェクト `{"url": "..."}` | 単純な文字列にフラット化する： `"image_url": "https://..."` または `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` の場合 `max_output_tokens` | 最小値は **16** Azure OpenAIの場合。テストでは50以上、本番環境では1000以上を使用する。 |
| `429 Too Many Requests` ストリーミング中 | レート制限が発生する。ストリーミングを次でラップする `try/except`、エラーJSONをフロントエンドにyieldし、バックオフを実装する/再試行。 |
| `KeyError: 'innererror'` コンテンツフィルターエラー時の | Responses APIではコンテンツフィルターエラーの本文構造が変更された | Chat Completionsでは次を使用していた `error.body["innererror"]["content_filter_result"]`。Responses APIでは次を使用する `error.body["content_filters"][0]["content_filter_results"]` (複数形で、配列内に配置する)すべての `innererror` アクセスを更新する。 |

---

## 移行リスク表

| 症状 | 考えられる誤り | 修正方法 |
|---------|---------------|-----|
| 空の `output_text` / 切り詰められたレスポンス | `max_output_tokens` reasoningモデルには値が低すぎる | 次を設定する `max_output_tokens=1000` 以上 — reasoningトークンも上限にカウントされる |
| `400 invalid_type: text.format` | 次を渡した `response_format` 文字列を渡しているが、 `text.format` dictが必要 | 次を使用する `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` の `/openai/v1/responses` | 誤った `base_url` — サフィックスが不足 `/openai/v1/` している | 次を確認する `base_url=f"{endpoint}/openai/v1/"` (末尾にスラッシュを付ける) |
| `401 Unauthorized` に切り替えた後の `OpenAI()` | `api_key` が設定されていない、またはトークンプロバイダーが正しく渡されていない | EntraIDの場合： `api_key=token_provider` (呼び出し可能オブジェクト)。APIキーの場合： `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| モデルが返す `deployment not found` | `model` paramがAzureデプロイ名と一致していない | 次を使用する `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — これはモデル名ではなくデプロイ名 |
| `json.loads(resp.output_text)` でエラーが発生する `JSONDecodeError` | スキーマが強制されていないか、モデルがstrict JSONに対応していない | 次を確認する `"strict": True` スキーマに含まれていること、およびモデルが構造化出力に対応していること |
| ストリーミングでイベントが生成されない `delta` イベント | 誤ったイベントタイプを確認している | 次でフィルターする `event.type == "response.output_text.delta"`。Chatの次のものではなく `chat.completion.chunk` |
| `400` 移行後、画像入力でエラーが発生する | 画像content typeが更新されていない | 次のように変更する `"type": "image_url"` → `"type": "input_image"` およびフラット化する `"image_url": {"url": "..."}` → `"image_url": "..."` (単純な文字列) |
| ツール呼び出しが無限ループする | 後続リクエストにツール結果がない `input` | ツール実行後、次の項目を追加する `{"type": "function_call_output", "call_id": ..., "output": ...}` 次のものに `input` 次のリクエストで |
| `temperature` GPT-5またはo-seriesでエラーが発生する | 明示的な `temperature` 1以外の値 | 次を削除する `temperature` または次に設定する `1` GPT-5およびo-seriesモデルでは (o1、o3-mini、o3、o4-mini) |
| `top_p` o-seriesでエラーが発生する | `top_p` はサポートされていない | 次を削除する `top_p` o-seriesモデルを対象とする場合 |
| `max_completion_tokens` が認識されない | Azure固有のパラメーターを使用している | 次のものを置き換える `max_completion_tokens` 次のものに `max_output_tokens`。o-seriesでは4096以上に設定する (reasoningトークンも上限にカウントされる). |
| 空の/o-seriesからの切り詰められた出力 | `max_output_tokens` 値が低すぎる | O-seriesは内部でreasoningトークンを使用する。次を設定する `max_output_tokens=4096` 以上 — 500～1000ではない。 |
| `400 integer_below_min_value` の `max_output_tokens` | 16未満の値 | Azure OpenAIでは次が適用される `max_output_tokens >= 16`。スモークテストでは50以上、本番環境では1000以上を使用する。 |
| `429 Too Many Requests` ストリーム中 | Azure OpenAIによるレート制限 | エラー処理がないとストリームは無言で中断する。必ず次をラップする `async for event in await coroutine:` で `try/except` 次をyieldする `{"error": str(e)}` フロントエンドに。 |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | テナントが誤っているか、ログインしていない | 次を明示的に渡す `tenant_id=os.getenv("AZURE_TENANT_ID")` 。ローカルで `azd auth login --tenant <tenant-id>` 実行する。 |
| `404 Not Found` GitHub Modelsを使用している (`models.github.ai`) | GitHub ModelsはResponses APIに対応していない | GitHub Modelsのコードパスを完全に削除する。Azure OpenAI、OpenAI、または互換性のあるローカルエンドポイントを使用する (例：Responsesに対応するOllama). |
| MAFが `OpenAIChatCompletionClient` 引き続きChat Completionsを使用している | 1.0.0以降でレガシーMAFクライアントを使用している | MAF 1.0.0以降では、 `OpenAIChatClient` デフォルトでResponses APIを使用する。次を置き換える `OpenAIChatCompletionClient` 次のものに `OpenAIChatClient`。1.0.0より前のバージョンでは、次にアップグレードする `agent-framework-openai>=1.0.0`. |
| LangChainエージェントが空を返す、またはツール呼び出しで失敗する | `ChatOpenAI` Responses APIを使用していない | 次を追加する `use_responses_api=True` 次のものに `ChatOpenAI(...)`。さらに次を変更する `.content` → `.text` レスポンスメッセージ上で。 |
| `KeyError: 'innererror'` コンテンツフィルターエラーハンドラー内の | Responses APIではエラー本文の構造が変更された | 次を書き換える `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`。 `innererror` ラッパーはなくなり、コンテンツフィルターの詳細はトップレベルの `content_filters` 配列に `content_filter_results` (複数形で) 各エントリー内に格納される。 |
| への生HTTP呼び出し `/openai/deployments/.../chat/completions` で404が返る | 古いChat Completions RESTエンドポイント | URLを書き換えて次にする `/openai/v1/responses`。リクエスト本文を変更する： `messages` → `input`を追加し、 `max_output_tokens` + `store: false`を削除する `api-version` クエリパラメーター。レスポンスの解析方法を変更する： `choices[0].message.content` → `output[0].content[0].text` (注： `output_text` はSDKの便宜的なプロパティであり、生のREST JSONには含まれない). |

---

## 注意点

1. 以前Chat Completionsで会話状態を管理していた場合は、Responsesで状態を明示的に管理する。
2. レガシーなものより `max_output_tokens` を優先する `max_tokens`.
3. に移行する際は、 `gpt-5`が指定されていないか、次に設定されていることを確認する `temperature` 。 `1`.
4. ChatをResponsesに `content[].type: "text"` 置き換える `content[].type: "input_text"` ユーザー向けの/およびsystem入力には。
5. の場合 `text.format`適切なdictを渡す (例： `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)であり、単なる文字列ではない。
6. Responsesでは `seed` パラメーターはサポートされていない。リクエストから削除する。
7. **Reasoning**: 元のコードですでに使用していた場合に限り、次を含める `reasoning` 。使用していなかったAPI呼び出しに次を追加しない `reasoning` — 多くの非reasoningモデルはこのパラメーターに対応していない。
8. **`max_output_tokens` のサイズ設定**: reasoningモデルでは (GPT-5-mini、GPT-5、o-series)を使用し、 `max_output_tokens=4096` 以上にする — 50～1000ではない。モデルは目に見える出力を生成する前に内部でreasoningトークンを使用するため、上限が低すぎるとレスポンスが切り詰められたり、空になったりする。
9. **O-series `max_completion_tokens`**: 元のコードで次を使用していた場合 `max_completion_tokens` (o-series向けのAzure固有設定)を次のものに置き換える `max_output_tokens`。Responses APIは次を受け付けない `max_completion_tokens`.
10. **O-series `reasoning_effort`**: 元のコードで次を使用している場合 `reasoning_effort` (low/medium/high)Responses API呼び出しでは次に移行する `reasoning={"effort": "<value>"}` 。
11. **O-seriesのストリーミング遅延**: O-seriesモデルは出力を生成する前に内部でreasoningを行う。ストリーミングでは、最初のイベントまでに長い遅延が発生することがある `response.output_text.delta` 。これは正常な動作 — モデルは停止しているのではなくreasoningを行っている。
9. **`_azure_ad_token_provider` は廃止された**: `AsyncOpenAI` / `OpenAI` には次がない `_azure_ad_token_provider` 属性。この属性にアクセスするテストやコードは、次のエラーで失敗する `AttributeError`。トークンプロバイダーは次として渡される `api_key` ため、クライアントオブジェクトから確認できない。
10. **スナップショット / ゴールデンファイル**: テストスイートでスナップショットテストを使用している場合、 <strong>すべての</strong> Chat Completionsのストリーミング形式を含むスナップショットファイル (`choices[0]`, `content_filter_results`, `function_call`など) を新しいResponses形式に更新する必要がある。見落としやすく、スナップショットのアサーション失敗につながる。
11. **モックのmonkeypatchパス**: monkeypatchの対象は次のものから変更される `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (または `Responses.create` 同期処理では)。古いパスを使うと何も起きず、モックが割り込まないため、テストが実際のAPIを呼び出すか失敗する。
12. **`input` ではなく `messages`**: モック関数は次を読み取る必要がある `kwargs.get("input")` ではない `kwargs.get("messages")`。Responses APIでは会話履歴に次を使用する `input` 。
13. <strong>環境変数名</strong>: Azure Identity SDKでは次を使用する `AZURE_CLIENT_ID` (ではなく `AZURE_OPENAI_CLIENT_ID`) に対して `ManagedIdentityCredential(client_id=...)`。テスト、 `.env` ファイル、アプリ設定、Bicep/インフラ内の名前を変更する。
14. **`max_output_tokens` 最小値は16**: Azure OpenAIは16未満の値を次のエラーで拒否する `400 integer_below_min_value`。次を使用する `50` スモークテストでは `1000`以上、本番環境では。以前の `max_tokens` にはこのような最小値はなかった。
15. **`tenant_id` の場合 `AzureDeveloperCliCredential`**: Azure OpenAIリソースが別のテナントにある場合は、 <strong>必ず</strong> を明示的に渡す `tenant_id` — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`。指定しないと、資格情報は誤ったテナントを暗黙的に使用し、次を返す `401`.
16. <strong>ストリーミングではレート制限の現れ方が異なる</strong>: Chat Completionsでは、通常429によりストリームの開始が妨げられた。Responses APIのストリーミングでは、429が <strong>ストリーム中</strong> に発生することがあり、非同期イテレーターが例外を発生させる。ストリーミングループは必ず次でラップする `try/except` 。エラーJSON行をyieldして、フロントエンドが適切に処理できるようにする。
17. **Webアプリではストリーミングのエラー処理が必須**: このパターンは `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` 重要である。これがないとSSEの/JSONLストリームはサーバー側のエラーで無言のまま終了し、フロントエンドが応答しなくなる。
18. <strong>ツール定義はフラット形式を使用する必要がある</strong>: Responses APIが想定するのは `{"type": "function", "name": ..., "parameters": ...}` であり、Chat Completionsのネストされた `{"type": "function", "function": {"name": ..., "parameters": ...}}`ではない。これは関数呼び出しコードの移行で最もよくあるエラーである。
19. **`pydantic_function_tool()` には互換性がない**: は `openai.pydantic_function_tool()` ヘルパーは引き続き古いネスト形式を生成する。次と一緒に使用しないこと `responses.create()`。ツールスキーマを手動で定義するか、出力をフラット化する。
20. **ツールの結果には `function_call_output`ではなく `role: tool`**: ツールの実行後に追加するのは `{"type": "function_call_output", "call_id": ..., "output": ...}` — ではなく `{"role": "tool", "tool_call_id": ..., "content": ...}`assistant のツールリクエストには `messages.extend(response.output)` — 手動の `{"role": "assistant", "tool_calls": [...]}` dict。
21. **`strict: true` は `required` + `additionalProperties: false`**: を使用する場合、 `strict: true` すべてのプロパティを `required` 配列に列挙し、 `additionalProperties` は `false`でなければなりません。どちらかが欠けると400エラーになります。
22. **関数呼び出し ID には特定のプレフィックスがあります**: few-shot の `function_call` 項目を `input`の `id` は `fc_` で、 `call_id` は `call_` (例: `"id": "fc_example1", "call_id": "call_example1"`)。古い Chat Completions の `call_` に使う `id` は拒否されます。
23. **GitHub Models は Responses API をサポートしていません**: アプリに GitHub Models のコードパスがあり、 (`base_url` を参照しているか `models.github.ai` または `models.inference.ai.azure.com`)を参照している場合は、完全に削除してください。移行手段はありません。Azure OpenAI、OpenAI、または互換性のあるローカルエンドポイントに切り替えてください。
24. <strong>コンテンツフィルターのエラー本文の構造が変更されました</strong>: Chat Completions のエラーでは `error.body["innererror"]["content_filter_result"]` (単数形を使用していました)Responses API のエラーでは `error.body["content_filters"][0]["content_filter_results"]` (配列内で複数形を使用します)その `innererror` キーはもう存在しません。 `innererror` 実行時に `KeyError` が発生します。移行中は見落としやすい点です。これはコンテンツフィルターが実際に作動したときにのみ表面化します。移行時には必ず `innererror` を検索してください。
25. **生のHTTP呼び出しではURLと本文の書き換えが必要です**: Azure OpenAI REST を直接呼び出すアプリは (を介して `requests`, `httpx`, `aiohttp`) を使用している場合、 `/openai/deployments/{name}/chat/completions?api-version=...` に切り替える必要があります。 `/openai/v1/responses`リクエスト本文では `input` ではなく `messages`が必要で、 `max_output_tokens` と `store`、 `api-version` クエリパラメーターは削除されます。レスポンス本文のテキストは `output[0].content[0].text` — <strong>ではなく</strong> `output_text`です。これはSDKの便宜的なプロパティであり、生のREST JSONには存在しません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->