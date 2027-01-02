# Primer strežnika GitHub MCP

## Opis

To je predstavitev, ustvarjena za hekaton AI Agents, ki ga je organiziral Microsoft Reactor.

Orodje se uporablja za priporočanje hekatonskih projektov na podlagi repozitorijev GitHub uporabnika.
To poteka tako:

1. **Agent GitHub** – S strežnikom GitHub MCP pridobi repozitorije in informacije o njih.
2. **Agent za hekaton** – Na podlagi podatkov agenta GitHub pripravi ustvarjalne zamisli za hekatonske projekte, pri čemer upošteva projekte, uporabljene jezike in projektne sklope hekatona AI Agents.
3. **Agent za dogodke** – Na podlagi predlogov agenta za hekaton agent za dogodke priporoči ustrezne dogodke iz serije hekatonov AI Agent.
## Zagon kode 

### Namestitev odvisnosti

Ta izbirni uporabniški vmesnik Chainlit uporablja Chainlitovo vgrajeno integracijo MCP. Chainlit
2.12.0 trenutno zahteva `mcp<2`, medtem ko drugi vzorci MCP v tečaju uporabljajo
MCP SDK 2.3.0. To predstavitev hranite v njenem lastnem navideznem okolju:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Spremenljivke okolja

Ta predstavitev uporablja Microsoft Agent Framework, Azure OpenAI Service, strežnik GitHub MCP in Azure AI Search.

Prepričajte se, da so nastavljene ustrezne spremenljivke okolja za uporabo teh orodij:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Zagon strežnika Chainlit

Za povezavo s strežnikom MCP ta predstavitev uporablja Chainlit kot vmesnik za klepet. 

Strežnik zaženete tako, da v terminalu uporabite naslednji ukaz:

```bash
chainlit run app.py -w
```

S tem bi se moral zagnati strežnik Chainlit na naslovu `localhost:8000` in hkrati napolniti indeks Azure AI Search z `event-descriptions.md` vsebino. 

## Povezovanje s strežnikom MCP

Če se želite povezati s strežnikom GitHub MCP, izberite ikono »vtiča« pod poljem za klepet »Vnesite sporočilo ...«:

![Povezava MCP](../../../../../translated_images/sl/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Nato lahko kliknete »Connect an MCP« in dodate ukaz za povezavo s strežnikom GitHub MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Zamenjajte "[YOUR PERSONAL ACCESS TOKEN]" s svojim dejanskim osebnim žetonom za dostop. 

Po vzpostavitvi povezave bi morali videti znak (1) ob ikoni vtiča, ki potrjuje, da je povezava vzpostavljena. Če ga ne vidite, poskusite znova zagnati strežnik Chainlit z ukazom `chainlit run app.py -w`.

## Uporaba predstavitve 

Če želite zagnati potek dela agenta za priporočanje hekatonskih projektov, lahko vnesete sporočilo, kot je: 

»Priporoči hekatonske projekte za uporabnika GitHub koreyspace«

Usmerjevalni agent bo analiziral vašo zahtevo in določil, katera kombinacija agentov (GitHub, Hackathon in dogodki) je najprimernejša za obravnavo vaše poizvedbe. Agenti sodelujejo pri pripravi celovitih priporočil na podlagi analize repozitorijev GitHub, snovanja projektov in ustreznih tehnoloških dogodkov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->