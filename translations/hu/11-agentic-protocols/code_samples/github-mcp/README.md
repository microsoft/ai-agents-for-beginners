# Példa a GitHub MCP-kiszolgálóra

## Leírás

Ez egy bemutató, amelyet a Microsoft Reactor által szervezett AI Agents Hackathonra készítettek.

Az eszköz hackathon-projekteket ajánl a felhasználó GitHub-tárolói alapján.
Ez a következőképpen működik:

1. **GitHub-ügynök** - A GitHub MCP-kiszolgáló használatával lekéri a tárolókat és a hozzájuk tartozó információkat.
2. **Hackathon-ügynök** - A GitHub-ügynöktől kapott adatok alapján kreatív hackathonprojekt-ötleteket dolgoz ki a projektek, a felhasználó által használt nyelvek és az AI Agents Hackathon témakörei alapján.
3. **Eseményügynök** - A hackathonügynök javaslata alapján az eseményügynök releváns eseményeket ajánl az AI Agent Hackathon-sorozatból.
## A kód futtatása 

### Függőségek telepítése

Ez az opcionális Chainlit felhasználói felület a Chainlit beépített MCP-integrációját használja. A Chainlit
2.12.0-s verziójához jelenleg `mcp<2`szükséges, míg a kurzus többi MCP-példája a következőt használja:
MCP SDK 2.3.0. Ezt a bemutatót külön virtuális környezetben futtasd:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Környezeti változók

Ez a bemutató a Microsoft Agent Frameworköt, az Azure OpenAI Service-t, a GitHub MCP-kiszolgálót és az Azure AI Searchöt használja.

Győződj meg róla, hogy a megfelelő környezeti változók be vannak állítva ezen eszközök használatához:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## A Chainlit-kiszolgáló futtatása

Az MCP-kiszolgálóhoz való csatlakozáshoz ez a bemutató a Chainlitet használja chatfelületként. 

A kiszolgáló futtatásához add ki a következő parancsot a terminálban:

```bash
chainlit run app.py -w
```

Ezzel elindul a Chainlit-kiszolgáló a következő címen: `localhost:8000` és feltölti az Azure AI Search indexét is a következő `event-descriptions.md` tartalommal. 

## Csatlakozás az MCP-kiszolgálóhoz

A GitHub MCP-kiszolgálóhoz való csatlakozáshoz válaszd ki a „dugó” ikont a „Írd be ide az üzeneted...” csevegőmező alatt:

![MCP-kapcsolat](../../../../../translated_images/hu/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Ezután a „Connect an MCP” lehetőségre kattintva hozzáadhatod a GitHub MCP-kiszolgálóhoz csatlakozó parancsot:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Cseréld le ezt: „[YOUR PERSONAL ACCESS TOKEN]” a saját személyes hozzáférési tokenedre. 

A csatlakozás után a (1) dugó ikon melletti jelzés igazolja, hogy létrejött a kapcsolat. Ha nem látod, próbáld újraindítani a chainlit kiszolgálót ezzel: `chainlit run app.py -w`.

## A bemutató használata 

A hackathonprojektek ajánlására szolgáló ügynöki munkafolyamat elindításához például ezt az üzenetet írhatod be: 

„Ajánlj hackathonprojekteket a koreyspace nevű GitHub-felhasználónak”

Az útválasztó ügynök elemzi a kérésedet, és megállapítja, hogy az ügynökök melyik kombinációja (GitHub, Hackathon és Events) a legalkalmasabb a kérésed kezelésére. Az ügynökök együttműködve átfogó ajánlásokat adnak a GitHub-tárolók elemzése, projektötletek kidolgozása és releváns technológiai események alapján.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->