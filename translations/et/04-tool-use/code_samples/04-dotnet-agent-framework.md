# 🛠️ Täiustatud tööriistade kasutamine Microsoft Foundryga (Responses API) (.NET)

## 📋 Õpieesmärgid

See märkmik tutvustab ettevõttekvaliteediga tööriistade integreerimise mustreid, kasutades .NET-is Microsoft Agent Frameworki koos Microsoft Foundryga (Responses API). Õpid looma keerukaid agente, millel on mitu eriotstarbelist tööriista, kasutades C#-i tugevat tüübikontrolli ja .NET-i ettevõttekasutuseks mõeldud funktsioone.

### Täiustatud tööriistade võimalused, mida omandad

- 🔧 **Mitme tööriistaga arhitektuur**: mitme eriotstarbelise võimekusega agentide loomine
- 🎯 **Tüübikindel tööriistade käivitamine**: C#-i kompileerimisaegse valideerimise kasutamine
- 📊 **Ettevõttekasutuseks mõeldud tööriistamustrid**: tootmiseks valmis tööriistade disain ja veahaldus
- 🔗 **Tööriistade kombineerimine**: tööriistade ühendamine keerukate äriprotsesside jaoks

## 🎯 .NET-i tööriista arhitektuuri eelised

### Ettevõttekasutuseks mõeldud tööriistade funktsioonid

- **Kompileerimisaegne valideerimine**: tugev tüübikontroll tagab tööriista parameetrite korrektsuse
- **Sõltuvuste sisestamine**: IoC-konteineri integreerimine tööriistade haldamiseks
- **Async/Await-mustrid**: mitteblokeeriv tööriistade käivitamine koos nõuetekohase ressursihaldusega
- **Struktureeritud logimine**: sisseehitatud logimise integreerimine tööriistade käivitamise jälgimiseks

### Tootmiseks valmis mustrid

- **Erindite käsitlemine**: põhjalik veahaldus tüübistatud erinditega
- **Ressursside haldamine**: nõuetekohased vabastamismustrid ja mäluhaldus
- **Jõudluse jälgimine**: sisseehitatud mõõdikud ja jõudlusloendurid
- **Konfiguratsiooni haldamine**: tüübikindel konfiguratsioon koos valideerimisega

## 🔧 Tehniline arhitektuur

### .NET-i tööriistade põhikomponendid

- **Microsoft.Extensions.AI**: ühtne tööriistade abstraktsioonikiht
- **Microsoft.Agents.AI**: ettevõttekvaliteediga tööriistade orkestreerimine
- **Microsoft Foundry (Responses API)**: suure jõudlusega API klient ühenduste kogumiga

### Tööriistade käivitamise konveier

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Tööriistade kategooriad ja mustrid

### 1. **Andmetöötluse tööriistad**

- **Sisendi valideerimine**: tugev tüübikontroll andmemärkustega
- **Teisendustoimingud**: tüübikindel andmete teisendamine ja vormindamine
- **Äriloogika**: valdkonnapõhised arvutus- ja analüüsitööriistad
- **Väljundi vormindamine**: struktureeritud vastuste genereerimine

### 2. **Integreerimistööriistad** 

- **API-ühendused**: RESTful-teenuste integreerimine HttpClientiga
- **Andmebaasitööriistad**: Entity Frameworki integreerimine andmetele juurdepääsuks
- **Failitoimingud**: turvalised failisüsteemi toimingud koos valideerimisega
- **Välisteenused**: kolmandate osapoolte teenuste integreerimise mustrid

### 3. **Utiliiditööriistad**

- **Tekstitöötlus**: stringide muutmise ja vormindamise utiliidid
- **Kuupäeva- ja kellaajatoimingud**: kultuurisätteid arvestavad kuupäeva- ja kellaajaarvutused
- **Matemaatikatööriistad**: täppisarvutused ja statistilised toimingud
- **Valideerimistööriistad**: ärireeglite valideerimine ja andmete kontrollimine

Kas oled valmis looma .NET-is ettevõttekvaliteediga agente, millel on võimsad ja tüübikindlad tööriistavõimalused? Kujundame professionaalse kvaliteediga lahendusi! 🏢⚡

## 🚀 Alustamine

Selle näite agendid töötavad protsessi sees. Mudeli järelduste tegemiseks kutsuvad nad projekti Responses API-t; need pole Foundrys registreeritud agendiversioonid. Fikseeritud SDK-pakettides on mõned Responsesi ja tööriistade tüübid märgitud eksperimentaalseteks; näidetes lubatakse need diagnostikateated selgesõnaliselt.

### Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem
- [Azure'i tellimus](https://azure.microsoft.com/free/), millel on Microsoft Foundry projekt ja Responsesi toega mudeli juurutus
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logi sisse käsuga `az login`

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Või dotnet CLI-d kasutades:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Täieliku koodi leiad failist [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->