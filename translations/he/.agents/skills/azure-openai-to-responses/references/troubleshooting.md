# פתרון בעיות, טבלת סיכונים ונקודות שכדאי להיזהר מהן

## פתרון בעיות של שגיאות 400

| שגיאה | תיקון |
|-------|-----|
| `missing_required_parameter: tools[0].name` | הגדרת הכלי משתמשת בפורמט המקונן הישן של Chat Completions | שטחו מ־ `{"type": "function", "function": {"name": ...}}` ל־ `{"type": "function", "name": ..., "parameters": ...}` — שם, תיאור ופרמטרים צריכים להופיע ברמה העליונה |
| `unknown_parameter: input[N].tool_calls` | תוצאות של כלים בתורות מרובות משתמשות בפורמט הישן של Chat Completions | החליפו את `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` ב־ `response.output` פריטים + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` חסר `required` מערך | כאשר `strict: true`כל המאפיינים חייבים להיות רשומים ב־ `required` וגם `additionalProperties: false` צריך להיות מוגדר |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` חסר `additionalProperties: false` | הוסיפו `"additionalProperties": false` לאובייקט הפרמטרים |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call למזהה יש תחילית שגויה | מזהי קריאות לפונקציות חייבים להתחיל ב־ `fc_` (לדוגמה, `fc_example1`)ולא ב־ `call_` |
| `missing_required_parameter: text.format.name` | הוסיפו `"name"` מפתח למילון הפורמט (לדוגמה, `"name": "Output"`) |
| `invalid_type: text.format` | ודאו ש־ `text.format` הוא מילון עם `type`, `name`, `strict`, `schema` מפתחות — ולא מחרוזת |
| `invalid input content type` | השתמשו ב־ `input_text`/`output_text` בסוגי תוכן במקום ב־Chat `text` |
| `invalid input content type` (תמונה) | תוכן תמונה עדיין משתמש ב־ `"type": "image_url"` | שנו ל־ `"type": "input_image"` |
| `Expected object, got string` ב־ `image_url` | `image_url` הוא עדיין אובייקט מקונן `{"url": "..."}` | שטחו למחרוזת רגילה: `"image_url": "https://..."` או `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` עבור `max_output_tokens` | המינימום הוא **16** ב־Azure OpenAI. השתמשו ב־50 ומעלה לבדיקות, וב־1000 ומעלה לסביבת ייצור. |
| `429 Too Many Requests` במהלך הזרמת הנתונים | הוגבלה קצב הבקשות. עטפו את הזרמת הנתונים ב־ `try/except`, העבירו JSON של שגיאה לממשק הקדמי וממשו השהיה הדרגתית/ניסיון חוזר. |
| `KeyError: 'innererror'` במקרה של שגיאת סינון תוכן | מבנה גוף השגיאה של מסנן התוכן השתנה ב־Responses API | ב־Chat Completions נעשה שימוש ב־ `error.body["innererror"]["content_filter_result"]`; ב־Responses API נעשה שימוש ב־ `error.body["content_filters"][0]["content_filter_results"]` (ברבים, בתוך מערך). כתבו מחדש את כל הגישות ל־ `innererror` . |

---

## טבלת סיכוני הגירה

| תסמין | טעות סבירה | תיקון |
|---------|---------------|-----|
| ריק `output_text` / תגובה קטועה | `max_output_tokens` נמוך מדי עבור מודלי reasoning | הגדירו ל־ `max_output_tokens=1000` או יותר — אסימוני reasoning נכללים במגבלה |
| `400 invalid_type: text.format` | הועבר `response_format` מחרוזת במקום `text.format` מילון | השתמשו ב־ `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` ב־ `/openai/v1/responses` | שגוי `base_url` — חסרה הסיומת `/openai/v1/` הסיומת | ודאו ש־ `base_url=f"{endpoint}/openai/v1/"` (מסתיים בלוכסן) |
| `401 Unauthorized` לאחר מעבר ל־ `OpenAI()` | `api_key` לא הוגדר או שספק האסימון לא הועבר כראוי | עבור EntraID: `api_key=token_provider` (הפונקציה הניתנת לקריאה). עבור מפתח API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| המודל מחזיר `deployment not found` | `model` הפרמטר אינו תואם לשם הפריסה שלכם ב־Azure | השתמשו ב־ `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — זהו שם הפריסה, ולא שם המודל |
| `json.loads(resp.output_text)` מעלה `JSONDecodeError` | הסכמה לא נאכפת או שהמודל אינו תומך ב־JSON קשיח | ודאו ש־ `"strict": True` נכלל בסכמה, ובדקו שהמודל תומך בפלט מובנה |
| הזרמת נתונים אינה מפיקה אירועי `delta` אירועים | בדיקת סוג אירוע שגוי | סננו לפי `event.type == "response.output_text.delta"`, ולא לפי אירועי Chat מסוג `chat.completion.chunk` |
| `400` שגיאה בקלט תמונה לאחר ההגירה | סוג תוכן התמונה לא עודכן | שנו את `"type": "image_url"` → `"type": "input_image"` ואת השטחה של `"image_url": {"url": "..."}` → `"image_url": "..."` (מחרוזת רגילה) |
| קריאות הכלים נכנסות ללולאה אינסופית | חסרה תוצאת כלי בבקשת ההמשך `input` | לאחר הפעלת כלי, הוסיפו פריט `{"type": "function_call_output", "call_id": ..., "output": ...}` אל `input` בבקשה הבאה |
| `temperature` שגיאה עם GPT-5 או מודלים מסדרת o | ערך מפורש של `temperature` שאינו 1 | הסירו את `temperature` או הגדירו ל־ `1` עבור מודלים מסדרת GPT-5 ו־o (o1, o3-mini, o3, o4-mini) |
| `top_p` שגיאה עם מודלים מסדרת o | `top_p` אינו נתמך | הסירו את `top_p` בעת שימוש במודלים מסדרת o |
| `max_completion_tokens` לא מזוהה | שימוש בפרמטר ייחודי ל־Azure | החליפו את `max_completion_tokens` ב־ `max_output_tokens`. הגדירו ל־4096 ומעלה עבור מודלים מסדרת o (אסימוני reasoning נכללים במגבלה). |
| ריק/פלט קטוע ממודלים מסדרת o | `max_output_tokens` נמוך מדי | מודלים מסדרת o משתמשים באסימוני reasoning פנימיים. הגדירו ל־ `max_output_tokens=4096` או יותר — לא ל־500–1000. |
| `400 integer_below_min_value` עבור `max_output_tokens` | ערך נמוך מ־16 | Azure OpenAI אוכף ערך מינימלי של `max_output_tokens >= 16`. השתמשו ב־50 ומעלה לבדיקות עשן, וב־1000 ומעלה לסביבת ייצור. |
| `429 Too Many Requests` באמצע הזרמת הנתונים | הוגבלה קצב הבקשות על ידי Azure OpenAI | הזרם נקטע בשקט ללא טיפול בשגיאות. עטפו תמיד את `async for event in await coroutine:` ב־ `try/except` והעבירו `{"error": str(e)}` לממשק הקדמי. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | הדייר שגוי או שלא בוצעה כניסה | העבירו את `tenant_id=os.getenv("AZURE_TENANT_ID")` במפורש. הריצו את `azd auth login --tenant <tenant-id>` באופן מקומי. |
| `404 Not Found` שימוש ב־GitHub Models (`models.github.ai`) | GitHub Models אינו תומך ב־Responses API | הסירו לחלוטין את מסלול הקוד של GitHub Models. השתמשו ב־Azure OpenAI, OpenAI או בנקודת קצה מקומית תואמת (לדוגמה, Ollama עם תמיכה ב־Responses). |
| MAF `OpenAIChatCompletionClient` עדיין משתמש ב־Chat Completions | שימוש בלקוח MAF מדור קודם בגרסה 1.0.0 ומעלה | ב־MAF 1.0.0 ומעלה, `OpenAIChatClient` משתמש ב־Responses API כברירת מחדל. החליפו את `OpenAIChatCompletionClient` ב־ `OpenAIChatClient`. עבור גרסאות קודמות ל־1.0.0, שדרגו ל־ `agent-framework-openai>=1.0.0`. |
| סוכן LangChain מחזיר תוצאה ריקה או נכשל עם קריאות לכלים | `ChatOpenAI` אינו משתמש ב־Responses API | הוסיפו את `use_responses_api=True` אל `ChatOpenAI(...)`. שנו גם את `.content` → `.text` בהודעות התגובה. |
| `KeyError: 'innererror'` במטפל השגיאות של מסנן התוכן | מבנה גוף השגיאה השתנה ב־Responses API | כתבו מחדש את `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. ה־ `innererror` מעטפת הוסרה; פרטי מסנן התוכן נמצאים כעת במערך ברמה העליונה עם `content_filters` מערך `content_filter_results` (ברבים) בתוך כל רשומה. |
| קריאת HTTP גולמית אל `/openai/deployments/.../chat/completions` מחזירה 404 | נקודת הקצה הישנה של Chat Completions ב־REST | כתבו מחדש את כתובת ה־URL ל־ `/openai/v1/responses`. שנו את גוף הבקשה: `messages` → `input`, הוסיפו את `max_output_tokens` + `store: false`, הסירו את `api-version` פרמטר השאילתה. שנו את פענוח התגובה: `choices[0].message.content` → `output[0].content[0].text` (הערה: `output_text` הוא מאפיין נוחות של SDK ואינו מופיע ב־JSON הגולמי של REST). |

---

## נקודות שכדאי להיזהר מהן

1. אם השתמשתם בעבר ב־Chat Completions לניהול מצב השיחה, נהלו את המצב בעצמכם במפורש באמצעות Responses.
2. העדיפו את `max_output_tokens` על פני הגרסה מדור קודם של `max_tokens`.
3. בעת מעבר ל־ `gpt-5`, ודאו ש־ `temperature` אינו מצוין או מוגדר ל־ `1`.
4. החליפו את Chat `content[].type: "text"` ב־Responses `content[].type: "input_text"` עבור קלט משתמש/וקלט מערכת.
5. עבור `text.format`, ספקו מילון מתאים (לדוגמה, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), ולא מחרוזת רגילה.
6. הפרמטר `seed` אינו נתמך ב־Responses; הסירו אותו מהבקשות.
7. **Reasoning**: כללו את `reasoning` רק אם הקוד המקורי כבר השתמש בו. אל תוסיפו את `reasoning` לקריאות API שלא כללו אותו — מודלים רבים שאינם מודלי reasoning אינם תומכים בפרמטר הזה.
8. **`max_output_tokens` הגדרת מגבלות**: עבור מודלי reasoning (GPT-5-mini, GPT-5, מודלים מסדרת o), השתמשו ב־ `max_output_tokens=4096` או יותר — לא ב־50–1000. המודל משתמש באסימוני reasoning פנימיים לפני יצירת הפלט הגלוי; מגבלות נמוכות מדי גורמות לתגובות קטועות או ריקות.
9. **מודלים מסדרת o `max_completion_tokens`**: אם הקוד המקורי השתמש ב־ `max_completion_tokens` (הפרמטר הייחודי ל־Azure עבור מודלים מסדרת o), החליפו אותו ב־ `max_output_tokens`. Responses API אינו מקבל את `max_completion_tokens`.
10. **מודלים מסדרת o `reasoning_effort`**: אם הקוד המקורי משתמש ב־ `reasoning_effort` (נמוך/בינוני/גבוה), העבירו אותו ל־ `reasoning={"effort": "<value>"}` בקריאת Responses API.
11. **עיכוב בהזרמת נתונים ממודלים מסדרת o**: מודלים מסדרת o מבצעים reasoning פנימי לפני יצירת הפלט. בעת הזרמת נתונים, צפו לעיכוב ממושך יותר לפני `response.output_text.delta` האירוע הראשון. זה תקין — המודל מבצע reasoning ואינו תקוע.
9. **`_azure_ad_token_provider` הוסר**: `AsyncOpenAI` / `OpenAI` אין להם מאפיין `_azure_ad_token_provider` . בדיקות או קוד שניגשים למאפיין הזה ייכשלו עם `AttributeError`. ספק האסימונים מועבר בתור `api_key` ואי אפשר לבדוק אותו באובייקט הלקוח.
10. **קובצי תמונת מצב / וקובצי golden**: אם חבילת הבדיקות משתמשת בבדיקות תמונת מצב, **כל** קובצי תמונת המצב שמכילים את מבני הזרמת הנתונים של Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, וכן הלאה,) צריך לעדכן לצורה החדשה של Responses. קל לפספס זאת, והדבר גורם לכישלון של בדיקות תמונת המצב.
11. **נתיב ה־monkeypatch של המוק**: יעד ה־monkeypatch משתנה מ־ `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (או `Responses.create` עבור מצב סינכרוני). שימוש בנתיב הישן אינו עושה דבר בשקט — המוק לא יירט את הקריאה, והבדיקות יפנו ל־API האמיתי או ייכשלו.
12. **`input` לא `messages`**: פונקציות מוק חייבות לקרוא את `kwargs.get("input")` ולא את `kwargs.get("messages")`. Responses API משתמש ב־ `input` עבור היסטוריית השיחה.
13. **שמות משתני סביבה**: Azure Identity SDK משתמש ב־ `AZURE_CLIENT_ID` (ולא ב־ `AZURE_OPENAI_CLIENT_ID`) עבור `ManagedIdentityCredential(client_id=...)`. שנו את השם בבדיקות, `.env` בקבצים, בהגדרות האפליקציה וב־Bicep/של התשתית.
14. **`max_output_tokens` המינימום הוא 16**: Azure OpenAI דוחה ערכים נמוכים מ־16 עם `400 integer_below_min_value`. השתמשו ב־ `50` לבדיקות עשן, וב־ `1000`ומעלה לסביבת ייצור. ל־ `max_tokens` הישן לא הייתה מגבלה מינימלית כזאת.
15. **`tenant_id` עבור `AzureDeveloperCliCredential`**: כאשר משאב Azure OpenAI נמצא בדייר אחר, אתם **חייבים** להעביר את `tenant_id` במפורש — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. בלעדיו, פרטי הכניסה משתמשים בשקט בדייר הלא נכון ומחזירים `401`.
16. **מגבלות קצב מתבטאות אחרת בהזרמת נתונים**: ב־Chat Completions, שגיאת 429 בדרך כלל מנעה את תחילת הזרם. בהזרמת נתונים של Responses API, שגיאת 429 עלולה להתרחש **באמצע הזרם** — האיטרטור האסינכרוני מעלה חריגה. עטפו תמיד את לולאת הזרמת הנתונים ב־ `try/except` והעבירו שורת JSON של שגיאה כדי שהממשק הקדמי יוכל לטפל בה כראוי.
17. **טיפול בשגיאות בהזרמת נתונים הוא חובה באפליקציות אינטרנט**: התבנית `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` חיונית. בלעדיה, זרם ה־SSE/של JSONL נקטע בשקט בכל שגיאה בצד השרת, והממשק הקדמי נתקע.
18. **הגדרות הכלים חייבות להשתמש בפורמט שטוח**: Responses API מצפה ל־ `{"type": "function", "name": ..., "parameters": ...}` — ולא למבנה המקונן של Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. זו שגיאת ההגירה הנפוצה ביותר בקוד שמפעיל פונקציות.
19. **`pydantic_function_tool()` אינו תואם**: המסייע `openai.pydantic_function_tool()` עדיין יוצר את הפורמט המקונן הישן. אל תשתמשו בו עם `responses.create()`. הגדירו את סכמות הכלים ידנית או שטחו את הפלט.
20. **תוצאות הכלים משתמשות ב־ `function_call_output`, ולא ב־ `role: tool`**: לאחר הפעלת כלי, יש להוסיף `{"type": "function_call_output", "call_id": ..., "output": ...}` — ולא את `{"role": "tool", "tool_call_id": ..., "content": ...}`. בבקשת הכלי של העוזר, יש להשתמש ב־ `messages.extend(response.output)` — ולא במילון `{"role": "assistant", "tool_calls": [...]}` ידני.
21. **`strict: true` מחייב `required` + `additionalProperties: false`**: בעת שימוש ב־ `strict: true` בכלי, יש לכלול כל מאפיין במערך ה־ `required` וגם ה־ `additionalProperties` חייב להיות `false`. היעדר של אחד מהם גורם לשגיאת 400.
22. **למזהי קריאות פונקציה יש קידומות ספציפיות**: בעת העברת דוגמאות few-shot מסוג `function_call` יש למקם ב־ `input`השדה `id` צריך להתחיל ב־ `fc_` והשדה `call_id` צריך להתחיל ב־ `call_` (לדוגמה, `"id": "fc_example1", "call_id": "call_example1"`). שימוש בקידומת הישנה של Chat Completions עבור `call_` עבור `id` נדחה.
23. **GitHub Models אינו תומך ב־Responses API**: אם לאפליקציה יש נתיב קוד של GitHub Models (`base_url` המצביע אל `models.github.ai` או `models.inference.ai.azure.com`), יש להסיר אותו לחלוטין. אין נתיב לשדרוג — יש לעבור ל־Azure OpenAI, ל־OpenAI או לנקודת קצה מקומית תואמת.
24. **מבנה גוף התגובה של שגיאת מסנן התוכן השתנה**: בשגיאות Chat Completions נעשה שימוש בצורה `error.body["innererror"]["content_filter_result"]` (ביחיד)בשגיאות Responses API נעשה שימוש בצורה `error.body["content_filters"][0]["content_filter_results"]` (ברבים, בתוך מערך). המפתח `innererror` גישה ישירה אליו בקוד `innererror` תגרום לשגיאה `KeyError` בזמן הריצה — קל לפספס זאת במהלך ההעברה, כי הדבר מופיע רק כאשר מסנן התוכן מופעל בפועל. יש לחפש תמיד את `innererror` במהלך ההעברה.
25. **יש לשכתב קריאות HTTP גולמיות: כתובת URL + גוף הבקשה**: אפליקציות שפונות ישירות ל־Azure OpenAI REST (דרך `requests`, `httpx`, `aiohttp`) באמצעות `/openai/deployments/{name}/chat/completions?api-version=...` צריכות לעבור ל־ `/openai/v1/responses`גוף הבקשה משתמש ב־ `input` במקום ב־ `messages`דורש `max_output_tokens` ו־ `store`, ופרמטר ה־ `api-version` טקסט גוף התשובה נמצא ב־ `output[0].content[0].text` — **ולא ב־** `output_text`, שהוא מאפיין נוחות של SDK שאינו קיים ב־JSON הגולמי של REST.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->