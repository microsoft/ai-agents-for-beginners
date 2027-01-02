---
name: testing-course-samples
description: Usare quando viene richiesto di convalidare, testare, eseguire test di
  verifica o eseguire i notebook e gli esempi di codice del corso con una configurazione
  attiva di Microsoft Foundry / Azure OpenAI. Copre la configurazione dell'ambiente
  (.env, az login, pacchetti), lo script di esecuzione scripts/validate-notebooks.ps1,
  l'interpretazione dei risultati PASS/FAIL e le lezioni che necessitano di risorse
  aggiuntive (Azure AI Search, GitHub MCP, Foundry Local, Playwright).
---
# Testare gli esempi del corso

Verifica che i notebook delle lezioni e gli esempi di codice vengano eseguiti con un ambiente attivo
Microsoft Foundry / con configurazione Azure OpenAI. Il repository include un runner in
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) che
esegue ogni notebook Python senza interfaccia e stampa una matrice PASS/FAIL.

## Quando usarlo
- "Convalida tutti i notebook / gli esempi con la mia sottoscrizione Azure."
- "Esegui un test rapido del corso dopo aver aggiornato i pacchetti o modificato i modelli."
- "Quali lezioni superano / o falliscono nei test dal vivo?"

Non **utilizzare** per l'azione GitHub AI Smoke Test (che convalida gli agenti *distribuiti e ospitati — vedi*
consulta [`tests/README.md`](../../../tests/README.md)). Questa competenza
esegue i notebook localmente.

## Prerequisiti (da controllare prima)
Prima di avviare Python o installare le dipendenze, esamina il runner e il
contenuto di ogni notebook che intendi eseguire. Usa `-List` per visualizzare in anteprima la selezione
senza avviare Python. Non eseguire branch PR non esaminati o cloni manomessi
in un ambiente con credenziali.

1. **Python 3.12+** con le dipendenze del corso: `python -m pip install -r requirements.txt`
   più l'esecutore: `python -m pip install nbconvert ipykernel`.
2. **`.env` nella radice del repository** (copia da [`.env.example`](../../../../../.env.example)) con almeno:
   - `AZURE_AI_PROJECT_ENDPOINT` — endpoint del progetto Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — una distribuzione non deprecata (ad es. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) e `AZURE_OPENAI_DEPLOYMENT`
     per le lezioni che chiamano direttamente Azure OpenAI (Lezione 06, 02-azure-openai, passaggio di consegne 14/con intervento umano).
3. **`az login`** completate: gli esempi si autenticano con `AzureCliCredential` (Entra ID, senza chiave).
4. Verifica che la distribuzione del modello esista:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Esecuzione della convalida
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
L'esecuzione fallisce in modo sicuro in assenza di `-TrustSelectedNotebooks` e di una selezione
(`-Filter`, `-Only`, oppure `-All`). `-All` non possono essere combinati con i filtri di selezione.
I filtri sono selettori di comodità, non limiti di sicurezza; i caratteri jolly ampi possono
includere notebook aggiunti di recente. Esamina i contenuti selezionati, non solo i nomi dei file.

La conferma di fiducia **non è una sandbox,**, un controllo della firma né una garanzia che
il codice del notebook sia sicuro. Il codice del notebook viene eseguito con i privilegi dell'utente e può accedere
ai file leggibili (inclusi `.env`), alle variabili d'ambiente ereditate, alle risorse di rete
e alle credenziali Azure disponibili. Un notebook tracciato o un albero Git pulito
non garantisce affidabilità. Un runner modificato in modo malevolo può rimuovere il proprio blocco.
Usa un runner affidabile e un isolamento applicato separatamente, senza credenziali né
mount sensibili se devi esaminare o eseguire codice realmente non attendibile.

Lo script scrive copie eseguite, log per notebook e `results.json` in
`$env:TEMP\aiab-nbval` e termina con il numero di errori.

Gli errori temporanei (limiti di frequenza HTTP 429 su sottoscrizioni condivise, un occasionale
`AzureCliCredential` problema con il token o un timeout) vengono ritentati automaticamente
(`-Retries`, valore predefinito 2, con `-RetryDelaySeconds` backoff, valore predefinito 20). Se una
distribuzione del modello restituisce spesso 429, controlla la quota GlobalStandard
TPM (`az cognitiveservices usage list -l <region>`) — aumentare la capacità di una singola
distribuzione *della sottoscrizione* è esaurita.

## Interpretazione dei risultati
- `PASS` — il notebook è stato eseguito dall'inizio alla fine senza errori nelle celle.
- `FAIL` — viene mostrata la prima `*Error` / `*Exception` riga; apri il corrispondente
  `log_*.txt` nella directory di output per la traccia completa.
- Il fallimento di un singolo notebook è limitato da `-Timeout` (per cella), quindi una cella bloccata
  con intervento umano viene segnalata come `StdinNotImplementedError` anziché bloccarsi.

## Lezioni che richiedono risorse aggiuntive (previste come fallite senza di esse)
| Lezione | Requisito aggiuntivo |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, chiave) — dispone di un percorso di fallback in memoria |
| 11 MCP / GitHub | server GitHub MCP + PAT |
| 13 memoria (cognee) | `cognee` configurato con un provider di modelli |
| 15 browser-use | browser Playwright installati (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 agente locale | runtime Foundry Local + un modello Qwen scaricato (sul dispositivo, senza cloud) |
| `*-dotnet-*` notebook | kernel .NET Interactive (esclusi per impostazione predefinita; usa `-IncludeDotnet`) |

## Resoconto
Riassumi in una tabella PASS/FAIL raggruppata per lezione. Separa le regressioni reali
(del codice/dai bug di configurazione da correggere) dalle lacune dell'ambiente (Search mancante/Foundry Local/PAT),
e cita quello `log_*.txt` che fallisce per ogni errore reale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->