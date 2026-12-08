# 🤝 Ettevõtte mitme agendiga töövoosüsteemid (.NET)

## 📋 Õpieesmärgid

See märkmik näitab, kuidas luua Microsoft Agent Frameworki abil .NET-is ja Microsoft Foundryga (Responses API) keerukaid ettevõttekasutuseks mõeldud mitme agendiga süsteeme. Õpid koordineerima mitut spetsialiseeritud agenti, kes töötavad koos struktureeritud töövoogude kaudu, kasutades tootmiskõlblike lahenduste loomiseks .NET-i ettevõttekasutuse funktsioone.

**Ettevõttekasutuseks mõeldud mitme agendiga võimalused, mille lood:**
- 👥 **Agentide koostöö**: tüübikindel agentide koordineerimine kompileerimisaegse valideerimisega
- 🔄 **Töövoogude orkestreerimine**: töövoo deklaratiivne määratlemine .NET-i asünkroonsete mustrite abil
- 🎭 **Rollide spetsialiseerimine**: tugevalt tipitud agentide isiksused ja valdkondlikud teadmised
- 🏢 **Ettevõttesüsteemidega integreerimine**: tootmiskõlblikud mustrid monitooringu ja veakäsitlusega

## ⚙️ Eeltingimused ja seadistamine

Selle näite agendid töötavad samas protsessis. Nad kutsuvad mudeli järelduste tegemiseks projekti Responses API-t; need ei ole Foundry registreeritud agentide versioonid. Lukustatud SDK paketid märgivad mõned Response'i ja tööriistade tüübid eksperimentaalseteks; näited lubavad nende diagnostikate kasutamise selgesõnaliselt.

**Arenduskeskkond:**
- .NET 10 SDK või uuem
- Visual Studio .NET 10 toega või VS Code koos C#-laiendiga
- Microsoft Foundry projekt Responses API-d toetava mudelijuurutusega; logi sisse käsuga `az login`

**Vajalikud NuGeti paketid:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Keskkonna konfigureerimine** (shelli muutujate või jälgimata faili `.env` abil):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Koodinäide

Selle õppetunni täielik töötav kood on saadaval kaasasolevas C#-failis: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Näidise käivitamiseks:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Või .NET CLI abil:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Mida see näidis demonstreerib

See mitme agendiga töövoosüsteem loob hotelli reisisoovituste teenuse kahe spetsialiseeritud agendiga:

1. **Vastuvõtuagent**: reisiagent, kes soovitab tegevusi ja kohti
2. **Konsjeržiagent**: vaatab soovitused üle, et tagada autentsed ja mitte turistidele suunatud elamused

Agendid teevad koostööd töövoos, kus:
- Vastuvõtuagent saab esialgse reisisoovi
- Konsjeržiagent vaatab soovituse üle ja täiustab seda
- Töövoog edastab vastuseid reaalajas voogedastuse kaudu

## Põhimõisted

### Agentide koordineerimine
Näidis demonstreerib tüübikindlat agentide koordineerimist Microsoft Agent Frameworki abil koos kompileerimisaegse valideerimisega.

### Töövoogude orkestreerimine
Kasutab deklaratiivset töövoo määratlemist .NET-i asünkroonsete mustrite abil, et ühendada mitu agenti töötlusahelaks.

### Voogedastusvastused
Rakendab agentide vastuste reaalajas voogedastust asünkroonsete loendite ja sündmustepõhise arhitektuuri abil.

### Ettevõttesüsteemidega integreerimine
Näitab tootmiskõlblikke mustreid, sealhulgas:
- Keskkonnamuutujate konfigureerimine
- Turvaline mandaatide haldamine
- Veakäsitlus
- Asünkroonne sündmuste töötlemine

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->