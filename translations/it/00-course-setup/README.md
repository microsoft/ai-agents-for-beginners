# Configurazione del corso

## Introduzione

Questa lezione spiega come eseguire gli esempi di codice del corso.

## Entra in contatto con altri partecipanti e ricevi assistenza

Prima di clonare il repository, unisciti al [canale Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) per ricevere assistenza sulla configurazione, porre domande sul corso o entrare in contatto con altri partecipanti.

## Clona o crea un fork di questo repository

Per iniziare, clona o crea un fork del repository GitHub. Otterrai così una tua versione del materiale del corso, su cui potrai eseguire, testare e modificare il codice!

Puoi farlo facendo clic sul link per <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">creare un fork del repository</a>

Ora dovresti avere una tua versione del corso ottenuta tramite fork al seguente link:

![Repository ottenuto tramite fork](../../../translated_images/it/forked-repo.33f27ca1901baa6a.webp)

### Clone superficiale (consigliato per il workshop / Codespaces)

  >Il repository completo può essere grande (~3 GB) quando scarichi l'intera cronologia e tutti i file. Se partecipi solo al workshop o ti servono solo alcune cartelle delle lezioni, un clone superficiale (o un clone sparso) comporta un download molto più piccolo.

#### Clone superficiale rapido — cronologia minima, tutti i file

Sostituisci `<your-username>` nei comandi seguenti con l'URL del tuo fork (oppure con l'URL del repository originale, se preferisci).

Per clonare solo la cronologia del commit più recente (download ridotto):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Per clonare un ramo specifico:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clone parziale (sparso) — blob minimi e solo cartelle selezionate

Questo metodo usa il clone parziale e sparse-checkout (richiede Git 2.25+ ed è consigliata una versione moderna di Git che supporti il clone parziale):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Entra nella cartella del repository:

```bash
cd ai-agents-for-beginners
```

Specifica quindi le cartelle che desideri (l'esempio seguente mostra due cartelle):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Dopo aver clonato e verificato i file, se ti servono solo i file e vuoi liberare spazio (senza cronologia Git), elimina i metadati del repository (💀operazione irreversibile — perderai tutte le funzionalità di Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Uso di GitHub Codespaces (consigliato per evitare download locali di grandi dimensioni)

- Crea un nuovo Codespace per questo repository tramite l' [interfaccia di GitHub](https://github.com/codespaces).  

- Nel terminale del Codespace appena creato, esegui uno dei comandi di clone superficiale/clone sparso riportati sopra per portare nell'area di lavoro del Codespace solo le cartelle delle lezioni che ti servono.
- Facoltativo: dopo la clonazione in Codespaces, rimuovi .git per recuperare ulteriore spazio (vedi i comandi di rimozione sopra).
- Nota: se preferisci aprire il repository direttamente in Codespaces (senza un'ulteriore clonazione), tieni presente che Codespaces creerà l'ambiente devcontainer e potrebbe comunque allocare più risorse del necessario.

#### Suggerimenti

- Sostituisci sempre l'URL di clonazione con quello del tuo fork se vuoi modificare/eseguire commit.
- Se in seguito ti serviranno più file o una cronologia più completa, puoi recuperarli oppure modificare sparse-checkout per includere altre cartelle.

## Esecuzione del codice

Questo corso offre una serie di notebook Jupyter che puoi eseguire per acquisire esperienza pratica nella creazione di agenti IA.

I notebook Foundry usano **Microsoft Agent Framework (MAF)**. `FoundryChatClient` invia richieste alla **Responses API del tuo progetto Foundry**. L'agente e i suoi strumenti Python vengono eseguiti nel kernel; la chiamata a `as_agent()` non pubblica un agente ospitato.

Le istruzioni seguenti si applicano ai notebook `*-python-agent-framework.ipynb` . Altri esempi Python, inclusi i notebook separati per Azure OpenAI e i modelli locali, hanno prerequisiti propri.

## Requisiti

- Python 3.12+
  - **NOTA**: Se non hai installato Python3.12, assicurati di installarlo. Crea quindi il tuo venv usando python3.12 per assicurarti che vengano installate le versioni corrette dal file requirements.txt.
  
    >Esempio

    Crea la directory venv di Python:

    ```bash
    python -m venv venv
    ```

    Attiva quindi l'ambiente venv per:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: per gli esempi di codice che usano .NET, assicurati di installare [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) o una versione successiva. Verifica quindi la versione di .NET SDK installata:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Necessaria per l'autenticazione. Installala da [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Sottoscrizione Azure** — Per accedere a Microsoft Foundry e Microsoft Foundry Agent Service.
- **Progetto Microsoft Foundry** — Un progetto con un modello distribuito (ad esempio, `gpt-5-mini`). Vedi il [passaggio 1](#step-1-create-a-microsoft-foundry-project) di seguito.

Abbiamo incluso un file `requirements.txt` nella directory principale di questo repository che contiene tutti i pacchetti Python necessari per eseguire gli esempi di codice.

Puoi installarli eseguendo il seguente comando nel terminale dalla directory principale del repository:

```bash
pip install -r requirements.txt
```

Consigliamo di creare un ambiente virtuale Python per evitare conflitti e problemi.

## Configurazione di VSCode

Assicurati di usare la versione corretta di Python in VSCode.

![immagine](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurazione di Microsoft Foundry e Microsoft Foundry Agent Service

### Passaggio 1: crea un progetto Microsoft Foundry

Per eseguire i notebook ti serve un **progetto** Microsoft Foundry con un modello distribuito. Se hai già accesso a un progetto, passa al passaggio 2. Altrimenti, crea il progetto nell'esperienza corrente di Microsoft Foundry; non è necessario un hub.

1. Vai su [ai.azure.com](https://ai.azure.com) e accedi con il tuo account Azure.
2. Seleziona **Create project** e segui le istruzioni per creare il progetto.
3. Nel progetto, vai su **Build** → **Models**, seleziona un modello supportato e distribuiscilo.

### Passaggio 2: recupera l'endpoint del progetto e il nome della distribuzione del modello

Dal tuo progetto nel portale Microsoft Foundry:

- **Endpoint del progetto** — Vai alla pagina **Overview** e copia l'URL dell'endpoint.

![Stringa di connessione del progetto](../../../translated_images/it/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nome della distribuzione del modello** — Vai su **Build** → **Models**, seleziona il modello distribuito e annota il nome della sua distribuzione.

### Passaggio 3: accedi ad Azure con `az login`

Esegui `az login` in un terminale **sul computer o nel Codespace che esegue il kernel Jupyter**. Scegli la sottoscrizione che contiene il progetto del passaggio 1.

#### Account Microsoft personali

Un account Microsoft personale (come `@hotmail.com` o `@outlook.com`) con una sottoscrizione Azure gratuita o con pagamento in base al consumo può usare questi notebook. Non **è** necessario un account aziendale o dell'istituto di istruzione né un nuovo tenant. La sottoscrizione è già associata a un tenant Microsoft Entra, spesso chiamato **Default Directory**. Sono comunque necessari una distribuzione del modello e una quota disponibili; le chiamate al modello possono comportare costi.

Nel portale Azure, passa alla directory che contiene la tua sottoscrizione e copia **Microsoft Entra ID → Overview → Tenant ID**. Se nella CLI è già selezionata la sottoscrizione corretta, `az account show --query tenantId -o tsv` restituisce lo stesso ID. Sostituisci i segnaposto seguenti (incluse le parentesi angolari):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Perché `az login`?** Questi notebook usano `AzureCliCredential` e quindi utilizzano l'identità della CLI che hai scelto, non un altro account memorizzato nella cache dell'editor. Non è richiesta una chiave API del modello. Normalmente **non** si passa `--scope`: l'SDK richiede un token per il servizio. Se la CLI ti chiede esplicitamente di accedere di nuovo per l'audience Foundry, usa `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Mantieni il prefisso `https://` .

#### Concedi al partecipante l'accesso al progetto

Per eseguire questi notebook su una distribuzione esistente, usa **Foundry User** (in precedenza **Azure AI User**) sul **progetto Foundry**, oppure autorizzazioni equivalenti sul piano dati ereditate dalla risorsa padre. Questo ruolo consente l'inferenza nel progetto e la creazione di agenti. L'autorizzazione a visualizzare o gestire la risorsa Azure non concede di per sé l'accesso al piano dati. La creazione di un progetto e la distribuzione di un modello nel passaggio 1 sono attività amministrative separate.

In **Access control (IAM)**, del progetto, verifica l'accesso del partecipante prima di aggiungere un ruolo. Se necessario, chiedi a qualcuno autorizzato ad assegnare ruoli in quell'ambito (ad esempio un **Owner** in tale ambito) di eseguire il comando seguente. Usa l' **ID oggetto utente del partecipante nel tenant del progetto**, non il suo indirizzo email, l'ID tenant o l'ID sottoscrizione. Il partecipante può ottenerlo dopo l'accesso con `az ad signed-in-user show --query id -o tsv`. Copia l' **ID risorsa** (che termina con `/accounts/<account>/projects/<project>`) Azure completo del progetto dalle sue proprietà nel portale; **non** è l'endpoint HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Questo è l'ID ruolo stabile consigliato in [Microsoft Learn: controllo degli accessi in base al ruolo per Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Attendi alcuni minuti affinché la nuova assegnazione abbia effetto.

### Passaggio 4: crea il file `.env` personale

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
| `AZURE_AI_PROJECT_ENDPOINT` | Portale Foundry → il tuo progetto → pagina **Overview** del progetto |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portale Foundry → **Build** → **Models** → nome della distribuzione del modello distribuito |
| `AZURE_TENANT_ID` (facoltativo) | Impostalo sull'ID tenant del passaggio 3 per vincolare le richieste di token alla directory del progetto. Lascialo non impostato per usare la directory attiva della CLI. |

Questo è tutto per la maggior parte delle lezioni! I notebook si autenticheranno automaticamente tramite la sessione `az login` .

### Passaggio 5: installa le dipendenze Python

```bash
pip install -r requirements.txt
```

Esegui questo comando nell'ambiente virtuale creato in precedenza, quindi seleziona tale ambiente come kernel Jupyter del notebook.

### Verifica la configurazione

- [ ] Esegui `az account show` nell'ambiente del kernel. Confronta `tenantId` e la sottoscrizione `id` con la directory e la sottoscrizione indicate per il progetto Foundry nel portale Azure.
- [ ] Esegui `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Una data e ora indica che Entra ha emesso un token Foundry; la query evita di stampare il token stesso. Questo **non** verifica le autorizzazioni del progetto.
- [ ] Apri la risorsa Foundry e il progetto di quella sottoscrizione. Confronta il relativo **Overview → Project endpoint** con `AZURE_AI_PROJECT_ENDPOINT` nel tuo `.env`, includendo il nome host dell'account e `/api/projects/<project-name>`. Verifica il nome della distribuzione nello stesso progetto. Il solo URL non identifica la sottoscrizione o il tenant.
- [ ] Dopo `az login`, `az account set` o una modifica a `.env` , riavvia il kernel Jupyter, quindi esegui il notebook dalla prima cella. I controlli preliminari verificano la configurazione e l'acquisizione del token; la prima esecuzione dell'agente verifica l'accesso al servizio. Non condividere token o output dell'account non oscurati quando chiedi aiuto.

## Configurazione facoltativa: Foundry IQ (Azure AI Search; lezioni 5 e 16)

Le lezioni 5 e 16 usano per impostazione predefinita una **knowledge base in memoria** . La lezione 5 non contatta mai un servizio Search. La lezione 16 passa a un indice esistente solo quando **entrambe le variabili** `AZURE_SEARCH_SERVICE_ENDPOINT` e `AZURE_SEARCH_API_KEY` sono impostate. Si limita a interrogare l'indice, quindi usa una **chiave di query**, non una chiave amministratore. Consulta i [prerequisiti della lezione 16](../16-deploying-scalable-agents/README.md#prerequisites) per i campi dell'indice.

I passaggi RBAC seguenti si applicano alla guida separata per la creazione dell'indice e al tuo codice. Saltali per i notebook delle lezioni: non abilitano Search senza chiave nella lezione 16.

1. **Abilita l'accesso basato sui ruoli** nel tuo servizio di ricerca:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Assegnati i ruoli necessari** (creazione/caricamento di indici e query):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Aggiungi l'endpoint** al tuo file `.env` :

| Variabile | Dove trovarla |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portale Azure → la tua risorsa **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Per l'integrazione facoltativa della lezione 16: portale Azure → il tuo servizio di ricerca → **Settings** → **Keys** → **Manage query keys** |

> **Perché senza chiave?** Le chiavi amministratore concedono pieno accesso in scrittura al servizio di ricerca e possono essere divulgate tramite i file `.env` . Con RBAC viene invece usata la tua identità `az login` — lo stesso schema Entra ID senza chiave usato dai notebook del corso (tramite `AzureCliCredential` / `DefaultAzureCredential`). Vedi [Connettersi ad Azure AI Search usando i ruoli](https://learn.microsoft.com/azure/search/search-security-rbac).

Consulta la [guida alla configurazione di Azure AI Search](./AzureSearch.md) per esempi completi di creazione di indici in Python e .NET.

## Configurazione aggiuntiva per i notebook che chiamano direttamente Azure OpenAI

La variante Azure OpenAI della Lezione 2 e il notebook sui messaggi di sistema della Lezione 6 chiamano direttamente **Azure OpenAI** invece di passare attraverso un progetto Foundry. Imposta le variabili seguenti solo per gli esempi che le utilizzano; non sono richieste per `*-python-agent-framework.ipynb`.

| Variabile | Dove trovarla |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portale di Azure → la tua risorsa **Azure OpenAI** → **Chiavi ed endpoint** → Endpoint (ad es. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Nome del modello distribuito (ad es. `gpt-5-mini`) che supporta l'API Responses |
| `AZURE_OPENAI_API_KEY` | Facoltativa — solo se usi l'autenticazione basata su chiave invece di `az login` / Entra ID |

> L'API Responses usa l'endpoint stabile `/openai/v1/`, quindi non è necessario `api-version`. Accedi con `az login` per usare l'autenticazione Entra ID senza chiave.

## Provider alternativo: MiniMax (compatibile con OpenAI)

[MiniMax](https://platform.minimaxi.com/) fornisce modelli con un contesto ampio (fino a 204K token) tramite un'API compatibile con OpenAI. Poiché `OpenAIChatClient` di Microsoft Agent Framework funziona con qualsiasi endpoint compatibile con OpenAI, puoi usare MiniMax come alternativa immediata per le lezioni che utilizzano `OpenAIChatClient`.

Aggiungi queste variabili al tuo file `.env`:

| Variabile | Dove trovarla |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Piattaforma MiniMax](https://platform.minimaxi.com/) → Chiavi API |
| `MINIMAX_BASE_URL` | Usa `https://api.minimax.io/v1` (valore predefinito) |
| `MINIMAX_MODEL_ID` | Nome del modello da usare (ad es. `MiniMax-M3`) |

**Modelli di esempio**: `MiniMax-M3` (consigliato), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (risposte più rapide). I nomi e la disponibilità dei modelli possono cambiare nel tempo e l'accesso a un determinato modello può dipendere dal tuo account.

Gli esempi di codice che utilizzano `OpenAIChatClient` (ad es. il flusso di prenotazione alberghiera della Lezione 14) rileveranno e useranno automaticamente la configurazione MiniMax quando è impostato `MINIMAX_API_KEY`.

## Provider alternativo: Novita AI (compatibile con OpenAI)

[Novita AI](https://novita.ai/llm-api) fornisce un'API compatibile con OpenAI per LLM open source e di frontiera (DeepSeek, Llama, Qwen e altri). Poiché `OpenAIChatClient` di Microsoft Agent Framework funziona con qualsiasi endpoint compatibile con OpenAI, puoi usare Novita AI come alternativa immediata ad Azure OpenAI o OpenAI.

Aggiungi queste variabili al tuo file `.env`:

| Variabile | Dove trovarla |
|----------|-----------------|
| `NOVITA_API_KEY` | [Dashboard Novita AI](https://novita.ai/settings/key-management) → Chiavi API |
| `NOVITA_BASE_URL` | Usa `https://api.novita.ai/openai/v1` (valore predefinito) |
| `NOVITA_MODEL_ID` | Nome del modello da usare (ad es. `moonshotai/kimi-k3`) |

**Modelli di esempio**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI ospita anche molte altre famiglie di modelli open source (Llama, Qwen, GLM e altre): consulta la [libreria di modelli Novita AI](https://novita.ai/llm-api) per l'elenco aggiornato dei modelli disponibili e i relativi ID.

Gli esempi attuali non utilizzano automaticamente le variabili `NOVITA_*`. Per usare Novita AI, passa esplicitamente questi valori quando crei `OpenAIChatClient` nell'esempio che stai eseguendo.

## Provider alternativo: Foundry Local (esegui i modelli sul dispositivo)

[Foundry Local](https://foundrylocal.ai) è un runtime leggero che scarica, gestisce e distribuisce modelli linguistici **interamente sul tuo computer** tramite un'API compatibile con OpenAI: non è necessario il cloud.

Poiché `OpenAIChatClient` di Microsoft Agent Framework funziona con qualsiasi endpoint compatibile con OpenAI, Foundry Local è un'alternativa locale immediata ad Azure OpenAI.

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

> **Nota:** Foundry Local espone un endpoint **Chat Completions** compatibile con OpenAI. Usalo per lo sviluppo locale e gli scenari offline. Per l'intero set di funzionalità dell'API **Responses** (conversazioni con stato e così via), usa Azure OpenAI o un progetto Microsoft Foundry.

## Configurazione aggiuntiva per la Lezione 8 (flusso Grounding con Bing)

L'esempio di flusso condizionale della Lezione 8 usa **Grounding con Bing Search**. Richiede una risorsa Bing separata a pagamento, connessa al progetto Foundry, oltre a una distribuzione del modello che supporti lo strumento. Chiedi a un amministratore del progetto di predisporre e connettere la risorsa; gli utenti abituali dei notebook hanno solo bisogno dell'autorizzazione per usare la connessione esistente al progetto. Consulta [Agenti Grounding con gli strumenti Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) per le istruzioni di configurazione aggiornate.

Imposta questa variabile in `.env` se prevedi di eseguire l'esempio:

| Variabile | Dove trovarla |
|----------|-----------------|
| `BING_CONNECTION_ID` | Nel progetto Foundry, apri **Connessioni**, seleziona la connessione Bing Search e copia l'ID completo della connessione al progetto. Consulta la [guida alla configurazione di Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Risoluzione dei problemi

### “Autenticazione non riuscita per il tenant” o errori AADSTS

Controlla la directory del progetto, quindi esegui `az login --tenant "<tenant-id>"` e seleziona di nuovo la relativa sottoscrizione. Se hai impostato `AZURE_TENANT_ID`, deve corrispondere. Completa eventuali richieste interattive di MFA o consenso. Se l'errore persiste, usa il codice AADSTS specifico per diagnosticarlo; la creazione di una nuova directory non concede l'accesso al progetto esistente.

### 401 o 403 PermissionDenied

Un **401** di solito indica che il servizio non ha accettato il token: controlla l'accesso, il tenant, l'endpoint del progetto e il pubblico del token in [Verifica la configurazione](#verify-your-setup). Un **403** dopo l'acquisizione corretta del token di solito indica che all'entità che ha effettuato l'accesso manca il ruolo **Foundry User** per quel progetto. Controlla l'assegnazione effettiva, l'ambito e il tempo di propagazione prima di riprovare. Una chiamata diretta riuscita a un modello Azure OpenAI non dimostra l'accesso a Foundry Agent Service.

### Il terminale funziona, ma il notebook no

In VS Code, usa **Seleziona kernel** per scegliere l'ambiente Python in cui hai installato `requirements.txt`. Se hai dubbi, controlla `import sys; print(sys.executable)` nel notebook. Un terminale locale, un kernel remoto e un Codespace possono avere sessioni CLI diverse. Accedi dove viene eseguito il kernel, verifica che non ci siano variabili di shell obsolete che sovrascrivono `.env`, riavvia il kernel e riesegui le celle dalla prima. L'account Azure di VS Code potrebbe essere diverso da `az account show`; questi notebook usano intenzionalmente quest'ultimo.

Se un altro esempio usa `DefaultAzureCredential`, [la relativa catena di credenziali](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) può selezionare un'entità servizio configurata nell'ambiente, un'identità gestita o un'identità VS Code memorizzata nella cache prima della CLI. Controlla quale identità ha il ruolo nel progetto. Per un esercizio locale basato sulla CLI, usa `AzureCliCredential` invece di assegnare autorizzazioni a un'identità non prevista.

### La finestra di accesso non funziona su Windows o non si apre da remoto

In caso di errore di Windows Web Account Manager (WAM), prova ad accedere tramite browser: esegui `az config set core.enable_broker_on_windows=false`, quindi `az login --tenant "<tenant-id>"`. Reimposta l'opzione su `true` per ripristinare WAM. Per Codespaces, SSH o un altro ambiente senza browser, esegui `az login --tenant "<tenant-id>" --use-device-code` **nel terminale remoto** e segui le istruzioni. Consulta [Accesso interattivo all'interfaccia della riga di comando di Azure](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Errori di verifica del certificato SSL su macOS

Se usi macOS e riscontri un errore simile a:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Si tratta di un problema noto di Python su macOS, dove i certificati SSL di sistema non vengono considerati attendibili automaticamente. Prova le soluzioni seguenti nell'ordine indicato:

**Opzione 1: esegui lo script di Python per installare i certificati (consigliato)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opzione 2: installa e usa `truststore`**

```bash
pip install truststore
```

Aggiungi quindi quanto segue all'inizio del notebook o dello script, prima di effettuare chiamate di rete:

```python
import truststore
truststore.inject_into_ssl()
```

## Hai bisogno di aiuto?

In caso di problemi durante l'esecuzione di questa configurazione, entra nel nostro <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord della community Azure AI</a> oppure <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">segnala un problema</a>.

## Lezione successiva

Ora puoi eseguire il codice del corso. Buon apprendimento nel mondo degli agenti IA! 

[Introduzione agli agenti IA e ai casi d'uso degli agenti](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->