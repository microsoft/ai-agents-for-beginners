# 🎯 Načrtovanje in vzorci načrtovanja z Azure OpenAI (Responses API) (.NET)

## 📋 Cilji učenja

Ta zvezek prikazuje načrte in vzorce načrtovanja na ravni podjetja za gradnjo inteligentnih agentov z uporabo Microsoft Agent Framework v .NET z Azure OpenAI (Responses API). Naučili se boste ustvarjati agente, ki lahko razdelijo kompleksne probleme, načrtujejo večstopenjske rešitve in izvajajo zapletene delovne tokove z uporabo funkcij .NET za podjetja.

## ⚙️ Pogoji in nastavitev

**Razvojno okolje:**
- .NET 9.0 SDK ali novejši
- Visual Studio 2022 ali VS Code z razširitvijo C#
- Azure naročnina z virom Azure OpenAI in nameščeno modelno različico
- Azure CLI — prijavite se z `az login`

**Zahtevane odvisnosti:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Konfiguracija okolja (.env datoteka):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Zagon kode

Ta lekcija vključuje implementacijo .NET Single File App. Za zagon:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Ali uporabite ukaz dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implementacija kode

Celotna implementacija je na voljo v `07-dotnet-agent-framework.cs`, ki prikazuje:

- Nalaganje konfiguracije okolja z DotNetEnv
- Konfiguracija Azure OpenAI odjemalca in ustvarjanje AI agenta z uporabo `GetChatClient().AsAIAgent()`
- Definicija strukturiranih podatkovnih modelov (Plan in TravelPlan) z JSON serializacijo
- Ustvarjanje AI agenta s strukturiranim izhodom preko JSON sheme
- Izvajanje načrtovalnih zahtevkov z varnimi tipi odgovorov

## Ključni pojmi

### Strukturirano načrtovanje z varnimi tipi modelov

Agent uporablja C# razrede za opredelitev strukture načrtovalnih izhodov:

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

### JSON shema za strukturirane izhode

Agent je konfiguriran, da vrača odzive, ki ustrezajo TravelPlan shemi:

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

### Navodila za načrtovalnega agenta

Načrtovalec prejme svoja navodila o usmerjanju prek `ChatOptions.Instructions` in jih uporablja za dodeljevanje podnalog spodaj naštetim agentom.

- FlightBooking: za rezervacijo letov in dajanje informacij o letih
- HotelBooking: za rezervacijo hotelov in dajanje informacij o hotelih
- CarRental: za najem avtomobilov in dajanje informacij o najemu avtomobilov
- ActivitiesBooking: za rezervacijo aktivnosti in dajanje informacij o aktivnostih
- DestinationInfo: za zagotavljanje informacij o destinacijah
- DefaultAgent: za obravnavo splošnih zahtev

## Pričakovani izhod

Ko zaženete agenta z zahtevo za načrtovanje potovanja, bo analiziral zahtevo in ustvaril strukturiran načrt s primernim dodeljevanjem nalog specializiranim agentom, oblikovan kot JSON, ki ustreza TravelPlan shemi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->