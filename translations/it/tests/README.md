# Test smoke degli agenti

## Controlli di regressione del runner dei notebook

Esegui `python -m unittest discover -s tests -p test_validate_notebooks.py` con
PowerShell (`pwsh`) nel PATH. Questi controlli offline usano un interprete fittizio e
notebook temporanei; non eseguono celle dei notebook, non usano credenziali Azure
e non richiedono le dipendenze del corso. Verificano che l'esecuzione richieda un consenso esplicito
e una selezione, mentre `-List` non avvia mai Python. L'esecuzione effettiva dei notebook
è separata e richiede di esaminare prima il runner e i notebook selezionati; consulta
la [guida alla convalida](../.agents/skills/testing-course-samples/SKILL.md).

## Test smoke degli agenti negli ambienti hosted

Questa cartella contiene **cataloghi di test smoke** per gli agenti che crei durante il corso.
Un test smoke è un controllo rapido e poco costoso per verificare che un **servizio ospitato e distribuito in Microsoft Foundry come
agente** sia raggiungibile, risponda e rispetti le aspettative più basilari del prompt
È un primo controllo, non un sostituto dell'intera pipeline di valutazione
che impari a usare nella [Lezione 10](../10-ai-agents-production/README.md) e
[Lezione 16](../16-deploying-scalable-agents/README.md).

I cataloghi vengono utilizzati da [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action tramite il [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## Come eseguire

1. **Distribuisci l'agente della lezione** in Microsoft Foundry come agente hosted (consulta
   la Lezione 16 per il flusso di lavoro di distribuzione). Prendi nota del **nome dell'agente** e dell'endpoint del progetto
   **Foundry**.
2. Aggiungi questi segreti del repository (Impostazioni → Segreti e variabili → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. L'identità federata
   richiama solo l'agente distribuito; assegna il ruolo **Foundry Agent Consumer**
   a livello di agente oppure a livello di progetto se verifica più agenti. Non
   ha bisogno del ruolo **Foundry User** . Consulta [RBAC di Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Dalla scheda **Actions** esegui **Smoke-test hosted agents** e scegli la
   `tests_file` relativa alla lezione, quindi inserisci i valori corrispondenti `agent_name` e
   `project_endpoint`.

## Catalogo → lezione → nome agente

| Catalogo | Lezione | Distribuisci l'agente come |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Introduzione agli agenti IA](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Uso degli strumenti](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG agentico](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Distribuzione di agenti scalabili](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Quali lezioni includono test smoke?

I test smoke si applicano alle lezioni in cui **distribuisci un agente** le cui risposte testuali possono essere
verificate rispetto a contenuti noti. Le lezioni concettuali, che vengono eseguite solo in locale
o producono risultati creativi non deterministici sono escluse intenzionalmente:

- **Lezione 17 (Creazione di agenti IA locali)** viene eseguita interamente sulla tua workstation con
  Foundry Local e non **espone** un endpoint Foundry Responses, quindi questa
  azione non è applicabile. Convalidala eseguendo il notebook in locale.
- Le lezioni sui modelli di progettazione e sulla teoria (02, 03, 06, 07, 09, 12) non includono un singolo
  agente distribuibile da sottoporre a test smoke.

## Schema del catalogo (riferimento rapido)

Ogni catalogo è un documento JSON con un `tests` array di primo livello. Ogni voce invia una richiesta POST con
un prompt e verifica la risposta:

| Campo | Significato |
|-------|---------|
| `id` | Identificatore univoco del passaggio, mostrato nel log. |
| `description` | Scopo leggibile da una persona. |
| `prompt` | Messaggio inviato all'agente. |
| `assertions.status` | Codice di stato HTTP previsto (predefinito: 200). |
| `assertions.contains_any` | Esito positivo se la risposta contiene una qualsiasi di queste sottostringhe. |
| `assertions.contains_all` | Esito positivo se la risposta contiene tutte le sottostringhe. |
| `assertions.contains_none` | Esito positivo se la risposta non contiene nessuna di queste sottostringhe. |
| `save_response_id_as` | Salva l'ID della risposta per un successivo passaggio a più turni. |
| `use_previous_response_id` | Invia questo turno collegandolo a un ID di risposta salvato. |

I controlli delle sottostringhe non distinguono tra maiuscole e minuscole. Consulta la
[documentazione dell'azione](https://github.com/marketplace/actions/ai-smoke-test) per
lo schema completo, comprese le risorse di conversazione gestite da Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->