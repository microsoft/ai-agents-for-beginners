# Bereitstellung skalierbarer Agents mit Microsoft Foundry

![Skalierbare Agents bereitstellen](../../../translated_images/de/lesson-16-thumbnail.d78cace536bc5d50.webp)

Bis hierher im Kurs hast du Agents entwickelt, die auf deinem Laptop in einem Notebook laufen und gesteuert werden von `az login` und einer Handvoll Umgebungsvariablen. Genau so lernt man am besten. So betreibt man jedoch keinen Agent, auf den sich Tausende von Kunden um 3 Uhr morgens verlassen.

In dieser Lektion geht es um die Lücke zwischen „Bei mir funktioniert es“ und „Es funktioniert zuverlässig und kostengünstig in der Produktion“. Wir schließen diese Lücke mit **Microsoft Foundry** und dem **Microsoft Foundry Agent Service**, und entwickeln dazu einen echten Kundenservice-Agent mit Tools, Retrieval, Memory, Evaluation und Monitoring.

## Einführung

In dieser Lektion geht es um:

- den Unterschied zwischen einem **Prototyp-Agent** und einem **bereitgestellten Agent**, und darum, warum es beim Übergang vor allem um alles geht, was *das Modell* umgibt.
- **Bereitstellungsmuster** für Agents: clientgehostet, servicegehostet (Hosted Agents), und workfloworchestriert.
- den **Lebenszyklus eines Agents** in Microsoft Foundry – erstellen, versionieren, bereitstellen, evaluieren, beobachten und außer Betrieb nehmen.
- **Skalierungsstrategien**: Modellrouting, Caching, Nebenläufigkeit und zustandsloses Design.
- **Beobachtbarkeit** mit OpenTelemetry und Foundry-Tracing.
- **Kostenoptimierung** durch Modellauswahl, Routing und Evaluationsschranken.
- **Überlegungen für Unternehmen**: Governance, menschliche Freigabe und der sichere Betrieb von MCP-Servern in der Produktion.

## Lernziele

Nach Abschluss dieser Lektion weißt du, wie du:

- das passende Bereitstellungsmuster für eine bestimmte Agent-Workload auswählst.
- einen Agent im Microsoft Foundry Agent Service bereitstellst, sodass er versioniert, verwaltet und beobachtbar ist.
- einen Agent für Tracing instrumentierst und eine Evaluationspipeline einrichtest, die vor jeder Veröffentlichung ausgeführt wird.
- Modellrouting und Caching einsetzt, um Latenz und Kosten auch bei hoher Skalierung unter Kontrolle zu halten.
- für Aktionen mit hohem Risiko eine menschliche Freigabeschranke einrichtest und einen MCP-Server auf produktionssichere Weise integrierst.

## Voraussetzungen

Diese Lektion setzt voraus, dass du die vorherigen Lektionen abgeschlossen hast und dich mit Folgendem auskennst:

- Agents mit dem [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).
- [Toolverwendung](../04-tool-use/README.md) (Lektion 4) und [agentischem RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agent-Memory](../13-agent-memory/README.md) (Lektion 13) und [agentischen Protokollen / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Beobachtbarkeit und Evaluation](../10-ai-agents-production/README.md) (Lektion 10) – diese Lektion baut direkt darauf auf.

Außerdem benötigst du:

- ein **Azure-Abonnement** und ein **Microsoft Foundry-Projekt** mit mindestens einem bereitgestellten Chatmodell.
- Die **Azure CLI** mit Anmeldung beim Verzeichnis des Projekts und der Rolle **Foundry User** für das Projekt. Folge den [Einrichtungs- und Anmeldeprüfungen des Kurses](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ und die Pakete aus dem Repository [`requirements.txt`](../../../requirements.txt).

Für das gesamte Notebook reichen eine Bereitstellung und die In-Memory-Richtliniendaten. Um zwei Routing-Stufen auszuprobieren, setze `AZURE_AI_SMALL_MODEL` und `AZURE_AI_LARGE_MODEL` auf tatsächliche Bereitstellungsnamen im selben Projekt. Für die optionale Verwendung von Azure AI Search gib sowohl `AZURE_SEARCH_SERVICE_ENDPOINT` als auch einen schreibgeschützten Abfrageschlüssel in `AZURE_SEARCH_API_KEY`an. Der vorhandene Index (`contoso-policies`oder `AZURE_SEARCH_INDEX_NAME`) muss durchsuchbaren Richtlinientext enthalten und diesen in einem abrufbaren `content` Feld zurückgeben. Das Notebook fragt den Index ab; es erstellt oder befüllt ihn nicht.

## Vom Prototyp zur Produktion: Was ändert sich wirklich?

Ein Prototyp-Agent und ein Produktions-Agent haben denselben Kernablauf – überlegen, Tools aufrufen, antworten. Was sich ändert, ist alles, was diesen Ablauf umgibt. Das Modell macht vielleicht 20 % eines Produktions-Agents aus; die übrigen 80 % sind das operative Gerüst.

| Aspekt | Prototyp | Produktion |
| --- | --- | --- |
| **Hosting** | Läuft in deinem Notebook | Läuft als gehosteter Dienst, versioniert und schrittweise ausgerollt |
| **Identität** | Dein `az login` Token | Verwaltete Identität mit eingeschränktem RBAC |
| **Zustand** | Im Arbeitsspeicher, beim Neustart verloren | Extern gespeichert (Thread-Speicher, Memory-Dienst) |
| **Fehler** | Du siehst den Traceback | Wiederholungsversuche, Fallbacks, Dead Letter, Benachrichtigungen |
| **Kosten** | „Das kostet nur ein paar Cent“ | Pro Anfrage erfasst, geroutet, zwischengespeichert und budgetiert |
| **Qualität** | Du prüfst die Ausgabe mit bloßem Auge | Vor jeder Veröffentlichung automatisch evaluiert |
| **Vertrauen** | Du genehmigst jede Aktion | Richtlinie und Mensch-in-der-Schleife bei riskanten Aktionen |

Behalte diese Tabelle im Hinterkopf. Jeder Abschnitt unten bezieht sich auf eine dieser Zeilen.

## Bereitstellungsmuster für Agents

Es gibt drei Muster, die du oft kombiniert einsetzen wirst.

Bevor du eine Laufzeitumgebung für die Produktion auswählst, vergleiche [die Microsoft-Agent-Typen auf einen Blick in Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Wähle einen Foundry-Prompt-Agent, wenn Modell, Anweisungen und Tools ausreichen, oder einen gehosteten Agent, wenn du dein eigenes Framework, einen eigenen Zustand, Middleware oder eine Multi-Agent-Orchestrierung benötigst. Ein Prompt-Agent mit dem Microsoft-Copilot-Harness in der (Vorschau) ergänzt verwaltete mehrstufige Datei-, Tool- und Skill-Aufgaben. Microsoft empfiehlt diese Vorschau jedoch nicht für Produktions-Workloads. Das Harness ist eine Laufzeitoption für einen Prompt-Agent und kein separater Agent-Typ.

### 1. Clientgehostete Agents

Das Agent-Objekt befindet sich innerhalb *deines* Anwendungsprozesses. Dein Code ruft den Modellanbieter direkt auf; der Denkablauf wird in deinem Dienst ausgeführt. So waren alle vorherigen Lektionen aufgebaut.

- **Verwende dieses Muster, wenn** du die volle Kontrolle über den Ablauf oder benutzerdefinierte Middleware benötigst oder den Agent in ein vorhandenes Backend einbettest.
- **Kompromiss**: Du bist selbst für Skalierung, Zustand und Ausfallsicherheit verantwortlich.

### 2. Hosted Agents (Foundry Agent Service)

Packe deinen eigenen Agent-Code und dein Framework in einen Container. Dein Code steuert den Denkablauf und die Orchestrierung; Foundry führt den Container aus und stellt Endpunkt, Identität, Skalierung und Beobachtbarkeit bereit. Das unterscheidet sich von einem Prompt-Agent, bei dem Foundry auch die Orchestrierung übernimmt.

- **Verwende dieses Muster, wenn** du dein eigenes Framework, deinen eigenen Zustand, Middleware oder eine Multi-Agent-Orchestrierung mit von Foundry verwaltetem Hosting benötigst.
- **Kompromiss**: Du musst deine Agent-Logik und Abhängigkeiten weiterhin warten, auch wenn Foundry das Hosting verwaltet.

### 3. Agent-Workflows

Mehrere Agents (und Tools) werden zu einem Graphen mit explizitem Kontrollfluss verbunden – mit sequenziellen Schritten, Verzweigungen, Knoten für menschliche Freigaben und dauerhaften Prüfpunkten, an denen angehalten und fortgesetzt werden kann. Das ist die **Workflows** Funktion des Microsoft Agent Framework im Maßstab der Bereitstellung.

- **Verwende dieses Muster, wenn** eine einzelne Aufgabe mehrere spezialisierte Agents umfasst oder einen Freigabeschritt zwischendurch erfordert.
- **Kompromiss**: Mehr bewegliche Teile; erfordert Beobachtbarkeit auf Orchestrierungsebene.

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

## Der Agent-Lebenszyklus in Microsoft Foundry

Einen Agent bereitzustellen ist keine einmalige `push`. Es ist ein Kreislauf, der einem Software-Release-Zyklus sehr ähnelt, denn genau das ist er.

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

Der Kerngedanke aus [Lektion 10](../10-ai-agents-production/README.md): **Die Offline-Evaluation ist eine Schranke, kein nachträglicher Gedanke..** Eine neue Agent-Version wird nur veröffentlicht, wenn sie deine Evaluationsschwellenwerte erfüllt. Die Online-Beobachtbarkeit speist anschließend Fehler aus der Praxis in deinen Offline-Testsatz zurück. Das ist der gesamte Kreislauf.

## Skalierungsstrategien

Die Skalierung eines Agents unterscheidet sich von der Skalierung einer zustandslosen Web-API, weil jede Anfrage mehrere kostspielige Modell- und Tool-Aufrufe auslösen kann. Vier Techniken bewältigen den Großteil der Last.

**Zustandslose Anfrageverarbeitung.** Speichere keinen benutzerspezifischen Zustand im Arbeitsspeicher deines Prozesses. Speichere Konversations-Threads im Foundry-Thread-Speicher oder einem Memory-Dienst, damit jede Instanz jede Anfrage bearbeiten kann. So kannst du horizontal skalieren – füge Instanzen hinzu, ohne sitzungsgebundene Zuordnung.

**Modellrouting.** Nicht jede Anfrage erfordert dein leistungsfähigstes (und teuerstes) Modell. Leite einfache Anfragen – etwa Absichtsklassifizierung und kurze Faktenantworten – an ein kleines, schnelles Modell weiter und reserviere das große Modell für echtes Schlussfolgern. Foundrys **Model Router** kann das für dich übernehmen; alternativ kannst du selbst einen einfachen Klassifikator implementieren. Die Do-it-yourself-Version entwickelst du im Lab.

**Antwort-Caching.** Viele Supportanfragen sind nahezu identisch („Wie setze ich mein Passwort zurück?“). Zwischenspeichere Antworten auf häufige Fragen und gib sie aus, ohne überhaupt das Modell aufzurufen. Selbst eine mäßige Cache-Trefferquote senkt Kosten und Latenz spürbar.

**Nebenläufigkeit und Überlastschutz.** Modellanbieter haben Ratenlimits. Begrenze die Nebenläufigkeit, verwende Wiederholungsversuche mit exponentiellem Backoff und gehe bei Fehlern kontrolliert vor (Eine Antwort wie „Wir kümmern uns darum“ aus der Warteschlange ist besser als ein HTTP-500-Fehler.).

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

Was du nicht sehen kannst, kannst du nicht betreiben. Wie in Lektion 10 behandelt, erzeugt das Microsoft Agent Framework nativ **OpenTelemetry** Traces – jeder Modellaufruf, jede Tool-Ausführung und jeder Orchestrierungsschritt wird zu einem Span. In der Produktion exportierst du diese Spans zu Microsoft Foundry (oder einem beliebigen OTel-kompatiblen Backend) damit du Folgendes tun kannst:

- Eine einzelne Kundenbeschwerde über jeden Modell- und Tool-Aufruf hinweg lückenlos verfolgen.
- Die p50- und/p95-Latenz sowie die Kosten pro Anfrage im Zeitverlauf beobachten.
- Bei Spitzen der Fehlerrate und Kostenanomalien alarmieren, bevor deine Benutzer (oder dein Finanzteam) sie bemerken.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attribute wie `customer.tier` und `routed.model` machen aus einer Wand voller Traces Fragen, die sich beantworten lassen („Werden Unternehmenskunden zu oft an das kleine Modell weitergeleitet?“).

## Kostenoptimierung

Bei Produktions-Agents werden die Kosten vor allem durch Tokens bestimmt. Drei Stellschrauben, nach Wirkungsgrad geordnet:

1. **Das Modell passend dimensionieren.** Ein kleines Modell, das deine Evaluationsschranke besteht, ist fast immer günstiger als ein großes, das sie ebenfalls besteht. Nutze Evaluation, um *nachzuweisen,* dass das kleine Modell gut genug ist, statt aus Vorsicht standardmäßig das größte Modell zu verwenden.
2. **Nach Komplexität routen.** Wie oben beschrieben: Zahle die Preise für große Modelle nur bei Anfragen, die Schlussfolgerungen auf diesem Niveau erfordern.
3. **Konsequent cachen.** Der günstigste Modellaufruf ist der, den du gar nicht erst tätigst.

Evaluationsschranken und Kostenkontrolle sind dieselbe Disziplin aus zwei Blickwinkeln: Evaluation legt die *Qualitätsuntergrenze*, fest, während Routing und Caching dich so nah wie möglich an den *Kosten* dieser Untergrenze halten.

## Überlegungen zur Bereitstellung in Unternehmen

**Governance.** Hosted Agents übernehmen Foundrys RBAC, Inhaltssicherheit und Auditprotokollierung. Weise jedem Agent eine verwaltete Identität mit den geringstmöglichen Berechtigungen zu – schreibgeschützter Zugriff auf die Wissensdatenbank, begrenzter Zugriff auf die Ticketing-API, sonst nichts.

**Mensch-in-der-Schleife.** Manche Aktionen sind zu folgenreich, um sie vollständig zu automatisieren – eine Rückerstattung ausstellen, ein Konto löschen, an ein Rechtsteam eskalieren. Das Microsoft Agent Framework unterstützt **freigabepflichtige** Tools: Der Agent schlägt die Aktion vor, die Ausführung wird angehalten, ein Mensch genehmigt oder lehnt sie ab und der Workflow wird fortgesetzt. Das Grundprinzip hast du in [Lektion 6](../06-building-trustworthy-agents/README.md)gesehen; hier setzt du es ein.

**MCP in der Produktion.** [MCP](../11-agentic-protocols/README.md) ermöglicht deinem Agent, externe Tools über eine Standardschnittstelle zu verwenden. Behandle in der Produktion jeden MCP-Server als nicht vertrauenswürdige Grenze: Fixiere die Serverversion, führe ihn mit einer eingeschränkten Identität aus, überprüfe seine Ausgaben und gib niemals Geheimnisse preis. Ein MCP-Server ist eine Abhängigkeit, und Abhängigkeiten müssen aktualisiert, geprüft und mit Ratenlimits versehen werden.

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

Diese drei Diagramme – Entwicklung, Bereitstellung und Laufzeit – zeigen denselben Agent in drei Phasen seines Lebens. Das folgende Lab führt dich durch seine Entwicklung.

## Praktisches Lab: Ein produktionsreifer Kundenservice-Agent

Öffne [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) und arbeite es von Anfang bis Ende durch. Du stellst einen **Contoso-Kundenservice-Agent** zusammen, bei dem alle Aspekte des Produktionsbetriebs integriert sind:

1. **Tool-Aufrufe** – Bestellstatus abfragen und Supporttickets erstellen.
2. **RAG** – Richtlinienfragen anhand einer Wissensdatenbank beantworten (Azure AI Search, mit einem In-Memory-Fallback, damit das Notebook auch ohne Search-Ressource läuft).
3. **Memory** – den Kunden über mehrere Gesprächsrunden hinweg im Gedächtnis behalten.
4. **Modellrouting** – ein Komplexitätsklassifikator leitet jede Anfrage an ein kleines oder großes Modell weiter.
5. **Antwort-Caching** – wiederholte Fragen werden aus dem Cache beantwortet.
6. **Menschliche Freigabe** – Rückerstattungen oberhalb eines Schwellenwerts werden bis zur menschlichen Freigabe angehalten.
7. **Evaluationspipeline** – ein kleiner Offline-Testsatz bewertet den Agent und dient als Freigabeschranke.
8. **Beobachtbarkeit** – OpenTelemetry-Tracing für jede Anfrage.

### Durchgang

Das Notebook ist so aufgebaut, dass jeder Produktionsaspekt in einem eigenständigen, ausführbaren Abschnitt behandelt wird. Das Herzstück ist der Anfrage-Handler, der Routing und Caching kombiniert:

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

Die Evaluationsschranke, die eine Veröffentlichung absichert, sieht so aus:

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

Lies jede Zeile – das Notebook hält die Grundbausteine bewusst klein, damit nichts hinter einem Framework-Aufruf verborgen bleibt.

## Einen bereitgestellten Agent mit Smoke-Tests validieren

Die obige Evaluationsschranke wird *offline* für dein Agent-Objekt ausgeführt. Sobald der Agent als Hosted Agent bereitgestellt ist, benötigst du noch eine weitere, sogar günstigere Prüfung: **Antwortet der bereitgestellte Endpunkt tatsächlich??**

Eine erfolgreiche Bereitstellung beweist lediglich, dass die Steuerungsebene die Definition akzeptiert hat – sie beweist nicht, dass der Agent reagiert. Eine fehlende Abhängigkeit, ein fehlerhaftes Modellrouting oder eine abgelaufene Verbindung kann zu einer erfolgreichen Bereitstellung führen, die nichts zurückgibt. Ein **Smoke-Test** deckt das in Sekundenschnelle bei jeder Bereitstellung auf, ohne die Kosten einer vollständigen Evaluierung.

Dieses Repository enthält eine sofort einsatzbereite Smoke-Test-Pipeline auf Basis der [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) enthält Prompts und Assertionen für den Contoso-Support-Agenten (fundierte Antworten zu Richtlinien, eine Bestellabfrage, Themenfokus und Kontinuität über mehrere Nachrichten hinweg). Kataloge für die Agents anderer Lektionen befinden sich daneben – siehe [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) meldet sich mit Azure OIDC an und sendet jeden Prompt per POST an den Responses-Endpunkt des Agents. Der Job schlägt fehl, sobald eine Assertion nicht erfüllt wird.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Führen Sie ihn auf der Registerkarte **Aktionen** aus, sobald Ihr Agent bereitgestellt ist, und geben Sie den Foundry-Projektendpunkt sowie den Agent-Namen an. Die föderierte Identität ruft den Endpunkt auf, ohne den Agent zu ändern: Weisen Sie ihr die Rolle **Foundry Agent Consumer** für den Agenten oder für das Projekt zu, um mehrere Agents zu testen. Stellen Sie sich die Ebenen als Pyramide vor: Smoke-Tests (ist der Endpunkt erreichbar und reagiert er?) laufen bei jeder Bereitstellung, die Offline-Evaluierung (ist die Qualität gut genug für die Veröffentlichung?) wird vor der Freigabe ausgeführt und die Online-Evaluierung (wie schlägt sich der Agent im laufenden Betrieb?) läuft kontinuierlich.

## Wissensüberprüfung

Überprüfen Sie Ihr Verständnis, bevor Sie mit der Aufgabe beginnen.

**1. Wie viel von einem Produktiv-Agenten entfällt ungefähr auf „das Modell“, und woraus besteht der Rest?**

<details>
<summary>Antwort</summary>

Das Modell macht nur einen kleinen Teil des Systems aus – häufig wird ein Anteil von etwa 20 % genannt. Der Rest ist das operative Gerüst: Hosting und Versionierung, Identität und RBAC, ausgelagerter Zustand, Fehlerbehandlung, Kostenüberwachung, Evaluierung und Kontrollen mit menschlicher Beteiligung. Der Übergang in die Produktion besteht größtenteils darin, alles *um* die Reasoning-Schleife herum aufzubauen.
</details>

**2. Wann würden Sie einen gehosteten Agent einem clientgehosteten Agenten vorziehen?**

<details>
<summary>Antwort</summary>

Wählen Sie einen gehosteten Agenten, wenn Sie Ihr eigenes Framework und Ihre eigene Reasoning-Schleife beibehalten möchten, während Foundry Container-Hosting, Endpunkt, Skalierung, Identität und Beobachtbarkeit verwaltet. Ihren Code und dessen Abhängigkeiten müssen Sie weiterhin selbst pflegen. Wählen Sie einen clientgehosteten Agenten, wenn dieser Code im Prozess Ihrer eigenen Anwendung bleiben muss; wählen Sie einen Prompt-Agenten, wenn Foundry auch die Orchestrierung übernehmen soll.
</details>

**3. Warum muss ein skalierbarer Agent in seinem eigenen Prozessspeicher zustandslos sein?**

<details>
<summary>Antwort</summary>

Damit jede Instanz jede Anfrage bearbeiten kann – das ermöglicht horizontale Skalierung ohne Sticky Sessions. Der Konversationszustand pro Benutzer wird in einem Thread-Speicher oder einem Memory-Dienst ausgelagert. Würde der Zustand im Prozessspeicher liegen, ginge er bei einem Neustart verloren und die Last ließe sich nicht frei verteilen.
</details>

**4. Welches Problem löst Modellrouting, und wie hängt es mit der Evaluierung zusammen?**

<details>
<summary>Antwort</summary>

Beim Routing werden einfache Anfragen an ein kleines, günstiges und schnelles Modell gesendet; das große Modell bleibt anspruchsvollem Reasoning vorbehalten. So werden sowohl Latenz als auch Kosten kontrolliert. Der Zusammenhang mit der Evaluierung besteht darin, dass die Evaluierung *beweist, dass* das kleine Modell für eine bestimmte Anfrageklasse gut genug ist – Routing ohne Evaluierung ist bloßes Raten.
</details>

**5. Was ist ein „Evaluierungs-Gate“, und wo ist es im Lebenszyklus angesiedelt?**

<details>
<summary>Antwort</summary>

Ein Evaluierungs-Gate führt eine Offline-Testsuite mit einer neuen Agent-Version aus und blockiert die Bereitstellung, wenn die Erfolgsquote einen Schwellenwert nicht erreicht. Im Lebenszyklus liegt es zwischen „Versionierung“ und „Bereitstellung“ und macht Qualität zur Voraussetzung für die Veröffentlichung, anstatt sie erst danach zu überprüfen.
</details>

**6. Warum sollte ein MCP-Server in der Produktion als nicht vertrauenswürdige Grenze behandelt werden?**

<details>
<summary>Antwort</summary>

Weil er eine externe Abhängigkeit ist, die Ihr Agent aufruft. Sie sollten seine Version festschreiben, ihn mit einer eingeschränkten Identität ausführen, seine Ausgaben validieren, seine Rate begrenzen und ihm niemals Geheimnisse offenlegen – genauso sorgfältig wie bei jeder Drittanbieterabhängigkeit. Seine Ausgaben fließen in das Reasoning Ihres Agents ein; ungeprüftes Vertrauen ist daher ein Sicherheitsrisiko.
</details>

**7. Welche einzelne Änderung hat üblicherweise den größten Einfluss auf die Kosten eines Produktiv-Agents, und warum?**

<details>
<summary>Antwort</summary>

Das Modell passend dimensionieren – also das kleinste Modell verwenden, das Ihr Evaluierungs-Gate noch besteht. Die Kosten werden vor allem durch Tokens bestimmt, und ein kleineres Modell, das die Qualitätsanforderungen erfüllt, ist fast immer günstiger als ein größeres. Caching und Routing senken die Kosten zusätzlich, aber die Wahl des passenden Basismodells hat den größten unmittelbaren Effekt.
</details>

**8. Welche Rolle spielen Span-Attribute wie `customer.tier` und `routed.model` bei der Beobachtbarkeit?**

<details>
<summary>Antwort</summary>

Sie machen aus rohen Traces konkrete, beantwortbare Geschäftsfragen. Ohne Attribute sehen Sie eine Wand aus Spans; mit ihnen können Sie fragen: „Werden Unternehmenskunden zu oft an das kleine Modell weitergeleitet?“ oder „Welches Modell bearbeitet unsere langsamsten Anfragen?“ Mithilfe von Attributen können Sie Telemetriedaten nach den für Ihren Betrieb relevanten Dimensionen aufschlüsseln.
</details>

## Aufgabe

Nehmen Sie den Support-Agenten aus dem Lab und härten Sie ihn für ein konkretes Szenario ab: **einen SaaS-Support-Agenten für Abonnementabrechnungen.**

Ihre Abgabe sollte Folgendes umfassen:

1. **Ersetzen Sie die Tools** durch abrechnungsrelevante Tools: `get_subscription_status`, `get_invoice`und `issue_credit` ((Gutschriften über $50 erfordern eine menschliche Genehmigung).).
2. **Fügen Sie drei RAG-Dokumente hinzu** zu den Rückerstattungsrichtlinien, dem Abrechnungszeitraum und den Kündigungsbedingungen des Unternehmens.
3. **Erweitern Sie die Evaluierungssuite** auf mindestens acht Fälle, darunter mindestens zwei, die *den* Pfad für menschliche Genehmigung auslösen sollten, und bestätigen Sie, dass Ihr Evaluierungs-Gate wie vorgesehen besteht oder fehlschlägt.
4. **Fügen Sie einen Kostenbericht hinzu**: Geben Sie nach zehn gemischten Anfragen an den Agenten aus, wie viele an das kleine Modell und wie viele an das große Modell gingen und wie viele aus dem Cache bedient wurden.

Schreiben Sie einen kurzen Absatz (in einer Markdown-Zelle) und erklären Sie darin, welche Modellrouting-Regel Sie gewählt haben und wie Sie sie mit echtem Datenverkehr validieren würden. Es gibt keine einzig richtige Antwort – bewertet wird, ob die Aspekte des Produktivbetriebs schlüssig miteinander verknüpft sind.

## Zusammenfassung

In dieser Lektion haben Sie einen Agenten mit Microsoft Foundry vom Prototyp in die Produktion überführt:

- Der Schritt in die Produktion dreht sich größtenteils um das **operative Gerüst** rund um das Modell – Hosting, Identität, Zustand, Fehlerbehandlung, Kosten, Qualität und Vertrauen.
- Sie haben die drei **Bereitstellungsmuster** kennengelernt – clientgehostete Agents, gehostete Agents und Agent Workflows – und erfahren, wann welches Muster geeignet ist.
- Sie haben den **Lebenszyklus eines Agents**, durchlaufen, in dem die Offline- **Evaluierung als Freigabe-Gate dient** und die Online-Beobachtbarkeit Fehler in die Testsuite zurückführt.
- Sie haben **Skalierungsstrategien** angewendet – zustandsloses Design, Modellrouting, Caching und begrenzte Nebenläufigkeit – und sie mit der **Kostenoptimierung**.
- verknüpft. **Sie haben**: Unternehmenskontrollen
- integriert: RBAC, Genehmigungen mit menschlicher Beteiligung und eine sichere MCP-Integration für den Produktivbetrieb. **Sie haben einen** produktionsreifen Kundensupport-Agenten

entwickelt, der all diese Aspekte in ausführbarem Code zusammenführt. In der nächsten Lektion geht die Reise in die entgegengesetzte Richtung: Statt Agents in der Cloud zu skalieren, holen Sie sie *zurück* auf einen einzelnen Entwicklerrechner und führen sie vollständig lokal aus.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry-Dokumentation</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Übersicht über den Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Bereit für die Veröffentlichung?

Sie haben das operative Gerüst eines Produktiv-Agents kennengelernt: Bereitstellungsmuster, Evaluierungs-Gates, Beobachtbarkeit, Kostenkontrollen und Sicherheitsvorkehrungen für Unternehmen. Die Lektionen 17 und 18 setzen den Kurs mit lokalen Agents und Agentensicherheit fort. Wenn Sie stattdessen eine eigenständige, durchgängige Reise in die Produktion unternehmen möchten, bei der diese Praktiken an einem Agenten zusammengeführt werden, sehen Sie sich Folgendes an:

**[KI-Agents von Grund auf bis zur Produktion entwickeln](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** ist als Schritt-für-Schritt-Kurs mit einem einzigen Beispiel konzipiert: einem **Agenten für das Entwickler-Onboarding**. Er führt diesen Agenten durch den gesamten Lebenszyklus:

- **Entwurf**, und anschließende **Entwicklung** mit dem Microsoft Agent Framework.
- **Evaluierung** in Microsoft Foundry nach demselben Prinzip eines Freigabe-Gates wie in dieser Lektion.
- **Bereitstellung** als gehosteter Agent und Vorbereitung auf den Produktivbetrieb: Governance, Memory, eine Toolbox über MCP und A2A.

Der Kurs verknüpft die hier behandelten Aspekte des Produktivbetriebs anhand des gesamten Lebenszyklus eines Agents.

## Vorherige Lektion

[Agents für die Computersteuerung entwickeln (CUA)](../15-browser-use/README.md)

## Nächste Lektion

[Lokale KI-Agents erstellen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->