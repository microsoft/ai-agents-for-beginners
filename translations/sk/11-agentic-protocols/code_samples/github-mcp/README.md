# Príklad servera Github MCP

## Popis

Toto bola ukážka vytvorená pre hackathon AI Agents, ktorý sa konal v rámci Microsoft Reactor.

Tento nástroj sa používa na odporúčanie hackathonových projektov na základe repozitárov GitHub používateľa.
Dosahuje sa to takto:

1. **Agent GitHub** - Pomocou servera Github MCP načítať repozitáre a informácie o nich.
2. **Agent hackathonu** - Prevezme údaje od agenta GitHub a navrhne kreatívne nápady na hackathonové projekty na základe projektov, jazykov používaných používateľom a tematických okruhov hackathonu AI Agents.
3. **Agent podujatí** - Na základe návrhov agenta hackathonu odporučí agent podujatí relevantné podujatia zo série AI Agent Hackathon.
## Spustenie kódu 

### Inštalácia závislostí

Toto voliteľné používateľské rozhranie Chainlit používa vstavanú integráciu MCP v Chainlit. Chainlit
2.12.0 v súčasnosti vyžaduje `mcp<2`, zatiaľ čo ostatné ukážky MCP v kurze používajú
Ponechajte túto ukážku v samostatnom virtuálnom prostredí:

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

Server spustíte zadaním nasledujúceho príkazu v termináli:

```bash
chainlit run app.py -w
```

Tým sa spustí server Chainlit na adrese `localhost:8000` a zároveň sa naplní váš index Azure AI Search obsahom `event-descriptions.md` . 

## Pripojenie k serveru MCP

Ak sa chcete pripojiť k serveru Github MCP, kliknite na ikonu „zástrčky“ pod chatovacím poľom „Sem zadajte svoju správu..“:

![Pripojenie MCP](../../../../../translated_images/sk/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Odtiaľ môžete kliknutím na „Pripojiť MCP“ pridať príkaz na pripojenie k serveru Github MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Nahraďte „[YOUR PERSONAL ACCESS TOKEN]“ svojím skutočným osobným prístupovým tokenom. 

Po pripojení by sa vedľa ikony zástrčky mala zobraziť značka (1) , ktorá potvrdzuje, že pripojenie je aktívne. Ak sa nezobrazí, skúste reštartovať server chainlit pomocou `chainlit run app.py -w`.

## Používanie ukážky 

Ak chcete spustiť pracovný postup agenta na odporúčanie hackathonových projektov, môžete zadať napríklad túto správu: 

„Odporuč hackathonové projekty pre používateľa GitHubu koreyspace“

Agent smerovača zanalyzuje vašu požiadavku a určí, ktorá kombinácia agentov ((GitHub, Hackathon a Events)) je najvhodnejšia na spracovanie vašej požiadavky. Agenti spolupracujú pri tvorbe komplexných odporúčaní na základe analýzy repozitárov GitHub, tvorby nápadov na projekty a relevantných technologických podujatí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->