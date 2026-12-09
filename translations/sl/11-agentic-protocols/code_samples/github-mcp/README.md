# Primer strežnika Github MCP

## Opis

To je predstavitveni projekt, ustvarjen za hekaton AI Agents, ki ga je organiziral Microsoft Reactor.

Orodja priporočajo projekte za hekaton na podlagi uporabnikovih repozitorijev Github.
To poteka tako:

1. **Agent Github** - Uporablja strežnik Github MCP za pridobivanje repozitorijev in informacij o njih.
2. **Agent za hekaton** - Prevzame podatke od agenta Github in pripravi ustvarjalne zamisli za projekte hekatona na podlagi projektov, jezikov, ki jih uporablja uporabnik, in tematskih sklopov hekatona AI Agents.
3. **Agent za dogodke** - Na podlagi predloga agenta za hekaton agent za dogodke priporoči ustrezne dogodke iz serije hekatonov AI Agent.
## Zagon kode 

### Namestitev odvisnosti

Ta izbirni uporabniški vmesnik Chainlit uporablja Chainlitovo vgrajeno integracijo MCP. Chainlit
2.12.0 trenutno zahteva `mcp<2`, medtem ko drugi vzorčni primeri MCP v tečaju uporabljajo
MCP SDK 2.3.0. Ta predstavitveni projekt hranite v njegovem lastnem virtualnem okolju:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Spremenljivke okolja

Ta predstavitveni projekt uporablja Microsoft Agent Framework, Azure OpenAI Service, strežnik Github MCP in Azure AI Search.

Prepričajte se, da so nastavljene ustrezne spremenljivke okolja za uporabo teh orodij:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Zagon strežnika Chainlit

Za povezavo s strežnikom MCP ta predstavitveni projekt uporablja Chainlit kot vmesnik za klepet. 

Za zagon strežnika v terminalu uporabite naslednji ukaz:

```bash
chainlit run app.py -w
```

S tem bi se moral zagnati strežnik Chainlit na `localhost:8000`, prav tako pa bi se moral indeks Azure AI Search napolniti z vsebino `event-descriptions.md`. 

## Povezovanje s strežnikom MCP

Če se želite povezati s strežnikom Github MCP, izberite ikono »vtiča« pod poljem za klepet »Tukaj vnesite sporočilo..«:

![Povezava MCP](../../../../../translated_images/sl/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Nato lahko kliknete »Poveži MCP«, da dodate ukaz za povezavo s strežnikom Github MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" zamenjajte s svojim dejanskim žetonom za osebni dostop. 

Po vzpostavitvi povezave bi morali ob ikoni vtiča videti (1), kar potrjuje, da je povezava vzpostavljena. Če tega ne vidite, poskusite znova zagnati strežnik Chainlit z ukazom `chainlit run app.py -w`.

## Uporaba predstavitvenega projekta 

Če želite zagnati potek dela agenta, ki priporoča projekte za hekaton, lahko vnesete sporočilo, kot je: 

»Priporoči projekte za hekaton za uporabnika Github koreyspace«

Usmerjevalni agent bo analiziral vašo zahtevo in določil, katera kombinacija agentov (GitHub, hekaton in dogodki) je najprimernejša za obravnavo vaše poizvedbe. Agenti sodelujejo pri pripravi celovitih priporočil na podlagi analize repozitorijev GitHub, snovanja projektov in ustreznih tehnoloških dogodkov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->