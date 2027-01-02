# Responses API 요약표 (Python + Azure OpenAI)

> 아래의 모든 코드 예제는 다음이 `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` 및 `client` 이미 초기화되어 있다고 가정합니다 (클라이언트 설정 참고).

## 기본 요청
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## 클라이언트 설정 — EntraID (권장)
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

## 클라이언트 설정 — API 키
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## 비동기 클라이언트 설정 — EntraID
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

## 명시적 테넌트를 지정한 비동기 클라이언트 설정 — EntraID (다중 테넌트)

Azure OpenAI 리소스가 기본값과 **다른 테넌트** 에 있는 경우 자격 증명에 명시적으로 전달합니다. 이는 개발자의 홈 테넌트와 리소스 테넌트가 다른 개발 `tenant_id` 테스트 시나리오에서 흔히 발생합니다./테스트 시나리오에서 흔히 발생합니다.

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

## 비동기 클라이언트 마이그레이션 — 이전/이후

이전 (더 이상 사용되지 않는):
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

이후:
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

## 전체 동기식 마이그레이션 — 이전/이후

이전 (레거시 — Azure OpenAI Chat Completions):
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

이후 (Responses API — Azure OpenAI v1 엔드포인트):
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

## 스트리밍 (동기)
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

## 스트리밍 (비동기)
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

## 웹 앱 스트리밍 — 백엔드에서 프런트엔드로 전달되는 형태

SSE/JSONL을 프런트엔드에 스트리밍하는 웹 앱을 마이그레이션할 때는 **백엔드 직렬화 형식이** 변경됩니다. 프런트엔드가 변경 없이 기존 액세스 패턴을 그대로 사용할 수 있도록 새 백엔드 출력을 설계하세요.

<strong>이전</strong> — Chat Completions 백엔드는 일반적으로 각 청크의 `choices[0]` dict를 직렬화했습니다:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
프런트엔드에서 읽는 경로: `response.delta.content` (choice 객체 내부의 깊은 경로).

<strong>이후</strong> — Responses API 백엔드는 동일한 프런트엔드 액세스 경로를 유지하는 최소한의 형태를 내보냅니다:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
프런트엔드는 여전히 다음을 읽습니다 `response.delta.content` — **프런트엔드 변경 불필요**.

> **핵심 사항**: Responses API 스트리밍 형태는 (`event.type` + `event.delta`) Chat Completions와 근본적으로 다릅니다 (`chunk.choices[0].delta.content`). 하지만 백엔드와 프런트엔드 간 계약은 직접 정의할 수 있습니다. 백엔드 출력을 프런트엔드가 이미 기대하는 형태에 맞추세요.

## 스트리밍 이벤트 순서

일반 텍스트 스트리밍의 경우 `stream: true`, API는 다음 순서로 이벤트를 내보냅니다:
1. `response.created` – 응답 객체 초기화
2. `response.in_progress` – 생성 시작
3. `response.output_item.added` – 출력 항목 생성
4. `response.content_part.added` – 콘텐츠 부분 시작
5. `response.output_text.delta` – 텍스트 청크 (여러 개이며 각각 다음을 포함합니다 `delta: string`)
6. `response.output_text.done` – 텍스트 생성 완료
7. `response.content_part.done` – 콘텐츠 부분 완료
8. `response.output_item.done` – 출력 항목 완료
9. `response.completed` – 전체 응답 완료

기본 텍스트 스트리밍에서는 다음만 처리하면 됩니다 `response.output_text.delta` (텍스트 청크용) 및 `response.completed` (완료용).

## 웹 앱의 스트리밍 오류 처리

웹 앱에서 스트리밍할 때는 비동기 반복을 다음으로 감싸고 `try/except` 오류를 JSON으로 전달하면 프런트엔드에서 적절히 표시할 수 있습니다 (예: 속도 제한, 일시적인 오류):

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

> **중요한 이유**: Azure OpenAI는 속도 제한 중에 `429 Too Many Requests` 을 반환합니다. 이것이 없으면 `try/except`, 스트리밍 응답이 아무런 알림 없이 종료됩니다. 이것이 있으면 프런트엔드가 `{"error": "Too Many Requests"}` 을 받아 재시도 안내를 표시할 수 있습니다.

## 스트리밍 이벤트 유형 (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## 대화 형식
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

## 콘텐츠 필터 오류 처리

오류 본문 구조가 Chat Completions에서 Responses API로 바뀌었습니다.

이전 (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

이후 (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

주요 차이점:
- `innererror` 래퍼가 <strong>사라졌습니다</strong> — 콘텐츠 필터 세부 정보는 이제 `error.body`.
- `content_filter_result` (단수형) → `content_filters` (복수형 배열) 을 포함하며 `content_filter_results` (복수형) 은 각 항목 내부에 있습니다.
- 의 각 항목에는 `content_filters` 이 포함되어 있으며 `blocked`, `source_type`및 `content_filter_results` 범주별 세부 정보가 포함됩니다 (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

전체 Responses API 콘텐츠 필터 오류 본문 형식:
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

## 원시 HTTP 마이그레이션 (requests/httpx)

앱에서 SDK 대신 Azure OpenAI REST API를 직접 호출하는 경우:

이전 (Chat Completions):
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

이후 (Responses API):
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

> <strong>참고</strong>: `output_text` 은 Python SDK의 `Response` 객체에 있는 편의 속성입니다. 원시 REST JSON 응답에는 최상위 `output_text` 필드가 없습니다 — 텍스트는 다음에 있습니다 `output[0].content[0].text`.

## 다중 턴 대화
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

콘텐츠 유형을 지정하는 다중 턴 (명시적 `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### 을 통한 다중 턴 `previous_response_id` (대안)

대화 배열을 직접 관리하는 대신 응답을 연결할 수 있습니다
서버 측에서 `previous_response_id`. API는 각 응답을 저장하고
이전 턴을 자동으로 앞에 추가합니다.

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

**각 방식을 사용할 경우:**

| 방식 | 장점 | 단점 |
|---|---|---|
| `input` 배열 (수동) | 기록을 완전히 제어할 수 있고 일부를 잘라내거나/요약할 수 있으며, 서버 측 저장소가 필요하지 않음 (`store=False`) | 코드가 더 많고 배열을 직접 관리해야 함 |
| `previous_response_id` | 코드가 더 간단하고 자동으로 연결됨 | 다음이 필요함 `store=True` (기본값); 대화가 서버 측에 저장되며 턴 사이에 기록을 수정할 수 없음 |

> **마이그레이션 참고:** 대부분의 Chat Completions 앱은 이미 자체 메시지 배열을 관리하므로, `input` 배열로 변환하는 것이 일대일 마이그레이션에 더 직접적입니다. 새 코드이거나 대화 기록을 조작할 필요가 없다면 `previous_response_id` 을 사용하세요.

## O 시리즈 추론 모델 (o1, o3-mini, o3, o4-mini)

O 시리즈 모델은 Responses API로 마이그레이션할 때 고유한 매개변수 제약이 있습니다.

### O 시리즈의 매개변수 매핑

| Chat Completions (O 시리즈) | Responses API | 참고 |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | 높게 설정 (4096+) — 추론 토큰도 제한에 포함됩니다 |
| `reasoning_effort` | `reasoning.effort` | 있는 경우 그대로 유지 (낮음/중간/높음) |
| `temperature` | 삭제하거나 다음으로 설정 `1` | O 시리즈는 다음만 허용합니다 `1` |
| `top_p` | 삭제 | O 시리즈에서 지원되지 않음 |
| `seed` | 삭제 | Responses API에서 지원되지 않음 |

### O 시리즈 이전/이후

이전 (O 시리즈를 사용한 Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

이후 (Responses API):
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

> <strong>참고</strong>: O 시리즈 모델은 텍스트 델타를 내보내기 전에 추론 중 출력을 버퍼링할 수 있습니다. 스트리밍은 계속 작동하지만 첫 번째 `response.output_text.delta` 이벤트는 GPT 모델보다 상당히 늦게 도착할 수 있습니다.

## 추론 토큰 액세스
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

> <strong>중요</strong>: 다음을 사용하세요 `max_output_tokens=1000` (50–200이 아니라) 추론 모델의 내부 추론 과정을 고려해야 합니다. 모델은 최종 출력을 생성하기 전에 내부적으로 추론 토큰을 사용합니다.

## 구조화된 출력 — JSON Schema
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

## 도구 사용

- 함수 정의 위치: `tools` 다음과 같은 **평면 형태의 Responses API 형식** — `name`, `description`, 그리고 `parameters` 최상위 수준에 (의 하위 항목으로 중첩하지 않음 `function`).
- 모델이 도구 호출을 요청하면 앱에서 실행하고 다음 요청에 도구 결과를 `function_call_output` 항목으로 포함하세요 `input`.
- 스키마는 간결하게 유지하고, 실행 전에 입력을 검증하세요.
- 을 사용할 때는 `strict: true`, 모든 속성을 `required` 에 나열해야 하며 `additionalProperties: false` 은 필수입니다.

> **⚠️ `pydantic_function_tool()` 호환되지 않음**: 은 `openai.pydantic_function_tool()` 도우미가 이전 Chat Completions 중첩 형식을 계속 생성합니다 (`{"type": "function", "function": {"name": ...}}`). 다음과 함께 사용하지 마세요 `responses.create()`. 도구 스키마를 직접 정의하거나 출력을 평탄화하는 래퍼를 작성하세요.

### 도구 정의 형식

Responses API는 <strong>평면형</strong> 도구 형식을 사용합니다 — `name`, `description`, `parameters` 은 최상위 키입니다 (의 하위 항목으로 중첩되지 않습니다 `function`).

**이전 (Chat Completions — 중첩 형식):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**이후 (Responses API — 평면 형식):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

전체 예제:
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

을 사용한 `strict: true` (스키마 적용):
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

### 도구 호출 왕복 흐름 (실행 및 결과 반환)

모델이 도구 호출을 요청하면 다음을 사용하세요 `response.output` 항목과 `function_call_output` — **이 아니라** Chat Completions의 `role: assistant` + `role: tool` 패턴을 사용하세요.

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

### 퓨샷 도구 호출 예제

도구 호출의 퓨샷 예제를 제공할 때는 `input`에서 다음을 사용하세요 `function_call` 및 `function_call_output` 항목을 사용합니다. ID는 다음으로 시작해야 합니다 `fc_`.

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

## 이미지 입력

이미지 콘텐츠 항목의 유형이 `image_url` 에서 `input_image`로 바뀌며, URL도 중첩 객체에서 평면 문자열로 바뀝니다.

### 이미지 입력 — 이전 (Chat Completions)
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

### 이미지 입력 — 이후 (Responses API, URL)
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

### 이미지 입력 — 이후 (Responses API, base64)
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

> **주요 변경 사항**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (중첩 객체) → `"image_url": "..."` (평면 문자열 — HTTPS URL 또는 `data:image/...;base64,...` 데이터 URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) 마이그레이션

**먼저 MAF 버전을 확인하세요** — 마이그레이션 방법은 MAF 1.0.0 이상인지, 1.0.0 이전 베타인지에 따라 다릅니다/rc 버전.

확인 방법: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0 이상 (agent-framework-openai >= 1.0.0)

MAF 1.0.0 이상에서는 `OpenAIChatClient` **이미 Responses API를 사용합니다** — 마이그레이션할 필요가 없습니다.

코드베이스에서 레거시 `OpenAIChatCompletionClient` (을 사용하는 경우, 이는 `chat.completions.create`)을 사용하므로 다음으로 교체하세요 `OpenAIChatClient`:

이전:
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

이후:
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

### MAF 1.0.0 이전 (베타/rc 릴리스)

MAF 1.0.0 이전 버전에서는 `OpenAIChatClient` 이 Chat Completions를 사용했습니다. 다음으로 업그레이드하세요 `agent-framework-openai>=1.0.0` 에서는 `OpenAIChatClient` 기본적으로 Responses API를 사용합니다.

> <strong>참고</strong>: 은 `Agent`, `MCPStreamableHTTPTool`이며, 다른 MAF API는 변경되지 않습니다 — 클라이언트 클래스의 가져오기와 인스턴스화만 바뀝니다.

## LangChain (`langchain-openai`) 마이그레이션

추가 `use_responses_api=True` 를 `ChatOpenAI()`로 변경합니다. 또한 메시지 콘텐츠 액세스를 다음에서 변경하세요 `.content` 에서 `.text`.

이전:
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

이후:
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

> **주요 변경 사항**: (1) `use_responses_api=True` 생성자에서, (2) `.content` → `.text` 응답 메시지에서.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->