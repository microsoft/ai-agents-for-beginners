# Exemplu de server Github MCP

## Descriere

Aceasta este o demonstrație creată pentru hackathonul AI Agents organizat de Microsoft Reactor.

Instrumentul este folosit pentru a recomanda proiecte de hackathon pe baza depozitelor Github ale unui utilizator.
Acest lucru se realizează astfel:

1. **Agentul Github** - Folosește serverul Github MCP pentru a prelua depozitele și informații despre acestea.
2. **Agentul Hackathon** - Preia datele de la agentul Github și propune idei creative de proiecte pentru hackathon, pe baza proiectelor, limbajelor folosite de utilizator și categoriilor hackathonului AI Agents.
3. **Agentul Events** - Pe baza sugestiei agentului Hackathon, agentul Events va recomanda evenimente relevante din seria AI Agent Hackathon.
## Rularea codului 

### Instalarea dependențelor

Această interfață Chainlit opțională folosește integrarea MCP încorporată în Chainlit. Chainlit
2.12.0 necesită în prezent `mcp<2`, în timp ce celelalte exemple MCP ale cursului folosesc
SDK-ul MCP 2.3.0. Păstrați această demonstrație în propriul mediu virtual:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variabile de mediu

Această demonstrație folosește Microsoft Agent Framework, Azure OpenAI Service, serverul Github MCP și Azure AI Search.

Asigurați-vă că variabilele de mediu necesare pentru folosirea acestor instrumente sunt setate:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Rularea serverului Chainlit

Pentru a se conecta la serverul MCP, această demonstrație folosește Chainlit ca interfață de chat. 

Pentru a rula serverul, folosiți următoarea comandă în terminal:

```bash
chainlit run app.py -w
```

Aceasta ar trebui să pornească serverul Chainlit la `localhost:8000` și, de asemenea, să populeze indexul Azure AI Search cu `event-descriptions.md` conținutul. 

## Conectarea la serverul MCP

Pentru a vă conecta la serverul Github MCP, selectați pictograma „plug” de sub caseta de chat „Type your message here..”:

![Conectare MCP](../../../../../translated_images/ro/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Apoi puteți da clic pe „Connect an MCP” pentru a adăuga comanda de conectare la serverul Github MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Înlocuiți „[YOUR PERSONAL ACCESS TOKEN]” cu tokenul dvs. Personal Access Token real. 

După conectare, ar trebui să vedeți un (1) lângă pictograma plug, care confirmă conectarea. Dacă nu, încercați să reporniți serverul Chainlit cu `chainlit run app.py -w`.

## Utilizarea demonstrației 

Pentru a porni fluxul de lucru al agentului care recomandă proiecte de hackathon, puteți scrie un mesaj precum: 

„Recomandă proiecte de hackathon pentru utilizatorul Github koreyspace”

Agentul Router vă va analiza solicitarea și va stabili ce combinație de agenți (GitHub, Hackathon și Events) este cea mai potrivită pentru a vă răspunde solicitării. Agenții colaborează pentru a oferi recomandări cuprinzătoare, bazate pe analiza depozitelor GitHub, generarea de idei de proiecte și evenimente tehnologice relevante.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->