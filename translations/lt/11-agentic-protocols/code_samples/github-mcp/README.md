# „Github MCP Server“ pavyzdys

## Aprašas

Tai demonstracinė versija, sukurta AI Agents Hackathon renginiui, kurį organizavo „Microsoft Reactor“.

Šis įrankis naudojamas rekomenduoti hakatono projektus pagal naudotojo „GitHub“ saugyklas.
Tai daroma taip:

1. **„Github“ agentas** – Naudodamas „Github MCP Server“, jis gauna saugyklas ir informaciją apie jas.
2. **Hakatono agentas** – Jis naudoja „Github“ agento duomenis ir siūlo kūrybiškas hakatono projektų idėjas, pagrįstas projektais, naudotojo naudojamomis programavimo kalbomis ir AI Agents Hackathon projekto kryptimis.
3. **Renginių agentas** – Remdamasis hakatono agento pasiūlymu, renginių agentas rekomenduoja aktualius AI Agent Hackathon serijos renginius.
## Kodo paleidimas 

### Įdiekite priklausomybes

Šioje pasirenkamoje „Chainlit“ naudotojo sąsajoje naudojama integruota „Chainlit“ MCP integracija. „Chainlit“
2.12.0 šiuo metu reikalauja `mcp<2`, o kituose kurso MCP pavyzdžiuose naudojama
MCP SDK 2.3.0. Laikykite šią demonstracinę versiją atskiroje virtualiojoje aplinkoje:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Aplinkos kintamieji

Šioje demonstracinėje versijoje naudojami „Microsoft Agent Framework“, „Azure OpenAI Service“, „Github MCP Server“ ir „Azure AI Search“.

Įsitikinkite, kad šiems įrankiams naudoti nustatyti tinkami aplinkos kintamieji:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## „Chainlit“ serverio paleidimas

Norint prisijungti prie MCP serverio, šioje demonstracinėje versijoje kaip pokalbių sąsaja naudojamas „Chainlit“. 

Norėdami paleisti serverį, terminale įvykdykite šią komandą:

```bash
chainlit run app.py -w
```

Taip bus paleistas „Chainlit“ serveris adresu `localhost:8000` taip pat užpildytas „Azure AI Search“ indeksas su `event-descriptions.md` turiniu. 

## Prisijungimas prie MCP serverio

Norėdami prisijungti prie „Github MCP Server“, pasirinkite „kištuko“ piktogramą po pokalbio laukeliu „Type your message here..“:

![MCP prisijungimas](../../../../../translated_images/lt/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Tada galite spustelėti „Connect an MCP“ ir pridėti komandą, skirtą prisijungti prie „Github MCP Server“:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Pakeiskite „[YOUR PERSONAL ACCESS TOKEN]“ savo asmeniniu prieigos raktu. 

Prisijungę turėtumėte matyti (1) šalia kištuko piktogramos – tai patvirtins, kad ryšys užmegztas. Jei ne, pabandykite iš naujo paleisti „chainlit“ serverį naudodami `chainlit run app.py -w`.

## Demonstracinės versijos naudojimas 

Norėdami paleisti agentų darbo eigą, kurioje rekomenduojami hakatono projektai, galite parašyti, pavyzdžiui: 

„Rekomenduok hakatono projektų „GitHub“ naudotojui koreyspace“

Maršrutizatoriaus agentas išanalizuos jūsų užklausą ir nustatys, koks agentų derinys („GitHub“, „Hackathon“ ir „Events“) geriausiai tinka jūsų užklausai apdoroti. Agentai bendradarbiauja ir teikia išsamias rekomendacijas, pagrįstas „GitHub“ saugyklų analize, projektų idėjų kūrimu ir aktualiais technologijų renginiais.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->