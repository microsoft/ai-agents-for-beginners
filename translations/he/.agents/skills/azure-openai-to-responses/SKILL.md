---
name: azure-openai-to-responses
license: MIT
---
# העברת אפליקציות Python מ-Azure OpenAI Chat Completions ל-Responses API

> **הנחיות מחייבות — יש לפעול בדיוק לפיהן**
>
> מיומנות זו מעבירה בסיסי קוד Python המשתמשים ב-Azure OpenAI Chat Completions
> ל-Responses API המאוחד. יש לפעול לפי ההוראות האלה במדויק.
> אין לאלתר מיפויי פרמטרים או להמציא מבני API.

---

## מתי להפעיל

יש להפעיל את המיומנות כשהמשתמש רוצה:
- להעביר אפליקציית Python מ-Chat Completions ל-Responses API
- לשדרג את השימוש ב-Python OpenAI SDK לצורת ה-API העדכנית מול Azure OpenAI
- להכין קוד Python למודלים GPT-5 ומעלה שדורשים Responses ב-Azure
- לעבור מ- `AzureOpenAI`/`AsyncAzureOpenAI` ללקוח הסטנדרטי של `OpenAI`/`AsyncOpenAI` עם נקודת הקצה v1
- לתקן אזהרות על הוצאה משימוש הקשורות לבנאים של `AzureOpenAI` או `api_version`

---

## ⚠️ תאימות מודלים — יש לבדוק תחילה

> **לפני ההעברה, יש לוודא שפריסת Azure OpenAI תומכת ב-Responses API.**

### 1. בדיקת עשן לפריסה (המהירה ביותר)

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

> **הערה**: `max_output_tokens` כולל ערך **מינימלי של 16** ב-Azure OpenAI. ערכים הנמוכים מ-16 מחזירים שגיאת 400. לבדיקות עשן יש להשתמש בערך 50 ומעלה.

אם מוחזרת שגיאת 404, מודל הפריסה עדיין אינו תומך ב-Responses — יש לבדוק את ההפניה שלהלן או לפרוס מחדש עם מודל נתמך.

### 2. בדיקת המודלים הזמינים באזור שלך (מומלץ)

יש להפעיל את כלי תאימות המודלים המובנה כדי לראות אילו מודלים באזור הספציפי שלך תומכים ב-Responses API:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

הכלי שולח שאילתה בזמן אמת ל-Azure ARM ומציג מטריצת תאימות — אילו מודלים תומכים ב-Responses, בפלט מובנה, בכלים וכן הלאה. השתמשו ב- `--filter gpt-5.1,gpt-5.2` כדי לצמצם את התוצאות או ב- `--json` לצורכי סקריפטים.

### 3. הפניה מלאה לתמיכה במודלים

- **שאילתה בזמן אמת**: `python migrate.py models` (ראו לעיל — ספציפי לאזור ותמיד מעודכן)
- **עיון בזמינות**: [טבלת סיכום מודלים וזמינות לפי אזור](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **מדריך התחלה מהירה והנחיות**: **https://aka.ms/openai/start**

### ⚠️ מגבלות של מודלים ישנים

> **אזהרה**: מודלים ישנים (כאלה שקדמו ל- `gpt-4.1`) עשויים שלא לתמוך באופן מלא בכל התכונות של Responses API.
>
> מגבלות ידועות של מודלים ישנים:
> - **`reasoning` הפרמטר**: אינו נתמך במודלים רבים שאינם מודלי reasoning. יש להעביר את `reasoning` רק אם הוא כבר הופיע בקוד המקורי.
> - **`seed` הפרמטר**: אינו נתמך כלל ב-Responses API — יש להסיר אותו מכל הבקשות.
> - **פלט מובנה באמצעות `text.format`**: מודלים ישנים עשויים שלא לאכוף `strict: true` סכמות JSON באופן אמין.
> - **תזמור כלים**: מודלים GPT-5 ומעלה מתזמרים קריאות לכלים כחלק מתהליך reasoning פנימי. מודלים ישנים יותר עדיין פועלים עם Responses, אך חסרה להם האינטגרציה העמוקה הזו.
> - **מגבלות טמפרטורה**: בעת מעבר ל- `gpt-5`, יש להשמיט את temperature או להגדיר אותו ל- `1`. למודלים ישנים אין מגבלה כזו.

### מודלי reasoning מסדרת O (o1, o3-mini, o3, o4-mini)

למודלים מסדרת O יש מגבלות פרמטרים ייחודיות. בעת העברת אפליקציות המיועדות למודלים מסדרת O:

- **`temperature`**: חייב להיות `1` (או מושמט). מודלים מסדרת O אינם מקבלים ערכים אחרים.
- **`max_completion_tokens` → `max_output_tokens`**: אפליקציות שמשתמשות ב- `max_completion_tokens` הספציפי ל-Azure חייבות לעבור ל- `max_output_tokens`. יש להגדיר ערכים גבוהים (4096+) מכיוון שאסימוני reasoning נספרים במסגרת המגבלה.
- **`reasoning_effort`**: אם האפליקציה משתמשת ב- `reasoning_effort` (נמוך/בינוני/גבוה), יש להשאיר אותו — Responses API תומך בפרמטר הזה עבור מודלים מסדרת O.
- **התנהגות הזרמה**: מודלים מסדרת O עשויים לאגור את הפלט עד להשלמת ה-reasoning, ורק אז לפלוט אירועי text delta. הזרמה עדיין פועלת, אך ה- `response.output_text.delta` הראשון עשוי להגיע בעיכוב ארוך יותר מאשר במודלי GPT.
- **`top_p`**: אינו נתמך במודלים מסדרת O — יש להסיר אותו אם הוא מופיע.
- **שימוש בכלים**: מודלים מסדרת O תומכים בכלים באמצעות Responses API בדומה למודלי GPT, אך איכות תזמור קריאות הכלים משתנה בין המודלים.

**פעולה — הודעה יזומה על המודל**: בשלב הסריקה, יש לבדוק לאיזה מודל האפליקציה מכוונת (שמות פריסות, משתני סביבה, תצורה). אם המודל קדם ל- `gpt-4.1` (לא gpt-4.1 ומעלה), יש ליידע את המשתמש ביוזמתך:
- ההעברה תעבוד עבור טקסט בסיסי, צ'אט, הזרמה וכלים במודל הנוכחי שלהם.
- מודלים חדשים יותר (`gpt-5.1`, `gpt-5.2`) מציעים תזמור כלים משופר, אכיפה של פלט מובנה, reasoning וזמינות בין אזורים.
- כדאי לשקול לשדרג את הפריסה כשיהיו מוכנים — הדבר אינו חוסם את ההעברה.

אין לחסום או לסרב לבצע העברה על סמך גרסת המודל. ההודעה היא למידע בלבד.

### GitHub Models אינו תומך ב-Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) אינו תומך ב-Responses API.**

אם בבסיס הקוד יש מסלול קוד עבור GitHub Models (יש לחפש `base_url` שמכוון אל `models.github.ai` או `models.inference.ai.azure.com`), **ולהסיר אותו לחלוטין** במהלך ההעברה. Responses API דורש Azure OpenAI, ‏OpenAI או נקודת קצה מקומית תואמת (למשל Ollama עם תמיכה ב-Responses).

פעולה במהלך הסריקה:
- יש לסמן להסרה כל מסלול קוד של GitHub Models.

---

## העברת מסגרות עבודה

אפליקציות רבות משתמשות במסגרות עבודה ברמה גבוהה יותר מעל OpenAI. בעת העברתן, ה-API של המסגרת עצמה משתנה — ולא רק הקריאות הבסיסיות ל-OpenAI.

### Microsoft Agent Framework (MAF)

**תחילה יש לבדוק את גרסת MAF** — ההעברה תלויה בשאלה אם אתם משתמשים ב-MAF 1.0.0 ומעלה או בגרסת בטא שקדמה ל-1.0.0/rc.

#### MAF 1.0.0 ומעלה (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **כבר משתמש ב-Responses API** — אין צורך בהעברה. אם בסיס הקוד משתמש בגרסה הישנה של `OpenAIChatCompletionClient` (שמשתמשת ב- `chat.completions.create`), יש להחליף אותה ב- `OpenAIChatClient`.

| לפני | אחרי |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

כדי לבדוק את הגרסה: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### גרסאות MAF שקדמו ל-1.0.0 (בטא/גרסאות rc)

בגרסאות MAF שקדמו ל-1.0.0, `OpenAIChatClient` השתמש ב-Chat Completions. יש לשדרג ל- `agent-framework-openai>=1.0.0` שבה `OpenAIChatClient` משתמשת כברירת מחדל ב-Responses API.

אין צורך בשינויים אחרים — ממשקי ה-API של `Agent` והכלים נשארים ללא שינוי.

### LangChain (`langchain-openai`)

יש להוסיף את `use_responses_api=True` ל- `ChatOpenAI()`. כמו כן, יש לעדכן את הגישה לתגובה מ- `.content` ל- `.text`.

| לפני | אחרי |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

לדוגמאות קוד מלאות של לפני/ואחרי, ראו את [cheat-sheet.md](./references/cheat-sheet.md).

---

## הנחיות להעברת צד הלקוח

> **Responses API הוא עניין של צד השרת.** יש להעביר את ה-backend של Python; חוזה ה-HTTP של צד הלקוח צריך להישאר ללא שינוי, אלא אם ה-backend הוא העברת נתונים פשוטה — במקרה כזה, כדאי לשקול לאמץ את מבנה הבקשה של Responses כדי לבטל שכבת תרגום. אם צד הלקוח קורא ישירות ל-OpenAI באמצעות מפתח לקוח, יש להעביר תחילה את הקריאות האלה ל-backend.

### `@microsoft/ai-chat-protocol` הוצאה משימוש

החבילה `@microsoft/ai-chat-protocol` של npm הוצאה משימוש ויש להחליפה ב- [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). אם נתקלים בה בקוד צד הלקוח:

1. יש להחליף את תג הסקריפט של CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. יש להסיר את `AIChatProtocolClient` המופע (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. יש להחליף את `client.getStreamedCompletion(messages)` בקריאה ישירה ל- `fetch()` אל נקודת הקצה של הזרמה ב-backend.
4. יש להחליף את `for await (const response of result)` ב- `for await (const chunk of readNDJSONStream(response.body))`.
5. יש לעדכן את הגישה למאפיינים מ- `response.delta.content` / `response.error` ל- `chunk.delta.content` / `chunk.error`.

---

## מטרות

- למנות את כל נקודות הקריאה ב-Python שמשתמשות ב-Chat Completions או ב-Completions הישן מול Azure OpenAI.
- להציע תוכנית העברה וסדר פעולות לבסיס הקוד של Python.
- להחיל שינויים בטוחים ומינימליים כדי לעבור ל-Responses API.
- לעדכן את הקוראים כך שיצרכו את סכמת הפלט של Responses; אין ליצור עטיפות לתאימות לאחור.
- להריץ בדיקות/ובדיקות lint; לתקן תקלות פשוטות שנגרמו בעקבות ההעברה.
- להכין ערכות שינויים קטנות וקלות לבדיקה ולספק סיכום סופי עם הבדלים (אין לבצע commit).

---

## כללי הגנה

- יש לשנות קבצים רק בתוך סביבת העבודה של git. לעולם אין לכתוב מחוץ לה.
- אין לשמר שכבות shim לתאימות לאחור; יש להעביר את הקוד לצורת ה-API החדשה.
- אין להשאיר הערות מעבר/מיושנות או קובצי גיבוי.
- יש לשמר את סמנטיקת ההזרמה אם נעשה בה שימוש קודם; אחרת, יש להשתמש במצב שאינו זורם.
- יש לבקש אישור לפני הרצת פקודות או קריאות רשת אם מצב האישור מופעל.
- אין להריץ `git add`/`git commit`/`git push`; יש ליצור שינויים בקובצי סביבת העבודה בלבד.

---

## שלב 0: העברת לקוח Azure OpenAI (דרישה מוקדמת)

אם בסיס הקוד משתמש ב- `AzureOpenAI` או בבנאים של `AsyncAzureOpenAI` , יש לעבור תחילה לבנאים הסטנדרטיים של `OpenAI` / `AsyncOpenAI` . הבנאים הספציפיים ל-Azure הוצאו משימוש ב- `openai>=1.108.1`.

### למה להשתמש בנתיב API מסוג v1?

נקודת הקצה החדשה של `/openai/v1` משתמשת בלקוח הסטנדרטי של `OpenAI()` במקום ב- `AzureOpenAI()`, אינה דורשת פרמטר `api_version` ופועלת באופן זהה ב-OpenAI וב-Azure OpenAI. אותו קוד לקוח יישאר תואם לעתיד — אין צורך בניהול גרסאות.

### שינויים עיקריים

| לפני | אחרי |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | להסיר לחלוטין |

### רשימת בדיקה לניקוי

- יש להסיר את `api_version` הארגומנט מבניית הלקוח.
- יש להסיר את משתני הסביבה של `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` מ- `.env`, מהגדרות האפליקציה ומקובצי תשתית Bicep/.
- יש לשנות את השם של `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` ב- `.env`, בהגדרות האפליקציה, בתשתית Bicep/ובנתוני בדיקה (בהתאם למוסכמה הסטנדרטית של Azure Identity SDK).
- יש לוודא ש- `openai>=1.108.1` ב- `requirements.txt` או ב- `pyproject.toml`.

### העברת משתני סביבה

| משתנה סביבה ישן | פעולה | הערות |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **להסיר את** | אין צורך ב- `api_version` בעת שימוש בנקודת קצה v1 |
| `AZURE_OPENAI_API_VERSION` | **להסיר את** | כמו לעיל |
| `AZURE_OPENAI_CLIENT_ID` | **לשנות את השם של** → `AZURE_CLIENT_ID` | מוסכמה סטנדרטית של Azure Identity SDK עבור `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **להשאיר** | עדיין נחוץ עבור יצירת `base_url` החיבור |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **להשאיר** | משמש כ- `model` פרמטר ב- `responses.create` |
| `AZURE_OPENAI_API_KEY` | **להשאיר** | משמש כ- `api_key` לאימות באמצעות מפתח |

לדוגמאות קוד להגדרת הלקוח (סינכרוני, אסינכרוני, EntraID, מפתח API, ריבוי דיירים), ראו את [cheat-sheet.md](./references/cheat-sheet.md).

---

## שלב 1: איתור נקודות קריאה מדור קודם

יש להריץ את הסקריפט [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) כדי למצוא את כל נקודות הקריאה שדורשות העברה:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

לחלופין, יש להריץ את החיפושים האלה ידנית — כל התאמה היא יעד להעברה:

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

### כללי אצבע (איתור ושכתוב)

- **לקוח Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **בנאים של לקוח Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **כלים**: יש להמיר הגדרות של כלים מסוג function-calling מהמבנה המקונן (`{"type": "function", "function": {"name": ...}}`) למבנה השטוח של Responses (`{"type": "function", "name": ...}`); יש להשתמש ב- `tool_choice`; יש להחזיר את תוצאות הכלים כפריטי `{"type": "function_call_output", "call_id": ..., "output": ...}` items (ולא כ- `{"role": "tool", ...}`).
- **סבבים הלוך ושוב של כלים**: כאשר המודל מחזיר קריאות לפונקציות, הוסף `response.output` פריטים לשיחה (לא מילון ידני `{"role": "assistant", "tool_calls": [...]}` dict), ואז הוסף `function_call_output` פריטים עבור כל תוצאה.
- **דוגמאות כלים מסוג few-shot**: אם השיחה כוללת דוגמאות מקודדות קשיחות של קריאות לכלים, המר אותן ל `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` פריטים. המזהים חייבים להתחיל ב- `fc_`.
- **`pydantic_function_tool()`**: המסייע הזה עדיין יוצר את הפורמט המקונן הישן ואינו **תואם** ל- `responses.create()`. החלף בהגדרות כלים ידניות או בעוטף שמשטח את המבנה.
- **רב-תורי**: שמור את היסטוריית השיחה באפליקציה; העבר תורות קודמים באמצעות `input` פריטים.
- **עיצוב**: החלף את השדה העליון של Chat `response_format` ב- `text.format` ב-Responses. הצורה הקנונית: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **פריטי תוכן**: החלף את Chat `content[].type: "text"` ב-Responses `content[].type: "input_text"` עבור תורות המשתמש/והמערכת.
- **פריטי תוכן של תמונות**: החלף את Chat `content[].type: "image_url"` ב-Responses `content[].type: "input_image"`. השדה `image_url` משתנה מאובייקט מקונן `{"url": "..."}` למחרוזת שטוחה. לעיון בדף העזר בדוגמאות של לפני/ואחרי.
- **מאמץ ההסקה**: **העבר רק `reasoning` אם הוא כבר קיים בקוד המקורי**.
- **טיפול בשגיאות מסנן התוכן**: מבנה גוף השגיאה השתנה. Chat Completions השתמש ב- `error.body["innererror"]["content_filter_result"]` (יחיד); ממשק ה-API של Responses משתמש ב- `error.body["content_filters"][0]["content_filter_results"]` (צורת הרבים, בתוך מערך). קוד שניגש אל `innererror` יגרום לשגיאה `KeyError`. כתוב אותו מחדש כך שישתמש בנתיב החדש.
- **קריאות HTTP גולמיות**: אם האפליקציה קוראת ישירות ל-REST API של Azure OpenAI (באמצעות `requests`, `httpx`, וכן הלאה.) תוך שימוש ב- `/openai/deployments/{name}/chat/completions?api-version=...`כתוב מחדש ל- `/openai/v1/responses`. גוף הבקשה משתנה: `messages` → `input`, הוסף `max_output_tokens` ו- `store: false`, הסר `api-version` פרמטר שאילתה. גוף התגובה משתנה: `choices[0].message.content` → `output[0].content[0].text` (הערה: `output_text` הוא מאפיין נוחות של SDK שאינו קיים ב-JSON הגולמי של REST).

---

## שלב 2: החלת ההעברה

### הערות להעברה (Chat Completions ← Responses)

- **למה להעביר**: Responses הוא ה-API המאוחד לטקסט, לכלים ולהזרמה; Chat Completions הוא ממשק מדור קודם. עם GPT-5, נדרש להשתמש ב-Responses כדי להשיג את הביצועים הטובים ביותר.
- **HTTP**: נקודת הקצה של Azure משתנה מ- `/openai/deployments/{name}/chat/completions` ל- `/openai/v1/responses`.
- **שדות**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` נשאר.
- **עיצוב**: `response_format` → `text.format` עם אובייקט תקין.
- **פריטי תוכן**: החלף את Chat `content[].type: "text"` ב-Responses `content[].type: "input_text"` עבור תורות המערכת/והמשתמש.
- **פריטי תוכן של תמונות**: החלף את Chat `content[].type: "image_url"` ב-Responses `content[].type: "input_image"`. שטח את השדה `image_url` מ- `{"image_url": {"url": "..."}}` ל- `{"image_url": "..."}` (מחרוזת פשוטה — כתובת URL מסוג HTTPS או `data:image/...;base64,...` URI של נתונים).

### טבלת מיפוי פרמטרים

| Chat Completions | ממשק ה-API של Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (מערך פריטים) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (אובייקט) |
| `temperature` | `temperature` (ללא שינוי) |
| `stop` | `stop` (ללא שינוי) |
| `frequency_penalty` | `frequency_penalty` (ללא שינוי) |
| `presence_penalty` | `presence_penalty` (ללא שינוי) |
| `tools` / קריאה לפונקציות | `tools` (ללא שינוי) |
| `seed` | **הסר** (לא נתמך) |
| `store` | `store` (מוגדר ל- `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (מחרוזת שטוחה) |

לדוגמאות קוד מלאות של לפני/ואחרי, ראו את [cheat-sheet.md](./references/cheat-sheet.md).

למידע על העברת תשתית הבדיקות (תצורות דמה, תמונות מצב, קביעות), ראו את [test-migration.md](./references/test-migration.md).

לפתרון בעיות, שגיאות ומכשולים נפוצים, ראו את [troubleshooting.md](./references/troubleshooting.md).

---

## שמירת נתונים ומצב

- הגדר את `store: false` בכל בקשות Responses.
- אל תסתמכו על מזהי הודעות קודמות או על הקשר המאוחסן בשרת; נהלו את המצב בצד הלקוח וצמצמו את המטא-נתונים למינימום.

---

## קריטריוני קבלה

### תנאי סף ברמת הקוד (כולם חייבים לעבור)

- [ ] אפס התאמות ל- `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` בקבצים שהועברו.
- [ ] אפס התאמות ל- `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — כל הבנאים משתמשים ב- `OpenAI`/`AsyncOpenAI` עם נקודת הקצה v1.
- [ ] אפס התאמות ל- `rg "models\.github\.ai|models\.inference\.ai\.azure"` — הוסרו נתיבי הקוד של GitHub Models.
- [ ] אפס התאמות ל- `rg "OpenAIChatCompletionClient"` — קוד MAF בגרסה 1.0.0 ומעלה משתמש ב- `OpenAIChatClient` (שמשתמש ב-API של Responses). בגרסאות שלפני 1.0.0, שדרגו ל- `agent-framework-openai>=1.0.0`.
- [ ] כל קריאות ה- `ChatOpenAI(...)` כוללות `use_responses_api=True`.
- [ ] אפס התאמות ל- `rg "choices\[0\]"` — כל הגישה לתגובות משתמשת ב- `resp.output_text` או בסכמת הפלט של Responses.
- [ ] אין `response_format` ברמה העליונה; כל הפלט המובנה משתמש ב- `text={"format": {...}}`.
- [ ] `openai>=1.108.1` וב- `azure-identity` בתוך `requirements.txt` או `pyproject.toml`; התלויות הותקנו מחדש.
- [ ] `store=False` מוגדר בכל קריאת `responses.create` .
- [ ] אין `api_version` בעת יצירת הלקוח; `AZURE_OPENAI_API_VERSION` הוסר מקובצי הסביבה ומהתשתית.

### תנאי סף לתשתית הבדיקות (כולם חייבים לעבור)

- [ ] אפס התאמות ל- `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] אפס התאמות ל- `rg "_azure_ad_token_provider" tests/` — הקביעות עודכנו לבדוק `isinstance(client, AsyncOpenAI)` או `base_url`.
- [ ] אפס התאמות ל- `rg "prompt_filter_results|content_filter_results" tests/` — הוסרו תצורות הדמה של מסננים ייחודיים ל-Azure.
- [ ] תצורות הדמה משתמשות ב- `kwargs.get("input")` ולא ב- `kwargs.get("messages")`.
- [ ] קובצי / תמונת מצב מעודכנים למבנה ההזרמה של Responses (ללא `choices[0]`, `function_call`, `logprobs`, וכן הלאה.).
- [ ] `pytest` עובר ללא כשלים לאחר עדכון כל הבדיקות.

### תנאי סף התנהגותיים (יש לאמת ידנית או באמצעות תשתית בדיקות)

- [ ] **השלמה בסיסית**: לא מוזרמת `responses.create` מחזירה תוכן שאינו ריק `output_text`.
- [ ] **התאמה להזרמה**: אם הקוד המקורי השתמש בהזרמה, הקוד שהועבר מזרים ומפיק `response.output_text.delta` אירועים עם מקטעי עדכון שאינם ריקים.
- [ ] **פלט מובנה**: אם משתמשים ב- `text.format` עם `json_schema`, `json.loads(resp.output_text)` הפעולה מצליחה ותואמת לסכמה.
- [ ] **לולאת קריאות לכלים**: אם נעשה שימוש בכלים, המודל מפיק קריאות לכלים, האפליקציה מבצעת אותן, והבקשה הבאה מחזירה תשובה סופית `output_text` (אין לולאה אינסופית).
- [ ] **התאמה אסינכרונית**: אם נעשה שימוש ב- `AsyncAzureOpenAI` , `AsyncOpenAI` פועל באופן שקול עם `await`.
- [ ] **שיעור שגיאות**: אין שגיאות 400 חדשות או/401/שגיאות 404 בהשוואה לקו הבסיס שלפני ההעברה.

### תוצרים

- הסיכום כולל את הקבצים שנערכו, ספירות לפני ואחרי של נקודות קריאה מדור קודם, ואת השלבים הבאים./ספירות של נקודות הקריאה מדור קודם לפני ואחרי
- השינויים הם עריכות בעץ העבודה בלבד (ללא ביצוע commit).

---

## דרישות לגרסת SDK

| חבילה | גרסה מינימלית |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | העדכנית ביותר (לאימות באמצעות EntraID) |

---

## מקורות

- [דף עזר — כל קטעי הקוד](./references/cheat-sheet.md)
- [העברת בדיקות — תצורות דמה, תמונות מצב, קביעות](./references/test-migration.md)
- [פתרון בעיות — שגיאות, טבלת סיכונים, מכשולים נפוצים](./references/troubleshooting.md)
- [detect_legacy.py — סורק אוטומטי](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [ערכת התחלה של Azure OpenAI](https://aka.ms/openai/start)
- [תיעוד Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [מחזור החיים של גרסאות Azure OpenAI API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [מסמך העזר של OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->