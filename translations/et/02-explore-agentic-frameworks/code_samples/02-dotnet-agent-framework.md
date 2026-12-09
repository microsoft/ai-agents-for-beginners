# 🔍 Microsoft Agent Frameworki uurimine – lihtagent (.NET)

## 📋 Õpieesmärgid

Selles näites uuritakse Microsoft Agent Frameworki põhimõisteid lihtsa agendi .NET-i teostuse kaudu. Õpid tundma agentide põhimalle ja saad aru, kuidas intelligentsed agendid C#-i ja .NET-i ökosüsteemi abil kulisside taga töötavad.

### Mida avastad

- 🏗️ **Agendi arhitektuur**: tehisintellekti agentide põhistruktuuri mõistmine .NET-is
- 🛠️ **Tööriistade integreerimine**: kuidas agendid kasutavad võimaluste laiendamiseks väliseid funktsioone  
- 💬 **Vestluse kulg**: mitme vooruga vestluste ja konteksti haldamine seansihalduse abil
- 🔧 **Konfigureerimismustrid**: agendi seadistamise ja haldamise head tavad .NET-is

## 🎯 Käsitletavad põhimõisted

### Agentraamistiku põhimõtted

- **Autonoomia**: kuidas agendid teevad .NET-i tehisintellekti abstraktsioonide abil iseseisvaid otsuseid
- **Reaktiivsus**: reageerimine keskkonnamuutustele ja kasutajate sisendile
- **Proaktiivsus**: algatuse võtmine eesmärkidest ja kontekstist lähtudes
- **Sotsiaalne võimekus**: loomulikus keeles suhtlemine agendiseansside kaudu

### Tehnilised komponendid

- **AIAgent**: agendi põhiorganiseerimine ja vestluste haldamine (.NET)
- **Tööriistafunktsioonid**: agendi võimaluste laiendamine C#-i meetodite ja atribuutidega
- **Microsoft Foundry integratsioon**: keelemudelite kasutamine Microsoft Foundry Responses API kaudu
- **Turvaline konfigureerimine**: lõpp-punktide haldamine keskkonnapõhiselt

## 🔧 Tehnoloogiapinu

### Põhitehnoloogiad

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integratsioon
- Azure.AI.Projects kliendimustrid
- Protsessi keskkonnast lähtuv keskkonnapõhine konfigureerimine

### Agendi võimalused

- Loomuliku keele mõistmine ja genereerimine
- Funktsioonide kutsumine ja tööriistade kasutamine C#-i atribuutidega
- Konteksti arvestavad vastused vestlusseansside abil
- Laiendatav arhitektuur sõltuvuste sisestamise mustritega

## 📚 Raamistike võrdlus

See näide tutvustab Microsoft Agent Frameworki lähenemist võrreldes teiste agentraamistikega:

| Funktsioon | Microsoft Agent Framework | Teised raamistikud |
|---------|-------------------------|------------------|
| **Integratsioon** | Microsofti ökosüsteemi loomulik osa | Ühilduvus varieerub |
| **Lihtsus** | Selge ja intuitiivne API | Sageli keerukas seadistus |
| **Laiendatavus** | Tööriistu on lihtne integreerida | Sõltub raamistikust |
| **Ettevõttekasutuseks valmis** | Loodud tootmiskeskkonna jaoks | Raamistikuti erinev |

## 🚀 Alustamine

Selle näite agendid töötavad protsessi sees. Mudeli järelduste tegemiseks kutsuvad nad projekti Responses API-t; neid ei registreerita Foundrys agentide versioonidena. Fikseeritud SDK-paketid märgivad mõned Responsesi ja tööriistade tüübid eksperimentaalseteks; näited lubavad need diagnostikad selgesõnaliselt.

### Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem
- [Azure'i tellimus](https://azure.microsoft.com/free/), milles on Microsoft Foundry projekt ja Responsesi toetav mudelijuurutus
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Või dotnet CLI abil:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Täieliku koodi leiad failist [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Peamised järeldused

1. **Agendi arhitektuur**: Microsoft Agent Framework pakub puhast ja tüübikindlat viisi tehisintellekti agentide loomiseks .NET-is
2. **Tööriistade integreerimine**: atribuutidega `[Description]` märgistatud funktsioonid muutuvad agendile kättesaadavateks tööriistadeks
3. **Vestluse kontekst**: seansihaldus võimaldab pidada mitme vooruga vestlusi, säilitades täieliku kontekstitaju
4. **Konfiguratsiooni haldamine**: keskkonnamuutujad ja turvaline mandaatide käsitlemine järgivad .NET-i häid tavasid
5. **Microsoft Foundry Responses API**: agent kasutab Microsoft Foundry Responses API-t Azure.AI.Projects SDK kaudu

## 🔗 Lisaressursid

- [Microsoft Agent Frameworki dokumentatsioon](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-d](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-i ühefaililised rakendused](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->