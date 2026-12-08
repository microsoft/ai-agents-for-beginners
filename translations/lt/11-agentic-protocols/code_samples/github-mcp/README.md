# Github MCP serverio pavyzdys

## Aprašymas

Tai demonstracinė versija, sukurta AI Agents hakatonui, kurį surengė „Microsoft Reactor“.

Įrankiai naudojami rekomenduoti hakatono projektus pagal naudotojo „Github“ saugyklas.
Tai atliekama taip:

1. **Github agentas** - Naudojant „Github MCP“ serverį saugykloms ir informacijai apie jas gauti.
2. **Hakatono agentas** - Perima duomenis iš „Github“ agento ir pasiūlo kūrybiškų hakatono projektų idėjų, pagrįstų projektais, naudotojo naudojamomis programavimo kalbomis ir AI Agents hakatono projekto kryptimis.
3. **Renginių agentas** - Remdamasis hakatono agento pasiūlymu, renginių agentas rekomenduoja aktualius renginius iš AI Agent Hackathon renginių serijos.
## Kodo paleidimas 

### Priklausomybių diegimas

Šioje pasirenkamoje „Chainlit“ sąsajoje naudojama integruota „Chainlit“ MCP integracija. „Chainlit“
2.12.0 šiuo metu reikalauja `mcp<2`, o kituose kurso MCP pavyzdžiuose naudojamas
MCP SDK 2.3.0. Šią demonstracinę versiją laikykite atskiroje virtualioje aplinkoje:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Aplinkos kintamieji

Šioje demonstracinėje versijoje naudojama „Microsoft Agent Framework“, „Azure OpenAI Service“, „Github MCP“ serveris ir „Azure AI Search“.

Įsitikinkite, kad nustatėte tinkamus aplinkos kintamuosius, kad galėtumėte naudoti šiuos įrankius:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## „Chainlit“ serverio paleidimas

Norint prisijungti prie MCP serverio, šioje demonstracinėje versijoje pokalbių sąsajai naudojamas „Chainlit“. 

Norėdami paleisti serverį, terminale naudokite šią komandą:

```bash
chainlit run app.py -w
```

Taip turėtų būti paleistas „Chainlit“ serveris adresu `localhost:8000` ir užpildytas „Azure AI Search“ indeksas turiniu `event-descriptions.md`. 

## Prisijungimas prie MCP serverio

Norėdami prisijungti prie „Github MCP“ serverio, po pokalbio laukeliu „Type your message here..“ pasirinkite kištuko piktogramą:

![MCP ryšys](../../../../../translated_images/lt/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Tada galite spustelėti „Connect an MCP“ ir pridėti komandą, skirtą prisijungti prie „Github MCP“ serverio:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Pakeiskite „[YOUR PERSONAL ACCESS TOKEN]“ savo asmeniniu prieigos žetonu. 

Prisijungus šalia kištuko piktogramos turėtumėte matyti (1), patvirtinantį, kad ryšys užmegztas. Jei ne, pabandykite iš naujo paleisti „Chainlit“ serverį naudodami `chainlit run app.py -w`.

## Demonstracinės versijos naudojimas 

Norėdami pradėti agentų darbo eigą, kuri rekomenduoja hakatono projektus, galite parašyti, pavyzdžiui: 

„Recommend hackathon projects for the Github user koreyspace“

Maršrutizatoriaus agentas išanalizuos jūsų užklausą ir nustatys, kuris agentų derinys („GitHub“, hakatono ir renginių) geriausiai tinka jai apdoroti. Agentai dirba kartu ir teikia išsamias rekomendacijas, pagrįstas „GitHub“ saugyklų analize, projektų idėjų kūrimu ir aktualiais technologijų renginiais.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->