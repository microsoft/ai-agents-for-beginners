[![Progettazione multi-agente](../../../translated_images/it/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Fai clic sull'immagine qui sopra per guardare il video di questa lezione)_
# Metacognizione negli agenti IA

## Introduzione

Il [notebook Python](./code_samples/09-python-agent-framework.ipynb) viene eseguito in un progetto Foundry usando l'accesso CLI. Segui la [configurazione del corso](../00-course-setup/README.md#verify-your-setup); la chiave API mostrata in un esempio separato qui sotto non è necessaria per il notebook.

Benvenuto alla lezione sulla metacognizione negli agenti IA! Questo capitolo è pensato per i principianti curiosi di scoprire come gli agenti IA possano riflettere sui propri processi di pensiero. Al termine della lezione, comprenderai i concetti chiave e avrai a disposizione esempi pratici da applicare alla progettazione degli agenti IA.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

1. Comprendere le implicazioni dei cicli di ragionamento nelle definizioni degli agenti.
2. Usare tecniche di pianificazione e valutazione per aiutare gli agenti ad autocorreggersi.
3. Creare agenti in grado di manipolare codice per svolgere attività.

## Introduzione alla metacognizione

La metacognizione si riferisce ai processi cognitivi di ordine superiore che consistono nel riflettere sui propri processi di pensiero. Per gli agenti IA, significa essere in grado di valutare e modificare le proprie azioni sulla base della consapevolezza di sé e delle esperienze passate. La metacognizione, o «pensare al pensiero», è un concetto importante nello sviluppo dei sistemi di IA agentica. Consiste nella consapevolezza dei propri processi interni da parte dei sistemi IA e nella capacità di monitorare, regolare e adattare di conseguenza il proprio comportamento. Proprio come facciamo noi quando cerchiamo di capire l'atmosfera di una situazione o esaminiamo un problema. Questa consapevolezza di sé può aiutare i sistemi IA a prendere decisioni migliori, individuare gli errori e migliorare le proprie prestazioni nel tempo, ricollegandosi ancora una volta al test di Turing e al dibattito sulla possibilità che l'IA prenda il sopravvento.

Nel contesto dei sistemi di IA agentica, la metacognizione può aiutare ad affrontare diverse sfide, tra cui:
- Trasparenza: garantire che i sistemi IA sappiano spiegare il proprio ragionamento e le proprie decisioni.
- Ragionamento: migliorare la capacità dei sistemi IA di sintetizzare le informazioni e prendere decisioni ponderate.
- Adattamento: consentire ai sistemi IA di adeguarsi a nuovi ambienti e a condizioni mutevoli.
- Percezione: migliorare la precisione dei sistemi IA nel riconoscere e interpretare i dati provenienti dall'ambiente.

### Che cos'è la metacognizione?

La metacognizione, o «pensare al pensiero», è un processo cognitivo di ordine superiore che implica la consapevolezza e l'autoregolazione dei propri processi cognitivi. Nel campo dell'IA, la metacognizione consente agli agenti di valutare e adattare le proprie strategie e azioni, migliorando così le capacità di risoluzione dei problemi e di presa di decisioni. Comprendendo la metacognizione, puoi progettare agenti IA non solo più intelligenti, ma anche più adattabili ed efficienti. Nella vera metacognizione, vedresti l'IA ragionare esplicitamente sul proprio ragionamento.

Esempio: «Ho dato la priorità ai voli più economici perché… Potrei perdermi dei voli diretti, quindi ricontrollo».
Tenere traccia di come o perché ha scelto un determinato itinerario.
- Notare di aver commesso errori perché si è fatto troppo affidamento sulle preferenze espresse dall'utente l'ultima volta, e quindi modificare la strategia decisionale, non soltanto la raccomandazione finale.
- Individuare schemi come: «Quando vedo che l'utente dice “troppa folla”, non dovrei limitarmi a escludere alcune attrazioni, ma anche riflettere sul fatto che il mio metodo per scegliere le “attrazioni principali” è inadeguato se le classifico sempre in base alla popolarità».

### Importanza della metacognizione negli agenti IA

La metacognizione svolge un ruolo cruciale nella progettazione degli agenti IA per diversi motivi:

![Importanza della metacognizione](../../../translated_images/it/importance-of-metacognition.b381afe9aae352f7.webp)

- Autoriflessione: gli agenti possono valutare le proprie prestazioni e individuare le aree da migliorare.
- Adattabilità: gli agenti possono modificare le proprie strategie in base alle esperienze passate e ai cambiamenti dell'ambiente.
- Correzione degli errori: gli agenti possono rilevare e correggere autonomamente gli errori, ottenendo risultati più precisi.
- Gestione delle risorse: gli agenti possono ottimizzare l'uso delle risorse, come il tempo e la potenza di calcolo, pianificando e valutando le proprie azioni.

## Componenti di un agente IA

Prima di approfondire i processi metacognitivi, è essenziale comprendere i componenti di base di un agente IA. Un agente IA è generalmente composto da:

- Personalità: la personalità e le caratteristiche dell'agente, che definiscono il modo in cui interagisce con gli utenti.
- Strumenti: le capacità e le funzioni che l'agente può svolgere.
- Competenze: le conoscenze e le abilità dell'agente.

Questi componenti collaborano per creare un «insieme di competenze» in grado di svolgere attività specifiche.

**Esempio**:
Considera un servizio di agente di viaggio che non si limita a pianificare le tue vacanze, ma modifica anche il proprio percorso sulla base dei dati in tempo reale e delle esperienze passate dei clienti.

### Esempio: metacognizione in un servizio di agente di viaggio

Immagina di progettare un servizio di agente di viaggio basato sull'IA. Questo agente, «Travel Agent», aiuta gli utenti a pianificare le proprie vacanze. Per integrare la metacognizione, Travel Agent deve valutare e modificare le proprie azioni sulla base della consapevolezza di sé e delle esperienze passate. Ecco come potrebbe intervenire la metacognizione:

#### Attività corrente

L'attività corrente consiste nell'aiutare un utente a pianificare un viaggio a Parigi.

#### Passaggi per completare l'attività

1. **Raccogliere le preferenze dell'utente**: Chiedere all'utente le date del viaggio, il budget e i suoi interessi (ad es., musei, gastronomia, shopping), oltre a eventuali requisiti specifici.
2. **Recuperare le informazioni**: Cercare voli, alloggi, attrazioni e ristoranti che corrispondano alle preferenze dell'utente.
3. **Generare raccomandazioni**: Fornire un itinerario personalizzato con i dettagli dei voli, le prenotazioni alberghiere e le attività suggerite.
4. **Modificare in base al feedback**: Chiedere all'utente un riscontro sulle raccomandazioni e apportare le modifiche necessarie.

#### Risorse necessarie

- Accesso ai database di prenotazione di voli e hotel.
- Informazioni sulle attrazioni e sui ristoranti di Parigi.
- Dati sui feedback degli utenti provenienti da interazioni precedenti.

#### Esperienza e autoriflessione

Travel Agent usa la metacognizione per valutare le proprie prestazioni e imparare dalle esperienze passate. Per esempio:

1. **Analisi del feedback degli utenti**: Travel Agent esamina i feedback degli utenti per determinare quali raccomandazioni sono state apprezzate e quali no. Di conseguenza, adegua i suggerimenti futuri.
2. **Adattabilità**: Se un utente ha già detto di non gradire i luoghi affollati, in futuro Travel Agent eviterà di consigliare i luoghi turistici più frequentati nelle ore di punta.
3. **Correzione degli errori**: Se in passato Travel Agent ha commesso un errore in una prenotazione, ad esempio suggerendo un hotel al completo, impara a verificare la disponibilità con maggiore rigore prima di formulare raccomandazioni.

#### Esempio pratico per sviluppatori

Ecco un esempio semplificato di come potrebbe apparire il codice di Travel Agent con l'integrazione della metacognizione:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Perché la metacognizione è importante

- **Autoriflessione**: Gli agenti possono analizzare le proprie prestazioni e individuare le aree da migliorare.
- **Adattabilità**: Gli agenti possono modificare le proprie strategie in base al feedback e ai cambiamenti delle condizioni.
- **Correzione degli errori**: Gli agenti possono rilevare e correggere autonomamente gli errori.
- **Gestione delle risorse**: Gli agenti possono ottimizzare l'uso delle risorse, come il tempo e la potenza di calcolo.

Integrando la metacognizione, Travel Agent può fornire raccomandazioni di viaggio più personalizzate e precise, migliorando l'esperienza complessiva dell'utente.

---

## 2. Pianificazione negli agenti

La pianificazione è una componente fondamentale del comportamento degli agenti IA. Consiste nel definire i passaggi necessari per raggiungere un obiettivo, tenendo conto dello stato attuale, delle risorse e dei possibili ostacoli.

### Elementi della pianificazione

- **Attività corrente**: Definire chiaramente l'attività.
- **Passaggi per completare l'attività**: Suddividere l'attività in passaggi gestibili.
- **Risorse necessarie**: Individuare le risorse necessarie.
- **Esperienza**: Usare le esperienze passate per orientare la pianificazione.

**Esempio**:
Ecco i passaggi che Travel Agent deve seguire per aiutare un utente a pianificare efficacemente il proprio viaggio:

### Passaggi per Travel Agent

1. **Raccogliere le preferenze dell'utente**
   - Chiedere all'utente informazioni sulle date del viaggio, il budget, gli interessi e gli eventuali requisiti specifici.
   - Esempi: «Quando hai intenzione di partire?» «Qual è la fascia di budget?» «Quali attività ti piace fare in vacanza?»

2. **Recuperare le informazioni**
   - Cercare opzioni di viaggio pertinenti in base alle preferenze dell'utente.
   - **Voli**: Cercare voli disponibili che rientrino nel budget dell'utente e nelle date di viaggio preferite.
   - **Alloggi**: Trovare hotel o alloggi in affitto che corrispondano alle preferenze dell'utente per posizione, prezzo e servizi.
   - **Attrazioni e ristoranti**: Individuare attrazioni e attività popolari e opzioni di ristorazione in linea con gli interessi dell'utente.

3. **Generare raccomandazioni**
   - Riunire le informazioni recuperate in un itinerario personalizzato.
   - Fornire dettagli come le opzioni di volo, le prenotazioni alberghiere e le attività suggerite, assicurandosi di adattare le raccomandazioni alle preferenze dell'utente.

4. **Presentare l'itinerario all'utente**
   - Condividere con l'utente l'itinerario proposto affinché lo esamini.
   - Esempio: «Ecco un itinerario suggerito per il tuo viaggio a Parigi. Include i dettagli dei voli, le prenotazioni alberghiere e un elenco di attività e ristoranti consigliati. Fammi sapere cosa ne pensi!"

5. **Raccogliere il feedback**
   - Chiedere all'utente un riscontro sull'itinerario proposto.
   - Esempi: «Ti piacciono le opzioni di volo?» «L'hotel è adatto alle tue esigenze?» «Ci sono attività che vorresti aggiungere o rimuovere?»

6. **Modificare in base al feedback**
   - Modificare l'itinerario in base al feedback dell'utente.
   - Apportare le modifiche necessarie alle raccomandazioni su voli, alloggi e attività per adattarle meglio alle preferenze dell'utente.

7. **Conferma finale**
   - Presentare all'utente l'itinerario aggiornato per la conferma finale.
   - Esempio: «Ho apportato le modifiche in base al tuo feedback. Ecco l'itinerario aggiornato. Ti sembra tutto a posto?»

8. **Prenotare e confermare le prenotazioni**
   - Una volta che l'utente approva l'itinerario, procedere con la prenotazione dei voli, degli alloggi e delle eventuali attività pianificate in anticipo.
   - Inviare all'utente i dettagli di conferma.

9. **Fornire assistenza continua**
   - Rimanere a disposizione per aiutare l'utente con eventuali modifiche o richieste aggiuntive prima e durante il viaggio.
   - Esempio: «Se durante il viaggio hai bisogno di ulteriore assistenza, non esitare a contattarmi in qualsiasi momento!"

### Esempio di interazione

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Sistema RAG correttivo

Per prima cosa, iniziamo comprendendo la differenza tra RAG Tool e Pre-emptive Context Load

![RAG e caricamento del contesto](../../../translated_images/it/rag-vs-context.9eae588520c00921.webp)

### Generazione aumentata dal recupero (RAG)

RAG combina un sistema di recupero con un modello generativo. Quando viene inviata una query, il sistema di recupero reperisce documenti o dati pertinenti da una fonte esterna e queste informazioni recuperate vengono usate per arricchire l'input del modello generativo. Ciò aiuta il modello a generare risposte più precise e pertinenti al contesto.

In un sistema RAG, l'agente recupera informazioni pertinenti da una base di conoscenza e le usa per generare risposte o azioni appropriate.

### Approccio RAG correttivo

L'approccio RAG correttivo si concentra sull'uso delle tecniche RAG per correggere gli errori e migliorare la precisione degli agenti IA. Questo comporta:

1. **Tecnica di prompting**: Usare prompt specifici per guidare l'agente nel recupero di informazioni pertinenti.
2. **Strumento**: Implementare algoritmi e meccanismi che consentano all'agente di valutare la pertinenza delle informazioni recuperate e generare risposte precise.
3. **Valutazione**: Valutare continuamente le prestazioni dell'agente e apportare modifiche per migliorarne la precisione e l'efficienza.

#### Esempio: RAG correttivo in un agente di ricerca

Considera un agente di ricerca che recupera informazioni dal Web per rispondere alle query degli utenti. L'approccio RAG correttivo potrebbe prevedere:

1. **Tecnica di prompting**: Formulare query di ricerca sulla base dell'input dell'utente.
2. **Strumento**: Usare algoritmi di elaborazione del linguaggio naturale e di apprendimento automatico per classificare e filtrare i risultati della ricerca.
3. **Valutazione**: Analizzare il feedback degli utenti per individuare e correggere le inesattezze nelle informazioni recuperate.

### RAG correttivo in Travel Agent

RAG correttivo (Generazione aumentata dal recupero) migliora la capacità dell'IA di recuperare e generare informazioni correggendo eventuali inesattezze. Vediamo come Travel Agent può usare l'approccio RAG correttivo per fornire raccomandazioni di viaggio più precise e pertinenti.

Questo comporta:

- **Tecnica di prompting:** Usare prompt specifici per guidare l'agente nel recupero di informazioni pertinenti.
- **Strumento:** Implementare algoritmi e meccanismi che consentano all'agente di valutare la pertinenza delle informazioni recuperate e generare risposte precise.
- **Valutazione:** Valutare continuamente le prestazioni dell'agente e apportare modifiche per migliorarne la precisione e l'efficienza.

#### Passaggi per implementare il RAG correttivo in Travel Agent

1. **Interazione iniziale con l'utente**
   - Travel Agent raccoglie le preferenze iniziali dell'utente, come destinazione, date del viaggio, budget e interessi.
   - Esempio:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Recupero delle informazioni**
   - Travel Agent recupera informazioni su voli, alloggi, attrazioni e ristoranti in base alle preferenze dell'utente.
   - Esempio:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Generazione delle raccomandazioni iniziali**
   - Travel Agent usa le informazioni recuperate per generare un itinerario personalizzato.
   - Esempio:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Raccolta del feedback dell'utente**
   - Travel Agent chiede all'utente un riscontro sulle raccomandazioni iniziali.
   - Esempio:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Processo RAG correttivo**
   - **Tecnica di prompting**: Travel Agent formula nuove query di ricerca sulla base del feedback dell'utente.
     - Esempio:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Strumento**: Travel Agent usa algoritmi per classificare e filtrare i nuovi risultati di ricerca, dando priorità alla pertinenza in base al feedback dell'utente.
     - Esempio:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Valutazione**: Travel Agent valuta continuamente la pertinenza e la precisione delle proprie raccomandazioni analizzando il feedback dell'utente e apportando le modifiche necessarie.
     - Esempio:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Esempio pratico

Ecco un esempio semplificato di codice Python che integra l'approccio RAG correttivo in Travel Agent:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Caricamento preventivo del contesto

Il caricamento preventivo del contesto consiste nel caricare informazioni contestuali o di background pertinenti nel modello prima di elaborare una query. In questo modo il modello dispone di tali informazioni fin dall'inizio, il che può aiutarlo a generare risposte più informate senza dover recuperare altri dati durante il processo.

Ecco un esempio semplificato di come potrebbe apparire in Python il caricamento preventivo del contesto per un'applicazione di agente di viaggio:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Spiegazione

1. **Inizializzazione (`__init__` metodo)**: La `TravelAgent` classe carica in anticipo un dizionario contenente informazioni su destinazioni popolari come Parigi, Tokyo, New York e Sydney. Il dizionario include dettagli quali il paese, la valuta, la lingua e le principali attrazioni di ogni destinazione.

2. **Recupero delle informazioni (`get_destination_info` metodo)**: Quando un utente chiede informazioni su una destinazione specifica, il `get_destination_info` metodo recupera le informazioni pertinenti dal dizionario di contesto caricato in anticipo.

Precaricando il contesto, l'applicazione dell'agente di viaggio può rispondere rapidamente alle richieste degli utenti senza dover recuperare queste informazioni in tempo reale da una fonte esterna. Questo rende l'applicazione più efficiente e reattiva.

### Avviare il piano con un obiettivo prima di iterare

Avviare un piano con un obiettivo significa partire da un obiettivo chiaro o da un risultato desiderato. Definendo in anticipo questo obiettivo, il modello può usarlo come principio guida durante tutto il processo iterativo. Ciò aiuta a garantire che ogni iterazione avvicini al risultato desiderato, rendendo il processo più efficiente e mirato.

Ecco un esempio di come si potrebbe avviare con un obiettivo un piano di viaggio prima di iterare, per un agente di viaggio in Python:

### Scenario

Un agente di viaggio vuole pianificare una vacanza personalizzata per un cliente. L'obiettivo è creare un itinerario che massimizzi la soddisfazione del cliente in base alle sue preferenze e al suo budget.

### Passaggi

1. Definire le preferenze e il budget del cliente.
2. Avviare il piano iniziale sulla base di queste preferenze.
3. Iterare per perfezionare il piano, ottimizzandolo in funzione della soddisfazione del cliente.

#### Codice Python

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Spiegazione del codice

1. **Inizializzazione (`__init__` metodo)**: La `TravelAgent` classe viene inizializzata con un elenco di possibili destinazioni, ciascuna con attributi come nome, costo e tipo di attività.

2. **Avvio del piano (`bootstrap_plan` metodo)**: Questo metodo crea un piano di viaggio iniziale in base alle preferenze e al budget del cliente. Esamina l'elenco delle destinazioni e le aggiunge al piano se corrispondono alle preferenze del cliente e rientrano nel budget.

3. **Corrispondenza con le preferenze (`match_preferences` metodo)**: Questo metodo verifica se una destinazione corrisponde alle preferenze del cliente.

4. **Iterazione del piano (`iterate_plan` metodo)**: Questo metodo perfeziona il piano iniziale cercando di sostituire ogni destinazione del piano con una corrispondenza migliore, tenendo conto delle preferenze del cliente e dei vincoli di budget.

5. **Calcolo del costo (`calculate_cost` metodo)**: Questo metodo calcola il costo totale del piano corrente, includendo una potenziale nuova destinazione.

#### Esempio d'uso

- **Piano iniziale**: L'agente di viaggio crea un piano iniziale in base alle preferenze del cliente per le visite turistiche e a un budget di $2000.
- **Piano perfezionato**: L'agente di viaggio itera sul piano, ottimizzandolo in funzione delle preferenze e del budget del cliente.

Avviando il piano con un obiettivo chiaro (ad esempio, massimizzare la soddisfazione del cliente) e iterando per perfezionarlo, l'agente di viaggio può creare un itinerario personalizzato e ottimizzato per il cliente. Questo approccio garantisce che il piano di viaggio rispecchi le preferenze e il budget del cliente fin dall'inizio e migliori a ogni iterazione.

### Sfruttare gli LLM per riordinare e assegnare punteggi

I modelli linguistici di grandi dimensioni (LLM) possono essere usati per riordinare e assegnare punteggi valutando la pertinenza e la qualità dei documenti recuperati o delle risposte generate. Ecco come funziona:

**Recupero:** La fase iniziale di recupero estrae un insieme di documenti o risposte candidati in base alla query.

**Riordinamento:** L'LLM valuta questi candidati e li riordina in base alla pertinenza e alla qualità. Questo passaggio garantisce che le informazioni più pertinenti e di alta qualità vengano presentate per prime.

**Assegnazione dei punteggi:** L'LLM assegna un punteggio a ciascun candidato, in base alla sua pertinenza e qualità. Ciò aiuta a selezionare la risposta o il documento migliore per l'utente.

Sfruttando gli LLM per riordinare e assegnare punteggi, il sistema può fornire informazioni più accurate e pertinenti al contesto, migliorando l'esperienza complessiva dell'utente.

Ecco un esempio di come un agente di viaggio potrebbe usare un modello linguistico di grandi dimensioni (LLM) per riordinare e assegnare punteggi alle destinazioni di viaggio in base alle preferenze dell'utente, in Python:

#### Scenario: viaggi in base alle preferenze

Un agente di viaggio vuole consigliare al cliente le migliori destinazioni in base alle sue preferenze. L'LLM aiuterà a riordinare e assegnare punteggi alle destinazioni per garantire che vengano presentate le opzioni più pertinenti.

#### Passaggi:

1. Raccogliere le preferenze dell'utente.
2. Recuperare un elenco di possibili destinazioni di viaggio.
3. Usare l'LLM per riordinare le destinazioni e assegnare loro un punteggio in base alle preferenze dell'utente.

Ecco come aggiornare l'esempio precedente per usare Azure OpenAI Services:

#### Requisiti

1. È necessario avere una sottoscrizione Azure.
2. Creare una risorsa Azure OpenAI e ottenere la chiave API.

#### Esempio di codice Python

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Spiegazione del codice: Preference Booker

1. **Inizializzazione**: La `TravelAgent` classe viene inizializzata con un elenco di possibili destinazioni di viaggio, ciascuna con attributi come nome e descrizione.

2. **Ottenere consigli (`get_recommendations` metodo)**: Questo metodo genera un prompt per il servizio Azure OpenAI in base alle preferenze dell'utente e invia una richiesta HTTP POST all'API Azure OpenAI per ottenere destinazioni riordinate e con punteggio.

3. **Generazione del prompt (`generate_prompt` metodo)**: Questo metodo crea un prompt per Azure OpenAI, includendo le preferenze dell'utente e l'elenco delle destinazioni. Il prompt guida il modello nel riordinare le destinazioni e assegnare loro un punteggio in base alle preferenze indicate.

4. **Chiamata API**: La `requests` libreria viene usata per inviare una richiesta HTTP POST all'endpoint dell'API Azure OpenAI. La risposta contiene le destinazioni riordinate e con punteggio.

5. **Esempio d'uso**: L'agente di viaggio raccoglie le preferenze dell'utente (ad esempio, interesse per le visite turistiche e per culture diverse) e usa il servizio Azure OpenAI per ottenere consigli sulle destinazioni di viaggio riordinati e con punteggio.

Assicurati di sostituire `your_azure_openai_api_key` con la tua chiave API Azure OpenAI effettiva e `https://your-endpoint.com/...` con l'URL dell'endpoint effettivo della distribuzione Azure OpenAI.

Sfruttando l'LLM per riordinare e assegnare punteggi, l'agente di viaggio può fornire ai clienti consigli di viaggio più personalizzati e pertinenti, migliorando la loro esperienza complessiva.

### RAG: tecnica di prompting o strumento

La generazione aumentata dal recupero (RAG) può essere sia una tecnica di prompting sia uno strumento per lo sviluppo di agenti IA. Comprendere la differenza tra i due può aiutarti a sfruttare RAG in modo più efficace nei tuoi progetti.

#### RAG come tecnica di prompting

**Che cos'è?**

- Come tecnica di prompting, RAG consiste nel formulare query o prompt specifici per guidare il recupero di informazioni pertinenti da un ampio corpus o database. Queste informazioni vengono quindi usate per generare risposte o azioni.

**Come funziona:**

1. **Formulare prompt**: Creare prompt o query ben strutturati in base all'attività da svolgere o all'input dell'utente.
2. **Recuperare informazioni**: Usare i prompt per cercare dati pertinenti in una base di conoscenza o in un insieme di dati preesistente.
3. **Generare una risposta**: Combinare le informazioni recuperate con modelli di IA generativa per produrre una risposta completa e coerente.

**Esempio con un agente di viaggio**:

- Input dell'utente: "Voglio visitare musei a Parigi."
- Prompt: "Trova i migliori musei di Parigi."
- Informazioni recuperate: dettagli sul Museo del Louvre, il Musée d'Orsay, ecc.
- Risposta generata: "Ecco alcuni dei migliori musei di Parigi: il Museo del Louvre, il Musée d'Orsay e il Centre Pompidou."

#### RAG come strumento

**Che cos'è?**

- Come strumento, RAG è un sistema integrato che automatizza il processo di recupero e generazione, semplificando l'implementazione di funzionalità IA complesse senza dover creare manualmente prompt per ogni query.

**Come funziona:**

1. **Integrazione**: Integrare RAG nell'architettura dell'agente IA, consentendogli di gestire automaticamente le attività di recupero e generazione.
2. **Automazione**: Lo strumento gestisce l'intero processo, dalla ricezione dell'input dell'utente alla generazione della risposta finale, senza richiedere prompt espliciti per ogni passaggio.
3. **Efficienza**: Migliora le prestazioni dell'agente ottimizzando il processo di recupero e generazione, consentendo risposte più rapide e accurate.

**Esempio con un agente di viaggio**:

- Input dell'utente: "Voglio visitare musei a Parigi."
- Strumento RAG: recupera automaticamente informazioni sui musei e genera una risposta.
- Risposta generata: "Ecco alcuni dei migliori musei di Parigi: il Museo del Louvre, il Musée d'Orsay e il Centre Pompidou."

### Confronto

| Aspetto                 | Tecnica di prompting                                        | Strumento                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuale o automatico**| Formulazione manuale dei prompt per ogni query.               | Processo automatizzato di recupero e generazione.       |
| **Controllo**            | Offre un maggiore controllo sul processo di recupero.             | Ottimizza e automatizza il recupero e la generazione.|
| **Flessibilità**        | Consente di personalizzare i prompt in base a esigenze specifiche.      | Più efficiente per le implementazioni su larga scala.       |
| **Complessità**         | Richiede la creazione e la messa a punto dei prompt.                  | Più facile da integrare nell'architettura di un agente IA. |

### Esempi pratici

**Esempio di tecnica di prompting:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Esempio di strumento:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### Valutazione della pertinenza

La valutazione della pertinenza è un aspetto fondamentale delle prestazioni di un agente IA. Garantisce che le informazioni recuperate e generate dall'agente siano appropriate, accurate e utili per l'utente. Vediamo come valutare la pertinenza negli agenti IA, con esempi pratici e tecniche.

#### Concetti chiave per valutare la pertinenza

1. **Consapevolezza del contesto**:
   - L'agente deve comprendere il contesto della query dell'utente per recuperare e generare informazioni pertinenti.
   - Esempio: se un utente chiede "i migliori ristoranti di Parigi", l'agente dovrebbe considerare le preferenze dell'utente, come il tipo di cucina e il budget.

2. **Accuratezza**:
   - Le informazioni fornite dall'agente devono essere corrette e aggiornate.
   - Esempio: consigliare ristoranti attualmente aperti con buone recensioni invece di opzioni obsolete o chiuse.

3. **Intento dell'utente**:
   - L'agente dovrebbe dedurre l'intento dell'utente alla base della query per fornire le informazioni più pertinenti.
   - Esempio: se un utente chiede "hotel economici", l'agente dovrebbe dare la priorità alle opzioni a prezzi accessibili.

4. **Ciclo di feedback**:
   - Raccogliere e analizzare continuamente i feedback degli utenti aiuta l'agente a perfezionare il processo di valutazione della pertinenza.
   - Esempio: integrare le valutazioni e i feedback degli utenti sui consigli precedenti per migliorare le risposte future.

#### Tecniche pratiche per valutare la pertinenza

1. **Punteggio di pertinenza**:
   - Assegnare un punteggio di pertinenza a ogni elemento recuperato, in base a quanto corrisponde alla query e alle preferenze dell'utente.
   - Esempio:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Filtraggio e classificazione**:
   - Escludere gli elementi non pertinenti e ordinare quelli rimanenti in base ai rispettivi punteggi di pertinenza.
   - Esempio:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Elaborazione del linguaggio naturale (NLP)**:
   - Usare tecniche NLP per comprendere la query dell'utente e recuperare informazioni pertinenti.
   - Esempio:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integrazione del feedback degli utenti**:
   - Raccogliere i feedback degli utenti sui consigli forniti e usarli per modificare le valutazioni future della pertinenza.
   - Esempio:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Esempio: valutare la pertinenza con un agente di viaggio

Ecco un esempio pratico di come un agente di viaggio può valutare la pertinenza dei consigli di viaggio:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Ricerca basata sull'intento

La ricerca basata sull'intento consiste nel comprendere e interpretare lo scopo o l'obiettivo sottostante alla query di un utente, per recuperare e generare le informazioni più pertinenti e utili. Questo approccio va oltre la semplice corrispondenza delle parole chiave e si concentra sulla comprensione delle reali esigenze e del contesto dell'utente.

#### Concetti chiave della ricerca basata sull'intento

1. **Comprendere l'intento dell'utente**:
   - L'intento dell'utente può essere classificato in tre tipi principali: informativo, navigazionale e transazionale.
     - **Intento informativo**: L'utente cerca informazioni su un argomento (ad esempio, "Quali sono i migliori musei di Parigi?").
     - **Intento navigazionale**: L'utente vuole raggiungere un sito web o una pagina specifici (ad esempio, "sito ufficiale del Museo del Louvre").
     - **Intento transazionale**: L'utente intende effettuare una transazione, come prenotare un volo o fare un acquisto (ad esempio, "Prenota un volo per Parigi").

2. **Consapevolezza del contesto**:
   - Analizzare il contesto della query dell'utente aiuta a identificarne accuratamente l'intento. Ciò include considerare le interazioni precedenti, le preferenze dell'utente e i dettagli specifici della query corrente.

3. **Elaborazione del linguaggio naturale (NLP)**:
   - Si usano tecniche NLP per comprendere e interpretare le query in linguaggio naturale fornite dagli utenti. Ciò comprende attività come il riconoscimento delle entità, l'analisi del sentiment e l'analisi sintattica delle query.

4. **Personalizzazione**:
   - Personalizzare i risultati della ricerca in base alla cronologia, alle preferenze e ai feedback dell'utente migliora la pertinenza delle informazioni recuperate.

#### Esempio pratico: ricerca basata sull'intento con un agente di viaggio

Prendiamo come esempio un agente di viaggio per vedere come implementare la ricerca basata sull'intento.

1. **Raccolta delle preferenze dell’utente**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Comprensione dell’intento dell’utente**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Consapevolezza del contesto**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Ricerca e personalizzazione dei risultati**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Esempio di utilizzo**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Generare codice come strumento

Gli agenti che generano codice utilizzano modelli di IA per scrivere ed eseguire codice, risolvendo problemi complessi e automatizzando attività.

### Agenti che generano codice

Gli agenti che generano codice utilizzano modelli di IA generativa per scrivere ed eseguire codice. Questi agenti possono risolvere problemi complessi, automatizzare attività e fornire informazioni preziose generando ed eseguendo codice in vari linguaggi di programmazione.

#### Applicazioni pratiche

1. **Generazione automatica di codice**: Genera frammenti di codice per attività specifiche, come l’analisi dei dati, il web scraping o il machine learning.
2. **SQL come RAG**: Usa query SQL per recuperare e manipolare dati dai database.
3. **Risoluzione dei problemi**: Crea ed esegui codice per risolvere problemi specifici, ad esempio ottimizzando algoritmi o analizzando dati.

#### Esempio: agente che genera codice per l’analisi dei dati

Immagina di progettare un agente che genera codice. Ecco come potrebbe funzionare:

1. **Attività**: Analizzare un set di dati per individuare tendenze e modelli.
2. **Passaggi**:
   - Caricare il set di dati in uno strumento di analisi dei dati.
   - Generare query SQL per filtrare e aggregare i dati.
   - Eseguire le query e recuperare i risultati.
   - Usare i risultati per generare visualizzazioni e approfondimenti.
3. **Risorse necessarie**: Accesso al set di dati, strumenti di analisi dei dati e funzionalità SQL.
4. **Esperienza**: Usare i risultati delle analisi precedenti per migliorare l’accuratezza e la pertinenza delle analisi future.

### Esempio: agente che genera codice per l’agente di viaggio

In questo esempio, progetteremo un agente che genera codice, Travel Agent, per aiutare gli utenti a pianificare i propri viaggi generando ed eseguendo codice. Questo agente può gestire attività come recuperare le opzioni di viaggio, filtrare i risultati e compilare un itinerario usando l’IA generativa.

#### Panoramica dell’agente che genera codice

1. **Raccolta delle preferenze dell’utente**: Raccoglie dati dall’utente, come la destinazione, le date del viaggio, il budget e gli interessi.
2. **Generazione di codice per recuperare i dati**: Genera frammenti di codice per recuperare dati su voli, hotel e attrazioni.
3. **Esecuzione del codice generato**: Esegue il codice generato per recuperare informazioni in tempo reale.
4. **Generazione dell’itinerario**: Compila i dati recuperati in un piano di viaggio personalizzato.
5. **Adeguamento in base al feedback**: Riceve il feedback dell’utente e, se necessario, rigenera il codice per perfezionare i risultati.

#### Implementazione dettagliata

1. **Raccolta delle preferenze dell’utente**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generazione di codice per recuperare i dati**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Esecuzione del codice generato**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Generazione dell’itinerario**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Adeguamento in base al feedback**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Sfruttare la consapevolezza dell’ambiente e il ragionamento

Basarsi sullo schema della tabella può effettivamente migliorare il processo di generazione delle query, sfruttando la consapevolezza dell’ambiente e il ragionamento.

Ecco un esempio di come si può fare:

1. **Comprensione dello schema**: Il sistema comprenderà lo schema della tabella e userà queste informazioni per contestualizzare la generazione delle query.
2. **Adeguamento in base al feedback**: Il sistema adeguerà le preferenze dell’utente in base al feedback e stabilirà quali campi dello schema devono essere aggiornati.
3. **Generazione ed esecuzione delle query**: Il sistema genererà ed eseguirà query per recuperare dati aggiornati su voli e hotel in base alle nuove preferenze.

Ecco un esempio aggiornato di codice Python che integra questi concetti:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Spiegazione: prenotazione basata sul feedback

1. **Consapevolezza dello schema**: Il `schema` dizionario `favorites` e `avoid`, con gli adeguamenti corrispondenti.
2. **Adeguamento delle preferenze (`adjust_based_on_feedback` metodo)**: Questo metodo adegua le preferenze in base al feedback dell’utente e allo schema.
3. **Adeguamenti basati sull’ambiente (`adjust_based_on_environment` metodo)**: Questo metodo personalizza gli adeguamenti in base allo schema e al feedback.
4. **Generazione ed esecuzione delle query**: Il sistema genera codice per recuperare dati aggiornati su voli e hotel in base alle preferenze adeguate e simula l’esecuzione di queste query.
5. **Generazione dell’itinerario**: Il sistema crea un itinerario aggiornato sulla base dei nuovi dati relativi a voli, hotel e attrazioni.

Rendendo il sistema consapevole dell’ambiente e basando il ragionamento sullo schema, è possibile generare query più accurate e pertinenti, ottenendo consigli di viaggio migliori e un’esperienza utente più personalizzata.

### Usare SQL come generazione aumentata dal recupero (RAG) tecnica

SQL (Structured Query Language) è uno strumento potente per interagire con i database. Se utilizzato nell’ambito di un approccio di generazione aumentata dal recupero (RAG) SQL può recuperare dati pertinenti dai database per fornire informazioni e generare risposte o azioni negli agenti di IA. Vediamo come usare SQL come tecnica RAG nel contesto di Travel Agent.

#### Concetti chiave

1. **Interazione con il database**:
   - SQL viene usato per interrogare i database, recuperare informazioni pertinenti e manipolare i dati.
   - Esempio: recuperare dettagli sui voli, informazioni sugli hotel e attrazioni da un database di viaggi.

2. **Integrazione con RAG**:
   - Le query SQL vengono generate in base ai dati forniti e alle preferenze dell’utente.
   - I dati recuperati vengono quindi usati per generare consigli o azioni personalizzati.

3. **Generazione dinamica delle query**:
   - L’agente di IA genera query SQL dinamiche in base al contesto e alle esigenze dell’utente.
   - Esempio: personalizzare le query SQL per filtrare i risultati in base al budget, alle date e agli interessi.

#### Applicazioni

- **Generazione automatica di codice**: Generare frammenti di codice per attività specifiche.
- **SQL come RAG**: Usare query SQL per manipolare i dati.
- **Risoluzione dei problemi**: Creare ed eseguire codice per risolvere problemi.

**Esempio**:
Un agente per l’analisi dei dati:

1. **Attività**: Analizzare un set di dati per individuare tendenze.
2. **Passaggi**:
   - Caricare il set di dati.
   - Generare query SQL per filtrare i dati.
   - Eseguire le query e recuperare i risultati.
   - Generare visualizzazioni e approfondimenti.
3. **Risorse**: Accesso al set di dati, funzionalità SQL.
4. **Esperienza**: Usare i risultati precedenti per migliorare le analisi future.

#### Esempio pratico: uso di SQL in Travel Agent

1. **Raccolta delle preferenze dell’utente**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generazione di query SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Esecuzione di query SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Generazione di consigli**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Query SQL di esempio

1. **Query sui voli**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Query sugli hotel**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Query sulle attrazioni**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Sfruttando SQL nell’ambito della generazione aumentata dal recupero (RAG) gli agenti di IA come Travel Agent possono recuperare e utilizzare dinamicamente dati pertinenti per fornire consigli accurati e personalizzati.

### Esempio di metacognizione

Per mostrare un’implementazione della metacognizione, creiamo un semplice agente che *riflette sul proprio processo decisionale* mentre risolve un problema. In questo esempio, realizzeremo un sistema in cui un agente cerca di ottimizzare la scelta di un hotel, ma poi valuta il proprio ragionamento e adegua la propria strategia quando commette errori o compie scelte non ottimali.

Simuleremo questo processo con un semplice esempio in cui l’agente seleziona gli hotel in base a una combinazione di prezzo e qualità, ma «riflette» sulle proprie decisioni e si adegua di conseguenza.

#### Come illustra questo esempio la metacognizione:

1. **Decisione iniziale**: L’agente sceglierà l’hotel più economico, senza considerare l’impatto sulla qualità.
2. **Riflessione e valutazione**: Dopo la scelta iniziale, l’agente verificherà, usando il feedback dell’utente, se l’hotel è una scelta «scadente». Se scopre che la qualità dell’hotel era troppo bassa, riflette sul proprio ragionamento.
3. **Adeguamento della strategia**: L’agente adegua la propria strategia in base alla riflessione, passando da «più economico» a «highest_quality», migliorando così il proprio processo decisionale nelle iterazioni successive.

Ecco un esempio:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Capacità metacognitive degli agenti

Il punto fondamentale è la capacità dell’agente di:
- Valutare le proprie scelte precedenti e il proprio processo decisionale.
- Adeguare la propria strategia in base a tale riflessione: metacognizione in azione.

Questa è una forma semplice di metacognizione, in cui il sistema è in grado di adeguare il proprio processo di ragionamento in base al feedback interno.

### Conclusione

La metacognizione è uno strumento potente che può migliorare notevolmente le capacità degli agenti di IA. Integrando processi metacognitivi, è possibile progettare agenti più intelligenti, adattabili ed efficienti. Consulta le risorse aggiuntive per approfondire l’affascinante mondo della metacognizione negli agenti di IA.

### Altre domande sul modello di progettazione della metacognizione?

Unisciti al [Discord di Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) per incontrare altri studenti, partecipare alle sessioni di ricevimento e trovare risposte alle tue domande sugli agenti di IA.

## Lezione precedente

[Modello di progettazione multi-agente](../08-multi-agent/README.md)

## Lezione successiva

[Agenti di IA in produzione](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->