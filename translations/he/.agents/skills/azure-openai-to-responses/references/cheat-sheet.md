# דף עזר ל־Responses API (Python + Azure OpenAI)

> כל קטעי הקוד להלן מניחים ש־ `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` ו־ `client` כבר מאותחל (ראו הגדרת לקוח).

## בקשה בסיסית
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## הגדרת לקוח — EntraID (מומלץ)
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

## הגדרת לקוח — מפתח API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## הגדרת לקוח אסינכרונית — EntraID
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

## הגדרת לקוח אסינכרונית — EntraID עם tenant מפורש (רב־דיירים)

כאשר משאב Azure OpenAI נמצא ב **tenant אחר** מהברירת המחדל, יש להעביר את `tenant_id` במפורש לאישור. זה נפוץ בתרחישי פיתוח/ובדיקה שבהם tenant הבית של המפתח שונה מה־tenant של המשאב.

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

## העברת לקוח אסינכרוני — לפני/אחרי

לפני (הוצא משימוש):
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

אחרי:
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

## העברה מלאה של לקוח סינכרוני — לפני/אחרי

לפני (מדור קודם — Azure OpenAI Chat Completions):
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

אחרי (Responses API — נקודת קצה של Azure OpenAI v1):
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

## הזרמת נתונים (סינכרונית)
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

## הזרמת נתונים (אסינכרונית)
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

## הזרמת נתונים באפליקציית אינטרנט — מבנה מהשרת לחזית

בעת העברת אפליקציית אינטרנט שמשדרת SSE/JSONL אל ממשק קדמי, **פורמט הסריאליזציה של השרת** משתנה. תכננו את הפלט החדש של השרת כך שישמר את דפוסי הגישה הקיימים של הממשק הקדמי, כדי שלא יהיה צורך לשנות אותו.

**לפני** — שרת Chat Completions בדרך כלל סידר כל מקטע ל־ `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
קריאת הממשק הקדמי: `response.delta.content` (נתיב מקונן עמוק לתוך אובייקט הבחירה).

**אחרי** — שרת Responses API מפיק מבנה מינימלי ששומר על אותו נתיב גישה של הממשק הקדמי:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
הממשק הקדמי עדיין קורא `response.delta.content` — **אין צורך בשינויים בממשק הקדמי**.

> **תובנה מרכזית**: מבנה ההזרמה של Responses API (`event.type` + `event.delta`) שונה מהותית מזה של Chat Completions (`chunk.choices[0].delta.content`). אבל החוזה בין השרת לממשק הקדמי הוא שלכם להגדיר. התאימו את פלט השרת לציפיות הקיימות של הממשק הקדמי.

## רצף אירועי ההזרמה

כאשר `stream: true`‎, ה־API פולט אירועים לפי הסדר הבא:
1. `response.created` – אובייקט התגובה אותחל
2. `response.in_progress` – יצירת הפלט החלה
3. `response.output_item.added` – פריט הפלט נוצר
4. `response.content_part.added` – חלק התוכן החל
5. `response.output_text.delta` – מקטעי טקסט (– כמה מקטעים, בכל אחד יש `delta: string`)
6. `response.output_text.done` – יצירת הטקסט הסתיימה
7. `response.content_part.done` – חלק התוכן הסתיים
8. `response.output_item.done` – פריט הפלט הסתיים
9. `response.completed` – התגובה כולה הושלמה

להזרמת טקסט בסיסית, צריך לטפל רק ב־ `response.output_text.delta` (עבור מקטעי טקסט) וב־ `response.completed` (עבור סיום).

## טיפול בשגיאות הזרמה באפליקציות אינטרנט

בעת הזרמה באפליקציית אינטרנט, עטפו את האיטרציה האסינכרונית בתוך `try/except` והחזירו שגיאות כ־JSON כדי שהממשק הקדמי יוכל להציג אותן בצורה נוחה (למשל, הגבלת קצב או כשלים זמניים):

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

> **למה זה חשוב**: Azure OpenAI מחזיר `429 Too Many Requests` בעת הגבלת קצב. ללא `try/except`, תגובת ההזרמה מסתיימת בלי הודעה. עם זאת, הממשק הקדמי מקבל `{"error": "Too Many Requests"}` ויכול להציג בקשה לנסות שוב.

## סוגי אירועי הזרמה (ערכת ה־SDK של Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## מבנה השיחה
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

## טיפול בשגיאת מסנן התוכן

מבנה גוף השגיאה השתנה מ־Chat Completions ל־Responses API.

לפני (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

אחרי (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

הבדלים מרכזיים:
- `innererror` המעטפת **הוסרה** — פרטי מסנן התוכן נמצאים כעת ברמה העליונה של `error.body`.
- `content_filter_result` (יחיד) → `content_filters` (מערך רבים) המכיל `content_filter_results` (רבים) בתוך כל רשומה.
- כל רשומה ב־ `content_filters` כוללת `blocked`, `source_type`, וכן `content_filter_results` פרטים לכל קטגוריה (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

מבנה מלא של גוף שגיאת מסנן התוכן ב־Responses API:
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

## העברת HTTP גולמית (requests/httpx)

אם האפליקציה קוראת ישירות ל־REST של Azure OpenAI במקום להשתמש ב־SDK:

לפני (Chat Completions):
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

אחרי (Responses API):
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

> **הערה**: `output_text` הוא מאפיין נוחות בערכת ה־SDK של Python של אובייקט `Response` . לתגובת JSON גולמית של REST אין שדה `output_text` ברמה העליונה — הטקסט נמצא ב־ `output[0].content[0].text`.

## שיחה מרובת תורות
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

שיחה מרובת תורות עם תוכן מטיפוס מוגדר (מפורשת `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### ריבוי תורות באמצעות `previous_response_id` (חלופה)

במקום לנהל בעצמכם את מערך השיחה, אפשר לשרשר תגובות
בצד השרת באמצעות `previous_response_id`. ה־API מאחסן כל תגובה ו־
מוסיף אוטומטית את התורות הקודמים בתחילת הבקשה.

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

**מתי להשתמש בכל אפשרות:**

| גישה | יתרונות | חסרונות |
|---|---|---|
| `input` מערך (ידני) | שליטה מלאה בהיסטוריה; אפשר לקצר או/לסכם; אין צורך באחסון בצד השרת (`store=False`) | יותר קוד; אתם מנהלים את המערך |
| `previous_response_id` | קוד פשוט יותר; שרשור אוטומטי | דורש `store=True` (ברירת מחדל); השיחה מאוחסנת בצד השרת; אי אפשר לשנות את ההיסטוריה בין תורות |

> **הערת העברה:** רוב האפליקציות שמשתמשות ב־Chat Completions כבר מנהלות מערך הודעות משלהן, ולכן מעבר ל־ `input` מערך הוא העברה ישירה יותר ביחס של 1:1. השתמשו ב־ `previous_response_id` בקוד חדש או כשאין צורך לשנות את היסטוריית השיחה.

## מודלי reasoning מסדרת O (o1, o3-mini, o3, o4-mini)

למודלים מסדרת O יש מגבלות ייחודיות על פרמטרים בעת מעבר ל־Responses API.

### מיפוי פרמטרים עבור סדרת O

| Chat Completions (סדרת O) | Responses API | הערות |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | הגדירו ערך גבוה (4096+) — אסימוני reasoning נכללים במגבלה |
| `reasoning_effort` | `reasoning.effort` | השאירו ללא שינוי אם קיים (נמוך/בינוני/גבוה) |
| `temperature` | הסירו או הגדירו ל־ `1` | סדרת O מקבלת רק `1` |
| `top_p` | הסירו | לא נתמך בסדרת O |
| `seed` | הסירו | לא נתמך ב־Responses API |

### סדרת O — לפני/אחרי

לפני (Chat Completions עם סדרת O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

אחרי (Responses API):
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

> **הערה**: מודלים מסדרת O עשויים לאגור פלט במהלך ה־reasoning לפני שהם פולטים הפרשי טקסט. ההזרמה עדיין פועלת, אך האירוע הראשון `response.output_text.delta` עשוי להגיע לאחר עיכוב ארוך יותר מאשר במודלי GPT.

## גישה לאסימוני reasoning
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

> **חשוב**: השתמשו ב־ `max_output_tokens=1000` (ולא ב־50–200) כדי להביא בחשבון את תהליך ה־reasoning הפנימי של מודלי reasoning. המודל משתמש באסימוני reasoning באופן פנימי לפני יצירת הפלט הסופי.

## פלט מובנה — JSON Schema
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

## שימוש בכלים

- הגדירו פונקציות ב־ `tools` עם **המבנה השטוח של Responses API** — `name`, `description`ו־ `parameters` ברמה העליונה (ולא בתוך `function`).
- כשהמודל מבקש להפעיל כלי, הפעילו אותו באפליקציה וכללו את תוצאת הכלי בבקשה הבאה בתור `function_call_output` פריט בתוך `input`.
- שמרו על סכמות מינימליות; אמתו את הקלט לפני ההפעלה.
- בעת שימוש ב־ `strict: true`כל המאפיינים חייבים להופיע ב־ `required` ו־ `additionalProperties: false` הוא חובה.

> **⚠️ `pydantic_function_tool()` אינו תואם**: ה־ `openai.pydantic_function_tool()` עוזר עדיין יוצר את המבנה המקונן הישן של Chat Completions (`{"type": "function", "function": {"name": ...}}`). אל תשתמשו בו עם `responses.create()`. הגדירו סכמות כלים באופן ידני או כתבו מעטפת שתשטח את הפלט.

### מבנה הגדרת כלי

ה־Responses API משתמש במבנה כלים **שטוח** — `name`, `description`, `parameters` המפתחות הם ברמה העליונה (ולא מקוננים תחת `function`).

**לפני (Chat Completions — מקונן):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**אחרי (Responses API — שטוח):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

דוגמה מלאה:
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

עם `strict: true` (אכיפת סכמה):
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

### מחזור הלוך ושוב של קריאת כלי (הפעלה והחזרת תוצאות)

כשהמודל מבקש קריאה לכלי, השתמשו בפריטי `response.output` ‏+ `function_call_output` — **ולא בדפוס של** Chat Completions `role: assistant` + `role: tool` .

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

### דוגמאות few-shot לקריאות לכלים

בעת מתן דוגמאות few-shot לקריאות לכלים ב־ `input`השתמשו ב־ `function_call` וב־ `function_call_output` פריטים. המזהים חייבים להתחיל ב־ `fc_`.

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

## קלט תמונה

טיפוס פריטי תוכן של תמונה משתנה מ־ `image_url` ל־ `input_image`, וכתובת ה־URL משתנה מאובייקט מקונן למחרוזת שטוחה.

### קלט תמונה — לפני (Chat Completions)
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

### קלט תמונה — אחרי (Responses API, כתובת URL)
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

### קלט תמונה — אחרי (Responses API, Base64)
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

> **שינויים מרכזיים**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (אובייקט מקונן) → `"image_url": "..."` (מחרוזת שטוחה — כתובת HTTPS או `data:image/...;base64,...` URI של נתונים), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) העברה

**בדקו תחילה את גרסת MAF שלכם** — תהליך ההעברה תלוי בשאלה אם אתם משתמשים ב־MAF 1.0.0 ומעלה או בגרסת בטא שלפני 1.0.0/או בגרסת rc.

כדי לבדוק: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0 ומעלה (agent-framework-openai >= 1.0.0)

ב־MAF 1.0.0 ומעלה, `OpenAIChatClient` **כבר משתמש ב־Responses API** — אין צורך בהעברה.

אם בסיס הקוד משתמש ב־ `OpenAIChatCompletionClient` (הישן, שמשתמש ב־ `chat.completions.create`)החליפו אותו ב־ `OpenAIChatClient`:

לפני:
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

אחרי:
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

### MAF לפני 1.0.0 (גרסאות בטא/וגרסאות rc)

ב־MAF שלפני 1.0.0, `OpenAIChatClient` השתמש ב־Chat Completions. שדרגו ל־ `agent-framework-openai>=1.0.0` שבו `OpenAIChatClient` משתמש ב־Responses API כברירת מחדל.

> **הערה**: ה־ `Agent`, `MCPStreamableHTTPTool`ושאר ממשקי ה־API של MAF נשארים ללא שינוי — משתנים רק ייבוא מחלקת הלקוח והיצירה שלה.

## LangChain (`langchain-openai`) העברה

הוסיפו את `use_responses_api=True` ל־ `ChatOpenAI()`. עדכנו גם את הגישה לתוכן ההודעה מ־ `.content` ל־ `.text`.

לפני:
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

אחרי:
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

> **שינויים מרכזיים**: (1) `use_responses_api=True` בבנאי, (2) `.content` → `.text` בהודעות התגובה.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->