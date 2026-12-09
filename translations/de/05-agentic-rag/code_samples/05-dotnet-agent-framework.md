# 🔍 Enterprise-RAG mit Microsoft Foundry (.NET)

## 📋 Lernziele

Verwenden Sie das Microsoft Agent Framework und einen versionierten Microsoft-Foundry-Agenten, um eine Frage zur Reiseversicherung anhand des bereitgestellten `document.md` zu beantworten.

- Laden Sie das Dokument hoch und warten Sie, bis die Indizierung in einem Vektorspeicher abgeschlossen ist.
- Stellen Sie dem Agenten ein File-Search-Tool bereit, das auf diesen Speicher beschränkt ist.
- Bitten Sie um eine Antwort mit Quellenangaben. Stellen Sie eine nicht damit zusammenhängende Frage, um zu prüfen, ob der Agent seiner Anweisung zum Ablehnen folgt.
- Entfernen Sie nach der Übung die hochgeladene Datei, den Speicher und die Agentenversion.

## 🎯 Enterprise-RAG-Architektur

### Zentrale Enterprise-Komponenten
- **Microsoft Foundry**: Verwaltete Enterprise-KI-Plattform mit Sicherheits- und Compliancefunktionen
- **Versionierte Agenten**: Eine deklarative Foundry-Agentendefinition bindet File Search an den Vektorspeicher dieses Durchlaufs
- **Vektorspeicherverwaltung**: Dokumentindizierung und -abruf auf Enterprise-Niveau
- **Identitätsintegration**: Microsoft-Entra-ID-Authentifizierung und rollenbasierte Zugriffssteuerung

### Vorteile von .NET für Unternehmen
- **Typsicherheit**: Validierung von RAG-Vorgängen und Datenstrukturen zur Kompilierzeit
- **Asynchrone Leistung**: Nicht blockierende Dokumentverarbeitungs- und Suchvorgänge
- **Speicherverwaltung**: Effiziente Ressourcennutzung für große Dokumentensammlungen
- **Integrationsmuster**: Native Azure-Dienstintegration mit Dependency Injection

## 🏗️ Technische Architektur

### Enterprise-RAG-Pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Zentrale .NET-Komponenten
- **Azure.AI.Projects**: Erstellen Sie einen versionierten Agenten und rufen Sie projektbezogene Clients für Dateien, Vektorspeicher und Responses ab.
- **Azure.Identity**: Verwenden Sie `AzureCliCredential` nach `az login`.
- **Microsoft Agent Framework**: Passen Sie den an eine Version gebundenen Responses-Client an ein `AIAgent` an und stellen Sie die Frage in einem `AgentSession`.

## 🔧 Enterprise-Funktionen und -Vorteile

Die Abschnitte zu Sicherheit, Skalierung und Bereitstellung beschreiben Aspekte zur Erweiterung dieses Beispiels, keine vom Demo implementierten Kontrollen.

### Sicherheit und Compliance
- **Microsoft-Entra-ID-Integration**: Verwaltung und Authentifizierung von Unternehmensidentitäten
- **Rollenbasierter Zugriff**: Fein abgestufte Berechtigungen für den Dokumentzugriff und Vorgänge
- **Datenschutz**: Verschlüsselung gespeicherter und übertragener sensibler Dokumente
- **Überwachungsprotokollierung**: Umfassende Aktivitätsverfolgung für Compliance-Anforderungen

### Leistung und Skalierbarkeit
- **Verbindungspooling**: Effiziente Verwaltung von Verbindungen zu Azure-Diensten
- **Asynchrone Verarbeitung**: Nicht blockierende Vorgänge für Szenarien mit hohem Durchsatz
- **Caching-Strategien**: Intelligentes Caching häufig abgerufener Dokumente
- **Lastenausgleich**: Verteilte Verarbeitung für Bereitstellungen im großen Maßstab

### Verwaltung und Überwachung
- **Integritätsprüfungen**: Integrierte Überwachung von RAG-Systemkomponenten
- **Leistungsmetriken**: Detaillierte Analysen zur Suchqualität und Antwortzeit
- **Fehlerbehandlung**: Umfassende Ausnahmebehandlung mit Wiederholungsrichtlinien
- **Konfigurationsverwaltung**: Umgebungsspezifische Einstellungen mit Validierung

## ⚙️ Voraussetzungen und Einrichtung

Führen Sie den Befehl von `05-agentic-rag/code_samples` aus, damit `document.md` aufgelöst wird. Verwenden Sie für das Notebook einen C#-Kernel (.NET Interactive). Bei den festgelegten SDK-Paketen sind einige Responses- und Tooltypen als experimentell gekennzeichnet; in den Beispielen werden die entsprechenden Diagnosen ausdrücklich zugelassen.

**Entwicklungsumgebung:**
- .NET 10 SDK oder höher
- Visual Studio mit .NET-10-Unterstützung oder VS Code mit der C#-Erweiterung
- Azure-Abonnement mit Zugriff auf Microsoft Foundry

**Erforderliche NuGet-Pakete:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Umgebung und Berechtigungen:** Melden Sie sich mit `az login` an. Ihre Identität benötigt im Projekt die Rolle **Foundry User**, um die Agentenversion zu erstellen und File Search zu verwenden. Befolgen Sie [Kurseinrichtung](../../00-course-setup/README.md), um den Projektzugriff zu überprüfen. Legen Sie diese Shell-Variablen fest oder tragen Sie sie in eine nicht nachverfolgte Datei `.env` ein:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Die Bereitstellung muss Responses und File Search unterstützen. Die App lädt nur das bereitgestellte `document.md` hoch, wartet auf die Indizierung und fragt anschließend die von ihr erstellte Version ab. Sie versucht, diese Version, den Vektorspeicher und die hochgeladene Datei in `finally` zu löschen. Prüfen Sie bei einer unterbrochenen Ausführung, ob im Projekt Ressourcen zurückgeblieben sind.

## 📊 Enterprise-RAG-Muster

### Muster für die Dokumentverwaltung
- **Massenupload**: Effiziente Verarbeitung großer Dokumentensammlungen
- **Inkrementelle Aktualisierungen**: Hinzufügen und Ändern von Dokumenten in Echtzeit
- **Versionskontrolle**: Dokumentversionierung und Nachverfolgung von Änderungen
- **Metadatenverwaltung**: Umfangreiche Dokumentattribute und Taxonomie

### Such- und Abrufmuster
- **Hybride Suche**: Kombination semantischer Suche mit Stichwortsuche für optimale Ergebnisse
- **Facettierte Suche**: Mehrdimensionale Filterung und Kategorisierung
- **Relevanzoptimierung**: Individuelle Bewertungsalgorithmen für domänenspezifische Anforderungen
- **Ergebnisrangfolge**: Erweiterte Rangfolge mit Integration von Geschäftslogik

### Sicherheitsmuster
- **Sicherheit auf Dokumentebene**: Fein abgestufte Zugriffskontrolle für jedes Dokument
- **Datenklassifizierung**: Automatische Kennzeichnung und Schutz sensibler Daten
- **Prüfpfade**: Umfassende Protokollierung aller RAG-Vorgänge
- **Datenschutz**: Funktionen zur Erkennung und Schwärzung personenbezogener Daten

## 🔒 Enterprise-Sicherheitsfunktionen

### Authentifizierung und Autorisierung
`AIProjectClient` verwendet Ihre Azure-CLI-Identität. Projektrollenzuweisungen – nicht Anweisungen in der Eingabeaufforderung – bestimmen, wer Agenten erstellen oder hochgeladene Dateien lesen darf.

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
- **Streamingverarbeitung**: Verarbeitung großer Dokumente ohne Speicherprobleme
- **Ressourcenpooling**: Effiziente Wiederverwendung kostenintensiver Ressourcen
- **Garbage Collection**: Optimierte Muster für die Speicherzuweisung
- **Verbindungsverwaltung**: Ordnungsgemäßer Lebenszyklus von Verbindungen zu Azure-Diensten

### Caching-Strategien
- **Abfrage-Caching**: Zwischenspeichern häufig ausgeführter Suchvorgänge
- **Dokument-Caching**: In-Memory-Caching häufig verwendeter Dokumente
- **Index-Caching**: Optimiertes Caching von Vektorindizes
- **Ergebnis-Caching**: Intelligentes Zwischenspeichern generierter Antworten

## 📊 Enterprise-Anwendungsfälle

### Wissensmanagement
- **Unternehmens-Wiki**: Intelligente Suche in unternehmensweiten Wissensdatenbanken
- **Richtlinien und Verfahren**: Automatisierte Compliance- und Verfahrenshinweise
- **Schulungsmaterialien**: Intelligente Unterstützung für Lernen und Entwicklung
- **Forschungsdatenbanken**: Systeme zur Analyse akademischer Arbeiten und Forschungspublikationen

### Kundensupport
- **Support-Wissensdatenbank**: Automatisierte Antworten für den Kundenservice
- **Produktdokumentation**: Intelligenter Abruf von Produktinformationen
- **Anleitungen zur Fehlerbehebung**: Kontextbezogene Unterstützung bei der Problemlösung
- **FAQ-Systeme**: Dynamische Erstellung häufig gestellter Fragen aus Dokumentensammlungen

### Einhaltung gesetzlicher Vorschriften
- **Analyse rechtlicher Dokumente**: Intelligente Analyse von Verträgen und Rechtsdokumenten
- **Compliance-Überwachung**: Automatisierte Prüfung der Einhaltung gesetzlicher Vorschriften
- **Risikobewertung**: Dokumentbasierte Risikoanalyse und Berichterstattung
- **Audit-Unterstützung**: Intelligente Dokumentensuche für Audits

## 🚀 Produktivbereitstellung

### Überwachung und Beobachtbarkeit
- **Application Insights**: Detaillierte Telemetrie und Leistungsüberwachung
- **Benutzerdefinierte Metriken**: Erfassung und Alarmierung geschäftsspezifischer KPIs
- **Verteiltes Tracing**: Durchgängige Nachverfolgung von Anforderungen über mehrere Dienste hinweg
- **Integritätsdashboards**: Visualisierung des Systemzustands und der Leistung in Echtzeit

### Skalierbarkeit und Zuverlässigkeit
- **Automatische Skalierung**: Automatische Skalierung auf Grundlage von Auslastungs- und Leistungsmetriken
- **Hohe Verfügbarkeit**: Bereitstellung in mehreren Regionen mit Failover-Funktionen
- **Lasttests**: Leistungsvalidierung unter Enterprise-Auslastungsbedingungen
- **Notfallwiederherstellung**: Automatisierte Sicherungs- und Wiederherstellungsverfahren

Sind Sie bereit, RAG-Systeme auf Enterprise-Niveau zu entwickeln, die sensible Dokumente in großem Umfang verarbeiten können? Entwickeln wir intelligente Wissenssysteme für Unternehmen! 🏢📖✨

## Codeimplementierung

[Notebook-Version](./05-dotnet-agent-framework.ipynb) · [Dateibasierte App](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

So führen Sie das Beispiel aus:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Oder verwenden Sie direkt `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Der Code veranschaulicht:

1. **Paketinstallation**: Installation der erforderlichen NuGet-Pakete für Azure AI Agents
2. **Umgebungskonfiguration**: Laden der Microsoft-Foundry-Endpunkt- und Modelleinstellungen
3. **Dokumentupload**: Hochladen eines Dokuments zur RAG-Verarbeitung
4. **Erstellung eines Vektorspeichers**: Erstellen eines Vektorspeichers für die semantische Suche
5. **Agentenkonfiguration**: Einrichten eines KI-Agenten mit Funktionen zur Dateisuche
6. **Abfrageausführung**: Ausführen von Abfragen zum hochgeladenen Dokument

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->