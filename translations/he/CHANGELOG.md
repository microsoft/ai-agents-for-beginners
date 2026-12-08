# יומן שינויים

כל השינויים החשובים בקורס **סוכני AI למתחילים** מתועדים בקובץ זה.

## [פורסם] — 2026-12-07

### נוסף

- **הנחיות לכניסה ל-Azure באמצעות חשבון אישי** ב[הגדרת הקורס](./00-course-setup/README.md), כולל בחירת דייר, הצמדה אופציונלית של דייר, גישה לפרויקט Foundry, אימות ההגדרה ופתרון בעיות אימות.
- **דוגמאות פעילות של סוכן הנחיות Foundry ושל מעטפת Copilot** בשיעור 02, לצד הנחיות המשוות בין סוכני הנחיות, סוכנים מתארחים וסוגי סוכנים אחרים של Microsoft.
- **תלויות A2A מרוחקות אופציונליות** ב[שיעור 11](./11-agentic-protocols/README.md), מופרדות מההתקנה הרגילה של הקורס, מכיוון שמחברת תהליך העבודה שלה מדגימה שיתוף פעולה בתוך התהליך.
- **תוקנה דוגמת הנסיעות המקבילית בשיעור 08**, כך שהמתכנן פועל באופן עצמאי, כל תשובה מוזרמת מתויגת במזהה המבצע שלה, והמדריך תואם לגרף הפיצול של המחברת ומסביר מתי להשתמש בתלות סדרתית.

### שונה

- **רועננו סקירת הקורס והנחיות הלמידה** בקובץ README הראשי וב[מדריך הלימוד](./STUDY_GUIDE.md), תוך הבהרת מסלולי Foundry, Azure OpenAI ישיר וספק מקומי, וקישור לדרישות הקדם של השיעורים.
- **האימות במחברות Python של Agent Framework המגובות ב-Foundry תוקנן** לאישורי Azure CLI, עם אפשרות לציון דייר ובדיקות מקדימות שימושיות. לא נכללו הגדרות Azure פעילות או אישורים.
- **עודכנו הגרסאות המקובעות של תלויות ה-SDK כברירת מחדל** ותועדו בנפרד מתאם A2A האופציונלי וה-SDK האופציונלי ב-`11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **שרת MCP של שיעור 11 הועבר ל-API של MCP SDK 2.x `MCPServer`**, לקוח ישיר עבור `streamable_http_client` רוענן, וקבוצת התלויות של MCP 1.x עבור הדגמת Chainlit בודדה. דוגמת הפרוטוקול מדגימה התקדמות ובקשת מידע ללא הודעות דגימה או רישום ביומן שהשרת יוזם, והוצאו משימוש.
- **תוקנו הנחיות ההרשאה לבדיקת smoke** כך שישתמשו ב-Foundry Agent Consumer עבור זהות עומס העבודה ולא בתפקיד Foundry User של המפתח.

### אימות ומגבלות

- קבוצות התלויות הנוכחיות של תיקיית השורש ושל Chainlit המבודד נפתרו בהצלחה באמצעות `pip install --dry-run`; אינדקסי החבילות שפורסמו אישרו שגרסאות Agent Framework, Azure ו-MCP המקובעות עדכניות.
- שש בדיקות של מאגר האירועים MCP עברו בהצלחה. הרצת אינטגרציה בלולאה המקומית עם MCP SDK 2.3.0 הציגה את הכלים, קיבלה בקשת מידע, הפעילה את כל שלושת כלי השרת וקיבלה קריאות חוזרות של התקדמות; גם גרף הנסיעות המקבילי עבר בהצלחה ב-Agent Framework Core 1.26.0 באמצעות סוכני בדיקה מקומיים.
- אימות חי מוקדם יותר כיסה עשר מחברות Python מרכזיות של Agent Framework ואת דוגמאות סוכן ההנחיות והמעטפת של שיעור 02, וחמש בדיקות ממוקדות של אימות עברו בהצלחה. הוא קדם לרענון התלויות הנוכחי ואינו מוכיח שכל המחברות פועלות עם הגרסאות המקובעות הנוכחיות.
- זוג החבילות האופציונלי של A2A עבר בדיקות תלויות ובניית לקוח מקומית. יכולת פעולה הדדית של A2A מרוחק לא נבדקה.
- כניסה באמצעות חשבון אישי, הפעלה של Foundry מתארח, הרצות מחברת המגובות ב-Azure, תהליך העבודה של חיבור Bing בשיעור 08 ופריסה של סוכן מתארח לא נבדקו בזמן אמת; תהליך העבודה של שיעור 08 תורגל באמצעות סוכני בדיקה מקומיים.
- לא נוספו הגדרות פרויקט או אישורים פעילים, וקובצי התרגום לא שונו.

## [פורסם] — 2026-12-02

### נוסף

- **סקירה כללית של סוגי הסוכנים של Microsoft** ב[שיעור 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): טבלאות השוואה בין סוכני Microsoft 365 Copilot הצהרתיים ומבוססי מנוע מותאם אישית לבין סוכני Microsoft Foundry מסוג הנחיות, הנחיות מבוססות קול וסוכנים מתארחים; הנחיות זמן ריצה למעטפת Microsoft Copilot (תצוגה מקדימה); מדריך לבחירה ושלוש שאלות לבדיקת ידע.
- **קישורים בין שיעורים** מ[שיעור 01](./01-intro-to-ai-agents/README.md), [שיעור 14](./14-microsoft-agent-framework/README.md) ו[שיעור 16](./16-deploying-scalable-agents/README.md), וכן קישורים להנדסת הקשר ולזיכרון בשיעורים 12 ו-13.

### שונה

- **ההנחיות לגבי השירות בשיעור 02** משתמשות כעת ב-Microsoft Foundry Agent Service (לשעבר Azure AI Agent Service), מסירות את האמירה הגורפת על תצוגה מקדימה ציבורית, מבדילות בין מחסנית V2 של הקורס לבין דוגמאות SDK מדור קודם של thread/run ומקשרות לתיעוד עדכני.
- **ההנחיות לגבי אירוח בשיעור 16** מבחינות כעת בין בעלות על תזמור בסוכן מתארח לבין תזמור המנוהל על ידי Foundry בסוכן הנחיות. מעטפת Microsoft Copilot בתצוגה מקדימה אינה מומלצת לעומסי עבודה בסביבת ייצור.
- **תיקונים בהתאם למקורות העדכניים** כוללים את Work IQ Dev Tools כמסלול המומלץ לפיתוח מקצועי של תרחישים נתמכים של סוכנים הצהרתיים ב-Microsoft 365, וכן את האפשרות של Copilot Studio ליצור סוכן המופעל באמצעות מעטפת מתוך סוכן עם מעטפת רגילה.

### הערות ומגבלות ידועות

- תהליכי עבודה הצהרתיים של Foundry (תצוגה מקדימה) יצאו משימוש ב-**1 בדצמבר 2026**; הסקירה הכללית מפנה לתזמור מבוסס קוד באמצעות Microsoft Agent Framework ולהנחיות הגירה.
- המקורות נבדקו ב-**2 בדצמבר 2026**. דוגמאות הקוד, המחברות, התלויות וה-CI לא השתנו. קובצי התרגום והתמונות המתורגמות יטופלו על ידי Co-op Translator לאחר המיזוג.

## [פורסם] — 2026-07-14

מהדורה זו מעבירה את הקורס משני מודלים שיצאו לאחרונה משימוש, מעבירה את מחברות השיעורים הנותרות ל-API היציב של Microsoft Agent Framework ומאמתת את מחברות Python מול פריסה פעילה של Microsoft Foundry.

### שונה

- **המעבר ממודלים שיצאו משימוש (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** גם `gpt-4.1` וגם `gpt-4.1-mini` יצאו כעת משימוש (תאריך הפרישה שפורסם: **14 באוקטובר 2026**). כל האזכורים בקורס (מסמכים, `.env.example`, מחברות ודוגמאות של Python/.NET) הוחלפו ב-`gpt-5-mini`, שאינו יוצא משימוש. דוגמת ניתוב המודלים בשיעור 16 שומרת על ההבחנה בין מודל קטן לגדול באמצעות `gpt-5-nano` (קטן) ו-`gpt-5-mini` (גדול). קובצי צד שלישי שסופקו כחלק מהמאגר ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), טקסט היסטורי של GitHub Models והערות היכולות של המיומנות `azure-openai-to-responses` הושארו ללא שינוי במכוון.
- **מחברת העברת השליטה של שיעור 14 הועברה ל-API היציב.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) משתמשת כעת ב-`agent_framework.orchestrations.HandoffBuilder` עם `.with_start_agent(...)`, הזרמה מבוססת `HandoffAgentUserRequest.create_response(...)` ו-`event.type`, ו-`FoundryChatClient` (במקום הסמלים `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` שהוסרו, מתקופת טרום גרסה 1.0).
- **מחברת האדם בלולאה של שיעור 14 הועברה ל-API היציב.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) משהה כעת את הפעולה באמצעות `ctx.request_info(...)` + `@response_handler` (במקום `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` שהוסרו), נבנית באמצעות `WorkflowBuilder(start_executor=..., output_executors=[...])`, מפיקה פלט מובנה דרך `default_options={"response_format": ...}` ומשתמשת בתשובה מתוסרטת כדי שהמחברת תרוץ ללא השגחה (ללא `input()` חוסם).
- **הגדרת סביבה** ([.env.example](../../.env.example)): שמות פריסת המודלים שונו ל-`gpt-5-mini`; נוספו `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (ניתוב בשיעור 16) וכן `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` שהיה חסר קודם (שימוש בדפדפן בשיעור 15).
- **תלויות** ([requirements.txt](../../requirements.txt)): הגרסאות של `agent-framework`, `agent-framework-foundry` ו-`agent-framework-openai` קובעו ל-`~=1.10.0` כדי ליצור קבוצת גרסאות עקבית שאומתה (גרסה 1.11.0 כוללת שינויים ניסיוניים ששוברים תאימות בממשקים שבהם משתמשים השיעורים האלה).

### הערות ומגבלות ידועות

- **אומת מול Microsoft Foundry פעיל.** מחברות Python הורצו ללא ממשק משתמש באמצעות `nbconvert` מול פרויקט Microsoft Foundry המשתמש ב-`gpt-5-mini` (וב-`gpt-5-nano` לניתוב בשיעור 16). יש לפרוס בפרויקט שלכם מודלים מקבילים שאינם יוצאים משימוש; המחברות קוראות את שם הפריסה מתוך `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **שיעורים מסוימים עדיין דורשים משאבים נוספים.** שיעור 05 זקוק ל-Azure AI Search; תהליך העבודה לביסוס ב-Bing בשיעור 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) זקוק לחיבור Bing ולכלים מתארחים של Microsoft Foundry Agent Service; שיעור 13 (Cognee) ושיעור 17 (Foundry Local) זקוקים לסביבות זמן ריצה משלהם.

## [פורסם] — 2026-07-13

מהדורה זו מוסיפה שני שיעורים חדשים שמשלימים את מסלול הפריסה — הגדלת היקף הסוכנים עד ל-Microsoft Foundry והקטנתו עד לתחנת עבודה יחידה — וכן צינור לבדיקת smoke, ניווט מרוענן בקורס, מיומנויות חדשות ללומדים ומיתוג מעודכן.

### נוסף

- **שיעור 16 — פריסת סוכנים ניתנים להרחבה באמצעות Microsoft Foundry.** שיעור חדש [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ומחברת להפעלה [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb), לבניית סוכן תמיכת לקוחות לסביבת ייצור (כלים, RAG, זיכרון, ניתוב מודלים, מטמון תגובות, אישור אנושי, שער הערכה ומעקב OpenTelemetry), עם תרשימי Mermaid לפיתוח/פריסה/זמן ריצה, בדיקת ידע, מטלה ואתגר.
- **שיעור 17 — יצירת סוכני AI מקומיים באמצעות Foundry Local ו-Qwen.** שיעור חדש [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ומחברת [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb), לבניית עוזר הנדסי מלא שרץ במכשיר עצמו (קריאה לפונקציות Qwen באמצעות Foundry Local, כלי קבצים בארגז חול, RAG מקומי עם Chroma ו-MCP מקומי אופציונלי), עם תרשימים לעבודה מקומית בלבד / RAG מקומי / קריאה לכלים, בדיקת ידע, מטלה ואתגר.
- **צינור לבדיקת smoke.** תהליך עבודה חדש של [בדיקת Smoke ל-AI](https://github.com/marketplace/actions/ai-smoke-test) בקובץ [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml), לצד קטלוגים לכל שיעור תחת [tests/](./tests/README.md) עבור הסוכנים הניתנים לפריסה בשיעורים 01, 04, 05 ו-16, עם קובץ README אינדקס שממפה כל קטלוג לשיעור שלו ולשם הסוכן המתארח. לשיעור 16 נוסף סעיף "אימות סוכן שנפרס באמצעות בדיקות Smoke"; לשיעורים 01/04/05 נוסף קישור אופציונלי לבדיקת smoke.
- **מיומנויות ללומדים.** מיומנויות Agent חדשות תחת `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (אריזת ההנחיות של שיעורים 16 ו-17) ו-[testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (כיצד לאמת את דוגמאות המחברות מול התקנת Microsoft Foundry / Azure OpenAI פעילה).
- **כלי להרצת אימות מחברות.** קובץ חדש [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) שמריץ כל מחברת Python ללא ממשק משתמש באמצעות `nbconvert` ומדפיס מטריצת PASS/FAIL (וגם `results.json`). הוא מזהה אוטומטית את שורש המאגר ואת Python, מחריג כברירת מחדל מחברות שאינן חלק מהקורס (`.venv`, `site-packages`, `translations`, נכסי תבניות של מיומנויות) ומחברות `.NET`, ותומך ב-`-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` וב-`-Python`.
- **ניווט בקורס.** נוספו קישורים לשיעור הקודם/הבא בשיעורים 11–15 (שבהם היו חסרים קודם) כדי שכל הקורס יקושר ברצף 00 → 18 בשני הכיוונים.
- **תמונות ממוזערות חדשות.** נוספו תמונות ממוזערות לשיעורים 16 ו-17, וכן תמונה חברתית מרועננת למאגר [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (כעת מציגה את שני השיעורים החדשים ואת כתובת ה-URL `aka.ms/ai-agents-beginners`).
- **תלויות** ([requirements.txt](../../requirements.txt)): נוספו `foundry-local-sdk` ו-`chromadb` עבור שיעור 17.

### שונה

- **טבלת השיעורים ב-[README.md](./README.md) הראשי**: השיעורים 16 ו-17 מקשרים כעת לתוכן שלהם (קודם הוצג בהם "בקרוב"); תמונת המאגר עודכנה ל-`repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: השיעורים 16 ו-17 נוספו למדריך לפי שיעורים ולמסלולי הלמידה, וכן נוסף סעיף "אימות סוכנים שנפרסו באמצעות בדיקות Smoke".
- **[AGENTS.md](./AGENTS.md)**: מספר השיעורים והתיאור עודכנו (00–18), נוסף סעיף אימות באמצעות בדיקות smoke, ונוספו דוגמאות לשמות דוגמאות בשיעורים 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: הקישור "השיעור הקודם" מפנה כעת לשיעור 17 (קודם הפנה לשיעור 15), ובכך משלים את הרצף.
- **הפניות למודלים סטנדרטיים במודלים שאינם מיועדים להוצאה משימוש.** הוחלפו כל ההפניות ל־`gpt-4o` / `gpt-4o-mini` לאורך הקורס (מסמכים, `.env.example`, מחברות ודוגמאות ב־Python/.NET) ב־`gpt-4.1-mini` — `gpt-4o` (כל הגרסאות) יוצא משימוש ב־2026. דוגמת ניתוב המודלים בשיעור 16 שומרת על הבחנה בין מודל קטן לגדול באמצעות `gpt-4.1-mini` (קטן) ו־`gpt-4.1` (גדול). מחברות Python בוחרות כעת את המודל מתוך משתני סביבה (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) במקום לציין שם מודל ישירות בקוד.

### הערות ומגבלות ידועות

- **הרשאות לבדיקת עשן.** יש להגדיר את סודות Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ולהקצות לזהות עומס העבודה את התפקיד **Foundry Agent Consumer** בכל סוכן יעד, או ברמת הפרויקט כשבודקים כמה סוכנים. זהות תהליך העבודה אינה זקוקה לתפקיד **Foundry User** של המפתח. ראו [tests/README.md](./tests/README.md).
- **שיעור 17 זמין להרצה מקומית בלבד.** אין לו נקודת קצה של Foundry Responses, ולכן פעולת בדיקת העשן אינה רלוונטית; יש לאמת אותו באמצעות הרצת המחברת בתחנת העבודה שלכם.

## [הופץ] — 2026-07-06

מהדורה זו מעבירה את הקורס ל־**Azure OpenAI Responses API**, מאחדת את שמות המוצרים תחת **Microsoft Foundry** ו־**Microsoft Agent Framework (MAF)**, מוציאה משימוש את GitHub Models, מעדכנת גרסאות SDK ומוסיפה תוכן חדש על מודלים מקומיים ואירוח מסגרות עבודה אחרות ב־Foundry.

### נוסף

- **מיומנות הגירה** — הותקנה מיומנות הסוכן [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (מתוך [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) תחת `.agents/skills/`, כולל חומרי העזר שלה וסקריפט הסריקה.
- **Foundry Local (הרצת מודלים במכשיר)** — נוסף סעיף חדש בשם "ספק חלופי: Foundry Local" ב־[00-course-setup/README.md](./00-course-setup/README.md), העוסק בהתקנה (`winget` / `brew`), ב־`foundry model run`, ב־`foundry-local-sdk` ובחיבור `FoundryLocalManager` אל Microsoft Agent Framework באמצעות `OpenAIChatClient`.
- **אירוח סוכני LangChain / LangGraph ב־Microsoft Foundry** — נוסף סעיף חדש ב־[14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md), לצד דוגמה שניתן להריץ [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) המשתמשת ב־`langchain-azure-ai[hosting]` וב־`ResponsesHostServer` (פרוטוקול `/responses`), ומבוססת על [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — נוסף סעיף חדש בשם "דוגמה מהעולם האמיתי: Microsoft Project Opal" ב־[15-browser-use/README.md](./15-browser-use/README.md), המציג את Opal כסוכן ארגוני לשימוש במחשב ומקשר אותו למושגי הקורס (אדם בלולאה, אמון/אבטחה, תכנון, מיומנויות).
- **דוגמת Python שנייה לשיעור 02** — נוספה [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (ראו "שינויים" — הוסבה ממחברת Semantic Kernel הקודמת) וקישור אליה נוסף בקובץ README של השיעור.
- נוסף סעיף **מודלים וספקים** ל־[STUDY_GUIDE.md](./STUDY_GUIDE.md).

### שינויים

- **Chat Completions → Responses API (Python).** דוגמאות שקראו למודל ישירות הוסבו מ־Chat Completions ל־Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), באמצעות לקוח `OpenAI` מול נקודת הקצה היציבה של Azure OpenAI `/openai/v1/` (ללא `api_version`). הדוגמאות שהושפעו כוללות:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ההדרכה המלאה על קריאות לפונקציות (סכמת הכלי הותאמה לפורמט Responses, ותוצאות הכלים מוחזרות בתור `function_call_output`, `max_output_tokens` וכן הלאה).
- **GitHub Models → Azure OpenAI.** ‏GitHub Models הוצא משימוש (הוצאתו משימוש מתוכננת ל־**יולי 2026**) ואינו תומך ב־Responses API. כל נתיבי הקוד של GitHub Models הוסבו ל־Azure OpenAI / Microsoft Foundry בדוגמאות Python ו־.NET:
  - Python: מחברות תהליכי העבודה של שיעור 08 (`01`–`03`), שיעור 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: ‏`01`–`04`, ‏`07`, ‏`08` ‏`*-dotnet-agent-framework.cs` יחד עם מסמכי `.md` הנלווים, ומחברות/`.md` של תהליכי העבודה ב־dotNET בשיעור 08 (`01`–`03`) משתמשים כעת ב־`AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` עם `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** ‏`02-semantic-kernel.ipynb` הקודם נכתב מחדש לשימוש ב־Microsoft Agent Framework עם Azure OpenAI (Responses API) ושמו שונה ל־`02-python-agent-framework-azure-openai.ipynb`.
- **אחידות בשימוש ב־`FoundryChatClient` + `as_agent`.** קובצי README וקוד במחברות שהפנו אל `AzureAIProjectAgentProvider` הותאמו לדפוס המקובל שבו נעשה שימוש בשיעור 01 ובדוגמאות של המסגרת עצמה: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` עם `provider.as_agent(...)`. העדכון בוצע בקובצי README ובמחברות של שיעורים 02–14 (לדוגמה, זיכרון בשיעור 13, כל מחברות שיעור 14, ‏`11-agentic-protocols/code_samples/github-mcp/app.py`).
- **שמות מוצרים.** השמות עודכנו בכל התוכן באנגלית:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (ללא שינוי: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" ושמות משתני סביבה.)
- **תלויות** ([requirements.txt](../../requirements.txt)):
  - נקבעו גרסאות עבור `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - נקבעה גרסה עבור `openai>=1.108.1` (הגרסה המזערית הנדרשת ל־Responses API).
  - הוסר `azure-ai-inference` (שימש רק את דוגמאות GitHub Models שהוסבו).
- **הגדרת סביבה** ([.env.example](../../.env.example)): הוסרו משתני GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); נוספו `AZURE_OPENAI_ENDPOINT`, ‏`AZURE_OPENAI_DEPLOYMENT` ו־`AZURE_OPENAI_API_KEY` אופציונלי; השמות עודכנו בהתאם ל־Microsoft Foundry.
- **מסמכים** — עודכנו [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) ו־[STUDY_GUIDE.md](./STUDY_GUIDE.md) בהתאם לשינויים שלעיל (משתני סביבה להגדרה, קטע קוד לאימות, הנחיות לספקים ושמות).

### הוסר

- הוסרו מסמכי ההצטרפות ל־GitHub Models והוראות הגדרת משתני הסביבה שלהם ממסמכי ההגדרה (הוחלפו ב־Azure OpenAI / Microsoft Foundry).

### אבטחה / פרטיות (ניקוי לקראת שיתוף ציבורי)

- נמחקו פלטי הרצה ממחברות Jupyter שחשפו **מזהה מנוי של Azure** אמיתי, שמות של קבוצת משאבים / משאבים ומזהה חיבור Bing, וכן **נתיבי קבצים מקומיים ושמות משתמשים** של מפתחים, בקבצים הבאים:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- אומת שלא נותרו מפתחות API, אסימונים, מזהי מנויים או נתיבים אישיים בתוכן באנגלית שבמעקב (ההפניות ל־`GITHUB_TOKEN` שנותרו הן לאסימון GitHub Actions בתהליכי העבודה ול־PAT של שרת GitHub MCP בהגדרת שיעור 11 — שניהם לגיטימיים ואינם קשורים ל־GitHub Models).

### הערות ומגבלות ידועות

- **לא הורצו/קומפלו.** אלו דוגמאות לימודיות שעודכנו כדי להתאים לממשקי API ולשמות הנכונים; הן לא הורצו מול משאבי Azure פעילים, ודוגמאות .NET לא קומפלו בסביבה זו. יש לאמת אותן מול פריסת Microsoft Foundry / Azure OpenAI שלכם.
- **פריסת המודל חייבת לתמוך ב־Responses API.** יש להשתמש בפריסה כגון `gpt-4.1-mini`, ‏`gpt-4.1` או מודל `gpt-5.x`. מודלים ישנים יותר תומכים בפונקציונליות הליבה של Responses, אך לא בכל התכונות.
- **גרסת מסגרת הסוכנים.** הדוגמאות מיועדות לגרסת MAF העדכנית ביותר (`>=1.10.0`). הקריאה המקובלת ליצירת סוכן היא `client.as_agent(...)`; ממשקי ה־API אומתו מול התיעוד שפורסם עבור המסגרת ומול גרסה מותקנת. אם אתם מקבעים גרסה אחרת, ודאו שהשיטות זמינות (`as_agent` לעומת `create_agent`).
- **מחברת 04 של תהליך העבודה בשיעור 08** משאירה בכוונה את `AzureAIAgentClient` (מתוך `agent-framework-azure-ai`), משום שהיא משתמשת בכלים מתארחים של Microsoft Foundry Agent Service (עיגון Bing, מפרש קוד); היא כבר מבוססת על Responses.
- **פריסת ברירת המחדל של .NET.** שתי דוגמאות של תהליכי עבודה ב־dotNET בשיעור 08 ציינו קודם לכן מודל מסוים ישירות בקוד; כעת הן משתמשות כברירת מחדל ב־`AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). אם דוגמה מסתמכת על קלט רב־מודלי/ראייה, יש להגדיר את `AZURE_OPENAI_DEPLOYMENT` למודל מתאים.
- **Foundry Local** חושף נקודת קצה **Chat Completions** תואמת ל־OpenAI ומיועד לפיתוח מקומי; יש להשתמש ב־Azure OpenAI / Microsoft Foundry כדי לקבל את מלוא התכונות של Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->