# Kurssin käyttöönotto

## Johdanto

Tässä oppitunnissa käydään läpi, miten kurssin koodiesimerkkejä suoritetaan.

## Liity muiden oppijoiden joukkoon ja pyydä apua

Ennen kuin alat kloonata repositoriota, liity [AI Agents For Beginners -Discord-kanavalle](https://aka.ms/ai-agents/discord) jos tarvitset apua käyttöönotossa, sinulla on kurssiin liittyviä kysymyksiä tai haluat tutustua muihin oppijoihin.

## Kloonaa tai haarukoi tämä repositorio

Aloita kloonaamalla tai haarukoimalla GitHub-repositorio. Näin saat kurssimateriaalista oman version, jossa voit suorittaa, testata ja muokata koodia!

Tämä onnistuu napsauttamalla linkkiä, jolla voit <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">haarukoida repositorion</a>

Sinulla pitäisi nyt olla oma haarukoitu versio kurssista seuraavassa linkissä:

![Haarukoitu repositorio](../../../translated_images/fi/forked-repo.33f27ca1901baa6a.webp)

### Pintakloonaus (suositeltu työpajaan / Codespaces)

  >Koko repositorio voi olla suuri (~3 Gt) kun lataat koko historian ja kaikki tiedostot. Jos osallistut vain työpajaan tai tarvitset vain muutaman oppitunnin kansion, pintakloonaus (tai osittainen kloonaus) lataa huomattavasti vähemmän.

#### Nopea pintakloonaus — minimaalinen historia, kaikki tiedostot

Korvaa `<your-username>` alla olevissa komennoissa oman haarukkasi URL-osoitteella (tai halutessasi alkuperäisen repositorion URL-osoitteella).

Voit kloonata vain uusimman commit-historian (pieni lataus):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Tietyn haaran kloonaaminen:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Osittainen (harva) kloonaus — minimaaliset tiedostosisällöt ja vain valitut kansiot

Tässä käytetään osittaista kloonausta ja harvaa uloskuittausta (vaatii Git-version 2.25 tai uudemman; suosituksena on käyttää nykyaikaista Gitiä, joka tukee osittaista kloonausta):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Siirry repositorion kansioon:

```bash
cd ai-agents-for-beginners
```

Määritä sitten, mitkä kansiot haluat (alla olevassa esimerkissä on kaksi kansiota):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Kun olet kloonannut ja tarkistanut tiedostot, voit vapauttaa levytilaa poistamalla repositorion metatiedot, jos tarvitset vain tiedostoja (ei Git-historiaa), poista repositorion metatiedot (💀 peruuttamatonta — menetät kaikki Git-toiminnot):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespacesin käyttäminen (suositellaan suurten paikallisten latausten välttämiseksi)

- Luo tälle repositoriolle uusi Codespace seuraavan kautta: [GitHubin käyttöliittymä](https://github.com/codespaces).  

- Suorita luodun Codespacen päätteessä jokin yllä olevista pintakloonauksen/tai harvan kloonauksen komennoista, jotta saat Codespacen työtilaan vain tarvitsemasi oppituntien kansiot.
- Valinnainen: kun olet kloonannut Codespacesissa, vapauta lisätilaa poistamalla .git (katso poistokomennot yllä).
- Huomaa: jos haluat avata repositorion suoraan Codespacesissa (ilman ylimääräistä kloonausta), huomioi, että Codespaces luo kehityssäilön ympäristön ja saattaa silti varata enemmän resursseja kuin tarvitset.

#### Vinkkejä

- Vaihda kloonaus-URL aina oman haarukkasi URL-osoitteeksi, jos haluat muokata repositoriota/ja tehdä commitin.
- Jos tarvitset myöhemmin lisää historiaa tai tiedostoja, voit noutaa ne tai lisätä harvan uloskuittauksen asetuksiin muita kansioita.

## Koodin suorittaminen

Tämä kurssi sisältää Jupyter-muistikirjoja, joiden avulla voit hankkia käytännön kokemusta tekoälyagenttien rakentamisesta.

Foundry-muistikirjat käyttävät **Microsoft Agent Frameworkia (MAF)**. `FoundryChatClient` lähettää pyyntöjä **Foundry-projektisi Responses API -rajapintaan**. Agentti ja sen Python-työkalut suoritetaan kernelissä; kutsuminen `as_agent()` ei julkaise isännöityä agenttia.

Alla olevat ohjeet koskevat `*-python-agent-framework.ipynb` muistikirjoja. Muilla Python-esimerkeillä, kuten erillisillä Azure OpenAI- ja paikallisen mallin muistikirjoilla, on omat edellytyksensä.

## Vaatimukset

- Python 3.12 tai uudempi
  - **HUOMAUTUS**: Jos Python 3.12 ei ole asennettuna, asenna se. Luo sitten virtuaaliympäristö komennolla python3.12, jotta requirements.txt-tiedostosta asennetaan oikeat versiot.
  
    >Esimerkki

    Luo Pythonin virtuaaliympäristön kansio:

    ```bash
    python -m venv venv
    ```

    Aktivoi sitten virtuaaliympäristö seuraavaa varten:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 tai uudempi: Jos käytät .NET-koodiesimerkkejä, varmista, että asennat [.NET 10 SDK:n](https://dotnet.microsoft.com/download/dotnet/10.0) tai uudemman. Tarkista sitten asennetun .NET SDK:n versio:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — tarvitaan todennukseen. Asenna osoitteesta [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-tilaus** — tarvitaan Microsoft Foundryn ja Microsoft Foundry Agent Servicen käyttöön.
- **Microsoft Foundry -projekti** — projekti, johon on otettu käyttöön malli (esim. `gpt-5-mini`). Katso [vaihe 1](#step-1-create-a-microsoft-foundry-project) alla.

Olemme sisällyttäneet repositorion juureen `requirements.txt` tiedoston, joka sisältää kaikki koodiesimerkkien suorittamiseen tarvittavat Python-paketit.

Voit asentaa paketit suorittamalla seuraavan komennon repositorion juuressa olevassa päätteessä:

```bash
pip install -r requirements.txt
```

Suosittelemme luomaan Pythonin virtuaaliympäristön ristiriitojen ja ongelmien välttämiseksi.

## VSCode-asennus

Varmista, että käytät VSCodessa oikeaa Python-versiota.

![kuva](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundryn ja Microsoft Foundry Agent Servicen käyttöönotto

### Vaihe 1: Luo Microsoft Foundry -projekti

Muistikirjojen suorittamiseen tarvitaan Microsoft Foundry **-projekti** , johon on otettu käyttöön malli. Jos sinulla on jo pääsy sellaiseen, siirry vaiheeseen 2. Muussa tapauksessa luo projekti nykyisessä Microsoft Foundry -ympäristössä; hubia ei tarvita.

1. Siirry osoitteeseen [ai.azure.com](https://ai.azure.com) ja kirjaudu sisään Azure-tililläsi.
2. Valitse **Luo projekti** ja luo projekti noudattamalla ohjeita.
3. Siirry projektissa kohtaan **Koosta** → **Mallit**, valitse tuettu malli ja ota se käyttöön.

### Vaihe 2: Hae projektin päätepiste ja mallin käyttöönoton nimi

Siirry Microsoft Foundry -portaalissa projektiisi:

- **Projektin päätepiste** — Siirry **Yleiskatsaus** -sivulle ja kopioi päätepisteen URL-osoite.

![Projektin yhteysmerkkijono](../../../translated_images/fi/project-endpoint.8cf04c9975bbfbf1.webp)

- **Mallin käyttöönoton nimi** — Siirry kohtaan **Koosta** → **Mallit**, valitse käyttöön ottamasi malli ja merkitse sen käyttöönoton nimi muistiin.

### Vaihe 3: Kirjaudu Azureen komennolla `az login`

Suorita `az login` päätteessä **koneessa tai Codespacessa, jossa Jupyter-kernelisi suoritetaan**. Valitse tilaus, joka sisältää vaiheen 1 projektin.

#### Henkilökohtaiset Microsoft-tilit

Henkilökohtaisella Microsoft-tilillä (kuten `@hotmail.com` tai `@outlook.com`) voi käyttää näitä muistikirjoja, jos siihen liittyy Azuren maksuton tilaus tai käytön mukaan laskutettava tilaus. Et **tarvitse** työ- tai koulutiliä tai uutta vuokraajaa. Tilauksesi on jo yhdistetty Microsoft Entra -vuokraajaan, jota kutsutaan usein nimellä **Oletushakemisto**. Sinulla on silti oltava käytettävissä oleva mallin käyttöönotto ja kiintiö; mallikutsut voivat aiheuttaa kustannuksia.

Vaihda Azure-portaalissa tilauksesi sisältävään hakemistoon ja kopioi **Microsoft Entra ID → Yleiskatsaus → Vuokraajan tunnus**. Jos CLI:ssä on jo valittuna oikea tilaus, `az account show --query tenantId -o tsv` antaa saman tunnuksen. Korvaa alla olevat paikkamerkit (myös kulmasulkeet mukaan lukien):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Miksi `az login`?** Nämä muistikirjat käyttävät `AzureCliCredential` joten ne käyttävät valitsemaasi CLI-kirjautumisidentiteettiä eivätkä editoriin välimuistiin tallennettua toista tiliä. Mallin API-avainta ei tarvita. Tavallisesti et **tarvitse** välittää `--scope`: SDK pyytää palvelua varten tunnuksen. Jos CLI pyytää sinua nimenomaisesti kirjautumaan uudelleen Foundry-yleisöä varten, käytä `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Säilytä `https://` etuliite.

#### Anna oppijalle projektin käyttöoikeus

Jos haluat suorittaa nämä muistikirjat olemassa olevaa käyttöönottoa vasten, käytä roolia **Foundry User** (aiemmin nimeltään **Azure AI User**) -roolina **Foundry-projektissa**, tai vastaavia ylätason resurssilta perittyjä tietotason käyttöoikeuksia. Tämä rooli mahdollistaa projektin päättelyn ja agenttien rakentamisen. Azure-resurssin tarkastelu- tai hallintaoikeus ei yksinään anna tietotason käyttöoikeuksia. Projektin luominen ja mallin käyttöönotto vaiheessa 1 ovat erillisiä hallinnollisia tehtäviä.

Projektin kohdassa **Käyttöoikeuksien hallinta ((IAM))**, tarkista oppijan käyttöoikeudet ennen roolin lisäämistä. Pyydä tarvittaessa henkilöä, jolla on oikeus määrittää rooleja kyseisessä laajuudessa, (esimerkiksi **Omistajaa** siinä laajuudessa) suorittamaan seuraava komento. Käytä oppijan **käyttäjäobjektin tunnusta projektin vuokraajassa**, — älä sähköpostiosoitetta, vuokraajan tunnusta tai tilauksen tunnusta. Oppija voi hakea sen sisäänkirjautumisen jälkeen komennolla `az ad signed-in-user show --query id -o tsv`. Kopioi projektin täydellinen Azure-resurssin **tunnus** (jonka lopussa on `/accounts/<account>/projects/<project>`) portaalin ominaisuuksissa; se **ei ole** HTTPS-päätepiste.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Tämä on vakaa roolitunnus, jota suositellaan ohjeessa [Microsoft Learn: Foundryn roolipohjainen käyttöoikeuksien hallinta](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Uuden roolimäärittelyn voimaantuloa voi joutua odottamaan muutaman minuutin.

### Vaihe 4: Luo `.env` tiedosto

Kopioi esimerkkitiedosto:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Avaa `.env` ja täytä nämä kaksi arvoa:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Muuttuja | Mistä se löytyy |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portaali → projektisi → **Yleiskatsaus** -sivu |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portaali → **Koosta** → **Mallit** → käyttöön ottamasi mallin käyttöönoton nimi |
| `AZURE_TENANT_ID` (valinnainen) | Aseta vaiheessa 3 saatu vuokraajan tunnus, jotta tunnuspyynnöt kohdistuvat projektin hakemistoon. Jätä tyhjäksi, jos haluat käyttää aktiivista CLI-hakemistoa. |

Useimmille oppitunneille tässä kaikki! Muistikirjat todentavat automaattisesti `az login` istunnon kautta.

### Vaihe 5: Asenna Python-riippuvuudet

```bash
pip install -r requirements.txt
```

Suorita tämä aiemmin luomassasi virtuaaliympäristössä ja valitse sitten kyseinen ympäristö muistikirjan Jupyter-kerneliksi.

### Tarkista käyttöönotto

- [ ] Suorita `az account show` kernelin ympäristössä. Tarkista, että `tenantId` ja tilaus `id` vastaavat Azure-portaalissa Foundry-projektille näkyvää hakemistoa ja tilausta.
- [ ] Suorita `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Aikaleima tarkoittaa, että Entra myönsi Foundry-tunnuksen; kysely ei tulosta itse tunnusta. Tämä ei **testaa** projektin käyttöoikeuksia.
- [ ] Avaa kyseisen tilauksen Foundry-resurssi ja projekti. Vertaa niiden **Yleiskatsaus → Projektin päätepiste** -arvoa tiedostossa olevaan arvoon `AZURE_AI_PROJECT_ENDPOINT` omassa `.env`-tiedostossasi; tarkista myös tilin isäntänimi ja `/api/projects/<project-name>`. Tarkista käyttöönoton nimi samasta projektista. Pelkkä URL-osoite ei kerro tilausta tai vuokraajaa.
- [ ] Kun olet tehnyt `az login`, `az account set` - tai `.env` muokkauksen, käynnistä Jupyter-kernel uudelleen ja suorita sitten muistikirja ensimmäisestä solusta alkaen. Esitarkistukset tarkistavat asetukset ja tunnuksen hankinnan; ensimmäinen agentin suoritus testaa palvelun käyttöoikeuden. Älä jaa tunnuksia tai suojaamattomia tilitietoja, kun pyydät apua.

## Valinnainen käyttöönotto: Foundry IQ (Azure AI Search; oppitunnit 5 ja 16)

Oppitunneilla 5 ja 16 käytetään oletusarvoisesti **muistissa olevaa tietämyskantaa** . Oppitunti 5 ei ota yhteyttä Search-palveluun. Oppitunti 16 käyttää olemassa olevaa indeksiä vain, jos **molemmat** `AZURE_SEARCH_SERVICE_ENDPOINT` ja `AZURE_SEARCH_API_KEY` on asetettu. Se tekee indeksiin vain kyselyitä, joten käytä **kyselyavainta**, älä järjestelmänvalvojan avainta. Katso [oppitunnin 16 edellytykset](../16-deploying-scalable-agents/README.md#prerequisites) indeksin kenttiä varten.

Alla olevat RBAC-vaiheet koskevat erillistä indeksinluontiohjetta ja omaa koodiasi. Ohita ne oppituntien muistikirjoissa; ne eivät ota käyttöön avaimetonta Searchia oppitunnilla 16.

1. **Ota roolipohjainen käyttöoikeuksien hallinta käyttöön** Search-palvelussasi:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Määritä itsellesi tarvittavat roolit** (indeksien luomiseen/indeksien lataamiseen ja kyselyiden tekemiseen):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Lisää päätepiste** tiedostoosi `.env` :

| Muuttuja | Mistä se löytyy |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portaali → oma **Azure AI Search** -resurssi → **Yleiskatsaus** → URL-osoite |
| `AZURE_SEARCH_API_KEY` | Valinnaista oppitunnin 16 integrointia varten: Azure-portaali → Search-palvelusi → **Asetukset** → **Avaimet** → **Kyselyavainten hallinta** |

> **Miksi käyttää avaimetonta yhteyttä?** Järjestelmänvalvojan avaimet antavat täydet kirjoitusoikeudet Search-palveluun, ja ne voivat vuotaa `.env` tiedostojen kautta. RBAC:n kanssa käytetään sen sijaan `az login` identiteettiäsi — samaa avaimetonta Entra ID -käytäntöä, jota kurssin muistikirjat käyttävät (käyttäen `AzureCliCredential` / `DefaultAzureCredential`). Katso [Yhdistä Azure AI Searchiin roolien avulla](https://learn.microsoft.com/azure/search/search-security-rbac).

Katso [Azure AI Searchin käyttöönotto-oppaasta](./AzureSearch.md) Python- ja .NET-esimerkit indeksien täydelliseen luomiseen.

## Lisäasetukset muistikirjoille, jotka kutsuvat Azure OpenAI -palvelua suoraan

Oppitunnin 2 Azure OpenAI -variantti ja oppitunnin 6 järjestelmäviestimuistikirja kutsuvat **Azure OpenAI** -palvelua suoraan sen sijaan, että ne käyttäisivät Foundry-projektia. Aseta seuraavat muuttujat vain niitä käyttäville esimerkeille; niitä ei tarvita muuttujalle `*-python-agent-framework.ipynb`.

| Muuttuja | Mistä löydät sen |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portaali → oma **Azure OpenAI** -resurssi → **Keys and Endpoint** → Endpoint (esim. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | käyttöön otetun mallisi nimi (esim. `gpt-5-mini`), joka tukee Responses APIa |
| `AZURE_OPENAI_API_KEY` | Valinnainen — vain jos käytät avainpohjaista todennusta muuttujan `az login` / Entra ID sijaan |

> Responses API käyttää vakaata `/openai/v1/`-päätepistettä, joten muuttujaa `api-version` ei tarvita. Kirjaudu sisään muuttujalla `az login` käyttääksesi avaimetonta Entra ID -todennusta.

## Vaihtoehtoinen palveluntarjoaja: MiniMax (OpenAI-yhteensopiva)

[MiniMax](https://platform.minimaxi.com/) tarjoaa suurikontekstisia malleja (jopa 204K tokenia) OpenAI-yhteensopivan API:n kautta. Microsoft Agent Frameworkin `OpenAIChatClient` toimii minkä tahansa OpenAI-yhteensopivan päätepisteen kanssa, joten voit käyttää MiniMaxia suoraan vaihtoehtona oppitunneilla, joilla käytetään muuttujaa `OpenAIChatClient`.

Lisää nämä muuttujat `.env`-tiedostoosi:

| Muuttuja | Mistä löydät sen |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Käytä arvoa `https://api.minimax.io/v1` (oletusarvo) |
| `MINIMAX_MODEL_ID` | Käytettävän mallin nimi (esim. `MiniMax-M3`) |

**Esimerkkimalleja**: `MiniMax-M3` (suositus), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (nopeammat vastaukset). Mallien nimet ja saatavuus voivat muuttua ajan myötä, ja tietyn mallin käyttöoikeus voi riippua tilistäsi.

Muuttujaa `OpenAIChatClient` käyttävät koodiesimerkit (esim. oppitunnin 14 hotellivaraustyönkulku) tunnistavat MiniMax-määrityksesi ja käyttävät sitä automaattisesti, kun `MINIMAX_API_KEY` on asetettu.

## Vaihtoehtoinen palveluntarjoaja: Novita AI (OpenAI-yhteensopiva)

[Novita AI](https://novita.ai/llm-api) tarjoaa OpenAI-yhteensopivan API:n avoimen lähdekoodin ja huipputason LLM-malleille (DeepSeek, Llama, Qwen ja muita). Microsoft Agent Frameworkin `OpenAIChatClient` toimii minkä tahansa OpenAI-yhteensopivan päätepisteen kanssa, joten voit käyttää Novita AI:ta suoraan vaihtoehtona Azure OpenAI- tai OpenAI-palvelulle.

Lisää nämä muuttujat `.env`-tiedostoosi:

| Muuttuja | Mistä löydät sen |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Käytä arvoa `https://api.novita.ai/openai/v1` (oletusarvo) |
| `NOVITA_MODEL_ID` | Käytettävän mallin nimi (esim. `moonshotai/kimi-k3`) |

**Esimerkkimalleja**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI isännöi myös monia muita avoimen lähdekoodin malliperheitä (Llama, Qwen, GLM ja muita) — tarkista [Novita AI:n mallikirjastosta](https://novita.ai/llm-api) ajantasainen luettelo saatavilla olevista malleista ja niiden mallitunnuksista.

Nykyiset esimerkit eivät käytä `NOVITA_*`-muuttujia automaattisesti. Jos haluat käyttää Novita AI:ta, välitä nämä arvot eksplisiittisesti luodessasi `OpenAIChatClient`-oliota suoritettavassa esimerkissä.

## Vaihtoehtoinen palveluntarjoaja: Foundry Local (mallien suorittaminen laitteella)

[Foundry Local](https://foundrylocal.ai) on kevyt suoritusympäristö, joka lataa, hallinnoi ja tarjoaa kielimalleja **kokonaan omalla koneellasi** OpenAI-yhteensopivan API:n kautta — pilvipalvelua ei tarvita.

Microsoft Agent Frameworkin `OpenAIChatClient` toimii minkä tahansa OpenAI-yhteensopivan päätepisteen kanssa, joten Foundry Local on Azure OpenAI -palvelun suoraan käytettävä paikallinen vaihtoehto.

**1. Asenna Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Lataa ja suorita malli** (tämä käynnistää myös paikallisen palvelun):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Asenna Python SDK**, jota käytetään mallin lataamiseen ja paikallisen päätepisteen käynnistämiseen:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Osoita Microsoft Agent Framework paikalliseen malliisi:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Huomautus:** Foundry Local tarjoaa OpenAI-yhteensopivan **Chat Completions** -päätepisteen. Käytä sitä paikalliseen kehitykseen ja offline-tilanteissa. Jos haluat käyttää kaikkia **Responses API** -ominaisuuksia (tilalliset keskustelut jne.), käytä Azure OpenAI -palvelua tai Microsoft Foundry -projektia.

## Oppitunnin 8 lisäasetukset (Bing-pohjustustyönkulku)

Oppitunnin 8 ehdollisessa työnkulkuesimerkissä käytetään **Grounding with Bing Search** -toimintoa. Se edellyttää erillistä maksullista Bing-resurssia, joka on yhdistetty Foundry-projektiisi, sekä työkalua tukevan mallin käyttöönottoa. Pyydä projektin järjestelmänvalvojaa määrittämään resurssi ja yhdistämään se; muistikirjojen päivittäiseen käyttöön riittää lupa käyttää olemassa olevaa projektin yhteyttä. Katso ajantasaiset määritysohjeet kohdasta [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Aseta tämä muuttuja tiedostossa `.env`, jos aiot suorittaa esimerkin:

| Muuttuja | Mistä löydät sen |
|----------|-----------------|
| `BING_CONNECTION_ID` | Avaa Foundry-projektissasi **Connections**, valitse Bing Search -yhteys ja kopioi sen koko projektin yhteystunnus. Katso [Bing Searchin määritysopas](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Vianmääritys

### ”Todennus vuokraajaa vastaan epäonnistui” tai AADSTS-virheet

Tarkista projektin hakemisto ja suorita sitten `az login --tenant "<tenant-id>"` ja valitse sen tilaus uudelleen. Jos asetat muuttujan `AZURE_TENANT_ID`, sen arvon on vastattava tätä. Suorita kaikki vuorovaikutteiset MFA- tai suostumuskehotteet loppuun. Jos virhe jatkuu, selvitä sen syy täsmällisen AADSTS-koodin perusteella; uuden hakemiston luominen ei anna käyttöoikeutta olemassa olevaan projektiin.

### 401- tai 403 PermissionDenied

**401** tarkoittaa yleensä, ettei palvelu hyväksynyt tunnusta: tarkista kirjautuminen, vuokraaja, projektin päätepiste ja tunnuksen kohde kohdasta [Tarkista määritykset](#verify-your-setup). Onnistuneen tunnuksen hankkimisen jälkeen saatu **403** tarkoittaa yleensä, ettei kirjautuneella pääkäyttäjällä ole kyseisessä projektissa **Foundry User** -roolia. Tarkista ennen uutta yritystä voimassa oleva määritys, laajuus ja määrityksen voimaantuloon kuluva aika. Azure OpenAI -mallin suora kutsu onnistuneesti ei todista, että sinulla on käyttöoikeus Foundry Agent Serviceen.

### Pääte toimii, mutta muistikirja ei

Valitse VS Codessa **Select Kernel** ja valitse Python-ympäristö, johon asensit muuttujan `requirements.txt`. Tarkista muistikirjasta `import sys; print(sys.executable)`, jos olet epävarma. Paikallisella päätteellä, etäytimellä ja Codespacella voi kullakin olla eri CLI-istunto. Kirjaudu sisään ytimen suoritusympäristössä, tarkista, etteivät vanhentuneet komentotulkin muuttujat ohita muuttujaa `.env`, käynnistä ydin uudelleen ja suorita muistikirja uudelleen ensimmäisestä solusta alkaen. VS Coden Azure-tili voi olla eri kuin muuttuja `az account show`; nämä muistikirjat käyttävät tarkoituksella jälkimmäistä.

Jos toisessa esimerkissä käytetään muuttujaa `DefaultAzureCredential`, [sen tunnistetietojen ketju](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) voi valita ympäristössä määritetyn palvelun pään, hallitun identiteetin tai välimuistiin tallennetun VS Code -identiteetin CLI:n sijaan. Tarkista, millä identiteetillä on projektin rooli. Paikallisessa CLI-pohjaisessa harjoituksessa käytä muuttujaa `AzureCliCredential` sen sijaan, että antaisit käyttöoikeuksia väärälle identiteetille.

### Kirjautumisikkuna ei toimi Windowsissa tai ei avaudu etäympäristössä

Jos saat Windows Web Account Manager (WAM) -virheen, kokeile selaimella kirjautumista: suorita `az config set core.enable_broker_on_windows=false` ja sitten `az login --tenant "<tenant-id>"`. Palauta WAM asettamalla valinnaksi `true`. Jos käytät Codespacesia, SSH:ta tai muuta selainetonta ympäristöä, suorita `az login --tenant "<tenant-id>" --use-device-code` **etäpäätteessä** ja noudata sen ohjeita. Katso [vuorovaikutteinen Azure CLI -kirjautuminen](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL-varmenteen vahvistusvirheet macOS:ssä

Jos käytät macOS:ää ja saat esimerkiksi seuraavan virheen:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Tämä on tunnettu Python-ongelma macOS:ssä: järjestelmän SSL-varmenteita ei luoteta automaattisesti. Kokeile seuraavia ratkaisuja annetussa järjestyksessä:

**Vaihtoehto 1: Suorita Pythonin varmenteiden asennuskomentosarja (suositus)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Vaihtoehto 2: Asenna ja käytä muuttujaa `truststore`**

```bash
pip install truststore
```

Lisää sitten seuraava muistikirjasi tai komentosarjasi alkuun ennen verkkokutsujen tekemistä:

```python
import truststore
truststore.inject_into_ssl()
```

## Jäikö jokin jumiin?

Jos tämän määrityksen suorittamisessa ilmenee ongelmia, liity <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> -palvelimeemme tai <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">luo ongelmaraportti</a>.

## Seuraava oppitunti

Nyt olet valmis suorittamaan tämän kurssin koodin. Hauskoja hetkiä tekoälyagenttien maailmaan tutustumisen parissa!

[Johdatus tekoälyagentteihin ja agenttien käyttötapauksiin](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->