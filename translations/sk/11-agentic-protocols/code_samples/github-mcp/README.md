# Príklad servera Github MCP

## Popis

Išlo o ukážkovú aplikáciu vytvorenú pre hackathon AI Agents, ktorý organizoval Microsoft Reactor.

Tento nástroj odporúča projekty na hackathon na základe repozitárov Github používateľa.
Funguje to takto:

1. **Agent Github** - Pomocou servera Github MCP načíta repozitáre a informácie o nich.
2. **Agent hackathonu** - Prevezme údaje od agenta Github a navrhne kreatívne nápady na projekty pre hackathon na základe projektov, jazykov používaných používateľom a tematických oblastí hackathonu AI Agents.
3. **Agent podujatí** - Na základe návrhu agenta hackathonu odporučí relevantné podujatia zo série hackathonov AI Agent.
## Spustenie kódu 

### Inštalácia závislostí

Toto voliteľné používateľské rozhranie Chainlit používa vstavanú integráciu MCP v Chainlit. Chainlit
2.12.0 momentálne vyžaduje `mcp<2`, zatiaľ čo ostatné ukážky MCP v kurze používajú
MCP SDK 2.3.0. Túto ukážku spúšťajte v samostatnom virtuálnom prostredí:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Premenné prostredia

Táto ukážka používa Microsoft Agent Framework, Azure OpenAI Service, server Github MCP a Azure AI Search.

Uistite sa, že máte nastavené správne premenné prostredia na používanie týchto nástrojov:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Spustenie servera Chainlit

Na pripojenie k serveru MCP táto ukážka používa Chainlit ako chatovacie rozhranie. 

Server spustíte v termináli nasledujúcim príkazom:

```bash
chainlit run app.py -w
```

Tým by sa mal spustiť server Chainlit na adrese `localhost:8000` a zároveň naplniť index Azure AI Search obsahom `event-descriptions.md`. 

## Pripojenie k serveru MCP

Ak sa chcete pripojiť k serveru Github MCP, vyberte ikonu „zástrčky“ pod chatovacím poľom „Sem napíšte správu..“:

![Pripojenie k MCP](../../../../../translated_images/sk/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Odtiaľ môžete kliknúť na možnosť „Connect an MCP“ a pridať príkaz na pripojenie k serveru Github MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Nahraďte „[YOUR PERSONAL ACCESS TOKEN]“ svojím skutočným osobným prístupovým tokenom. 

Po pripojení by sa vedľa ikony zástrčky mala zobraziť číslica (1), ktorá potvrdzuje, že pripojenie je aktívne. Ak sa nezobrazí, skúste reštartovať server Chainlit pomocou príkazu `chainlit run app.py -w`.

## Používanie ukážky 

Ak chcete spustiť pracovný postup agenta na odporúčanie projektov pre hackathon, môžete napísať napríklad: 

„Odporuč projekty na hackathon používateľovi Github koreyspace“

Smerovací agent zanalyzuje vašu požiadavku a určí, ktorá kombinácia agentov (Github, hackathon a podujatia) je najvhodnejšia na jej vybavenie. Agenti spolupracujú, aby poskytli komplexné odporúčania na základe analýzy repozitárov Github, tvorby nápadov na projekty a relevantných technologických podujatí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->