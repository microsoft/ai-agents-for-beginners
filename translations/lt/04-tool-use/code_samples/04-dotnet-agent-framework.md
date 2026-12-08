# 🛠️ Pažangus įrankių naudojimas su Microsoft Foundry (Responses API) (.NET)

## 📋 Mokymosi tikslai

Šiame bloknote demonstruojami įmonės lygio įrankių integravimo šablonai, naudojant .NET skirtą Microsoft Agent Framework kartu su Microsoft Foundry (Responses API). Sužinosite, kaip kurti sudėtingus agentus su keliais specializuotais įrankiais, išnaudojant C# griežtą tipizavimą ir .NET įmonėms skirtas funkcijas.

### Pažangios įrankių galimybės, kurias įvaldysite

- 🔧 **Kelių įrankių architektūra**: Agentų su keliomis specializuotomis galimybėmis kūrimas
- 🎯 **Tipų saugus įrankių vykdymas**: C# kompiliavimo metu atliekamo tikrinimo išnaudojimas
- 📊 **Įmonės įrankių šablonai**: Gamybai paruoštas įrankių kūrimas ir klaidų apdorojimas
- 🔗 **Įrankių komponavimas**: Įrankių derinimas sudėtingoms verslo darbo eigoms

## 🎯 .NET įrankių architektūros privalumai

### Įmonėms skirtos įrankių funkcijos

- **Tikrinimas kompiliavimo metu**: Griežtas tipizavimas užtikrina įrankio parametrų teisingumą
- **Priklausomybių įterpimas**: IoC konteinerio integravimas įrankiams valdyti
- **Async/Await šablonai**: Neblokuojantis įrankių vykdymas ir tinkamas išteklių valdymas
- **Struktūrizuotas registravimas**: Integruotas registravimas įrankių vykdymui stebėti

### Gamybai paruošti šablonai

- **Išimčių apdorojimas**: Išsamus klaidų valdymas naudojant tipizuotas išimtis
- **Išteklių valdymas**: Tinkami atlaisvinimo šablonai ir atminties valdymas
- **Našumo stebėjimas**: Integruota metrikų ir našumo skaitiklių funkcija
- **Konfigūracijos valdymas**: Tipų saugi konfigūracija su tikrinimu

## 🔧 Techninė architektūra

### Pagrindiniai .NET įrankių komponentai

- **Microsoft.Extensions.AI**: Vieningas įrankių abstrakcijos sluoksnis
- **Microsoft.Agents.AI**: Įmonės lygio įrankių orkestravimas
- **Microsoft Foundry (Responses API)**: Didelio našumo API klientas su ryšių telkiniu

### Įrankių vykdymo konvejeris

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

## 🛠️ Įrankių kategorijos ir šablonai

### 1. **Duomenų apdorojimo įrankiai**

- **Įvesties tikrinimas**: Griežtas tipizavimas naudojant duomenų anotacijas
- **Transformavimo operacijos**: Tipų saugus duomenų konvertavimas ir formatavimas
- **Verslo logika**: Srities specifiniai skaičiavimo ir analizės įrankiai
- **Išvesties formatavimas**: Struktūrizuotų atsakymų generavimas

### 2. **Integravimo įrankiai** 

- **API jungtys**: REST paslaugų integravimas naudojant HttpClient
- **Duomenų bazių įrankiai**: Entity Framework integravimas duomenims pasiekti
- **Failų operacijos**: Saugios failų sistemos operacijos su tikrinimu
- **Išorinės paslaugos**: Trečiųjų šalių paslaugų integravimo šablonai

### 3. **Pagalbiniai įrankiai**

- **Teksto apdorojimas**: Eilučių manipuliavimo ir formatavimo priemonės
- **Datos ir laiko operacijos**: Atsižvelgiant į kultūrą atliekami datos ir laiko skaičiavimai
- **Matematiniai įrankiai**: Tikslaus skaičiavimo ir statistinių operacijų įrankiai
- **Tikrinimo įrankiai**: Verslo taisyklių tikrinimas ir duomenų patikra

Pasirengę kurti įmonės lygio agentus su galingomis, tipų saugiomis įrankių galimybėmis .NET aplinkoje? Sukurkime profesionalaus lygio sprendimus! 🏢⚡

## 🚀 Pradžia

Šiame pavyzdyje pateikti agentai veikia tame pačiame procese. Modelio išvadoms gauti jie naudoja projekto Responses API; tai nėra Foundry užregistruotos agentų versijos. Prisegtuose SDK paketuose kai kurie Responses ir įrankių tipai pažymėti kaip eksperimentiniai; pavyzdžiuose šie diagnostiniai pranešimai aiškiai leidžiami.

### Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnė versija
- [Azure prenumerata](https://azure.microsoft.com/free/) su Microsoft Foundry projektu ir modelio diegimu, palaikančiu Responses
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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Arba naudodami dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Visą kodą rasite čia: [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->