# 🛠️ Täiustatud tööriistakasutus Microsoft Foundryga (Responses API) (.NET)

## 📋 Õpieesmärgid

See märkmik tutvustab Microsoft Agent Frameworki abil .NET-is Microsoft Foundryga ettevõttekasutuseks sobivaid tööriistade integreerimise mustreid (Responses API). Õpid looma keerukaid agente mitme eriotstarbelise tööriistaga, kasutades C##-i tugevat tüübistust ja .NET-i ettevõttefunktsioone.

### Täiustatud tööriistavõimalused, mida omandad

- 🔧 **Mitme tööriista arhitektuur**: Mitme eriotstarbelise võimekusega agentide loomine
- 🎯 **Tüübikindel tööriistade käivitamine**: C##-i kompileerimisaegse valideerimise rakendamine
- 📊 **Ettevõttekasutuseks mõeldud tööriistamustrid**: Tootmiskõlblik tööriistadisain ja veahaldus
- 🔗 **Tööriistade kombineerimine**: Tööriistade ühendamine keerukate äriprotsesside jaoks

## 🎯 .NET-i tööriistaarhitektuuri eelised

### Ettevõttekasutuseks mõeldud tööriistafunktsioonid

- **Kompileerimisaegne valideerimine**: Tugev tüübistus tagab tööriista parameetrite korrektsuse
- **Sõltuvuste sisestamine**: IoC-konteineri integreerimine tööriistade haldamiseks
- **Asünkroonsed/await-mustrid**: Mitteblokeeriv tööriistade käivitamine koos nõuetekohase ressursihaldusega
- **Struktureeritud logimine**: Sisseehitatud logimise integreerimine tööriistade käivitamise jälgimiseks

### Tootmiskõlblikud mustrid

- **Erandite käsitlemine**: Põhjalik veahaldus tüübistatud eranditega
- **Ressursihaldus**: Korrektsed vabastamismustrid ja mäluhaldus
- **Jõudluse jälgimine**: Sisseehitatud mõõdikud ja jõudlusloendurid
- **Konfiguratsioonihaldus**: Tüübikindel konfiguratsioon koos valideerimisega

## 🔧 Tehniline arhitektuur

### Põhilised .NET-i tööriistakomponendid

- **Microsoft.Extensions.AI**: Ühtne tööriistade abstraktsioonikiht
- **Microsoft.Agents.AI**: Ettevõttekasutuseks sobiv tööriistade orkestreerimine
- **Microsoft Foundry (Responses API)**: Suure jõudlusega API-klient koos ühenduste ühiskasutusega

### Tööriista käivitamise konveier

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

## 🛠️ Tööriistakategooriad ja mustrid

### 1. **Andmetöötlustööriistad**

- **Sisendi valideerimine**: Tugev tüübistus koos andmemärkustega
- **Teisendustoimingud**: Tüübikindel andmete teisendamine ja vormindamine
- **Äriloogika**: Valdkonnapõhised arvutus- ja analüüsitööriistad
- **Väljundi vormindamine**: Struktureeritud vastuste loomine

### 2. **Integreerimistööriistad** 

- **API-ühendused**: REST-teenuste integreerimine HttpClienti abil
- **Andmebaasitööriistad**: Entity Frameworki integreerimine andmetele juurdepääsuks
- **Failitoimingud**: Turvalised failisüsteemitoimingud koos valideerimisega
- **Välisteenused**: Kolmandate osapoolte teenuste integreerimise mustrid

### 3. **Utiliidid**

- **Tekstitöötlus**: Stringide töötlemise ja vormindamise utiliidid
- **Kuupäeva/ja kellaaja toimingud**: Kultuurisätteid arvestavad kuupäeva-/ja kellaajaarvutused
- **Matemaatikatööriistad**: Täppisarvutused ja statistilised toimingud
- **Valideerimistööriistad**: Ärireeglite valideerimine ja andmete kontrollimine

Kas oled valmis looma .NET-is võimsaid tüübikindlaid tööriistu kasutavaid ettevõttekõlblikke agente? Kavandame professionaalseid lahendusi! 🏢⚡

## 🚀 Alustamine

Selle näite agendid töötavad protsessi sees. Mudeli järelduste tegemiseks kasutavad nad projekti Responses API-t; need pole Foundrys registreeritud agendiversioonid. Kinnitatud SDK-pakettides on mõned Responsesi ja tööriistade tüübid märgitud eksperimentaalseteks; näidetes lubatakse nende diagnostikateated selgesõnaliselt.

### Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem
- Azure'i [tellimus](https://azure.microsoft.com/free/) koos Microsoft Foundry projekti ja Responses API-d toetava mudelijuurutusega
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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Või dotnet CLI abil:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Vaata [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) täielikku koodi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->