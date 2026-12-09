# GitHub MCP-kiszolgáló példa

## Leírás

Ez egy bemutató, amelyet a Microsoft Reactor által rendezett AI Agents Hackathonra készítettek.

Az eszköz a felhasználó GitHub-tárházai alapján hackathonprojekteket ajánl.
Ez a következőképpen működik:

1. **GitHub-ügynök** – A GitHub MCP-kiszolgáló használatával lekéri a tárházakat és az azokkal kapcsolatos információkat.
2. **Hackathonügynök** – A GitHub-ügynöktől kapott adatok alapján kreatív hackathonprojekt-ötleteket dolgoz ki a projektek, a felhasználó által használt nyelvek és az AI Agents Hackathon projektkategóriái alapján.
3. **Eseményügynök** – A hackathonügynök javaslatai alapján az eseményügynök releváns eseményeket ajánl az AI Agent Hackathon-sorozatból.
## A kód futtatása 

### Függőségek telepítése

Ez az opcionális Chainlit-felület a Chainlit beépített MCP-integrációját használja. A Chainlit
2.12.0 jelenleg ezt igényli: `mcp<2`, míg a tananyag többi MCP-példája ezt használja:
MCP SDK 2.3.0. Futtasd ezt a bemutatót külön virtuális környezetben:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Környezeti változók

Ez a bemutató a Microsoft Agent Frameworköt, az Azure OpenAI Service-t, a GitHub MCP-kiszolgálót és az Azure AI Searchöt használja.

Győződj meg arról, hogy be vannak állítva az eszközök használatához szükséges környezeti változók:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## A Chainlit-kiszolgáló futtatása

Az MCP-kiszolgálóhoz való csatlakozáshoz ez a bemutató a Chainlitet használja csevegőfelületként. 

A kiszolgáló futtatásához használd a következő parancsot a terminálban:

```bash
chainlit run app.py -w
```

Ez elindítja a Chainlit-kiszolgálót a következő címen: `localhost:8000` és feltölti az Azure AI Search-indexet is a következő `event-descriptions.md` tartalommal. 

## Csatlakozás az MCP-kiszolgálóhoz

A GitHub MCP-kiszolgálóhoz való csatlakozáshoz válaszd ki a „csatlakozó” ikont a „Írd be az üzenetedet…” csevegőmező alatt:

![MCP-kapcsolat](../../../../../translated_images/hu/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Ezután a „Connect an MCP” lehetőségre kattintva hozzáadhatod a GitHub MCP-kiszolgálóhoz való csatlakozáshoz szükséges parancsot:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Cseréld le a „[YOUR PERSONAL ACCESS TOKEN]” részt a saját személyes hozzáférési tokenedre. 

A csatlakozás után egy (1) jelzést kell látnod a csatlakozó ikon mellett, amely megerősíti a csatlakozást. Ha nem látod, próbáld újraindítani a Chainlit-kiszolgálót a következővel: `chainlit run app.py -w`.

## A bemutató használata 

A hackathonprojektek ajánlására szolgáló ügynöki munkafolyamat elindításához beírhatsz például egy ilyen üzenetet: 

„Ajánlj hackathonprojekteket a koreyspace nevű GitHub-felhasználónak”

Az útválasztó ügynök elemzi a kérésedet, és meghatározza, hogy az ügynökök mely kombinációja ((GitHub-, hackathon- és eseményügynökök)) a legalkalmasabb a kérésed kezelésére. Az ügynökök együttműködve átfogó ajánlásokat készítenek a GitHub-tárházak elemzése, a projektötletek kidolgozása és a releváns technológiai események alapján.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->