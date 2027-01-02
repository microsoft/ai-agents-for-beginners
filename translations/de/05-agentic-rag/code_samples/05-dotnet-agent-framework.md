# 🔍 Enterprise-RAG mit Microsoft Foundry (.NET)

## 📋 Lernziele

Verwenden Sie Microsoft Agent Framework und einen versionierten Microsoft Foundry-Agenten, um eine Frage zur Reiseversicherung anhand des bereitgestellten `document.md`.

- Laden Sie das Dokument hoch und warten Sie, bis die Indizierung in einem Vektorspeicher abgeschlossen ist.
- Weisen Sie dem Agenten ein File-Search-Tool zu, das auf diesen Speicher beschränkt ist.
- Bitten Sie um eine Antwort mit Quellenangaben. Stellen Sie eine themenfremde Frage, um zu sehen, ob der Agent seiner Anweisung folgt, diese abzulehnen.
- Entfernen Sie nach der Übung die hochgeladene Datei, den Speicher und die Agentenversion.

## 🎯 Enterprise-RAG-Architektur

### Zentrale Enterprise-Komponenten
- **Microsoft Foundry**: Verwaltete Enterprise-KI-Plattform mit Sicherheits- und Compliance-Funktionen
- **Versionierte Agenten**: Eine deklarative Foundry-Agentendefinition bindet File Search an den Vektorspeicher dieses Durchlaufs
- **Vektorspeicherverwaltung**: Indizierung und Abruf von Dokumenten in Enterprise-Qualität
- **Identitätsintegration**: Microsoft Entra ID-Authentifizierung und rollenbasierte Zugriffskontrolle

### Enterprise-Vorteile von .NET
- **Typsicherheit**: Validierung von RAG-Vorgängen und Datenstrukturen zur Kompilierzeit
- **Asynchrone Leistung**: Nicht blockierende Dokumentverarbeitung und Suchvorgänge
- **Speicherverwaltung**: Effiziente Ressourcennutzung für große Dokumentsammlungen
- **Integrationsmuster**: Native Azure-Dienstintegration mit Dependency Injection

## 🏗️ Technische Architektur

### Enterprise-RAG-Pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Zentrale .NET-Komponenten
- **Azure.AI.Projects**: Erstellen Sie einen versionierten Agenten und rufen Sie projektbezogene Datei-, Vektorspeicher- und Responses-Clients ab.
- **Azure.Identity**: Verwenden Sie `AzureCliCredential` nach `az login`.
- **Microsoft Agent Framework**: Passen Sie den an die Version gebundenen Responses-Client an ein `AIAgent` an und stellen Sie die Frage in einem `AgentSession`.

## 🔧 Enterprise-Funktionen und -Vorteile

In den Abschnitten zu Sicherheit, Skalierung und Bereitstellung werden Aspekte zur Erweiterung dieses Beispiels beschrieben, nicht jedoch im Demo implementierte Kontrollmechanismen.

### Sicherheit und Compliance
- **Microsoft Entra ID-Integration**: Identitätsverwaltung und Authentifizierung für Unternehmen
- **Rollenbasierter Zugriff**: Granulare Berechtigungen für Dokumentzugriff und Vorgänge
- **Datenschutz**: Verschlüsselung vertraulicher Dokumente bei Speicherung und Übertragung
- **Auditprotokollierung**: Umfassende Aktivitätsverfolgung für Compliance-Anforderungen

### Leistung und Skalierbarkeit
- **Verbindungspooling**: Effiziente Verwaltung von Azure-Dienstverbindungen
- **Asynchrone Verarbeitung**: Nicht blockierende Vorgänge für Szenarien mit hohem Durchsatz
- **Caching-Strategien**: Intelligentes Caching häufig aufgerufener Dokumente
- **Lastenausgleich**: Verteilte Verarbeitung für umfangreiche Bereitstellungen

### Verwaltung und Überwachung
- **Integritätsprüfungen**: Integrierte Überwachung der RAG-Systemkomponenten
- **Leistungsmetriken**: Detaillierte Analysen zur Suchqualität und Antwortzeit
- **Fehlerbehandlung**: Umfassende Ausnahmebehandlung mit Wiederholungsrichtlinien
- **Konfigurationsverwaltung**: Umgebungsspezifische Einstellungen mit Validierung

## ⚙️ Voraussetzungen und Einrichtung

Führen Sie den Vorgang aus `05-agentic-rag/code_samples` damit `document.md` aufgelöst wird. Verwenden Sie einen C# (.NET Interactive) Kernel für das Notebook. Bei den festgelegten SDK-Paketen sind einige Responses- und Tooltypen als experimentell gekennzeichnet; in den Beispielen werden diese Diagnosen explizit berücksichtigt.

**Entwicklungsumgebung:**
- .NET 10 SDK oder höher
- Visual Studio mit Unterstützung für .NET 10 oder VS Code mit der C# Erweiterung
- Azure-Abonnement mit Zugriff auf Microsoft Foundry

**Erforderliche NuGet-Pakete:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Umgebung und Berechtigungen:** Melden Sie sich mit `az login`an. Ihre Identität benötigt im Projekt die Rolle **Foundry User** , um die Agentenversion zu erstellen und File Search zu verwenden. Folgen Sie [Kurseinrichtung](../../00-course-setup/README.md) , um den Projektzugriff zu überprüfen. Legen Sie diese Shellvariablen fest oder speichern Sie sie in einer nicht nachverfolgten `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Die Bereitstellung muss Responses und File Search unterstützen. Die App lädt nur das bereitgestellte `document.md`hoch, wartet auf die Indizierung und fragt dann die von ihr erstellte Version ab. Sie versucht, diese Version, den Vektorspeicher und die hochgeladene Datei zu löschen `finally`. Wenn ein Durchlauf unterbrochen wird, überprüfen Sie das Projekt auf zurückgebliebene Ressourcen.

## 📊 Enterprise-RAG-Muster

### Muster für die Dokumentverwaltung
- **Massen-Upload**: Effiziente Verarbeitung großer Dokumentsammlungen
- **Inkrementelle Aktualisierungen**: Hinzufügen und Ändern von Dokumenten in Echtzeit
- **Versionskontrolle**: Dokumentversionierung und Änderungsverfolgung
- **Metadatenverwaltung**: Umfangreiche Dokumentattribute und Taxonomie

### Such- und Abrufmuster
- **Hybridsuche**: Kombination aus semantischer Suche und Stichwortsuche für optimale Ergebnisse
- **Facettierte Suche**: Mehrdimensionale Filterung und Kategorisierung
- **Relevanzoptimierung**: Benutzerdefinierte Bewertungsalgorithmen für domänenspezifische Anforderungen
- **Ergebnisranking**: Erweitertes Ranking mit Integration von Geschäftslogik

### Sicherheitsmuster
- **Dokumentsicherheit**: Granulare Zugriffskontrolle für jedes Dokument
- **Datenklassifizierung**: Automatische Kennzeichnung und Schutz sensibler Daten
- **Audit-Trails**: Umfassende Protokollierung aller RAG-Vorgänge
- **Datenschutz**: Funktionen zur Erkennung und Schwärzung personenbezogener Daten

## 🔒 Enterprise-Sicherheitsfunktionen

### Authentifizierung und Autorisierung
`AIProjectClient` verwendet Ihre Azure-CLI-Identität. Rollenzuweisungen im Projekt – nicht Anweisungen in der Eingabeaufforderung – bestimmen, wer Agenten erstellen oder hochgeladene Dateien lesen darf.

### Datenschutz
- **Verschlüsselung**: Durchgängige Verschlüsselung für Dokumente und Suchindizes
- **Zugriffskontrollen**: Integration mit Microsoft Entra ID für Benutzer- und Gruppenberechtigungen
- **Datenresidenz**: Steuerung des geografischen Speicherorts von Daten für Compliance-Zwecke
- **Sicherung und Wiederherstellung**: Automatisierte Sicherungs- und Notfallwiederherstellungsfunktionen

## 📈 Leistungsoptimierung

### Muster für asynchrone Verarbeitung
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Speicherverwaltung
- **Streamverarbeitung**: Verarbeiten Sie große Dokumente ohne Speicherprobleme
- **Ressourcenpooling**: Effiziente Wiederverwendung kostspieliger Ressourcen
- **Garbage Collection**: Optimierte Muster für die Speicherzuweisung
- **Verbindungsverwaltung**: Ordnungsgemäße Verwaltung des Lebenszyklus von Azure-Dienstverbindungen

### Caching-Strategien
- **Abfrage-Caching**: Häufig ausgeführte Suchvorgänge zwischenspeichern
- **Dokument-Caching**: In-Memory-Caching häufig verwendeter Dokumente
- **Index-Caching**: Optimiertes Caching von Vektorindizes
- **Ergebnis-Caching**: Intelligentes Caching generierter Antworten

## 📊 Enterprise-Anwendungsfälle

### Wissensmanagement
- **Unternehmens-Wiki**: Intelligente Suche in unternehmensweiten Wissensdatenbanken
- **Richtlinien und Verfahren**: Automatisierte Compliance- und Verfahrensberatung
- **Schulungsmaterialien**: Intelligente Unterstützung für Lernen und Entwicklung
- **Forschungsdatenbanken**: Analysesysteme für wissenschaftliche Arbeiten und Forschungsarbeiten

### Kundensupport
- **Support-Wissensdatenbank**: Automatisierte Antworten für den Kundenservice
- **Produktdokumentation**: Intelligenter Abruf von Produktinformationen
- **Anleitungen zur Fehlerbehebung**: Kontextbezogene Unterstützung bei der Problemlösung
- **FAQ-Systeme**: Dynamische Erstellung von FAQs aus Dokumentsammlungen

### Einhaltung gesetzlicher Vorschriften
- **Analyse juristischer Dokumente**: Intelligente Analyse von Verträgen und juristischen Dokumenten
- **Compliance-Überwachung**: Automatisierte Prüfung der Einhaltung gesetzlicher Vorschriften
- **Risikobewertung**: Dokumentbasierte Risikoanalyse und Berichterstellung
- **Audit-Unterstützung**: Intelligente Dokumentensuche für Audits

## 🚀 Bereitstellung in der Produktion

### Überwachung und Beobachtbarkeit
- **Application Insights**: Detaillierte Telemetrie- und Leistungsüberwachung
- **Benutzerdefinierte Metriken**: Überwachung und Alarmierung geschäftsspezifischer KPIs
- **Verteiltes Tracing**: Durchgängige Anforderungsverfolgung über Dienste hinweg
- **Integritätsdashboards**: Echtzeitvisualisierung von Systemintegrität und Leistung

### Skalierbarkeit und Zuverlässigkeit
- **Automatische Skalierung**: Automatische Skalierung auf Grundlage von Auslastungs- und Leistungsmetriken
- **Hohe Verfügbarkeit**: Bereitstellung in mehreren Regionen mit Failover-Funktionen
- **Lasttests**: Leistungsvalidierung unter Enterprise-Auslastung
- **Notfallwiederherstellung**: Automatisierte Sicherungs- und Wiederherstellungsverfahren

Sind Sie bereit, RAG-Systeme in Enterprise-Qualität zu entwickeln, die vertrauliche Dokumente im großen Maßstab verarbeiten können? Lassen Sie uns intelligente Wissenssysteme für Unternehmen entwerfen! 🏢📖✨

## Codeimplementierung

[Notebook-Ausgabe](./05-dotnet-agent-framework.ipynb) · [Dateibasierte App](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

So führen Sie das Beispiel aus:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Oder verwenden Sie `dotnet run` direkt:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Der Code demonstriert:

1. **Paketinstallation**: Installation der erforderlichen NuGet-Pakete für Azure AI Agents
2. **Umgebungskonfiguration**: Laden der Microsoft Foundry-Endpunkt- und Modelleinstellungen
3. **Dokument-Upload**: Hochladen eines Dokuments zur RAG-Verarbeitung
4. **Erstellung eines Vektorspeichers**: Erstellen eines Vektorspeichers für die semantische Suche
5. **Agentenkonfiguration**: Einrichten eines KI-Agenten mit File-Search-Funktionen
6. **Abfrageausführung**: Ausführen von Abfragen für das hochgeladene Dokument

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->