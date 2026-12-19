# 🔍 היכרות עם Microsoft Agent Framework – סוכן בסיסי (.NET)

## 📋 יעדי הלמידה

בדוגמה זו נבחנים המושגים הבסיסיים של Microsoft Agent Framework באמצעות מימוש של סוכן בסיסי ב-.NET. תלמדו דפוסים מרכזיים של סוכנים ותבינו כיצד סוכנים חכמים פועלים מאחורי הקלעים באמצעות C# ו-.NET

### מה תגלו

- 🏗️ **ארכיטקטורת סוכנים**: הבנת המבנה הבסיסי של סוכני AI ב-.NET
- 🛠️ **שילוב כלים**: כיצד סוכנים משתמשים בפונקציות חיצוניות כדי להרחיב את היכולות שלהם  
- 💬 **זרימת שיחה**: ניהול שיחות מרובות תורות והקשר באמצעות ניהול הפעלות
- 🔧 **דפוסי תצורה**: שיטות מומלצות להגדרה ולניהול של סוכנים ב-.NET

## 🎯 מושגי מפתח הנכללים בדוגמה

### עקרונות של מסגרות סוכנים

- **אוטונומיה**: כיצד סוכנים מקבלים החלטות באופן עצמאי באמצעות הפשטות AI של .NET
- **תגובתיות**: תגובה לשינויים בסביבה ולקלט מהמשתמשים
- **יוזמה**: נקיטת יוזמה על סמך מטרות והקשר
- **יכולת חברתית**: אינטראקציה בשפה טבעית באמצעות הפעלות סוכן

### רכיבים טכניים

- **AIAgent**: תזמור מרכזי של סוכנים וניהול שיחות (.NET)
- **פונקציות כלים**: הרחבת יכולות הסוכן באמצעות C# שיטות ומאפיינים
- **שילוב עם Microsoft Foundry**: ניצול מודלי שפה באמצעות Responses API של Microsoft Foundry
- **תצורה מאובטחת**: ניהול נקודות קצה מבוסס סביבה

## 🔧 מחסנית טכנולוגית

### טכנולוגיות ליבה

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) שילוב
- דפוסי שימוש בלקוח Azure.AI.Projects
- תצורה מבוססת סביבה מתוך סביבת התהליך

### יכולות הסוכן

- הבנה והפקה של שפה טבעית
- הפעלת פונקציות ושימוש בכלים באמצעות C# מאפיינים
- תגובות מודעות להקשר באמצעות הפעלות שיחה
- ארכיטקטורה ניתנת להרחבה באמצעות דפוסי הזרקת תלות

## 📚 השוואה בין מסגרות

דוגמה זו מדגימה את הגישה של Microsoft Agent Framework בהשוואה למסגרות סוכנים אחרות:

| תכונה | Microsoft Agent Framework | מסגרות אחרות |
|---------|-------------------------|------------------|
| **שילוב** | אקוסיסטמה מקורית של Microsoft | תאימות משתנה |
| **פשטות** | API נקי ואינטואיטיבי | לעיתים קרובות נדרשת הגדרה מורכבת |
| **יכולת הרחבה** | שילוב קל של כלים | תלוי במסגרת |
| **מוכנות לארגונים** | נבנה לשימוש בסביבת ייצור | משתנה בהתאם למסגרת |

## 🚀 תחילת העבודה

הסוכנים בדוגמה זו פועלים בתוך התהליך. הם קוראים ל-Responses API של הפרויקט לצורך הסקת מסקנות באמצעות מודל; הם אינם גרסאות סוכן רשומות ב-Foundry. חבילות ה-SDK המקובעות מסמנות סוגים מסוימים של Responses וכלים כניסיוניים; הדוגמאות מאפשרות במפורש את האבחונים האלה.

### דרישות מקדימות

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) או גרסה מתקדמת יותר
- מינוי [Azure](https://azure.microsoft.com/free/) עם פרויקט Microsoft Foundry ופריסת מודל התומכת ב-Responses
- ה [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — התחברו באמצעות `az login`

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

כדי להפעיל את דוגמת הקוד,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

או באמצעות dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

עיינו ב- [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) לקוד המלא.

## 🎓 מסקנות עיקריות

1. **ארכיטקטורת סוכנים**: Microsoft Agent Framework מספק גישה נקייה ובטוחה מבחינת טיפוסים לבניית סוכני AI ב-.NET
2. **שילוב כלים**: פונקציות המעוטרות באמצעות `[Description]` מאפיינים הופכות לכלים זמינים עבור הסוכן
3. **הקשר של השיחה**: ניהול הפעלות מאפשר שיחות מרובות תורות עם מודעות מלאה להקשר
4. **ניהול תצורה**: משתני סביבה וטיפול מאובטח בפרטי כניסה פועלים לפי השיטות המומלצות של .NET
5. **Microsoft Foundry Responses API**: הסוכן משתמש ב-Microsoft Foundry Responses API באמצעות Azure.AI.Projects SDK

## 🔗 משאבים נוספים

- [תיעוד Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [ערכות SDK של Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->