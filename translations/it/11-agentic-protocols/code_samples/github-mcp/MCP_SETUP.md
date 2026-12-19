# Guida all’integrazione del server MCP

## Prerequisiti
- Node.js installato (versione 14 o superiore)
- gestore di pacchetti npm
- ambiente Python con le dipendenze richieste

## Procedura di configurazione

1. **Installare il pacchetto del server MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Avviare il server MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Il server dovrebbe avviarsi e visualizzare un URL di connessione.

3. **Verificare la connessione**
   - Cerca l’icona della spina (🔌) nell’interfaccia di Chainlit
   - Dovrebbe apparire un numero (1) accanto all’icona della spina, a indicare che la connessione è riuscita
   - La console dovrebbe mostrare: "GitHub plugin setup completed successfully" (insieme ad altre righe di stato)

## Risoluzione dei problemi

### Problemi comuni

1. **Conflitto di porte**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Soluzione: modifica la porta usando:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problemi di autenticazione**
   - Assicurati che le credenziali GitHub siano configurate correttamente
   - Controlla che il file .env contenga i token richiesti
   - Verifica l’accesso all’API di GitHub

3. **Connessione non riuscita**
   - Verifica che il server sia in esecuzione sulla porta prevista
   - Controlla le impostazioni del firewall
   - Verifica che nell’ambiente Python siano installati i pacchetti richiesti

## Verifica della connessione

Il server MCP è connesso correttamente quando:
1. La console mostra "GitHub plugin setup completed successfully"
2. I log di connessione mostrano "✓ MCP Connection Status: Active"
3. I comandi GitHub funzionano nell’interfaccia della chat

## Variabili d’ambiente

Obbligatorie nel file .env:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Test della connessione

Invia questo messaggio di prova nella chat:
```
Show me the repositories for username: [GitHub Username]
```
Una risposta corretta mostrerà le informazioni sul repository.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->