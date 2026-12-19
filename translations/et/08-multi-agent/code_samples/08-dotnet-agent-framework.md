# 🤝 Ettevõtte mitmeagendilised töövoosüsteemid (.NET)

## 📋 Õpieesmärgid

See märkmik näitab, kuidas luua Microsoft Agent Frameworki abil .NET-is keerukaid ettevõttetasemel mitmeagendilisi süsteeme, kasutades Microsoft Foundry (Responses API-t). Õpid orkestreerima mitut koostööd tegevat spetsialiseeritud agenti struktureeritud töövoogude kaudu, kasutades .NET-i ettevõttele mõeldud funktsioone tootmisvalmis lahenduste loomiseks.

**Ettevõtte mitmeagendilised võimalused, mida loote:**
- 👥 **Agentide koostöö**: Tüübikindel agentide koordineerimine kompileerimisaegse valideerimisega
- 🔄 **Töövoo orkestreerimine**: Deklaratiivne töövoo määratlus .NET-i asünkroonsete mustritega
- 🎭 **Rollide spetsialiseerumine**: Tugevalt tipitud agentide isiksused ja pädevusvaldkonnad
- 🏢 **Ettevõtteintegratsioon**: Tootmisvalmis mustrid seire ja tõrketöötlusega

## ⚙️ Eeltingimused ja seadistus

Selle näite agendid töötavad protsessi sees. Nad kasutavad mudeli järelduste tegemiseks projekti Responses API-t; need pole Foundrys registreeritud agendiversioonid. Lukustatud SDK-pakettides on mõned Responsesi ja tööriistatüübid märgitud eksperimentaalseks; näidetes nõustutakse nende diagnostikateadetega selgesõnaliselt.

**Arenduskeskkond:**
- .NET 10 SDK või uuem
- Visual Studio .NET 10 toega või VS Code koos C# laiendusega
- Microsoft Foundry projekt Responsesi võimekusega mudelijuurutusega; logige sisse kasutades `az login`

**Vajalikud NuGeti paketid:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Keskkonna seadistus** (shelli muutujaid või jälgimata `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Koodinäide

Selle õppetunni täielik töötav kood on saadaval kaasasolevas C# failis: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Näite käivitamiseks:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Või .NET CLI-d kasutades:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Mida see näide demonstreerib

See mitmeagendiline töövoosüsteem loob hotelli reisisoovituste teenuse, milles on kaks spetsialiseeritud agenti:

1. **Vastuvõtuagent**: Reisiagent, kes soovitab tegevusi ja külastuskohti
2. **Konsjerži agent**: Vaatab soovitused üle, et tagada autentsed ja turistilõksudest vabad elamused

Agendid teevad koostööd töövoos, kus:
- Vastuvõtuagent saab esialgse reisisoovi
- Konsjerži agent vaatab soovituse üle ja täiustab seda
- Töövoog edastab vastuseid reaalajas

## Põhimõisted

### Agentide koordineerimine
Näide demonstreerib tüübikindlat agentide koordineerimist Microsoft Agent Frameworki abil ja kompileerimisaegse valideerimisega.

### Töövoo orkestreerimine
Kasutab deklaratiivset töövoo määratlust koos .NET-i asünkroonsete mustritega, et ühendada mitu agenti konveieriks.

### Vastuste voogedastus
Rakendab agentide vastuste reaalajas voogedastust asünkroonsete loendatavate kogumite ja sündmustepõhise arhitektuuri abil.

### Ettevõtteintegratsioon
Näitab tootmisvalmis mustreid, sealhulgas:
- Keskkonnamuutujate seadistamine
- Turvaline identimisteabe haldamine
- Tõrketöötlus
- Asünkroonne sündmuste töötlemine

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->