---
name: microsoft-docs
---
# Microsoft-Dokumentation

Recherchekompetenz für das Microsoft-Technologieökosystem. Umfasst learn.microsoft.com und Dokumentation, die außerhalb davon liegt (VS Code-, GitHub- und Aspire-Repositories sowie Repositories des Agent Framework).

---

## Standard: Microsoft Learn MCP

Verwende diese Tools für **alles auf learn.microsoft.com** – Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows und mehr. Dies ist das primäre Tool für die große Mehrheit der Anfragen zur Microsoft-Dokumentation.

| Tool | Zweck |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com durchsuchen – Konzepte, Anleitungen, Tutorials und Konfiguration |
| `microsoft_code_sample_search` | Finde funktionierende Codebeispiele aus Learn-Dokumenten. Übergib `language` (`python`, `csharp`, usw.) für die besten Ergebnisse |
| `microsoft_docs_fetch` | Den vollständigen Inhalt einer bestimmten URL abrufen (wenn die Suchauszüge nicht ausreichen) |

Verwende `microsoft_docs_fetch` nach der Suche, wenn du vollständige Tutorials, alle Konfigurationsoptionen oder den vollständigen Inhalt abgeschnittener Suchauszüge benötigst.

---

## Ausnahmen: Wann andere Tools zu verwenden sind

Die folgenden Kategorien befinden sich **außerhalb von** learn.microsoft.com. Verwende stattdessen das angegebene Tool.

### Aspire – Aspire MCP Server verwenden (bevorzugt) oder Context7

Die Aspire-Dokumentation befindet sich auf **aspire.dev**, nicht auf Learn. Welches Tool am besten geeignet ist, hängt von deiner Aspire-CLI-Version ab:

**CLI 13.2+** (empfohlen) – Der Aspire-MCP-Server umfasst integrierte Suchtools für die Dokumentation:

| MCP-Tool | Beschreibung |
|----------|-------------|
| `list_docs` | Listet die gesamte verfügbare Dokumentation auf aspire.dev auf |
| `search_docs` | Gewichtete lexikalische Suche in Inhalten auf aspire.dev |
| `get_doc` | Ruft ein bestimmtes Dokument anhand seines Slugs ab |

Diese sind in Aspire CLI 13.2 enthalten ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Aktualisieren: `aspire update --self --channel daily`.

**CLI 13.1** – Der MCP-Server bietet die Suche nach Integrationen (`list_integrations`, `get_integration_docs`) aber **keine** Dokumentationssuche. Verwende stattdessen Context7:

| Bibliotheks-ID | Verwendung |
|---|---|
| `/microsoft/aspire.dev` | Primär – Anleitungen, Integrationen, CLI-Referenz, Bereitstellung |
| `/microsoft/aspire` | Laufzeitquellcode – API-Interna, Implementierungsdetails |
| `/communitytoolkit/aspire` | Community-Integrationen – Go, Java, Node.js, Ollama |

### VS Code – Context7 verwenden

Die VS-Code-Dokumentation befindet sich auf **code.visualstudio.com**, nicht auf Learn.

| Bibliotheks-ID | Verwendung |
|---|---|
| `/websites/code_visualstudio` | Benutzerdokumentation – Einstellungen, Funktionen, Debugging, Remote-Entwicklung |
| `/websites/code_visualstudio_api` | Erweiterungs-API – Webviews, TreeViews, Befehle, Erweiterungspunkte |

### GitHub – Context7 verwenden

Die GitHub-Dokumentation befindet sich auf **docs.github.com** und **cli.github.com**.

| Bibliotheks-ID | Verwendung |
|---|---|
| `/websites/github_en` | Actions, API, Repositories, Sicherheit, Administration, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) Befehle und Flags |

### Agent Framework – Learn MCP + Context7 verwenden

Tutorials zum Agent Framework befinden sich auf learn.microsoft.com (verwende `microsoft_docs_search`), aber das **GitHub-Repository** enthält API-Details, die den veröffentlichten Dokumenten oft voraus sind – insbesondere die DevUI-REST-API-Referenz, CLI-Optionen und die .NET-Integration.

| Bibliotheks-ID | Verwendung |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutorials – DevUI-Anleitungen, Tracing, Workflow-Orchestrierung |
| `/microsoft/agent-framework` | API-Details – DevUI-REST-Endpunkte, CLI-Flags, Authentifizierung, .NET `AddDevUI`/`MapDevUI` |

**DevUI-Tipp:** Durchsuche den Learn-Website-Quellbestand nach Anleitungen und anschließend den Repository-Quellbestand nach API-spezifischen Details (Endpunktschemas, Proxy-Konfiguration, Authentifizierungstoken).

---

## Context7 einrichten

Löse bei jeder Context7-Abfrage zuerst die Bibliotheks-ID auf (einmal pro Sitzung):

1. Rufe `mcp_context7_resolve-library-id` mit dem Namen der Technologie auf
2. Rufe `mcp_context7_query-docs` mit der zurückgegebenen Bibliotheks-ID und einer spezifischen Abfrage auf

---

## Effektive Abfragen formulieren

Sei spezifisch – gib Version, Absicht und Sprache an:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Kontext einbeziehen:
- **Version** falls relevant (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Aufgabenabsicht** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Sprache** bei mehrsprachiger Dokumentation (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->