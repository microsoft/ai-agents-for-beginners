# Skalierbare Agents mit Microsoft Foundry bereitstellen

![Skalierbare Agents bereitstellen](../../../translated_images/de/lesson-16-thumbnail.d78cace536bc5d50.webp)

Bis zu diesem Punkt im Kurs haben Sie Agents erstellt, die auf Ihrem Laptop, in einem Notebook und gesteuert durch `az login` sowie eine Handvoll Umgebungsvariablen laufen. Genau so lernt man am besten. So sollte man jedoch keinen Agent betreiben, auf den sich Tausende Kunden um 3 Uhr morgens verlassen.

In dieser Lektion geht es um die Lücke zwischen „Auf meinem Rechner funktioniert es“ und „In der Produktion funktioniert es zuverlässig und kostengünstig“. Wir schließen diese Lücke mit **Microsoft Foundry** und dem **Microsoft Foundry Agent Service**. Dazu erstellen wir einen echten Kundensupport-Agent mit Tools, Retrieval, Arbeitsspeicher, Evaluierung und Überwachung.

## Einführung

In dieser Lektion geht es um:

- Den Unterschied zwischen einem **Prototyp-Agent** und einem **bereitgestellten Agent** und darum, warum der Übergang vor allem alles *rund um* das Modell betrifft.
- **Bereitstellungsmuster** für Agents: clientgehostet, servicegehostet (Hosted Agents) und workfloworchestriert.
- Den **Lebenszyklus eines Agents** in Microsoft Foundry — erstellen, versionieren, bereitstellen, evaluieren, beobachten, außer Betrieb nehmen.
- **Skalierungsstrategien**: Modellrouting, Caching, Parallelität und zustandsloses Design.
- **Beobachtbarkeit** mit OpenTelemetry und Foundry-Tracing.
- **Kostenoptimierung** durch Modellauswahl, Routing und Evaluierungsschranken.
- **Überlegungen für Unternehmen**: Governance, menschliche Freigabe und der sichere Betrieb von MCP-Servern in der Produktion.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- das passende Bereitstellungsmuster für eine bestimmte Agent-Workload auswählen.
- einen Agent im Microsoft Foundry Agent Service bereitstellen, sodass er versioniert, gesteuert und beobachtbar ist.
- einen Agent für Tracing instrumentieren und eine Evaluierungspipeline einrichten, die vor jeder Freigabe ausgeführt wird.
- Modellrouting und Caching einsetzen, um Latenz und Kosten auch bei hoher Skalierung unter Kontrolle zu halten.
- eine menschliche Freigabe für Aktionen mit hohem Risiko einrichten und einen MCP-Server auf produktionssichere Weise integrieren.

## Voraussetzungen

In dieser Lektion wird vorausgesetzt, dass Sie die vorherigen Lektionen abgeschlossen haben und mit Folgendem vertraut sind:

- Agents mit dem [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) erstellen (Lektion 14).
- [Tool-Nutzung](../04-tool-use/README.md) (Lektion 4) und [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agent-Speicher](../13-agent-memory/README.md) (Lektion 13) und [Agentic-Protokolle / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Beobachtbarkeit und Evaluierung](../10-ai-agents-production/README.md) (Lektion 10) — diese Lektion baut direkt darauf auf.

Außerdem benötigen Sie:

- Ein **Azure-Abonnement** und ein **Microsoft Foundry-Projekt** mit mindestens einem bereitgestellten Chatmodell.
- Die **Azure CLI**, angemeldet beim Verzeichnis des Projekts, mit der Rolle **Foundry User** für das Projekt. Folgen Sie der Anleitung unter [Kurseinrichtung und Anmeldeprüfungen](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ und die Pakete aus dem Repository [`requirements.txt`](../../../requirements.txt).

Eine Bereitstellung und die Richtliniendaten im Arbeitsspeicher genügen für das gesamte Notebook. Um zwei Routingstufen auszuprobieren, legen Sie `AZURE_AI_SMALL_MODEL` und `AZURE_AI_LARGE_MODEL` auf tatsächliche Bereitstellungsnamen im selben Projekt fest. Für die optionale Azure AI Search geben Sie sowohl `AZURE_SEARCH_SERVICE_ENDPOINT` als auch einen schreibgeschützten Abfrageschlüssel in `AZURE_SEARCH_API_KEY` an. Der vorhandene Index (`contoso-policies` oder `AZURE_SEARCH_INDEX_NAME`) muss durchsuchbaren Richtlinientext enthalten und diesen in einem abrufbaren Feld `content` zurückgeben. Das Notebook fragt den Index ab; es erstellt oder befüllt ihn nicht.

## Vom Prototyp zur Produktion: Was ändert sich tatsächlich?

Ein Prototyp-Agent und ein Produktions-Agent haben denselben Kernablauf — schlussfolgern, Tools aufrufen, antworten. Was sich ändert, ist alles, was diesen Ablauf umgibt. Das Modell macht vielleicht 20 % eines Produktions-Agents aus; die anderen 80 % sind das operative Gerüst.

| Aspekt | Prototyp | Produktion |
| --- | --- | --- |
| **Hosting** | Läuft in Ihrem Notebook | Läuft als gehosteter Dienst, versioniert und wird ausgerollt |
| **Identität** | Ihr `az login`-Token | Verwaltete Identität mit eingeschränkter RBAC |
| **Zustand** | Im Arbeitsspeicher, nach einem Neustart verloren | Extern gespeichert (Thread-Speicher, Speicherdienst) |
| **Fehler** | Sie sehen den Traceback | Wiederholungsversuche, Fallbacks, Warteschlange für nicht zustellbare Nachrichten, Warnmeldungen |
| **Kosten** | „Das kostet nur ein paar Cent“ | Pro Anfrage erfasst, geroutet, zwischengespeichert und budgetiert |
| **Qualität** | Sie überfliegen die Ausgabe | Vor jeder Freigabe automatisch evaluiert |
| **Vertrauen** | Sie genehmigen jede Aktion | Richtlinien + Mensch-in-der-Schleife bei riskanten Aktionen |

Behalten Sie diese Tabelle im Hinterkopf. Jeder der folgenden Abschnitte bezieht sich auf eine dieser Zeilen.

## Bereitstellungsmuster für Agents

Es gibt drei Muster, die Sie oft in Kombination verwenden werden.

Bevor Sie sich für eine Produktionslaufzeitumgebung entscheiden, vergleichen Sie [Microsoft-Agenttypen auf einen Blick in Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Wählen Sie einen Foundry-Prompt-Agent, wenn Modell, Anweisungen und Tools ausreichen, oder einen gehosteten Agent, wenn Sie ein eigenes Framework, einen eigenen Zustand, Middleware oder eine Multi-Agent-Orchestrierung benötigen. Ein Prompt-Agent mit dem Microsoft-Copilot-Harness (Vorschau) bietet verwaltete mehrstufige Datei-, Tool- und Skill-Aufgaben, aber Microsoft empfiehlt diese Vorschau nicht für Produktionsworkloads. Das Harness ist eine Laufzeitoption für einen Prompt-Agent und kein separater Agenttyp.

### 1. Clientgehostete Agents

Das Agent-Objekt befindet sich innerhalb des Prozesses *Ihrer* Anwendung. Ihr Code ruft den Modellanbieter direkt auf; der Schlussfolgerungsablauf läuft in Ihrem Dienst. So wurde in allen vorherigen Lektionen vorgegangen.

- **Verwenden Sie dieses Muster, wenn** Sie die volle Kontrolle über den Ablauf, eine benutzerdefinierte Middleware oder die Einbettung des Agents in ein vorhandenes Backend benötigen.
- **Abwägung**: Sie sind selbst für Skalierung, Zustand und Ausfallsicherheit verantwortlich.

### 2. Gehostete Agents (Foundry Agent Service)

Verpacken Sie Ihren eigenen Agent-Code und Ihr Framework in einem Container. Ihr Code steuert den Schlussfolgerungsablauf und die Orchestrierung; Foundry führt den Container aus und stellt Endpunkt, Identität, Skalierung und Beobachtbarkeit bereit. Das unterscheidet sich von einem Prompt-Agent, bei dem Foundry auch die Orchestrierung übernimmt.

- **Verwenden Sie dieses Muster, wenn** Sie mit von Foundry verwaltetem Hosting ein eigenes Framework, einen eigenen Zustand, Middleware oder eine Multi-Agent-Orchestrierung benötigen.
- **Abwägung**: Sie müssen weiterhin Ihre Agent-Logik und Abhängigkeiten verwalten, auch wenn Foundry das Hosting übernimmt.

### 3. Agent-Workflows

Mehrere Agents (und Tools) werden zu einem Graphen mit explizitem Kontrollfluss zusammengesetzt — sequenzielle Schritte, Verzweigungen, Knoten für menschliche Freigaben und dauerhafte Prüfpunktmarkierungen, mit denen der Ablauf angehalten und fortgesetzt werden kann. Hierbei wird die Funktion **Workflows** des Microsoft Agent Frameworks im Bereitstellungsmaßstab eingesetzt.

- **Verwenden Sie dieses Muster, wenn** eine einzelne Aufgabe mehrere spezialisierte Agents umfasst oder einen Freigabeschritt in der Mitte erfordert.
- **Abwägung**: mehr bewegliche Teile; erfordert Beobachtbarkeit auf Orchestrierungsebene.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Der Lebenszyklus eines Agents in Microsoft Foundry

Einen Agent bereitzustellen, ist kein einmaliger `push`. Es ist ein Kreislauf, der einem Softwarefreigabezyklus sehr ähnlich sieht, denn genau das ist er.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Die zentrale Idee aus [Lektion 10](../10-ai-agents-production/README.md) gilt weiterhin: **Die Offline-Evaluierung ist eine Freigabeschranke und kein nachträglicher Gedanke.** Eine neue Agent-Version wird nur bereitgestellt, wenn sie Ihre Evaluierungsschwellenwerte erreicht. Die Online-Beobachtbarkeit speist reale Fehler anschließend wieder in Ihren Offline-Testsatz ein. Das ist der gesamte Kreislauf.

## Skalierungsstrategien

Einen Agent zu skalieren, unterscheidet sich von der Skalierung einer zustandslosen Web-API, da jede Anfrage mehrere kostspielige Modell- und Tool-Aufrufe auslösen kann. Vier Techniken bewältigen den größten Teil der Last.

**Zustandslose Anfrageverarbeitung.** Speichern Sie keinen benutzerspezifischen Zustand im Prozessspeicher. Speichern Sie Konversationsthreads im Foundry-Thread-Speicher oder in einem Speicherdienst, damit jede Instanz jede Anfrage bearbeiten kann. So können Sie horizontal skalieren — Instanzen hinzufügen, ohne sitzungsgebundene Verbindungen.

**Modellrouting.** Nicht jede Anfrage benötigt Ihr leistungsfähigstes (und teuerstes) Modell. Leiten Sie einfache Anfragen — Intentklassifizierung, kurze Faktenantworten — an ein kleines, schnelles Modell weiter und behalten Sie das große Modell für echte Schlussfolgerungen vor. Der **Model Router** von Foundry kann das für Sie übernehmen, oder Sie implementieren selbst einen einfachen Klassifizierer. Die DIY-Version erstellen Sie im praktischen Teil.

**Antwort-Caching.** Viele Supportanfragen sind nahezu identisch („Wie setze ich mein Kennwort zurück?“). Zwischenspeichern Sie Antworten auf häufig gestellte Fragen und geben Sie sie zurück, ohne das Modell überhaupt aufzurufen. Schon eine moderate Cache-Trefferrate senkt Kosten und Latenz spürbar.

**Parallelität und Rückstaukontrolle.** Modellanbieter haben Ratenbegrenzungen. Begrenzen Sie Ihre Parallelität, verwenden Sie Wiederholungsversuche mit exponentiellem Backoff und behandeln Sie Fehler kontrolliert (eine eingereihte Antwort wie „Wir kümmern uns darum“ ist besser als ein 500-Fehler).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Beobachtbarkeit in der Produktion

Was Sie nicht sehen können, können Sie nicht betreiben. Wie in Lektion 10 behandelt, gibt das Microsoft Agent Framework nativ **OpenTelemetry**-Traces aus — jeder Modellaufruf, Tool-Aufruf und Orchestrierungsschritt wird zu einem Span. In der Produktion exportieren Sie diese Spans zu Microsoft Foundry (oder einem beliebigen OTel-kompatiblen Backend), damit Sie Folgendes tun können:

- Eine einzelne Kundenbeschwerde über jeden Modell- und Tool-Aufruf hinweg lückenlos nachverfolgen.
- Die p50-/p95-Latenz und die Kosten pro Anfrage im Zeitverlauf beobachten.
- Bei Spitzen der Fehlerrate und Kostenanomalien Warnmeldungen auslösen, bevor Ihre Nutzer (oder Ihr Finanzteam) sie bemerken.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attribute wie `customer.tier` und `routed.model` machen aus einer Flut von Traces konkrete Fragen, die sich beantworten lassen („Werden Unternehmenskunden zu oft an das kleine Modell weitergeleitet?“).

## Kostenoptimierung

Bei Produktions-Agents werden die Kosten hauptsächlich durch Tokens bestimmt. Drei Hebel, nach ihrer Wirkung geordnet:

1. **Das passende Modell wählen.** Ein kleines Modell, das Ihre Evaluierungsschranke besteht, ist fast immer günstiger als ein großes, das sie ebenfalls besteht. Verwenden Sie die Evaluierung, um zu *beweisen*, dass das kleine Modell gut genug ist, anstatt aus Vorsicht standardmäßig das größte Modell zu verwenden.
2. **Nach Komplexität routen.** Wie oben beschrieben — zahlen Sie die Preise für große Modelle nur bei Anfragen, die Schlussfolgerungen mit einem großen Modell erfordern.
3. **Konsequent zwischenspeichern.** Der günstigste Modellaufruf ist der, den Sie gar nicht erst tätigen.

Evaluierungsschranken und Kostenkontrolle sind dieselbe Disziplin aus zwei Blickwinkeln: Die Evaluierung gibt Ihnen die *Qualitätsuntergrenze* vor, während Routing und Caching die *Kosten* so nah wie möglich an dieser Untergrenze halten.

## Überlegungen zur Bereitstellung in Unternehmen

**Governance.** Gehostete Agents übernehmen die RBAC, Inhaltssicherheit und Überwachungsprotokollierung von Foundry. Weisen Sie jedem Agent eine verwaltete Identität mit den geringsten erforderlichen Berechtigungen zu — schreibgeschützten Zugriff auf die Wissensdatenbank, eingeschränkten Zugriff auf die Ticketing-API, sonst nichts.

**Mensch-in-der-Schleife.** Manche Aktionen haben zu weitreichende Folgen, um sie vollständig zu automatisieren — eine Rückerstattung ausstellen, ein Konto löschen, an ein Rechtsteam eskalieren. Das Microsoft Agent Framework unterstützt Tools, für die eine **Genehmigung erforderlich** ist: Der Agent schlägt die Aktion vor, die Ausführung wird angehalten, ein Mensch genehmigt oder lehnt ab, und der Workflow wird fortgesetzt. Das Grundprinzip haben Sie in [Lektion 6](../06-building-trustworthy-agents/README.md) kennengelernt; hier setzen Sie es ein.

**MCP in der Produktion.** [MCP](../11-agentic-protocols/README.md) ermöglicht es Ihrem Agent, externe Tools über eine Standardschnittstelle zu verwenden. Behandeln Sie in der Produktion jeden MCP-Server als nicht vertrauenswürdige Grenze: Fixieren Sie die Serverversion, führen Sie ihn mit einer eingeschränkten Identität aus, validieren Sie seine Ausgaben und geben Sie niemals Geheimnisse an ihn weiter. Ein MCP-Server ist eine Abhängigkeit, und Abhängigkeiten müssen aktualisiert, geprüft und ratenbegrenzt werden.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Diese drei Diagramme — Entwicklung, Bereitstellung, Laufzeit — zeigen denselben Agent in drei Phasen seines Lebens. Im folgenden praktischen Teil erstellen Sie ihn Schritt für Schritt.

## Praktischer Teil: Ein produktionsreifer Kundensupport-Agent

Öffnen Sie [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) und arbeiten Sie es vollständig durch. Sie erstellen einen **Contoso-Kundensupport-Agent** mit allen integrierten Funktionen für den Produktionseinsatz:

1. **Tool-Aufrufe** — Bestellstatus abfragen und Supporttickets eröffnen.
2. **RAG** — Richtlinienfragen anhand einer Wissensdatenbank beantworten (Azure AI Search, mit einem Fallback im Arbeitsspeicher, sodass das Notebook auch ohne eine Search-Ressource ausgeführt werden kann).
3. **Speicher** — den Kunden über mehrere Gesprächsrunden hinweg im Gedächtnis behalten.
4. **Modellrouting** — ein Komplexitätsklassifizierer leitet jede Anfrage an ein kleines oder großes Modell weiter.
5. **Antwort-Caching** — wiederholte Fragen werden aus dem Cache beantwortet.
6. **Menschliche Freigabe** — Rückerstattungen über einem Schwellenwert werden angehalten, bis ein Mensch sie genehmigt.
7. **Evaluierungspipeline** — ein kleiner Offline-Testsatz bewertet den Agent und dient als Freigabeschranke.
8. **Beobachtbarkeit** — OpenTelemetry-Tracing für jede Anfrage.

### Schritt-für-Schritt-Anleitung

Das Notebook ist so aufgebaut, dass jeder Produktionsaspekt in einem eigenständigen, ausführbaren Abschnitt behandelt wird. Das Herzstück ist der Anfragehandler mit Routing und Caching:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Die Evaluierungsschranke, die eine Freigabe schützt, sieht folgendermaßen aus:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Lesen Sie jede Zeile — die Grundbausteine im Notebook sind bewusst einfach gehalten, sodass nichts hinter einem Framework-Aufruf verborgen bleibt.

## Einen bereitgestellten Agent mit Smoke-Tests überprüfen

Die obige Evaluierungsschranke wird *offline* anhand Ihres Agent-Objekts ausgeführt. Sobald der Agent als Hosted Agent bereitgestellt ist, benötigen Sie noch eine weitere, sogar günstigere Prüfung: **Antwortet der bereitgestellte Endpunkt tatsächlich?**

Eine „erfolgreiche“ Bereitstellung beweist lediglich, dass die Steuerungsebene die Definition akzeptiert hat – sie beweist nicht, dass der Agent reagiert. Eine fehlende Abhängigkeit, eine fehlerhafte Modellweiterleitung oder eine abgelaufene Verbindung kann zu einer grünen Bereitstellung führen, die nichts zurückgibt. Ein **Smoke-Test** erkennt das innerhalb von Sekunden bei jeder Bereitstellung, ohne den Aufwand einer vollständigen Evaluierung.

Dieses Repository enthält eine sofort einsatzbereite Smoke-Test-Pipeline auf Basis der GitHub-Aktion [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) enthält Prompts und Assertions für den Contoso-Supportagenten (fundierte Richtlinienantworten, eine Bestellabfrage, themenbezogene Antworten und Kontinuität über mehrere Nachrichten hinweg). Kataloge für die Agenten anderer Lektionen befinden sich ebenfalls dort — siehe [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) meldet sich mit Azure OIDC an und sendet jeden Prompt per POST an den Responses-Endpunkt des Agenten. Bei jeder nicht erfüllten Assertion schlägt der Job fehl.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Führen Sie den Workflow im Tab **Actions** aus, sobald Ihr Agent bereitgestellt ist, und geben Sie den Endpunkt Ihres Foundry-Projekts sowie den Agentennamen an. Die föderierte Identität ruft den Endpunkt auf, ohne den Agenten zu ändern: Weisen Sie ihr **Foundry Agent Consumer** für den Agenten oder für das Projekt zu, um mehrere Agenten zu testen. Stellen Sie sich die Ebenen als Pyramide vor: Smoke-Tests (erreichbar und reaktionsfähig?) laufen bei jeder Bereitstellung, Offline-Evaluierung (gut genug für die Freigabe?) vor der Hochstufung und Online-Evaluierung (wie schlägt sich der Agent in der Praxis?) kontinuierlich.

## Wissensüberprüfung

Prüfen Sie Ihr Verständnis, bevor Sie mit der Aufgabe fortfahren.

**1. Welchen ungefähren Anteil eines Produktionsagenten macht „das Modell“ aus, und was ist der Rest?**

<details>
<summary>Antwort</summary>

Das Modell bildet nur einen kleinen Teil des Systems — häufig werden etwa 20 % angegeben. Der Rest ist das operative Gerüst: Hosting und Versionierung, Identität und RBAC, ausgelagerter Zustand, Fehlerbehandlung, Kostenverfolgung, Evaluierung und Kontrollen mit menschlicher Beteiligung. Beim Übergang zur Produktion geht es hauptsächlich darum, alles *rund um* die Reasoning-Schleife aufzubauen.
</details>

**2. Wann würden Sie einen gehosteten Agenten einem clientgehosteten Agenten vorziehen?**

<details>
<summary>Antwort</summary>

Wählen Sie einen gehosteten Agenten, wenn Sie Ihr eigenes Framework und Ihre eigene Reasoning-Schleife beibehalten möchten, während Foundry Container-Hosting, Endpunkt, Skalierung, Identität und Beobachtbarkeit verwaltet. Ihren Code und Ihre Abhängigkeiten warten Sie weiterhin selbst. Wählen Sie einen clientgehosteten Agenten, wenn dieser Code in Ihrem eigenen Anwendungsprozess verbleiben muss; wählen Sie einen Prompt-Agenten, wenn Foundry auch die Orchestrierung übernehmen soll.
</details>

**3. Warum muss ein skalierbarer Agent in seinem eigenen Prozessspeicher zustandslos sein?**

<details>
<summary>Antwort</summary>

Damit jede Instanz jede Anfrage bearbeiten kann — das ermöglicht horizontale Skalierung ohne zustandsbehaftete Sitzungen. Der Konversationszustand pro Benutzer wird in einem Thread-Speicher oder einem Speicherdienst ausgelagert. Würde der Zustand im Prozessspeicher liegen, ginge er bei einem Neustart verloren und die Last ließe sich nicht frei verteilen.
</details>

**4. Welches Problem löst die Modellweiterleitung, und wie hängt sie mit der Evaluierung zusammen?**

<details>
<summary>Antwort</summary>

Bei der Weiterleitung werden einfache Anfragen an ein kleines, günstiges und schnelles Modell gesendet, während das große Modell komplexen Schlussfolgerungen vorbehalten bleibt. So lassen sich sowohl Latenz als auch Kosten steuern. Der Zusammenhang mit der Evaluierung besteht darin, dass die Evaluierung *nachweist*, dass das kleine Modell für eine bestimmte Anfrageklasse gut genug ist — eine Weiterleitung ohne Evaluierung ist bloßes Raten.
</details>

**5. Was ist eine „Evaluierungsschranke“, und an welcher Stelle im Lebenszyklus befindet sie sich?**

<details>
<summary>Antwort</summary>

Eine Evaluierungsschranke führt einen Offline-Testsatz mit einer neuen Agentenversion aus und blockiert die Bereitstellung, sofern die Erfolgsquote keinen Schwellenwert erreicht. Sie befindet sich im Lebenszyklus zwischen „Versionierung“ und „Bereitstellung“ und macht Qualität so zur Voraussetzung für die Freigabe, statt sie erst nach der Auslieferung zu prüfen.
</details>

**6. Warum sollte ein MCP-Server in der Produktion als nicht vertrauenswürdige Grenze behandelt werden?**

<details>
<summary>Antwort</summary>

Weil er eine externe Abhängigkeit ist, die Ihr Agent aufruft. Sie sollten seine Version festlegen, ihn mit einer eingeschränkten Identität ausführen, seine Ausgaben validieren, seine Anfragerate begrenzen und ihm niemals Geheimnisse offenlegen — dieselben Vorsichtsmaßnahmen, die Sie bei jeder Abhängigkeit eines Drittanbieters anwenden. Seine Ausgaben fließen in die Schlussfolgerungen Ihres Agenten ein, daher stellt Vertrauen ohne Validierung ein Sicherheitsrisiko dar.
</details>

**7. Welche einzelne Änderung wirkt sich üblicherweise am stärksten auf die Kosten eines Produktionsagenten aus, und warum?**

<details>
<summary>Antwort</summary>

Die passende Modellgröße — also das kleinste Modell zu verwenden, das Ihre Evaluierungsschranke noch besteht. Die Kosten werden hauptsächlich durch Tokens bestimmt, und ein kleineres Modell, das die Qualitätsanforderungen erfüllt, ist fast immer günstiger als ein größeres. Caching und Weiterleitung senken die Kosten zusätzlich, doch die Wahl des richtigen Basismodells hat den größten unmittelbaren Effekt.
</details>

**8. Welche Rolle spielen Span-Attribute wie `customer.tier` und `routed.model` für die Beobachtbarkeit?**

<details>
<summary>Antwort</summary>

Sie machen rohe Traces zu Antworten auf geschäftliche Fragen. Ohne Attribute sehen Sie nur eine Wand aus Spans; mit ihnen können Sie fragen: „Werden Unternehmenskunden zu oft an das kleine Modell weitergeleitet?“ oder „Welches Modell verarbeitet unsere langsamsten Anfragen?“ Mit Attributen können Sie Telemetriedaten nach den für Ihren Betrieb wichtigen Dimensionen aufschlüsseln.
</details>

## Aufgabe

Machen Sie den Kunden-Supportagenten aus dem Lab für ein konkretes Szenario produktionsreif: **einen Abrechnungs-Supportagenten für ein SaaS-Unternehmen.**

Ihre Abgabe sollte Folgendes enthalten:

1. **Ersetzen Sie die Tools** durch abrechnungsrelevante Tools: `get_subscription_status`, `get_invoice` und `issue_credit` (Gutschriften über 50 $ erfordern eine menschliche Genehmigung).
2. **Fügen Sie drei RAG-Dokumente hinzu**, die die Rückerstattungsrichtlinie, den Abrechnungszyklus und die Kündigungsrichtlinie des Unternehmens abdecken.
3. **Erweitern Sie den Evaluierungssatz** auf mindestens acht Fälle, darunter mindestens zwei, die den Pfad für eine menschliche Genehmigung auslösen *sollten*, und bestätigen Sie, dass Ihre Evaluierungsschranke korrekt besteht oder fehlschlägt.
4. **Fügen Sie einen Kostenbericht hinzu**: Geben Sie nach zehn gemischten Abfragen an den Agenten aus, wie viele an das kleine Modell und wie viele an das große Modell gingen und wie viele aus dem Cache bedient wurden.

Schreiben Sie einen kurzen Absatz (in einer Markdown-Zelle), in dem Sie erklären, welche Regel für die Modellweiterleitung Sie gewählt haben und wie Sie sie anhand realer Daten überprüfen würden. Es gibt keine einzig richtige Antwort — bewertet wird, ob die Produktionsaspekte sinnvoll miteinander verknüpft sind.

## Zusammenfassung

In dieser Lektion haben Sie mit Microsoft Foundry einen Agenten vom Prototyp zur Produktion gebracht:

- Beim Übergang zur Produktion geht es hauptsächlich um das **operative Gerüst** rund um das Modell — Hosting, Identität, Zustand, Fehlerbehandlung, Kosten, Qualität und Vertrauen.
- Sie haben die drei **Bereitstellungsmuster** kennengelernt — clientgehostete Agenten, gehostete Agenten und Agent Workflows — und erfahren, wann sich welches eignet.
- Sie haben den **Agentenlebenszyklus** durchlaufen, in dem die Offline-**Evaluierung als Freigabeschranke dient** und die Online-Beobachtbarkeit Fehler in den Testsatz zurückführt.
- Sie haben **Skalierungsstrategien** angewendet — zustandsloses Design, Modellweiterleitung, Caching und begrenzte Parallelität — und sie mit der **Kostenoptimierung** verknüpft.
- Sie haben **Kontrollen für Unternehmen** integriert: RBAC, Genehmigung durch Menschen und eine produktionssichere MCP-Integration.
- Sie haben einen **produktionsreifen Kunden-Supportagenten** erstellt, der all diese Aspekte in ausführbarem Code zusammenführt.

In der nächsten Lektion gehen Sie den entgegengesetzten Weg: Statt Agenten in der Cloud zu skalieren, bringen Sie sie *herunter* auf den Rechner eines einzelnen Entwicklers und führen sie vollständig lokal aus.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation zu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Übersicht über den Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub-Aktion AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Vorherige Lektion

[Agenten zur Computernutzung erstellen (CUA)](../15-browser-use/README.md)

## Nächste Lektion

[Lokale KI-Agenten erstellen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->