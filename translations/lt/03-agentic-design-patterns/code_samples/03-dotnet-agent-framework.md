# 🎨 Agentinio projektavimo šablonai su Microsoft Foundry (Responses API) (.NET)

## 📋 Mokymosi tikslai

Šiame pavyzdyje demonstruojami įmonės lygio projektavimo šablonai, skirti išmaniesiems agentams kurti naudojant Microsoft Agent Framework .NET aplinkoje ir Microsoft Foundry (Responses API) integraciją. Sužinosite profesionalių šablonų ir architektūrinių metodų, dėl kurių agentai yra paruošti naudoti gamybinėje aplinkoje, lengvai prižiūrimi ir plečiami.

### Įmonės lygio projektavimo šablonai

- 🏭 **Gamyklos šablonas**: Standartizuotas agentų kūrimas naudojant priklausomybių įterpimą
- 🔧 **Kūrėjo šablonas**: Lanksti agentų konfigūracija ir paruošimas
- 🧵 **Gijų saugūs šablonai**: Lygiagretus pokalbių valdymas
- 📋 **Saugyklos šablonas**: Tvarkingas įrankių ir galimybių valdymas

## 🎯 .NET būdingi architektūriniai pranašumai

### Įmonėms skirtos funkcijos

- **Statinis tipizavimas**: Kompiliavimo metu atliekamas tikrinimas ir IntelliSense palaikymas
- **Priklausomybių įterpimas**: Integracija su įtaisytaisiais DI konteineriais
- **Konfigūracijos valdymas**: IConfiguration ir Options šablonai
- **Async/Await**: Visavertis asinchroninio programavimo palaikymas

### Gamybinei aplinkai paruošti šablonai

- **Žurnalų integravimas**: ILogger ir struktūrizuotų žurnalų palaikymas
- **Būklės patikros**: Įtaisytasis stebėjimas ir diagnostika
- **Konfigūracijos tikrinimas**: Statinis tipizavimas naudojant duomenų anotacijas
- **Klaidų apdorojimas**: Struktūrizuotas išimčių valdymas

## 🔧 Techninė architektūra

### Pagrindiniai .NET komponentai

- **Microsoft.Extensions.AI**: Suvienodintos DI paslaugų abstrakcijos
- **Microsoft.Agents.AI**: Įmonės lygio agentų orkestravimo sistema
- **Microsoft Foundry (Responses API)**: Didelio našumo API kliento šablonai
- **Konfigūracijos sistema**: appsettings.json ir aplinkos integravimas

### Projektavimo šablonų įgyvendinimas

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Demonstruojami įmonės lygio šablonai

### 1. **Kūrimo šablonai**

- **Agentų gamykla**: Centralizuotas agentų kūrimas naudojant nuoseklią konfigūraciją
- **Kūrėjo šablonas**: Lanksti API sudėtingai agentų konfigūracijai
- **Viengubo egzemplioriaus šablonas**: Bendrų išteklių ir konfigūracijos valdymas
- **Priklausomybių įterpimas**: Laisvas susiejimas ir testuojamumas

### 2. **Elgsenos šablonai**

- **Strategijos šablonas**: Keičiamos įrankių vykdymo strategijos
- **Komandos šablonas**: Inkapsuliuotos agento operacijos su anuliavimo/ir pakartojimo funkcija
- **Stebėtojo šablonas**: Įvykiais grindžiamas agento gyvavimo ciklo valdymas
- **Šablono metodo šablonas**: Standartizuotos agentų vykdymo darbo eigos

### 3. **Struktūriniai šablonai**

- **Adapterio šablonas**: Microsoft Foundry (Responses API) integravimo sluoksnis
- **Dekoratoriaus šablonas**: Agentų galimybių išplėtimas
- **Fasado šablonas**: Supaprastintos agentų sąveikos sąsajos
- **Tarpinio objekto šablonas**: Tingusis įkėlimas ir spartinančioji atmintinė našumui pagerinti

## 📚 .NET projektavimo principai

### SOLID principai

- **Vienos atsakomybės principas**: Kiekvienas komponentas turi vieną aiškią paskirtį
- **Atviras/uždaras**: Išplečiamas nekeičiant esamos realizacijos
- **Liskovo pakeičiamumo principas**: Įrankių realizavimas pagal sąsajas
- **Sąsajų atskyrimo principas**: Tikslingos, vientisos sąsajos
- **Priklausomybių apvertimo principas**: Priklausykite nuo abstrakcijų, o ne konkrečių realizacijų

### Švari architektūra

- **Domeno sluoksnis**: Pagrindinės agentų ir įrankių abstrakcijos
- **Taikomosios programos sluoksnis**: Agentų orkestravimas ir darbo eigos
- **Infrastruktūros sluoksnis**: Microsoft Foundry (Responses API) integravimas ir išorinės paslaugos
- **Pateikimo sluoksnis**: Naudotojo sąveika ir atsakymų formatavimas

## 🔒 Įmonės lygio aspektai

### Sauga

- **Prisijungimo duomenų valdymas**: Saugus API raktų tvarkymas naudojant IConfiguration
- **Įvesties tikrinimas**: Statinis tipizavimas ir duomenų anotacijų tikrinimas
- **Išvesties išvalymas**: Saugus atsakymų apdorojimas ir filtravimas
- **Audito žurnalai**: Išsamus operacijų sekimas

### Našumas

- **Asinchroninio programavimo šablonai**: Neužblokuojančios įvesties/išvesties operacijos
- **Ryšių telkinys**: Efektyvus HTTP klientų valdymas
- **Spartinančioji atmintinė**: Atsakymų saugojimas spartinančiojoje atmintinėje našumui pagerinti
- **Išteklių valdymas**: Tinkamas išteklių atlaisvinimas ir išvalymas

### Mastelio keitimas

- **Gijų saugumas**: Lygiagretaus agentų vykdymo palaikymas
- **Išteklių telkinys**: Efektyvus išteklių naudojimas
- **Apkrovos valdymas**: Spartos ribojimas ir apkrovos slopinimo valdymas
- **Stebėjimas**: Našumo metrikos ir būklės patikros

## 🚀 Diegimas gamybinėje aplinkoje

- **Konfigūracijos valdymas**: Aplinkai pritaikyti parametrai
- **Žurnalų strategija**: Struktūrizuoti žurnalai su koreliacijos ID
- **Klaidų apdorojimas**: Visuotinis išimčių apdorojimas ir tinkamas atkūrimas
- **Stebėjimas**: Programos įžvalgos ir našumo skaitikliai
- **Testavimas**: Vienetų, integracinio ir apkrovos testavimo šablonai

Pasiruošę kurti įmonės lygio išmaniuosius agentus su .NET? Sukurkime patikimą architektūrą! 🏢✨

## 🚀 Pradžia

Šiame pavyzdyje pateikti agentai veikia tame pačiame procese. Modelio išvadoms gauti jie iškviečia projekto Responses API; jie nėra Foundry užregistruotos agentų versijos. Prisegtuose SDK paketuose kai kurie Responses ir įrankių tipai pažymėti kaip eksperimentiniai; pavyzdžiuose šie diagnostiniai pranešimai aiškiai įjungti.

### Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ar naujesnė
- „ [Azure“ prenumerata](https://azure.microsoft.com/free/) su Microsoft Foundry projektu ir Responses palaikančio modelio dieginiu
- — [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prisijunkite naudodami `az login`

### Būtini aplinkos kintamieji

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

### Pavyzdžio kodas

Norėdami paleisti kodo pavyzdį,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Arba naudodami dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Žr. [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) visą kodą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->