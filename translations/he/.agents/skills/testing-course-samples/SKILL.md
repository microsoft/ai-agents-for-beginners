---
name: testing-course-samples
---
# בדיקת דוגמאות הקורס

אמתו שמחברות השיעורים ודוגמאות הקוד פועלות מול סביבת
Microsoft Foundry / Azure OpenAI פעילה. המאגר כולל מריץ בשם
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) שמריץ
את כל מחברות Python ללא ממשק משתמש ומציג מטריצת/הצלחה/כישלון.

## מתי להשתמש
- "אמת את כל המחברות / והדוגמאות מול מנוי Azure שלי."
- "בדוק את הקורס במהירות לאחר שדרוג חבילות או שינוי מודלים."
- "אילו שיעורים עדיין עוברים / או נכשלים מול הסביבה הפעילה?"

אל **תשתמש** בזה עבור GitHub Action של AI Smoke Test (שמאמת *סוכנים פרוסים*
ומתארחים — ראו [`tests/README.md`](../../../tests/README.md)). המיומנות הזו
מריצה את המחברות באופן מקומי.

## דרישות מוקדמות (בדקו תחילה)
לפני הפעלת Python או התקנת תלויות, בדקו את המריץ ואת
התוכן של כל מחברת שאתם מתכננים להריץ. השתמשו ב `-List` כדי להציג תצוגה מקדימה של הבחירה
בלי להפעיל את Python. אל תריצו ענפי PR שלא נבדקו או שיבוטים שעברו שינוי
בסביבה שמכילה אישורים.

1. **Python 3.12+** עם תלויות הקורס: `python -m pip install -r requirements.txt`
   וכן מריץ הביצוע: `python -m pip install nbconvert ipykernel`.
2. **`.env` בשורש המאגר** (העתיקו מתוך [`.env.example`](../../../../../.env.example)) עם לפחות:
   - `AZURE_AI_PROJECT_ENDPOINT` — נקודת הקצה של פרויקט Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — פריסה שאינה deprecated (למשל `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) ו `AZURE_OPENAI_DEPLOYMENT`
     עבור שיעורים שקוראים ישירות ל-Azure OpenAI (שיעור 06, 02-azure-openai, מסירת שליטה 14/לולאת אדם).
3. **`az login`** הושלמו — הדוגמאות מאמתות באמצעות `AzureCliCredential` (Entra ID, ללא מפתח).
4. ודאו שפריסת המודל קיימת:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## הפעלת האימות
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
הביצוע נכשל באופן סגור ללא `-TrustSelectedNotebooks` ובחירה
(`-Filter`, `-Only`או `-All`). `-All` לא ניתן לשלב עם מסנני בחירה.
מסננים הם אמצעי נוחות לבחירה, לא גבולות אבטחה; תווים כלליים רחבים עלולים
לכלול מחברות שנוספו לאחרונה. בדקו את התוכן שנבחר, ולא רק את שמות הקבצים.

אישור האמון **אינו ארגז חול**, בדיקת חתימה או ערובה לכך ש
קוד במחברת בטוח. קוד במחברת פועל בהרשאות המשתמש שלכם ויכול לגשת לקבצים
הניתנים לקריאה (לרבות `.env`)משתני סביבה שעברו בירושה, משאבי רשת
ואישורי Azure זמינים. מחברת שנמצאת במעקב או עץ Git נקי
אינם מעידים על אמינות. מריץ ששונה בזדון יכול להסיר את מנגנון ההגנה של עצמו.
השתמשו במריץ מהימן ובבידוד שנאכף בנפרד, ללא אישורים או
עיגונים רגישים, אם עליכם לבדוק או להריץ קוד בלתי מהימן באמת.

הסקריפט כותב עותקים שהורצו, יומנים לכל מחברת, וכן `results.json` אל
`$env:TEMP\aiab-nbval` ומסתיים עם מספר הכשלים.

כשלים זמניים (מגבלות קצב HTTP 429 במנוי משותף, תקלה מזדמנת ב
`AzureCliCredential` אסימון או פקיעת זמן) מטופלים בניסיונות חוזרים באופן אוטומטי
(`-Retries`, ברירת המחדל היא 2, עם `-RetryDelaySeconds` השהיה הולכת וגדלה, ברירת המחדל היא 20). אם
פריסת מודל מקבלת בקביעות 429, בדקו את מכסת GlobalStandard של המנוי
TPM (`az cognitiveservices usage list -l <region>`) — הגדלת הקיבולת של
פריסה יחידה לא תעזור כאשר *המנוי* מיצה את המכסה.

## פירוש התוצאות
- `PASS` — המחברת רצה מקצה לקצה ללא שגיאת תא.
- `FAIL` — השורה `*Error` / `*Exception` הראשונה מוצגת; פתחו את
  `log_*.txt` התואם בתיקיית הפלט כדי לראות את מעקב המחסנית המלא.
- כשל של מחברת יחידה מוגבל ל `-Timeout` (לכל תא), ולכן תא תקוע של
  לולאת אדם מוצג כ `StdinNotImplementedError` במקום להיתקע.

## שיעורים שדורשים משאבים נוספים (צפויים להיכשל בלעדיהם)
| שיעור | דרישה נוספת |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, מפתח) — כולל נתיב גיבוי בזיכרון |
| 11 MCP / GitHub | שרת GitHub MCP + PAT |
| 13 זיכרון (cognee) | `cognee` מוגדר עם ספק מודל |
| 15 browser-use | דפדפני Playwright מותקנים (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 סוכן מקומי | סביבת הריצה Foundry Local + מודל Qwen שהורד (מקומי במכשיר, ללא ענן) |
| `*-dotnet-*` מחברות | ליבת .NET Interactive (מוחרג כברירת מחדל; השתמשו ב `-IncludeDotnet`) |

## דיווח
סכמו כטבלת הצלחה//כישלון המקובצת לפי שיעור. הפרידו רגרסיות אמיתיות
(בקוד/מבאגי תצורה שיש לתקן) מפערי סביבה (Search חסר/Foundry Local/PAT),
וציינו את `log_*.txt` עבור כל כשל אמיתי.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->