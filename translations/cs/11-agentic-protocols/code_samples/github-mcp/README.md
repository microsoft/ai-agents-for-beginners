# Příklad serveru Github MCP

## Popis

Tato ukázka byla vytvořena pro hackathon AI Agents pořádaný v Microsoft Reactor.

Nástroje slouží k doporučování projektů pro hackathon na základě repozitářů Github uživatele.
Probíhá to takto:

1. **Agent Github** - Pomocí serveru Github MCP načítá repozitáře a informace o nich.
2. **Agent hackathonu** - Přebírá data od agenta Github a na jejich základě vytváří kreativní nápady na projekty pro hackathon. Vychází přitom z projektů, jazyků, které uživatel používá, a tematických oblastí hackathonu AI Agents.
3. **Agent událostí** - Na základě doporučení agenta hackathonu navrhuje relevantní události ze série AI Agent Hackathon.
## Spuštění kódu 

### Instalace závislostí

Toto volitelné uživatelské rozhraní Chainlit používá vestavěnou integraci MCP v Chainlit. Chainlit
2.12.0 aktuálně vyžaduje `mcp<2`, zatímco ostatní ukázky MCP v kurzu používají
MCP SDK 2.3.0. Tuto ukázku ponechte v jejím vlastním virtuálním prostředí:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Proměnné prostředí

Tato ukázka používá Microsoft Agent Framework, Azure OpenAI Service, server Github MCP a Azure AI Search.

Ujistěte se, že máte nastavené správné proměnné prostředí pro použití těchto nástrojů:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Spuštění serveru Chainlit

Pro připojení k serveru MCP tato ukázka používá Chainlit jako chatovací rozhraní. 

Server spustíte v terminálu následujícím příkazem:

```bash
chainlit run app.py -w
```

Tím by se měl spustit server Chainlit na adrese `localhost:8000` a zároveň naplnit index Azure AI Search obsahem `event-descriptions.md`. 

## Připojení k serveru MCP

Chcete-li se připojit k serveru Github MCP, vyberte ikonu „zástrčky“ pod chatovacím polem „Sem napište zprávu..“:

![Připojení MCP](../../../../../translated_images/cs/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Pak můžete kliknutím na „Připojit MCP“ přidat příkaz pro připojení k serveru Github MCP:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Nahraďte text „[YOUR PERSONAL ACCESS TOKEN]“ svým skutečným osobním přístupovým tokenem. 

Po připojení by se vedle ikony zástrčky měla zobrazit (1), která potvrzuje, že je připojení aktivní. Pokud se nezobrazí, zkuste restartovat server Chainlit pomocí `chainlit run app.py -w`.

## Použití ukázky 

Chcete-li spustit pracovní postup agenta pro doporučování projektů na hackathon, můžete zadat například zprávu: 

„Doporuč projekty pro hackathon uživateli Github koreyspace“

Agent směrovače zanalyzuje váš požadavek a určí, která kombinace agentů (GitHub, hackathon a události) se k jeho vyřízení hodí nejlépe. Agenti spolupracují a poskytují komplexní doporučení na základě analýzy repozitářů GitHub, tvorby návrhů projektů a relevantních technologických událostí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->