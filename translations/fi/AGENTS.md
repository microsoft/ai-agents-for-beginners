# AGENTS.md

## Projektin yleiskuvaus

Tämä tietovarasto sisältää ”AI Agents for Beginners” -kokonaisuuden – kattavan opetuskurssin, jossa opetetaan kaikki AI-agenttien rakentamiseen tarvittava. Kurssi koostuu 18 oppitunnista (numeroitu 00–18) jotka käsittelevät perusteita, suunnittelumalleja, kehyksiä, tuotantoon vientiä, paikallisia/laitteessa toimivia agentteja sekä AI-agenttien tietoturvaa.

**Keskeiset teknologiat:**
- Python 3.12+
- Jupyter-muistikirjat interaktiiviseen oppimiseen
- AI-kehykset: Microsoft Agent Framework (MAF)
- Pilvialusta: Microsoft Foundry ja Microsoft Foundry Agent Service

**Arkkitehtuuri:**
- Oppitunteihin perustuva rakenne (00-18-kansiot)
- Jokainen oppitunti sisältää: README-dokumentaation ja koodiesimerkkejä (Jupyter-muistikirjat)ja kuvia
- Monikielinen tuki automatisoidun käännösjärjestelmän avulla
- Oppitunneissa on Python-muistikirjoja, joissa käytetään pääasiassa Microsoft Agent Frameworkia pilviesimerkeissä, poikkeuksina palveluntarjoajakohtaiset ja paikallisen suorituksen esimerkit

## Asennuskomennot

### Edellytykset
- Python 3.12 tai uudempi
- Azure-tilaus (Microsoft Foundrya varten)
- Azure CLI asennettuna ja todennettuna (`az login`)

### Alkuasetukset

1. **Kloonaa tai haarauta tietovarasto:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Luo ja aktivoi Python-virtuaaliympäristö:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Asenna riippuvuudet:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Määritä ympäristömuuttujat:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Vaaditut ympäristömuuttujat

Käytettäessä **Microsoft Foundry** (Pakollinen):
- `AZURE_AI_PROJECT_ENDPOINT` Microsoft Foundry -projektin päätepiste
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` Mallin käyttöönoton nimi (esim. gpt-5-mini)

Oppitunnin 16 **valinnaista hakuintegraatiota varten**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search -palvelun) päätepiste
- `AZURE_SEARCH_API_KEY` - Olemassa olevan indeksin kyselyavain. Oppitunnin 05 Python-muistikirja käyttää muistissa olevia tietoja.

Todennus: suorita `az login` ennen muistikirjojen suorittamista (käyttää `AzureCliCredential`).

## Kehitystyönkulku

### Jupyter-muistikirjojen suorittaminen

Jokaisessa oppitunnissa on useita Jupyter-muistikirjoja eri kehyksille:

1. **Käynnistä Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Siirry oppitunnin kansioon** (esim. `01-intro-to-ai-agents/code_samples/`)

3. **Avaa ja suorita muistikirjat:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Frameworkia käyttäen (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Frameworkia käyttäen (.NET)

### Microsoft Agent Frameworkin käyttäminen

**Microsoft Agent Framework + Microsoft Foundry:**
- Vaatii Azure-tilauksen
- Käyttää `FoundryChatClient` projektin Responses API:a varten; `as_agent()` luo prosessin sisäisen agentin, ei portaalin resurssia.
- Valmis tuotantokäyttöön, sisältää sisäänrakennetun havainnoitavuuden
- Tiedostomalli: `*-python-agent-framework.ipynb`

## Testausohjeet

Tämä on opetuskäyttöön tarkoitettu tietovarasto, jossa on esimerkkikoodia automatisoiduilla testeillä varustetun tuotantokoodin sijaan. Asennuksen ja muutosten tarkistaminen:

### Manuaalinen testaus

1. **Testaa Python-ympäristö:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testaa muistikirjan suoritus:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Tarkista ympäristömuuttujat:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Yksittäisten muistikirjojen suorittaminen

Avaa muistikirjat Jupyterissa ja suorita solut järjestyksessä. Jokainen muistikirja on itsenäinen ja sisältää:
- Tuontilausekkeet
- Määritysten lataaminen
- Agenttien toteutusesimerkkejä
- Odotetut tulosteet Markdown-soluissa

### Käyttöönotettujen agenttien savutestaus

Oppitunneilla, joilla agentti otetaan käyttöön Microsoft Foundry -isännöitynä agenttina (01, 04, 05, 16), tietovarasto sisältää savutestiluettelot polussa `tests/` jotka suorittaa `.github/workflows/smoke-test.yml` työnkulku käyttäen [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) -toimintoa. Nämä ovat kevyitä käyttöönoton jälkeisiä tarkistuksia (onko agentti tavoitettavissa ja noudattaako se kehotteiden perusodotuksia?), jotka täydentävät oppituntien 10 ja 16 arviointiputkea. Oppitunti 17 suoritetaan paikallisesti Foundry Localilla eikä sillä ole isännöityä päätepistettä, joten se validoidaan suorittamalla muistikirja suoraan. [testien/README.md](./tests/README.md) tietoa luetteloiden, oppituntien ja agenttien vastaavuudesta. Oppitunti 17

## Koodityyli

### Python-käytännöt

- **Python-versio**: 3.12+
- **Koodityyli**: Noudata Pythonin PEP 8 -käytäntöjä
- **Muistikirjat**: Selitä käsitteet selkeissä Markdown-soluissa
- **Tuonnit**: Ryhmittele vakiokirjaston, kolmannen osapuolen ja paikalliset tuonnit

### Jupyter-muistikirjojen käytännöt

- Lisää koodisolujen edelle kuvaavat Markdown-solut
- Lisää muistikirjoihin tulosteesimerkkejä viitteeksi
- Käytä selkeitä muuttujanimiä, jotka vastaavat oppituntien käsitteitä
- Pidä muistikirjan suoritusjärjestys lineaarisena (solu 1 → 2 → 3...)

### Tiedostojen järjestely

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Koonti ja käyttöönotto

### Dokumentaation rakentaminen

Tämä tietovarasto käyttää dokumentaatiossa Markdownia:
- README.md-tiedostot kunkin oppitunnin kansiossa
- README.md päätietovaraston juuressa
- Automatisoitu käännösjärjestelmä GitHub Actionsin kautta

### CI/CD-putki

Sijaitsee polussa `.github/workflows/`:

1. **co-op-translator.yml** - Automaattinen käännös yli 50 kielelle
2. **welcome-issue.yml** - Tervetuloa uusille ongelman ilmoittajille
3. **welcome-pr.yml** - Tervetuloa uusille pull request -tekijöille

### Käyttöönotto

Tämä on opetuskäyttöön tarkoitettu tietovarasto – käyttöönottoprosessia ei ole. Käyttäjät:
1. Haarauta tai kloonaa tietovarasto
2. Suorita muistikirjat paikallisesti tai GitHub Codespacesissa
3. Opi muokkaamalla ja kokeilemalla esimerkkejä

## Pull request -ohjeet

### Ennen lähettämistä

1. **Testaa muutoksesi:**
   - Suorita muutosten vaikutuksen alaiset muistikirjat kokonaan
   - Varmista, että kaikki solut suoritetaan virheittä
   - Tarkista, että tulosteet ovat asianmukaisia

2. **Dokumentaatiopäivitykset:**
   - Päivitä README.md, jos lisäät uusia käsitteitä
   - Lisää muistikirjoihin kommentteja monimutkaiselle koodille
   - Varmista, että Markdown-solut selittävät tarkoituksen

3. **Tiedostomuutokset:**
   - Vältä seuraavien `.env` tiedostojen lähettämistä (käytä `.env.example`)
   - Älä lähetä `venv/` tai `__pycache__/` hakemistoja
   - Säilytä muistikirjojen tulosteet, kun ne havainnollistavat käsitteitä
   - Poista väliaikaiset tiedostot ja varmuuskopioidut muistikirjat (`*-backup.ipynb`)

### PR-otsikon muoto

Käytä kuvaavia otsikoita:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Vaaditut tarkistukset

- Muistikirjojen tulee suorittua virheittä
- README-tiedostojen tulee olla selkeitä ja täsmällisiä
- Noudata tietovaraston olemassa olevia koodikäytäntöjä
- Säilytä yhdenmukaisuus muiden oppituntien kanssa

## Lisähuomioita

### Yleisiä sudenkuoppia

1. **Python-versioiden ristiriita:**
   - Varmista, että käytössä on Python 3.12+
   - Jotkin paketit eivät ehkä toimi vanhemmilla versioilla
   - Käytä `python3 -m venv` Python-version määrittämiseen eksplisiittisesti

2. **Ympäristömuuttujat:**
   - Luo aina `.env` tiedosto `.env.example`
   - Älä lähetä `.env` tiedostoa (se on polussa `.gitignore`)
   - Kirjaudu sisään komennolla `az login` salasanatonta Entra ID -todennusta varten

3. **Pakettiristiriidat:**
   - Käytä uutta virtuaaliympäristöä
   - Asenna komennolla `requirements.txt` yksittäisten pakettien sijaan
   - Jotkin muistikirjat saattavat edellyttää lisäpaketteja, jotka mainitaan niiden Markdown-soluissa

4. **Azure-palvelut:**
   - Azure AI -palvelut edellyttävät aktiivista tilausta
   - Jotkin ominaisuudet ovat aluekohtaisia
   - Varmista, että Azure OpenAI -mallin käyttöönotto tukee Responses API:a

### Oppimispolku

Suositeltu etenemisjärjestys oppitunneille:
1. **00-course-setup** - Aloita tästä ympäristön määritystä varten
2. **01-intro-to-ai-agents** - Ymmärrä AI-agenttien perusteet
3. **02-explore-agentic-frameworks** - Tutustu eri kehyksiin
4. **03-agentic-design-patterns** - Keskeiset suunnittelumallit
5. Jatka numeroituja oppitunteja järjestyksessä

### Kehyksen valinta

Valitse kehys ja suoritustapa tavoitteidesi mukaan:
- **Useimmat pilvipalvelun Python-esimerkit**: Microsoft Agent Framework (MAF) kanssa `FoundryChatClient`; `as_agent()` luo prosessin sisäisen agentin.
- **Poikkeukset**: Jotkin esimerkit kutsuvat Azure OpenAI:ta suoraan, ja oppitunti 17 käyttää Foundry Localia. Tarkista oppitunnin README-tiedostosta sen edellytykset.
- **Palvelinpuolen kehoteagentit** edellyttävät nimenomaista agenttiversion luontikutsua. Kehyskoodin isännöinti on erillinen käyttöönottovaihe; katso oppitunnit 02 ja 16.

### Avun saaminen

- Liity palvelimelle [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Katso oppituntikohtaiset ohjeet README-tiedostoista
- Tarkista päätason [README.md](./README.md) kurssin yleiskuvausta varten
- Katso [Course Setup](./00-course-setup/README.md) yksityiskohtaiset asennusohjeet

### Osallistuminen

Tämä on avoin opetusprojekti. Osallistuminen on tervetullutta:
- Paranna koodiesimerkkejä
- Korjaa kirjoitus- tai asiavirheitä
- Lisää selventäviä kommentteja
- Ehdota uusia oppituntiaiheita
- Käännä uusille kielille

Katso [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) ajankohtaiset tarpeet.

## Projektikohtainen tausta

### Monikielinen tuki

Tämä tietovarasto käyttää automatisoitua käännösjärjestelmää:
- Yli 50 tuettua kieltä
- Käännökset sijaitsevat `/translations/<lang-code>/` hakemistoissa
- GitHub Actions -työnkulku käsittelee käännöspäivitykset
- Lähdetiedostot ovat englanniksi tietovaraston juuressa

### Oppituntien rakenne

Jokainen oppitunti noudattaa yhtenäistä mallia:
1. Videon pikkukuva linkkeineen
2. Kirjallinen oppituntisisältö (README.md)
3. Koodiesimerkkejä useilla kehyksillä
4. Oppimistavoitteet ja edellytykset
5. Linkkejä lisäoppimateriaaleihin

### Koodiesimerkkien nimeäminen

Muoto: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Oppitunti 1, MAF Python
- `14-sequential.ipynb` - Oppitunti 14, MAF:n edistyneet mallit
- `16-python-agent-framework.ipynb` - Oppitunti 16, tuotantokäyttöön tarkoitettu asiakastukiagentti
- `17-local-agent-foundry-local.ipynb` - Oppitunti 17, paikallinen agentti, jossa käytetään Foundry Localia + Qwenia

### Erityishakemistot

- `translated_images/` - Käännettyjen versioiden lokalisoidut kuvat
- `images/` - Englanninkielisen sisällön alkuperäiset kuvat
- `.devcontainer/` - VS Coden kehityssäilön määritys
- `.github/` - GitHub Actions -työnkulut ja mallit

### Riippuvuudet

Keskeiset paketit paketista `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ja kurssi-integraatiot
- `azure-ai-projects` - Microsoft Foundry -projektit ja agenttiversiot
- `azure-identity` - Azure-todennus (AzureCliCredential)
- `azure-search-documents` - Azure AI Search -integraatio
- `mcp[cli]` - Model Context Protocol -tuki

Valinnaiset etä-A2A-asiakasohjelmat käyttävät `agent-framework-a2a` ja `a2a-sdk`, jotka kiinnitetään erikseen polussa `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->