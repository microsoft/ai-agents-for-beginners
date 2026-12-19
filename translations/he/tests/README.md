# בדיקות עשן לסוכנים

## בדיקות רגרסיה למפעיל מחברות

הריצו `python -m unittest discover -s tests -p test_validate_notebooks.py` באמצעות
PowerShell (`pwsh`) שנמצא ב-PATH. הבדיקות הלא־מקוונות האלה משתמשות במפרש מדומה ובמחברות
זמניות; הן אינן מריצות תאים במחברות, משתמשות בפרטי כניסה של Azure
או דורשות את התלויות של הקורס. הן מוודאות שהרצה מחייבת
אמון ובחירה מפורשים, בעוד ש `-List` לעולם אינו מפעיל את Python. הרצה חיה של מחברת
היא נפרדת ומחייבת לבדוק תחילה את המפעיל ואת המחברות שנבחרו; ראו
את [מדריך האימות](../.agents/skills/testing-course-samples/SKILL.md).

## בדיקות עשן לסוכנים בסביבה מתארחת

בתיקייה הזו נמצאים **קטלוגים לבדיקות עשן** עבור הסוכנים שאתם בונים בקורס.
בדיקת עשן היא בדיקה זולה ומהירה שמוודאת שסוכן **מתארח שנפרס ב-Microsoft Foundry
נגיש** ומגיב, ופועל לפי הציפיות הבסיסיות ביותר מההנחיה
שלו. זהו שער ראשוני — לא תחליף לצינור ההערכה המלא
שאותו תלמדו ב [שיעור 10](../10-ai-agents-production/README.md) וב
[שיעור 16](../16-deploying-scalable-agents/README.md).

הקטלוגים נצרכים על ידי [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
פעולת GitHub דרך [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
תהליך העבודה.

## איך להריץ

1. **פרסו את סוכן השיעור** ב-Microsoft Foundry כסוכן מתארח (ראו
   בשיעור 16 את תהליך העבודה לפריסה). שימו לב ל **שם הסוכן** ול
   **נקודת הקצה של פרויקט Foundry**.
2. הוסיפו את הסודות האלה למאגר (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. הזהות המאוחדת
   מפעילה רק את הסוכן שנפרס; הקצו את התפקיד **Foundry Agent Consumer**
   ברמת הסוכן, או ברמת הפרויקט אם היא בודקת כמה סוכנים. היא אינה
   זקוקה לתפקיד **Foundry User** . ראו [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. בכרטיסייה **Actions** הריצו את **Smoke-test hosted agents** ובחרו את
   `tests_file` עבור השיעור, ואז ספקו את הערך התואם של `agent_name` ו
   `project_endpoint`.

## קטלוג → שיעור → שם הסוכן

| קטלוג | שיעור | פריסת הסוכן בתור |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – מבוא לסוכני AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – שימוש בכלים](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG סוכני](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – פריסת סוכנים ניתנים להרחבה](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## באילו שיעורים יש בדיקות עשן?

בדיקות עשן מיועדות לשיעורים שבהם אתם **פורסים סוכן** שאפשר לבדוק את התשובות הטקסטואליות שלו מול תוכן ידוע. שיעורים שהם
עיוניים, פועלים באופן מקומי בלבד,
או מפיקים פלט יצירתי לא דטרמיניסטי אינם נכללים בכוונה:

- **שיעור 17 (יצירת סוכני AI מקומיים)** פועל כולו בתחנת העבודה שלכם באמצעות
  Foundry Local, ואינו **חושף** נקודת קצה של Foundry Responses, ולכן הפעולה הזו אינה חלה עליו.
  אמתו אותו על ידי הרצת המחברת באופן מקומי.
- שיעורי תכנון דפוסים ותיאוריה (02, 03, 06, 07, 09, 12) אינם כוללים סוכן יחיד
  שאפשר לפרוס ולבדוק בבדיקת עשן.

## סכמת הקטלוג (מדריך עזר מהיר)

כל קטלוג הוא מסמך JSON עם מערך ברמה העליונה `tests` . כל רשומה שולחת בקשת POST עם
הנחיה אחת ובודקת את התשובה:

| שדה | משמעות |
|-------|---------|
| `id` | מזהה שלב ייחודי שמודפס ביומן. |
| `description` | מטרה קריאה לאדם. |
| `prompt` | ההודעה שנשלחת לסוכן. |
| `assertions.status` | קוד מצב HTTP צפוי (ברירת המחדל היא 200). |
| `assertions.contains_any` | הבדיקה עוברת אם התשובה מכילה אחת ממחרוזות המשנה האלה. |
| `assertions.contains_all` | הבדיקה עוברת אם התשובה מכילה את כל מחרוזות המשנה האלה. |
| `assertions.contains_none` | הבדיקה עוברת אם התשובה אינה מכילה אף אחת ממחרוזות המשנה האלה. |
| `save_response_id_as` | שמירת מזהה התשובה לשלב מאוחר יותר של כמה תורות. |
| `use_previous_response_id` | שליחת התור הזה כשהוא מקושר למזהה תשובה שמור. |

הבדיקות מאתרות מחרוזות משנה ללא תלות באותיות רישיות. ראו את
[תיעוד הפעולה](https://github.com/marketplace/actions/ai-smoke-test) לקבלת
הסכמה המלאה, לרבות משאבי שיחה המנוהלים על ידי Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->