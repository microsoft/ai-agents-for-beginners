# 🔍 Enterprise-RAG met Microsoft Foundry (.NET)

## 📋 Leerdoelen

Gebruik Microsoft Agent Framework en een versiegebonden Microsoft Foundry-agent om een vraag over een reisverzekering te beantwoorden aan de hand van de meegeleverde `document.md`.

- Upload het document en wacht tot het indexeren in een vector store is voltooid.
- Geef de agent een File Search-tool die is beperkt tot die store.
- Vraag om een antwoord met bronvermeldingen. Stel een niet-gerelateerde vraag om te zien of de agent de instructie opvolgt om die af te wijzen.
- Verwijder het geüploade bestand, de store en de agentversie na de oefening.

## 🎯 Enterprise-RAG-architectuur

### Belangrijkste enterprise-onderdelen
- **Microsoft Foundry**: Beheerd AI-platform voor ondernemingen, met beveiliging en naleving
- **Versiebeheer van agents**: Een declaratieve Foundry-agentdefinitie koppelt File Search aan de vector store van deze uitvoering
- **Beheer van vector stores**: Indexering en ophalen van documenten op enterprise-niveau
- **Identiteitsintegratie**: Microsoft Entra ID-verificatie en rolgebaseerd toegangsbeheer

### Voordelen van .NET voor ondernemingen
- **Typeveiligheid**: Validatie tijdens het compileren voor RAG-bewerkingen en gegevensstructuren
- **Asynchrone prestaties**: Niet-blokkerende documentverwerking en zoekbewerkingen
- **Geheugenbeheer**: Efficiënt gebruik van resources voor grote documentverzamelingen
- **Integratiepatronen**: Native integratie met Azure-services via dependency injection

## 🏗️ Technische architectuur

### Enterprise-RAG-pijplijn
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Belangrijkste .NET-onderdelen
- **Azure.AI.Projects**: Maak een versiegebonden agent aan en verkrijg projectgebonden clients voor bestanden, vector stores en Responses.
- **Azure.Identity**: Gebruik `AzureCliCredential` na `az login`.
- **Microsoft Agent Framework**: Pas de aan de versie gebonden Responses-client aan een `AIAgent` aan en stel de vraag in een `AgentSession`.

## 🔧 Enterprise-functies en -voordelen

De paragrafen over beveiliging, schaalvergroting en implementatie beschrijven aandachtspunten voor het uitbreiden van dit voorbeeld, geen maatregelen die door de demo worden geïmplementeerd.

### Beveiliging en naleving
- **Microsoft Entra ID-integratie**: Identiteitsbeheer en verificatie voor ondernemingen
- **Rolgebaseerde toegang**: Gedetailleerde machtigingen voor documenttoegang en bewerkingen
- **Gegevensbescherming**: Versleuteling van gevoelige documenten in rust en tijdens verzending
- **Auditregistratie**: Uitgebreide activiteitenregistratie voor nalevingsvereisten

### Prestaties en schaalbaarheid
- **Verbindingspooling**: Efficiënt beheer van verbindingen met Azure-services
- **Asynchrone verwerking**: Niet-blokkerende bewerkingen voor scenario's met een hoge doorvoer
- **Cachestrategieën**: Intelligente caching voor vaak geraadpleegde documenten
- **Taakverdeling**: Gedistribueerde verwerking voor implementaties op grote schaal

### Beheer en bewaking
- **Statuscontroles**: Ingebouwde bewaking voor RAG-systeemonderdelen
- **Prestatiestatistieken**: Gedetailleerde analyses van zoekkwaliteit en reactietijden
- **Foutafhandeling**: Uitgebreid uitzonderingsbeheer met herhaalbeleidsregels
- **Configuratiebeheer**: Omgevingsspecifieke instellingen met validatie

## ⚙️ Vereisten en installatie

Voer de app uit vanuit `05-agentic-rag/code_samples`, zodat `document.md` wordt gevonden. Gebruik voor de notebook een C#-kernel (.NET Interactive). De vastgezette SDK-pakketten markeren sommige Responses- en tooltypen als experimenteel; in de voorbeelden wordt expliciet aangegeven dat deze diagnostische meldingen worden geaccepteerd.

**Ontwikkelomgeving:**
- .NET 10 SDK of hoger
- Visual Studio met ondersteuning voor .NET 10 of VS Code met de C#-extensie
- Azure-abonnement met toegang tot Microsoft Foundry

**Vereiste NuGet-pakketten:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Omgeving en machtigingen:** Meld u aan met `az login`. Uw identiteit heeft de rol **Foundry User** voor het project nodig om de agentversie aan te maken en File Search te gebruiken. Volg [Course Setup](../../00-course-setup/README.md) om de projecttoegang te controleren. Stel deze shellvariabelen in of plaats ze in een niet-bijgehouden `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

De implementatie moet Responses en File Search ondersteunen. De app uploadt alleen de meegeleverde `document.md`, wacht tot het indexeren is voltooid en voert daarna query's uit op de versie die de app heeft aangemaakt. De app probeert die versie, vector store en het geüploade bestand te verwijderen in `finally`. Als een uitvoering wordt onderbroken, controleer dan het project op achtergebleven items.

## 📊 Enterprise-RAG-patronen

### Patronen voor documentbeheer
- **Bulkupload**: Efficiënte verwerking van grote documentverzamelingen
- **Incrementele updates**: Realtime toevoegen en wijzigen van documenten
- **Versiebeheer**: Documentversiebeheer en wijzigingen bijhouden
- **Metadatabeheer**: Uitgebreide documentkenmerken en taxonomie

### Zoek- en ophaalpatronen
- **Hybride zoeken**: Semantisch zoeken combineren met zoeken op trefwoorden voor optimale resultaten
- **Gefacetteerd zoeken**: Meerdimensionale filtering en categorisering
- **Relevantieafstemming**: Aangepaste score-algoritmen voor domeinspecifieke behoeften
- **Resultaatrangschikking**: Geavanceerde rangschikking met integratie van bedrijfslogica

### Beveiligingspatronen
- **Beveiliging op documentniveau**: Gedetailleerd toegangsbeheer per document
- **Gegevensclassificatie**: Automatische gevoeligheidslabels en -beveiliging
- **Audittrails**: Uitgebreide registratie van alle RAG-bewerkingen
- **Privacybescherming**: Mogelijkheden voor PII-detectie en -redactie

## 🔒 Enterprise-beveiligingsfuncties

### Verificatie en autorisatie
`AIProjectClient` gebruikt uw Azure CLI-identiteit. Roltoewijzingen voor het project, en niet de instructies in de prompt, bepalen wie agents kan aanmaken of geüploade bestanden kan lezen.

### Gegevensbescherming
- **Versleuteling**: End-to-endversleuteling voor documenten en zoekindexen
- **Toegangsbeheer**: Integratie met Microsoft Entra ID voor gebruikers- en groepsmachtigingen
- **Gegevenslocatie**: Controles op geografische gegevenslocatie voor naleving
- **Back-up en herstel**: Mogelijkheden voor geautomatiseerde back-ups en herstel na noodgevallen

## 📈 Prestatieoptimalisatie

### Patronen voor asynchrone verwerking
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Geheugenbeheer
- **Streamingverwerking**: Verwerk grote documenten zonder geheugenproblemen
- **Resourcepooling**: Efficiënt hergebruik van kostbare resources
- **Garbage collection**: Geoptimaliseerde patronen voor geheugentoewijzing
- **Verbindingsbeheer**: Correcte levenscyclus van verbindingen met Azure-services

### Cachestrategieën
- **Querycaching**: Cache vaak uitgevoerde zoekopdrachten
- **Documentcaching**: In-memory caching voor vaak opgevraagde documenten
- **Indexcaching**: Geoptimaliseerde caching van vectorindexen
- **Resultaatcaching**: Intelligente caching van gegenereerde antwoorden

## 📊 Gebruiksscenario's voor ondernemingen

### Kennisbeheer
- **Bedrijfswiki**: Intelligent zoeken in kennisdatabases van bedrijven
- **Beleid en procedures**: Geautomatiseerde begeleiding bij naleving en procedures
- **Trainingsmateriaal**: Intelligente ondersteuning bij leren en ontwikkeling
- **Onderzoeksdatabases**: Analysesystemen voor academische publicaties en onderzoeksartikelen

### Klantenondersteuning
- **Kennisdatabase voor ondersteuning**: Geautomatiseerde antwoorden voor de klantenservice
- **Productdocumentatie**: Intelligent ophalen van productinformatie
- **Handleidingen voor probleemoplossing**: Contextuele ondersteuning bij het oplossen van problemen
- **FAQ-systemen**: Dynamische generatie van veelgestelde vragen op basis van documentverzamelingen

### Naleving van regelgeving
- **Juridische documentanalyse**: Intelligente analyse van contracten en juridische documenten
- **Nalevingsbewaking**: Geautomatiseerde controle op naleving van regelgeving
- **Risicobeoordeling**: Documentgebaseerde risicoanalyse en rapportage
- **Auditondersteuning**: Intelligent zoeken naar documenten voor audits

## 🚀 Productie-implementatie

### Bewaking en waarneembaarheid
- **Application Insights**: Gedetailleerde telemetrie en prestatiebewaking
- **Aangepaste statistieken**: Bijhouden en signaleren van bedrijfsspecifieke KPI's
- **Gedistribueerde tracering**: Aanvragen van begin tot eind volgen door services heen
- **Statusdashboards**: Realtime visualisatie van systeemstatus en prestaties

### Schaalbaarheid en betrouwbaarheid
- **Automatisch schalen**: Automatisch schalen op basis van belasting en prestatiestatistieken
- **Hoge beschikbaarheid**: Implementatie in meerdere regio's met failovermogelijkheden
- **Belastingstests**: Prestatievalidatie onder enterprise-belastingsomstandigheden
- **Herstel na noodgevallen**: Geautomatiseerde back-up- en herstelprocedures

Klaar om RAG-systemen op enterprise-niveau te bouwen die gevoelige documenten op grote schaal kunnen verwerken? Laten we intelligente kennissystemen voor ondernemingen ontwerpen! 🏢📖✨

## Code-implementatie

[Notebookversie](./05-dotnet-agent-framework.ipynb) · [App op basis van bestanden](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Voer het voorbeeld als volgt uit:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Of gebruik `dotnet run` rechtstreeks:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

De code laat het volgende zien:

1. **Pakketinstallatie**: De vereiste NuGet-pakketten voor Azure AI Agents installeren
2. **Omgevingsconfiguratie**: Het Microsoft Foundry-eindpunt en de modelinstellingen laden
3. **Documentupload**: Een document uploaden voor RAG-verwerking
4. **Vector store aanmaken**: Een vector store aanmaken voor semantisch zoeken
5. **Agentconfiguratie**: Een AI-agent instellen met mogelijkheden voor bestandzoeken
6. **Query uitvoeren**: Query's uitvoeren op het geüploade document

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->