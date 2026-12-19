# AGENTS.md

## Projekto apžvalga

Šioje saugykloje pateikiamas „AI Agents for Beginners“ – išsamus mokomasis kursas, kuriame mokoma visko, ko reikia DI agentams kurti. Kursą sudaro 18 pamokų (sunumeruotų nuo 00 iki 18) apimančių pagrindus, projektavimo šablonus, sistemas, diegimą į gamybinę aplinką, vietinius/įrenginyje veikiančius DI agentus ir DI agentų saugumą.

**Pagrindinės technologijos:**
- Python 3.12+
- „Jupyter“ bloknotai interaktyviam mokymuisi
- DI sistemos: Microsoft Agent Framework (MAF)
- Debesijos platforma: Microsoft Foundry ir Microsoft Foundry Agent Service

**Architektūra:**
- Pamokomis pagrįsta struktūra (00–18 katalogai)
- Kiekvienoje pamokoje yra: README dokumentacija, kodo pavyzdžiai („Jupyter“ bloknotai)ir vaizdai
- Daugiakalbis palaikymas naudojant automatinio vertimo sistemą
- Visose pamokose pateikiami Python bloknotai; debesijos pavyzdžiuose daugiausia naudojamas Microsoft Agent Framework, išskyrus konkrečių teikėjų ir vietinės vykdymo aplinkos pavyzdžius

## Sąrankos komandos

### Būtinosios sąlygos
- Python 3.12 arba naujesnė versija
- Azure prenumerata (skirta Microsoft Foundry)
- Įdiegta ir autentifikuota Azure CLI (`az login`)

### Pradinė sąranka

1. **Klonuokite arba išsišakokite saugyklą:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Sukurkite ir aktyvinkite Python virtualiąją aplinką:**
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

Skirta **Microsoft Foundry** (Būtina):
- `AZURE_AI_PROJECT_ENDPOINT` Microsoft Foundry projekto galinis punktas
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` Modelio diegimo pavadinimas (pvz., gpt-5-mini)

Skirta **pasirinktinei paieškos integracijai 16-oje pamokoje**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) paslaugos galinis punktas
- `AZURE_SEARCH_API_KEY` Esamo indekso užklausos raktas. 05-os pamokos Python bloknote naudojami atmintyje saugomi duomenys.

Autentifikavimas: paleiskite `az login` prieš vykdydami bloknotus (naudoja `AzureCliCredential`).

## Kūrimo darbo eiga

### „Jupyter“ bloknotų vykdymas

Kiekvienoje pamokoje yra keli „Jupyter“ bloknotai skirtingoms sistemoms:

1. **Paleiskite Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Pereikite į pamokos katalogą** (pvz., `01-intro-to-ai-agents/code_samples/`)

3. **Atidarykite bloknotus ir juos vykdykite:**
   - `*-python-agent-framework.ipynb` - Naudojant Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Naudojant Microsoft Agent Framework (.NET)

### Darbas su Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Reikalinga Azure prenumerata
- Naudoja `FoundryChatClient` projekto Responses API; `as_agent()` sukuria procese veikiantį agentą, o ne portalo išteklių.
- Paruošta naudoti gamybinėje aplinkoje, su integruotu stebimumu
- Failų šablonas: `*-python-agent-framework.ipynb`

## Testavimo instrukcijos

Tai mokomoji saugykla su pavyzdiniu kodu, o ne gamybinio kodo saugykla su automatiniais testais. Norėdami patikrinti sąranką ir pakeitimus:

### Rankinis testavimas

1. **Patikrinkite Python aplinką:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Patikrinkite bloknotų vykdymą:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Patikrinkite aplinkos kintamuosius:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Atskirų bloknotų vykdymas

Atidarykite bloknotus Jupyter aplinkoje ir vykdykite langelius iš eilės. Kiekvienas bloknotas yra savarankiškas ir jame pateikiama:
- Importavimo sakiniai
- Konfigūracijos įkėlimas
- Pavyzdinės agentų realizacijos
- Laukiami rezultatai Markdown langeliuose

### Įdiegtų agentų patikrinimas

Pamokose, kuriose agentas įdiegiamas kaip Microsoft Foundry priglobtas agentas (01, 04, 05, 16), saugykloje pateikiami patikros testų katalogai, esantys `tests/` ir vykdomi `.github/workflows/smoke-test.yml` darbo eigos per [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) veiksmą. Tai lengvas patikrinimas po diegimo: (ar agentas pasiekiamas ir laikosi pagrindinių raginimų lūkesčių?), papildantis 10-os ir 16-os pamokų vertinimo procesą. Žr. [testų/README.md](./tests/README.md) kuriame pateikiamas katalogų, pamokų ir agentų susiejimas. 17-oje pamokoje naudojama Foundry Local vietinė aplinka, nėra priglobto galinio punkto, todėl ji patikrinama tiesiogiai vykdant bloknotą.

## Kodo stilius

### Python konvencijos

- **Python versija**: 3.12+
- **Kodo stilius**: Laikykitės įprastų Python PEP 8 konvencijų
- **Bloknotai**: Naudokite aiškius Markdown langelius sąvokoms paaiškinti
- **Importai**: Grupuokite pagal standartinės bibliotekos, trečiųjų šalių ir vietinius importus

### „Jupyter“ bloknotų konvencijos

- Prieš kodo langelius pateikite aprašomuosius Markdown langelius
- Bloknotuose pridėkite rezultatų pavyzdžių
- Naudokite aiškius kintamųjų pavadinimus, atitinkančius pamokų sąvokas
- Išlaikykite tiesinę bloknotų vykdymo tvarką (1 langelis → 2 → 3...)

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

## Kūrimas ir diegimas

### Dokumentacijos kūrimas

Šioje saugykloje dokumentacija rašoma Markdown formatu:
- README.md failai kiekvienos pamokos aplanke
- Pagrindinis README.md saugyklos šakniniame kataloge
- Automatinio vertimo sistema per GitHub Actions

### CI/CD procesas

Yra `.github/workflows/`:

1. **co-op-translator.yml** - Automatinis vertimas į daugiau nei 50 kalbų
2. **welcome-issue.yml** - Pasveikina naujų problemų kūrėjus
3. **welcome-pr.yml** - Pasveikina naujus „pull request“ teikėjus

### Diegimas

Tai mokomoji saugykla – diegimo proceso nėra. Naudotojai gali:
1. Išsišakokite arba klonuokite saugyklą
2. Vykdykite bloknotus vietoje arba „GitHub Codespaces“ aplinkoje
3. Mokykitės keisdami pavyzdžius ir eksperimentuodami su jais

## „Pull request“ gairės

### Prieš pateikdami

1. **Išbandykite pakeitimus:**
   - Visiškai įvykdykite paveiktus bloknotus
   - Patikrinkite, ar visi langeliai vykdomi be klaidų
   - Patikrinkite, ar rezultatai tinkami

2. **Dokumentacijos atnaujinimai:**
   - Pridėdami naujų sąvokų, atnaujinkite README.md
   - Sudėtingam kodui bloknotuose pridėkite komentarų
   - Įsitikinkite, kad Markdown langeliai paaiškina paskirtį

3. **Failų pakeitimai:**
   - Neįtraukite į pateikiamą kodą `.env` failų (naudokite `.env.example`)
   - Neįtraukite į pateikiamą kodą `venv/` arba `__pycache__/` katalogų
   - Palikite bloknotų rezultatus, jei jie padeda paaiškinti sąvokas
   - Pašalinkite laikinus failus ir atsargines bloknotų kopijas (`*-backup.ipynb`)

### „PR“ pavadinimo formatas

Naudokite aprašomuosius pavadinimus:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Privalomi patikrinimai

- Bloknotai turi būti vykdomi be klaidų
- README failai turi būti aiškūs ir tikslūs
- Laikykitės esamų saugyklos kodo šablonų
- Išlaikykite kitų pamokų nuoseklumą

## Papildomos pastabos

### Dažnos problemos

1. **Netinkama Python versija:**
   - Įsitikinkite, kad naudojama Python 3.12 ar naujesnė versija
   - Kai kurie paketai gali neveikti su senesnėmis versijomis
   - Naudokite `python3 -m venv` norėdami aiškiai nurodyti Python versiją

2. **Aplinkos kintamieji:**
   - Visada sukurkite `.env` iš `.env.example`
   - Neįtraukite į pateikiamą kodą `.env` failo (jis yra `.gitignore`)
   - Prisijunkite naudodami `az login` kad galėtumėte autentifikuotis per Entra ID be rakto

3. **Paketų konfliktai:**
   - Naudokite naują virtualiąją aplinką
   - Įdiekite iš `requirements.txt` o ne atskirus paketus
   - Kai kuriems bloknotams gali reikėti papildomų paketų, nurodytų jų Markdown langeliuose

4. **Azure paslaugos:**
   - Norint naudotis Azure AI paslaugomis, reikalinga aktyvi prenumerata
   - Kai kurios funkcijos priklauso nuo regiono
   - Įsitikinkite, kad Azure OpenAI modelio diegimas palaiko Responses API

### Mokymosi kelias

Rekomenduojama pamokas atlikti tokia seka:
1. **00-course-setup** - Pradėkite čia nuo aplinkos sąrankos
2. **01-intro-to-ai-agents** - Susipažinkite su DI agentų pagrindais
3. **02-explore-agentic-frameworks** - Sužinokite apie įvairias sistemas
4. **03-agentic-design-patterns** - Pagrindiniai projektavimo šablonai
5. Toliau nuosekliai eikite per pamokas pagal jų numerius

### Sistemos pasirinkimas

Pasirinkite sistemą ir vykdymo aplinką atsižvelgdami į savo tikslus:
- **Dauguma debesijos Python pavyzdžių**: Microsoft Agent Framework (MAF) su `FoundryChatClient`; `as_agent()` sukuria procese veikiantį agentą.
- **Išimtys**: Kai kuriuose pavyzdžiuose Azure OpenAI iškviečiamas tiesiogiai, o 17-oje pamokoje naudojama Foundry Local. Būtinąsias sąlygas rasite pamokos README faile.
- **Serverio pusės raginimų agentai** reikalauja aiškaus agento versijos kūrimo iškvietimo. Sistemos kodo priglobimas yra atskiras diegimo žingsnis; žr. 02-ą ir 16-ą pamokas.

### Pagalba

- Prisijunkite prie [Microsoft Foundry bendruomenės Discord serverio](https://aka.ms/ai-agents/discord)
- Konkrečių nurodymų ieškokite pamokų README failuose
- Peržiūrėkite pagrindinį [README.md](./README.md) kur pateikiama kurso apžvalga
- Žr. [Kurso sąranką](./00-course-setup/README.md) kur pateiktos išsamios sąrankos instrukcijos

### Prisidėjimas

Tai atviras mokomasis projektas. Kviečiame prisidėti:
- Tobulinkite kodo pavyzdžius
- Taisykite rašybos klaidas ir netikslumus
- Pridėkite paaiškinamųjų komentarų
- Siūlykite naujų pamokų temas
- Verskite į kitas kalbas

Žr. [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) kur nurodyti šiuo metu reikalingi darbai.

## Konkreti projekto informacija

### Daugiakalbis palaikymas

Šioje saugykloje naudojama automatinio vertimo sistema:
- Palaikoma daugiau nei 50 kalbų
- Vertimai pateikiami `/translations/<lang-code>/` kataloguose
- GitHub Actions darbo eiga tvarko vertimų atnaujinimus
- Šaltinio failai saugyklos šakniniame kataloge pateikiami anglų kalba

### Pamokų struktūra

Kiekvienos pamokos struktūra vienoda:
1. Vaizdo įrašo miniatiūra su nuoroda
2. Rašytinis pamokos turinys (README.md)
3. Kodo pavyzdžiai su keliomis sistemomis
4. Mokymosi tikslai ir būtinosios sąlygos
5. Nuorodos į papildomus mokymosi išteklius

### Kodo pavyzdžių pavadinimai

Formatas: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - 1 pamoka, MAF Python
- `14-sequential.ipynb` - 14 pamoka, MAF pažangieji šablonai
- `16-python-agent-framework.ipynb` - 16 pamoka, gamybinis klientų aptarnavimo agentas
- `17-local-agent-foundry-local.ipynb` - 17 pamoka, vietinis agentas su Foundry Local + Qwen

### Specialūs katalogai

- `translated_images/` - Lokalizuoti vertimų vaizdai
- `images/` - Originalūs vaizdai anglų kalbos turiniui
- `.devcontainer/` - VS Code kūrimo konteinerio konfigūracija
- `.github/` - GitHub Actions darbo eigos ir šablonai

### Priklausomybės

Pagrindiniai paketai iš `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ir kurso integracijos
- `azure-ai-projects` - Microsoft Foundry projektai ir agentų versijos
- `azure-identity` - Azure autentifikavimas (AzureCliCredential)
- `azure-search-documents` - Azure AI Search integracija
- `mcp[cli]` - Model Context Protocol palaikymas

Pasirenkami nuotoliniai A2A klientai naudoja `agent-framework-a2a` ir `a2a-sdk`, kurių versijos nurodomos atskirai faile `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->