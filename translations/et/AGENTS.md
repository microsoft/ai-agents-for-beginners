# AGENTS.md

## Ülevaade projektist

See hoidla sisaldab „AI Agents for Beginnersi” – põhjalikku õppekursust, mis õpetab kõike, mida on vaja tehisintellekti agentide loomiseks. Kursus koosneb 18 õppetunnist (numbritega 00–18) mis käsitlevad aluseid, disainimustreid, raamistikke, tootmiskeskkonda juurutamist, kohalikke/seadmes töötavaid agente ja tehisintellekti agentide turvalisust.

**Peamised tehnoloogiad:**
- Python 3.12+
- interaktiivseks õppimiseks mõeldud Jupyteri märkmikud
- tehisintellekti raamistikud: Microsoft Agent Framework (MAF)
- pilveplatvorm: Microsoft Foundry ja Microsoft Foundry Agent Service

**Arhitektuur:**
- õppetundidel põhinev struktuur (kataloogid 00–18)
- Iga õppetund sisaldab README-dokumentatsiooni ja koodinäiteid (Jupyteri märkmikke)ja pilte
- mitmekeelne tugi automatiseeritud tõlkesüsteemi kaudu
- õppetundides kasutatakse Pythoni märkmikke, pilvenäidetes peamiselt Microsoft Agent Frameworki, välja arvatud teenusepakkujapõhised ja kohaliku käituskeskkonnaga erandid

## Seadistuskäsud

### Eeltingimused
- Python 3.12 või uuem
- Azure’i tellimus (Microsoft Foundry jaoks)
- Azure CLI installitud ja autentitud (`az login`)

### Esialgne seadistamine

1. **Klooni või tee hoidlast fork:**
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

Teenuse **Microsoft Foundry** (jaoks on vaja):
- `AZURE_AI_PROJECT_ENDPOINT` Microsoft Foundry projekti lõpp-punkt
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` mudelijuurutuse nimi (nt gpt-5-mini)

Õppetunni 16 **valikulise otsinguintegratsiooni**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` jaoks on vaja Foundry IQ (Azure AI Searchi) teenuse lõpp-punkti
- `AZURE_SEARCH_API_KEY` olemasoleva indeksi päringuvõtit. Õppetunni 05 Pythoni märkmik kasutab mälusiseseid andmeid.

Autentimine: käivita `az login` enne märkmike käivitamist (kasutab `AzureCliCredential`).

## Arenduse töövoog

### Jupyteri märkmike käivitamine

Iga õppetund sisaldab mitut Jupyteri märkmikku eri raamistike jaoks:

1. **Käivita Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Liigu õppetunni kataloogi** (nt `01-intro-to-ai-agents/code_samples/`)

3. **Ava märkmikud ja käivita need:**
   - `*-python-agent-framework.ipynb` Microsoft Agent Frameworki kasutamine (Python)
   - `*-dotnet-agent-framework.ipynb` Microsoft Agent Frameworki kasutamine (.NET)

### Microsoft Agent Frameworkiga töötamine

**Microsoft Agent Framework + Microsoft Foundry:**
- Vajalik on Azure’i tellimus
- Kasutab `FoundryChatClient` projekti Responses API-t; `as_agent()` loob protsessisisese agendi, mitte portaaliressurssi.
- tootmiskõlblik, sisseehitatud jälgitavusega
- Failimuster: `*-python-agent-framework.ipynb`

## Testimise juhised

See on õppematerjalide hoidla, mis sisaldab näidiskoodi, mitte automatiseeritud testidega tootmiskoodi. Seadistuse ja muudatuste kontrollimiseks:

### Käsitsi testimine

1. **Testi Pythoni keskkonda:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testi märkmike käivitamist:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Kontrolli keskkonnamuutujaid:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Üksikute märkmike käivitamine

Ava märkmikud Jupyteris ja käivita lahtrid järjest. Iga märkmik on iseseisev ja sisaldab järgmist:
- impordilaused
- konfiguratsiooni laadimine
- agendi näidisrakendused
- oodatavad väljundid Markdowni lahtrites

### Juurutatud agentide suitsutestimine

Õppetundide puhul, kus agent juurutatakse Microsoft Foundry hallatava agendina (01, 04, 05, 16)sisaldab hoidla suitsutestide katalooge asukohas `tests/` mida käivitab `.github/workflows/smoke-test.yml` töövoog toimingu [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) kaudu. See on kerge juurutamisjärgne kontroll (kas agent on kättesaadav ja järgib põhilisi viibajuhiseid?)ning täiendab õppetundide 10 ja 16 hindamistorustikku. Vt [tests/README.md](./tests/README.md) kataloogi, õppetunni ja agendi vastendust. Õppetund 17 töötab lokaalselt Foundry Localiga ja sellel pole majutatud lõpp-punkti, seega kontrollitakse seda märkmiku otsekäivitamisega.

## Koodistiil

### Pythoni tavad

- **Pythoni versioon**: 3.12+
- **Koodistiil**: Järgi Pythoni standardseid PEP 8 tavasid
- **Märkmikud**: Kasuta mõistete selgitamiseks selgeid Markdowni lahtreid
- **Impordid**: Rühmita impordid standardteegi, kolmandate osapoolte ja kohalike importide järgi

### Jupyteri märkmike tavad

- Lisa enne koodilahtrit kirjeldav Markdowni lahter
- Lisa märkmikesse viitena väljundinäiteid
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

## Koostamine ja juurutamine

### Dokumentatsiooni koostamine

See hoidla kasutab dokumentatsiooniks Markdowni:
- README.md failid iga õppetunni kaustas
- Peamine README.md hoidla juurkaustas
- Automatiseeritud tõlkesüsteem GitHub Actionsi kaudu

### CI/CD-torustik

Asub failis `.github/workflows/`:

1. **co-op-translator.yml** - Automaatne tõlge enam kui 50 keelde
2. **welcome-issue.yml** - Tervitab uute probleemide loojaid
3. **welcome-pr.yml** - Tervitab uute tõmbetaotluste esitajaid

### Juurutamine

See on õppematerjalide hoidla – juurutusprotsessi pole. Kasutajad saavad:
1. teha hoidlast forki või klooni
2. käivitada märkmikke lokaalselt või GitHub Codespacesis
3. õppida näiteid muutes ja nendega katsetades

## Tõmbetaotluste juhised

### Enne esitamist

1. **Testi muudatusi:**
   - Käivita mõjutatud märkmikud tervikuna
   - Kontrolli, et kõik lahtrid töötaksid veatult
   - Veendu, et väljundid oleksid asjakohased

2. **Dokumentatsiooni uuendused:**
   - Uute mõistete lisamisel uuenda faili README.md
   - Lisa keeruka koodi juurde märkmikesse kommentaare
   - Veendu, et Markdowni lahtrid selgitaksid eesmärki

3. **Failimuudatused:**
   - Väldi failide lisamist commit’i `.env` failid (kasuta `.env.example`)
   - Ära lisa commit’i `venv/` ega `__pycache__/` katalooge
   - Säilita märkmike väljundid, kui need aitavad mõisteid selgitada
   - Eemalda ajutised failid ja märkmike varukoopiad (`*-backup.ipynb`)

### Tõmbetaotluse pealkirja vorming

Kasuta kirjeldavaid pealkirju:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Nõutavad kontrollid

- Märkmikud peaksid töötama tõrgeteta
- README-failid peaksid olema selged ja täpsed
- Järgi hoidla olemasolevaid koodimustreid
- Säilita kooskõla teiste õppetundidega

## Lisamärkused

### Levinud komistuskivid

1. **Pythoni versioonide lahknevus:**
   - Veendu, et kasutusel oleks Python 3.12+
   - Mõned paketid ei pruugi vanemate versioonidega töötada
   - Kasuta Pythoni versiooni selgesõnaliseks määramiseks `python3 -m venv` versiooni määramiseks

2. **Keskkonnamuutujad:**
   - Loo alati fail `.env` failist `.env.example`
   - Ära lisa commit’i `.env` faili (see asub asukohas `.gitignore`)
   - Logi sisse käsuga `az login` võtmevabaks Entra ID autentimiseks

3. **Pakettide konfliktid:**
   - Kasuta puhast virtuaalkeskkonda
   - Installi failist `requirements.txt` üksikute pakettide asemel
   - Mõned märkmikud võivad vajada lisapakette, mida mainitakse nende Markdowni lahtrites

4. **Azure’i teenused:**
   - Azure’i tehisintellekti teenused vajavad aktiivset tellimust
   - Mõned funktsioonid on piirkonnapõhised
   - Veendu, et Azure OpenAI mudeli juurutus toetaks Responses API-t

### Õpitee

Õppetundide soovitatav läbimise järjekord:
1. **00-course-setup** - Alusta siit keskkonna seadistamiseks
2. **01-intro-to-ai-agents** - Saa selgeks tehisintellekti agentide põhialused
3. **02-explore-agentic-frameworks** - Õpi tundma eri raamistikke
4. **03-agentic-design-patterns** - Peamised disainimustrid
5. Jätka järjest nummerdatud õppetundidega

### Raamistiku valimine

Vali raamistik ja käituskeskkond oma eesmärkide järgi:
- **Enamik pilvepõhiseid Pythoni näiteid**: Microsoft Agent Framework (MAF) abil `FoundryChatClient`; `as_agent()` loob protsessisisese agendi.
- **Erandid**: Mõned näited kutsuvad Azure OpenAI-t otse ja õppetund 17 kasutab Foundry Localit. Vaata eeltingimuste kohta õppetunni README-faili.
- **Serveripoolsed viibaagendid** vajavad selgesõnalist agendiversiooni loomise kutset. Raamistiku koodi majutamine on eraldi juurutusetapp; vaata õppetunde 02 ja 16.

### Abi saamine

- Liitu [Microsoft Foundry kogukonna Discordiga](https://aka.ms/ai-agents/discord)
- Vaata konkreetsete juhiste saamiseks õppetundide README-faile
- Vaata peamist faili [README.md](./README.md) kursuse ülevaate saamiseks
- Üksikasjalikke seadistusjuhiseid leiad jaotisest [Kursuse seadistamine](./00-course-setup/README.md) üksikasjalike seadistusjuhiste jaoks

### Kaastöö tegemine

See on avatud õppematerjalide projekt. Kaastööd on teretulnud:
- Täienda koodinäiteid
- Paranda kirjavigu või vigu
- Lisa selgitavaid kommentaare
- Paku välja uusi õppetundide teemasid
- Tõlgi lisakeeltesse

Vaata [GitHubi probleeme](https://github.com/microsoft/ai-agents-for-beginners/issues) praeguste vajaduste kohta.

## Projektipõhine kontekst

### Mitmekeelne tugi

See hoidla kasutab automatiseeritud tõlkesüsteemi:
- toetatud on üle 50 keele
- Tõlked asuvad kataloogides `/translations/<lang-code>/` kataloogides
- GitHub Actionsi töövoog haldab tõlkeuuendusi
- Lähtefailid on ingliskeelsed ja asuvad hoidla juurkaustas

### Õppetunni struktuur

Iga õppetund järgib ühtset mustrit:
1. lingiga video pisipilt
2. kirjalik õppetunni sisu (README.md)
3. koodinäited mitmes raamistikus
4. õpieesmärgid ja eeltingimused
5. lingitud täiendavad õppematerjalid

### Koodinäidete nimetamine

Vorming: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Õppetund 1, MAF Python
- `14-sequential.ipynb` - Õppetund 14, MAF-i edasijõudnute mustrid
- `16-python-agent-framework.ipynb` - Õppetund 16, tootmiskeskkonna klienditoe agent
- `17-local-agent-foundry-local.ipynb` - Õppetund 17, kohalik agent Foundry Locali + Qweniga

### Erikataloogid

- `translated_images/` - Tõlgete lokaliseeritud pildid
- `images/` - Ingliskeelse sisu originaalpildid
- `.devcontainer/` - VS Code’i arenduskonteksti konfiguratsioon
- `.github/` - GitHub Actionsi töövood ja mallid

### Sõltuvused

Peamised paketid asukohast `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ja kursuseintegratsioonid
- `azure-ai-projects` - Microsoft Foundry projektid ja agendiversioonid
- `azure-identity` - Azure’i autentimine (AzureCliCredential)
- `azure-search-documents` - Azure AI Searchi integratsioon
- `mcp[cli]` - Model Context Protocoli tugi

Valikulised kaug-A2A-kliendid kasutavad `agent-framework-a2a` ja `a2a-sdk`; need on eraldi fikseeritud versiooniga sõltuvused failis `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->