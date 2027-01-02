# יומן שינויים

כל השינויים המשמעותיים ב **AI Agents for Beginners** מתועדים בקובץ זה.

## [Released] — 2026-12-07

### נוסף

- **הנחיות לכניסה ל-Azure באמצעות חשבון אישי** ב [Course Setup](./00-course-setup/README.md), כולל בחירת דייר, הצמדה אופציונלית של דייר, גישה לפרויקט Foundry, אימות ההגדרות ופתרון בעיות אימות.
- **דוגמאות להרצה של סוכני prompt ב-Foundry ושל סביבת Copilot** בשיעור 02, לצד הנחיות המשוות בין סוכני prompt, סוכנים מתארחים וסוגים אחרים של סוכני Microsoft.
- **תלויות A2A מרוחקות אופציונליות** ב [שיעור 11](./11-agentic-protocols/README.md), מופרדות מהתקנת ברירת המחדל של הקורס, משום שמחברת זרימת העבודה שלה מדגימה שיתוף פעולה בתוך התהליך.
- **תיקון דוגמת הנסיעות המקבילות בשיעור 08** כך שהמתכנן יפעל באופן עצמאי, כל תשובה מוזרמת תסומן במזהה המבצע שלה, והמדריך יתאים לגרף הפיצול של המחברת ויסביר מתי להשתמש בתלות סדרתית.

### שונה

- **רענון סקירת הקורס והנחיות הלמידה** בקובץ README הראשי וב [Study Guide](./STUDY_GUIDE.md), תוך הבהרת המסלולים של Foundry, Azure OpenAI ישיר וספקים מקומיים, וקישור לדרישות המוקדמות של השיעורים.
- **אחידות בשיטות האימות של מחברות Python מבוססות Foundry של Python Agent Framework** באמצעות פרטי הכניסה של Azure CLI, עם אפשרות לציין דייר ובדיקות מקדימות שמספקות הנחיות מעשיות. לא נכללו הגדרות Azure פעילות או פרטי כניסה.
- **עדכון הנעיצות של תלויות ה-SDK כברירת מחדל** ותיעוד נפרד של מתאם A2A אופציונלי ושל ה-SDK שלו ב `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **העברת שרת MCP של שיעור 11 ל-MCP SDK 2.x `MCPServer` API**, ורענון הלקוח הישיר שלו עבור `streamable_http_client`, והפרדת קבוצת התלויות של MCP 1.x של הדגמת Chainlit. דוגמת הפרוטוקול מדגימה התקדמות ובקשת מידע מהמשתמש, ללא דגימה או התראות רישום ביומן ביוזמת השרת שהוצאו משימוש.
- **תיקון הנחיות ההרשאה לבדיקות עשן** כדי להשתמש ב-Foundry Agent Consumer עבור זהות העומס, ולא בתפקיד Foundry User של המפתח.

### אימות והגבלות

- קבוצות התלויות הנוכחיות של התיקייה הראשית ושל Chainlit המבודד נפתרו בהצלחה באמצעות `pip install --dry-run`; אינדקסים של חבילות שפורסמו אישרו שהגרסאות הנעוצות של Agent Framework, Azure ו-MCP הן העדכניות.
- שש בדיקות של מאגר אירועי MCP עברו. הרצת אינטגרציה בלולאה מקומית עם MCP SDK 2.3.0 הציגה את הכלים, קיבלה בקשת מידע מהמשתמש, הריצה את כל שלושת כלי השרת וקיבלה קריאות חוזרות של התקדמות; גם גרף הנסיעות המקביל עבר עם Agent Framework Core 1.26.0 באמצעות סוכני בדיקה מקומיים.
- אימות פעיל מוקדם יותר כיסה עשר מחברות ליבה של Python Agent Framework ואת דוגמאות סוכן ה-prompt וסביבת Copilot של שיעור 02, וחמש בדיקות אימות ממוקדות עברו. האימות קדם לרענון התלויות הנוכחי ואינו מוכיח שכל המחברות עוברות עם הנעיצות הנוכחיות.
- צמד החבילות האופציונלי של A2A עבר בדיקות תלויות ובנייה מקומית של לקוח. יכולת הפעולה ההדדית של A2A מרוחק לא נבדקה.
- כניסה באמצעות חשבון אישי, הרצה מתארחת ב-Foundry, הרצת מחברות שמבוססות על Azure, תהליך חיבור Bing של שיעור 08 ופריסה של סוכנים מתארחים לא נבדקו בסביבה פעילה; זרימת העבודה של שיעור 08 נוסתה עם סוכני בדיקה מקומיים.
- לא נוספו הגדרות פרויקט פעילות או פרטי כניסה, וקובצי התרגום לא שונו.

## [Released] — 2026-12-02

### נוסף

- **סקירה של סוגי הסוכנים של Microsoft** ב [שיעור 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): טבלאות השוואה בין סוכנים הצהרתיים של Microsoft 365 Copilot/סוכני מנוע מותאם אישית, ובין סוכני prompt, prompt מבוססי קול ומתארחים של Microsoft Foundry; סביבת Copilot של Microsoft (תצוגה מקדימה) הנחיות סביבת הריצה; מדריך לבחירה ושלוש שאלות לבדיקת ידע.
- **קישורים הדדיים** מ [שיעור 01](./01-intro-to-ai-agents/README.md), [שיעור 14](./14-microsoft-agent-framework/README.md), ו [שיעור 16](./16-deploying-scalable-agents/README.md), וכן קישורים להנדסת הקשר ולזיכרון בשיעורים 12 ו-13.

### שונה

- **הנחיות השירות של שיעור 02** משתמשות כעת ב-Microsoft Foundry Agent Service (שנקרא בעבר Azure AI Agent Service), מסירות את ההצהרה הגורפת שלפיה השירות נמצא בתצוגה מקדימה ציבורית, ומבחינות בין מחסנית V2 של הקורס לבין דוגמאות SDK מדור קודם של thread/ו-run, ומקשרות לתיעוד העדכני.
- **הנחיות האירוח של שיעור 16** מבחינות כעת בין ניהול התזמור של סוכן מתארח לבין תזמור שמנוהל על ידי Foundry בסוכן prompt. סביבת Copilot של Microsoft בתצוגה מקדימה אינה מומלצת לעומסי עבודה בסביבת ייצור.
- **תיקונים על סמך המקורות העדכניים** כוללים את Work IQ Dev Tools כמסלול המומלץ לכתיבת קוד עבור תרחישים נתמכים של סוכנים הצהרתיים ב-Microsoft 365, ואת האפשרות של Copilot Studio ליצור סוכן שמופעל באמצעות סביבת harness מתוך סוכן המשתמש ב-harness סטנדרטי.

### הערות והגבלות ידועות

- זרימות עבודה הצהרתיות של Foundry (בתצוגה מקדימה) הופסקו ב **1 בדצמבר 2026**; הסקירה מפנה לקוד תזמור מבוסס Microsoft Agent Framework ולהנחיות ההעברה.
- המקורות נבדקו ב **2 בדצמבר 2026**. דוגמאות הקוד, המחברות, התלויות וה-CI לא השתנו. קובצי התרגום והתמונות המתורגמות יטופלו על ידי Co-op Translator לאחר המיזוג.

## [Released] — 2026-07-14

במהדורה זו הקורס נוטש שני מודלים שהוצאו לאחרונה משימוש, מעביר את מחברות השיעורים שנותרו ל-API היציב של Microsoft Agent Framework, ומאמת את מחברות Python מול פריסה פעילה של Microsoft Foundry.

### שונה

- **הפסקת השימוש במודלים שהוצאו משימוש (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** גם `gpt-4.1` וגם `gpt-4.1-mini` נחשבים כעת למודלים שהוצאו משימוש (תאריך ההוצאה משימוש שפורסם **14 באוקטובר 2026**). הוחלפו כל האזכורים בקורס (בתיעוד, `.env.example`ובמחברות Python/ו-.NET ובדוגמאות) במודלים שאינם מיועדים להוצאה משימוש `gpt-5-mini`. דוגמת ניתוב המודלים בשיעור 16 שומרת על השוואה קטנה מול/גדול באמצעות `gpt-5-nano` (קטן) ו `gpt-5-mini` (גדול). קובצי צד שלישי שנכללו במאגר ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), טקסט היסטורי של GitHub Models והערות היכולות של המיומנות `azure-openai-to-responses` נותרו ללא שינוי במכוון.
- **העברת מחברת מסירת השליטה של שיעור 14 ל-API היציב.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) משתמשת כעת ב `agent_framework.orchestrations.HandoffBuilder` עם הזרמה מבוססת `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`והחלפת `FoundryChatClient` (הסמלים שהוסרו מגרסאות שלפני 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` סמלים).
- **העברת מחברת האדם בלולאה של שיעור 14 ל-API היציב.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) מושהית כעת באמצעות `ctx.request_info(...)` + `@response_handler` (במקום הרכיב שהוסר `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), נבנית באמצעות `WorkflowBuilder(start_executor=..., output_executors=[...])`, מפעילה פלט מובנה באמצעות `default_options={"response_format": ...}`, ומשתמשת בתשובה מתוסרטת כך שהמחברת תפעל ללא השגחה (ללא חסימה `input()`).
- **תצורת הסביבה** ([.env.example](../../.env.example)): שמות פריסות המודלים הוחלפו ל `gpt-5-mini`; נוספו `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (ניתוב של שיעור 16) והחסר קודם לכן `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (שימוש בדפדפן בשיעור 15).
- **תלויות** ([requirements.txt](../../requirements.txt)): נקבעה גרסה `agent-framework`, `agent-framework-foundry`, ו `agent-framework-openai` ל `~=1.10.0` לקבוצת גרסאות עקבית ומאומתת (גרסה 1.11.0 כוללת שינויים ניסיוניים שעלולים לשבור תאימות בממשקים שבהם משתמשים השיעורים האלה).

### הערות והגבלות ידועות

- **אומת מול Microsoft Foundry פעיל.** מחברות Python הורצו ללא ממשק משתמש באמצעות `nbconvert` מול פרויקט Microsoft Foundry באמצעות `gpt-5-mini` (ו `gpt-5-nano` לניתוב של שיעור 16). פרסו בפרויקט שלכם מודלים מקבילים שאינם מיועדים להוצאה משימוש; המחברות קוראות את שם הפריסה מתוך `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **בשיעורים מסוימים עדיין נדרשים משאבים נוספים.** שיעור 05 דורש Azure AI Search; זרימת העבודה של עיגון ל-Bing בשיעור 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) דורשת חיבור Bing וכלים מתארחים של Microsoft Foundry Agent Service; שיעור 13 (Cognee) ושיעור 17 (Foundry Local) דורשים סביבות ריצה משלהם.

## [Released] — 2026-07-13

במהדורה זו נוספו שני שיעורים חדשים שמשלימים את מסלול הפריסה — הרחבת היקף הסוכנים עד ל-Microsoft Foundry וצמצומו לתחנת עבודה אחת — וכן צינור בדיקות עשן, ניווט מעודכן בקורס, מיומנויות חדשות ללומדים ומיתוג מעודכן.

### נוסף

- **שיעור 16 — פריסת סוכנים ניתנים להרחבה באמצעות Microsoft Foundry.** שיעור חדש [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ומחברת שניתן להריץ [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) לבניית סוכן תמיכת לקוחות לסביבת ייצור (כלים, RAG, זיכרון, ניתוב מודלים, שמירת תגובות במטמון, אישור אנושי, שער הערכה ועקיבה באמצעות OpenTelemetry), עם תרשימי Mermaid של פיתוח/פריסה/וזמן הריצה, בדיקת ידע, מטלה ואתגר.
- **שיעור 17 — יצירת סוכני AI מקומיים באמצעות Foundry Local ו-Qwen.** שיעור חדש [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ומחברת [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) לבניית עוזר הנדסי שפועל כולו במכשיר (קריאות פונקציות של Qwen באמצעות Foundry Local, כלי קבצים בסביבת ארגז חול, RAG מקומי עם Chroma ו-MCP מקומי אופציונלי), עם תרשימים מקומיים בלבד של / RAG מקומי / וקריאות לכלים, בדיקת ידע, מטלה ואתגר.
- **צינור בדיקות עשן.** חדש [בדיקת עשן של AI](https://github.com/marketplace/actions/ai-smoke-test) תהליך עבודה [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) בתוספת קטלוגים לכל שיעור תחת [tests/](./tests/README.md) עבור הסוכנים הניתנים לפריסה בשיעורים 01, 04, 05 ו-16, וקובץ README אינדקס שממפה כל קטלוג לשיעור שלו ולשם הסוכן המתארח. לשיעור 16 נוסף מקטע "אימות סוכן שנפרס באמצעות בדיקות עשן"; לשיעורים 01/04/ו-05 נוסף קישור אופציונלי לבדיקת עשן.
- **מיומנויות ללומדים.** מיומנויות Agent חדשות תחת `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (שמרכזות את ההנחיות משיעורים 16 ו-17), ו [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (על אופן אימות דוגמאות המחברות מול Microsoft Foundry פעיל / והגדרת Azure OpenAI).
- **כלי להרצת אימות מחברות.** חדש [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) שמריץ את כל מחברות Python ללא ממשק משתמש באמצעות `nbconvert` ומציג מטריצת הצלחה/וכישלון (בתוספת `results.json`). הוא מזהה אוטומטית את שורש המאגר ואת Python, מחריג מחברות שאינן חלק מהקורס (`.venv`, `site-packages`, `translations`, נכסי תבנית של מיומנויות) ו `.NET` מחברות כברירת מחדל, ותומך ב `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, וכן `-Python`.
- **ניווט בקורס.** נוספו קישורים לשיעור הקודם/ולשיעור הבא בשיעורים 11–15 (שהיו חסרים קודם לכן) כך שכל הקורס מקושר ברצף דו-כיווני מ-00 עד 18.
- **תמונות ממוזערות חדשות.** תמונות ממוזערות לשיעורים 16 ו-17, וכן תמונה חברתית מעודכנת של המאגר [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (שמקדמת כעת את שני השיעורים החדשים ואת כתובת ה- `aka.ms/ai-agents-beginners` URL).
- **תלויות** ([requirements.txt](../../requirements.txt)): נוספו `foundry-local-sdk` ו `chromadb` עבור שיעור 17.

### שונה

- **הראשי [README.md](./README.md)** טבלת השיעורים: השיעורים 16 ו-17 מקשרים כעת לתוכן שלהם (שבעבר סומן כ"בקרוב"); תמונת המאגר עודכנה לגרסה `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: נוספו בו שיעורים 16 ו-17 למדריך המפורט לפי שיעורים ולמסלולי הלמידה, וכן מקטע "אימות סוכנים שנפרסו באמצעות בדיקות עשן".
- **[AGENTS.md](./AGENTS.md)**: עודכן בו מספר השיעורים/והתיאור (00–18), נוסף מקטע אימות באמצעות בדיקות עשן, ונוספו דוגמאות לשמות דוגמאות משיעורים 16/ו-17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "הקישור "השיעור הקודם" מפנה כעת לשיעור 17 (במקום לשיעור 15), ובכך הושלם הרצף.
- **הפניות למודלים תוקננו כך שיצביעו על מודלים שאינם מיושנים.** החלפנו את כל `gpt-4o` / `gpt-4o-mini` ההפניות ברחבי הקורס (התיעוד, `.env.example`, מחברות Python/ומחברות ודוגמאות .NET) ב- `gpt-4.1-mini` — `gpt-4o` (כל הגרסאות) יופסק השימוש בו ב-2026. דוגמת ניתוב המודלים בשיעור 16 שומרת על הבחנה בין מודל קטן/למודל גדול באמצעות `gpt-4.1-mini` (קטן) ו- `gpt-4.1` (גדול). מחברות Python בוחרות כעת את המודל באמצעות משתני סביבה (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) במקום לציין שם מודל באופן קשיח.

### הערות ומגבלות ידועות

- **בדיקת הרשאה בסיסית.** הגדירו את סודות Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) והקצו את זהות עומס העבודה לתפקיד **Foundry Agent Consumer** בכל סוכן יעד, או ברמת הפרויקט בעת בדיקת כמה סוכנים. זהות תהליך העבודה אינה זקוקה לתפקיד **Foundry User** . ראו את [קובץ ה-/README.md](./tests/README.md).
- **שיעור 17 מיועד להרצה מקומית בלבד.** אין לו נקודת קצה של Foundry Responses, ולכן פעולת בדיקת ההרשאה הבסיסית אינה רלוונטית; אמתו אותו באמצעות הרצת המחברת בתחנת העבודה שלכם.

## [Released] — 2026-07-06

גרסה זו מעבירה את הקורס ל- **Azure OpenAI Responses API**, מתקננת את שמות המוצרים בהתאם ל- **Microsoft Foundry** ול- **Microsoft Agent Framework (MAF)**, מוציאה משימוש את GitHub Models, מעדכנת גרסאות SDK ומוסיפה תוכן חדש על מודלים מקומיים ואירוח של מסגרות עבודה אחרות ב-Foundry.

### נוסף

- **מיומנות הגירה** — הותקנה [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) מיומנות Agent (מאת [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) בתיקייה `.agents/skills/`, כולל קובצי העזר שלה וסקריפט הסריקה.
- **Foundry Local (להרצת מודלים במכשיר)** — נוסף סעיף חדש בשם "ספק חלופי: Foundry Local" ב- [00-course-setup/README.md](./00-course-setup/README.md) העוסק בהתקנה (`winget` / `brew`), `foundry model run`, ב- `foundry-local-sdk`ובחיבור `FoundryLocalManager` ל-Microsoft Agent Framework באמצעות `OpenAIChatClient`.
- **אירוח סוכני LangChain / ו-LangGraph ב-Microsoft Foundry** — נוסף סעיף חדש ב- [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) וכן דוגמה ניתנת להרצה [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) המשתמשת ב- `langchain-azure-ai[hosting]` וב- `ResponsesHostServer` (פרוטוקול `/responses` ה-), בהתבסס על [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — נוסף סעיף חדש בשם "דוגמה מהעולם האמיתי: Microsoft Project Opal" ב- [15-browser-use/README.md](./15-browser-use/README.md) המציג את Opal כסוכן ארגוני לשימוש במחשב ומקשר אותו למושגים מהקורס (אדם בתהליך, אמון/אבטחה, תכנון ומיומנויות).
- **דוגמת Python שנייה לשיעור 02** — נוספה [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (ראו "שינויים" — הועברה ממחברת Semantic Kernel הקודמת) וקושרה ל-README של השיעור.
- **מודלים וספקים** נוסף סעיף [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### שינויים

- **העברה מ-Chat Completions ל-Responses API (Python).** דוגמאות שקראו למודל ישירות הועברו מ-Chat Completions ל-Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), תוך שימוש בלקוח `OpenAI` מול נקודת הקצה היציבה של Azure OpenAI `/openai/v1/` ללא (ה- `api_version`). הדוגמאות שהושפעו כוללות:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ההדרכה המלאה לקריאה לפונקציות (סכמת הכלי הומרה לפורמט Responses, ותוצאות הכלים מוחזרות כ- `function_call_output`, `max_output_tokens`, וכן הלאה.).
- **העברה מ-GitHub Models ל-Azure OpenAI.** GitHub Models הוצא משימוש (ויופסק השימוש בו **ביולי 2026**) ואינו תומך ב-Responses API. כל נתיבי הקוד של GitHub Models הוסבו ל-Azure OpenAI / ו-Microsoft Foundry בדוגמאות Python ו-.NET:
  - Python: מחברות תהליכי העבודה של שיעור 08 (`01`–`03`), שיעור 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` ותיעוד נלווה `.md` , ומחברות תהליכי העבודה dotNET של שיעור 08/`.md` (`01`–`03`) משתמשים כעת ב- `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` עם `AzureCliCredential`.
- **העברה מ-Semantic Kernel ל-Microsoft Agent Framework.** ה- `02-semantic-kernel.ipynb` הקודם נכתב מחדש כך שישתמש ב-Microsoft Agent Framework עם Azure OpenAI (Responses API) ושמו שונה ל- `02-python-agent-framework-azure-openai.ipynb`.
- **תקנון לפי `FoundryChatClient` + `as_agent`.** קובצי README וקוד במחברות שהפנו אל `AzureAIProjectAgentProvider` תוקננו לפי התבנית הקנונית שבה נעשה שימוש בשיעור 01 ובדוגמאות של המסגרת עצמה: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` עם `provider.as_agent(...)`. עודכן בקובצי README ובמחברות של שיעורים 02–14 (למשל, זיכרון בשיעור 13, כל מחברות שיעור 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **שמות מוצרים.** שונו בכל התוכן באנגלית:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (ללא שינוי: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" ושמות של משתני סביבה.)
- **תלויות** ([requirements.txt](../../requirements.txt)):
  - נקבעה גרסה `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - נקבעה גרסה `openai>=1.108.1` (המינימלית הנדרשת עבור Responses API).
  - הוסרה `azure-ai-inference` (היא שימשה רק בדוגמאות GitHub Models שהוסבו).
- **תצורת סביבה** ([.env.example](../../.env.example)): הוסרו משתני GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)נוספו `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`וכן `AZURE_OPENAI_API_KEY`אופציונלי; שמות המוצרים עודכנו ל-Microsoft Foundry.
- **תיעוד** — עודכנו [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)ו- [STUDY_GUIDE.md](./STUDY_GUIDE.md) עבור האמור לעיל (משתני סביבה להגדרה, קטע קוד לאימות, הנחיות לספקים ושמות).

### הוסרו

- שלבי ההצטרפות ל-GitHub Models ומשתני הסביבה מהתיעוד להגדרה (שהוחלפו ב-Azure OpenAI / ו-Microsoft Foundry).

### אבטחה / ופרטיות (ניקוי של מידע ששותף לציבור)

- נוקו פלטי הרצה ממחברות Jupyter, שבהם נחשפו **מזהה מנוי Azure אמיתי**, שמות של קבוצות משאבים / ושמות משאבים ומזהה חיבור Bing, וכן **נתיבי קבצים מקומיים ושמות משתמשים של מפתחים**, ב:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- אומת שלא נותרו מפתחות API, אסימונים, מזהי מנויים או נתיבים אישיים בתוכן האנגלי שבמעקב (ה- `GITHUB_TOKEN` ההפניות שנותרו הן לאסימון GitHub Actions בתהליכי עבודה ול-PAT של שרת GitHub MCP בהגדרת שיעור 11 — שניהם לגיטימיים ואינם קשורים ל-GitHub Models).

### הערות ומגבלות ידועות

- **לא הורצו/ולא הודרו.** אלו דוגמאות לימודיות שעודכנו כדי להבטיח נכונות של ה-API/ושל השמות; הן לא הורצו מול משאבי Azure פעילים, ודוגמאות .NET לא הודרו בסביבה זו. אמתו מול פריסת Microsoft Foundry או / Azure OpenAI משלכם.
- **פריסת המודל חייבת לתמוך ב-Responses API.** השתמשו בפריסה של מודל כגון `gpt-4.1-mini`, `gpt-4.1`, או ב- `gpt-5.x` מודל. מודלים ישנים יותר תומכים בפונקציונליות הבסיסית של Responses, אך לא בכל התכונות.
- **גרסת מסגרת הסוכנים.** הדוגמאות מיועדות לגרסת MAF העדכנית ביותר (`>=1.10.0`). הקריאה הקנונית ליצירת סוכן היא `client.as_agent(...)`; ממשקי ה-API אומתו מול התיעוד שפורסם על ידי המסגרת ומול גרסה מותקנת. אם אתם מקבעים גרסה אחרת, בדקו שהמתודות זמינות (`as_agent` לעומת `create_agent`).
- **מחברת תהליך העבודה 04 של שיעור 08** משאירה במכוון את `AzureAIAgentClient` (מ- `agent-framework-azure-ai`) מכיוון שהיא משתמשת בכלים מתארחים של Microsoft Foundry Agent Service (עיגון Bing, מפרש קוד); היא כבר מבוססת Responses.
- **.פריסת ברירת המחדל של .NET.** בשתי דוגמאות תהליך העבודה dotNET של שיעור 08 צוינה בעבר גרסת מודל ספציפית באופן קשיח; כעת ברירת המחדל היא `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). אם דוגמה מסתמכת על קלט חזותי/רב-מודלי, הגדירו את `AZURE_OPENAI_DEPLOYMENT` למודל מתאים.
- **Foundry Local** מספקת נקודת קצה תואמת OpenAI עבור **Chat Completions** ומיועדת לפיתוח מקומי; השתמשו ב-Azure OpenAI או ב- / Microsoft Foundry כדי לקבל את מלוא ערכת התכונות של Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->