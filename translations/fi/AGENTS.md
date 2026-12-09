# AGENTS.md

## Projektin yleiskatsaus

Tämä repositorio sisältää kurssin "AI-agentit aloittelijoille" – kattavan koulutuskurssin, joka opettaa kaiken AI-agenttien rakentamiseen tarvittavan. Kurssi koostuu 18 oppitunnista (numerot 00–18), jotka käsittelevät perusteita, suunnittelumalleja, viitekehyksiä, tuotantoon käyttöönottoa, paikallisia/laitteessa toimivia agentteja sekä AI-agenttien tietoturvaa.

**Keskeiset teknologiat:**
- Python 3.12+
- Jupyter Notebookit vuorovaikutteiseen oppimiseen
- AI-viitekehykset: Microsoft Agent Framework (MAF)
- Pilvialusta: Microsoft Foundry ja Microsoft Foundry Agent Service

**Arkkitehtuuri:**
- Oppitunteihin perustuva rakenne (hakemistot 00–18)
- Kukin oppitunti sisältää: README-dokumentaation, koodiesimerkkejä (Jupyter Notebookit) ja kuvia
- Monikielinen tuki automatisoidun käännösjärjestelmän avulla
- Python-notebookeja eri oppitunneilla. Pilviesimerkeissä käytetään pääasiassa Microsoft Agent Frameworkia, mutta mukana on myös palveluntarjoajakohtaisia ja paikallisen ajonaikaisen ympäristön poikkeuksia

## Asennuskomennot

### Edellytykset
- Python 3.12 tai uudempi
- Azure-tilaus (Microsoft Foundryta varten)
- Azure CLI asennettuna ja todennettuna (`az login`)

### Alkuasennus

1. **Kloonaa tai haarauta repositorio:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Luo ja aktivoi Pythonin virtuaaliympäristö:**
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

### Pakolliset ympäristömuuttujat

**Microsoft Foundryta** varten (pakollinen):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry -projektin päätepiste
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Mallin käyttöönoton nimi (esim. gpt-5-mini)

**Oppitunnin 16 valinnaista hakuintegraatiota** varten:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ:n (Azure AI Search) palvelun päätepiste
- `AZURE_SEARCH_API_KEY` - Kyselyavain olemassa olevalle indeksille. Oppitunnin 05 Python-notebook käyttää muistissa olevaa dataa.

Todentaminen: Suorita `az login` ennen notebookien suorittamista (käyttää kohdetta `AzureCliCredential`).

## Kehitystyönkulku

### Jupyter Notebookien suorittaminen

Kukin oppitunti sisältää useita Jupyter Notebookeja eri viitekehyksiä varten:

1. **Käynnistä Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Siirry oppitunnin hakemistoon** (esim. `01-intro-to-ai-agents/code_samples/`)

3. **Avaa ja suorita notebookit:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Frameworkin käyttö (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Frameworkin käyttö (.NET)

### Microsoft Agent Frameworkin käyttäminen

**Microsoft Agent Framework + Microsoft Foundry:**
- Edellyttää Azure-tilausta
- Käyttää kohdetta `FoundryChatClient` projektin Responses APIa varten; `as_agent()` luo prosessin sisäisen agentin, ei portaalin resurssia.
- Tuotantokäyttöön valmis, sisäänrakennettu havainnoitavuus
- Tiedostomalli: `*-python-agent-framework.ipynb`

## Testausohjeet

Tämä on koulutusrepositorio, joka sisältää esimerkkikoodia automaattisesti testatun tuotantokoodin sijaan. Voit tarkistaa asennuksen ja muutokset seuraavasti:

### Manuaalinen testaus

1. **Testaa Python-ympäristö:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testaa notebookien suoritus:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Tarkista ympäristömuuttujat:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Yksittäisten notebookien suorittaminen

Avaa notebookit Jupyterissa ja suorita solut järjestyksessä. Kukin notebook on itsenäinen ja sisältää:
- Import-lauseet
- Kokoonpanon lataamisen
- Esimerkkejä agenttien toteutuksista
- Odotetut tulosteet markdown-soluissa

### Käyttöönotettujen agenttien savutestaus

Oppitunneilla, joilla agentti otetaan käyttöön Microsoft Foundryn isännöimänä agenttina (01, 04, 05, 16), repositoriossa on savutestiluetteloita kohteessa `tests/`. `.github/workflows/smoke-test.yml`-työnkulku suorittaa ne [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) -toiminnon avulla. Ne ovat kevyt käyttöönoton jälkeinen tarkistus (onko agentti tavoitettavissa ja noudattaako se kehotteiden perusodotuksia?), joka täydentää oppituntien 10 ja 16 arviointiputkea. Katso tiedostosta [tests/README.md](./tests/README.md) luettelon, oppitunnin ja agentin vastaavuudet. Oppitunti 17 toimii paikallisesti Foundry Localilla, eikä sillä ole isännöityä päätepistettä, joten sen toimivuus tarkistetaan suorittamalla sen notebook suoraan.

## Koodityyli

### Python-käytännöt

- **Python-versio**: 3.12+
- **Koodityyli**: Noudata Pythonin vakiomuotoisia PEP 8 -käytäntöjä
- **Notebookit**: Selitä käsitteet selkeillä markdown-soluilla
- **Importit**: Ryhmittele standardikirjaston, kolmannen osapuolen ja paikalliset importit

### Jupyter Notebook -käytännöt

- Lisää koodisoluja ennen kuvaavia markdown-soluja
- Lisää notebookeihin tulostusesimerkkejä viitteeksi
- Käytä selkeitä muuttujanimiä, jotka vastaavat oppitunnin käsitteitä
- Pidä notebookin suoritusjärjestys lineaarisena (solu 1 → 2 → 3...)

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

### Dokumentaation luominen

Tässä repositoriossa dokumentaatio kirjoitetaan Markdown-muodossa:
- README.md-tiedostot kunkin oppitunnin kansiossa
- README.md-tiedosto repositorion juuressa
- Automatisoitu käännösjärjestelmä GitHub Actionsin kautta

### CI/CD-putki

Sijainti: `.github/workflows/`:

1. **co-op-translator.yml** - Automaattinen käännös yli 50 kielelle
2. **welcome-issue.yml** - Tervetulotoivotus uusille ongelmailmoituksen tekijöille
3. **welcome-pr.yml** - Tervetulotoivotus uusille pull request -osallistujille

### Käyttöönotto

Tämä on koulutusrepositorio – käyttöönottoa ei ole. Käyttäjät:
1. Haarauttavat tai kloonaavat repositorion
2. Suorittavat notebookit paikallisesti tai GitHub Codespacesissa
3. Oppivat muokkaamalla ja kokeilemalla esimerkkejä

## Pull request -ohjeet

### Ennen lähettämistä

1. **Testaa muutoksesi:**
   - Suorita kokonaan kaikki muutosten kohteena olevat notebookit
   - Varmista, että kaikki solut suoritetaan virheittä
   - Tarkista, että tulosteet ovat asianmukaisia

2. **Dokumentaation päivitykset:**
   - Päivitä README.md, jos lisäät uusia käsitteitä
   - Lisää notebookeihin kommentteja monimutkaisesta koodista
   - Varmista, että markdown-solut selittävät tarkoituksen

3. **Tiedostomuutokset:**
   - Vältä `.env`-tiedostojen committaamista (käytä kohdetta `.env.example`)
   - Älä committaa hakemistoja `venv/` tai `__pycache__/`
   - Säilytä notebookien tulosteet, kun ne havainnollistavat käsitteitä
   - Poista väliaikaistiedostot ja varmuuskopio-notebookit (`*-backup.ipynb`)

### PR-otsikon muoto

Käytä kuvaavia otsikoita:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Vaaditut tarkistukset

- Notebookien tulee suorittua virheittä
- README-tiedostojen tulee olla selkeitä ja paikkansapitäviä
- Noudata repositoriossa käytössä olevia koodikäytäntöjä
- Säilytä yhdenmukaisuus muiden oppituntien kanssa

## Lisähuomioita

### Yleisiä sudenkuoppia

1. **Python-versioiden ristiriita:**
   - Varmista, että käytössä on Python 3.12+
   - Jotkin paketit eivät välttämättä toimi vanhemmilla versioilla
   - Määritä Python-versio erikseen käyttämällä kohdetta `python3 -m venv`

2. **Ympäristömuuttujat:**
   - Luo aina `.env` kohteesta `.env.example`
   - Älä committaa tiedostoa `.env` (se on kohteessa `.gitignore`)
   - Kirjaudu sisään komennolla `az login` salasanattomaan Entra ID -todentamiseen

3. **Pakettiristiriidat:**
   - Käytä uutta virtuaaliympäristöä
   - Asenna kohteesta `requirements.txt` yksittäisten pakettien sijaan
   - Jotkin notebookit saattavat edellyttää lisäpaketteja, jotka mainitaan niiden markdown-soluissa

4. **Azure-palvelut:**
   - Azure AI -palvelut edellyttävät aktiivista tilausta
   - Jotkin ominaisuudet ovat aluekohtaisia
   - Varmista, että Azure OpenAI -mallisi käyttöönotto tukee Responses APIa

### Oppimispolku

Suositeltu etenemisjärjestys oppituntien läpi:
1. **00-course-setup** - Aloita tästä ympäristön asennusta varten
2. **01-intro-to-ai-agents** - Tutustu AI-agenttien perusteisiin
3. **02-explore-agentic-frameworks** - Tutustu eri viitekehyksiin
4. **03-agentic-design-patterns** - Keskeiset suunnittelumallit
5. Jatka numeroituja oppitunteja järjestyksessä

### Viitekehyksen valinta

Valitse viitekehys ja ajonaikainen ympäristö tavoitteidesi mukaan:
- **Useimmat Python-pilviesimerkit**: Microsoft Agent Framework (MAF) kohteen `FoundryChatClient` kanssa; `as_agent()` luo prosessin sisäisen agentin.
- **Poikkeukset**: Jotkin esimerkit kutsuvat Azure OpenAIta suoraan, ja oppitunnissa 17 käytetään Foundry Localia. Tarkista oppitunnin README-tiedostosta sen edellytykset.
- **Palvelinpuolen kehoteagentit** edellyttävät erillistä agenttiversion luontikutsua. Viitekehyksen koodin isännöinti on erillinen käyttöönottovaihe; katso oppitunnit 02 ja 16.

### Avun saaminen

- Liity [Microsoft Foundry Community Discordiin](https://aka.ms/ai-agents/discord)
- Katso tarkemmat ohjeet oppituntien README-tiedostoista
- Katso kurssin yleiskatsaus päätiedostosta [README.md](./README.md)
- Katso yksityiskohtaiset asennusohjeet kohdasta [Kurssin asennus](./00-course-setup/README.md)

### Osallistuminen

Tämä on avoin koulutusprojekti. Osallistuminen on tervetullutta:
- Paranna koodiesimerkkejä
- Korjaa kirjoitusvirheitä tai virheitä
- Lisää selventäviä kommentteja
- Ehdota uusia oppituntiaiheita
- Käännä lisää kieliä

Katso ajankohtaiset tarpeet kohdasta [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues).

## Projektikohtainen konteksti

### Monikielinen tuki

Tässä repositoriossa käytetään automatisoitua käännösjärjestelmää:
- Yli 50 tuettua kieltä
- Käännökset `/translations/<lang-code>/`-hakemistoissa
- GitHub Actions -työnkulku käsittelee käännösten päivitykset
- Lähdetiedostot ovat englanniksi repositorion juuressa

### Oppituntien rakenne

Kaikki oppitunnit noudattavat samaa rakennetta:
1. Videon pikkukuva linkkeineen
2. Oppitunnin kirjallinen sisältö (README.md)
3. Koodiesimerkkejä useilla viitekehyksillä
4. Oppimistavoitteet ja edellytykset
5. Linkkejä lisäoppimateriaaleihin

### Koodiesimerkkien nimeäminen

Muoto: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Oppitunti 1, MAF Python
- `14-sequential.ipynb` - Oppitunti 14, MAF:n edistyneet mallit
- `16-python-agent-framework.ipynb` - Oppitunti 16, tuotantokäyttöön tarkoitettu asiakastukiagentti
- `17-local-agent-foundry-local.ipynb` - Oppitunti 17, paikallinen agentti Foundry Localilla + Qwenillä

### Erikoishakemistot

- `translated_images/` - Käännettyjen kuvien lokalisoidut versiot
- `images/` - Englanninkielisen sisällön alkuperäiset kuvat
- `.devcontainer/` - VS Coden kehityssäilön kokoonpano
- `.github/` - GitHub Actions -työnkulut ja -mallit

### Riippuvuudet

Keskeiset paketit kohteesta `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ja kurssi-integraatiot
- `azure-ai-projects` - Microsoft Foundry -projektit ja agenttiversiot
- `azure-identity` - Azure-todentaminen (AzureCliCredential)
- `azure-search-documents` - Azure AI Search -integraatio
- `mcp[cli]` - Model Context Protocol -tuki

Valinnaiset etä-A2A-asiakasohjelmat käyttävät kohteita `agent-framework-a2a` ja `a2a-sdk`, jotka on kiinnitetty erikseen kohteessa `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->