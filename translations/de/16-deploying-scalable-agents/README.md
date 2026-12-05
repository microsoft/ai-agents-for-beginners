# Bereitstellung skalierbarer Agenten mit Microsoft Foundry

![Bereitstellung skalierbarer Agenten](../../../translated_images/de/lesson-16-thumbnail.d78cace536bc5d50.webp)

Bis zu diesem Punkt im Kurs haben Sie Agenten gebaut, die auf Ihrem Laptop laufen, innerhalb eines Notebooks, gesteuert von `az login` und einigen Umgebungsvariablen. Das ist genau der richtige Weg zu lernen. Es ist nicht der richtige Weg, einen Agenten zu betreiben, auf den Tausende von Kunden um 3 Uhr morgens angewiesen sind.

Diese Lektion behandelt die Lücke zwischen „es funktioniert auf meinem Rechner“ und „es funktioniert zuverlässig und erschwinglich produktiv“. Diese Lücke schließen wir mit **Microsoft Foundry** und dem **Microsoft Foundry Agent Service**, indem wir einen echten Kundensupport-Agenten mit Werkzeugen, Informationsabruf, Gedächtnis, Bewertung und Überwachung bauen.

## Einführung

Diese Lektion umfasst:

- Der Unterschied zwischen einem **Prototyp-Agenten** und einem **bereitgestellten Agenten** und warum der Übergang hauptsächlich alles *um* das Modell herum betrifft.
- **Bereitstellungsmuster** für Agenten: client-gehostet, service-gehostet (Hosted Agents) und workflow-orchestriert.
- Der **Agentenlebenszyklus** in Microsoft Foundry — erstellen, versionieren, bereitstellen, bewerten, beobachten, ausmustern.
- **Skalierungsstrategien**: Modellrouting, Caching, Parallelität und zustandsloses Design.
- **Beobachtbarkeit** mit OpenTelemetry und Foundry-Tracing.
- **Kostenoptimierung** durch Modellauswahl, Routing und Bewertungs-Gates.
- **Unternehmensüberlegungen**: Governance, menschliche Genehmigung und den sicheren Betrieb von MCP-Servern in Produktion.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- Das richtige Bereitstellungsmuster für eine gegebene Agentenlast auswählen.
- Einen Agenten beim Microsoft Foundry Agent Service bereitstellen, sodass er versioniert, geregelt und beobachtbar ist.
- Einen Agenten für das Tracing instrumentieren und eine Bewertungspipeline einrichten, die vor jeder Veröffentlichung ausgeführt wird.
- Modellrouting und Caching anwenden, um Latenz und Kosten bei Skalierung im Griff zu behalten.
- Ein menschliches Genehmigungsgate für risikoreiche Aktionen hinzufügen und einen MCP-Server auf produktionssichere Weise integrieren.

## Voraussetzungen

Diese Lektion setzt voraus, dass Sie die vorherigen Lektionen abgeschlossen haben und sicher sind in:

- Bau von Agenten mit dem [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).
- [Werkzeugbenutzung](../04-tool-use/README.md) (Lektion 4) und [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agentengedächtnis](../13-agent-memory/README.md) (Lektion 13) und [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Beobachtbarkeit und Bewertung](../10-ai-agents-production/README.md) (Lektion 10) — diese Lektion baut direkt darauf auf.

Sie benötigen außerdem:

- Ein **Azure-Abonnement** und ein **Microsoft Foundry-Projekt** mit mindestens einem bereitgestellten Chat-Modell.
- Die **Azure CLI** authentifiziert (`az login`).
- Python 3.12+ und die Pakete im Repository [`requirements.txt`](../../../requirements.txt).

## Vom Prototyp zur Produktion: Was sich tatsächlich ändert

Ein Prototyp-Agent und ein Produktionsagent teilen dieselbe Kernschleife — begründen, Werkzeuge aufrufen, antworten. Was sich ändert, ist alles um diese Schleife herum. Das Modell macht vielleicht 20 % eines Produktionsagenten aus; die anderen 80 % sind das Betriebsskelett.

| Anliegen | Prototyp | Produktion |
| --- | --- | --- |
| **Hosting** | Läuft in Ihrem Notebook | Läuft als gehosteter Dienst, versioniert und ausgerollt |
| **Identität** | Ihr `az login` Token | Verwaltete Identität mit scoped RBAC |
| **Zustand** | Im Speicher, bei Neustart verloren | Externalisiert (Thread-Speicher, Gedächtnis-Service) |
| **Fehler** | Sie sehen den Traceback | Wiederholungen, Fallbacks, Dead-Letter, Alarme |
| **Kosten** | „Es sind ein paar Cent“ | Pro Anfrage erfasst, geroutet, gecacht, budgetiert |
| **Qualität** | Sie prüfen die Ausgabe | Automatisch bewertet vor jeder Veröffentlichung |
| **Vertrauen** | Sie genehmigen jede Aktion | Richtlinien + Mensch in der Schleife für risikoreiche Aktionen |

Behalten Sie diese Tabelle im Kopf. Jeder nachfolgende Abschnitt passt zu einer dieser Zeilen.

## Agenten-Bereitstellungsmuster

Es gibt drei Muster, die Sie verwenden, oft in Kombination.

Bevor Sie eine Produktionslaufzeit auswählen, vergleichen Sie [Microsoft-Agententypen im Überblick in Lektion 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Wählen Sie einen Foundry Prompt Agent, wenn Modell, Anweisungen und Werkzeuge ausreichen, oder einen gehosteten Agenten, wenn Sie Ihr eigenes Framework, Zustand, Middleware oder Multi-Agent-Orchestrierung benötigen. Ein Prompt Agent mit dem Microsoft Copilot Harness (Preview) fügt verwaltete mehrstufige Datei-, Werkzeug- und Skill-Arbeit hinzu, aber Microsoft empfiehlt diese Vorschau nicht für Produktions-Workloads. Das Harness ist eine Laufzeitwahl für einen Prompt Agent, kein eigener Agententyp.

### 1. Client-gehostete Agenten

Das Agentenobjekt lebt im Prozess *Ihrer* Anwendung. Ihr Code ruft den Modellanbieter direkt auf; die Begründungsschleife läuft in Ihrem Dienst. Das ist das, was jede vorherige Lektion getan hat.

- **Verwenden Sie es, wenn** Sie volle Kontrolle über die Schleife benötigen, benutzerdefinierte Middleware oder den Agenten in ein bestehendes Backend einbetten.
- **Nachteil**: Sie sind selbst für Skalierung, Zustand und Resilienz verantwortlich.

### 2. Gehostete Agenten (Foundry Agent Service)

Verpacken Sie Ihren eigenen Agentencode und Ihr Framework in einem Container. Ihr Code besitzt die Begründungsschleife und Orchestrierung; Foundry betreibt den Container und stellt Endpunkt, Identität, Skalierung und Beobachtbarkeit bereit. Das unterscheidet sich von einem Prompt Agent, bei dem Foundry auch die Orchestrierung übernimmt.

- **Verwenden Sie es, wenn** Sie Ihr eigenes Framework, Zustand, Middleware oder Multi-Agent-Orchestrierung mit Foundry-geführtem Hosting benötigen.
- **Nachteil**: Sie pflegen weiterhin Ihre Agentenlogik und Abhängigkeiten, obwohl Foundry das Hosting verwaltet.

### 3. Agenten-Workflows

Mehrere Agenten (und Werkzeuge) werden zu einem Graphen mit explizitem Kontrollfluss zusammengesetzt — sequenzielle Schritte, Verzweigungen, menschliche Genehmigungsknoten und beständige Kontrollpunkte, die anhalten und wiederaufgenommen werden können. Dies ist die Microsoft Agent Framework **Workflows**-Funktion auf Bereitstellungsebene angewandt.

- **Verwenden Sie es, wenn** eine einzelne Aufgabe mehrere spezialisierte Agenten umfasst oder einen Genehmigungsschritt in der Mitte erfordert.
- **Nachteil**: mehr bewegliche Teile; benötigt Beobachtbarkeit auf Orchestrierungsebene.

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

## Der Agentenlebenszyklus auf Microsoft Foundry

Einen Agenten bereitzustellen ist kein einmaliger `push`. Es ist eine Schleife, die stark einem Software-Release-Zyklus ähnelt, weil sie genau das ist.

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

Die Kernidee, übernommen aus [Lektion 10](../10-ai-agents-production/README.md): **Offline-Bewertung ist ein Tor, kein Nachgedanke.** Eine neue Agentenversion wird nicht ausgeliefert, wenn sie Ihre Bewertungsschwellen nicht besteht. Die Online-Beobachtbarkeit speist dann reale Fehler zurück in Ihren Offline-Testkatalog. Das ist die ganze Schleife.

## Skalierungsstrategien

Die Skalierung eines Agenten unterscheidet sich von der Skalierung einer zustandslosen Web-API, weil jede Anfrage mehrere teure Modell- und Werkzeugaufrufe auslösen kann. Vier Techniken tragen den Großteil der Last.

**Zustandslose Anfragenbehandlung.** Halten Sie keinen benutzerspezifischen Zustand im Prozessspeicher. Persistieren Sie Konversations-Threads im Foundry Thread Store oder einem Gedächtnisservice, damit jede Instanz jede Anfrage bearbeiten kann. Das ermöglicht horizontale Skalierung — Instanzen hinzufügen, keine Sticky Sessions.

**Modellrouting.** Nicht jede Anfrage benötigt Ihr leistungsfähigstes (und teuerstes) Modell. Leiten Sie einfache Anfragen — Absichtsklassifikation, kurze sachliche Antworten — an ein kleines, schnelles Modell weiter und reservieren Sie das große Modell für echte Begründung. Foundrys **Model Router** kann das für Sie übernehmen, oder Sie implementieren selbst einen leichten Klassifikator. Die DIY-Version bauen Sie im Labor.

**Antwort-Caching.** Viele Supportanfragen sind nahezu Duplikate („Wie setze ich mein Passwort zurück?“). Cachen Sie Antworten auf häufige Fragen und servieren Sie diese, ohne das Modell zu belasten. Selbst eine moderate Cache-Trefferquote senkt Kosten und Latenz spürbar.

**Parallelität und Backpressure.** Modellanbieter haben Ratenlimits. Begrenzen Sie Ihre Parallelität, verwenden Sie Wiederholversuche mit exponentiellem Backoff und fallen Sie elegant aus (eine wartende „Wir kümmern uns darum“-Antwort ist besser als ein 500-Fehler).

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

## Beobachtbarkeit in Produktion

Sie können nicht betreiben, was Sie nicht sehen. Wie in Lektion 10 behandelt, emittiert das Microsoft Agent Framework nativ **OpenTelemetry**-Traces — jeder Modellaufruf, Werkzeuginvokation und Orchestrierungsschritt wird zu einem Span. In Produktion exportieren Sie diese Spans zu Microsoft Foundry (oder einem beliebigen OTel-kompatiblen Backend), so dass Sie:

- Eine einzelne Kundenbeschwerde End-to-End über jeden Modell- und Werkzeugaufruf nachverfolgen können.
- p50/p95 Latenz und Kosten pro Anfrage im Zeitverlauf beobachten können.
- Vor Fehlerquotenspitzen und Kostenanomalien Alarm schlagen, bevor Ihre Nutzer (oder Ihr Finanzteam) es bemerken.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Attribute wie `customer.tier` und `routed.model` sind das, was eine Wand von Traces in beantwortbare Fragen verwandelt („Werden Unternehmenskunden zu oft zum kleinen Modell geroutet?“).

## Kostenoptimierung

Die Kosten bei Produktionsagenten werden von Tokens dominiert. Drei Hebel, nach Wirkung geordnet:

1. **Wählen Sie die richtige Modellgröße.** Ein kleines Modell, das Ihren Bewertungstest besteht, ist fast immer günstiger als ein großes, das ebenfalls besteht. Nutzen Sie die Bewertung, um zu *beweisen*, dass das kleine Modell gut genug ist, anstatt aus Vorsicht immer das größte Modell zu wählen.
2. **Routing nach Komplexität.** Wie oben — zahlen Sie nur für Anfragen, die große Modellbegründung benötigen, die Preise für das große Modell.
3. **Aggressives Caching.** Der billigste Modellaufruf ist der, den Sie nie machen.

Bewertungstore und Kostenkontrolle sind dieselbe Disziplin aus zwei Blickwinkeln: Die Bewertung sagt Ihnen den *Qualitätsboden*, Routing und Caching halten Sie so nah wie möglich an den *Kosten* dieses Bodens.

## Überlegungen zum Unternehmenseinsatz

**Governance.** Gehostete Agenten erben Foundrys RBAC, Inhalts-Sicherheitsrichtlinien und Audit-Log. Geben Sie jedem Agenten eine verwaltete Identität mit den geringsten Rechten, die er benötigt — schreibgeschützten Zugriff auf die Wissensbasis, scoped Zugriff auf die Ticketing-API, nicht mehr.

**Mensch in der Schleife.** Manche Aktionen sind zu folgenschwer für eine vollständige Automatisierung — Rückerstattung ausstellen, Konto löschen, Eskalation an die Rechtsabteilung. Das Microsoft Agent Framework unterstützt **genehmigungspflichtige** Werkzeuge: Der Agent schlägt die Aktion vor, die Ausführung pausiert, ein Mensch genehmigt oder lehnt ab und der Workflow wird fortgesetzt. Sie haben das Primitive in [Lektion 6](../06-building-trustworthy-agents/README.md) gesehen; hier wird es bereitgestellt.

**MCP in Produktion.** [MCP](../11-agentic-protocols/README.md) erlaubt Ihrem Agenten, externe Werkzeuge über eine standardisierte Schnittstelle zu nutzen. In Produktion behandeln Sie jeden MCP-Server als nicht vertrauenswürdige Grenze: Fixieren Sie die Serverversion, betreiben Sie ihn mit scoped Identität, validieren Sie seine Ausgaben und geben Sie niemals Geheimnisse preis. Ein MCP-Server ist eine Abhängigkeit, und Abhängigkeiten werden gepatcht, auditiert und mit Ratenbegrenzung versehen.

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

Diese drei Diagramme — Entwicklung, Bereitstellung, Laufzeit — zeigen denselben Agenten in drei Lebensphasen. Das folgende Labor führt Sie durch seinen Aufbau.

## Praktisches Labor: Ein produktionsbereiter Kundensupport-Agent

Öffnen Sie [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) und arbeiten Sie ihn vollständig durch. Sie setzen einen **Contoso-Kundensupport-Agenten** zusammen, bei dem alle Produktionsaspekte integriert sind:

1. **Werkzeugaufrufe** — Bestellstatus abrufen und Support-Tickets öffnen.
2. **RAG** — Beantwortung von Richtlinienfragen aus einer Wissensbasis (Azure AI Search, mit einem In-Memory-Fallback, sodass das Notebook ohne Search-Ressource läuft).
3. **Gedächtnis** — Erinnerung an den Kunden über Gesprächsrunden hinweg.
4. **Modellrouting** — Ein Komplexitätsklassifikator leitet jede Anfrage an ein kleines oder großes Modell weiter.
5. **Antwort-Caching** — Wiederholte Fragen werden aus dem Cache beantwortet.
6. **Menschliche Genehmigung** — Rückerstattungen über einer Schwelle pausieren für menschliche Freigabe.
7. **Bewertungspipeline** — Ein kleiner Offline-Testkatalog bewertet den Agenten und fungiert als Release-Gate.
8. **Beobachtbarkeit** — OpenTelemetry-Tracing bei jeder Anfrage.

### Schritt-für-Schritt-Anleitung

Das Notebook ist so organisiert, dass jede Produktionsaspekt ein eigenständiger, ausführbarer Abschnitt ist. Das Herzstück ist der Routing-plus-Caching-Anfragehandler:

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

Das Bewertungsgate, das eine Veröffentlichung bewacht, sieht so aus:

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

Lesen Sie jede Zeile — das Notebook hält die Primitive bewusst klein, damit nichts hinter einem Framework-Aufruf verborgen wird.

## Validierung eines bereitgestellten Agenten mit Smoke-Tests

Das obige Bewertungsgate läuft *offline* gegen Ihr Agentenobjekt. Sobald der Agent als Hosted Agent bereitgestellt ist, benötigen Sie noch einen, noch billigeren Check: **Antwortet der bereitgestellte Endpunkt tatsächlich?**

„Erfolgreiche“ Bereitstellung beweist nur, dass die Steuerungsebene die Definition akzeptiert hat — es beweist nicht, dass der Agent antwortet. Eine fehlende Abhängigkeit, ein fehlerhaftes Modellrouting oder eine abgelaufene Verbindung können zu einem grünen Deployment führen, das nichts zurückgibt. Ein **Smoke-Test** erkennt das in Sekunden, bei jedem Deploy, ohne die Kosten einer vollständigen Bewertung.

Dieses Repository liefert eine einsatzbereite Smoke-Test-Pipeline basierend auf dem [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) enthält Eingabeaufforderungen und Assertions für den Contoso-Support-Agenten (fundierte Richtlinienantworten, eine Auftragsabfrage, themenbezogen bleiben und Mehrfach-Thread-Kontinuität). Kataloge für die Agenten anderer Lektionen befinden sich daneben — siehe [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) meldet sich mit Azure OIDC an und sendet jede Eingabeaufforderung per POST an den Responses-Endpunkt des Agenten und schlägt die Aufgabe bei jeder nicht erfüllten Assertion fehl.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Führen Sie es im **Actions**-Tab aus, sobald Ihr Agent bereitgestellt ist, und geben Sie Ihren Foundry-Projektendpunkt und Agentennamen an. Die föderierte Identität benötigt die Rolle **Azure AI User** im Foundry-Projektbereich. Betrachten Sie die Ebenen wie eine Pyramide: Smoke-Tests (erreichbar und antwortet?) werden bei jeder Bereitstellung ausgeführt, Offline-Auswertung (gut genug für den Versand?) vor der Promotion, und Online-Auswertung (wie schlägt er sich im Echtbetrieb?) läuft kontinuierlich.

## Wissensüberprüfung

Testen Sie Ihr Verständnis, bevor Sie mit der Aufgabe fortfahren.

**1. Wie viel eines Produktionsagenten ist ungefähr „das Modell“ und was macht den Rest aus?**

<details>
<summary>Antwort</summary>

Das Modell ist eine Minderheit des Systems — häufig etwa 20 %. Der Rest ist das operationelle Gerüst: Hosting und Versionierung, Identität und RBAC, externalisierter Zustand, Fehlerbehandlung, Kostenverfolgung, Auswertung und Mensch-in-der-Schleife-Kontrollen. Die Produktion bedeutet vor allem, alles *um* die Denk-Schleife herum zu bauen.
</details>

**2. Wann würden Sie einen Hosted Agent gegenüber einem client-gehosteten Agent bevorzugen?**

<details>
<summary>Antwort</summary>

Wählen Sie einen Hosted Agent, wenn Sie Ihr eigenes Framework und Ihre Denk-Schleife behalten möchten, während Foundry Container-Hosting, Endpunkt, Skalierung, Identität und Beobachtbarkeit verwaltet. Sie behalten Ihren Code und Ihre Abhängigkeiten. Wählen Sie einen client-gehosteten Agent, wenn der Code im eigenen Anwendungsprozess verbleiben muss; wählen Sie einen Prompt-Agent, wenn Foundry auch die Orchestrierung übernehmen soll.
</details>

**3. Warum muss ein skalierbarer Agent zustandslos im eigenen Prozessspeicher sein?**

<details>
<summary>Antwort</summary>

Damit jede Instanz jede Anforderung bearbeiten kann, was horizontale Skalierung ohne Sticky Sessions ermöglicht. Der pro Benutzer geführte Gesprächszustand wird in einem Thread-Store oder Speicher-Service externalisiert. Würde der Zustand im Prozessspeicher leben, geht er bei einem Neustart verloren und die Last könnte nicht frei verteilt werden.
</details>

**4. Welches Problem löst Modell-Routing und wie steht es im Zusammenhang mit der Auswertung?**

<details>
<summary>Antwort</summary>

Routing leitet einfache Anfragen an ein kleines, günstiges, schnelles Modell weiter und reserviert das große Modell für echtes Schließen von Problemen, wodurch sowohl Latenz als auch Kosten kontrolliert werden. Es hängt mit der Auswertung zusammen, da diese *beweist*, dass das kleine Modell für eine Klasse von Anforderungen gut genug ist — Routing ohne Auswertung ist geraten.
</details>

**5. Was ist ein „Evaluation Gate“ und wo im Lebenszyklus sitzt es?**

<details>
<summary>Antwort</summary>

Ein Evaluation Gate führt einen Offline-Testsatz gegen eine neue Agentenversion aus und blockiert die Bereitstellung, wenn die Bestehensrate eine Schwelle nicht überschreitet. Es sitzt zwischen „Version“ und „Deployment“ im Lebenszyklus und macht Qualität zur Voraussetzung für die Freigabe anstelle einer rückblickenden Prüfung.
</details>

**6. Warum sollte ein MCP-Server in der Produktion als unvertrauenswürdige Grenze behandelt werden?**

<details>
<summary>Antwort</summary>

Weil es eine externe Abhängigkeit ist, auf die Ihr Agent zugreift. Sie sollten dessen Version fixieren, ihn mit einer eingeschränkten Identität ausführen, seine Ausgaben validieren, die Rate begrenzen und ihm niemals Geheimnisse offenlegen — dieselbe Disziplin, die Sie auf jede Drittanbieter-Abhängigkeit anwenden. Seine Ausgaben fließen in die Denkprozesse Ihres Agenten ein, daher stellt unvalidiertes Vertrauen ein Sicherheitsrisiko dar.
</details>

**7. Welche einzelne Änderung hat gewöhnlich den größten Einfluss auf die Kosten eines Produktionsagenten und warum?**

<details>
<summary>Antwort</summary>

Das richtige Dimensionieren des Modells — also das kleinste Modell verwenden, das Ihr Evaluation Gate noch besteht. Kosten werden durch Tokens dominiert, und ein kleineres Modell, das die Qualitätsanforderung erfüllt, ist fast immer günstiger als ein größeres. Cachen und Routing senken die Kosten noch weiter, aber die Wahl des richtigen Basismodells hat die größte Auswirkung.
</details>

**8. Welche Rolle spielen Span-Attribute wie `customer.tier` und `routed.model` in der Beobachtbarkeit?**

<details>
<summary>Antwort</summary>

Sie verwandeln rohe Traces in beantwortbare Geschäftsfragen. Ohne Attribute hat man eine Wand aus Spans; mit diesen kann man fragen „Werden Unternehmenskunden zu oft an das kleine Modell weitergeleitet?“ oder „Welches Modell bearbeitet unsere langsamsten Anfragen?“ Attribute sind das Mittel, um Telemetrie nach den für den Betrieb wichtigen Dimensionen zu segmentieren.
</details>

## Aufgabe

Nehmen Sie den Kundensupport-Agenten aus dem Labor und härten Sie ihn für ein spezielles Szenario ab: **einen Support-Agenten für Abonnementabrechnung eines SaaS-Unternehmens.**

Ihre Einreichung sollte:

1. **Die Werkzeuge** durch abrechnungsrelevante ersetzen: `get_subscription_status`, `get_invoice` und `issue_credit` (Guthaben über 50 $ erfordern menschliche Genehmigung).
2. **Drei RAG-Dokumente hinzufügen**, die die Rückerstattungsrichtlinie, den Abrechnungszyklus und die Kündigungsrichtlinie des Unternehmens abdecken.
3. **Den Evaluationssatz auf mindestens acht Fälle erweitern**, einschließlich mindestens zwei, die den Pfad mit menschlicher Genehmigung *auslösen sollten*, und bestätigen Sie, dass Ihr Evaluation Gate korrekt besteht oder scheitert.
4. **Einen Kostenbericht hinzufügen**: Nach zehn gemischten Anfragen an den Agent drucken Sie aus, wie viele an das kleine Modell, wie viele an das große Modell und wie viele aus dem Cache bedient wurden.

Schreiben Sie einen kurzen Absatz (in einer Markdown-Zelle), der erklärt, welche Modell-Routing-Regel Sie gewählt haben und wie Sie diese mit echtem Traffic validieren würden. Es gibt keine einzige richtige Antwort — bewertet wird, ob die Produktionsaspekte kohärent verknüpft sind.

## Zusammenfassung

In dieser Lektion haben Sie einen Agenten mit Microsoft Foundry vom Prototyp zur Produktion gebracht:

- Der Sprung in die Produktion geht vor allem um das **operationelle Gerüst** um das Modell herum — Hosting, Identität, Zustand, Fehlerbehandlung, Kosten, Qualität und Vertrauen.
- Sie haben die drei **Bereitstellungsmuster** gelernt — Client-gehostet, Hosted Agents und Agent Workflows — und wann welches passt.
- Sie sind den **Agent-Lebenszyklus** durchlaufen, bei dem Offline-**Evaluation als Freigabetor agiert** und Online-Beobachtbarkeit Fehler in den Testsatz zurückführt.
- Sie haben **Skalierungsstrategien** angewandt — zustandsloses Design, Modellrouting, Caching und begrenzte Gleichzeitigkeit — und diese mit **Kostenoptimierung** verknüpft.
- Sie haben **Unternehmens-Steuerungen** integriert: RBAC, Mensch-in-der-Schleife-Genehmigung und produktionssichere MCP-Integration.
- Sie haben einen **produktionsbereiten Kundensupport-Agenten** gebaut, der all diese Aspekte in ausführbaren Code zusammenführt.

Die nächste Lektion geht den umgekehrten Weg: Anstatt Agenten in die Cloud zu skalieren, bringen Sie sie *herunter* auf einen einzelnen Entwicklerrechner und führen sie vollständig lokal aus.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry Dokumentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service Übersicht</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Modell-Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Vorherige Lektion

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

## Nächste Lektion

[Creating Local AI Agents](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->