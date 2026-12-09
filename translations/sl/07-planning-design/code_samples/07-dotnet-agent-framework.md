# 🎯 Načrtovanje in oblikovalski vzorci z Microsoft Foundry (Responses API) (.NET)

## 📋 Cilji učenja

Ta zvezek prikazuje vzorce načrtovanja in oblikovanja za poslovno okolje pri gradnji inteligentnih agentov z ogrodjem Microsoft Agent Framework v .NET z Microsoft Foundry (Responses API). Naučili se boste ustvariti agente, ki lahko razčlenijo zapletene težave, načrtujejo večstopenjske rešitve in izvajajo izpopolnjene poteke dela s poslovnimi funkcijami okolja .NET.

## ⚙️ Pogoji in nastavitev

Agenti v tem vzorcu se izvajajo v procesu. Za sklepanje modela kličejo projektni API Responses; v Foundryju niso registrirane različice agentov. Nekatere vrste Responses in orodij so v pripetih paketih SDK označene kot eksperimentalne; primeri se za te diagnostične funkcije izrecno odločijo.

**Razvojno okolje:**
- .NET 10 SDK ali novejša različica
- Visual Studio s podporo za .NET 10 ali VS Code z razširitvijo C#
- Naročnina Azure s projektom Microsoft Foundry in uvedbo modela, ki podpira Responses
- Azure CLI — prijavite se z `az login`

**Zahtevane odvisnosti:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracija okolja (datoteka .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Zagon kode

Ta lekcija vključuje izvedbo .NET Single File App. Za zagon:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Lahko pa uporabite ukaz dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Izvedba kode

Celotna izvedba je na voljo v `07-dotnet-agent-framework.cs` in prikazuje:

- Nalaganje konfiguracije okolja z DotNetEnv
- Konfiguriranje odjemalca Microsoft Foundry in ustvarjanje agenta AI z uporabo `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Določanje strukturiranih podatkovnih modelov (Plan in TravelPlan) s serializacijo JSON
- Ustvarjanje agenta AI s strukturiranim izhodom z uporabo sheme JSON
- Izvajanje zahtev za načrtovanje z odzivi, varnimi glede na tip

## Ključni koncepti

### Strukturirano načrtovanje z modeli, varnimi glede na tip

Agent uporablja razrede C# za določanje strukture izhodov načrtovanja:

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

### Shema JSON za strukturirane izhode

Agent je konfiguriran tako, da vrača odzive, skladne s shemo TravelPlan:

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

### Navodila za agenta za načrtovanje

Načrtovalec prejme navodila za usmerjanje prek `ChatOptions.Instructions` in jih uporabi za dodeljevanje podopravil spodaj navedenim agentom.

- FlightBooking: za rezervacijo letov in podajanje informacij o letih
- HotelBooking: za rezervacijo hotelov in podajanje informacij o hotelih
- CarRental: za najem avtomobilov in podajanje informacij o najemu avtomobilov
- ActivitiesBooking: za rezervacijo dejavnosti in podajanje informacij o dejavnostih
- DestinationInfo: za podajanje informacij o destinacijah
- DefaultAgent: za obravnavo splošnih zahtev

## Pričakovani rezultat

Ko agenta zaženete z zahtevo za načrtovanje potovanja, bo analiziral zahtevo in ustvaril strukturiran načrt z ustreznimi dodelitvami nalog specializiranim agentom, oblikovan kot JSON, skladen s shemo TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->