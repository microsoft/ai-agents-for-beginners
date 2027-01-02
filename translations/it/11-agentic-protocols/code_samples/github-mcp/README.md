# Esempio di server MCP di Github

## Descrizione

Questa demo è stata creata per l'hackathon AI Agents ospitato da Microsoft Reactor.

Lo strumento viene usato per consigliare progetti per l'hackathon sulla base dei repository Github di un utente.
Questo avviene così:

1. **Agente Github** - Usa il server MCP di Github per recuperare i repository e le relative informazioni.
2. **Agente Hackathon** - Prende i dati dall'agente Github e propone idee creative per progetti per l'hackathon, basandosi sui progetti, sui linguaggi usati dall'utente e sui temi dell'hackathon AI Agents.
3. **Agente Eventi** - In base ai suggerimenti dell'agente Hackathon, l'agente Eventi consiglierà eventi pertinenti della serie AI Agent Hackathon.
## Esecuzione del codice 

### Installazione delle dipendenze

Questa interfaccia utente Chainlit opzionale usa l'integrazione MCP integrata di Chainlit. Chainlit
2.12.0 attualmente richiede `mcp<2`, mentre gli altri esempi MCP del corso usano
l'SDK MCP 2.3.0. Esegui questa demo nel suo ambiente virtuale dedicato:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variabili di ambiente

Questa demo usa Microsoft Agent Framework, Azure OpenAI Service, il server MCP di Github e Azure AI Search.

Assicurati di aver impostato le variabili di ambiente corrette per usare questi strumenti:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Esecuzione del server Chainlit

Per connettersi al server MCP, questa demo usa Chainlit come interfaccia di chat. 

Per avviare il server, esegui il seguente comando nel terminale:

```bash
chainlit run app.py -w
```

Questo dovrebbe avviare il server Chainlit su `localhost:8000` e anche popolare l'indice di Azure AI Search con il `event-descriptions.md` contenuto. 

## Connessione al server MCP

Per connetterti al server MCP di Github, seleziona l'icona della «spina» sotto la casella di chat «Scrivi qui il tuo messaggio..»:

![Connessione MCP](../../../../../translated_images/it/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Da lì, puoi fare clic su «Connetti un MCP» per aggiungere il comando di connessione al server MCP di Github:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Sostituisci «[YOUR PERSONAL ACCESS TOKEN]» con il tuo token di accesso personale. 

Dopo la connessione, dovresti vedere un (1) accanto all'icona della spina per confermare che la connessione è attiva. In caso contrario, prova a riavviare il server chainlit con `chainlit run app.py -w`.

## Uso della demo 

Per avviare il flusso di lavoro dell'agente che consiglia progetti per l'hackathon, puoi scrivere un messaggio come: 

«Consiglia progetti per l'hackathon per l'utente Github koreyspace»

L'agente Router analizzerà la tua richiesta e determinerà quale combinazione di agenti (GitHub, Hackathon ed Eventi) è più adatta a gestire la tua richiesta. Gli agenti collaborano per fornire consigli completi basati sull'analisi dei repository GitHub, sulla generazione di idee per progetti e su eventi tecnologici pertinenti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->