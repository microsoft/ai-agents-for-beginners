# 🛠️ Pažangus įrankių naudojimas su Microsoft Foundry (Responses API) (.NET)

## 📋 Mokymosi tikslai

Šiame bloknote demonstruojami įmonėms skirti įrankių integravimo šablonai, naudojant Microsoft Agent Framework su .NET ir Microsoft Foundry (Responses API). Išmoksite kurti sudėtingus agentus su keliais specializuotais įrankiais, pasitelkdami C#kalbos griežtą tipų sistemą ir .NET įmonėms skirtas funkcijas.

### Pažangios įrankių galimybės, kurias įvaldysite

- 🔧 **Kelių įrankių architektūra**: Agentų su keliomis specializuotomis galimybėmis kūrimas
- 🎯 **Tipų saugus įrankių vykdymas**: Pasitelkiant C#kalbos kompiliavimo metu atliekamą tikrinimą
- 📊 **Įmonėms skirti įrankių šablonai**: Gamybai parengtas įrankių dizainas ir klaidų apdorojimas
- 🔗 **Įrankių komponavimas**: Įrankių derinimas sudėtingoms verslo darbo eigoms

## 🎯 .NET įrankių architektūros privalumai

### Įmonėms skirtos įrankių funkcijos

- **Tikrinimas kompiliavimo metu**: Griežtas tipų tikrinimas užtikrina teisingus įrankių parametrus
- **Priklausomybių įterpimas**: IoC konteinerio integravimas įrankiams valdyti
- **Asinchroninio/Await šablonai**: Neblokuojantis įrankių vykdymas tinkamai valdant išteklius
- **Struktūrizuotas registravimas**: Integruotas registravimas, skirtas įrankių vykdymui stebėti

### Gamybai parengti šablonai

- **Išimčių apdorojimas**: Visapusiškas klaidų valdymas naudojant tipizuotas išimtis
- **Išteklių valdymas**: Tinkami išteklių atlaisvinimo šablonai ir atminties valdymas
- **Našumo stebėjimas**: Integruotos metrikos ir našumo skaitikliai
- **Konfigūracijos valdymas**: Tipų saugi konfigūracija su tikrinimu

## 🔧 Techninė architektūra

### Pagrindiniai .NET įrankių komponentai

- **Microsoft.Extensions.AI**: Vieningas įrankių abstrakcijos sluoksnis
- **Microsoft.Agents.AI**: Įmonėms skirta įrankių orkestracija
- **Microsoft Foundry (Responses API)**: Didelio našumo API klientas su jungčių telkiniu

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

- **Įvesties tikrinimas**: Griežtas tipų tikrinimas naudojant duomenų anotacijas
- **Transformavimo operacijos**: Tipų saugus duomenų konvertavimas ir formatavimas
- **Verslo logika**: Konkrečiai sričiai skirti skaičiavimo ir analizės įrankiai
- **Išvesties formatavimas**: Struktūrizuotų atsakymų generavimas

### 2. **Integravimo įrankiai** 

- **API jungtys**: RESTful paslaugų integravimas naudojant HttpClient
- **Duomenų bazės įrankiai**: Entity Framework integravimas duomenims pasiekti
- **Failų operacijos**: Saugios failų sistemos operacijos su tikrinimu
- **Išorinės paslaugos**: Trečiųjų šalių paslaugų integravimo šablonai

### 3. **Pagalbiniai įrankiai**

- **Teksto apdorojimas**: Eilučių manipuliavimo ir formatavimo priemonės
- **Datos/laiko operacijos**: Kultūrai pritaikyti datos/ir laiko skaičiavimai
- **Matematiniai įrankiai**: Tikslaus skaičiavimo ir statistinių operacijų priemonės
- **Tikrinimo įrankiai**: Verslo taisyklių tikrinimas ir duomenų patikra

Pasiruošę kurti įmonėms skirtus agentus su galingomis, tipų saugiomis įrankių galimybėmis .NET aplinkoje? Sukurkime profesionalaus lygio sprendimus! 🏢⚡

## 🚀 Pradžia

Šiame pavyzdyje agentai veikia tame pačiame procese. Modelio išvadoms gauti jie iškviečia projekto Responses API; tai nėra Foundry registruotos agentų versijos. Prisegtų SDK paketų kai kurie Responses ir įrankių tipai pažymėti kaip eksperimentiniai; pavyzdžiuose aiškiai įjungiami šių diagnostikos pranešimų leidimai.

### Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnė versija
- „Azure“ [prenumerata](https://azure.microsoft.com/free/) su Microsoft Foundry projektu ir Responses palaikančiu modelio dieginiu
- „Azure“ [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prisijunkite naudodami `az login`

### Privalomieji aplinkos kintamieji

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

Žr. [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) – visą kodą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->