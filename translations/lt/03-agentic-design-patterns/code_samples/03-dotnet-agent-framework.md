# 🎨 Agentinio projektavimo šablonai su Microsoft Foundry (Responses API) (.NET)

## 📋 Mokymosi tikslai

Šiame pavyzdyje demonstruojami įmonių lygio projektavimo šablonai, skirti kurti išmaniuosius agentus naudojant Microsoft Agent Framework .NET aplinkoje ir integruojant Microsoft Foundry (Responses API). Susipažinsite su profesionaliais šablonais ir architektūriniais metodais, padedančiais paruošti agentus darbui gamybinėje aplinkoje, užtikrinti jų priežiūrą ir mastelio keitimą.

### Įmonių projektavimo šablonai

- 🏭 **Gamyklos šablonas**: Standartizuotas agentų kūrimas naudojant priklausomybių įterpimą
- 🔧 **Kūrimo priemonės šablonas**: Sklandi agento konfigūracija ir sąranka
- 🧵 **Saugių gijų šablonai**: Lygiagretus pokalbių valdymas
- 📋 **Saugyklos šablonas**: Tvarkingas įrankių ir galimybių valdymas

## 🎯 .NET specifiniai architektūros privalumai

### Įmonių funkcijos

- **Griežtas tipizavimas**: Kompiliavimo metu atliekamas tikrinimas ir IntelliSense palaikymas
- **Priklausomybių įterpimas**: Integracija su įtaisytuoju DI konteineriu
- **Konfigūracijos valdymas**: IConfiguration ir Options šablonai
- **Async/Await**: Pirminis asinchroninio programavimo palaikymas

### Gamybinei aplinkai paruošti šablonai

- **Žurnalų integravimas**: ILogger ir struktūrizuotų žurnalų palaikymas
- **Būklės patikros**: Įtaisytasis stebėjimas ir diagnostika
- **Konfigūracijos tikrinimas**: Griežtas tipizavimas naudojant duomenų anotacijas
- **Klaidų apdorojimas**: Struktūrizuotas išimčių valdymas

## 🔧 Techninė architektūra

### Pagrindiniai .NET komponentai

- **Microsoft.Extensions.AI**: Suvienodintos DI paslaugų abstrakcijos
- **Microsoft.Agents.AI**: Įmonėms skirtas agentų orkestravimo karkasas
- **Microsoft Foundry (Responses API)**: Didelio našumo API kliento šablonai
- **Konfigūracijos sistema**: appsettings.json ir aplinkos integracija

### Projektavimo šablonų įgyvendinimas

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Demonstruojami įmonių šablonai

### 1. **Kūrimo šablonai**

- **Agentų gamykla**: Centralizuotas agentų kūrimas su nuoseklia konfigūracija
- **Kūrimo priemonės šablonas**: Sklandi API sudėtingai agentų konfigūracijai
- **Singleton šablonas**: Bendrinami ištekliai ir konfigūracijos valdymas
- **Priklausomybių įterpimas**: Laisvas susiejimas ir galimybė testuoti

### 2. **Elgsenos šablonai**

- **Strategijos šablonas**: Keičiamos įrankių vykdymo strategijos
- **Komandos šablonas**: Inkapsuliuotos agento operacijos su anuliavimo ir pakartojimo funkcijomis
- **Stebėtojo šablonas**: Įvykiais pagrįstas agento gyvavimo ciklo valdymas
- **Šabloninio metodo šablonas**: Standartizuotos agento vykdymo sekos

### 3. **Struktūriniai šablonai**

- **Adapterio šablonas**: Microsoft Foundry (Responses API) integravimo sluoksnis
- **Dekoratoriaus šablonas**: Agentų galimybių išplėtimas
- **Fasado šablonas**: Supaprastintos sąsajos sąveikai su agentais
- **Tarpinio serverio šablonas**: Tingusis įkėlimas ir spartinančioji atmintinė našumui užtikrinti

## 📚 .NET projektavimo principai

### SOLID principai

- **Vienintelė atsakomybė**: Kiekvienas komponentas turi vieną aiškią paskirtį
- **Atviras / uždaras**: Galimybė plėsti nekeičiant
- **Liskovo substitucija**: Sąsajomis pagrįsti įrankių įgyvendinimai
- **Sąsajų atskyrimas**: Tikslinės, darnios sąsajos
- **Priklausomybių inversija**: Priklausyti nuo abstrakcijų, o ne konkrečių realizacijų

### Švari architektūra

- **Domeno sluoksnis**: Pagrindinės agentų ir įrankių abstrakcijos
- **Programos sluoksnis**: Agentų orkestravimas ir darbo sekos
- **Infrastruktūros sluoksnis**: Microsoft Foundry (Responses API) integracija ir išorinės paslaugos
- **Pateikimo sluoksnis**: Naudotojų sąveika ir atsakymų formatavimas

## 🔒 Įmonių aspektai

### Sauga

- **Kredencialų valdymas**: Saugus API raktų tvarkymas naudojant IConfiguration
- **Įvesties tikrinimas**: Griežtas tipizavimas ir tikrinimas pagal duomenų anotacijas
- **Išvesties valymas**: Saugus atsakymų apdorojimas ir filtravimas
- **Audito žurnalai**: Išsamus operacijų sekimas

### Našumas

- **Asinchroniniai šablonai**: Neblokuojančios įvesties ir išvesties operacijos
- **Ryšių telkinys**: Efektyvus HTTP klientų valdymas
- **Spartinimas**: Atsakymų spartinančioji atmintinė geresniam našumui
- **Išteklių valdymas**: Tinkamas išteklių atlaisvinimas ir išvalymo šablonai

### Mastelio keitimas

- **Gijų sauga**: Lygiagretaus agentų vykdymo palaikymas
- **Išteklių telkiniai**: Efektyvus išteklių naudojimas
- **Apkrovos valdymas**: Užklausų dažnio ribojimas ir atgalinio slėgio valdymas
- **Stebėjimas**: Našumo metrikos ir būklės patikros

## 🚀 Diegimas gamybinėje aplinkoje

- **Konfigūracijos valdymas**: Aplinkai pritaikyti parametrai
- **Žurnalų strategija**: Struktūrizuoti žurnalai su koreliacijos ID
- **Klaidų apdorojimas**: Visuotinis išimčių apdorojimas ir tinkamas atkūrimas
- **Stebėjimas**: Programos įžvalgos ir našumo skaitikliai
- **Testavimas**: Vienetiniai, integraciniai ir apkrovos testai

Pasiruošę kurti įmonių lygio išmaniuosius agentus su .NET? Sukurkime patikimą architektūrą! 🏢✨

## 🚀 Pradžia

Šiame pavyzdyje pateikti agentai veikia tame pačiame procese. Modelio išvadoms jie kviečia projekto Responses API; tai nėra Foundry užregistruotos agentų versijos. Kai kuriuos Responses ir įrankių tipus prisegtuose SDK paketuose žymi kaip eksperimentinius; pavyzdžiuose aiškiai įjungiami su šiais diagnostikos pranešimais susiję nustatymai.

### Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnis
- [Azure prenumerata](https://azure.microsoft.com/free/) su Microsoft Foundry projektu ir Responses palaikančiu modelio diegimu
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prisijunkite naudodami `az login`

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

### Pavyzdinis kodas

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

Visą kodą rasite čia: [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->