# 🔍 היכרות עם Microsoft Agent Framework - סוכן בסיסי (.NET)

## 📋 יעדי למידה

בדוגמה הזו נבחן את המושגים הבסיסיים של Microsoft Agent Framework באמצעות מימוש של סוכן בסיסי ב-.NET. תלמדו דפוסי פעולה מרכזיים של סוכנים ותבינו כיצד סוכנים חכמים פועלים מתחת לפני השטח באמצעות C# והמערכת האקולוגית של .NET.

### מה תגלו

- 🏗️ **ארכיטקטורת סוכנים**: הבנת המבנה הבסיסי של סוכני AI ב-.NET
- 🛠️ **שילוב כלים**: כיצד סוכנים משתמשים בפונקציות חיצוניות כדי להרחיב את היכולות שלהם  
- 💬 **זרימת שיחה**: ניהול שיחות מרובות תורות והקשר באמצעות ניהול הפעלות
- 🔧 **דפוסי תצורה**: שיטות מומלצות להגדרה ולניהול של סוכנים ב-.NET

## 🎯 מושגי מפתח שנלמד

### עקרונות של מסגרות סוכניות

- **אוטונומיה**: כיצד סוכנים מקבלים החלטות עצמאיות באמצעות הפשטות AI של .NET
- **תגובתיות**: תגובה לשינויים בסביבה ולקלטים של משתמשים
- **יוזמה**: נקיטת יוזמה על סמך מטרות והקשר
- **יכולת חברתית**: תקשורת בשפה טבעית באמצעות הפעלות סוכן

### רכיבים טכניים

- **AIAgent**: תזמור ליבה של הסוכן וניהול שיחות (.NET)
- **פונקציות כלי**: הרחבת יכולות הסוכן באמצעות מתודות ותכונות של C#
- **שילוב עם Microsoft Foundry**: שימוש במודלים של שפה באמצעות Responses API של Microsoft Foundry
- **תצורה מאובטחת**: ניהול נקודות קצה מבוסס סביבה

## 🔧 מחסנית טכנולוגית

### טכנולוגיות ליבה

- Microsoft Agent Framework (.NET)
- שילוב עם Microsoft Foundry (Responses API)
- דפוסי שימוש בלקוח Azure.AI.Projects
- תצורה מבוססת סביבה, מתוך סביבת התהליך

### יכולות הסוכן

- הבנה ויצירה של שפה טבעית
- קריאה לפונקציות ושימוש בכלים באמצעות תכונות של C#
- תגובות המותאמות להקשר באמצעות הפעלות שיחה
- ארכיטקטורה ניתנת להרחבה עם דפוסי הזרקת תלויות

## 📚 השוואה בין מסגרות

דוגמה זו מדגימה את הגישה של Microsoft Agent Framework בהשוואה למסגרות סוכניות אחרות:

| תכונה | Microsoft Agent Framework | מסגרות אחרות |
|---------|-------------------------|------------------|
| **שילוב** | מערכת אקולוגית מקורית של Microsoft | תאימות משתנה |
| **פשטות** | API נקי ואינטואיטיבי | הגדרה מורכבת לעיתים קרובות |
| **יכולת הרחבה** | שילוב כלים קל | תלוי במסגרת |
| **מוכנות לארגונים** | נבנה לסביבת ייצור | משתנה לפי המסגרת |

## 🚀 תחילת העבודה

הסוכנים שבדוגמה זו פועלים בתוך התהליך. הם קוראים ל-Responses API של הפרויקט לצורך הסקת מסקנות של המודל; הם אינם גרסאות של סוכנים הרשומות ב-Foundry. חבילות ה-SDK המקובעות מסמנות סוגים מסוימים של Responses וכלים כניסיוניים; הדוגמאות מאפשרות במפורש את האבחון עבורם.

### דרישות מוקדמות

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ומעלה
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

או באמצעות dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

ראו את [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) לקוד המלא.

## 🎓 מסקנות מרכזיות

1. **ארכיטקטורת סוכנים**: Microsoft Agent Framework מספק גישה נקייה ובטוחה מבחינת טיפוסים לבניית סוכני AI ב-.NET
2. **שילוב כלים**: פונקציות המעוטרות בתכונות `[Description]` הופכות לכלים הזמינים לסוכן
3. **הקשר שיחה**: ניהול הפעלות מאפשר שיחות מרובות תורות עם מודעות מלאה להקשר
4. **ניהול תצורה**: משתני סביבה וטיפול מאובטח בפרטי אימות פועלים בהתאם לשיטות המומלצות של .NET
5. **Responses API של Microsoft Foundry**: הסוכן משתמש ב-Responses API של Microsoft Foundry באמצעות ה-SDK של Azure.AI.Projects

## 🔗 משאבים נוספים

- [התיעוד של Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [ערכות הפיתוח של Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [אפליקציות .NET בקובץ יחיד](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->