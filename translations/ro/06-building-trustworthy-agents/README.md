[![Agenți AI de încredere](../../../translated_images/ro/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Crearea unor agenți AI de încredere

## Introducere

În această lecție vom aborda:

- Cum să creați și să implementați agenți AI siguri și eficienți
- Considerații importante privind securitatea la dezvoltarea agenților AI.
- Cum să protejați confidențialitatea datelor și a utilizatorilor la dezvoltarea agenților AI.

## Obiective de învățare

După finalizarea acestei lecții, veți ști cum să:

- Identificați și atenuați riscurile la crearea agenților AI.
- Implementați măsuri de securitate pentru a vă asigura că datele și accesul sunt gestionate corespunzător.
- Creați agenți AI care protejează confidențialitatea datelor și oferă o experiență de utilizare de calitate.

## Siguranță

Mai întâi, să vedem cum putem crea aplicații sigure bazate pe agenți. Siguranța înseamnă că agentul AI funcționează conform proiectării. În calitate de creatori de aplicații bazate pe agenți, avem la dispoziție metode și instrumente pentru a maximiza siguranța:

### Crearea unui cadru pentru mesajul de sistem

Dacă ați creat vreodată o aplicație AI folosind modele lingvistice mari (MLM-uri), cunoașteți importanța proiectării unui prompt de sistem sau a unui mesaj de sistem robust. Aceste prompturi stabilesc regulile meta, instrucțiunile și îndrumările privind modul în care MLM-ul va interacționa cu utilizatorul și cu datele.

În cazul agenților AI, promptul de sistem este și mai important, deoarece aceștia au nevoie de instrucțiuni foarte specifice pentru a îndeplini sarcinile pe care le-am conceput pentru ei.

Pentru a crea prompturi de sistem scalabile, putem folosi un cadru pentru mesajul de sistem, cu ajutorul căruia să construim unul sau mai mulți agenți în aplicația noastră:

![Crearea unui cadru pentru mesajul de sistem](../../../translated_images/ro/system-message-framework.3a97368c92d11d68.webp)

#### Pasul 1: Creați un mesaj meta de sistem 

Promptul meta va fi folosit de un MLM pentru a genera prompturile de sistem ale agenților pe care îi creăm. Îl concepem ca pe un șablon, astfel încât să putem crea eficient mai mulți agenți, dacă este nevoie.

Iată un exemplu de mesaj meta de sistem pe care l-am oferi MLM-ului:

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

#### Pasul 3: Furnizați MLM-ului mesajul de sistem de bază

Acum putem optimiza acest mesaj de sistem, furnizând mesajul meta de sistem ca mesaj de sistem, împreună cu mesajul nostru de sistem de bază.

Astfel, vom obține un mesaj de sistem conceput mai bine pentru a ne îndruma agenții AI:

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

Avantajul acestui cadru pentru mesajul de sistem este că facilitează scalarea creării mesajelor de sistem pentru mai mulți agenți și vă permite să le îmbunătățiți în timp. Rareori un mesaj de sistem va funcționa de la prima încercare pentru întregul caz de utilizare. Posibilitatea de a face mici ajustări și îmbunătățiri, modificând mesajul de sistem de bază și procesându-l prin sistem, vă va permite să comparați și să evaluați rezultatele.

## Înțelegerea amenințărilor

Pentru a crea agenți AI de încredere, este important să înțelegeți și să atenuați riscurile și amenințările la adresa agentului AI. Să analizăm doar câteva dintre amenințările la adresa agenților AI și cum vă puteți planifica și pregăti mai bine pentru acestea.

![Înțelegerea amenințărilor](../../../translated_images/ro/understanding-threats.89edeada8a97fc0f.webp)

### Sarcini și instrucțiuni

**Descriere:** Atacatorii încearcă să schimbe instrucțiunile sau obiectivele agentului AI prin prompturi sau manipularea intrărilor.

**Măsuri de atenuare**: Efectuați verificări de validare și filtrați intrările pentru a detecta prompturile potențial periculoase înainte ca acestea să fie procesate de agentul AI. Deoarece aceste atacuri necesită, de regulă, interacțiuni frecvente cu agentul, limitarea numărului de ture dintr-o conversație este o altă modalitate de a preveni astfel de atacuri.

### Accesul la sisteme critice

**Descriere**: Dacă un agent AI are acces la sisteme și servicii care stochează date sensibile, atacatorii pot compromite comunicarea dintre agent și aceste servicii. Acestea pot fi atacuri directe sau încercări indirecte de a obține informații despre aceste sisteme prin intermediul agentului.

**Măsuri de atenuare**: Pentru a preveni astfel de atacuri, agenții AI ar trebui să aibă acces la sisteme numai atunci când este necesar. Comunicarea dintre agent și sistem ar trebui, de asemenea, securizată. Implementarea autentificării și a controlului accesului este o altă modalitate de a proteja aceste informații.

### Supraîncărcarea resurselor și serviciilor

**Descriere:** Agenții AI pot accesa diverse instrumente și servicii pentru a îndeplini sarcini. Atacatorii pot folosi această capacitate pentru a ataca aceste servicii, trimițând un volum mare de solicitări prin intermediul agentului AI, ceea ce poate duce la defecțiuni ale sistemului sau la costuri ridicate.

**Măsuri de atenuare:** Implementați politici care să limiteze numărul de solicitări pe care un agent AI le poate trimite unui serviciu. Limitarea numărului de ture din conversație și a solicitărilor către agentul AI este o altă modalitate de a preveni astfel de atacuri.

### Otrăvirea bazei de cunoștințe

**Descriere:** Acest tip de atac nu vizează direct agentul AI, ci baza de cunoștințe și alte servicii pe care le va utiliza agentul AI. Acesta poate implica alterarea datelor sau a informațiilor pe care agentul AI le va folosi pentru a îndeplini o sarcină, ceea ce poate duce la răspunsuri părtinitoare sau neintenționate pentru utilizator.

**Măsuri de atenuare:** Verificați în mod regulat datele pe care agentul AI le va folosi în fluxurile sale de lucru. Asigurați-vă că accesul la aceste date este securizat și că acestea pot fi modificate numai de persoane de încredere, pentru a evita acest tip de atac.

### Erori în cascadă

**Descriere:** Agenții AI accesează diverse instrumente și servicii pentru a îndeplini sarcini. Erorile provocate de atacatori pot duce la defecțiuni în alte sisteme la care este conectat agentul AI, extinzând atacul și îngreunând diagnosticarea problemelor.

**Măsuri de atenuare**: O metodă de prevenire este să limitați mediul în care funcționează agentul AI, de exemplu, executând sarcinile într-un container Docker, pentru a preveni atacurile directe asupra sistemului. Crearea unor mecanisme de rezervă și a unei logici de reîncercare atunci când anumite sisteme răspund cu o eroare este o altă modalitate de a preveni defecțiunile majore ale sistemului.

## Intervenția unei persoane

O altă modalitate eficientă de a crea sisteme cu agenți AI de încredere este folosirea intervenției unei persoane. Astfel se creează un flux în care utilizatorii pot oferi feedback agenților pe parcursul execuției. În esență, utilizatorii acționează ca agenți într-un sistem cu mai mulți agenți, aprobând sau oprind procesul în curs.

![Intervenția unei persoane](../../../translated_images/ro/human-in-the-loop.5f0068a678f62f4f.webp)

Iată un fragment de cod care arată cum este implementat acest concept folosind Microsoft Agent Framework:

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

Crearea unor agenți AI de încredere necesită o proiectare atentă, măsuri de securitate robuste și îmbunătățiri continue. Prin implementarea unor sisteme structurate de prompturi meta, înțelegerea amenințărilor potențiale și aplicarea strategiilor de atenuare, dezvoltatorii pot crea agenți AI care sunt atât siguri, cât și eficienți. În plus, abordarea care implică intervenția unei persoane asigură că agenții AI rămân aliniați la nevoile utilizatorilor, reducând în același timp riscurile. Pe măsură ce AI continuă să evolueze, o abordare proactivă în ceea ce privește securitatea, confidențialitatea și considerațiile etice va fi esențială pentru consolidarea încrederii și fiabilității sistemelor bazate pe AI.

## Exemple de cod

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Demonstrație pas cu pas a cadrului de mesaje de sistem bazat pe prompturi meta.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Etape de aprobare înainte de acțiune, clasificarea nivelurilor de risc și jurnalizarea auditurilor pentru agenți de încredere.

### Aveți mai multe întrebări despre crearea unor agenți AI de încredere?

Alăturați-vă [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările despre agenții AI.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI responsabilă pentru Microsoft Foundry</a>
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