# AGENTS.md

## Projekti ülevaade

See hoidla sisaldab kursust „AI-agendid algajatele” – põhjalikku õppekursust, kus õpetatakse kõike AI-agentide loomiseks vajalikku. Kursus koosneb 18 õppetunnist (numbritega 00–18), mis käsitlevad põhialuseid, disainimustreid, raamistikke, tootmiskeskkonda juurutamist, kohalikke/seadmes töötavaid agente ja AI-agentide turvalisust.

**Põhitehnoloogiad:**
- Python 3.12+
- Jupyteri märkmikud interaktiivseks õppimiseks
- AI-raamistikud: Microsoft Agent Framework (MAF)
- Pilveplatvorm: Microsoft Foundry ja Microsoft Foundry Agent Service

**Arhitektuur:**
- Õppetundidel põhinev struktuur (kataloogid 00–18)
- Iga õppetund sisaldab: README-dokumentatsiooni, koodinäiteid (Jupyteri märkmikke) ja pilte
- Mitme keele tugi automatiseeritud tõlkesüsteemi kaudu
- Pythoni märkmikud õppetundide kaupa, kus pilvenäidetes kasutatakse peamiselt Microsoft Agent Frameworki, välja arvatud teenusepakkujapõhised ja kohaliku käituskeskkonnaga seotud erandid

## Seadistuskäsud

### Eeltingimused
- Python 3.12 või uuem
- Azure’i tellimus (Microsoft Foundry jaoks)
- Azure CLI installitud ja autenditud (`az login`)

### Esialgne seadistus

1. **Klooni või hargi hoidla:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Loo ja aktiveeri Pythoni virtuaalkeskkond:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installi sõltuvused:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Seadista keskkonnamuutujad:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Nõutavad keskkonnamuutujad

**Microsoft Foundry** jaoks (nõutav):
- `AZURE_AI_PROJECT_ENDPOINT` – Microsoft Foundry projekti lõpp-punkt
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` – mudeli juurutuse nimi (nt gpt-5-mini)

**Õppetunni 16 valikulise otsinguintegratsiooni** jaoks:
- `AZURE_SEARCH_SERVICE_ENDPOINT` – Foundry IQ (Azure AI Searchi) teenuse lõpp-punkt
- `AZURE_SEARCH_API_KEY` – olemasoleva indeksi päringuvõti. Õppetunni 05 Pythoni märkmik kasutab mälus olevaid andmeid.

Autentimine: käivita `az login` enne märkmike käivitamist (kasutab `AzureCliCredential`).

## Arendustöövoog

### Jupyteri märkmike käivitamine

Iga õppetund sisaldab mitut Jupyteri märkmikku eri raamistike jaoks:

1. **Käivita Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Liigu õppetunni kataloogi** (nt `01-intro-to-ai-agents/code_samples/`)

3. **Ava ja käivita märkmikud:**
   - `*-python-agent-framework.ipynb` – Microsoft Agent Frameworki kasutamine (Python)
   - `*-dotnet-agent-framework.ipynb` – Microsoft Agent Frameworki kasutamine (.NET)

### Microsoft Agent Frameworkiga töötamine

**Microsoft Agent Framework + Microsoft Foundry:**
- Nõuab Azure’i tellimust
- Kasutab projekti Responses API jaoks `FoundryChatClient`; `as_agent()` loob protsessisisese agendi, mitte portaaliressursi.
- Tootmiskasutuseks valmis, sisseehitatud jälgitavusega
- Failimuster: `*-python-agent-framework.ipynb`

## Testimisjuhised

See on õppeotstarbeline hoidla, mis sisaldab näidiskoodi, mitte automatiseeritud testidega tootmiskoodi. Seadistuse ja muudatuste kontrollimiseks:

### Käsitsi testimine

1. **Testi Pythoni keskkonda:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testi märkmiku käivitamist:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Kontrolli keskkonnamuutujaid:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Üksikute märkmike käivitamine

Ava märkmikud Jupyteris ja käivita lahtrid järjest. Iga märkmik on iseseisev ning sisaldab järgmist:
- Import-laused
- Konfiguratsiooni laadimine
- Agentide näidisrakendused
- Eeldatavad väljundid Markdowni lahtrites

### Juurutatud agentide suitsutestimine

Nendes õppetundides, kus agent juurutatakse Microsoft Foundry majutatud agendina (01, 04, 05, 16), on hoidlas suitsutestide kataloogid asukohas `tests/`, mida käivitab töövoog `.github/workflows/smoke-test.yml` toimingu [AI suitsutest](https://github.com/marketplace/actions/ai-smoke-test) kaudu. Need on kergekaaluline juurutamisjärgne kontroll (kas agent on kättesaadav ja järgib põhilisi viipade ootusi?) ning täiendavad õppetundide 10 ja 16 hindamistoru. Kataloogide, õppetundide ja agentide vastenduse kohta vaata faili [tests/README.md](./tests/README.md). Õppetund 17 töötab kohapeal Foundry Localiga ja sellel pole majutatud lõpp-punkti, seega valideeritakse see märkmiku otse käivitamisega.

## Koodistiil

### Pythoni tavad

- **Pythoni versioon**: 3.12+
- **Koodistiil**: järgi Pythoni standardseid PEP 8 tavasid
- **Märkmikud**: kasuta mõistete selgitamiseks selgeid Markdowni lahtreid
- **Import-laused**: rühmita standardteegi, kolmandate osapoolte ja kohalike importide järgi

### Jupyteri märkmike tavad

- Lisa koodilahtrite ette kirjeldavad Markdowni lahtrid
- Lisa märkmikesse näidisväljundid
- Kasuta selgeid muutujanimesid, mis vastavad õppetunni mõistetele
- Hoia märkmiku käivitamise järjekord lineaarne (lahter 1 → 2 → 3...)

### Failide korraldus

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Järk ja juurutamine

### Dokumentatsiooni koostamine

See hoidla kasutab dokumentatsiooniks Markdowni:
- README.md-failid igas õppetunni kaustas
- Peamine README.md hoidla juurkaustas
- Automatiseeritud tõlkesüsteem GitHub Actionsi kaudu

### CI/CD-torustik

Asub asukohas `.github/workflows/`:

1. **co-op-translator.yml** – automaatne tõlkimine enam kui 50 keelde
2. **welcome-issue.yml** – tervitab uusi probleemiteate loojaid
3. **welcome-pr.yml** – tervitab uute tõmbetaotluste tegijaid

### Juurutamine

See on õppeotstarbeline hoidla – juurutusprotsessi pole. Kasutajad:
1. Hargivad või kloonivad hoidla
2. Käivitavad märkmikke kohapeal või GitHub Codespacesis
3. Õpivad näiteid muutes ja katsetades

## Tõmbetaotluste juhised

### Enne esitamist

1. **Testi oma muudatusi:**
   - Käivita mõjutatud märkmikud täielikult
   - Kontrolli, et kõik lahtrid käivituvad vigadeta
   - Veendu, et väljundid on asjakohased

2. **Dokumentatsiooni uuendused:**
   - Uute mõistete lisamisel uuenda faili README.md
   - Lisa märkmikesse keeruka koodi kohta kommentaare
   - Veendu, et Markdowni lahtrid selgitavad eesmärki

3. **Failimuudatused:**
   - Väldi failide `.env` lisamist versioonihaldusse (kasuta `.env.example`)
   - Ära lisa katalooge `venv/` ega `__pycache__/` versioonihaldusse
   - Säilita märkmike väljundid, kui need aitavad mõisteid näitlikustada
   - Eemalda ajutised failid ja märkmike varukoopiad (`*-backup.ipynb`)

### Tõmbetaotluse pealkirja vorming

Kasuta kirjeldavaid pealkirju:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Nõutavad kontrollid

- Märkmikud peaksid käivituma vigadeta
- README-failid peaksid olema selged ja täpsed
- Järgi hoidlas kasutatud olemasolevaid koodimustreid
- Säilita kooskõla teiste õppetundidega

## Lisamärkused

### Levinud komistuskohad

1. **Pythoni versioonide lahknevus:**
   - Veendu, et kasutusel on Python 3.12+
   - Mõned paketid ei pruugi vanemate versioonidega töötada
   - Kasuta Pythoni versiooni selgesõnaliseks määramiseks `python3 -m venv`

2. **Keskkonnamuutujad:**
   - Loo alati `.env` failist `.env.example`
   - Ära lisa faili `.env` versioonihaldusse (see on loendis `.gitignore`)
   - Võtmeta Entra ID autentimiseks logi sisse käsuga `az login`

3. **Paketikonfliktid:**
   - Kasuta värsket virtuaalkeskkonda
   - Installi paketid failist `requirements.txt`, mitte ükshaaval
   - Mõned märkmikud võivad vajada lisapakette, mida on mainitud nende Markdowni lahtrites

4. **Azure’i teenused:**
   - Azure AI teenused nõuavad aktiivset tellimust
   - Mõned funktsioonid on piirkonnapõhised
   - Veendu, et Azure OpenAI mudeli juurutus toetab Responses API-t

### Õpitee

Õppetundide soovitatav läbimise järjekord:
1. **00-course-setup** – alusta siit keskkonna seadistamiseks
2. **01-intro-to-ai-agents** – tutvu AI-agentide põhialustega
3. **02-explore-agentic-frameworks** – õpi tundma erinevaid raamistikke
4. **03-agentic-design-patterns** – peamised disainimustrid
5. Jätka järjest järgmiste numbritega õppetundidega

### Raamistiku valimine

Vali raamistik ja käituskeskkond vastavalt oma eesmärkidele:
- **Enamik pilve-Pythoni näiteid**: Microsoft Agent Framework (MAF) koos valikuga `FoundryChatClient`; `as_agent()` loob protsessisisese agendi.
- **Erandid**: mõned näited kutsuvad Azure OpenAI-t otse ja õppetund 17 kasutab Foundry Localit. Eeltingimuste kohta vaata õppetunni README-faili.
- **Serveripoolsed viibaagendid** nõuavad agendiversiooni loomiseks selgesõnalist kutset. Raamistiku koodi majutamine on eraldi juurutusetapp; vaata õppetunde 02 ja 16.

### Abi saamine

- Liitu [Microsoft Foundry kogukonna Discordi serveriga](https://aka.ms/ai-agents/discord)
- Konkreetsete juhiste saamiseks vaata õppetundide README-faile
- Kursuse ülevaate saamiseks vaata peamist faili [README.md](./README.md)
- Üksikasjalike seadistusjuhiste saamiseks vaata lehte [Kursuse seadistamine](./00-course-setup/README.md)

### Kaastöö

See on avatud õppeprojekt. Ootame kaastöid:
- Täienda koodinäiteid
- Paranda trükivigu või vigu
- Lisa selgitavaid kommentaare
- Paku uusi õppetundide teemasid
- Tõlgi täiendavatesse keeltesse

Vt praeguseid vajadusi lehelt [GitHubi probleemiteated](https://github.com/microsoft/ai-agents-for-beginners/issues).

## Projektipõhine kontekst

### Mitme keele tugi

See hoidla kasutab automatiseeritud tõlkesüsteemi:
- Toetatud on enam kui 50 keelt
- Tõlked kataloogides `/translations/<lang-code>/`
- GitHub Actionsi töövoog haldab tõlkeuuendusi
- Lähtefailid on inglise keeles hoidla juurkaustas

### Õppetunni struktuur

Iga õppetund järgib ühtset ülesehitust:
1. Video pisipilt koos lingiga
2. Õppetunni kirjalik sisu (README.md)
3. Koodinäited mitmes raamistikus
4. Õpieesmärgid ja eeltingimused
5. Lingid täiendavatele õppematerjalidele

### Koodinäidete nimetamine

Vorming: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` – õppetund 1, MAF Python
- `14-sequential.ipynb` – õppetund 14, MAF-i täiustatud mustrid
- `16-python-agent-framework.ipynb` – õppetund 16, tootmiskeskkonna klienditoe agent
- `17-local-agent-foundry-local.ipynb` – õppetund 17, kohalik agent, mis kasutab Foundry Localit ja Qweni

### Erilised kataloogid

- `translated_images/` – lokaliseeritud pildid tõlgete jaoks
- `images/` – ingliskeelse sisu originaalpildid
- `.devcontainer/` – VS Code’i arenduskonteineri konfiguratsioon
- `.github/` – GitHub Actionsi töövood ja mallid

### Sõltuvused

Olulised paketid failist `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` – Microsoft Agent Framework ja kursuseintegratsioonid
- `azure-ai-projects` – Microsoft Foundry projektid ja agendiversioonid
- `azure-identity` – Azure’i autentimine (AzureCliCredential)
- `azure-search-documents` – Azure AI Searchi integratsioon
- `mcp[cli]` – Model Context Protocoli tugi

Valikulised kaugühendusega A2A-kliendid kasutavad pakette `agent-framework-a2a` ja `a2a-sdk`, mille versioonid on eraldi fikseeritud failis `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->