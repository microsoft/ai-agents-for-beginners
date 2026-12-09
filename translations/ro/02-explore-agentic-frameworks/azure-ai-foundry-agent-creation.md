# Creați un agent în Microsoft Foundry

În acest exercițiu, creați un agent prompt într-un proiect Microsoft Foundry și îl testați cu informații fictive despre zboruri. Foundry stochează o versiune a modelului, instrucțiunile și instrumentele, apoi rulează bucla agentului prompt atunci când îl invocați. Acest exercițiu nu se conectează la o companie aeriană reală și nu rezervă zboruri.

## Cerințe preliminare

- Un abonament Azure și un proiect Microsoft Foundry cu un model de chat implementat.
- Rolul **Foundry User** în proiect. Urmați [Configurarea cursului](../00-course-setup/README.md) pentru a vă conecta și a verifica accesul.
- O implementare de model disponibilă în regiunea proiectului dvs. Apelurile către model pot genera costuri.

## Creați un agent prompt

1. Deschideți [Microsoft Foundry](https://ai.azure.com) și selectați proiectul dvs.
2. Pe pagina de pornire a proiectului, sub **Build an agent**, selectați **Create an agent**.
3. Introduceți un nume unic pentru agent, cum ar fi `flight-assistant-demo`.
4. Alegeți un model implementat.
5. Adăugați instrucțiuni precum:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Selectați **Create** pentru a deschide mediul de testare al agentului. Revizuiți și salvați definiția agentului dacă vi se solicită.

## Testați o conversație cu mai multe schimburi

1. Întrebați: `What time does Northstar 204 depart?`
2. Puneți o întrebare suplimentară: `Which cities does it connect?`
3. Confirmați că agentul răspunde pe baza instrucțiunilor fictive și înțelege întrebarea suplimentară în cadrul aceleiași conversații.

Agentul nu are date despre zboruri în timp real. Răspunsurile sale demonstrează comportamentul unui agent prompt bazat pe instrucțiuni; acestea nu reprezintă informații despre călătorii.

## Încercați versiunea preliminară a platformei Microsoft Copilot harness

Microsoft Copilot harness este un mediu de execuție opțional pentru un **agent prompt nou**, nu un tip de agent separat. Pentru a-l încerca în portal, creați un alt agent prompt și selectați **Use the Microsoft Copilot harness** în timpul creării. În versiunea preliminară actuală, nu puteți comuta un agent existent la acest mediu de execuție.

Proiectul trebuie să se afle într-o regiune acceptată și să aibă un model care acceptă raționamentul și apelarea instrumentelor. În mod implicit, versiunea preliminară activează instrumentele unui spațiu de lucru izolat, sub rezerva politicilor serviciului și ale organizației. Testați cu date fictive, verificați limitările versiunii preliminare din [ghidul Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) și nu utilizați această versiune preliminară pentru sarcini de producție.

Pentru fluxul SDK, consultați [exemplul executabil de Copilot harness pentru agent prompt](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Acesta creează un agent cu un nume unic, îl invocă printr-un punct final Responses asociat agentului și elimină conversația și agentul.

## Alegeți un agent găzduit atunci când aveți nevoie de propriul cod

Un agent găzduit urmează o cale de implementare diferită: furnizați codul aplicației și cadrul de lucru, iar Foundry rulează serviciul rezultat. Implementarea necesită permisiuni suplimentare pentru proiect și configurarea serviciului; o definiție de agent prompt sau un simplu `ResponsesHostServer` local nu implementează cod.

Urmați [ghidul de inițiere rapidă actual pentru agenții găzduiți](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) și [exemplul Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Acesta documentează permisiunile proiectului, cerințele preliminare pentru model și trasare, implementarea, invocarea și curățarea. Pentru diferența dintre agenții locali ai cadrului de lucru și agenții implementați, consultați [Lecția 16](../16-deploying-scalable-agents/README.md).

## Curățare

Ștergeți doar agentul demonstrativ pe care l-ați creat dacă nu mai aveți nevoie de el. Păstrați proiectul partajat și implementarea modelului dacă sunt utilizate de alte lecții sau de alți cursanți. Exemplul SDK harness elimină automat versiunea și conversația create de acesta.

## Lecturi suplimentare

- [Creați un agent prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agenți prompt în Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Utilizarea Microsoft Copilot harness cu agenți prompt (versiune preliminară)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Implementarea unui agent găzduit](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Controlul accesului bazat pe roluri în Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->