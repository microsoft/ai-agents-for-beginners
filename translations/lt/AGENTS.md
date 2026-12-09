# AGENTS.md

## Projekto apžvalga

Šioje saugykloje pateikiamas „AI Agents for Beginners“ – išsamus mokomasis kursas, kuriame mokoma visko, ko reikia norint kurti DI agentus. Kursą sudaro 18 pamokų (sunumeruotų nuo 00 iki 18), kuriose aptariami pagrindai, projektavimo šablonai, karkasai, diegimas gamybinėje aplinkoje, vietiniai ir įrenginyje veikiantys agentai bei DI agentų sauga.

**Pagrindinės technologijos:**
- Python 3.12+
- Jupyter užrašinės interaktyviajam mokymuisi
- DI karkasai: Microsoft Agent Framework (MAF)
- Debesijos platforma: Microsoft Foundry ir Microsoft Foundry Agent Service

**Architektūra:**
- Pamokomis pagrįsta struktūra (katalogai 00–18)
- Kiekvienoje pamokoje yra: README dokumentacija, kodo pavyzdžiai (Jupyter užrašinės) ir vaizdai
- Kelių kalbų palaikymas naudojant automatinio vertimo sistemą
- Visose pamokose pateikiamos Python užrašinės; debesijos pavyzdžiuose daugiausia naudojama Microsoft Agent Framework, išskyrus konkretiems teikėjams skirtas ir vietinės vykdymo aplinkos išimtis

## Sąrankos komandos

### Būtinosios sąlygos
- Python 3.12 arba naujesnė versija
- Azure prenumerata (skirta Microsoft Foundry)
- Įdiegta ir autentifikuota Azure CLI (`az login`)

### Pradinė sąranka

1. **Klonuokite saugyklą arba sukurkite jos šakotąją kopiją:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Sukurkite ir suaktyvinkite Python virtualiąją aplinką:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Įdiekite priklausomybes:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Nustatykite aplinkos kintamuosius:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Būtini aplinkos kintamieji

**Microsoft Foundry** (būtina):
- `AZURE_AI_PROJECT_ENDPOINT` – Microsoft Foundry projekto galinis punktas
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` – Modelio diegimo pavadinimas (pvz., gpt-5-mini)

**Pasirenkamajai paieškos integracijai 16-oje pamokoje**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` – Foundry IQ (Azure AI Search) paslaugos galinis punktas
- `AZURE_SEARCH_API_KEY` – Esamo indekso užklausos raktas. 05-os pamokos Python užrašinėje naudojami atmintyje saugomi duomenys.

Autentifikavimas: prieš paleisdami užrašines vykdykite `az login` (naudojama `AzureCliCredential`).

## Kūrimo darbo eiga

### Jupyter užrašinių vykdymas

Kiekvienoje pamokoje yra kelios Jupyter užrašinės, skirtos skirtingiems karkasams:

1. **Paleiskite Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Eikite į pamokos katalogą** (pvz., `01-intro-to-ai-agents/code_samples/`)

3. **Atidarykite ir vykdykite užrašines:**
   - `*-python-agent-framework.ipynb` – naudojant Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` – naudojant Microsoft Agent Framework (.NET)

### Darbas su Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Reikalinga Azure prenumerata
- Projekto Responses API naudojamas `FoundryChatClient`; `as_agent()` sukuria procese veikiantį agentą, o ne portalo išteklių.
- Parengta naudoti gamybinėje aplinkoje, įdiegtos stebimumo funkcijos
- Failų šablonas: `*-python-agent-framework.ipynb`

## Testavimo instrukcijos

Tai mokomoji saugykla su kodo pavyzdžiais, o ne gamybinio kodo saugykla su automatiniais testais. Norėdami patikrinti sąranką ir pakeitimus:

### Rankinis testavimas

1. **Patikrinkite Python aplinką:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Patikrinkite užrašinės vykdymą:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Patikrinkite aplinkos kintamuosius:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Atskirų užrašinių vykdymas

Atidarykite užrašines Jupyter aplinkoje ir vykdykite langelius iš eilės. Kiekviena užrašinė yra savarankiška ir joje yra:
- Importavimo sakiniai
- Konfigūracijos įkėlimas
- Agentų įgyvendinimo pavyzdžiai
- Tikėtini rezultatai „Markdown“ langeliuose

### Įdiegtų agentų dūminis testavimas

Pamokose, kuriose agentas įdiegiamas kaip Microsoft Foundry priglobtas agentas (01, 04, 05, 16), saugykloje pateikiami dūminio testavimo katalogai, esantys `tests/`. Juos vykdo `.github/workflows/smoke-test.yml` darbo eiga, naudodama [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) veiksmą. Tai lengvas patikrinimas po diegimo (ar agentas pasiekiamas ir laikosi pagrindinių raginimų lūkesčių?), papildantis 10-os ir 16-os pamokų vertinimo konvejerį. Katalogo, pamokos ir agento atitiktį žr. [tests/README.md](./tests/README.md). 17-oje pamokoje naudojama vietinė Foundry Local aplinka ir nėra priglobto galinio punkto, todėl ji tikrinama tiesiogiai paleidžiant jos užrašinę.

## Kodo stilius

### Python konvencijos

- **Python versija**: 3.12+
- **Kodo stilius**: laikykitės standartinių Python PEP 8 konvencijų
- **Užrašinės**: naudokite aiškius „Markdown“ langelius sąvokoms paaiškinti
- **Importai**: grupuokite standartinės bibliotekos, trečiųjų šalių ir vietinius importus

### Jupyter užrašinių konvencijos

- Prieš kodo langelius įtraukite aprašomuosius „Markdown“ langelius
- Užrašinėse pridėkite rezultatų pavyzdžių, kuriais būtų galima remtis
- Naudokite aiškius kintamųjų pavadinimus, atitinkančius pamokos sąvokas
- Užrašinės langelius vykdykite nuosekliai (1 langelis → 2 → 3...)

### Failų struktūra

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Komponavimas ir diegimas

### Dokumentacijos kūrimas

Dokumentacijai šioje saugykloje naudojamas Markdown:
- README.md failai kiekvienos pamokos aplanke
- Pagrindinis README.md saugyklos šakniniame kataloge
- Automatinio vertimo sistema, naudojanti GitHub Actions

### CI/CD konvejeris

Yra aplanke `.github/workflows/`:

1. **co-op-translator.yml** – automatinis vertimas į daugiau nei 50 kalbų
2. **welcome-issue.yml** – pasveikina naujų problemų pranešimų kūrėjus
3. **welcome-pr.yml** – pasveikina naujus įnašus teikiančius pull request kūrėjus

### Diegimas

Tai mokomoji saugykla – diegimo proceso nėra. Naudotojai:
1. Sukuria saugyklos šakotąją kopiją arba ją klonuoja
2. Paleidžia užrašines vietoje arba GitHub Codespaces aplinkoje
3. Mokosi keisdami pavyzdžius ir eksperimentuodami su jais

## Pull request gairės

### Prieš pateikiant

1. **Išbandykite pakeitimus:**
   - Iki galo paleiskite paveiktas užrašines
   - Patikrinkite, ar visi langeliai vykdomi be klaidų
   - Patikrinkite, ar rezultatai tinkami

2. **Dokumentacijos atnaujinimai:**
   - Atnaujinkite README.md, jei pridedate naujų sąvokų
   - Sudėtingam kodui užrašinėse pridėkite komentarų
   - Įsitikinkite, kad „Markdown“ langeliai paaiškina paskirtį

3. **Failų pakeitimai:**
   - Venkite įtraukti į pakeitimų rinkinį `.env` failus (naudokite `.env.example`)
   - Neįtraukite į pakeitimų rinkinį `venv/` arba `__pycache__/` katalogų
   - Palikite užrašinių rezultatus, kai jie padeda paaiškinti sąvokas
   - Pašalinkite laikinus failus ir atsargines užrašines (`*-backup.ipynb`)

### PR pavadinimo formatas

Naudokite aprašomuosius pavadinimus:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Būtini patikrinimai

- Užrašinės turi būti vykdomos be klaidų
- README failai turi būti aiškūs ir tikslūs
- Laikykitės esamų saugyklos kodo šablonų
- Išlaikykite kitų pamokų nuoseklumą

## Papildomos pastabos

### Dažnos klaidos

1. **Python versijų neatitikimas:**
   - Įsitikinkite, kad naudojama Python 3.12 ar naujesnė versija
   - Kai kurie paketai gali neveikti su senesnėmis versijomis
   - Naudokite `python3 -m venv`, kad aiškiai nurodytumėte Python versiją

2. **Aplinkos kintamieji:**
   - Visada sukurkite `.env` iš `.env.example`
   - Neįtraukite į pakeitimų rinkinį `.env` failo (jis nurodytas `.gitignore`)
   - Prisijunkite naudodami `az login`, kad autentifikuotumėtės Entra ID be raktų

3. **Paketų konfliktai:**
   - Naudokite naują virtualiąją aplinką
   - Įdiekite iš `requirements.txt`, o ne atskirus paketus
   - Kai kurioms užrašinėms gali reikėti papildomų paketų, nurodytų jų „Markdown“ langeliuose

4. **Azure paslaugos:**
   - Azure AI paslaugoms būtina aktyvi prenumerata
   - Kai kurios funkcijos priklauso nuo regiono
   - Įsitikinkite, kad jūsų Azure OpenAI modelio diegimas palaiko Responses API

### Mokymosi kelias

Rekomenduojama pamokų eiga:
1. **00-course-setup** – pradėkite čia, kad nustatytumėte aplinką
2. **01-intro-to-ai-agents** – susipažinkite su DI agentų pagrindais
3. **02-explore-agentic-frameworks** – sužinokite apie įvairius karkasus
4. **03-agentic-design-patterns** – pagrindiniai projektavimo šablonai
5. Tęskite mokytis nuosekliai pagal sunumeruotas pamokas

### Karkaso pasirinkimas

Rinkitės karkasą ir vykdymo aplinką pagal savo tikslus:
- **Daugumai debesijos Python pavyzdžių**: Microsoft Agent Framework (MAF) su `FoundryChatClient`; `as_agent()` sukuria procese veikiantį agentą.
- **Išimtys**: kai kuriuose pavyzdžiuose tiesiogiai iškviečiama Azure OpenAI, o 17-oje pamokoje naudojama Foundry Local. Būtinas sąlygas rasite pamokos README faile.
- **Serverio pusės raginimų agentams** būtina aiškiai iškviesti agento versijos kūrimą. Karkaso kodo priegloba yra atskiras diegimo etapas; žr. 02-ą ir 16-ą pamokas.

### Pagalbos gavimas

- Prisijunkite prie [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Daugiau konkrečių nurodymų rasite pamokų README failuose
- Kurso apžvalgą rasite pagrindiniame [README.md](./README.md)
- Išsamias sąrankos instrukcijas rasite puslapyje [Course Setup](./00-course-setup/README.md)

### Prisidėjimas

Tai atviras mokomasis projektas. Kviečiame prisidėti:
- Tobulinti kodo pavyzdžius
- Taisyti rašybos klaidas ir netikslumus
- Pridėti paaiškinamųjų komentarų
- Siūlyti naujų pamokų temų
- Versti į kitas kalbas

Žr. [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues), kur nurodyti dabartiniai poreikiai.

## Konkreti projekto informacija

### Kelių kalbų palaikymas

Šioje saugykloje naudojama automatinio vertimo sistema:
- Palaikoma daugiau nei 50 kalbų
- Vertimai pateikiami `/translations/<lang-code>/` kataloguose
- „GitHub Actions“ darbo eiga tvarko vertimų atnaujinimus
- Šaltinio failai saugyklos šakniniame kataloge pateikiami anglų kalba

### Pamokų struktūra

Visose pamokose laikomasi nuoseklios struktūros:
1. Vaizdo įrašo miniatiūra su nuoroda
2. Rašytinis pamokos turinys (README.md)
3. Kodo pavyzdžiai, skirti keliems karkasams
4. Mokymosi tikslai ir būtinosios sąlygos
5. Nuorodos į papildomus mokymosi išteklius

### Kodo pavyzdžių pavadinimai

Formatas: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` – 1-oji pamoka, MAF Python
- `14-sequential.ipynb` – 14-oji pamoka, pažangūs MAF šablonai
- `16-python-agent-framework.ipynb` – 16-oji pamoka, gamybinis klientų aptarnavimo agentas
- `17-local-agent-foundry-local.ipynb` – 17-oji pamoka, vietinis agentas su Foundry Local + Qwen

### Specialūs katalogai

- `translated_images/` – lokalizuoti vertimų vaizdai
- `images/` – originalūs vaizdai angliškam turiniui
- `.devcontainer/` – VS Code kūrimo konteinerio konfigūracija
- `.github/` – „GitHub Actions“ darbo eigos ir šablonai

### Priklausomybės

Pagrindiniai paketai iš `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` – Microsoft Agent Framework ir kurso integracijos
- `azure-ai-projects` – Microsoft Foundry projektai ir agentų versijos
- `azure-identity` – Azure autentifikavimas (AzureCliCredential)
- `azure-search-documents` – Azure AI Search integracija
- `mcp[cli]` – Model Context Protocol palaikymas

Pasirenkamieji nuotoliniai A2A klientai naudoja `agent-framework-a2a` ir `a2a-sdk`; jų versijos atskirai užfiksuotos faile `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->