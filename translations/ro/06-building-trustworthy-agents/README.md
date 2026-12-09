[![Agenți AI de încredere](../../../translated_images/ro/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Crearea unor agenți AI de încredere

## Introducere

Această lecție va aborda:

- Cum să creați și să implementați agenți AI siguri și eficienți
- Considerații importante privind securitatea în dezvoltarea agenților AI.
- Cum să protejați datele și confidențialitatea utilizatorilor în dezvoltarea agenților AI.

## Obiective de învățare

După ce parcurgeți această lecție, veți ști cum să:

- Identificați și să atenuați riscurile la crearea agenților AI.
- Implementați măsuri de securitate pentru a vă asigura că datele și accesul sunt gestionate corespunzător.
- Creați agenți AI care protejează confidențialitatea datelor și oferă o experiență de calitate utilizatorilor.

## Siguranță

Mai întâi, să analizăm crearea unor aplicații agentice sigure. Siguranța înseamnă că agentul AI funcționează conform proiectării. În calitate de creatori ai aplicațiilor agentice, avem la dispoziție metode și instrumente pentru a maximiza siguranța:

### Crearea unui cadru pentru mesajele de sistem

Dacă ați creat vreodată o aplicație AI folosind modele lingvistice mari (LLM-uri), știți cât de important este să concepeți un prompt de sistem sau un mesaj de sistem robust. Aceste prompturi stabilesc metaregulile, instrucțiunile și îndrumările privind modul în care LLM-ul va interacționa cu utilizatorul și cu datele.

Pentru agenții AI, promptul de sistem este și mai important, deoarece agenții AI vor avea nevoie de instrucțiuni foarte specifice pentru a îndeplini sarcinile pe care le-am proiectat pentru ei.

Pentru a crea prompturi de sistem scalabile, putem folosi un cadru pentru mesaje de sistem ca să construim unul sau mai mulți agenți în aplicația noastră:

![Crearea unui cadru pentru mesajele de sistem](../../../translated_images/ro/system-message-framework.3a97368c92d11d68.webp)

#### Pasul 1: Creați un mesaj meta de sistem 

Promptul meta va fi folosit de un LLM pentru a genera prompturile de sistem pentru agenții pe care îi creăm. Îl concepem ca pe un șablon, astfel încât să putem crea eficient mai mulți agenți, dacă este necesar.

Iată un exemplu de mesaj meta de sistem pe care l-am furniza LLM-ului:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Pasul 2: Creați un prompt de bază

Următorul pas este să creați un prompt de bază care să descrie agentul AI. Ar trebui să includeți rolul agentului, sarcinile pe care le va îndeplini și orice alte responsabilități ale acestuia.

Iată un exemplu:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Pasul 3: Furnizați LLM-ului un mesaj de sistem de bază

Acum putem optimiza acest mesaj de sistem furnizând mesajul meta de sistem ca mesaj de sistem, împreună cu mesajul nostru de sistem de bază.

Astfel, vom obține un mesaj de sistem conceput mai bine pentru a ne ghida agenții AI:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Pasul 4: Iterați și îmbunătățiți

Avantajul acestui cadru pentru mesajele de sistem este că facilitează crearea mesajelor de sistem pentru mai mulți agenți la scară mai mare, precum și îmbunătățirea mesajelor de sistem în timp. Rareori un mesaj de sistem va funcționa de la prima încercare pentru întregul caz de utilizare. Posibilitatea de a face mici ajustări și îmbunătățiri, modificând mesajul de sistem de bază și rulându-l prin sistem, vă va permite să comparați și să evaluați rezultatele.

## Înțelegerea amenințărilor

Pentru a crea agenți AI de încredere, este important să înțelegeți și să atenuați riscurile și amenințările la adresa agentului AI. Să analizăm doar câteva dintre diferitele amenințări la adresa agenților AI și modul în care vă puteți planifica și pregăti mai bine pentru acestea.

![Înțelegerea amenințărilor](../../../translated_images/ro/understanding-threats.89edeada8a97fc0f.webp)

### Sarcini și instrucțiuni

**Descriere:** Atacatorii încearcă să schimbe instrucțiunile sau obiectivele agentului AI prin prompturi sau prin manipularea intrărilor.

**Atenuare**: Efectuați verificări de validare și aplicați filtre pentru intrări, ca să detectați prompturile potențial periculoase înainte ca agentul AI să le proceseze. Deoarece aceste atacuri necesită, de obicei, interacțiuni frecvente cu agentul, limitarea numărului de ture dintr-o conversație este o altă modalitate de a preveni astfel de atacuri.

### Accesul la sistemele critice

**Descriere**: Dacă un agent AI are acces la sisteme și servicii care stochează date sensibile, atacatorii pot compromite comunicarea dintre agent și aceste servicii. Acestea pot fi atacuri directe sau încercări indirecte de a obține informații despre aceste sisteme prin intermediul agentului.

**Atenuare**: Agenții AI ar trebui să aibă acces la sisteme doar atunci când este necesar, pentru a preveni astfel de atacuri. Comunicarea dintre agent și sistem ar trebui, de asemenea, să fie securizată. Implementarea autentificării și a controlului accesului este o altă modalitate de a proteja aceste informații.

### Supraîncărcarea resurselor și serviciilor

**Descriere:** Agenții AI pot accesa diverse instrumente și servicii pentru a îndeplini sarcini. Atacatorii pot folosi această capacitate pentru a ataca aceste servicii trimițând un volum mare de solicitări prin intermediul agentului AI, ceea ce poate duce la defecțiuni ale sistemului sau la costuri ridicate.

**Atenuare:** Implementați politici care să limiteze numărul de solicitări pe care un agent AI le poate trimite unui serviciu. Limitarea numărului de ture de conversație și a solicitărilor adresate agentului AI este o altă modalitate de a preveni astfel de atacuri.

### Otrăvirea bazei de cunoștințe

**Descriere:** Acest tip de atac nu vizează direct agentul AI, ci baza de cunoștințe și alte servicii pe care le va folosi agentul AI. Atacul poate implica alterarea datelor sau a informațiilor pe care agentul AI le va folosi pentru a îndeplini o sarcină, ceea ce duce la răspunsuri părtinitoare sau neintenționate pentru utilizator.

**Atenuare:** Verificați periodic datele pe care agentul AI le va folosi în fluxurile sale de lucru. Asigurați-vă că accesul la aceste date este securizat și că ele pot fi modificate numai de persoane de încredere, pentru a evita acest tip de atac.

### Erori în cascadă

**Descriere:** Agenții AI accesează diverse instrumente și servicii pentru a îndeplini sarcini. Erorile provocate de atacatori pot duce la defecțiuni ale altor sisteme la care este conectat agentul AI, extinzând atacul și îngreunând diagnosticarea problemelor.

**Atenuare**: O metodă de a evita acest lucru este să operați agentul AI într-un mediu limitat, de exemplu, executând sarcinile într-un container Docker, pentru a preveni atacurile directe asupra sistemului. Crearea unor mecanisme de rezervă și a unei logici de reîncercare atunci când anumite sisteme răspund cu o eroare este o altă modalitate de a preveni defecțiunile majore ale sistemului.

## Intervenția omului în buclă

O altă modalitate eficientă de a crea sisteme de agenți AI de încredere este utilizarea intervenției omului în buclă. Aceasta creează un flux în care utilizatorii pot oferi feedback agenților în timpul execuției. Utilizatorii acționează, în esență, ca agenți într-un sistem cu mai mulți agenți, aprobând sau încheind procesul aflat în desfășurare.

![Intervenția omului în buclă](../../../translated_images/ro/human-in-the-loop.5f0068a678f62f4f.webp)

Iată un fragment de cod care folosește Microsoft Agent Framework și arată cum este implementat acest concept:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Concluzie

Crearea unor agenți AI de încredere necesită o proiectare atentă, măsuri de securitate solide și iterații continue. Prin implementarea unor sisteme structurate de prompturi meta, înțelegerea amenințărilor potențiale și aplicarea strategiilor de atenuare, dezvoltatorii pot crea agenți AI siguri și eficienți. În plus, adoptarea unei abordări bazate pe intervenția omului în buclă asigură faptul că agenții AI rămân aliniați la nevoile utilizatorilor, minimizând totodată riscurile. Pe măsură ce AI continuă să evolueze, o abordare proactivă în ceea ce privește securitatea, confidențialitatea și considerentele etice va fi esențială pentru a consolida încrederea și fiabilitatea sistemelor bazate pe AI.

## Exemple de cod

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Demonstrație pas cu pas a cadrului pentru prompturi meta și mesaje de sistem.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Porți de aprobare înainte de acțiune, clasificarea riscurilor pe niveluri și jurnalizarea auditurilor pentru agenți de încredere.

### Aveți mai multe întrebări despre crearea unor agenți AI de încredere?

Alăturați-vă comunității [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a cunoaște alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările despre agenții AI.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI responsabil pentru Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluare și observabilitate în Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Mesaje de sistem pentru siguranță</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Șablon de evaluare a riscurilor</a>

## Lecția anterioară

[RAG agentic](../05-agentic-rag/README.md)

## Lecția următoare

[Model de proiectare pentru planificare](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->