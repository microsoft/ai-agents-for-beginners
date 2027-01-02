# Příklad serveru Github MCP

## Popis

Toto demo bylo vytvořeno pro hackathon AI Agents pořádaný v rámci Microsoft Reactor.

Nástroj slouží k doporučování hackathonových projektů na základě repozitářů GitHub uživatele.
To se provádí takto:

1. **Agent GitHub** - Pomocí serveru Github MCP načítá repozitáře a informace o nich.
2. **Agent Hackathon** - Přebírá data od agenta GitHub a vytváří kreativní nápady na hackathonové projekty na základě projektů uživatele, použitých jazyků a tematických okruhů hackathonu AI Agents.
3. **Agent Events** - Na základě návrhu agenta Hackathon doporučuje agent Events relevantní události ze série AI Agent Hackathon.
## Spuštění kódu 

### Instalace závislostí

Toto volitelné uživatelské rozhraní Chainlit používá vestavěnou integraci MCP v Chainlit. Chainlit
2.12.0 aktuálně vyžaduje `mcp<2`, zatímco ostatní ukázky MCP v kurzu používají
SDK MCP 2.3.0. Ponechte toto demo v samostatném virtuálním prostředí:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Proměnné prostředí

Toto demo používá Microsoft Agent Framework, Azure OpenAI Service, server Github MCP a Azure AI Search.

Ujistěte se, že máte nastavené správné proměnné prostředí pro použití těchto nástrojů:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Spuštění serveru Chainlit

K připojení k serveru MCP používá toto demo Chainlit jako chatovací rozhraní. 

Server spustíte zadáním následujícího příkazu do terminálu:

```bash
chainlit run app.py -w
```

Tím by se měl spustit server Chainlit na adrese `localhost:8000` a také naplnit váš index Azure AI Search obsahem `event-descriptions.md` . 

## Připojení k serveru MCP

Chcete-li se připojit k serveru Github MCP, vyberte ikonu „zástrčky“ pod chatovacím polem „Sem napište zprávu..“:

![Připojení MCP](../../../../../translated_images/cs/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Poté můžete kliknutím na „Connect an MCP“ přidat příkaz pro připojení k serveru Github MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Nahraďte „[YOUR PERSONAL ACCESS TOKEN]“ svým skutečným osobním přístupovým tokenem. 

Po připojení byste měli vidět (1) vedle ikony zástrčky jako potvrzení, že je připojení aktivní. Pokud ne, zkuste restartovat server Chainlit pomocí `chainlit run app.py -w`.

## Použití dema 

Chcete-li spustit pracovní postup agenta, který doporučuje hackathonové projekty, můžete zadat například: 

„Doporuč hackathonové projekty pro uživatele GitHubu koreyspace“

Router Agent analyzuje váš požadavek a určí, která kombinace agentů (GitHub, Hackathon a Events) je nejvhodnější pro vyřízení vašeho dotazu. Agenti spolupracují, aby poskytli komplexní doporučení na základě analýzy repozitářů GitHub, návrhů projektů a relevantních technologických událostí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->