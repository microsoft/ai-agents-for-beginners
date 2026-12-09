# 🛠️ שימוש מתקדם בכלים עם Microsoft Foundry (Responses API) (.NET)

## 📋 יעדי הלמידה

מחברת זו מדגימה דפוסי שילוב כלים ברמה ארגונית באמצעות Microsoft Agent Framework ב-.NET עם Microsoft Foundry (Responses API). תלמדו לבנות סוכנים מתוחכמים עם כמה כלים ייעודיים, תוך ניצול הטיפוסיות החזקה של C# ויכולות הארגון של .NET.

### יכולות מתקדמות של כלים שתשלוט בהן

- 🔧 **ארכיטקטורת ריבוי כלים**: בניית סוכנים עם כמה יכולות ייעודיות
- 🎯 **הפעלת כלים בטוחה מבחינת טיפוסים**: ניצול אימות בזמן הידור של C#
- 📊 **דפוסי כלים ארגוניים**: תכנון כלים מוכנים לייצור וטיפול בשגיאות
- 🔗 **הרכבת כלים**: שילוב כלים לתהליכי עבודה עסקיים מורכבים

## 🎯 יתרונות ארכיטקטורת הכלים של .NET

### תכונות של כלים ארגוניים

- **אימות בזמן הידור**: טיפוסיות חזקה מבטיחה את תקינות הפרמטרים של הכלים
- **הזרקת תלויות**: שילוב עם מכל IoC לניהול כלים
- **דפוסי Async/Await**: הפעלת כלים ללא חסימה, עם ניהול תקין של משאבים
- **רישום מובנה**: שילוב מובנה של רישום לצורך מעקב אחר הפעלת כלים

### דפוסים מוכנים לייצור

- **טיפול בחריגות**: ניהול מקיף של שגיאות באמצעות חריגות מטיפוסים מוגדרים
- **ניהול משאבים**: דפוסי שחרור תקינים וניהול זיכרון
- **ניטור ביצועים**: מדדים ומוני ביצועים מובנים
- **ניהול תצורה**: תצורה בטוחה מבחינת טיפוסים, עם אימות

## 🔧 ארכיטקטורה טכנית

### רכיבי הליבה של כלי .NET

- **Microsoft.Extensions.AI**: שכבת הפשטה אחידה לכלים
- **Microsoft.Agents.AI**: תזמור כלים ברמה ארגונית
- **Microsoft Foundry (Responses API)**: לקוח API עתיר ביצועים עם איגום חיבורים

### צינור הפעלת הכלים

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ קטגוריות ודפוסים של כלים

### 1. **כלים לעיבוד נתונים**

- **אימות קלט**: טיפוסיות חזקה עם הערות נתונים
- **פעולות המרה**: המרת נתונים ועיצובם באופן בטוח מבחינת טיפוסים
- **לוגיקה עסקית**: כלי חישוב וניתוח ייעודיים לתחום
- **עיצוב פלט**: יצירת תגובות מובנות

### 2. **כלי אינטגרציה** 

- **מחברי API**: שילוב שירותי RESTful באמצעות HttpClient
- **כלי מסדי נתונים**: שילוב עם Entity Framework לגישה לנתונים
- **פעולות קבצים**: פעולות מאובטחות במערכת הקבצים עם אימות
- **שירותים חיצוניים**: דפוסים לשילוב שירותי צד שלישי

### 3. **כלי עזר**

- **עיבוד טקסט**: כלי עזר לשינוי מחרוזות ולעיצובן
- **פעולות תאריך/שעה**: חישובי תאריך/שעה המותאמים לתרבות
- **כלים מתמטיים**: חישובים מדויקים ופעולות סטטיסטיות
- **כלי אימות**: אימות כללים עסקיים ובדיקת נתונים

מוכנים לבנות סוכנים ברמה ארגונית עם יכולות כלים עוצמתיות ובטוחות מבחינת טיפוסים ב-.NET? בואו נתכנן כמה פתרונות ברמה מקצועית! 🏢⚡

## 🚀 תחילת העבודה

הסוכנים בדוגמה זו פועלים בתוך התהליך. הם קוראים ל-Responses API של הפרויקט לצורך הסקת מודל; הם אינם גרסאות סוכן רשומות ב-Foundry. חבילות ה-SDK המקובעות מסמנות כמה מסוגי Responses והכלים כניסיוניים; בדוגמאות ניתנת הסכמה מפורשת לאבחונים אלה.

### דרישות מוקדמות

- [ערכת הפיתוח של .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) או גרסה מתקדמת יותר
- [מינוי Azure](https://azure.microsoft.com/free/) עם פרויקט Microsoft Foundry ופריסת מודל התומכת ב-Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — היכנסו באמצעות `az login`

### משתני סביבה נדרשים

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### קוד לדוגמה

כדי להריץ את דוגמת הקוד,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

או באמצעות dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

לפרטים, ראו [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) לקבלת הקוד המלא.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->