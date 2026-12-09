# Creare un agente in Microsoft Foundry

In questo esercizio, crei un agente di prompt in un progetto Microsoft Foundry e lo testi con informazioni di volo fittizie. Foundry archivia una versione del modello, le istruzioni e gli strumenti, quindi esegue il ciclo dell'agente di prompt quando lo richiami. Questo esercizio non si connette a una compagnia aerea reale e non prenota voli.

## Prerequisiti

- Una sottoscrizione di Azure e un progetto Microsoft Foundry con un modello di chat distribuito.
- Il ruolo **Foundry User** nel progetto. Segui [Configurazione del corso](../00-course-setup/README.md) per accedere e verificare l'accesso.
- Una distribuzione del modello disponibile nell'area del progetto. Le chiamate al modello possono comportare costi.

## Creare un agente di prompt

1. Apri [Microsoft Foundry](https://ai.azure.com) e seleziona il progetto.
2. Nella home page del progetto, in **Crea un agente**, seleziona **Crea un agente**.
3. Inserisci un nome univoco per l'agente, ad esempio `flight-assistant-demo`.
4. Scegli un modello distribuito.
5. Aggiungi istruzioni come:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Seleziona **Crea** per aprire il playground dell'agente. Esamina e salva la definizione dell'agente, se richiesto.

## Testare una conversazione a più turni

1. Chiedi: `What time does Northstar 204 depart?`
2. Fai una domanda di approfondimento: `Which cities does it connect?`
3. Verifica che l'agente risponda basandosi sulle istruzioni fittizie e comprenda la domanda di approfondimento nella stessa conversazione.

L'agente non dispone di dati sui voli in tempo reale. Le sue risposte mostrano il comportamento di un agente di prompt basato su istruzioni; non sono informazioni di viaggio.

## Provare l'anteprima dell'harness Microsoft Copilot

L'harness Microsoft Copilot è un runtime facoltativo per un **nuovo agente di prompt**, non un tipo di agente separato. Per provarlo nel portale, crea un altro agente di prompt e seleziona **Usa l'harness Microsoft Copilot** durante la creazione. Nell'anteprima corrente non puoi passare un agente esistente a questo runtime.

Il progetto deve trovarsi in un'area supportata e avere un modello che supporti il ragionamento e le chiamate agli strumenti. Per impostazione predefinita, l'anteprima abilita gli strumenti dell'area di lavoro isolata, nel rispetto dei criteri del servizio e dell'organizzazione. Esegui i test con dati fittizi, consulta le limitazioni dell'anteprima nella [guida all'harness Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) e non usare questa anteprima per carichi di lavoro di produzione.

Per il percorso SDK, consulta l'[esempio eseguibile di harness per agenti di prompt](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Crea un agente con un nome univoco, lo richiama tramite un endpoint Responses specifico dell'agente e rimuove la conversazione e l'agente.

## Scegliere un agente ospitato quando serve codice personalizzato

Un agente ospitato segue un percorso di distribuzione diverso: fornisci il codice dell'applicazione e il framework, e Foundry esegue il servizio risultante. La distribuzione richiede autorizzazioni aggiuntive per il progetto e la configurazione del servizio; una definizione di agente di prompt o un `ResponsesHostServer` locale, da solo, non distribuisce codice.

Segui la [guida introduttiva corrente sugli agenti ospitati](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e il relativo [esempio Responses di Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). La documentazione illustra le autorizzazioni del progetto, i prerequisiti per i modelli e il tracing, la distribuzione, il richiamo e la pulizia. Per la distinzione tra agenti framework locali e agenti distribuiti, consulta la [Lezione 16](../16-deploying-scalable-agents/README.md).

## Pulizia

Elimina solo l'agente dimostrativo che hai creato, se non ti serve più. Mantieni il progetto condiviso e la distribuzione del modello se sono utilizzati da altre lezioni o da altri partecipanti. L'esempio dell'harness SDK rimuove automaticamente la versione e la conversazione che ha creato.

## Approfondimenti

- [Creare un agente di prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agenti di prompt in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Usare l'harness Microsoft Copilot con gli agenti di prompt (anteprima)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Distribuire un agente ospitato](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Controllo degli accessi basato sui ruoli di Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->