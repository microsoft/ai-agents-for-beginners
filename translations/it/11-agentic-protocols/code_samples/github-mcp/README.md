# Esempio di server MCP di Github

## Descrizione

Questa demo è stata creata per l'AI Agents Hackathon organizzato da Microsoft Reactor.

Gli strumenti vengono utilizzati per consigliare progetti per hackathon in base ai repository Github dell'utente.
Questo avviene tramite:

1. **Agente Github** - Utilizza il server MCP di Github per recuperare i repository e le relative informazioni.
2. **Agente Hackathon** - Utilizza i dati dell'agente Github per ideare progetti creativi per hackathon, basati sui progetti, sui linguaggi utilizzati dall'utente e sui percorsi tematici dell'AI Agents Hackathon.
3. **Agente Eventi** - In base ai suggerimenti dell'agente Hackathon, l'agente Eventi consiglia eventi pertinenti della serie AI Agent Hackathon.
## Esecuzione del codice 

### Installazione delle dipendenze

Questa interfaccia utente Chainlit opzionale utilizza l'integrazione MCP integrata di Chainlit. Chainlit
2.12.0 attualmente richiede `mcp<2`, mentre gli altri esempi MCP del corso utilizzano
MCP SDK 2.3.0. Mantieni questa demo nel suo ambiente virtuale:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variabili d'ambiente

Questa demo utilizza Microsoft Agent Framework, Azure OpenAI Service, il server MCP di Github e Azure AI Search.

Assicurati di aver impostato le variabili d'ambiente corrette per utilizzare questi strumenti:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Esecuzione del server Chainlit

Per connettersi al server MCP, questa demo utilizza Chainlit come interfaccia di chat. 

Per avviare il server, esegui il seguente comando nel terminale:

```bash
chainlit run app.py -w
```

Questo dovrebbe avviare il server Chainlit su `localhost:8000` e popolare l'indice Azure AI Search con il contenuto `event-descriptions.md`. 

## Connessione al server MCP

Per connetterti al server MCP di Github, seleziona l'icona «spina» sotto la casella di chat «Scrivi qui il tuo messaggio..»:

![Connessione MCP](../../../../../translated_images/it/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Da qui puoi fare clic su «Connetti un MCP» per aggiungere il comando di connessione al server MCP di Github:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Sostituisci "[YOUR PERSONAL ACCESS TOKEN]" con il tuo token di accesso personale effettivo. 

Dopo la connessione, dovresti vedere un (1) accanto all'icona della spina, a conferma che la connessione è attiva. In caso contrario, prova a riavviare il server Chainlit con `chainlit run app.py -w`.

## Utilizzo della demo 

Per avviare il flusso di lavoro degli agenti che consigliano progetti per hackathon, puoi scrivere un messaggio come: 

"Consiglia progetti per hackathon per l'utente Github koreyspace"

L'agente Router analizzerà la tua richiesta e determinerà quale combinazione di agenti (GitHub, Hackathon ed Eventi) è più adatta a gestire la tua richiesta. Gli agenti collaborano per fornire consigli completi basati sull'analisi dei repository GitHub, sull'ideazione di progetti e su eventi tecnologici pertinenti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->