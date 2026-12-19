# Crea un agente in Microsoft Foundry

In questo esercizio, crei un agente basato su prompt in un progetto Microsoft Foundry e lo testi con informazioni di volo fittizie. Foundry archivia una versione del modello, le istruzioni e gli strumenti, quindi esegue il ciclo dell'agente basato su prompt quando lo richiami. Questo esercizio non si collega a una compagnia aerea reale né prenota voli.

## Prerequisiti

- Una sottoscrizione Azure e un progetto Microsoft Foundry con un modello di chat distribuito.
- Il **Foundry User** ruolo nel progetto. Segui [Configurazione del corso](../00-course-setup/README.md) per accedere e verificare le autorizzazioni.
- Una distribuzione del modello disponibile nell'area del progetto. Le chiamate al modello possono comportare costi.

## Crea un agente basato su prompt

1. Apri [Microsoft Foundry](https://ai.azure.com) e seleziona il tuo progetto.
2. Nella pagina iniziale del progetto, sotto **Crea un agente**, seleziona **Crea un agente**.
3. Inserisci un nome univoco per l'agente, ad esempio `flight-assistant-demo`.
4. Scegli un modello distribuito.
5. Aggiungi istruzioni come:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Seleziona **Crea** per aprire l'area di test dell'agente. Rivedi e salva la definizione dell'agente, se richiesto.

## Testa una conversazione a più turni

1. Chiedi: `What time does Northstar 204 depart?`
2. Fai una domanda di approfondimento: `Which cities does it connect?`
3. Verifica che l'agente risponda basandosi sulle istruzioni fittizie e comprenda la domanda di approfondimento nella stessa conversazione.

L'agente non dispone di dati sui voli in tempo reale. Le sue risposte illustrano il comportamento di un agente basato su prompt con istruzioni; non costituiscono informazioni di viaggio.

## Prova l'anteprima di Microsoft Copilot harness

Microsoft Copilot harness è un runtime facoltativo per un **nuovo agente basato su prompt**, e non un tipo di agente distinto. Per provarlo nel portale, crea un altro agente basato su prompt e seleziona **Usa Microsoft Copilot harness** durante la creazione. Nell'anteprima attuale non puoi passare questo runtime a un agente esistente.

Il progetto deve trovarsi in un'area supportata e avere un modello che supporti il ragionamento e le chiamate agli strumenti. Per impostazione predefinita, l'anteprima abilita gli strumenti isolati dell'area di lavoro, nel rispetto dei criteri del servizio e dell'organizzazione. Esegui i test con dati fittizi, consulta le limitazioni dell'anteprima nella [guida di Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)e non usare questa anteprima per carichi di lavoro di produzione.

Per il percorso SDK, consulta l'eseguibile [esempio di harness per agenti basati su prompt](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Crea un agente con un nome univoco, lo richiama tramite un endpoint Responses associato all'agente e rimuove la conversazione e l'agente.

## Scegli un agente ospitato quando ti serve il tuo codice

Un agente ospitato segue un percorso di distribuzione diverso: fornisci il codice dell'applicazione e il framework, e Foundry esegue il servizio risultante. La distribuzione richiede autorizzazioni aggiuntive per il progetto e la configurazione del servizio; una definizione di agente basato su prompt o un `ResponsesHostServer` da solo non distribuisce codice.

Segui la [guida introduttiva attuale agli agenti ospitati](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) e il relativo [esempio Responses di Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Documenta le autorizzazioni del progetto, i prerequisiti per il modello e il tracciamento, la distribuzione, il richiamo e la pulizia. Per la distinzione tra agenti del framework locali e agenti distribuiti, consulta [Lezione 16](../16-deploying-scalable-agents/README.md).

## Esegui la pulizia

Elimina solo l'agente dimostrativo che hai creato, se non ti serve più. Mantieni il progetto condiviso e la distribuzione del modello se sono utilizzati da altre lezioni o da altri partecipanti. L'esempio dell'harness SDK rimuove automaticamente la versione e la conversazione che ha creato.

## Ulteriori letture

- [Crea un agente basato su prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agenti basati su prompt in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Usa Microsoft Copilot harness con gli agenti basati su prompt (anteprima)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Distribuisci un agente ospitato](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Controllo degli accessi in base al ruolo di Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->