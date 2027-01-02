# Configurazione del corso

## Introduzione

Questa lezione spiega come eseguire gli esempi di codice del corso.

## Unisciti agli altri partecipanti e chiedi aiuto

Prima di iniziare a clonare il tuo repository, unisciti al [canale Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) per ricevere aiuto con la configurazione, porre domande sul corso o entrare in contatto con gli altri partecipanti.

## Clona o crea un fork di questo repository

Per iniziare, clona o crea un fork del repository GitHub. In questo modo avrai una tua copia del materiale del corso, che potrai eseguire, testare e modificare!

Puoi farlo facendo clic sul link per <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">creare un fork del repository</a>

Ora dovresti avere una tua copia forkata di questo corso al link seguente:

![Repository forkato](../../../translated_images/it/forked-repo.33f27ca1901baa6a.webp)

### Clonazione superficiale (consigliata per il workshop / Codespaces)

  >Il repository completo può essere voluminoso (~3 GB) quando scarichi la cronologia completa e tutti i file. Se partecipi solo al workshop o ti servono solo alcune cartelle delle lezioni, una clonazione superficiale (o una clonazione sparsa) scarica molti meno dati.

#### Clonazione superficiale rapida — cronologia minima, tutti i file

Sostituisci `<your-username>` nei comandi seguenti con l'URL del tuo fork (oppure con l'URL upstream, se preferisci).

Per clonare solo la cronologia del commit più recente (download ridotto):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Per clonare un ramo specifico:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clonazione (sparsa) parziale — blob minimi + solo le cartelle selezionate

Questa procedura usa la clonazione parziale e sparse-checkout (richiede Git 2.25+; si consiglia una versione moderna di Git con supporto per la clonazione parziale):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Spostati nella cartella del repository:

```bash
cd ai-agents-for-beginners
```

Poi specifica quali cartelle ti servono (l'esempio seguente mostra due cartelle):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Dopo aver clonato e verificato i file, se ti servono solo i file e vuoi liberare spazio (senza cronologia Git), elimina i metadati del repository (💀irreversibile — perderai tutte le funzionalità Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Usare GitHub Codespaces (consigliato per evitare download voluminosi sul computer locale)

- Crea un nuovo Codespace per questo repository tramite l' [interfaccia di GitHub](https://github.com/codespaces).  

- Nel terminale del Codespace appena creato, esegui uno dei comandi di clonazione superficiale o/sparsa riportati sopra, per aggiungere all'area di lavoro del Codespace solo le cartelle delle lezioni che ti servono.
- Facoltativo: dopo aver clonato all'interno di Codespaces, rimuovi .git per recuperare ulteriore spazio (vedi sopra i comandi di rimozione).
- Nota: se preferisci aprire il repository direttamente in Codespaces (senza una clonazione aggiuntiva), tieni presente che Codespaces creerà l'ambiente devcontainer e potrebbe comunque predisporre più risorse di quelle necessarie.

#### Suggerimenti

- Sostituisci sempre l'URL di clonazione con quello del tuo fork se vuoi apportare modifiche e/fare commit.
- Se in seguito ti serviranno più cronologia o file, puoi recuperarli o modificare sparse-checkout per includere altre cartelle.

## Esecuzione del codice

Questo corso offre una serie di notebook Jupyter che puoi usare per fare esperienza pratica nella creazione di agenti IA.

I notebook Foundry usano **Microsoft Agent Framework (MAF)**. `FoundryChatClient` invia richieste all' **API Responses del tuo progetto Foundry**. L'agente e i suoi strumenti Python vengono eseguiti nel kernel; la chiamata a `as_agent()` non pubblica un agente ospitato.

Le istruzioni seguenti si applicano ai `*-python-agent-framework.ipynb` notebook. Gli altri esempi Python, inclusi i notebook separati per Azure OpenAI e i modelli locali, hanno prerequisiti specifici.

## Requisiti

- Python 3.12+
  - **NOTA**: Se non hai installato Python 3.12, assicurati di installarlo. Quindi crea il tuo ambiente virtuale usando python3.12 per assicurarti che vengano installate le versioni corrette indicate nel file requirements.txt.
  
    >Esempio

    Crea la cartella dell'ambiente virtuale Python:

    ```bash
    python -m venv venv
    ```

    Quindi attiva l'ambiente virtuale per:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: per gli esempi di codice che usano .NET, assicurati di installare [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) o versioni successive. Quindi controlla la versione di .NET SDK installata:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Necessaria per l'autenticazione. Scaricala da [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Sottoscrizione Azure** — Per accedere a Microsoft Foundry e Microsoft Foundry Agent Service.
- **Progetto Microsoft Foundry** — Un progetto con un modello distribuito (ad es., `gpt-5-mini`). Vedi [il passaggio 1](#step-1-create-a-microsoft-foundry-project) qui sotto.

Abbiamo incluso un `requirements.txt` file nella cartella principale di questo repository, contenente tutti i pacchetti Python necessari per eseguire gli esempi di codice.

Puoi installarli eseguendo il comando seguente nel terminale, dalla cartella principale del repository:

```bash
pip install -r requirements.txt
```

Ti consigliamo di creare un ambiente virtuale Python per evitare conflitti e problemi.

## Configurazione di VSCode

Assicurati di usare la versione corretta di Python in VSCode.

![immagine](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurare Microsoft Foundry e Microsoft Foundry Agent Service

### Passaggio 1: crea un progetto Microsoft Foundry

Per eseguire i notebook, serve un **progetto Microsoft Foundry** con un modello distribuito. Se hai già accesso a un progetto, passa al passaggio 2. Altrimenti, crea il progetto nell'esperienza corrente di Microsoft Foundry; non è necessario un hub.

1. Vai su [ai.azure.com](https://ai.azure.com) e accedi con il tuo account Azure.
2. Seleziona **Crea progetto** e segui le istruzioni per creare il progetto.
3. Nel progetto, vai a **Crea** → **Modelli**, seleziona un modello supportato e distribuiscilo.

### Passaggio 2: recupera l'endpoint del progetto e il nome della distribuzione del modello

Dal progetto nel portale Microsoft Foundry:

- **Endpoint del progetto** — Vai alla pagina **Panoramica** e copia l'URL dell'endpoint.

![Stringa di connessione del progetto](../../../translated_images/it/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nome della distribuzione del modello** — Vai a **Crea** → **Modelli**, seleziona il modello distribuito e annotane il nome della distribuzione.

### Passaggio 3: accedi ad Azure con `az login`

Esegui `az login` in un terminale **nel computer o nel Codespace che esegue il kernel Jupyter**. Scegli la sottoscrizione che contiene il progetto del passaggio 1.

#### Account Microsoft personali

Un account Microsoft personale (come `@hotmail.com` o `@outlook.com`) con una sottoscrizione Azure gratuita o a consumo può usare questi notebook. Non **è** necessario avere un account aziendale o scolastico né creare un nuovo tenant. La tua sottoscrizione è già associata a un tenant Microsoft Entra, spesso chiamato **Directory predefinita**. Servono comunque una distribuzione del modello disponibile e una quota; le chiamate al modello potrebbero comportare dei costi.

Nel portale Azure, passa alla directory contenente la tua sottoscrizione e copia **Microsoft Entra ID → Panoramica → ID tenant**. Se nella CLI è già selezionata la sottoscrizione corretta, `az account show --query tenantId -o tsv` restituisce lo stesso ID. Sostituisci i segnaposto qui sotto (comprese le parentesi angolari):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Perché `az login`?** Questi notebook usano `AzureCliCredential` quindi usano l'identità CLI selezionata da te, non un altro account memorizzato nella cache dell'editor. Non è necessaria una chiave API del modello. Di norma non **devi** specificare `--scope`: l'SDK richiede un token per il servizio. Se la CLI ti chiede esplicitamente di accedere di nuovo per il pubblico Foundry, usa `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Mantieni il prefisso `https://` .

#### Concedere all'utente l'accesso al progetto

Per eseguire questi notebook usando una distribuzione esistente, assegna il ruolo **Foundry User** (in precedenza **Azure AI User**) nel **progetto Foundry**, oppure autorizzazioni equivalenti per il piano dati ereditate dalla risorsa padre. Questo ruolo consente l'inferenza nel progetto e la creazione di agenti. Il permesso di visualizzare o gestire la risorsa Azure non concede di per sé l'accesso al piano dati. La creazione di un progetto e la distribuzione di un modello nel passaggio 1 sono attività amministrative separate.

Nella sezione **Controllo degli accessi (IAM)**, del progetto, verifica l'accesso dell'utente prima di assegnare un ruolo. Se necessario, chiedi a qualcuno autorizzato ad assegnare ruoli a tale ambito (ad esempio un **Owner** a tale ambito) di eseguire il comando seguente. Usa l' **ID oggetto utente del discente nel tenant del progetto**, non il suo indirizzo e-mail, l'ID tenant o l'ID sottoscrizione. Il discente può recuperarlo dopo aver effettuato l'accesso con `az ad signed-in-user show --query id -o tsv`. Copia l'ID risorsa Azure completo del progetto **ID risorsa** (che termina con `/accounts/<account>/projects/<project>`) dalle proprietà nel portale; non è **non** l'endpoint HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Questo è l'ID ruolo stabile consigliato in [Microsoft Learn: controllo degli accessi basato sui ruoli per Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Attendi qualche minuto affinché la nuova assegnazione diventi effettiva.

### Passaggio 4: crea il tuo file `.env` File

Copia il file di esempio:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Apri `.env` e inserisci questi due valori:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabile | Dove trovarla |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portale Foundry → il tuo progetto → **Panoramica** pagina |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portale Foundry → **Crea** → **Modelli** → nome della distribuzione del modello distribuito |
| `AZURE_TENANT_ID` (facoltativo) | Imposta l'ID tenant del passaggio 3 per indirizzare le richieste di token alla directory del progetto. Lascialo vuoto per usare la directory CLI attiva. |

Questo basta per la maggior parte delle lezioni! I notebook eseguiranno automaticamente l'autenticazione tramite la tua `az login` sessione.

### Passaggio 5: installa le dipendenze Python

```bash
pip install -r requirements.txt
```

Esegui questo comando nell'ambiente virtuale creato in precedenza, quindi seleziona tale ambiente come kernel Jupyter del notebook.

### Verifica la configurazione

- [ ] Esegui `az account show` nell'ambiente del kernel. Controlla `tenantId` e la sottoscrizione `id` rispetto alla directory e alla sottoscrizione indicate per il progetto Foundry nel portale Azure.
- [ ] Esegui `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Una data e ora indicano che Entra ha emesso un token Foundry; la query evita di stampare il token stesso. Questo non **verifica** le autorizzazioni del progetto.
- [ ] Apri la risorsa Foundry e il progetto della sottoscrizione. Confronta il valore **Panoramica → Endpoint del progetto** con `AZURE_AI_PROJECT_ENDPOINT` nel tuo `.env`, compresi il nome host dell'account e il `/api/projects/<project-name>`. Controlla il nome della distribuzione nello stesso progetto. Il solo URL non identifica la sottoscrizione o il tenant.
- [ ] Dopo una `az login`, `az account set` modifica `.env` o una modifica, riavvia il kernel Jupyter e poi esegui il notebook dalla prima cella. I controlli preliminari verificano la configurazione e l'acquisizione del token; la prima esecuzione dell'agente verifica l'accesso al servizio. Quando chiedi aiuto, non condividere token o informazioni dell'account non oscurate.

## Configurazione facoltativa: Foundry IQ (Azure AI Search; lezioni 5 e 16)

Le lezioni 5 e 16 usano per impostazione predefinita una **base di conoscenza in memoria** La lezione 5 non contatta mai un servizio Search. La lezione 16 usa un indice esistente solo se sono impostati **entrambi** `AZURE_SEARCH_SERVICE_ENDPOINT` e `AZURE_SEARCH_API_KEY` . Esegue solo query sull'indice, quindi usa una **chiave di query**, non una chiave amministratore. Vedi i [prerequisiti della lezione 16](../16-deploying-scalable-agents/README.md#prerequisites) per i campi dell'indice.

I passaggi RBAC seguenti si applicano alla guida separata per la creazione di indici e al tuo codice. Saltali per i notebook delle lezioni: non abilitano l'uso di Search senza chiave nella lezione 16.

1. **Abilita l'accesso basato sui ruoli** nel servizio Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Assegnati i ruoli necessari** (per creare/caricare indici ed eseguire query):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Aggiungi l'endpoint** al tuo `.env` file:

| Variabile | Dove trovarla |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portale Azure → la tua risorsa **Azure AI Search** → **Panoramica** → URL |
| `AZURE_SEARCH_API_KEY` | Per l'integrazione facoltativa della lezione 16: portale Azure → il servizio Search → **Impostazioni** → **Chiavi** → **Gestisci chiavi di query** |

> **Perché usare l'autenticazione senza chiave?** Le chiavi amministratore concedono accesso completo in scrittura al servizio Search e possono essere esposte tramite i `.env` file. Con RBAC viene usata invece la tua `az login` identità: lo stesso schema Entra ID senza chiave usato dai notebook del corso (tramite `AzureCliCredential` / `DefaultAzureCredential`). Vedi [Connettersi ad Azure AI Search usando i ruoli](https://learn.microsoft.com/azure/search/search-security-rbac).

Consulta la [guida alla configurazione di Azure AI Search](./AzureSearch.md) per esempi completi in Python e .NET per la creazione di indici.

## Configurazione aggiuntiva per i notebook che chiamano direttamente Azure OpenAI

La variante Azure OpenAI della lezione 2 e il notebook del messaggio di sistema della lezione 6 chiamano **Azure OpenAI** direttamente invece di passare attraverso un progetto Foundry. Imposta le seguenti variabili solo per gli esempi che le utilizzano; non sono necessarie per `*-python-agent-framework.ipynb`.

| Variabile | Dove trovarla |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portale di Azure → risorsa **Azure OpenAI** → **Chiavi ed endpoint** → Endpoint (ad es. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Il nome del modello distribuito (ad es. `gpt-5-mini`) che supporta l'API Responses |
| `AZURE_OPENAI_API_KEY` | Facoltativo — solo se usi l'autenticazione basata su chiave anziché `az login` / Entra ID |

> L'API Responses usa l'endpoint stabile `/openai/v1/` , quindi non è necessario alcun `api-version` . Accedi con `az login` per usare l'autenticazione Entra ID senza chiave.

## Provider alternativo: MiniMax (Compatibile con OpenAI)

[MiniMax](https://platform.minimaxi.com/) offre modelli con contesto esteso (fino a 204K token) tramite un'API compatibile con OpenAI. Poiché il `OpenAIChatClient` di Microsoft Agent Framework funziona con qualsiasi endpoint compatibile con OpenAI, puoi usare MiniMax come alternativa sostitutiva per le lezioni che utilizzano `OpenAIChatClient`.

Aggiungi queste variabili al tuo file `.env` :

| Variabile | Dove trovarla |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Piattaforma MiniMax](https://platform.minimaxi.com/) → Chiavi API |
| `MINIMAX_BASE_URL` | Usa `https://api.minimax.io/v1` (valore predefinito) |
| `MINIMAX_MODEL_ID` | Nome del modello da usare (ad es. `MiniMax-M3`) |

**Modelli di esempio**: `MiniMax-M3` (consigliato), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (risposte più rapide). I nomi dei modelli e la loro disponibilità possono cambiare nel tempo e l'accesso a un determinato modello può dipendere dal tuo account.

Gli esempi di codice che usano `OpenAIChatClient` (ad es., il flusso di prenotazione alberghiera della lezione 14) rileveranno e useranno automaticamente la configurazione MiniMax quando `MINIMAX_API_KEY` è impostato.

## Provider alternativo: Novita AI (Compatibile con OpenAI)

[Novita AI](https://novita.ai/llm-api) offre un'API compatibile con OpenAI per LLM open source e all'avanguardia (DeepSeek, Llama, Qwen e altri). Poiché il `OpenAIChatClient` di Microsoft Agent Framework funziona con qualsiasi endpoint compatibile con OpenAI, puoi usare Novita AI come alternativa sostitutiva ad Azure OpenAI o OpenAI.

Aggiungi queste variabili al tuo file `.env` :

| Variabile | Dove trovarla |
|----------|-----------------|
| `NOVITA_API_KEY` | [Dashboard di Novita AI](https://novita.ai/settings/key-management) → Chiavi API |
| `NOVITA_BASE_URL` | Usa `https://api.novita.ai/openai/v1` (valore predefinito) |
| `NOVITA_MODEL_ID` | Nome del modello da usare (ad es. `moonshotai/kimi-k3`) |

**Modelli di esempio**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI ospita anche molte altre famiglie di modelli open source (Llama, Qwen, GLM e altri) — consulta la [libreria di modelli di Novita AI](https://novita.ai/llm-api) per l'elenco aggiornato dei modelli disponibili e dei relativi ID.

Gli esempi attuali non utilizzano automaticamente le variabili `NOVITA_*` . Per usare Novita AI, passa esplicitamente questi valori quando crei `OpenAIChatClient` nell'esempio che stai eseguendo.

## Provider alternativo: Foundry Local (Esegui modelli sul dispositivo)

[Foundry Local](https://foundrylocal.ai) è un runtime leggero che scarica, gestisce e serve modelli linguistici **interamente sul tuo computer** tramite un'API compatibile con OpenAI — senza bisogno del cloud.

Poiché il `OpenAIChatClient` di Microsoft Agent Framework funziona con qualsiasi endpoint compatibile con OpenAI, Foundry Local è un'alternativa locale ad Azure OpenAI pronta all'uso.

**1. Installa Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Scarica ed esegui un modello** (in questo modo si avvia anche il servizio locale):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installa l'SDK Python** usato per caricare il modello e avviare l'endpoint locale:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Indirizza Microsoft Agent Framework al modello locale:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Nota:** Foundry Local espone un endpoint compatibile con OpenAI **Chat Completions** . Usalo per lo sviluppo locale e gli scenari offline. Per usufruire di tutte le funzionalità dell'API **Responses** comprese (conversazioni con stato e altro), usa Azure OpenAI o un progetto Microsoft Foundry.

## Configurazione aggiuntiva per la lezione 8 (Flusso di lavoro Bing Grounding)

L'esempio di flusso di lavoro condizionale della lezione 8 usa **Grounding con Bing Search**. Richiede una risorsa Bing separata e a pagamento, collegata al progetto Foundry, oltre a una distribuzione del modello che supporti lo strumento. Chiedi a un amministratore del progetto di predisporre e collegare la risorsa; gli utenti dei notebook, nell'uso quotidiano, devono solo disporre dell'autorizzazione per usare la connessione al progetto esistente. Consulta [Agenti di grounding con gli strumenti Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) per i passaggi di configurazione aggiornati.

Imposta questa variabile in `.env` se prevedi di eseguire l'esempio:

| Variabile | Dove trovarla |
|----------|-----------------|
| `BING_CONNECTION_ID` | Nel progetto Foundry, apri **Connessioni**, seleziona la connessione Bing Search e copia il relativo ID completo di connessione al progetto. Consulta la [guida alla configurazione di Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Risoluzione dei problemi

### Errori «Autenticazione non riuscita per il tenant» o AADSTS

Controlla la directory del progetto, quindi esegui `az login --tenant "<tenant-id>"` e seleziona di nuovo la relativa sottoscrizione. Se imposti `AZURE_TENANT_ID`, deve corrispondere. Completa eventuali richieste interattive di MFA o consenso. Se l'errore persiste, usa il codice AADSTS specifico per diagnosticarlo; creare una nuova directory non dà accesso al progetto esistente.

### Errore 401 o 403 PermissionDenied

Un **401** di solito significa che il servizio non ha accettato il token: controlla l'accesso, il tenant, l'endpoint del progetto e il pubblico del token in [Verifica la configurazione](#verify-your-setup). Un **403** dopo aver acquisito correttamente il token di solito significa che all'identità autenticata manca il ruolo **Foundry User** per quel progetto. Controlla l'assegnazione effettiva, l'ambito e i tempi di propagazione prima di riprovare. Una chiamata diretta al modello Azure OpenAI riuscita non dimostra di avere accesso a Foundry Agent Service.

### Il terminale funziona, ma il notebook no

In VS Code, usa **Seleziona kernel** per scegliere l'ambiente Python in cui hai installato `requirements.txt`. Se non sei sicuro, controlla `import sys; print(sys.executable)` nel notebook. Un terminale locale, un kernel remoto e un Codespace possono avere sessioni CLI diverse. Accedi dall'ambiente in cui viene eseguito il kernel, controlla che eventuali variabili di shell obsolete non sovrascrivano `.env`, riavvia il kernel e riesegui le celle dalla prima. L'account Azure di VS Code potrebbe essere diverso da `az account show`; questi notebook usano intenzionalmente quest'ultimo.

Se un altro esempio usa `DefaultAzureCredential`, [la sua catena di credenziali](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) può selezionare un'entità servizio configurata nell'ambiente, un'identità gestita o un'identità di VS Code memorizzata nella cache prima della CLI. Controlla quale identità dispone del ruolo nel progetto. Per un esercizio locale basato sulla CLI, usa `AzureCliCredential` anziché assegnare autorizzazioni a un'identità non prevista.

### La finestra di accesso non funziona su Windows o non si apre in remoto

Per un errore di Windows Web Account Manager (WAM) prova ad accedere tramite browser: esegui `az config set core.enable_broker_on_windows=false`, quindi `az login --tenant "<tenant-id>"`. Ripristina l'opzione `true` per riattivare WAM. Per Codespaces, SSH o un altro ambiente senza browser, esegui `az login --tenant "<tenant-id>" --use-device-code` **nel terminale remoto** e segui le istruzioni. Consulta [Accedere in modo interattivo con Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Errori di verifica del certificato SSL su macOS

Se usi macOS e riscontri un errore simile a:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Si tratta di un problema noto di Python su macOS, in cui i certificati SSL di sistema non vengono considerati attendibili automaticamente. Prova le seguenti soluzioni nell'ordine indicato:

**Opzione 1: esegui lo script Install Certificates di Python (consigliato)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opzione 2: installa e usa `truststore`**

```bash
pip install truststore
```

Poi aggiungi quanto segue all'inizio del notebook o dello script, prima di effettuare chiamate di rete:

```python
import truststore
truststore.inject_into_ssl()
```

## Hai incontrato un ostacolo?

Se riscontri problemi nell'esecuzione di questa configurazione, unisciti al nostro <a href="https://discord.gg/kzRShWzttr" target="_blank">server Discord della community Azure AI</a> oppure <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">apri una segnalazione</a>.

## Lezione successiva

Ora puoi eseguire il codice del corso. Buon apprendimento alla scoperta del mondo degli agenti IA! 

[Introduzione agli agenti IA e ai casi d'uso degli agenti](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->