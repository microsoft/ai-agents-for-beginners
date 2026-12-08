# 🔍 Susipažinkite su „Microsoft Agent Framework“ – pagrindinis agentas (.NET)

## 📋 Mokymosi tikslai

Šiame pavyzdyje nagrinėjamos pagrindinės „Microsoft Agent Framework“ sąvokos, įgyvendinant paprastą agentą .NET aplinkoje. Susipažinsite su pagrindiniais agentinių sistemų šablonais ir sužinosite, kaip veikia išmanieji agentai, naudojant C# ir .NET ekosistemą.

### Ką sužinosite

- 🏗️ **Agentų architektūra**: Pagrindinės AI agentų struktūros supratimas .NET aplinkoje
- 🛠️ **Įrankių integravimas**: Kaip agentai naudoja išorines funkcijas galimybėms išplėsti  
- 💬 **Pokalbio eiga**: Kelių ėjimų pokalbių ir konteksto valdymas naudojant seansų valdymą
- 🔧 **Konfigūravimo šablonai**: Geriausios agentų nustatymo ir valdymo praktikos .NET aplinkoje

## 🎯 Pagrindinės aptariamos sąvokos

### Agentinių sistemų principai

- **Autonomija**: Kaip agentai savarankiškai priima sprendimus naudodami .NET AI abstrakcijas
- **Reaktyvumas**: Reagavimas į aplinkos pokyčius ir naudotojų įvestį
- **Proaktyvumas**: Iniciatyvos rodymas atsižvelgiant į tikslus ir kontekstą
- **Socialiniai gebėjimai**: Sąveika natūralia kalba agentų seansuose

### Techniniai komponentai

- **AIAgent**: Pagrindinis agentų orkestravimas ir pokalbių valdymas (.NET)
- **Įrankių funkcijos**: Agentų galimybių plėtimas naudojant C# metodus ir atributus
- **„Microsoft Foundry“ integravimas**: Kalbos modelių naudojimas per „Microsoft Foundry Responses API“
- **Saugus konfigūravimas**: Aplinkos kintamaisiais pagrįstas galinių punktų valdymas

## 🔧 Technologijų rinkinys

### Pagrindinės technologijos

- „Microsoft Agent Framework“ (.NET)
- „Microsoft Foundry“ (Responses API) integravimas
- Azure.AI.Projects kliento šablonai
- Procesų aplinkos kintamaisiais pagrįsta konfigūracija

### Agentų galimybės

- Natūralios kalbos supratimas ir generavimas
- Funkcijų iškvietimas ir įrankių naudojimas su C# atributais
- Kontekstą atitinkantys atsakymai pokalbių seansuose
- Išplečiama architektūra su priklausomybių įterpimo šablonais

## 📚 Sistemų palyginimas

Šiame pavyzdyje parodomas „Microsoft Agent Framework“ metodas, palyginti su kitomis agentinėmis sistemomis:

| Funkcija | „Microsoft Agent Framework“ | Kitos sistemos |
|---------|-------------------------|------------------|
| **Integravimas** | Glaudi integracija su „Microsoft“ ekosistema | Įvairus suderinamumas |
| **Paprastumas** | Aiški, intuityvi API | Dažnai sudėtingas nustatymas |
| **Išplečiamumas** | Lengvas įrankių integravimas | Priklauso nuo sistemos |
| **Parengta įmonėms** | Sukurta gamybinei aplinkai | Priklauso nuo sistemos |

## 🚀 Pradžia

Šiame pavyzdyje pateikti agentai veikia procese. Modelio išvadoms jie iškviečia projekto „Responses API“; „Foundry“ jie nėra registruoti agentų variantai. Prisegtieji SDK paketai kai kuriuos „Responses“ ir įrankių tipus žymi kaip eksperimentinius; pavyzdžiuose šių diagnostikos pranešimų aiškiai atsisakoma.

### Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnė versija
- [„Azure“ prenumerata](https://azure.microsoft.com/free/) su „Microsoft Foundry“ projektu ir modelio dieginiu, palaikančiu „Responses“
- [„Azure CLI“](https://learn.microsoft.com/cli/azure/install-azure-cli) — prisijunkite naudodami `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Arba naudodami dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Visą kodą rasite faile [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Pagrindinės išvados

1. **Agentų architektūra**: „Microsoft Agent Framework“ suteikia aiškų ir tipų saugumą užtikrinantį būdą AI agentams kurti .NET aplinkoje
2. **Įrankių integravimas**: Funkcijos, pažymėtos `[Description]` atributais, tampa agentui prieinamais įrankiais
3. **Pokalbio kontekstas**: Seansų valdymas leidžia vesti kelių ėjimų pokalbius išlaikant visą kontekstą
4. **Konfigūracijos valdymas**: Aplinkos kintamųjų ir saugaus kredencialų tvarkymo naudojimas atitinka geriausias .NET praktikas
5. **„Microsoft Foundry Responses API“**: Agentas naudoja „Microsoft Foundry Responses API“ per Azure.AI.Projects SDK

## 🔗 Papildomi ištekliai

- [„Microsoft Agent Framework“ dokumentacija](https://learn.microsoft.com/agent-framework)
- [„Microsoft Foundry“ SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET vieno failo programos](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->