# 🔍 Microsoft Agent Framework tyrinėjimas – pagrindinis agentas (.NET)

## 📋 Mokymosi tikslai

Šiame pavyzdyje, įgyvendinant paprastą agentą .NET aplinkoje, nagrinėjamos pagrindinės Microsoft Agent Framework sąvokos. Sužinosite pagrindinius agentų veikimo principus ir suprasite, kaip iš vidaus veikia išmanieji agentai, naudojant C# ir .NET ekosistemą.

### Ką sužinosite

- 🏗️ **Agentų architektūra**: Pagrindinės AI agentų struktūros .NET aplinkoje supratimas
- 🛠️ **Įrankių integravimas**: Kaip agentai naudoja išorines funkcijas savo galimybėms išplėsti  
- 💬 **Pokalbio eiga**: Kelių ėjimų pokalbių ir konteksto valdymas naudojant seansų valdymą
- 🔧 **Konfigūravimo principai**: Geriausia agentų nustatymo ir valdymo .NET aplinkoje praktika

## 🎯 Aptariamos pagrindinės sąvokos

### Agentinių sistemų principai

- **Autonomiškumas**: Kaip agentai savarankiškai priima sprendimus naudodami .NET AI abstrakcijas
- **Reaktyvumas**: Reagavimas į aplinkos pokyčius ir naudotojų įvestį
- **Proaktyvumas**: Iniciatyvos rodymas atsižvelgiant į tikslus ir kontekstą
- **Gebėjimas bendrauti**: Bendravimas natūralia kalba per agentų seansus

### Techniniai komponentai

- **AIAgent**: Pagrindinis agentų orkestravimas ir pokalbių valdymas (.NET)
- **Įrankių funkcijos**: Agento galimybių išplėtimas naudojant C# metodus ir atributus
- **Microsoft Foundry integravimas**: Kalbos modelių naudojimas per Microsoft Foundry Responses API
- **Saugus konfigūravimas**: Galinių punktų valdymas pagal aplinkos kintamuosius

## 🔧 Technologijų rinkinys

### Pagrindinės technologijos

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integravimas
- Azure.AI.Projects kliento naudojimo principai
- Konfigūravimas pagal proceso aplinkos kintamuosius

### Agento galimybės

- Natūralios kalbos supratimas ir generavimas
- Funkcijų iškvietimas ir įrankių naudojimas su C# atributais
- Kontekstą atitinkantys atsakymai naudojant pokalbių seansus
- Išplečiama architektūra, pagrįsta priklausomybių įterpimo principais

## 📚 Sistemų palyginimas

Šiame pavyzdyje Microsoft Agent Framework metodas palyginamas su kitomis agentinių sistemų struktūromis:

| Funkcija | Microsoft Agent Framework | Kitos sistemos |
|---------|-------------------------|------------------|
| **Integravimas** | Natūraliai integruota į Microsoft ekosistemą | Suderinamumas įvairus |
| **Paprastumas** | Aiški, intuityvi API | Dažnai sudėtinga sąranka |
| **Išplečiamumas** | Paprastas įrankių integravimas | Priklauso nuo sistemos |
| **Parengta įmonėms** | Sukurta naudoti produkcinėje aplinkoje | Priklauso nuo sistemos |

## 🚀 Darbo pradžia

Šiame pavyzdyje pateikti agentai veikia tame pačiame procese. Modelio išvadoms gauti jie iškviečia projekto Responses API; tai nėra Foundry užregistruotos agentų versijos. Prisegtuose SDK paketuose kai kurie Responses ir įrankių tipai pažymėti kaip eksperimentiniai; pavyzdžiuose šie diagnostiniai pranešimai aiškiai patvirtinami.

### Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnis
- „Azure“ [prenumerata](https://azure.microsoft.com/free/) su Microsoft Foundry projektu ir Responses palaikančiu modelio dieginiu
- „Azure“ [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prisijunkite naudodami `az login`

### Privalomi aplinkos kintamieji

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Arba naudodami dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Visą kodą rasite [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) .

## 🎓 Pagrindinės išvados

1. **Agentų architektūra**: Microsoft Agent Framework suteikia aiškų, tipų saugų būdą kurti AI agentus .NET aplinkoje
2. **Įrankių integravimas**: Funkcijos, pažymėtos `[Description]` atributais, tampa agentui prieinamais įrankiais
3. **Pokalbio kontekstas**: Seansų valdymas leidžia rengti kelių ėjimų pokalbius ir išsaugoti visą kontekstą
4. **Konfigūracijos valdymas**: Aplinkos kintamųjų naudojimas ir saugus kredencialų tvarkymas atitinka geriausią .NET praktiką
5. **Microsoft Foundry Responses API**: Agentas naudoja Microsoft Foundry Responses API per Azure.AI.Projects SDK

## 🔗 Papildomi ištekliai

- [Microsoft Agent Framework dokumentacija](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET vieno failo programos](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->