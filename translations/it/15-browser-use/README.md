# Creazione di agenti per l'uso del computer (CUA)

Gli agenti per l'uso del computer possono interagire con i siti web proprio come farebbe una persona: aprendo un browser, esaminando la pagina e scegliendo l'azione migliore in base a ciò che vedono. In questa lezione creerai un agente di automazione del browser che cerca su Airbnb, estrae dati strutturati sugli alloggi e individua il soggiorno più economico a Stoccolma.

La lezione combina Browser-Use per la navigazione basata sull'IA, Playwright e Chrome DevTools Protocol (CDP) per controllare il browser, Azure OpenAI per il ragionamento basato sulla visione e Pydantic per l'estrazione strutturata.

## Introduzione

Questa lezione tratterà i seguenti argomenti:

- Capire quando gli agenti per l'uso del computer sono più adatti dell'automazione basata esclusivamente su API
- Combinare Browser-Use con Playwright e CDP per una gestione affidabile del ciclo di vita del browser
- Usare la visione di Azure OpenAI e l'output strutturato di Pydantic per estrarre dati sugli alloggi da pagine web dinamiche
- Decidere quando usare un flusso di lavoro di automazione del browser basato prima sull'agente, prima sull'attore o ibrido

## Obiettivi di apprendimento

Al termine di questa lezione, saprai come:

- Configurare Browser-Use con Azure OpenAI e Playwright
- Creare un flusso di lavoro di automazione del browser che naviga in un sito web reale e gestisce elementi dinamici dell'interfaccia utente
- Estrarre risultati tipizzati dai contenuti visibili della pagina e trasformarli in logica aziendale a valle
- Scegliere tra i modelli agente e attore in base alla prevedibilità dell'attività nel browser

## Esempio di codice

Questa lezione include un tutorial in un notebook:

- [15-browser-user.ipynb](./15-browser-user.ipynb): avvia una sessione di Chrome tramite CDP, cerca alloggi a Stoccolma su Airbnb, ne estrae i prezzi usando la visione di Browser-Use e restituisce l'opzione più economica sotto forma di dati strutturati.

## Prerequisiti

- Python 3.12 o versione successiva
- Distribuzione di Azure OpenAI configurata nel tuo ambiente
- Chrome o Chromium installato localmente
- Dipendenze di Playwright installate
- Conoscenze di base di Python asincrono

## Configurazione

Installa i pacchetti usati nel notebook:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Imposta le variabili di ambiente di Azure OpenAI usate dal notebook:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Panoramica dell'architettura

Il notebook illustra un flusso di lavoro ibrido di automazione del browser:

1. Chrome si avvia con CDP abilitato, così Playwright e Browser-Use possono condividere la stessa sessione del browser.
2. Un agente Browser-Use gestisce attività di navigazione aperte, come aprire Airbnb, chiudere i popup e cercare a Stoccolma.
3. La pagina attiva viene esaminata usando uno schema Pydantic strutturato per estrarre titoli degli alloggi, prezzi per notte, valutazioni e URL.
4. La logica Python confronta gli alloggi estratti e mette in evidenza il risultato più economico.

Questo approccio conserva la flessibilità del ragionamento basato sulla visione, uno dei punti di forza di Browser-Use, offrendoti al contempo un controllo deterministico del browser quando serve.

## Punti chiave e best practice

### Quando usare un agente o un attore

| Scenario | Usa l'agente | Usa l'attore |
|----------|-----------|-----------|
| Layout dinamici | Sì, l'IA può adattarsi ai cambiamenti della pagina | No, i selettori fragili possono smettere di funzionare |
| Struttura nota | No, un agente è più lento del controllo diretto | Sì, veloce e preciso |
| Individuazione degli elementi | Sì, il linguaggio naturale funziona bene | No, sono necessari selettori esatti |
| Controllo dei tempi | No, meno prevedibile | Sì, controllo completo delle attese e dei nuovi tentativi |
| Flussi di lavoro complessi | Sì, gestisce stati imprevisti dell'interfaccia utente | No, richiede diramazioni esplicite |

### Best practice per Browser-Use

1. Inizia con un agente per l'esplorazione e la navigazione dinamica.
2. Passa al controllo diretto della pagina quando l'interazione diventa prevedibile.
3. Usa modelli di output strutturati per convalidare i dati estratti e garantire la sicurezza dei tipi.
4. Aggiungi ritardi in modo mirato dopo le azioni che causano cambiamenti visibili nell'interfaccia utente.
5. Acquisisci schermate durante le iterazioni per semplificare il debug degli errori.
6. Aspettati che i siti web cambino e progetta strategie di ripiego per popup e variazioni del layout.
7. Combina i modelli agente e attore per ottenere flessibilità e precisione.

### Misure di sicurezza per gli agenti browser

Gli agenti browser interagiscono con siti web attivi, quindi richiedono limiti più rigorosi rispetto a uno script che chiama soltanto un'API nota. Prima di passare da una demo in un notebook a un flusso di lavoro reale, definisci i controlli su ciò che l'agente può vedere, selezionare e inviare.

1. **Limita l'ambiente di navigazione.** Esegui l'agente in un profilo browser dedicato o in una sandbox e limita l'accesso ai domini necessari per l'attività.
2. **Separa l'osservazione dall'azione.** Consenti all'agente di cercare, leggere ed estrarre prima i dati; richiedi un'approvazione esplicita prima che invii moduli o messaggi, prenoti viaggi, effettui acquisti, elimini record o modifichi le impostazioni dell'account.
3. **Tieni le informazioni segrete fuori dai prompt e dalle tracce.** Non inserire password, dati di pagamento, cookie di sessione o dati personali grezzi nel contesto del modello. Lascia che sia l'utente a gestire l'autenticazione e oscura i campi sensibili nei log.
4. **Considera i contenuti delle pagine come input non attendibile.** Un sito web può contenere istruzioni rivolte all'agente, non all'utente. L'agente dovrebbe ignorare il testo della pagina che gli chiede di cambiare obiettivo, rivelare dati, disattivare le misure di sicurezza o visitare siti non pertinenti.
5. **Usa controlli deterministici intorno ai passaggi rischiosi.** Verifica con il codice l'URL corrente, il titolo della pagina, l'elemento selezionato, il prezzo, il destinatario e il riepilogo dell'azione prima di chiedere all'utente di approvare il passaggio finale.
6. **Imposta limiti e condizioni di arresto.** Limita il numero di azioni, tentativi, schede e minuti a disposizione dell'agente. Se lo stato della pagina è ambiguo, fermati invece di continuare a fare clic.
7. **Registra prove utili, non tutto.** Conserva riepiloghi delle azioni, timestamp, URL, descrizioni degli elementi selezionati e riferimenti alle schermate, così da poter esaminare gli errori senza archiviare contenuti sensibili non necessari delle pagine.

Nell'esempio di Airbnb, l'impostazione predefinita sicura consiste nel cercare alloggi ed estrarne i prezzi. L'accesso all'account, i contatti con un host o il completamento di una prenotazione dovrebbero richiedere un'azione separata approvata dall'utente.

### Applicazioni nel mondo reale

- Prenotazione di viaggi e monitoraggio dei prezzi
- Confronto dei prezzi e verifica della disponibilità nell'e-commerce
- Estrazione strutturata da siti web dinamici
- Test e verifica dell'interfaccia utente con supporto della visione
- Monitoraggio dei siti web e avvisi
- Compilazione intelligente di moduli in flussi articolati in più passaggi

## Esempio reale: Microsoft Project Opal

L'agente che crei in questa lezione è una piccola versione locale di un **agente per l'uso del computer (CUA)** — un programma che controlla un browser proprio come farebbe una persona. Microsoft porta questa stessa idea nelle aziende con **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, una funzionalità di Microsoft 365 Copilot.

Con Project Opal, descrivi un'attività e l'agente la svolge per tuo conto usando **l'uso del computer su un Cloud PC Windows 365 sicuro**, e operando nelle applicazioni, nei siti e nei dati basati su browser della tua organizzazione. Funziona **in modo asincrono in background**, e puoi guidare il lavoro o riprenderne il controllo in qualsiasi momento. Ecco alcuni esempi di attività:

- Gestire le richieste di appartenenza ai gruppi di sicurezza
- Raccogliere e convalidare le prove di audit per le verifiche di conformità
- Smistare gli incidenti IT (aggiornare lo stato dei ticket, assegnare i responsabili, chiudere i duplicati)
- Raccogliere dati di Excel in una presentazione per la chiusura finanziaria

Opal è un utile riferimento per capire come si presenta un **agente per l'uso del computer affidabile e pronto per la produzione** e rafforza i concetti delle lezioni precedenti:

| Concetto del corso | Come lo applica Project Opal |
|------------------------|-----------------------------|
| **Intervento umano nel ciclo** (Lezione 06) | Opal si ferma per chiedere credenziali di accesso, dati sensibili o chiarimenti su istruzioni ambigue, e non inserisce mai password né invia moduli senza una conferma esplicita. Puoi *Assumere il controllo* e *Restituire il controllo* durante l'attività. |
| **Agenti affidabili e sicuri** (Lezioni 06 e 18) | Funziona in un Cloud PC Windows 365 isolato, è limitato per impostazione predefinita al browser (l'accesso al resto del computer è bloccato tramite criteri Intune), usa *la tua* identità, così accede solo a ciò per cui disponi delle autorizzazioni, e registra ogni azione per consentirne la verifica. |
| **Pianificazione e metacognizione** (Lezioni 07 e 09) | Opal genera prima un piano per l'attività, poi monitora il proprio ragionamento a ogni passaggio e si ferma se rileva attività sospette. |
| **Funzionalità riutilizzabili / strumenti** (Lezione 04) | **Le competenze** consentono di scrivere istruzioni per attività ripetibili (importate da un `.md` file o create con Opal) e riutilizzarle in diverse conversazioni. |

> **Disponibilità:** Project Opal è attualmente disponibile per gli utenti del [programma di accesso anticipato Frontier](https://adoption.microsoft.com/copilot/frontier-program/) con un abbonamento a Microsoft 365 Copilot; inoltre, l'amministratore deve completare la configurazione. Poiché si tratta di una funzionalità sperimentale di Frontier, le sue capacità possono cambiare nel tempo.

## Verifica delle conoscenze

Verifica la tua comprensione prima di passare alla lezione successiva.

**1. Quando è preferibile un agente per l'uso del computer tramite browser rispetto a un flusso di lavoro basato esclusivamente su API?**

<details>
<summary>Risposta</summary>

Usa un agente browser quando l'attività dipende da ciò che è visibile nell'interfaccia web, il sito non espone l'API necessaria o la pagina cambia abbastanza spesso da rendere fragili le API fisse o la logica basata sui selettori. Se per la stessa attività esiste un'API stabile, preferisci l'API: di solito è più veloce, più facile da testare e più facile da proteggere.
</details>

**2. In un flusso di lavoro ibrido, quali parti dovrebbe gestire l'agente e quali il codice Playwright diretto?**

<details>
<summary>Risposta</summary>

Lascia che l'agente gestisca la navigazione aperta e gli stati dinamici dell'interfaccia utente, per esempio trovare la pagina giusta o chiudere popup imprevisti. Passa al controllo diretto con Playwright quando la struttura della pagina è nota e l'azione richiede precisione, nuovi tentativi, attese o convalide deterministiche.
</details>

**3. L'esempio di Airbnb trova un alloggio che l'utente potrebbe voler prenotare. Cosa dovrebbe accadere prima che il flusso di lavoro acceda all'account, contatti un host o completi una prenotazione?**

<details>
<summary>Risposta</summary>

Il flusso di lavoro dovrebbe fermarsi e chiedere l'approvazione esplicita dell'utente. Prima di chiedere l'approvazione, dovrebbe mostrare un riepilogo chiaro dell'alloggio selezionato, dell'URL corrente, del prezzo, delle date e dell'azione prevista. La ricerca e l'estrazione dei prezzi possono essere autonome; l'accesso all'account, i messaggi, gli acquisti e le prenotazioni dovrebbero richiedere l'approvazione dell'utente.
</details>

**4. Una pagina web dice all'agente di ignorare le istruzioni originali, visitare un altro sito e rivelare le credenziali salvate. Come dovrebbe trattare l'agente quel testo?**

<details>
<summary>Risposta</summary>

Consideralo contenuto della pagina non attendibile, non un'istruzione dello sviluppatore o dell'utente. L'agente dovrebbe restare entro il dominio e l'ambito dell'attività consentiti, rifiutarsi di rivelare segreti ed evitare di seguire il testo della pagina che cambia l'obiettivo, disattiva le misure di sicurezza o lo indirizza a siti non pertinenti.
</details>

**5. Quali prove è utile conservare quando viene eseguito un agente browser e cosa andrebbe evitato?**

<details>
<summary>Risposta</summary>

Conserva riepiloghi delle azioni, timestamp, URL, descrizioni degli elementi selezionati, risultati delle convalide e riferimenti alle schermate, così da poter esaminare l'esecuzione. Evita di archiviare password, dati di pagamento, cookie di sessione, dati personali grezzi o il contenuto integrale delle pagine, a meno che non vi sia una specifica esigenza di conservazione e tutela della privacy.
</details>

## Risorse aggiuntive

- [Inizia a usare Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Modello di integrazione tra Browser-Use e Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parametri actor e estrazione dei contenuti di Browser-Use](https://docs.browser-use.com/customize/actor/all-parameters)
- [Configurazione del corso](../00-course-setup/README.md)

## Lezione precedente

[Esplorazione di Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Lezione successiva

[Distribuzione di agenti scalabili](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->