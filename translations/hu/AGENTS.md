# AGENTS.md

## A projekt áttekintése

Ez a tároló az „AI Agents for Beginners” című átfogó oktatási kurzust tartalmazza, amely mindent megtanít, ami az AI-ügynökök létrehozásához szükséges. A kurzus 18 leckéből áll (00–18-as számozással) amelyek az alapokat, a tervezési mintákat, a keretrendszereket, az éles környezetbe történő telepítést, a helyi/eszközön futó ügynököket és az AI-ügynökök biztonságát fedik le.

**Főbb technológiák:**
- Python 3.12+
- Jupyter Notebookok interaktív tanuláshoz
- AI-keretrendszerek: Microsoft Agent Framework (MAF)
- Felhőplatform: Microsoft Foundry és Microsoft Foundry Agent Service

**Architektúra:**
- Leckékre épülő felépítés (00–18-as könyvtárak)
- Minden lecke tartalmaz: README dokumentációt, kódmintákat (Jupyter Notebookokat)és képeket
- Többnyelvű támogatás automatizált fordítórendszeren keresztül
- Python-notebookok a leckékben, elsősorban a Microsoft Agent Framework használatával a felhőpéldákhoz, szolgáltatóspecifikus és helyi futtatókörnyezetek kivételével

## Telepítési parancsok

### Előfeltételek
- Python 3.12 vagy újabb
- Azure-előfizetés (a Microsoft Foundry használatához)
- Az Azure CLI telepítve és hitelesítve (`az login`)

### Kezdeti beállítás

1. **A tároló klónozása vagy elágaztatása:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python virtuális környezet létrehozása és aktiválása:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Függőségek telepítése:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Környezeti változók beállítása:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Szükséges környezeti változók

A következőhöz: **Microsoft Foundry** (Szükséges):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry-projektvégpont
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Modelltelepítés neve (pl. gpt-5-mini)

A **16. leckében szereplő opcionális keresési integrációhoz**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) szolgáltatásvégpontja
- `AZURE_SEARCH_API_KEY` - Lekérdezési kulcs egy meglévő indexhez. Az 05. lecke Python-notebookja memóriabeli adatokat használ.

Hitelesítés: futtasd a következőt: `az login` a notebookok futtatása előtt (használja `AzureCliCredential`).

## Fejlesztési munkafolyamat

### Jupyter Notebookok futtatása

Minden lecke több Jupyter Notebookot tartalmaz a különböző keretrendszerekhez:

1. **Jupyter indítása:**
   ```bash
   jupyter notebook
   ```

2. **Navigálj egy leckekönyvtárba** (pl. `01-intro-to-ai-agents/code_samples/`)

3. **Nyisd meg és futtasd a notebookokat:**
   - `*-python-agent-framework.ipynb` - A Microsoft Agent Framework használatával (Python)
   - `*-dotnet-agent-framework.ipynb` - A Microsoft Agent Framework használatával (.NET)

### Munka a Microsoft Agent Frameworkkel

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure-előfizetés szükséges
- A következőt használja: `FoundryChatClient` a projekt Responses API-jához; `as_agent()` folyamaton belüli ügynököt hoz létre, nem portálerőforrást.
- Éles használatra kész, beépített megfigyelhetőséggel
- Fájlminta: `*-python-agent-framework.ipynb`

## Tesztelési útmutató

Ez egy oktatási célú tároló példakóddal, nem pedig automatizált tesztekkel rendelkező éles kóddal. A beállítás és a módosítások ellenőrzéséhez:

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

Nyisd meg a notebookokat Jupyterben, és hajtsd végre egymás után a cellákat. Minden notebook önálló, és tartalmazza a következőket:
- Importutasítások
- Konfiguráció betöltése
- Példaként szolgáló ügynökmegvalósítások
- Várt kimenetek Markdown-cellákban

### Telepített ügynökök alapszintű tesztelése

Azoknál a leckéknél, ahol az ügynök Microsoft Foundry által üzemeltetett ügynökként van telepítve (01, 04, 05, 16)a tároló alapszintű tesztkatalógusokat tartalmaz a következő alatt: `tests/` amelyeket a `.github/workflows/smoke-test.yml` munkafolyamat futtat a [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) művelettel. Ezek könnyű ellenőrzést biztosítanak a telepítés után (az ügynök elérhető, és teljesíti az alapvető utasításokkal szembeni elvárásokat?), kiegészítve a 10. és 16. leckében található kiértékelési folyamatot. Lásd: [tests/README.md](./tests/README.md) a katalógus–lecke–ügynök megfeleltetésért. A 17. lecke helyileg, Foundry Local használatával fut, nincs üzemeltetett végpontja, ezért közvetlenül a notebook futtatásával ellenőrizhető.

## Kódstílus

### Python-konvenciók

- **Python-verzió**: 3.12+
- **Kódstílus**: Kövesd a Python PEP 8 szabványos konvencióit
- **Notebookok**: Használj világos Markdown-cellákat a fogalmak magyarázatához
- **Importok**: Csoportosítsd a standard könyvtárból, harmadik féltől származó és helyi importokat

### Jupyter Notebook-konvenciók

- A kódcellák előtt helyezz el leíró Markdown-cellákat
- A notebookokban adj meg példakimeneteket referenciaként
- Használj világos változóneveket, amelyek illeszkednek a lecke fogalmaihoz
- Tartsd lineárisan a notebook végrehajtási sorrendjét (1. cella → 2. → 3...)

### Fájlok rendszerezése

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Összeállítás és telepítés

### Dokumentáció készítése

Ez a tároló Markdown-formátumot használ a dokumentációhoz:
- README.md fájlok minden leckekönyvtárban
- Fő README.md a tároló gyökérkönyvtárában
- Automatizált fordítórendszer GitHub Actions használatával

### CI/CD-folyamat

A következő helyen található: `.github/workflows/`:

1. **co-op-translator.yml** - Automatikus fordítás több mint 50 nyelvre
2. **welcome-issue.yml** - Üdvözli az új hibajelentések készítőit
3. **welcome-pr.yml** - Üdvözli az új pull requestek közreműködőit

### Telepítés

Ez egy oktatási célú tároló – nincs telepítési folyamat. A felhasználók:
1. Ágaztassák el vagy klónozzák a tárolót
2. Futtassák a notebookokat helyben vagy GitHub Codespacesben
3. Tanuljanak a példák módosításával és kipróbálásával

## Pull requestekre vonatkozó irányelvek

### Beküldés előtt

1. **Teszteld a módosításaidat:**
   - Futtasd le teljesen az érintett notebookokat
   - Ellenőrizd, hogy minden cella hibamentesen lefut-e
   - Ellenőrizd, hogy a kimenetek megfelelőek-e

2. **Dokumentáció frissítései:**
   - Új fogalmak hozzáadásakor frissítsd a README.md fájlt
   - Összetett kód esetén adj megjegyzéseket a notebookokban
   - Gondoskodj arról, hogy a Markdown-cellák ismertessék a céljukat

3. **Fájlmódosítások:**
   - Ne véglegesítsd a következőket: `.env` fájlok (használd a `.env.example`)
   - Ne véglegesítsd a következőt: `venv/` vagy `__pycache__/` könyvtárakat
   - Tartsd meg a notebookkimeneteket, ha fogalmakat szemléltetnek
   - Távolítsd el az ideiglenes fájlokat és biztonsági mentésként készült notebookokat (`*-backup.ipynb`)

### PR-cím formátuma

Használj leíró címeket:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Kötelező ellenőrzések

- A notebookok fussanak le hiba nélkül
- A README-fájlok legyenek világosak és pontosak
- Kövesd a tároló meglévő kódolási mintáit
- Tartsd fenn a többi leckével való összhangot

## További megjegyzések

### Gyakori buktatók

1. **Eltérő Python-verzió:**
   - Győződj meg róla, hogy Python 3.12+-t használsz
   - Előfordulhat, hogy egyes csomagok régebbi verziókkal nem működnek
   - Használd a következőt: `python3 -m venv` a Python-verzió explicit megadásához

2. **Környezeti változók:**
   - Mindig hozd létre a következőt: `.env` a következőből: `.env.example`
   - Ne véglegesítsd a következőt: `.env` fájl (a következőben található: `.gitignore`)
   - Jelentkezz be a következővel: `az login` kulcs nélküli Entra ID-hitelesítéshez

3. **Csomagütközések:**
   - Használj friss virtuális környezetet
   - Telepíts innen: `requirements.txt` az egyes csomagok külön telepítése helyett
   - Egyes notebookokhoz további csomagokra lehet szükség, amelyeket a Markdown-celláik említenek

4. **Azure-szolgáltatások:**
   - Az Azure AI-szolgáltatásokhoz aktív előfizetés szükséges
   - Egyes funkciók régiófüggők
   - Győződj meg arról, hogy az Azure OpenAI-modelltelepítésed támogatja a Responses API-t

### Tanulási útvonal

A leckék ajánlott sorrendje:
1. **00-course-setup** - Kezdd itt a környezet beállításával
2. **01-intro-to-ai-agents** - Ismerd meg az AI-ügynökök alapjait
3. **02-explore-agentic-frameworks** - Ismerkedj meg a különböző keretrendszerekkel
4. **03-agentic-design-patterns** - Alapvető tervezési minták
5. Haladj tovább sorban a számozott leckéken

### Keretrendszer kiválasztása

Céljaid alapján válassz keretrendszert és futtatókörnyezetet:
- **A legtöbb felhőalapú Python-példa**: Microsoft Agent Framework (MAF) ezzel: `FoundryChatClient`; `as_agent()` folyamaton belüli ügynököt hoz létre.
- **Kivételek**: Néhány példa közvetlenül hívja meg az Azure OpenAI-t, a 17. lecke pedig Foundry Local-t használ. Az előfeltételekért tekintsd meg a lecke README fájlját.
- **Kiszolgálóoldali promptügynökök** létrehozásához explicit ügynökverzió-létrehozási hívás szükséges. A keretrendszer kódjának üzemeltetése külön telepítési lépés; lásd a 02. és 16. leckét.

### Segítség kérése

- Csatlakozz a [Microsoft Foundry Community Discordhoz](https://aka.ms/ai-agents/discord)
- A konkrét útmutatásért nézd át a leckék README-fájljait
- Tekintsd meg a fő [README.md fájlt](./README.md) a kurzus áttekintéséért
- Lásd a [Kurzus beállítása](./00-course-setup/README.md) részt a részletes beállítási útmutatóért

### Közreműködés

Ez egy nyílt oktatási projekt. Várjuk a közreműködéseket:
- Kódpéldák javítása
- Elírások és hibák javítása
- Magyarázó megjegyzések hozzáadása
- Új leckékkel kapcsolatos témák javaslata
- Fordítás további nyelvekre

Lásd a következőt: [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) az aktuális igényekért.

## A projektre jellemző tudnivalók

### Többnyelvű támogatás

Ez a tároló automatizált fordítórendszert használ:
- Több mint 50 támogatott nyelv
- Fordítások a következő könyvtárakban: `/translations/<lang-code>/` könyvtárak
- A GitHub Actions-munkafolyamat kezeli a fordítások frissítését
- A forrásfájlok angol nyelvűek a tároló gyökérkönyvtárában

### A leckék felépítése

Minden lecke egységes mintát követ:
1. Videóminiatűr hivatkozással
2. Írott tananyag (README.md)
3. Kódminták több keretrendszerben
4. Tanulási célok és előfeltételek
5. Hivatkozások további tanulási forrásokra

### Kódminták elnevezése

Formátum: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - 1. lecke, MAF Python
- `14-sequential.ipynb` - 14. lecke, MAF haladó minták
- `16-python-agent-framework.ipynb` - 16. lecke, éles használatra szánt ügyfélszolgálati ügynök
- `17-local-agent-foundry-local.ipynb` - 17. lecke, helyi ügynök Foundry Local + Qwen használatával

### Speciális könyvtárak

- `translated_images/` - Lokalizált képek a fordításokhoz
- `images/` - Eredeti képek az angol nyelvű tartalomhoz
- `.devcontainer/` - VS Code fejlesztői konténer konfigurációja
- `.github/` - GitHub Actions-munkafolyamatok és -sablonok

### Függőségek

A következő főbb csomagokból: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework és kurzusintegrációk
- `azure-ai-projects` - Microsoft Foundry-projektek és ügynökverziók
- `azure-identity` - Azure-hitelesítés (AzureCliCredential)
- `azure-search-documents` - Azure AI Search-integráció
- `mcp[cli]` - Model Context Protocol-támogatás

Az opcionális távoli A2A-kliensek a következőket használják: `agent-framework-a2a` és `a2a-sdk`, külön rögzítve a következőben `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->