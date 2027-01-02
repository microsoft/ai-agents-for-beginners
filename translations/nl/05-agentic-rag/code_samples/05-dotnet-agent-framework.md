# 🔍 Enterprise-RAG met Microsoft Foundry (.NET)

## 📋 Leerdoelen

Gebruik Microsoft Agent Framework en een geversioneerde Microsoft Foundry-agent om een vraag over reisverzekeringen te beantwoorden aan de hand van het aangeleverde `document.md`.

- Upload het document en wacht tot het is geïndexeerd in een vector store.
- Geef de agent een File Search-tool die is beperkt tot die store.
- Vraag om een antwoord met bronvermelding. Probeer een niet-gerelateerde vraag om te zien of de agent de instructie opvolgt om die af te wijzen.
- Verwijder na de oefening het geüploade bestand, de store en de agentversie.

## 🎯 Enterprise-RAG-architectuur

### Kerncomponenten voor ondernemingen
- **Microsoft Foundry**: Beheerd AI-platform voor ondernemingen met beveiliging en naleving
- **Geversioneerde agents**: Een declaratieve Foundry-agentdefinitie koppelt File Search aan de vector store van deze uitvoering
- **Beheer van vector stores**: Documentindexering en -opvraging op ondernemingsniveau
- **Integratie van identiteiten**: Microsoft Entra ID-verificatie en op rollen gebaseerde toegangscontrole

### Voordelen van .NET voor ondernemingen
- **Typeveiligheid**: Validatie tijdens het compileren voor RAG-bewerkingen en datastructuren
- **Asynchrone prestaties**: Niet-blokkerende documentverwerking en zoekbewerkingen
- **Geheugenbeheer**: Efficiënt gebruik van resources voor grote documentverzamelingen
- **Integratiepatronen**: Native integratie met Azure-services via dependency injection

## 🏗️ Technische architectuur

### Enterprise-RAG-pijplijn
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Kerncomponenten van .NET
- **Azure.AI.Projects**: Maak een geversioneerde agent en verkrijg projectgebonden clients voor bestanden, vector stores en Responses.
- **Azure.Identity**: Gebruik `AzureCliCredential` na `az login`.
- **Microsoft Agent Framework**: Pas de versiegebonden Responses-client aan naar een `AIAgent` en stel de vraag in een `AgentSession`.

## 🔧 Functies en voordelen voor ondernemingen

De onderdelen over beveiliging, schaling en implementatie beschrijven overwegingen voor het uitbreiden van dit voorbeeld, niet de maatregelen die door de demo zijn geïmplementeerd.

### Beveiliging en naleving
- **Integratie met Microsoft Entra ID**: Identiteitsbeheer en verificatie voor ondernemingen
- **Toegang op basis van rollen**: Gedetailleerde machtigingen voor documenttoegang en bewerkingen
- **Gegevensbescherming**: Versleuteling van gevoelige documenten in rust en tijdens verzending
- **Auditregistratie**: Uitgebreide activiteitenregistratie voor nalevingsvereisten

### Prestaties en schaalbaarheid
- **Verbindingspooling**: Efficiënt beheer van verbindingen met Azure-services
- **Asynchrone verwerking**: Niet-blokkerende bewerkingen voor scenario's met hoge doorvoer
- **Cachestrategieën**: Intelligent cachen van vaak geraadpleegde documenten
- **Taakverdeling**: Gedistribueerde verwerking voor implementaties op grote schaal

### Beheer en bewaking
- **Statuscontroles**: Ingebouwde bewaking voor componenten van RAG-systemen
- **Prestatiestatistieken**: Gedetailleerde analyses van zoekkwaliteit en reactietijden
- **Foutafhandeling**: Uitgebreid uitzonderingsbeheer met beleid voor opnieuw proberen
- **Configuratiebeheer**: Omgevingsspecifieke instellingen met validatie

## ⚙️ Vereisten en configuratie

Voer uit vanuit `05-agentic-rag/code_samples` zodat `document.md` wordt opgelost. Gebruik een C# (.NET Interactive) kernel voor het notebook. De vastgezette SDK-pakketten markeren sommige Responses- en tooltypen als experimenteel; in de voorbeelden worden die diagnostische meldingen expliciet onderdrukt.

**Ontwikkelomgeving:**
- .NET 10 SDK of hoger
- Visual Studio met ondersteuning voor .NET 10 of VS Code met C# extensie
- Azure-abonnement met toegang tot Microsoft Foundry

**Vereiste NuGet-pakketten:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Omgeving en machtigingen:** Meld u aan met `az login`. Uw identiteit heeft de **Foundry User** -rol op het project nodig om de agentversie te maken en File Search te gebruiken. Volg [Cursusconfiguratie](../../00-course-setup/README.md) om de projecttoegang te controleren. Stel deze shellvariabelen in of zet ze in een bestand dat niet wordt bijgehouden met versiebeheer `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

De implementatie moet Responses en File Search ondersteunen. De app uploadt alleen het aangeleverde `document.md`, wacht op indexering en voert vervolgens query's uit op de versie die hij heeft gemaakt. De app probeert die versie, de vector store en het geüploade bestand te verwijderen in `finally`. Als een uitvoering wordt onderbroken, controleert u het project op achtergebleven items.

## 📊 Enterprise-RAG-patronen

### Patronen voor documentbeheer
- **Bulkupload**: Efficiënte verwerking van grote documentverzamelingen
- **Incrementele updates**: Documenten in realtime toevoegen en wijzigen
- **Versiebeheer**: Documentversiebeheer en wijzigingen bijhouden
- **Metadatabeheer**: Uitgebreide documentkenmerken en taxonomie

### Patronen voor zoeken en ophalen
- **Hybride zoeken**: Semantisch zoeken combineren met zoeken op trefwoorden voor optimale resultaten
- **Gefacetteerd zoeken**: Filteren en categoriseren op meerdere dimensies
- **Relevantie afstemmen**: Aangepaste scoringsalgoritmen voor domeinspecifieke behoeften
- **Resultaten rangschikken**: Geavanceerd rangschikken met integratie van bedrijfslogica

### Beveiligingspatronen
- **Beveiliging op documentniveau**: Gedetailleerde toegangscontrole per document
- **Gegevensclassificatie**: Automatische gevoeligheidslabels en bescherming
- **Auditsporen**: Uitgebreide registratie van alle RAG-bewerkingen
- **Privacybescherming**: Mogelijkheden voor PII-detectie en -redactie

## 🔒 Beveiligingsfuncties voor ondernemingen

### Verificatie en autorisatie
`AIProjectClient` gebruikt uw Azure CLI-identiteit. Roltoewijzingen voor het project, niet instructies in de prompt, bepalen wie agents mag maken of geüploade bestanden mag lezen.

### Gegevensbescherming
- **Versleuteling**: End-to-endversleuteling voor documenten en zoekindexen
- **Toegangsbeheer**: Integratie met Microsoft Entra ID voor gebruikers- en groepsmachtigingen
- **Gegevensresidentie**: Geografische locatiebeheer van gegevens voor naleving
- **Back-up en herstel**: Mogelijkheden voor geautomatiseerde back-ups en herstel na calamiteiten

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
- **Streamverwerking**: Verwerk grote documenten zonder geheugenproblemen
- **Resourcepooling**: Efficiënt hergebruik van kostbare resources
- **Garbage collection**: Geoptimaliseerde patronen voor geheugentoewijzing
- **Verbindingsbeheer**: Correcte levenscyclus van verbindingen met Azure-services

### Cachestrategieën
- **Querycaching**: Cache vaak uitgevoerde zoekopdrachten
- **Documentcaching**: Caching in het geheugen voor vaak gebruikte documenten
- **Indexcaching**: Geoptimaliseerde caching van vectorindexen
- **Resultaatcaching**: Intelligent cachen van gegenereerde antwoorden

## 📊 Toepassingen voor ondernemingen

### Kennisbeheer
- **Bedrijfswiki**: Intelligent zoeken in kennisbanken van het bedrijf
- **Beleid en procedures**: Geautomatiseerde begeleiding bij naleving en procedures
- **Trainingsmateriaal**: Intelligente ondersteuning voor leren en ontwikkeling
- **Onderzoeksdatabases**: Systemen voor analyse van academische en onderzoeksartikelen

### Klantenondersteuning
- **Kennisbank voor ondersteuning**: Geautomatiseerde antwoorden voor klantenservice
- **Productdocumentatie**: Intelligent ophalen van productinformatie
- **Handleidingen voor probleemoplossing**: Contextuele hulp bij het oplossen van problemen
- **FAQ-systemen**: Dynamisch genereren van FAQ's op basis van documentverzamelingen

### Naleving van regelgeving
- **Analyse van juridische documenten**: Intelligentie voor contracten en juridische documenten
- **Nalevingsbewaking**: Geautomatiseerde controle op naleving van regelgeving
- **Risicobeoordeling**: Documentgebaseerde risicoanalyse en rapportage
- **Auditondersteuning**: Intelligent documenten opsporen voor audits

## 🚀 Productie-implementatie

### Bewaking en waarneembaarheid
- **Application Insights**: Gedetailleerde telemetrie en prestatiebewaking
- **Aangepaste statistieken**: Bedrijfsspecifieke KPI's bijhouden en waarschuwingen instellen
- **Gedistribueerde tracering**: End-to-end verzoeken volgen in alle services
- **Statusdashboards**: Realtime visualisatie van systeemstatus en prestaties

### Schaalbaarheid en betrouwbaarheid
- **Automatisch schalen**: Automatisch schalen op basis van belasting en prestatiestatistieken
- **Hoge beschikbaarheid**: Implementatie in meerdere regio's met mogelijkheden voor failover
- **Belastingstests**: Prestatievalidatie onder belasting op ondernemingsschaal
- **Herstel na calamiteiten**: Geautomatiseerde back-up- en herstelprocedures

Klaar om RAG-systemen op ondernemingsniveau te bouwen die gevoelige documenten op grote schaal kunnen verwerken? Laten we intelligente kennissystemen voor ondernemingen ontwerpen! 🏢📖✨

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

De code demonstreert:

1. **Pakketten installeren**: De vereiste NuGet-pakketten voor Azure AI Agents installeren
2. **Omgevingsconfiguratie**: De eindpunt- en modelinstellingen van Microsoft Foundry laden
3. **Document uploaden**: Een document uploaden voor RAG-verwerking
4. **Vector store maken**: Een vector store maken voor semantisch zoeken
5. **Agent configureren**: Een AI-agent instellen met mogelijkheden voor bestandzoeken
6. **Query uitvoeren**: Query's uitvoeren op het geüploade document

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->