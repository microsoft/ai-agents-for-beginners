# 🎯 דפוסי תכנון ועיצוב עם Azure OpenAI (Responses API) (.NET)

## 📋 יעדי הלמידה

מחברת זו מציגה דפוסי תכנון ועיצוב ברמת ארגונית לבניית סוכנים אינטליגנטים באמצעות Microsoft Agent Framework ב-.NET עם Azure OpenAI (Responses API). תלמד כיצד ליצור סוכנים שיכולים לפרק בעיות מורכבות, לתכנן פתרונות רב-שלביים, ולבצע זרימות עבודה מתוחכמות עם תכונות ארגוניות של .NET.

## ⚙️ דרישות קדם והגדרות

**סביבת פיתוח:**
- .NET 9.0 SDK או גרסה גבוהה יותר
- Visual Studio 2022 או VS Code עם תוסף C#
- מנוי Azure עם משאב Azure OpenAI ופריסת מודל
- Azure CLI — התחבר עם `az login`

**תלויות נחוצות:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**הגדרת סביבה (קובץ .env):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## הרצת הקוד

השיעור כולל יישום אפליקציית קובץ יחיד ב-.NET. להפעלה:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

או השתמש בפקודת dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## יישום קוד

היישום המלא זמין ב-`07-dotnet-agent-framework.cs`, המציג:

- טעינת הגדרת סביבה עם DotNetEnv
- הגדרת לקוח Azure OpenAI ויצירת סוכן AI באמצעות `GetChatClient().AsAIAgent()`
- הגדרת מודלים מובנים (Plan ו-TravelPlan) עם סריאליזציה ב-JJSON
- יצירת סוכן AI עם פלט מובנה בעזרת סכמת JSON
- ביצוע בקשות תכנון עם תגובות בטוחות-סוג

## מושגי מפתח

### תכנון מובנה עם מודלים בטוחים-סוג

הסוכן משתמש במחלקות C# כדי להגדיר את מבנה פלטי התכנון:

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

### סכמת JSON עבור פלטים מובנים

הסוכן מוגדר להחזיר תגובות התואמות לסכמת TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### הנחיות עבור סוכן תכנון

המתכנן מקבל את הנחיות הנתיב דרך `ChatOptions.Instructions` ומשתמש בהן להקצאת משימות משנה לסוכנים המפורטים מעלה.

- FlightBooking: עבור הזמנת טיסות ומתן מידע על טיסות
- HotelBooking: עבור הזמנת מלונות ומתן מידע על מלונות
- CarRental: עבור השכרת רכבים ומתן מידע על השכרת רכבים
- ActivitiesBooking: עבור הזמנת פעילויות ומתן מידע על פעילויות
- DestinationInfo: עבור מתן מידע על יעדים
- DefaultAgent: עבור טיפול בבקשות כלליות

## פלט צפוי

כשאתה מפעיל את הסוכן עם בקשת תכנון טיול, הוא ינתח את הבקשה וייצר תכנית מובנית עם הקצאות משימות מתאימות לסוכנים המתמחים, בפורמט JSON התואם לסכמת TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->