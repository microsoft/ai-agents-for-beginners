# 🎯 Planificare și tipare de proiectare cu Microsoft Foundry (Responses API) (.NET)

## 📋 Obiective de învățare

Acest notebook demonstrează tipare de planificare și proiectare de nivel enterprise pentru crearea de agenți inteligenți folosind Microsoft Agent Framework în .NET cu Microsoft Foundry (Responses API). Vei învăța să creezi agenți care pot descompune probleme complexe, planifica soluții cu mai mulți pași și executa fluxuri de lucru sofisticate folosind funcționalitățile enterprise din .NET.

## ⚙️ Cerințe preliminare și configurare

Agenții din acest exemplu rulează în proces. Ei apelează Responses API al proiectului pentru inferența modelului; nu sunt versiuni de agenți înregistrate în Foundry. Unele tipuri Responses și de instrumente din pachetele SDK fixate sunt experimentale; exemplele activează explicit diagnosticele aferente.

**Mediul de dezvoltare:**
- SDK-ul .NET 10 sau o versiune ulterioară
- Visual Studio cu suport pentru .NET 10 sau VS Code cu C# extensie
- Un abonament Azure cu un proiect Microsoft Foundry și o implementare a unui model compatibil cu Responses
- Azure CLI — autentifică-te cu `az login`

**Dependențe necesare:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configurarea mediului (fișierul .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Rularea codului

Această lecție include o implementare .NET Single File App. Pentru a o rula:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Sau folosește comanda dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementarea codului

Implementarea completă este disponibilă în `07-dotnet-agent-framework.cs`, unde sunt demonstrate:

- Încărcarea configurației mediului cu DotNetEnv
- Configurarea clientului Microsoft Foundry și crearea unui agent AI folosind `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definirea modelelor de date structurate (Plan și TravelPlan) cu serializare JSON
- Crearea unui agent AI cu rezultate structurate folosind schema JSON
- Executarea solicitărilor de planificare cu răspunsuri sigure din punctul de vedere al tipurilor

## Concepte-cheie

### Planificare structurată cu modele sigure din punctul de vedere al tipurilor

Agentul folosește clasele C# pentru a defini structura rezultatelor planificării:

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

### Schema JSON pentru rezultate structurate

Agentul este configurat să returneze răspunsuri care respectă schema TravelPlan:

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

### Instrucțiunile agentului de planificare

Planificatorul primește instrucțiunile de rutare prin intermediul `ChatOptions.Instructions` și le folosește pentru a atribui sarcini secundare agenților enumerați mai jos.

- FlightBooking: Pentru rezervarea zborurilor și furnizarea informațiilor despre zboruri
- HotelBooking: Pentru rezervarea hotelurilor și furnizarea informațiilor despre hoteluri
- CarRental: Pentru rezervarea mașinilor și furnizarea informațiilor despre închirierea mașinilor
- ActivitiesBooking: Pentru rezervarea activităților și furnizarea informațiilor despre activități
- DestinationInfo: Pentru furnizarea informațiilor despre destinații
- DefaultAgent: Pentru gestionarea solicitărilor generale

## Rezultatul așteptat

Când rulezi agentul cu o solicitare de planificare a unei călătorii, acesta va analiza solicitarea și va genera un plan structurat, cu atribuiri adecvate ale sarcinilor către agenți specializați, formatat ca JSON conform schemei TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->