# 🔍 Företags-RAG med Microsoft Foundry (.NET)

## 📋 Lärandemål

Använd Microsoft Agent Framework och en versionshanterad Microsoft Foundry-agent för att besvara en fråga om reseförsäkring utifrån det tillhandahållna `document.md`.

- Ladda upp dokumentet och vänta tills det har indexerats i ett vektorlager.
- Ge agenten ett File Search-verktyg som är begränsat till det lagret.
- Be om ett svar med källhänvisningar. Prova en orelaterad fråga för att se om agenten följer instruktionen att avböja.
- Ta bort den uppladdade filen, lagret och agentversionen efter övningen.

## 🎯 Företagsarkitektur för RAG

### Centrala företagskomponenter
- **Microsoft Foundry**: Hanterad AI-plattform för företag med säkerhet och efterlevnad
- **Versionshanterade agenter**: En deklarativ Foundry-agentdefinition kopplar File Search till vektorlagret för den här körningen
- **Hantering av vektorlager**: Dokumentindexering och hämtning på företagsnivå
- **Identitetsintegrering**: Autentisering med Microsoft Entra ID och rollbaserad åtkomstkontroll

### Fördelar med .NET för företag
- **Typsäkerhet**: Validering vid kompilering av RAG-åtgärder och datastrukturer
- **Asynkron prestanda**: Icke-blockerande dokumentbearbetning och sökåtgärder
- **Minneshantering**: Effektiv resursanvändning för stora dokumentsamlingar
- **Integreringsmönster**: Inbyggd integrering med Azure-tjänster och beroendeinjektion

## 🏗️ Teknisk arkitektur

### RAG-pipeline för företag
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Centrala .NET-komponenter
- **Azure.AI.Projects**: Skapa en versionshanterad agent och hämta projektomfattade klienter för filer, vektorlager och Responses.
- **Azure.Identity**: Använd `AzureCliCredential` efter `az login`.
- **Microsoft Agent Framework**: Anpassa den versionsbundna Responses-klienten till en `AIAgent` och ställ frågan i en `AgentSession`.

## 🔧 Företagsfunktioner och fördelar

Avsnitten om säkerhet, skalning och distribution beskriver sådant att ta hänsyn till när exemplet byggs ut – de är inte skyddsåtgärder som demon implementerar.

### Säkerhet och efterlevnad
- **Integrering med Microsoft Entra ID**: Identitetshantering och autentisering för företag
- **Rollbaserad åtkomst**: Finkorniga behörigheter för dokumentåtkomst och åtgärder
- **Dataskydd**: Kryptering av känsliga dokument i vila och under överföring
- **Granskningsloggning**: Omfattande aktivitetsspårning för efterlevnadskrav

### Prestanda och skalbarhet
- **Anslutningspoolning**: Effektiv hantering av anslutningar till Azure-tjänster
- **Asynkron bearbetning**: Icke-blockerande åtgärder för scenarier med högt dataflöde
- **Cachningsstrategier**: Intelligent cachning av dokument som används ofta
- **Lastbalansering**: Distribuerad bearbetning för storskaliga distributioner

### Hantering och övervakning
- **Hälsokontroller**: Inbyggd övervakning av RAG-systemets komponenter
- **Prestandamått**: Detaljerad analys av sökkvalitet och svarstider
- **Felhantering**: Omfattande undantagshantering med återförsökspolicyer
- **Konfigurationshantering**: Miljöspecifika inställningar med validering

## ⚙️ Förutsättningar och konfiguration

Kör från `05-agentic-rag/code_samples` så att `document.md` löses. Använd en C# (.NET Interactive) -kärna för anteckningsboken. De låsta SDK-paketen markerar vissa Responses- och verktygstyper som experimentella; exemplen aktiverar uttryckligen dessa diagnostikmeddelanden.

**Utvecklingsmiljö:**
- .NET 10 SDK eller senare
- Visual Studio med stöd för .NET 10 eller VS Code med C# -tillägget
- Azure-prenumeration med åtkomst till Microsoft Foundry

**Nödvändiga NuGet-paket:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljö och behörigheter:** Logga in med `az login`. Din identitet behöver rollen **Foundry User** för projektet för att skapa agentversionen och använda File Search. Följ [Kurskonfiguration](../../00-course-setup/README.md) för att verifiera projektåtkomsten. Ange dessa skalvariabler eller lägg in dem i en ospårad `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Distributionen måste ha stöd för Responses och File Search. Appen laddar bara upp den angivna `document.md`, väntar på indexering och frågar sedan den version som den skapade. Den försöker ta bort versionen, vektorlagret och den uppladdade filen i `finally`. Om körningen avbryts kontrollerar du om det finns kvarlämnade objekt i projektet.

## 📊 RAG-mönster för företag

### Mönster för dokumenthantering
- **Massuppladdning**: Effektiv bearbetning av stora dokumentsamlingar
- **Inkrementella uppdateringar**: Lägga till och ändra dokument i realtid
- **Versionshantering**: Dokumentversionshantering och ändringsspårning
- **Metadatahantering**: Omfattande dokumentattribut och taxonomi

### Mönster för sökning och hämtning
- **Hybridsökning**: Kombinera semantisk sökning och nyckelordssökning för optimala resultat
- **Fasetterad sökning**: Filtrering och kategorisering utifrån flera dimensioner
- **Relevansjustering**: Anpassade poängsättningsalgoritmer för domänspecifika behov
- **Resultatrangordning**: Avancerad rangordning med integrering av affärslogik

### Säkerhetsmönster
- **Säkerhet på dokumentnivå**: Finkornig åtkomstkontroll per dokument
- **Dataklassificering**: Automatisk känslighetsmärkning och dataskydd
- **Granskningsspår**: Omfattande loggning av alla RAG-åtgärder
- **Integritetsskydd**: Funktioner för identifiering och maskering av personuppgifter

## 🔒 Säkerhetsfunktioner för företag

### Autentisering och auktorisering
`AIProjectClient` använder din Azure CLI-identitet. Tilldelade projektroller – inte instruktioner i prompten – avgör vem som kan skapa agenter eller läsa uppladdade filer.

### Dataskydd
- **Kryptering**: Kryptering från början till slut av dokument och sökindex
- **Åtkomstkontroller**: Integrering med Microsoft Entra ID för användar- och gruppbehörigheter
- **Datalagringsplats**: Kontroller av geografisk dataplats för efterlevnad
- **Säkerhetskopiering och återställning**: Automatiserad säkerhetskopiering och haveriåterställning

## 📈 Prestandaoptimering

### Mönster för asynkron bearbetning
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Minneshantering
- **Strömmande bearbetning**: Hantera stora dokument utan minnesproblem
- **Resurspoolning**: Effektiv återanvändning av resurskrävande resurser
- **Skräpsamling**: Optimerade mönster för minnesallokering
- **Anslutningshantering**: Korrekt livscykelhantering för anslutningar till Azure-tjänster

### Cachningsstrategier
- **Frågecachning**: Cacha sökningar som körs ofta
- **Dokumentcachning**: Cachning i minnet för ofta använda dokument
- **Indexcachning**: Optimerad cachning av vektorindex
- **Resultatcachning**: Intelligent cachning av genererade svar

## 📊 Användningsområden för företag

### Kunskapshantering
- **Företagswiki**: Intelligent sökning i företagets kunskapsbaser
- **Policyer och rutiner**: Automatiserad vägledning om efterlevnad och rutiner
- **Utbildningsmaterial**: Intelligent stöd för lärande och utveckling
- **Forskningsdatabaser**: System för analys av akademiska artiklar och forskningsartiklar

### Kundsupport
- **Kunskapsbas för support**: Automatiserade svar till kundtjänst
- **Produktdokumentation**: Intelligent hämtning av produktinformation
- **Felsökningsguider**: Kontextuellt stöd för problemlösning
- **FAQ-system**: Dynamisk generering av vanliga frågor utifrån dokumentsamlingar

### Regelefterlevnad
- **Analys av juridiska dokument**: Intelligent analys av avtal och juridiska dokument
- **Övervakning av efterlevnad**: Automatiserad kontroll av regelefterlevnad
- **Riskbedömning**: Dokumentbaserad riskanalys och rapportering
- **Granskningsstöd**: Intelligent dokumentsökning inför granskningar

## 🚀 Produktionsdistribution

### Övervakning och observerbarhet
- **Application Insights**: Detaljerad telemetri och prestandaövervakning
- **Anpassade mått**: Spårning och aviseringar för verksamhetsspecifika KPI:er
- **Distribuerad spårning**: Spårning från början till slut av förfrågningar mellan tjänster
- **Hälsodashboards**: Visualisering av systemhälsa och prestanda i realtid

### Skalbarhet och tillförlitlighet
- **Automatisk skalning**: Automatisk skalning baserad på belastning och prestandamått
- **Hög tillgänglighet**: Distribution i flera regioner med funktioner för redundansväxling
- **Belastningstestning**: Validering av prestanda under belastningsförhållanden för företag
- **Haveriåterställning**: Automatiserade rutiner för säkerhetskopiering och återställning

Redo att bygga RAG-system för företag som kan hantera känsliga dokument i stor skala? Låt oss utforma intelligenta kunskapssystem för företag! 🏢📖✨

## Kodimplementering

[Anteckningsboksversion](./05-dotnet-agent-framework.ipynb) · [Filbaserad app](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Så här kör du exemplet:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Eller använd `dotnet run` direkt:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Koden demonstrerar:

1. **Paketinstallation**: Installera nödvändiga NuGet-paket för Azure AI Agents
2. **Miljökonfiguration**: Läsa in inställningar för Microsoft Foundry-slutpunkt och modell
3. **Dokumentuppladdning**: Ladda upp ett dokument för RAG-bearbetning
4. **Skapa vektorlager**: Skapa ett vektorlager för semantisk sökning
5. **Agentkonfiguration**: Konfigurera en AI-agent med funktioner för filsökning
6. **Frågekörning**: Köra frågor mot det uppladdade dokumentet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->