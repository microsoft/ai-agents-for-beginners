# 🎨 Agentpõhised disainimustrid Microsoft Foundryga (Responses API) (.NET)

## 📋 Õpieesmärgid

See näide tutvustab ettevõttekasutuseks sobivaid disainimustreid intelligentsete agentide loomiseks Microsoft Agent Frameworkiga .NET-is ja Microsoft Foundry (Responses API) integratsiooniga. Õpid tundma professionaalseid mustreid ja arhitektuurseid lähenemisi, mis aitavad luua tootmiskõlblikke, hooldatavaid ja skaleeritavaid agente.

### Ettevõttekasutuseks sobivad disainimustrid

- 🏭 **Tehase muster**: Agentide standardiseeritud loomine sõltuvussüstimisega
- 🔧 **Ehitaja muster**: Agendi sujuv konfigureerimine ja seadistamine
- 🧵 **Lõimekindlad mustrid**: Samaaegsete vestluste haldamine
- 📋 **Hoidla muster**: Tööriistade ja võimaluste korraldatud haldamine

## 🎯 .NET-i arhitektuurilised eelised

### Ettevõttekasutuseks mõeldud funktsioonid

- **Tugev tüübistus**: Kompileerimisaegne valideerimine ja IntelliSense'i tugi
- **Sõltuvussüstimine**: Sisseehitatud DI-konteineri integratsioon
- **Konfiguratsiooni haldamine**: IConfiguration ja Optionsi mustrid
- **Async/Await**: Esmaklassiline asünkroonse programmeerimise tugi

### Tootmiskõlblikud mustrid

- **Logimise integratsioon**: ILoggeri ja struktureeritud logimise tugi
- **Tervisekontrollid**: Sisseehitatud seire ja diagnostika
- **Konfiguratsiooni valideerimine**: Tugev tüübistus andmemärkustega
- **Vigade käsitlemine**: Struktureeritud erindite haldamine

## 🔧 Tehniline arhitektuur

### .NET-i põhikomponendid

- **Microsoft.Extensions.AI**: Ühtsed tehisintellektiteenuste abstraktsioonid
- **Microsoft.Agents.AI**: Ettevõttekasutuseks mõeldud agentide orkestreerimise raamistik
- **Microsoft Foundry (Responses API)**: Suure jõudlusega API-kliendi mustrid
- **Konfiguratsioonisüsteem**: appsettings.jsoni ja keskkonna integratsioon

### Disainimustrite rakendamine

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Tutvustatud ettevõttemustrid

### 1. **Loomismustrid**

- **Agenditehas**: Agentide tsentraliseeritud loomine ühtse konfiguratsiooniga
- **Ehitaja muster**: Sujuv API keerukaks agendi konfigureerimiseks
- **Singletoni muster**: Jagatud ressursside ja konfiguratsiooni haldamine
- **Sõltuvussüstimine**: Lõtv sidestus ja testitavus

### 2. **Käitumismustrid**

- **Strateegiamuster**: Vahetatavad tööriistade käitamise strateegiad
- **Käsu muster**: Kapseldatud agenditoimingud tagasivõtmise ja uuestitegemise võimalusega
- **Vaatlejamuster**: Sündmustepõhine agentide elutsükli haldamine
- **Mallimeetod**: Standardiseeritud agendi käitamise töövood

### 3. **Struktuurimustrid**

- **Adapteri muster**: Microsoft Foundry (Responses API) integratsioonikiht
- **Dekoraatori muster**: Agendi võimaluste täiustamine
- **Fassaadi muster**: Lihtsustatud agendiga suhtlemise liidesed
- **Proksimuster**: Laisk laadimine ja jõudluse parandamiseks vahemällu salvestamine

## 📚 .NET-i disainipõhimõtted

### SOLID-põhimõtted

- **Üks vastutus**: Igal komponendil on üks selge eesmärk
- **Avatus/suletus**: Laiendatav ilma muutmiseta
- **Liskovi asendusprintsiip**: Liidestel põhinevad tööriistarakendused
- **Liideste eraldamine**: Fokuseeritud ja sidusad liidesed
- **Sõltuvuste ümberpööramine**: Sõltu abstraktsioonidest, mitte konkreetsetest teostustest

### Puhas arhitektuur

- **Domeenikiht**: Agendi ja tööriistade põhialased abstraktsioonid
- **Rakenduskiht**: Agentide orkestreerimine ja töövood
- **Taristukiht**: Microsoft Foundry (Responses API) integratsioon ja välisteenused
- **Esitluskiht**: Kasutajaga suhtlemine ja vastuste vormindamine

## 🔒 Ettevõttelahenduste kaalutlused

### Turvalisus

- **Mandaatide haldamine**: API-võtmete turvaline käsitlemine IConfigurationiga
- **Sisendi valideerimine**: Tugev tüübistus ja andmemärkustega valideerimine
- **Väljundi puhastamine**: Vastuste turvaline töötlemine ja filtreerimine
- **Auditilogimine**: Põhjalik toimingute jälgimine

### Jõudlus

- **Asünkroonsusmustrid**: Mitteblokeerivad I/O-toimingud
- **Ühenduste ühendkogum**: Tõhus HTTP-kliendi haldamine
- **Vahemällu salvestamine**: Vastuste vahemällu salvestamine jõudluse parandamiseks
- **Ressursside haldamine**: Nõuetekohase vabastamise ja puhastamise mustrid

### Skaleeritavus

- **Lõimekindlus**: Agentide samaaegse käivitamise tugi
- **Ressursside ühendkogum**: Ressursside tõhus kasutamine
- **Koormuse haldamine**: Päringusageduse piiramine ja tagasisurve käsitlemine
- **Seire**: Jõudlusmõõdikud ja tervisekontrollid

## 🚀 Tootmiskeskkonda juurutamine

- **Konfiguratsiooni haldamine**: Keskkonnapõhised sätted
- **Logimisstrateegia**: Struktureeritud logimine korrelatsiooni-ID-dega
- **Vigade käsitlemine**: Globaalne erindite käsitlemine koos nõuetekohase taastamisega
- **Seire**: Application Insights ja jõudlusloendurid
- **Testimine**: Ühiktestid, integratsioonitestid ja koormustestimise mustrid

Kas oled valmis .NET-iga ettevõttekasutuseks sobivaid intelligentseid agente looma? Kavandame midagi töökindlat! 🏢✨

## 🚀 Alustamine

Selle näite agendid töötavad protsessisiseselt. Mudeli järelduste tegemiseks kasutavad nad projekti Responses API-t; need ei ole Foundrys registreeritud agendiversioonid. Kinnitatud SDK-paketid märgivad mõned Responsesi ja tööriistade tüübid eksperimentaalseteks; näited lubavad need diagnostikateated selgesõnaliselt.

### Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem
- [Azure'i tellimus](https://azure.microsoft.com/free/), millel on Microsoft Foundry projekt ja Responsesi toega mudelijuurutus
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logige sisse käsuga `az login`

### Nõutavad keskkonnamuutujad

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

### Näidiskood

Koodinäite käivitamiseks

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Või kasutades dotnet CLI-d:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Täieliku koodi leiate siit: [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->