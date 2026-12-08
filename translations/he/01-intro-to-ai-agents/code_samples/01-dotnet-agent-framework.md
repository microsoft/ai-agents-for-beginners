# 🌍 סוכן נסיעות מבוסס בינה מלאכותית עם Microsoft Agent Framework (.NET)

## 📋 סקירת התרחיש

הדוגמה הזו מדגימה כיצד לבנות סוכן חכם לתכנון נסיעות באמצעות Microsoft Agent Framework for .NET. הסוכן יכול ליצור באופן אוטומטי מסלולים מותאמים אישית לטיולי יום ביעדים אקראיים ברחבי העולם.

### יכולות עיקריות:

- 🎲 **בחירת יעד אקראי**: משתמש בכלי מותאם אישית כדי לבחור יעדי נופש
- 🗺️ **תכנון נסיעות חכם**: יוצר מסלולים מפורטים לכל יום
- 🔄 **הזרמה בזמן אמת**: תומך בתשובות מיידיות ובהזרמת תשובות
- 🛠️ **שילוב כלים מותאמים אישית**: מדגים כיצד להרחיב את יכולות הסוכן

## 🔧 ארכיטקטורה טכנית

### טכנולוגיות ליבה

- **Microsoft Agent Framework**: המימוש העדכני ביותר ב-.NET לפיתוח סוכני בינה מלאכותית
- **Microsoft Foundry (Responses API)**: משתמש ב-Responses API של Microsoft Foundry להסקת מודלים
- **Azure Identity**: כניסה מאובטחת באמצעות `AzureCliCredential` (`az login`)
- **תצורה מאובטחת**: ניהול נקודות קצה המבוסס על משתני סביבה

### רכיבים עיקריים

1. **AIAgent**: מתזמר הסוכן הראשי שמטפל בזרימת השיחה
2. **כלים מותאמים אישית**: פונקציית `GetRandomDestination()` זמינה לסוכן
3. **לקוח Responses**: ממשק שיחה המבוסס על Responses של Microsoft Foundry
4. **תמיכה בהזרמה**: יכולות ליצירת תשובות בזמן אמת

### דפוס שילוב

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 תחילת העבודה

הסוכנים בדוגמה הזו פועלים בתוך התהליך. הם קוראים ל-Responses API של הפרויקט לצורך הסקת מודלים; הם אינם גרסאות סוכן רשומות ב-Foundry. חבילות ה-SDK המוצמדות מסמנות סוגים מסוימים של Responses וכלים כניסיוניים; הדוגמאות מאפשרות במפורש את האבחונים האלה.

### דרישות מקדימות

- [ערכת הפיתוח של ‎.NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ומעלה
- [מינוי Azure](https://azure.microsoft.com/free/) עם פרויקט Microsoft Foundry ופריסת מודל שתומכת ב-Responses
- [ממשק שורת הפקודה של Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — יש להיכנס באמצעות `az login`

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

או באמצעות dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

הקוד המלא זמין ב-[`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 נקודות עיקריות

1. **ארכיטקטורת סוכנים**: Microsoft Agent Framework מספק גישה נקייה ובטוחה מבחינת טיפוסים לבניית סוכני בינה מלאכותית ב-.NET
2. **שילוב כלים**: פונקציות המעוטרות במאפייני `[Description]` הופכות לכלים זמינים לסוכן
3. **ניהול תצורה**: משתני סביבה וטיפול מאובטח בפרטי גישה פועלים בהתאם לשיטות העבודה המומלצות של ‎.NET
4. **Microsoft Foundry Responses API**: הסוכן משתמש ב-Responses API של Microsoft Foundry דרך ה-SDK של Azure.AI.Projects

## 🔗 משאבים נוספים

- [התיעוד של Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [ערכות הפיתוח של Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [יישומי .NET בקובץ יחיד](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->