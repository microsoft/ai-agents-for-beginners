# בדיקות עשן של סוכנים

תיקייה זו מכילה **קטלוגים של בדיקות עשן** עבור הסוכנים שאתם בונים בקורס.
בדיקת עשן היא בדיקה זולה ומהירה שמוודאת ש**סוכן מתארח של Microsoft Foundry שנפרס
** נגיש, מגיב ופועל בהתאם לציפיות הבסיסיות ביותר של ההנחיות שלו.
זהו שער ראשון — לא תחליף לצינור ההערכה המלא
שתלמדו ב[שיעור 10](../10-ai-agents-production/README.md) וב
[שיעור 16](../16-deploying-scalable-agents/README.md).

הקטלוגים משמשים את [בדיקת העשן של AI](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action באמצעות תהליך העבודה [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
.

## איך להריץ

1. **פרסו את הסוכן של השיעור** ב-Microsoft Foundry כסוכן מתארח (ראו
   שיעור 16 לקבלת תהליך העבודה לפריסה). רשמו את **שם הסוכן** ואת
   **נקודת הקצה של פרויקט Foundry** שלכם.
2. הוסיפו את סודות המאגר האלה (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. הזהות המאוחדת
   מפעילה רק את הסוכן שנפרס; הקצו לה את **Foundry Agent Consumer**
   ברמת הסוכן, או ברמת הפרויקט אם היא בודקת כמה סוכנים. היא אינה
   זקוקה לתפקיד **Foundry User** של המפתח. ראו [RBAC של Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. בכרטיסייה **Actions**, הריצו את **בדיקת עשן של סוכנים מתארחים** ובחרו את
   `tests_file` של השיעור, ולאחר מכן ספקו את `agent_name` ואת
   `project_endpoint` התואמים.

## קטלוג → שיעור → שם הסוכן

| קטלוג | שיעור | פריסת הסוכן בשם |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – מבוא לסוכני AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – שימוש בכלים](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG סוכני](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – פריסת סוכנים מדרגיים](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## באילו שיעורים יש בדיקות עשן?

בדיקות עשן מתאימות לשיעורים שבהם **פורסים סוכן** שאפשר לאמת את התשובות הטקסטואליות שלו
מול תוכן ידוע. שיעורים שעוסקים במושגים, פועלים באופן מקומי בלבד
או מפיקים תוצרים יצירתיים לא דטרמיניסטיים אינם נכללים בכוונה:

- **שיעור 17 (יצירת סוכני AI מקומיים)** פועל כולו בתחנת העבודה שלכם באמצעות
  Foundry Local ואינו חושף נקודת קצה של Foundry Responses, ולכן
  הפעולה הזו אינה מתאימה לו. אמתו אותו באמצעות הרצת המחברת באופן מקומי.
- שיעורים על דפוסי עיצוב ותיאוריה (02, 03, 06, 07, 09, 12) אינם כוללים סוכן אחד
  שאפשר לפרוס ולבדוק בבדיקת עשן.

## סכמת הקטלוג (לעיון מהיר)

כל קטלוג הוא מסמך JSON עם מערך `tests` ברמה העליונה. כל רשומה שולחת POST עם
הנחיה אחת ובודקת את התשובה:

| שדה | משמעות |
|-------|---------|
| `id` | מזהה שלב ייחודי שמופיע ביומן. |
| `description` | מטרת השלב בשפה פשוטה. |
| `prompt` | ההודעה שנשלחת לסוכן. |
| `assertions.status` | קוד מצב HTTP הצפוי (ברירת מחדל: 200). |
| `assertions.contains_any` | הצלחה אם התשובה מכילה אחת ממחרוזות המשנה האלה. |
| `assertions.contains_all` | הצלחה אם התשובה מכילה את כל מחרוזות המשנה האלה. |
| `assertions.contains_none` | הצלחה אם התשובה אינה מכילה אף אחת ממחרוזות המשנה האלה. |
| `save_response_id_as` | שמירת מזהה התשובה לשלב רב-תורי מאוחר יותר. |
| `use_previous_response_id` | שליחת התור הזה כשהוא מקושר למזהה תשובה שמור. |

הבדיקות אינן תלויות באותיות גדולות וקטנות, ובודקות הכלה של מחרוזת משנה. עיינו ב
[תיעוד הפעולה](https://github.com/marketplace/actions/ai-smoke-test) לקבלת
הסכמה המלאה, כולל משאבי שיחה המנוהלים על ידי Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->