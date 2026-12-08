# 🎯 Μοτίβα σχεδιασμού και προγραμματισμού με το Microsoft Foundry (Responses API) (.NET)

## 📋 Μαθησιακοί στόχοι

Αυτό το notebook παρουσιάζει μοτίβα σχεδιασμού και προγραμματισμού επιχειρησιακού επιπέδου για τη δημιουργία ευφυών agents με χρήση του Microsoft Agent Framework σε .NET με το Microsoft Foundry (Responses API). Θα μάθετε να δημιουργείτε agents που μπορούν να αναλύουν σύνθετα προβλήματα σε επιμέρους εργασίες, να σχεδιάζουν λύσεις πολλών βημάτων και να εκτελούν εξελιγμένες ροές εργασιών με τις επιχειρησιακές δυνατότητες του .NET.

## ⚙️ Προαπαιτούμενα και ρύθμιση

Οι agents σε αυτό το δείγμα εκτελούνται εντός διεργασίας. Καλούν το Responses API του project για την εξαγωγή συμπερασμάτων από το μοντέλο· δεν είναι καταχωρισμένες εκδόσεις agent στο Foundry. Τα καρφιτσωμένα πακέτα SDK επισημαίνουν ορισμένους τύπους Responses και εργαλείων ως πειραματικούς· τα παραδείγματα επιλέγουν ρητά τη συμμετοχή σε αυτούς τους διαγνωστικούς ελέγχους.

**Περιβάλλον ανάπτυξης:**
- .NET 10 SDK ή νεότερη έκδοση
- Visual Studio με υποστήριξη .NET 10 ή VS Code με επέκταση C#
- Μια συνδρομή Azure με ένα project Microsoft Foundry και μια ανάπτυξη μοντέλου που υποστηρίζει το Responses API
- Το Azure CLI — συνδεθείτε με `az login`

**Απαιτούμενες εξαρτήσεις:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ρύθμιση περιβάλλοντος (αρχείο .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Εκτέλεση του κώδικα

Αυτό το μάθημα περιλαμβάνει μια υλοποίηση .NET Single File App. Για να την εκτελέσετε:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Ή χρησιμοποιήστε την εντολή dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Υλοποίηση κώδικα

Η πλήρης υλοποίηση είναι διαθέσιμη στο `07-dotnet-agent-framework.cs`, το οποίο παρουσιάζει:

- Φόρτωση της διαμόρφωσης περιβάλλοντος με το DotNetEnv
- Ρύθμιση παραμέτρων του προγράμματος-πελάτη Microsoft Foundry και δημιουργία ενός AI agent με χρήση του `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Ορισμό δομημένων μοντέλων δεδομένων (Plan και TravelPlan) με σειριοποίηση JSON
- Δημιουργία ενός AI agent με δομημένη έξοδο χρησιμοποιώντας σχήμα JSON
- Εκτέλεση αιτημάτων προγραμματισμού με αποκρίσεις ασφαλείς ως προς τον τύπο

## Βασικές έννοιες

### Δομημένος προγραμματισμός με μοντέλα ασφαλή ως προς τον τύπο

Ο agent χρησιμοποιεί κλάσεις C# για να ορίσει τη δομή των αποτελεσμάτων προγραμματισμού:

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

### Σχήμα JSON για δομημένες εξόδους

Ο agent έχει ρυθμιστεί ώστε να επιστρέφει αποκρίσεις που αντιστοιχούν στο σχήμα TravelPlan:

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

### Οδηγίες για τον agent προγραμματισμού

Ο planner λαμβάνει τις οδηγίες δρομολόγησης μέσω του `ChatOptions.Instructions` και τις χρησιμοποιεί για να αναθέτει επιμέρους εργασίες στους παρακάτω agents.

- FlightBooking: Για την κράτηση πτήσεων και την παροχή πληροφοριών πτήσεων
- HotelBooking: Για την κράτηση ξενοδοχείων και την παροχή πληροφοριών ξενοδοχείων
- CarRental: Για την ενοικίαση αυτοκινήτων και την παροχή πληροφοριών ενοικίασης αυτοκινήτων
- ActivitiesBooking: Για την κράτηση δραστηριοτήτων και την παροχή πληροφοριών σχετικά με δραστηριότητες
- DestinationInfo: Για την παροχή πληροφοριών σχετικά με προορισμούς
- DefaultAgent: Για τη διαχείριση γενικών αιτημάτων

## Αναμενόμενο αποτέλεσμα

Όταν εκτελέσετε τον agent με ένα αίτημα προγραμματισμού ταξιδιού, θα αναλύσει το αίτημα και θα δημιουργήσει ένα δομημένο σχέδιο με κατάλληλες αναθέσεις εργασιών σε εξειδικευμένους agents, μορφοποιημένο ως JSON σύμφωνα με το σχήμα TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->