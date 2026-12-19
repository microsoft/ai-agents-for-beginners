# 🔍 Microsoft Agent Frameworki uurimine – põhiagent (.NET)

## 📋 Õpieesmärgid

Selles näites uuritakse Microsoft Agent Frameworki põhikontseptsioone .NET-is lihtsa agendi abil. Õpid tundma agentide põhimustreid ja saad aru, kuidas intelligentsed agendid C# ja .NETi ökosüsteemi abil kulisside taga töötavad.

### Mida avastad

- 🏗️ **Agendi arhitektuur**: Tehisintellekti agentide põhistruktuuri mõistmine .NET-is
- 🛠️ **Tööriistade integreerimine**: Kuidas agendid kasutavad võimaluste laiendamiseks väliseid funktsioone  
- 💬 **Vestluse kulg**: Mitmevooruliste vestluste ja konteksti haldamine seansihalduse abil
- 🔧 **Konfigureerimismustrid**: Agendi seadistamise ja haldamise head tavad .NET-is

## 🎯 Käsitletavad põhimõisted

### Agentse raamistiku põhimõtted

- **Autonoomia**: Kuidas agendid teevad .NET AI abstraktsioone kasutades iseseisvaid otsuseid
- **Reaktiivsus**: Reageerimine keskkonnamuutustele ja kasutaja sisendile
- **Proaktiivsus**: Initsiatiivi võtmine eesmärkide ja konteksti põhjal
- **Sotsiaalne võimekus**: Suhtlemine loomulikus keeles agendiseansside kaudu

### Tehnilised komponendid

- **AIAgent**: Agendi keskne orkestreerimine ja vestluste haldamine (.NET)
- **Tööriistafunktsioonid**: Agendi võimaluste laiendamine C# meetodite ja atribuutidega
- **Microsoft Foundry integratsioon**: Keelemudelite kasutamine Microsoft Foundry Responses API kaudu
- **Turvaline konfigureerimine**: Lõpp-punktide haldamine keskkonna alusel

## 🔧 Tehnoloogiapinu

### Põhitehnoloogiad

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integratsioon
- Azure.AI.Projectsi kliendimustrid
- Keskkonnapõhine konfigureerimine protsessi keskkonnast

### Agendi võimalused

- Loomuliku keele mõistmine ja genereerimine
- Funktsioonide väljakutsumine ja tööriistade kasutamine C# atribuutidega
- Vestlusseansside konteksti arvestavad vastused
- Laiendatav arhitektuur sõltuvussüstimise mustrite abil

## 📚 Raamistike võrdlus

See näide tutvustab Microsoft Agent Frameworki lähenemisviisi võrreldes teiste agentsete raamistikega:

| Funktsioon | Microsoft Agent Framework | Muud raamistikud |
|---------|-------------------------|------------------|
| **Integratsioon** | Microsofti ökosüsteemi natiivne tugi | Erinev ühilduvus |
| **Lihtsus** | Selge ja intuitiivne API | Sageli keerukas seadistus |
| **Laiendatavus** | Tööriistade lihtne integreerimine | Raamistikust sõltuv |
| **Ettevõttekasutuseks valmis** | Loodud tootmiskeskkonna jaoks | Raamistikuti erinev |

## 🚀 Alustamine

Selle näite agendid töötavad protsessi sees. Mudeli järelduste tegemiseks kutsuvad nad välja projekti Responses API; neid pole Foundrys registreeritud agendiversioonidena. Kinnitatud SDK-paketid märgivad mõned Responses- ja tööriistatüübid eksperimentaalseteks; näidetes lubatakse need diagnostikateated selgesõnaliselt.

### Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem
- Kehtiv [Azure’i tellimus](https://azure.microsoft.com/free/) Microsoft Foundry projektiga ja Responses API-d toetava mudeli juurutusega
- Kasuta [Azure CLI-d](https://learn.microsoft.com/cli/azure/install-azure-cli) — logi sisse käsuga `az login`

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

Vaata [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) täielikku koodi.

## 🎓 Peamised järeldused

1. **Agendi arhitektuur**: Microsoft Agent Framework pakub puhast ja tüübikindlat lähenemisviisi tehisintellekti agentide loomiseks .NET-is
2. **Tööriistade integreerimine**: Funktsioonid, millele on lisatud `[Description]` atribuudid, muutuvad agendile kättesaadavateks tööriistadeks
3. **Vestluse kontekst**: Seansihaldus võimaldab pidada mitmevoorulisi vestlusi, arvestades täielikult konteksti
4. **Konfigureerimise haldamine**: Keskkonnamuutujad ja mandaatide turvaline käsitlemine järgivad .NETi häid tavasid
5. **Microsoft Foundry Responses API**: Agent kasutab Microsoft Foundry Responses API-t Azure.AI.Projects SDK kaudu

## 🔗 Lisateave

- [Microsoft Agent Frameworki dokumentatsioon](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-d](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->