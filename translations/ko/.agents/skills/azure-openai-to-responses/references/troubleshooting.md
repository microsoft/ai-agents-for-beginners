# 문제 해결, 위험 표 및 주의 사항

## 400 오류 문제 해결

| 오류 | 해결 방법 |
|-------|-----|
| `missing_required_parameter: tools[0].name` | 도구 정의에서 이전 Chat Completions 중첩 형식을 사용함 | 다음 형식에서 `{"type": "function", "function": {"name": ...}}` 다음 형식으로 `{"type": "function", "name": ..., "parameters": ...}` 변환하세요 — name, description, parameters는 최상위 수준에 있어야 합니다 |
| `unknown_parameter: input[N].tool_calls` | 여러 턴에 걸친 도구 결과에서 이전 Chat Completions 형식을 사용함 | 다음을 `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` 다음으로 `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool이 누락됨 `required` 배열 | 일 때는 `strict: true`모든 속성을 다음에 나열해야 하며 `required` 그리고 `additionalProperties: false` 다음으로 설정해야 합니다 |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool이 누락됨 `additionalProperties: false` | 다음을 `"additionalProperties": false` parameters 객체에 추가하세요 |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | 퓨샷 function_call ID의 접두사가 잘못됨 | 함수 호출 ID는 다음으로 시작해야 합니다 `fc_` (예: `fc_example1`)가 아니라 `call_` |
| `missing_required_parameter: text.format.name` | 다음을 추가하세요 `"name"` format 딕셔너리에 key를 (예: `"name": "Output"`) |
| `invalid_type: text.format` | 다음이 `text.format` 다음을 포함하는 딕셔너리인지 확인하세요: `type`, `name`, `strict`, `schema` 키 — 문자열이 아님 |
| `invalid input content type` | 다음을 사용하세요 `input_text`/`output_text` Chat 대신 content 유형을 `text` |
| `invalid input content type` (이미지) | 이미지 콘텐츠도 여전히 다음을 사용합니다 `"type": "image_url"` | 다음으로 변경하세요 `"type": "input_image"` |
| `Expected object, got string` 의 `image_url` | `image_url` 은 여전히 중첩 객체입니다 `{"url": "..."}` | 일반 문자열로 변환하세요: `"image_url": "https://..."` 또는 `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` 의 경우 `max_output_tokens` | 최솟값은 **16** Azure OpenAI에서의 값입니다. 테스트에는 50 이상, 프로덕션에는 1000 이상을 사용하세요. |
| `429 Too Many Requests` 스트리밍 도중 | 속도 제한이 발생했습니다. 스트리밍을 다음으로 감싸세요 `try/except`, 프런트엔드에 오류 JSON을 전달하고 재시도 백오프를 구현하세요/재시도. |
| `KeyError: 'innererror'` 콘텐츠 필터 오류 발생 시 | Responses API에서 콘텐츠 필터 오류 본문 구조가 변경됨 | Chat Completions에서는 다음을 사용했습니다 `error.body["innererror"]["content_filter_result"]`; Responses API에서는 다음을 사용합니다 `error.body["content_filters"][0]["content_filter_results"]` (복수형이며 배열 안에 있습니다). 모든 `innererror` 접근을 다시 작성하세요. |

---

## 마이그레이션 위험 표

| 증상 | 가능성 높은 실수 | 해결 방법 |
|---------|---------------|-----|
| 비어 있는 `output_text` / 잘린 응답 | `max_output_tokens` 추론 모델에 비해 너무 낮음 | 다음을 설정하세요 `max_output_tokens=1000` 이상으로 설정하세요 — 추론 토큰도 제한에 포함됩니다 |
| `400 invalid_type: text.format` | 전달된 값이 `response_format` 문자열이고 `text.format` 딕셔너리가 아님 | 다음을 사용하세요 `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` 의 `/openai/v1/responses` | 잘못된 `base_url` — 다음이 누락됨 `/openai/v1/` 접미사 | 다음을 확인하세요 `base_url=f"{endpoint}/openai/v1/"` (끝에 슬래시가 있는지) |
| `401 Unauthorized` 로 전환한 후 `OpenAI()` | `api_key` 설정되지 않았거나 토큰 공급자가 올바르게 전달되지 않음 | EntraID의 경우: `api_key=token_provider` (호출 가능한 객체). API 키의 경우: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| 모델이 반환하는 값이 `deployment not found` | `model` 매개변수가 Azure 배포 이름과 일치하지 않음 | 다음을 사용하세요 `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — 이는 모델 이름이 아니라 배포 이름입니다 |
| `json.loads(resp.output_text)` 에서 오류 발생 `JSONDecodeError` | 스키마가 적용되지 않았거나 모델이 strict JSON을 지원하지 않음 | 다음을 확인하세요 `"strict": True` 이 스키마에 포함되어 있는지 확인하고, 모델이 구조화된 출력을 지원하는지 확인하세요 |
| 스트리밍에서 다음 이벤트가 생성되지 않음: `delta` 이벤트 | 잘못된 이벤트 유형을 확인하고 있음 | 다음으로 필터링하세요 `event.type == "response.output_text.delta"`, Chat의 항목이 아니라 `chat.completion.chunk` |
| `400` 마이그레이션 후 이미지 입력에서 오류 발생 | 이미지 콘텐츠 유형이 업데이트되지 않음 | 다음을 변경하세요 `"type": "image_url"` → `"type": "input_image"` 그리고 다음을 일반 `"image_url": {"url": "..."}` → `"image_url": "..."` (문자열로 변환하세요) |
| 도구 호출이 무한 반복됨 | 후속 요청에 도구 결과가 누락됨 `input` | 도구를 실행한 후 다음을 추가하세요 `{"type": "function_call_output", "call_id": ..., "output": ...}` 항목을 `input` 다음 요청에 추가하세요 |
| `temperature` GPT-5 또는 o-series에서 오류 발생 | 명시적인 `temperature` 값이 1이 아님 | 다음을 제거하세요 `temperature` 또는 다음으로 설정하세요 `1` GPT-5 및 o-series 모델의 경우 (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series에서 오류 발생 | `top_p` 지원되지 않음 | 다음을 제거하세요 `top_p` o-series 모델을 대상으로 할 때 |
| `max_completion_tokens` 인식되지 않음 | Azure 전용 매개변수를 사용함 | 다음으로 바꾸세요 `max_completion_tokens` 다음으로 `max_output_tokens`. o-series에서는 4096 이상으로 설정하세요 (추론 토큰도 제한에 포함됩니다). |
| 비어 있고/o-series의 출력이 잘림 | `max_output_tokens` 너무 낮음 | O-series는 내부적으로 추론 토큰을 사용합니다. 다음으로 설정하세요 `max_output_tokens=4096` 이상으로 설정하세요 — 500~1000이 아닙니다. |
| `400 integer_below_min_value` 의 `max_output_tokens` | 16 미만인 값 | Azure OpenAI는 다음을 적용합니다 `max_output_tokens >= 16`. 스모크 테스트에는 50 이상, 프로덕션에는 1000 이상을 사용하세요. |
| `429 Too Many Requests` 스트리밍 도중 | Azure OpenAI에서 속도 제한됨 | 오류 처리가 없으면 스트림이 알림 없이 끊깁니다. 항상 다음으로 감싸세요 `async for event in await coroutine:` 로 `try/except` 다음을 전달하세요 `{"error": str(e)}` 프런트엔드에. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | 잘못된 테넌트이거나 로그인되지 않음 | 다음을 명시적으로 `tenant_id=os.getenv("AZURE_TENANT_ID")` 전달하세요. 로컬에서 `azd auth login --tenant <tenant-id>` 실행하세요. |
| `404 Not Found` GitHub Models를 사용 중 (`models.github.ai`) | GitHub Models는 Responses API를 지원하지 않음 | GitHub Models 코드 경로를 완전히 제거하세요. Azure OpenAI, OpenAI 또는 호환되는 로컬 엔드포인트를 사용하세요 (예: Responses를 지원하는 Ollama). |
| MAF가 `OpenAIChatCompletionClient` 여전히 Chat Completions를 사용 중 | 1.0.0 이상에서 레거시 MAF 클라이언트를 사용 중 | MAF 1.0.0 이상에서는 `OpenAIChatClient` 기본적으로 Responses API를 사용합니다. 다음을 `OpenAIChatCompletionClient` 다음으로 바꾸세요 `OpenAIChatClient`. 1.0.0 이전 버전이라면 다음으로 업그레이드하세요 `agent-framework-openai>=1.0.0`. |
| LangChain 에이전트가 빈 결과를 반환하거나 도구 호출에서 실패함 | `ChatOpenAI` Responses API를 사용하지 않음 | 다음을 추가하세요 `use_responses_api=True` 에 `ChatOpenAI(...)`. 또한 응답 메시지에서 다음을 `.content` → `.text` 으로 변경하세요. |
| `KeyError: 'innererror'` 콘텐츠 필터 오류 처리기에서 | 오류 본문 구조가 Responses API에서 변경됨 | 다음을 다시 작성하세요 `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` 래퍼가 사라졌습니다. 이제 콘텐츠 필터 세부 정보는 최상위 수준의 `content_filters` 배열에 있으며 `content_filter_results` (복수형이) 각 항목 안에 있습니다. |
| 원시 HTTP 호출에서 `/openai/deployments/.../chat/completions` 404 오류 반환 | 이전 Chat Completions REST 엔드포인트 | URL을 다음으로 다시 작성하세요 `/openai/v1/responses`. 요청 본문을 변경하세요: `messages` → `input`, 다음을 추가하고 `max_output_tokens` + `store: false`, 다음을 제거하세요 `api-version` 쿼리 매개변수. 응답 파싱을 변경하세요: `choices[0].message.content` → `output[0].content[0].text` (참고: `output_text` 은 SDK 편의 속성이며 원시 REST JSON에는 없습니다). |

---

## 주의 사항

1. 이전에 대화 상태 관리에 Chat Completions를 사용했다면 Responses에서 직접 상태를 명시적으로 관리하세요.
2. 레거시보다 다음을 우선 사용하세요 `max_output_tokens` 보다 `max_tokens`.
3. 로 마이그레이션할 때는 `gpt-5`다음이 `temperature` 지정되지 않았거나 다음으로 설정되어 있는지 확인하세요 `1`.
4. Chat을 Responses로 `content[].type: "text"` 바꾸세요 `content[].type: "input_text"` 사용자 입력에/시스템 입력에
5. 의 경우 `text.format`올바른 딕셔너리를 전달하세요 (예: `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)일반 문자열이 아니라
6. 매개변수는 `seed` Responses에서 지원되지 않으므로 요청에서 제거하세요.
7. <strong>추론</strong>: 다음만 포함하세요 `reasoning` 원래 코드에서 이미 사용했다면. 다음을 추가하지 마세요 `reasoning` 이 매개변수가 없던 API 호출에 — 추론을 지원하지 않는 비추론 모델이 많습니다.
8. **`max_output_tokens` 크기 설정**: 추론 모델에서는 (GPT-5-mini, GPT-5, o-series)다음으로 설정하세요 `max_output_tokens=4096` 이상으로 설정하세요 — 50~1000이 아닙니다. 모델은 사용자에게 보이는 출력을 생성하기 전에 내부적으로 추론 토큰을 사용합니다. 제한이 너무 낮으면 응답이 잘리거나 비어 있게 됩니다.
9. **O-series `max_completion_tokens`**: 원래 코드에서 다음을 사용했다면 `max_completion_tokens` (o-series 전용 Azure 매개변수)다음으로 바꾸세요 `max_output_tokens`. Responses API는 다음을 허용하지 않습니다 `max_completion_tokens`.
10. **O-series `reasoning_effort`**: 원래 코드에서 다음을 사용한다면 `reasoning_effort` (낮음/중간/높음)Responses API 호출에서는 다음으로 마이그레이션하세요 `reasoning={"effort": "<value>"}` .
11. **O-series 스트리밍 지연**: O-series 모델은 출력을 생성하기 전에 내부 추론을 수행합니다. 스트리밍에서는 첫 번째 이벤트가 생성되기까지 더 오래 걸릴 수 있습니다 `response.output_text.delta` 이벤트. 정상적인 현상입니다. 모델이 멈춘 것이 아니라 추론 중입니다.
9. **`_azure_ad_token_provider` 은 더 이상 없습니다**: `AsyncOpenAI` / `OpenAI` 에는 다음이 없습니다 `_azure_ad_token_provider` 속성. 이 속성에 접근하는 테스트나 코드는 다음 오류를 발생시킵니다 `AttributeError`. 토큰 공급자는 다음으로 전달되며 `api_key` 클라이언트 객체에서 확인할 수 없습니다.
10. **스냅샷 / 골든 파일**: 테스트 스위트에서 스냅샷 테스트를 사용한다면 <strong>모든</strong> Chat Completions 스트리밍 형식이 포함된 스냅샷 파일 (`choices[0]`, `content_filter_results`, `function_call`등) 을 새로운 Responses 형식에 맞게 업데이트해야 합니다. 놓치기 쉬우며 스냅샷 어설션 실패의 원인이 됩니다.
11. **모의 객체 monkeypatch 경로**: monkeypatch 대상은 다음에서 변경됩니다 `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (또는 `Responses.create` 동기식의 경우). 이전 경로를 사용하면 아무런 알림 없이 작동하지 않습니다. 모의 객체가 가로채지 못해 테스트가 실제 API를 호출하거나 실패합니다.
12. **`input` 아님 `messages`**: 모의 함수는 다음을 읽어야 합니다 `kwargs.get("input")` 아님 `kwargs.get("messages")`. Responses API는 대화 기록에 다음을 사용합니다 `input` .
13. **환경 변수 이름**: Azure Identity SDK는 다음을 사용합니다 `AZURE_CLIENT_ID` (대신 `AZURE_OPENAI_CLIENT_ID`) 의 `ManagedIdentityCredential(client_id=...)`. 테스트, `.env` 파일, 앱 설정 및 Bicep/인프라에서 이름을 변경하세요.
14. **`max_output_tokens` 최솟값은 16입니다**: Azure OpenAI는 16 미만의 값을 거부하며 다음 오류를 반환합니다 `400 integer_below_min_value`. 다음을 사용하세요 `50` 스모크 테스트에는 `1000`+, 프로덕션에는 사용하세요. 이전 `max_tokens` 에는 이러한 최솟값이 없었습니다.
15. **`tenant_id` 의 경우 `AzureDeveloperCliCredential`**: Azure OpenAI 리소스가 다른 테넌트에 있는 경우 <strong>반드시</strong> 다음을 명시적으로 `tenant_id` 전달해야 합니다 — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. 전달하지 않으면 자격 증명이 알림 없이 잘못된 테넌트를 사용해 다음을 반환합니다 `401`.
16. **스트리밍에서는 속도 제한이 다른 방식으로 나타남**: Chat Completions에서는 일반적으로 429 오류가 발생하면 스트림이 시작되지 않았습니다. Responses API 스트리밍에서는 429 오류가 **스트리밍 도중** 발생할 수 있습니다 — 비동기 반복자에서 예외가 발생합니다. 스트리밍 루프는 항상 다음으로 감싸세요 `try/except` 그리고 오류 JSON 행을 전달하여 프런트엔드가 정상적으로 처리할 수 있게 하세요.
17. **웹 앱에서는 스트리밍 오류 처리가 필수입니다**: 패턴은 `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` 매우 중요합니다. 이 처리가 없으면 SSE/JSONL 스트림에서 서버 측 오류가 발생할 때마다 알림 없이 연결이 끊기고 프런트엔드가 멈춥니다.
18. **도구 정의는 평탄화된 형식을 사용해야 함**: Responses API는 다음을 기대합니다 `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions의 중첩 형식이 아니라 `{"type": "function", "function": {"name": ..., "parameters": ...}}`. 함수 호출 코드에서 가장 흔히 발생하는 마이그레이션 오류입니다.
19. **`pydantic_function_tool()` 은 호환되지 않습니다**: 는 `openai.pydantic_function_tool()` 헬퍼에서 여전히 이전 중첩 형식을 생성합니다. 다음과 함께 사용하지 마세요 `responses.create()`. 도구 스키마를 직접 정의하거나 출력 형식을 평탄화하세요.
20. **도구 결과에는 `function_call_output`를 사용하고, `role: tool`**: 도구를 실행한 후에는 `{"type": "function_call_output", "call_id": ..., "output": ...}` — ...이 아니라 `{"role": "tool", "tool_call_id": ..., "content": ...}`어시스턴트의 도구 요청에는 `messages.extend(response.output)` — 수동으로 만든 `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` 에는 `required` + `additionalProperties: false`**: 사용할 때 `strict: true` 도구에서 모든 속성을 `required` 배열에 나열해야 하며, `additionalProperties` 반드시 `false`이어야 합니다. 둘 중 하나라도 빠지면 400 오류가 발생합니다.
22. **함수 호출 ID에는 특정 접두사가 있습니다**: few-shot `function_call` 항목을 제공할 때는, `input`필드는 다음으로 시작해야 합니다: `id` 그리고 `fc_` 필드는 다음으로 시작해야 합니다: `call_id` 필드는 다음으로 시작해야 합니다: `call_` (예: `"id": "fc_example1", "call_id": "call_example1"`)입니다. 이전 Chat Completions `call_` 에 사용하는 접두사는 `id` 거부됩니다.
23. **GitHub Models는 Responses API를 지원하지 않습니다**: 앱에 GitHub Models 코드 경로가 있다면 (`base_url` 을 가리키는 `models.github.ai` 또는 `models.inference.ai.azure.com`)완전히 제거하세요. 마이그레이션 경로는 없으므로 Azure OpenAI, OpenAI 또는 호환되는 로컬 엔드포인트로 전환하세요.
24. **콘텐츠 필터 오류 본문 구조가 변경됨**: Chat Completions 오류에서는 `error.body["innererror"]["content_filter_result"]` (단수형)Responses API 오류에서는 `error.body["content_filters"][0]["content_filter_results"]` (복수형을 배열 안에)사용합니다. `innererror` 키는 더 이상 존재하지 않습니다. 이를 직접 참조하는 코드는 `innererror` 발생시킵니다 `KeyError` 런타임에 오류를 — 콘텐츠 필터가 실제로 작동할 때만 드러나므로 마이그레이션 중 놓치기 쉽습니다. 항상 `innererror` 를 마이그레이션 중에 검색하세요.
25. **원시 HTTP 호출은 URL과 본문을 다시 작성해야 함**: Azure OpenAI REST를 직접 호출하는 앱은 (을 통해 `requests`, `httpx`, `aiohttp`) 를 사용하므로 `/openai/deployments/{name}/chat/completions?api-version=...` 로 전환해야 합니다 `/openai/v1/responses`요청 본문에서는 `input` 대신 `messages`가 필요하며 `max_output_tokens` 그리고 `store`그리고 `api-version` 쿼리 매개변수는 제거됩니다. 응답 본문 텍스트는 `output[0].content[0].text` — **에 있는 것이 아니라** `output_text`에 있습니다. 이는 원시 REST JSON에는 없는 SDK 편의 속성입니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->