# Bereitstellung skalierbarer Agents mit Microsoft Foundry

![Skalierbare Agents bereitstellen](../../../translated_images/de/lesson-16-thumbnail.d78cace536bc5d50.webp)

Bis zu diesem Punkt im Kurs haben Sie Agents erstellt, die auf Ihrem Laptop oder in einem Notebook ausgeführt und durch `az login` sowie eine Handvoll Umgebungsvariablen gesteuert werden. Genau so lernt man am besten. So betreibt man jedoch keinen Agent, auf den sich Tausende Kunden um 3 Uhr morgens verlassen.

In dieser Lektion geht es um den Unterschied zwischen „Auf meinem Rechner funktioniert es“ und „In der Produktion funktioniert es zuverlässig und kosteneffizient“. Wir schließen diese Lücke mit **Microsoft Foundry** und dem **Microsoft Foundry Agent Service**, und erstellen dazu einen echten Kundensupport-Agent mit Tools, Retrieval, Memory, Evaluierung und Monitoring.

## Einführung

In dieser Lektion geht es um Folgendes:

- Den Unterschied zwischen einem **Prototyp-Agent** und einem **bereitgestellten Agent**, und darum, warum es beim Übergang hauptsächlich um alles *rund um* das Modell geht.
- **Bereitstellungsmuster** für Agents: clientgehostet, servicegehostet (Hosted Agents)und workfloworchestriert.
- Den **Agent-Lebenszyklus** in Microsoft Foundry – erstellen, versionieren, bereitstellen, evaluieren, beobachten und außer Betrieb nehmen.
- **Skalierungsstrategien**: Modellrouting, Caching, Parallelität und zustandsloses Design.
- **Beobachtbarkeit** mit OpenTelemetry und Foundry-Tracing.
- **Kostenoptimierung** durch Modellauswahl, Routing und Evaluierungsschranken.
- **Aspekte für Unternehmen**: Governance, menschliche Genehmigung und der sichere Betrieb von MCP-Servern in der Produktion.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- das passende Bereitstellungsmuster für eine bestimmte Agent-Arbeitslast auswählen.
- einen Agent im Microsoft Foundry Agent Service bereitstellen, sodass er versioniert, verwaltet und beobachtbar ist.
- einen Agent für Tracing instrumentieren und eine Evaluierungspipeline einrichten, die vor jeder Veröffentlichung ausgeführt wird.
- Modellrouting und Caching einsetzen, um Latenz und Kosten auch bei hoher Skalierung unter Kontrolle zu halten.
- für risikoreiche Aktionen eine menschliche Genehmigungsschranke einrichten und einen MCP-Server auf sichere Weise in die Produktion integrieren.

## Voraussetzungen

Für diese Lektion wird vorausgesetzt, dass Sie die vorherigen Lektionen abgeschlossen haben und mit Folgendem vertraut sind:

- Erstellen von Agents mit dem [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).
- [Toolverwendung](../04-tool-use/README.md) (Lektion 4) und [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agent-Memory](../13-agent-memory/README.md) (Lektion 13) und [Agentic-Protokollen / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Beobachtbarkeit und Evaluierung](../10-ai-agents-production/README.md) (Lektion 10) – diese Lektion baut direkt darauf auf.

Außerdem benötigen Sie:

- Ein **Azure-Abonnement** und ein **Microsoft Foundry-Projekt** mit mindestens einem bereitgestellten Chatmodell.
- Die **Azure CLI** mit Anmeldung beim Verzeichnis des Projekts und der Rolle **Foundry User** für das Projekt. Folgen Sie den [Einrichtungs- und Anmeldeprüfungen des Kurses](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ und die Pakete im Repository [`requirements.txt`](../../../requirements.txt).

Eine Bereitstellung und die In-Memory-Richtliniendaten reichen für das gesamte Notebook aus. Wenn Sie zwei Routing-Stufen ausprobieren möchten, setzen Sie `AZURE_AI_SMALL_MODEL` und `AZURE_AI_LARGE_MODEL` auf tatsächliche Bereitstellungsnamen im selben Projekt, zum Beispiel `gpt-6-luna` für die kleine Stufe und `gpt-5-mini` für die große Stufe. Prüfen Sie den [Zeitplan für die Einstellung von Foundry-Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) bevor Sie Ihre Wahl treffen. Wenn Sie optional Azure AI Search verwenden möchten, geben Sie sowohl `AZURE_SEARCH_SERVICE_ENDPOINT` als auch einen schreibgeschützten Abfrageschlüssel in `AZURE_SEARCH_API_KEY`an. Der vorhandene Index (`contoso-policies`oder `AZURE_SEARCH_INDEX_NAME`) muss durchsuchbaren Richtlinientext enthalten und diesen in einem abrufbaren `content` Feld zurückgeben. Das Notebook fragt den Index ab, erstellt oder befüllt ihn jedoch nicht.

## Vom Prototyp zur Produktion: Was sich tatsächlich ändert

Ein Prototyp-Agent und ein Produktions-Agent haben dieselbe grundlegende Schleife – überlegen, Tools aufrufen, antworten. Was sich ändert, ist alles, was diese Schleife umgibt. Das Modell macht bei einem Produktions-Agent vielleicht 20 % aus; die übrigen 80 % bilden das betriebliche Gerüst.

| Aspekt | Prototyp | Produktion |
| --- | --- | --- |
| **Hosting** | Wird in Ihrem Notebook ausgeführt | Wird als gehosteter Dienst ausgeführt, versioniert und schrittweise ausgerollt |
| **Identität** | Ihr `az login` Token | Verwaltete Identität mit eingeschränktem RBAC |
| **Zustand** | Im Arbeitsspeicher, bei Neustart verloren | Extern gespeichert (Thread-Speicher, Memory-Dienst) |
| **Fehler** | Sie sehen den Stacktrace | Wiederholungsversuche, Fallbacks, Dead-Letter-Verarbeitung, Warnungen |
| **Kosten** | „Das kostet nur ein paar Cent“ | Pro Anfrage erfasst, geroutet, zwischengespeichert und budgetiert |
| **Qualität** | Sie prüfen die Ausgabe mit dem Auge | Vor jeder Veröffentlichung automatisch evaluiert |
| **Vertrauen** | Sie genehmigen jede Aktion | Richtlinien und Human-in-the-Loop für riskante Aktionen |

Behalten Sie diese Tabelle im Hinterkopf. Jeder Abschnitt weiter unten entspricht einer dieser Zeilen.

## Muster für die Bereitstellung von Agents

Es gibt drei Muster, die Sie oft in Kombination verwenden werden.

Vergleichen Sie vor der Wahl einer Produktionslaufzeit [die Microsoft-Agent-Typen im Überblick in Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Wählen Sie einen Foundry-Prompt-Agent, wenn Modell, Anweisungen und Tools ausreichen, oder einen gehosteten Agent, wenn Sie ein eigenes Framework, einen eigenen Zustand oder eigene Middleware benötigen oder mehrere Agents orchestrieren möchten. Ein Prompt-Agent mit dem Microsoft-Copilot-Harness in der (Vorschau) ermöglicht die verwaltete mehrstufige Arbeit mit Dateien, Tools und Skills. Microsoft empfiehlt diese Vorschau jedoch nicht für Produktionsarbeitslasten. Das Harness ist eine Laufzeitoption für einen Prompt-Agent und kein eigener Agent-Typ.

### 1. Clientgehostete Agents

Das Agent-Objekt lebt innerhalb Ihres *eigenen* Anwendungsprozesses. Ihr Code ruft den Modellanbieter direkt auf; die Reasoning-Schleife wird in Ihrem Dienst ausgeführt. So funktionierten alle bisherigen Lektionen.

- **Verwenden Sie dieses Muster, wenn** Sie die volle Kontrolle über die Schleife oder benutzerdefinierte Middleware benötigen oder den Agent in ein vorhandenes Backend einbetten.
- **Abwägung**: Sie sind selbst für Skalierung, Zustand und Resilienz verantwortlich.

### 2. Gehostete Agents (Foundry Agent Service)

Packen Sie Ihren eigenen Agent-Code und Ihr Framework in einen Container. Ihr Code steuert die Reasoning-Schleife und Orchestrierung; Foundry führt den Container aus und stellt Endpunkt, Identität, Skalierung und Beobachtbarkeit bereit. Das unterscheidet sich von einem Prompt-Agent, bei dem Foundry auch die Orchestrierung übernimmt.

- **Verwenden Sie dieses Muster, wenn** Sie ein eigenes Framework, einen eigenen Zustand oder eigene Middleware benötigen oder mehrere Agents mit von Foundry verwaltetem Hosting orchestrieren möchten.
- **Abwägung**: Sie müssen Ihre Agent-Logik und Abhängigkeiten weiterhin pflegen, auch wenn Foundry das Hosting verwaltet.

### 3. Agent-Workflows

Mehrere Agents (und Tools) werden zu einem Graphen mit explizitem Kontrollfluss zusammengesetzt – mit sequenziellen Schritten, Verzweigungen, Knoten für menschliche Genehmigungen und dauerhaften Prüfpunkten, an denen pausiert und fortgesetzt werden kann. Dies ist die Microsoft-Agent-Framework-Funktion **Workflows** im Maßstab der Bereitstellung.

- **Verwenden Sie dieses Muster, wenn** eine einzelne Aufgabe mehrere spezialisierte Agents umfasst oder einen Genehmigungsschritt in der Mitte erfordert.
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

## Der Agent-Lebenszyklus in Microsoft Foundry

Einen Agent bereitzustellen, ist kein einmaliger `push`Vorgang. Es ist ein Kreislauf, der einem Software-Releasezyklus sehr ähnlich sieht – denn genau das ist er.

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

Die zentrale Idee, die wir aus [Lektion 10](../10-ai-agents-production/README.md): **übernehmen: Offline-Evaluierung ist eine Freigabeschranke und kein nachträglicher Gedanke.** Eine neue Agent-Version wird nur veröffentlicht, wenn sie Ihre Evaluierungsschwellenwerte erfüllt. Die Online-Beobachtbarkeit speist dann reale Fehler in Ihren Offline-Testsatz zurück. Das ist der gesamte Kreislauf.

## Skalierungsstrategien

Die Skalierung eines Agents unterscheidet sich von der Skalierung einer zustandslosen Web-API, da jede Anfrage mehrere kostspielige Modell- und Tool-Aufrufe auslösen kann. Vier Techniken bewältigen den größten Teil der Last.

**Zustandslose Anfrageverarbeitung.** Speichern Sie keinen benutzerspezifischen Zustand im Arbeitsspeicher Ihres Prozesses. Speichern Sie Konversationsthreads im Foundry-Thread-Speicher oder in einem Memory-Dienst, damit jede Instanz jede Anfrage verarbeiten kann. So können Sie horizontal skalieren – Instanzen hinzufügen, ohne sitzungsgebundene Verbindungen.

**Modellrouting.** Nicht jede Anfrage benötigt Ihr leistungsfähigstes (und teuerstes) Modell. Leiten Sie einfache Anfragen – etwa zur Absichtsklassifizierung oder für kurze, sachliche Antworten – an ein kleines, schnelles Modell weiter und reservieren Sie das große Modell für echtes Reasoning. Foundrys **Model Router** kann das für Sie übernehmen; alternativ können Sie selbst einen einfachen Klassifizierer implementieren. Die selbst entwickelte Variante erstellen Sie im Praktikum.

**Antwort-Caching.** Viele Supportanfragen sind nahezu identisch, etwa („Wie setze ich mein Passwort zurück?“). Zwischenspeichern Sie Antworten auf häufige Fragen und geben Sie sie aus, ohne das Modell überhaupt aufzurufen. Schon eine moderate Cache-Trefferquote senkt Kosten und Latenz erheblich.

**Parallelität und Backpressure.** Modellanbieter haben Ratenbegrenzungen. Begrenzen Sie die Parallelität, verwenden Sie Wiederholungsversuche mit exponentiellem Backoff und reagieren Sie bei Fehlern kontrolliert – (eine Antwort wie „Wir kümmern uns darum“ aus der Warteschlange ist besser als ein 500-Fehler).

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

Was Sie nicht sehen können, können Sie nicht betreiben. Wie in Lektion 10 behandelt, erzeugt das Microsoft Agent Framework nativ **OpenTelemetry** Traces – jeder Modellaufruf, jede Tool-Ausführung und jeder Orchestrierungsschritt wird zu einem Span. In der Produktion exportieren Sie diese Spans an Microsoft Foundry (oder ein anderes OTel-kompatibles Backend) damit Sie Folgendes tun können:

- Einen einzelnen Kundenbericht durchgehend über jeden Modell- und Tool-Aufruf hinweg verfolgen.
- Die p50-/und p95-Latenz sowie die Kosten pro Anfrage im Zeitverlauf beobachten.
- Auf Anstiege der Fehlerrate und Kostenanomalien reagieren, bevor Ihre Nutzer (oder Ihr Finanzteam) sie bemerken.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Attribute wie `customer.tier` und `routed.model` machen aus einer Wand voller Traces Fragen, die sich beantworten lassen, zum Beispiel: („Werden Unternehmenskunden zu oft an das kleine Modell weitergeleitet?“).

## Kostenoptimierung

Bei Agent-Systemen in der Produktion machen Tokens den größten Teil der Kosten aus. Die drei wichtigsten Stellschrauben, nach Wirkung geordnet:

1. **Das passende Modell wählen.** Ein kleines Modell, das Ihre Evaluierungsschranke besteht, ist fast immer günstiger als ein großes Modell, das ebenfalls besteht. Nutzen Sie die Evaluierung, um *nachzuweisen, dass* das kleine Modell ausreicht, anstatt aus Vorsicht standardmäßig das größte Modell zu verwenden.
2. **Nach Komplexität routen.** Wie oben beschrieben: Zahlen Sie die Preise für große Modelle nur bei Anfragen, die Reasoning auf diesem Niveau erfordern.
3. **Konsequent zwischenspeichern.** Der günstigste Modellaufruf ist der, den Sie gar nicht erst tätigen.

Evaluierungsschranken und Kostenkontrolle sind dieselbe Disziplin aus zwei Blickwinkeln: Die Evaluierung gibt Ihnen den *Qualitätsboden*, und Routing sowie Caching halten Sie so nahe wie möglich an dessen *Kosten* .

## Aspekte bei der Bereitstellung in Unternehmen

**Governance.** Gehostete Agents übernehmen RBAC, Inhaltssicherheit und Auditprotokollierung von Foundry. Weisen Sie jedem Agent eine verwaltete Identität mit den geringstmöglichen Berechtigungen zu – schreibgeschützter Zugriff auf die Wissensdatenbank, gezielter Zugriff auf die Ticketing-API und nicht mehr.

**Human-in-the-Loop.** Manche Aktionen haben zu weitreichende Folgen, um sie vollständig zu automatisieren – etwa eine Rückerstattung auszustellen, ein Konto zu löschen oder einen Fall an die Rechtsabteilung weiterzuleiten. Das Microsoft Agent Framework unterstützt Tools, die eine **Genehmigung erfordern** : Der Agent schlägt die Aktion vor, die Ausführung wird angehalten, ein Mensch genehmigt oder lehnt sie ab und der Workflow wird fortgesetzt. Das Grundprinzip haben Sie in [Lektion 6](../06-building-trustworthy-agents/README.md)kennengelernt; hier setzen Sie es ein.

**MCP in der Produktion.** [MCP](../11-agentic-protocols/README.md) ermöglicht es Ihrem Agent, externe Tools über eine standardisierte Schnittstelle zu nutzen. Betrachten Sie in der Produktion jeden MCP-Server als nicht vertrauenswürdige Grenze: Fixieren Sie die Serverversion, führen Sie ihn mit einer eingeschränkten Identität aus, überprüfen Sie seine Ausgaben und geben Sie niemals Geheimnisse an ihn weiter. Ein MCP-Server ist eine Abhängigkeit, und Abhängigkeiten müssen aktualisiert, geprüft und in ihrer Rate begrenzt werden.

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

Diese drei Diagramme – Entwicklung, Bereitstellung, Laufzeit – zeigen denselben Agent in drei Phasen seines Lebens. Das folgende Praktikum führt Sie durch seine Erstellung.

## Praktikum: Ein produktionsreifer Kundensupport-Agent

Öffnen Sie [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) und arbeiten Sie es von Anfang bis Ende durch. Sie erstellen einen **Contoso-Kundensupport-Agent** und richten alle produktionsrelevanten Aspekte ein:

1. **Tool-Aufrufe** – Bestellstatus abrufen und Supporttickets eröffnen.
2. **RAG** – Richtlinienfragen anhand einer Wissensdatenbank beantworten (Azure AI Search, mit einem In-Memory-Fallback, damit das Notebook auch ohne Search-Ressource ausgeführt werden kann).
3. **Memory** – den Kunden über mehrere Gesprächsrunden hinweg im Gedächtnis behalten.
4. **Modellrouting** – ein Komplexitätsklassifizierer leitet jede Anfrage an ein kleines oder großes Modell weiter.
5. **Antwort-Caching** – wiederholte Fragen werden aus dem Cache beantwortet.
6. **Menschliche Genehmigung** – jede Rückerstattung wird bis zu einer Entscheidung angehalten, und Rückerstattungen über einem Schwellenwert müssen von einer Person genehmigt werden.
7. **Evaluierungspipeline** – ein kleiner Offline-Testsatz bewertet den Agent und dient als Freigabeschranke.
8. **Beobachtbarkeit** – OpenTelemetry-Tracing für jede Anfrage.

### Durchgang

Das Notebook ist so aufgebaut, dass jeder produktionsrelevante Aspekt in einem eigenständigen, ausführbaren Abschnitt behandelt wird. Das Herzstück ist der Anfragehandler mit Routing und Caching:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

So sieht die Evaluierungsschranke aus, die eine Veröffentlichung absichert:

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

Lesen Sie jede Zeile – die grundlegenden Bausteine im Notebook sind bewusst einfach gehalten, sodass nichts hinter einem Framework-Aufruf verborgen bleibt.

## Einen bereitgestellten Agenten mit Smoke-Tests validieren

Das oben beschriebene Evaluierungsgate läuft *offline* mit deinem Agent-Objekt. Sobald der Agent als Hosted Agent bereitgestellt ist, brauchst du eine weitere, noch günstigere Prüfung: **Antwortet der bereitgestellte Endpunkt tatsächlich?**

Eine „erfolgreiche“ Bereitstellung beweist nur, dass die Steuerungsebene die Definition akzeptiert hat – nicht, dass der Agent reagiert. Eine fehlende Abhängigkeit, ein fehlerhaftes Modell-Routing oder eine abgelaufene Verbindung können zu einer grünen Bereitstellung führen, die nichts zurückgibt. Ein **Smoke-Test** erkennt das innerhalb von Sekunden bei jeder Bereitstellung – ohne die Kosten einer vollständigen Evaluierung.

Dieses Repository enthält eine sofort einsatzbereite Smoke-Test-Pipeline auf Basis der [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) enthält Prompts und Assertions für den Contoso-Support-Agenten (richtlinienkonforme Antworten, eine Bestellabfrage, themenbezogene Antworten und die Kontinuität mehrerer Nachrichten im Thread). Kataloge für Agenten aus anderen Lektionen befinden sich ebenfalls hier – siehe [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) meldet sich mit Azure OIDC an und sendet jeden Prompt per POST an den Responses-Endpunkt des Agenten. Der Job schlägt fehl, sobald eine Assertion nicht erfüllt wird.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Führe ihn über die Registerkarte **Actions** aus, sobald dein Agent bereitgestellt ist, und gib den Endpunkt deines Foundry-Projekts sowie den Agentennamen an. Die föderierte Identität ruft den Endpunkt auf, ohne den Agenten zu ändern: Weise ihr **Foundry Agent Consumer** für den Agenten oder für das Projekt zu, um mehrere Agenten zu testen. Stell dir die Ebenen als Pyramide vor: Smoke-Tests prüfen, ob der Agent (erreichbar ist und reagiert;) sie laufen bei jeder Bereitstellung. Die Offline-Evaluierung prüft, ob der Agent (gut genug für die Veröffentlichung ist;) sie läuft vor der Freigabe. Die Online-Evaluierung prüft, (wie er sich im laufenden Betrieb bewährt;) sie läuft kontinuierlich.

## Wissensüberprüfung

Überprüfe dein Verständnis, bevor du mit der Aufgabe beginnst.

**1. Wie viel eines Produktionsagenten macht ungefähr „das Modell“ aus, und woraus besteht der Rest?**

<details>
<summary>Antwort</summary>

Das Modell ist nur ein kleiner Teil des Systems – häufig wird ein Anteil von etwa 20 % genannt. Der Rest ist das operative Grundgerüst: Hosting und Versionierung, Identität und RBAC, externe Zustandsverwaltung, Fehlerbehandlung, Kostenverfolgung, Evaluierung und Kontrollen mit menschlicher Beteiligung. Bei der Überführung in die Produktion geht es vor allem darum, all das *um* die Reasoning-Schleife herum aufzubauen.
</details>

**2. Wann solltest du einen Hosted Agent einem clientseitig gehosteten Agenten vorziehen?**

<details>
<summary>Antwort</summary>

Wähle einen Hosted Agent, wenn du dein eigenes Framework und deine eigene Reasoning-Schleife beibehalten möchtest, während Foundry das Container-Hosting, den Endpunkt, die Skalierung, die Identität und die Beobachtbarkeit verwaltet. Deinen Code und dessen Abhängigkeiten wartest du weiterhin selbst. Wähle clientseitiges Hosting, wenn dieser Code in deinem eigenen Anwendungsprozess bleiben muss; wähle einen Prompt-Agenten, wenn Foundry auch die Orchestrierung übernehmen soll.
</details>

**3. Warum muss ein skalierbarer Agent in seinem eigenen Prozessspeicher zustandslos sein?**

<details>
<summary>Antwort</summary>

Damit jede Instanz jede Anfrage bearbeiten kann – das ermöglicht horizontale Skalierung ohne Sticky Sessions. Der Konversationszustand einzelner Benutzer wird extern in einem Thread-Speicher oder einem Memory-Dienst abgelegt. Würde der Zustand im Prozessspeicher liegen, ginge er bei einem Neustart verloren und die Last ließe sich nicht frei verteilen.
</details>

**4. Welches Problem löst Modell-Routing, und wie hängt es mit der Evaluierung zusammen?**

<details>
<summary>Antwort</summary>

Beim Routing werden einfache Anfragen an ein kleines, günstiges und schnelles Modell gesendet, während das große Modell für echtes Schlussfolgern reserviert bleibt. So lassen sich sowohl die Latenz als auch die Kosten kontrollieren. Der Zusammenhang mit der Evaluierung besteht darin, dass die Evaluierung *beweist,* dass das kleine Modell für eine bestimmte Klasse von Anfragen gut genug ist – Routing ohne Evaluierung ist bloßes Raten.
</details>

**5. Was ist ein „Evaluierungsgate“ und an welcher Stelle des Lebenszyklus befindet es sich?**

<details>
<summary>Antwort</summary>

Ein Evaluierungsgate führt eine Offline-Testsuite mit einer neuen Agentenversion aus und blockiert die Bereitstellung, wenn die Erfolgsquote einen Schwellenwert nicht erreicht. Es befindet sich im Lebenszyklus zwischen „Versionierung“ und „Bereitstellung“ und macht die Qualität so zu einer Voraussetzung für die Veröffentlichung, statt sie erst danach zu prüfen.
</details>

**6. Warum sollte ein MCP-Server in der Produktion als nicht vertrauenswürdige Grenze behandelt werden?**

<details>
<summary>Antwort</summary>

Weil er eine externe Abhängigkeit ist, die dein Agent aufruft. Du solltest seine Version festlegen, ihn mit einer Identität mit begrenztem Berechtigungsumfang ausführen, seine Ausgaben validieren, seine Anfragerate begrenzen und ihm niemals Geheimnisse preisgeben – dieselben Vorsichtsmaßnahmen gelten für jede Drittanbieterabhängigkeit. Seine Ausgaben fließen in die Schlussfolgerungen deines Agenten ein; ungeprüftes Vertrauen ist daher ein Sicherheitsrisiko.
</details>

**7. Welche einzelne Änderung hat normalerweise den größten Einfluss auf die Kosten eines Produktionsagenten und warum?**

<details>
<summary>Antwort</summary>

Die passende Modellgröße wählen – also das kleinste Modell verwenden, das dein Evaluierungsgate noch besteht. Die Kosten werden maßgeblich von der Token-Anzahl bestimmt, und ein kleineres Modell, das die Qualitätsanforderungen erfüllt, ist fast immer günstiger als ein größeres. Caching und Routing senken die Kosten zusätzlich, aber die Wahl des richtigen Basismodells hat den größten unmittelbaren Effekt.
</details>

**8. Welche Rolle spielen Span-Attribute wie `customer.tier` und `routed.model` für die Beobachtbarkeit?**

<details>
<summary>Antwort</summary>

Sie machen aus rohen Traces Fragen, die sich geschäftlich beantworten lassen. Ohne Attribute siehst du nur eine Wand aus Spans; mit ihnen kannst du fragen: „Werden Unternehmenskunden zu häufig an das kleine Modell weitergeleitet?“ oder „Welches Modell bearbeitet unsere langsamsten Anfragen?“ Mit Attributen kannst du Telemetriedaten nach den für deinen Betrieb wichtigen Dimensionen aufschlüsseln.
</details>

## Aufgabe

Nimm den Support-Agenten aus dem Lab und passe ihn für ein bestimmtes Szenario an: **einen Support-Agenten für Abonnementabrechnungen bei einem SaaS-Unternehmen.**

Deine Einreichung sollte Folgendes enthalten:

1. **Ersetze die Tools** durch abrechnungsrelevante Tools: `get_subscription_status`, `get_invoice`sowie `issue_credit` (Gutschriften über $50 erfordern eine Genehmigung durch einen Menschen).
2. **Füge drei RAG-Dokumente hinzu,** die die Erstattungsrichtlinie, den Abrechnungszyklus und die Kündigungsrichtlinie des Unternehmens abdecken.
3. **Erweitere die Evaluierungssuite** auf mindestens acht Fälle, darunter mindestens zwei, die *sollten* den Pfad für die Genehmigung durch einen Menschen auslösen, und bestätige, dass dein Evaluierungsgate korrekt besteht oder fehlschlägt.
4. **Füge einen Kostenbericht hinzu:**: Lass zehn gemischte Anfragen durch den Agenten laufen und gib aus, wie viele an das kleine Modell, wie viele an das große Modell und wie viele aus dem Cache bedient wurden.

Schreibe einen kurzen Absatz (in einer Markdown-Zelle,) in dem du erklärst, für welche Modell-Routing-Regel du dich entschieden hast und wie du sie mit echtem Datenverkehr validieren würdest. Es gibt keine einzelne richtige Antwort – bewertet wird, ob die Produktionsanforderungen schlüssig miteinander verknüpft sind.

## Zusammenfassung

In dieser Lektion hast du mit Microsoft Foundry einen Agenten vom Prototyp bis zur Produktion weiterentwickelt:

- Der Schritt zur Produktion besteht größtenteils darin, **das operative Grundgerüst** um das Modell herum aufzubauen – Hosting, Identität, Zustand, Fehlerbehandlung, Kosten, Qualität und Vertrauenswürdigkeit.
- Du hast die drei **Bereitstellungsmuster** kennengelernt – clientseitig gehostete Agenten, Hosted Agents und Agent Workflows – und erfahren, wann sich welches eignet.
- Du hast den **Lebenszyklus eines Agenten**, durchlaufen, in dem die Offline- **Evaluierung als Freigabegate fungiert** und die Online-Beobachtbarkeit Fehler zurück in die Testsuite einfließen lässt.
- Du hast **Skalierungsstrategien** angewendet – zustandsloses Design, Modell-Routing, Caching und begrenzte Nebenläufigkeit – und sie mit der **Kostenoptimierung**.
- verknüpft. **Du hast**: Unternehmenskontrollen
- eingebunden, darunter RBAC, Genehmigungen mit menschlicher Beteiligung und eine sichere MCP-Integration für den Produktionseinsatz. **Du hast einen** produktionsreifen Kundensupport-Agenten

entwickelt, der all diese Aspekte in ausführbarem Code miteinander verbindet. *Die nächste Lektion geht den umgekehrten Weg: Statt Agenten für die Cloud zu skalieren, bringst du sie* auf einen einzelnen Entwicklercomputer und führst sie vollständig lokal aus.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation zu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Übersicht über den Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Bereit für die Veröffentlichung?

Du hast das operative Grundgerüst eines Produktionsagenten kennengelernt: Bereitstellungsmuster, Evaluierungsgates, Beobachtbarkeit, Kostenkontrollen und Sicherheitsvorkehrungen für Unternehmen. Die Lektionen 17 und 18 setzen den Kurs mit lokalen Agenten und Agentensicherheit fort. Wenn du stattdessen eine separate, durchgängige Reise in die Produktion unternehmen möchtest, bei der diese Praktiken für einen einzelnen Agenten zusammengeführt werden, sieh dir Folgendes an:

**[KI-Agenten von Grund auf bis zur Produktion entwickeln](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** ist so konzipiert, dass du den Kurs der Reihe nach anhand eines Beispiels durcharbeitest: eines **Agenten für die Einarbeitung von Entwicklern**. Der Agent durchläuft den vollständigen Lebenszyklus:

- **Entwurf**, und anschließend **Implementierung** mit dem Microsoft Agent Framework.
- **Evaluierung** in Microsoft Foundry – nach demselben Prinzip eines Freigabegates wie in dieser Lektion.
- **Bereitstellung** als gehosteter Agent und Vorbereitung auf den Produktionseinsatz: Governance, Memory, eine Tool-Sammlung über MCP und A2A.

Der Kurs verknüpft die hier behandelten Produktionsanforderungen anhand des vollständigen Lebenszyklus eines Agenten.

## Vorherige Lektion

[Agenten für die Computerbedienung entwickeln (CUA)](../15-browser-use/README.md)

## Nächste Lektion

[Lokale KI-Agenten erstellen](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->