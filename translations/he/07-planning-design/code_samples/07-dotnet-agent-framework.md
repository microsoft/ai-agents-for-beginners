# 🎯 דפוסי תכנון ועיצוב עם Microsoft Foundry (Responses API) (.NET)

## 📋 מטרות הלמידה

מחברת זו מדגימה דפוסי תכנון ועיצוב ברמה ארגונית לבניית סוכנים חכמים באמצעות Microsoft Agent Framework ב-.NET עם Microsoft Foundry (Responses API). תלמדו ליצור סוכנים שיכולים לפרק בעיות מורכבות, לתכנן פתרונות מרובי שלבים ולהריץ תהליכי עבודה מתוחכמים עם התכונות הארגוניות של .NET.

## ⚙️ דרישות מוקדמות והגדרה

הסוכנים בדוגמה זו פועלים בתוך התהליך. הם קוראים ל-Responses API של הפרויקט לצורך הסקת מסקנות באמצעות מודל; הם אינם גרסאות סוכן רשומות ב-Foundry. חבילות ה-SDK המקובעות מסמנות סוגים מסוימים של Responses ושל כלים כניסיוניים; הדוגמאות מבצעות הצטרפות מפורשת לאבחונים אלה.

**סביבת פיתוח:**
- ערכת הפיתוח של .NET 10 ומעלה
- Visual Studio עם תמיכה ב-.NET 10 או VS Code עם הרחבת C#
- מנוי Azure עם פרויקט Microsoft Foundry ופריסת מודל התומכת ב-Responses
- ממשק שורת הפקודה של Azure — היכנסו באמצעות `az login`

**תלויות נדרשות:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**הגדרת הסביבה (קובץ .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## הרצת הקוד

שיעור זה כולל מימוש של אפליקציית .NET בקובץ יחיד. כדי להריץ אותה:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

לחלופין, השתמשו בפקודה dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## מימוש הקוד

המימוש המלא זמין ב-`07-dotnet-agent-framework.cs`, ומדגים:

- טעינת תצורת הסביבה באמצעות DotNetEnv
- הגדרת לקוח Microsoft Foundry ויצירת סוכן AI באמצעות `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- הגדרת מודלים מובנים לנתונים (Plan ו-TravelPlan) עם סריאליזציה של JSON
- יצירת סוכן AI עם פלט מובנה באמצעות סכמת JSON
- ביצוע בקשות תכנון עם תגובות בטוחות מבחינת טיפוסים

## מושגי מפתח

### תכנון מובנה עם מודלים בטוחים מבחינת טיפוסים

הסוכן משתמש במחלקות C# כדי להגדיר את המבנה של פלטי התכנון:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### סכמת JSON לפלטים מובנים

הסוכן מוגדר להחזיר תגובות התואמות לסכמת TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### הוראות לסוכן התכנון

המתכנן מקבל את הוראות הניתוב שלו באמצעות `ChatOptions.Instructions` ומשתמש בהן כדי להקצות משימות משנה לסוכנים המפורטים להלן.

- FlightBooking: להזמנת טיסות ולמסירת מידע על טיסות
- HotelBooking: להזמנת מלונות ולמסירת מידע על מלונות
- CarRental: להשכרת מכוניות ולמסירת מידע על השכרת רכב
- ActivitiesBooking: להזמנת פעילויות ולמסירת מידע עליהן
- DestinationInfo: למסירת מידע על יעדים
- DefaultAgent: לטיפול בבקשות כלליות

## הפלט הצפוי

כשתריצו את הסוכן עם בקשה לתכנון נסיעה, הוא ינתח את הבקשה וייצר תוכנית מובנית עם הקצאות משימות מתאימות לסוכנים מתמחים, בפורמט JSON התואם לסכמת TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->