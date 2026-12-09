# 🎯 Modele de planificare și proiectare cu Microsoft Foundry (Responses API) (.NET)

## 📋 Obiective de învățare

Acest notebook prezintă modele de planificare și proiectare de nivel enterprise pentru crearea de agenți inteligenți folosind Microsoft Agent Framework în .NET cu Microsoft Foundry (Responses API). Veți învăța să creați agenți care pot descompune probleme complexe, planifica soluții în mai mulți pași și executa fluxuri de lucru sofisticate cu funcționalitățile enterprise din .NET.

## ⚙️ Cerințe preliminare și configurare

Agenții din acest exemplu rulează în proces. Aceștia apelează API-ul Responses al proiectului pentru inferența modelului; nu sunt versiuni de agenți înregistrate în Foundry. Pachetele SDK fixate marchează unele tipuri Responses și de instrumente ca experimentale; exemplele acceptă explicit aceste diagnostice.

**Mediu de dezvoltare:**
- .NET 10 SDK sau o versiune ulterioară
- Visual Studio cu suport pentru .NET 10 sau VS Code cu extensia C#
- Un abonament Azure cu un proiect Microsoft Foundry și o implementare de model compatibilă cu Responses
- Azure CLI — conectați-vă cu `az login`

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

Sau folosiți comanda dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementarea codului

Implementarea completă este disponibilă în `07-dotnet-agent-framework.cs`, unde sunt prezentate:

- Încărcarea configurației mediului cu DotNetEnv
- Configurarea clientului Microsoft Foundry și crearea unui agent AI folosind `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Definirea modelelor de date structurate (Plan și TravelPlan) cu serializare JSON
- Crearea unui agent AI cu ieșire structurată folosind schema JSON
- Executarea solicitărilor de planificare cu răspunsuri sigure din punctul de vedere al tipurilor

## Concepte-cheie

### Planificare structurată cu modele sigure din punctul de vedere al tipurilor

Agentul folosește clase C# pentru a defini structura rezultatelor de planificare:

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

Agentul este configurat să returneze răspunsuri care corespund schemei TravelPlan:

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

Planificatorul primește instrucțiunile de rutare prin `ChatOptions.Instructions` și le folosește pentru a atribui sub-sarcini agenților enumerați mai jos.

- FlightBooking: Pentru rezervarea zborurilor și furnizarea informațiilor despre zboruri
- HotelBooking: Pentru rezervarea hotelurilor și furnizarea informațiilor despre hoteluri
- CarRental: Pentru închirierea mașinilor și furnizarea informațiilor despre închirierea de mașini
- ActivitiesBooking: Pentru rezervarea activităților și furnizarea informațiilor despre activități
- DestinationInfo: Pentru furnizarea informațiilor despre destinații
- DefaultAgent: Pentru gestionarea solicitărilor generale

## Rezultatul așteptat

Când rulați agentul cu o solicitare de planificare a unei călătorii, acesta va analiza solicitarea și va genera un plan structurat, cu atribuiri corespunzătoare de sarcini agenților specializați, formatat ca JSON conform schemei TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->