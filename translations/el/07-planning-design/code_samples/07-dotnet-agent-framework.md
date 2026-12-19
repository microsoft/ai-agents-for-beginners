# 🎯 Σχεδιασμός και μοτίβα σχεδίασης με το Microsoft Foundry (API Responses) (.NET)

## 📋 Μαθησιακοί στόχοι

Αυτό το σημειωματάριο παρουσιάζει μοτίβα σχεδιασμού και σχεδίασης επιχειρησιακού επιπέδου για τη δημιουργία ευφυών agent με το Microsoft Agent Framework σε .NET και Microsoft Foundry (API Responses). Θα μάθετε να δημιουργείτε agent που μπορούν να αναλύουν σύνθετα προβλήματα, να σχεδιάζουν λύσεις πολλών βημάτων και να εκτελούν εξελιγμένες ροές εργασιών με τις δυνατότητες επιχειρησιακού επιπέδου του .NET.

## ⚙️ Προαπαιτούμενα και ρύθμιση

Οι agent σε αυτό το δείγμα εκτελούνται εντός της διεργασίας. Καλούν το API Responses του έργου για την εξαγωγή συμπερασμάτων από το μοντέλο· δεν είναι καταχωρισμένες εκδόσεις agent στο Foundry. Ορισμένοι τύποι Responses και εργαλείων επισημαίνονται ως πειραματικοί από τα καρφιτσωμένα πακέτα SDK· τα παραδείγματα ενεργοποιούν ρητά αυτές τις διαγνωστικές ειδοποιήσεις.

**Περιβάλλον ανάπτυξης:**
- SDK .NET 10 ή νεότερο
- Visual Studio με υποστήριξη .NET 10 ή VS Code με C# επέκταση
- Συνδρομή Azure με έργο Microsoft Foundry και ανάπτυξη μοντέλου συμβατή με Responses
- Το Azure CLI — συνδεθείτε με `az login`

**Απαιτούμενες εξαρτήσεις:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ρύθμιση παραμέτρων περιβάλλοντος (αρχείο .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Εκτέλεση του κώδικα

Αυτό το μάθημα περιλαμβάνει μια υλοποίηση εφαρμογής .NET ενός αρχείου. Για να την εκτελέσετε:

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

Η πλήρης υλοποίηση είναι διαθέσιμη στο `07-dotnet-agent-framework.cs`, όπου παρουσιάζονται:

- Φόρτωση της ρύθμισης παραμέτρων περιβάλλοντος με το DotNetEnv
- Ρύθμιση παραμέτρων του προγράμματος-πελάτη Microsoft Foundry και δημιουργία ενός agent τεχνητής νοημοσύνης με χρήση του `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Ορισμός δομημένων μοντέλων δεδομένων (Plan και TravelPlan) με σειριοποίηση JSON
- Δημιουργία agent τεχνητής νοημοσύνης με δομημένη έξοδο μέσω σχήματος JSON
- Εκτέλεση αιτημάτων σχεδιασμού με αποκρίσεις ασφαλείς ως προς τους τύπους

## Βασικές έννοιες

### Δομημένος σχεδιασμός με μοντέλα ασφαλή ως προς τους τύπους

Ο agent χρησιμοποιεί C# # κλάσεις για να ορίσει τη δομή των εξόδων σχεδιασμού:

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

### Οδηγίες για τον agent σχεδιασμού

Ο planner λαμβάνει οδηγίες δρομολόγησης μέσω του `ChatOptions.Instructions` και τις χρησιμοποιεί για να αναθέτει υποεργασίες στους agent που παρατίθενται παρακάτω.

- FlightBooking: Για την κράτηση πτήσεων και την παροχή πληροφοριών πτήσεων
- HotelBooking: Για την κράτηση ξενοδοχείων και την παροχή πληροφοριών ξενοδοχείων
- CarRental: Για την ενοικίαση αυτοκινήτων και την παροχή πληροφοριών ενοικίασης αυτοκινήτων
- ActivitiesBooking: Για την κράτηση δραστηριοτήτων και την παροχή πληροφοριών σχετικά με δραστηριότητες
- DestinationInfo: Για την παροχή πληροφοριών σχετικά με προορισμούς
- DefaultAgent: Για τον χειρισμό γενικών αιτημάτων

## Αναμενόμενο αποτέλεσμα

Όταν εκτελέσετε τον agent με ένα αίτημα σχεδιασμού ταξιδιού, θα αναλύσει το αίτημα και θα δημιουργήσει ένα δομημένο σχέδιο με κατάλληλες αναθέσεις εργασιών σε εξειδικευμένους agent, μορφοποιημένο ως JSON σύμφωνα με το σχήμα TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->