# AGENTS.md

## A projekt áttekintése

Ez a tárház az „AI Agents for Beginners” című átfogó oktatóanyagot tartalmazza, amely mindent megtanít, ami a mesterségesintelligencia-ügynökök létrehozásához szükséges. A tananyag 18 leckéből áll (00–18-as sorszámmal) az alapokat, a tervezési mintákat, a keretrendszereket, az éles környezetben való üzembe helyezést, a helyi/eszközön futó ügynököket és a mesterségesintelligencia-ügynökök biztonságát tárgyalva.

**Főbb technológiák:**
- Python 3.12+
- Jupyter-notebookok az interaktív tanuláshoz
- Mesterségesintelligencia-keretrendszerek: Microsoft Agent Framework (MAF)
- Felhőplatform: Microsoft Foundry és Microsoft Foundry Agent Service

**Architektúra:**
- Leckékre épülő felépítés (00–18-as könyvtárak)
- Minden lecke tartalmaz: README-dokumentációt, kódmintákat (Jupyter-notebookokat)és képeket
- Többnyelvű támogatás automatizált fordítórendszeren keresztül
- Python-notebookok a leckékben; a felhőpéldák elsősorban a Microsoft Agent Frameworköt használják, kivéve az adott szolgáltatóhoz kötött és a helyi futtatókörnyezetet igénylő eseteket

## Beállítási parancsok

### Előfeltételek
- Python 3.12 vagy újabb
- Azure-előfizetés (a Microsoft Foundry használatához)
- Telepített és hitelesített Azure CLI (`az login`)

### Kezdeti beállítás

1. **Klónozd vagy forkoljad a tárházat:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Hozz létre és aktiválj egy Python virtuális környezetet:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Telepítsd a függőségeket:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Állítsd be a környezeti változókat:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Szükséges környezeti változók

A következőkhöz: **Microsoft Foundry** (Szükséges):
- `AZURE_AI_PROJECT_ENDPOINT` – Microsoft Foundry-projektvégpont
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` – Modelltelepítés neve (például: gpt-5-mini)

A **16. leckében szereplő opcionális keresési integrációhoz**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` – Foundry IQ (Azure AI Search) szolgáltatásvégpontja
- `AZURE_SEARCH_API_KEY` – Lekérdezési kulcs egy meglévő indexhez. Az 5. lecke Python-notebookja memóriában tárolt adatokat használ.

Hitelesítés: futtasd a `az login` parancsot a notebookok futtatása előtt (használ `AzureCliCredential`).

## Fejlesztési munkafolyamat

### Jupyter-notebookok futtatása

Minden lecke több Jupyter-notebookot tartalmaz a különböző keretrendszerekhez:

1. **Indítsd el a Jupyttert:**
   ```bash
   jupyter notebook
   ```

2. **Lépj be egy lecke könyvtárába** (például: `01-intro-to-ai-agents/code_samples/`)

3. **Nyisd meg és futtasd a notebookokat:**
   - `*-python-agent-framework.ipynb` – A Microsoft Agent Framework használatával (Python)
   - `*-dotnet-agent-framework.ipynb` – A Microsoft Agent Framework használatával (.NET)

### Munka a Microsoft Agent Frameworkkel

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure-előfizetés szükséges
- A következőt használja: `FoundryChatClient` a projekt Responses API-jához; `as_agent()` folyamaton belüli ügynököt hoz létre, nem portálerőforrást.
- Éles használatra kész, beépített megfigyelhetőséggel
- Fájlmintázat: `*-python-agent-framework.ipynb`

## Tesztelési útmutató

Ez egy oktatási célú tárház példakóddal, nem pedig automatizált tesztekkel rendelkező éles kódbázis. A beállítás és a módosítások ellenőrzéséhez:

### Manuális tesztelés

1. **Teszteld a Python-környezetet:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Teszteld a notebookok futtatását:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Ellenőrizd a környezeti változókat:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Egyes notebookok futtatása

Nyisd meg a notebookokat a Jupyterben, és hajtsd végre a cellákat sorban. Minden notebook önálló, és a következőket tartalmazza:
- Importutasítások
- Konfiguráció betöltése
- Példaügynökök megvalósításai
- Várt kimenetek Markdown-cellákban

### Üzembe helyezett ügynökök gyors tesztelése

Azoknál a leckéknél, amelyekben az ügynök Microsoft Foundry által üzemeltetett ügynökként van üzembe helyezve (01, 04, 05, 16)a tárház gyors tesztelési katalógusokat tartalmaz a következő helyen: `tests/` ezeket a következő futtatja: `.github/workflows/smoke-test.yml` munkafolyamat a következőn keresztül: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) művelet. Ezek könnyű ellenőrzőpontot jelentenek az üzembe helyezés után (elérhető-e az ügynök, és megfelel-e az alapvető promptelvárásoknak?), kiegészítve a 10. és 16. leckében szereplő értékelési folyamattal. Lásd: [a/README.md](./tests/README.md) a katalógusok, leckék és ügynökök megfeleltetéséhez. A 17. lecke helyben, Foundry Local használatával fut, nincs üzemeltetett végpontja, ezért közvetlenül a notebook futtatásával ellenőrizhető.

## Kódstílus

### Python-konvenciók

- **Python-verzió**: 3.12+
- **Kódstílus**: Kövesd a szokásos Python PEP 8-konvenciókat
- **Notebookok**: A fogalmak magyarázatához használj világos Markdown-cellákat
- **Importok**: Csoportosítsd a standard könyvtárból származó, harmadik féltől származó és helyi importokat

### Jupyter-notebookokra vonatkozó konvenciók

- A kódcellák elé írj leíró Markdown-cellákat
- Tájékoztatásul adj hozzá kimeneti példákat a notebookokhoz
- Használj világos, a lecke fogalmaihoz illő változóneveket
- A notebook végrehajtási sorrendje maradjon lineáris (1. cella → 2. → 3. ...)

### Fájlrendszerezés

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Összeállítás és üzembe helyezés

### Dokumentáció összeállítása

A tárház dokumentációja Markdown formátumú:
- README.md-fájlok minden leckekönyvtárban
- A tárház gyökérkönyvtárában található fő README.md
- Automatizált fordítórendszer GitHub Actions segítségével

### CI/CD-folyamat

A következő helyen található: `.github/workflows/`:

1. **co-op-translator.yml** – Automatikus fordítás több mint 50 nyelvre
2. **welcome-issue.yml** – Üdvözli az új hibajegy-létrehozókat
3. **welcome-pr.yml** – Üdvözli az új pull requestek beküldőit

### Üzembe helyezés

Ez egy oktatási célú tárház – nincs üzembe helyezési folyamat. A felhasználók:
1. Forkolják vagy klónozzák a tárházat
2. Helyben vagy GitHub Codespacesben futtatják a notebookokat
3. A példák módosításával és kipróbálásával tanulnak

## Pull requestekre vonatkozó irányelvek

### Beküldés előtt

1. **Teszteld a módosításaidat:**
   - Futtasd végig az érintett notebookokat
   - Ellenőrizd, hogy minden cella hiba nélkül lefut-e
   - Ellenőrizd, hogy a kimenetek megfelelőek-e

2. **Dokumentáció frissítése:**
   - Új fogalom hozzáadásakor frissítsd a README.md-t
   - Bonyolult kód esetén adj megjegyzéseket a notebookokhoz
   - Gondoskodj róla, hogy a Markdown-cellák ismertessék a céljukat

3. **Fájlmódosítások:**
   - Ne véglegesítsd a következőket: `.env` fájlok (használd a következőt: `.env.example`)
   - Ne véglegesítsd a következőt: `venv/` vagy `__pycache__/` könyvtárak
   - Tartsd meg a notebookkimeneteket, ha fogalmakat szemléltetnek
   - Távolítsd el az ideiglenes fájlokat és a notebookok biztonsági másolatait (`*-backup.ipynb`)

### A PR címének formátuma

Használj leíró címeket:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Szükséges ellenőrzések

- A notebookoknak hiba nélkül le kell futniuk
- A README-fájlok legyenek világosak és pontosak
- Kövesd a tárházban meglévő kódmintákat
- Őrizd meg az összhangot a többi leckével

## További megjegyzések

### Gyakori buktatók

1. **Eltérő Python-verzió:**
   - Győződj meg róla, hogy Python 3.12+-t használsz
   - Előfordulhat, hogy egyes csomagok nem működnek régebbi verziókkal
   - Használd a következőt: `python3 -m venv` a Python-verzió egyértelmű megadásához

2. **Környezeti változók:**
   - Mindig hozd létre a következőt: `.env` a következőből: `.env.example`
   - Ne véglegesítsd a következőt: `.env` fájlt (ez itt található: `.gitignore`)
   - Jelentkezz be a következővel: `az login` a kulcs nélküli Entra ID-hitelesítéshez

3. **Csomagütközések:**
   - Használj egy frissen létrehozott virtuális környezetet
   - Telepíts a következőből: `requirements.txt` az egyes csomagok külön telepítése helyett
   - Egyes notebookokhoz további csomagokra lehet szükség, amelyeket a Markdown-celláik említenek

4. **Azure-szolgáltatások:**
   - Az Azure AI-szolgáltatások használatához aktív előfizetés szükséges
   - Egyes funkciók régiófüggők
   - Győződj meg róla, hogy az Azure OpenAI-modelltelepítésed támogatja a Responses API-t

### Tanulási útvonal

A leckék ajánlott sorrendje:
1. **00-course-setup** – Itt kezdd a környezet beállításával
2. **01-intro-to-ai-agents** – Ismerd meg a mesterségesintelligencia-ügynökök alapjait
3. **02-explore-agentic-frameworks** – Ismerd meg a különböző keretrendszereket
4. **03-agentic-design-patterns** – Alapvető tervezési minták
5. Folytasd sorban a számozott leckékkel

### Keretrendszer kiválasztása

Céljaid alapján válassz keretrendszert és futtatókörnyezetet:
- **A legtöbb felhőalapú Python-példa**: Microsoft Agent Framework (MAF) a következővel: `FoundryChatClient`; `as_agent()` folyamaton belüli ügynököt hoz létre.
- **Kivételek**: Egyes példák közvetlenül az Azure OpenAI-t hívják meg, a 17. lecke pedig Foundry Local-t használ. Az előfeltételeket a lecke README-fájljában ellenőrizd.
- **Szerveroldali promptügynökök** létrehozásukhoz kifejezett ügynökverzió-létrehozó hívás szükséges. A keretrendszerkód üzemeltetése külön üzembe helyezési lépés; lásd a 2. és 16. leckét.

### Segítség kérése

- Csatlakozz a következőhöz: [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- A konkrét útmutatásért tekintsd át a leckék README-fájljait
- Nézd meg a fő [README.md-t](./README.md) a tananyag áttekintéséhez
- Lásd a következőt: [Course Setup](./00-course-setup/README.md) a részletes beállítási útmutatóért

### Közreműködés

Ez egy nyílt oktatási projekt. Szívesen fogadjuk a közreműködéseket:
- Kódpéldák továbbfejlesztése
- Elgépelések és hibák javítása
- Magyarázó megjegyzések hozzáadása
- Új lecketémák javaslata
- Fordítás további nyelvekre

Lásd a következőt: [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) az aktuális igényekért.

## A projektre vonatkozó tudnivalók

### Többnyelvű támogatás

Ez a tárház automatizált fordítórendszert használ:
- Több mint 50 támogatott nyelv
- A fordítások helye: `/translations/<lang-code>/` könyvtárak
- A GitHub Actions munkafolyamat kezeli a fordítások frissítését
- A forrásfájlok angol nyelvűek, és a tárház gyökérkönyvtárában találhatók

### A lecke felépítése

Minden lecke egységes mintát követ:
1. Videó-bélyegkép hivatkozással
2. Írott leckeszöveg (README.md)
3. Kódminták több keretrendszerhez
4. Tanulási célok és előfeltételek
5. Hivatkozások további tanulási forrásokra

### Kódminták elnevezése

Formátum: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` – 1. lecke, MAF Python
- `14-sequential.ipynb` – 14. lecke, haladó MAF-minták
- `16-python-agent-framework.ipynb` – 16. lecke, éles környezetben használható ügyfélszolgálati ügynök
- `17-local-agent-foundry-local.ipynb` – 17. lecke, helyi ügynök Foundry Local + Qwen használatával

### Speciális könyvtárak

- `translated_images/` – Lokalizált képek a fordításokhoz
- `images/` – Eredeti képek az angol tartalomhoz
- `.devcontainer/` – VS Code fejlesztői konténerének konfigurációja
- `.github/` – GitHub Actions-munkafolyamatok és -sablonok

### Függőségek

Főbb csomagok a következőből: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` – Microsoft Agent Framework és a tananyag integrációi
- `azure-ai-projects` – Microsoft Foundry-projektek és ügynökverziók
- `azure-identity` – Azure-hitelesítés (AzureCliCredential)
- `azure-search-documents` – Azure AI Search-integráció
- `mcp[cli]` – Model Context Protocol-támogatás

Az opcionális távoli A2A-kliensek a következőt használják: `agent-framework-a2a` és `a2a-sdk`, külön rögzített verzióval a következőben `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->