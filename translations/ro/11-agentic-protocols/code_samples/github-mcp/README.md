# Exemplu de server MCP GitHub

## Descriere

Aceasta a fost o demonstrație creată pentru hackathonul AI Agents, organizat de Microsoft Reactor.

Instrumentele sunt folosite pentru a recomanda proiecte de hackathon pe baza depozitelor GitHub ale unui utilizator.
Acest lucru se realizează astfel:

1. **Agentul GitHub** - Folosește serverul MCP GitHub pentru a prelua depozitele și informații despre acestea.
2. **Agentul Hackathon** - Preia datele de la Agentul GitHub și generează idei creative de proiecte pentru hackathon, pe baza proiectelor, limbajelor utilizate de utilizator și a secțiunilor tematice ale hackathonului AI Agents.
3. **Agentul Evenimente** - Pe baza sugestiilor agentului Hackathon, agentul Evenimente va recomanda evenimente relevante din seria AI Agent Hackathon.
## Rularea codului 

### Instalarea dependențelor

Această interfață Chainlit opțională folosește integrarea MCP încorporată în Chainlit. Chainlit
2.12.0 necesită în prezent `mcp<2`, în timp ce celelalte exemple MCP din curs folosesc
MCP SDK 2.3.0. Păstrează această demonstrație în propriul mediu virtual:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variabile de mediu

Această demonstrație folosește Microsoft Agent Framework, Azure OpenAI Service, serverul MCP GitHub și Azure AI Search.

Asigură-te că ai setate variabilele de mediu corespunzătoare pentru a folosi aceste instrumente:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Rularea serverului Chainlit

Pentru a vă conecta la serverul MCP, această demonstrație folosește Chainlit ca interfață de chat. 

Pentru a rula serverul, folosește următoarea comandă în terminal:

```bash
chainlit run app.py -w
```

Aceasta ar trebui să pornească serverul Chainlit la `localhost:8000` și să populeze indexul Azure AI Search cu conținutul `event-descriptions.md`. 

## Conectarea la serverul MCP

Pentru a te conecta la serverul MCP GitHub, selectează pictograma „plug” de sub caseta de chat „Type your message here..”:

![Conectare MCP](../../../../../translated_images/ro/mcp-chainlit-1.7ed66d648e3cfb28.webp)

De acolo, poți face clic pe „Connect an MCP” pentru a adăuga comanda de conectare la serverul MCP GitHub:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Înlocuiește „[YOUR PERSONAL ACCESS TOKEN]” cu tokenul tău real de acces personal. 

După conectare, ar trebui să vezi un (1) lângă pictograma plug, ceea ce confirmă că este conectat. Dacă nu, încearcă să repornești serverul Chainlit cu `chainlit run app.py -w`.

## Utilizarea demonstrației 

Pentru a porni fluxul de lucru al agenților care recomandă proiecte de hackathon, poți scrie un mesaj precum: 

„Recomandă proiecte de hackathon pentru utilizatorul GitHub koreyspace”

Agentul Router va analiza solicitarea ta și va determina care combinație de agenți (GitHub, Hackathon și Evenimente) este cea mai potrivită pentru a răspunde întrebării tale. Agenții lucrează împreună pentru a oferi recomandări cuprinzătoare, bazate pe analiza depozitelor GitHub, generarea de idei de proiecte și evenimente tehnologice relevante.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->