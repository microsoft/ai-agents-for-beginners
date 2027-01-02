# 🎨 Agentipõhise disaini mustrid Microsoft Foundrys (Responses API) (.NET)

## 📋 Õpieesmärgid

See näide tutvustab ettevõttekasutuseks sobivaid disainimustreid intelligentsete agentide loomiseks, kasutades .NET-is Microsoft Agent Frameworki koos Microsoft Foundry (Responses API) integratsiooniga. Õpid professionaalseid mustreid ja arhitektuurilisi lähenemisviise, mille abil muuta agendid tootmiskeskkonna jaoks valmis, hooldatavaks ja skaleeritavaks.

### Ettevõttekasutuseks mõeldud disainimustrid

- 🏭 **Tehase muster**: Standardiseeritud agentide loomine sõltuvussüstimise abil
- 🔧 **Koostaja muster**: Agendi sujuv konfiguratsioon ja seadistamine
- 🧵 **Lõimede ohutud mustrid**: Samaaegsete vestluste haldamine
- 📋 **Hoidla muster**: Tööriistade ja võimaluste korraldatud haldamine

## 🎯 .NET-i arhitektuuri eelised

### Ettevõttefunktsioonid

- **Tugev tüübikontroll**: Kompileerimisaegne valideerimine ja IntelliSense'i tugi
- **Sõltuvussüstimine**: Sisseehitatud DI-konteineri integratsioon
- **Konfiguratsiooni haldamine**: IConfigurationi ja Optionsi mustrid
- **Async/Await**: Esmajärguline asünkroonse programmeerimise tugi

### Tootmiskeskkonnaks valmis mustrid

- **Logimise integratsioon**: ILoggeri ja struktureeritud logimise tugi
- **Tervisekontrollid**: Sisseehitatud seire ja diagnostika
- **Konfiguratsiooni valideerimine**: Tugev tüübikontroll koos andmemärkustega
- **Vigade käsitlemine**: Struktureeritud erandihaldus

## 🔧 Tehniline arhitektuur

### Peamised .NET-i komponendid

- **Microsoft.Extensions.AI**: Ühtsed tehisintellekti teenuste abstraktsioonid
- **Microsoft.Agents.AI**: Ettevõttekasutuseks mõeldud agentide orkestreerimise raamistik
- **Microsoft Foundry (Responses API)**: Suure jõudlusega API-kliendi mustrid
- **Konfiguratsioonisüsteem**: appsettings.json-i ja keskkonna integratsioon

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

- **Agenditehas**: Agentide keskne loomine ühtse konfiguratsiooniga
- **Koostaja muster**: Sujuv API keerukate agentide seadistamiseks
- **Singletoni muster**: Jagatud ressursside ja konfiguratsiooni haldamine
- **Sõltuvussüstimine**: Lõtv sidusus ja testitavus

### 2. **Käitumismustrid**

- **Strateegiamuster**: Vahetatavad tööriistade käivitamise strateegiad
- **Käsu muster**: Kapseldatud agenditoimingud tagasivõtmise/ja uuesti tegemise võimalusega
- **Vaatleja muster**: Sündmuspõhine agendi elutsükli haldamine
- **Mallimeetod**: Standardiseeritud agendi käivitamise töövood

### 3. **Struktuurimustrid**

- **Adapteri muster**: Microsoft Foundry (Responses API) integratsioonikiht
- **Dekoraatori muster**: Agendi võimaluste laiendamine
- **Fassaadimuster**: Lihtsustatud agendiga suhtlemise liidesed
- **Proksimuster**: Laisk laadimine ja vahemällu salvestamine jõudluse parandamiseks

## 📚 .NET-i disainipõhimõtted

### SOLID-põhimõtted

- **Üks vastutus**: Igal komponendil on üks selge eesmärk
- **Avatud/suletud**: Laiendatav ilma muutmata
- **Liskovi asenduspõhimõte**: Liidesepõhised tööriistateostused
- **Liideste eraldamise põhimõte**: Keskendunud ja sidusad liidesed
- **Sõltuvuste pööramise põhimõte**: Sõltu abstraktsioonidest, mitte konkreetsetest teostustest

### Puhas arhitektuur

- **Domeenikiht**: Agendi ja tööriistade põhialused
- **Rakenduskiht**: Agentide orkestreerimine ja töövood
- **Taristukiht**: Microsoft Foundry (Responses API) integratsioon ja välisteenused
- **Esitluskiht**: Kasutajaga suhtlemine ja vastuste vormindamine

## 🔒 Ettevõttekasutuse kaalutlused

### Turvalisus

- **Mandaatide haldamine**: API-võtmete turvaline käsitlemine IConfigurationi abil
- **Sisendi valideerimine**: Tugev tüübikontroll ja andmemärkustega valideerimine
- **Väljundi puhastamine**: Vastuste turvaline töötlemine ja filtreerimine
- **Auditilogimine**: Toimingute põhjalik jälgimine

### Jõudlus

- **Asünkroonsusmustrid**: Mitteblokeerivad I/O-toimingud
- **Ühenduste ühiskasutus**: Tõhus HTTP-kliendi haldamine
- **Vahemällu salvestamine**: Vastuste vahemällu salvestamine jõudluse parandamiseks
- **Ressursside haldamine**: Õiged vabastamis- ja puhastamismustrid

### Skaleeritavus

- **Lõimede ohutus**: Samaaegse agentide käivitamise tugi
- **Ressursside ühiskasutus**: Ressursside tõhus kasutamine
- **Koormuse haldamine**: Päringumäära piiramine ja tagasisurve käsitlemine
- **Seire**: Jõudlusmõõdikud ja tervisekontrollid

## 🚀 Tootmiskeskkonda juurutamine

- **Konfiguratsiooni haldamine**: Keskkonnapõhised sätted
- **Logimisstrateegia**: Struktureeritud logimine korrelatsiooni-ID-dega
- **Vigade käsitlemine**: Globaalne erandite käsitlemine koos asjakohase taastamisega
- **Seire**: Rakenduse ülevaated ja jõudlusloendurid
- **Testimine**: Ühiktestid, integratsioonitestid ja koormustestimise mustrid

Kas oled valmis looma .NET-iga ettevõttekasutuseks sobivaid intelligentseid agente? Kavandame midagi töökindlat! 🏢✨

## 🚀 Alustamine

Selle näite agendid töötavad protsessi sees. Järelduste tegemiseks kutsuvad nad projekti Responses API-t; need ei ole Foundrys registreeritud agendiversioonid. SDK fikseeritud paketiversioonid märgivad mõned Responses API ja tööriistade tüübid eksperimentaalseteks; näidetes lubatakse need diagnostikateated selgesõnaliselt.

### Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem
- Azure'i [tellimus](https://azure.microsoft.com/free/) koos Microsoft Foundry projektiga ja Responses API-d toetava mudeli juurutusega
- Azure'i [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logi sisse käsuga `az login`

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

Või dotnet CLI abil:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Vaata [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) täielikku koodi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->