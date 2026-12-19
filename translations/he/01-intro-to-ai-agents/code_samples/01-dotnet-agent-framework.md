# 🌍 סוכן נסיעות מבוסס בינה מלאכותית עם Microsoft Agent Framework (.NET)

## 📋 סקירה כללית של התרחיש

בדוגמה זו מודגם כיצד לבנות סוכן חכם לתכנון נסיעות באמצעות Microsoft Agent Framework עבור .NET. הסוכן יכול ליצור באופן אוטומטי מסלולי טיול יומיים מותאמים אישית ליעדים אקראיים ברחבי העולם.

### יכולות עיקריות:

- 🎲 **בחירת יעד אקראי**: משתמש בכלי מותאם אישית לבחירת יעדי נופש
- 🗺️ **תכנון טיול חכם**: יוצר מסלולי טיול מפורטים לפי ימים
- 🔄 **הזרמה בזמן אמת**: תומך בתגובות מיידיות ובהזרמת תגובות
- 🛠️ **שילוב כלים מותאמים אישית**: מדגים כיצד להרחיב את יכולות הסוכן

## 🔧 ארכיטקטורה טכנית

### טכנולוגיות ליבה

- **Microsoft Agent Framework**: המימוש העדכני ביותר של .NET לפיתוח סוכני בינה מלאכותית
- **Microsoft Foundry (Responses API)**: משתמש ב-Responses API של Microsoft Foundry להסקת מסקנות באמצעות מודל
- **Azure Identity**: כניסה מאובטחת באמצעות `AzureCliCredential` (`az login`)
- **תצורה מאובטחת**: ניהול נקודות קצה המבוסס על משתני סביבה

### רכיבים עיקריים

1. **AIAgent**: המתזמר הראשי של הסוכן, המטפל בזרימת השיחה
2. **כלים מותאמים אישית**: `GetRandomDestination()` פונקציה הזמינה לסוכן
3. **לקוח Responses**: ממשק שיחה המבוסס על Microsoft Foundry Responses
4. **תמיכה בהזרמה**: יכולות ליצירת תגובות בזמן אמת

### תבנית שילוב

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 תחילת העבודה

הסוכנים בדוגמה זו פועלים בתוך התהליך. הם קוראים ל-Responses API של הפרויקט לצורך הסקת מסקנות באמצעות מודל; הם אינם גרסאות של סוכנים הרשומות ב-Foundry. חבילות ה-SDK שננעלו לגרסאות מסוימות מסמנות חלק מסוגי Responses והכלים כניסיוניים; בדוגמאות נבחרו במפורש האפשרויות להצטרף לאבחון הזה.

### דרישות מוקדמות

- [ערכת SDK של .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ומעלה
- נדרש [מינוי Azure](https://azure.microsoft.com/free/) עם פרויקט Microsoft Foundry ופריסת מודל התומכת ב-Responses
- ה- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — התחברו באמצעות `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

או באמצעות ממשק שורת הפקודה של dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

עיינו ב- [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) לקוד המלא.

## 🎓 נקודות עיקריות

1. **ארכיטקטורת סוכן**: Microsoft Agent Framework מספק גישה נקייה ובטוחה מבחינת טיפוסים לבניית סוכני בינה מלאכותית ב-.NET
2. **שילוב כלים**: פונקציות המעוטרות במאפייני `[Description]` נעשות לכלים הזמינים לסוכן
3. **ניהול תצורה**: משתני סביבה וטיפול מאובטח בפרטי אימות פועלים לפי שיטות העבודה המומלצות של .NET
4. **Microsoft Foundry Responses API**: הסוכן משתמש ב-Microsoft Foundry Responses API באמצעות ערכת ה-SDK של Azure.AI.Projects

## 🔗 משאבים נוספים

- [התיעוד של Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [ערכות SDK של Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [אפליקציות .NET בקובץ יחיד](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->