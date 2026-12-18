# Kurssin käyttöönotto

## Johdanto

Tässä oppitunnissa käsitellään kurssin koodiesimerkkien suorittamista.

## Liity muiden oppijoiden joukkoon ja pyydä apua

Ennen kuin kloonaat repositoriosi, liity [AI Agents For Beginners Discord -kanavalle](https://aka.ms/ai-agents/discord) saadaksesi apua käyttöönottoon, esittääksesi kurssia koskevia kysymyksiä tai ollaksesi yhteydessä muihin oppijoihin.

## Kloonaa tai haarauta tämä repositorio

Aloita kloonaamalla tai haarauttamalla GitHub-repositorio. Näin saat kurssimateriaalista oman version, jossa voit suorittaa, testata ja muokata koodia!

Tämä onnistuu napsauttamalla linkkiä <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">haarauta repositorio</a>

Sinulla pitäisi nyt olla oma haarautettu versio tästä kurssista seuraavassa linkissä:

![Haarautettu repositorio](../../../translated_images/fi/forked-repo.33f27ca1901baa6a.webp)

### Pintakloonaus (suositellaan työpajaa varten / Codespaces)

  >Koko repositorio voi olla suuri (~3 Gt) kun lataat koko historian ja kaikki tiedostot. Jos osallistut vain työpajaan tai tarvitset vain muutaman oppituntikansion, pintakloonaus (tai osittainen kloonaus) lataa huomattavasti vähemmän.

#### Nopea pintakloonaus — minimaalinen historia, kaikki tiedostot

Korvaa `<your-username>` alla olevissa komennoissa haarautetun repositoriosi URL-osoitteella (tai halutessasi alkuperäisen repositorion URL-osoitteella).

Jos haluat kloonata vain uusimman commit-historian (pieni lataus):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Tietyn haaran kloonaaminen:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Osittainen (harva) kloonaus — minimaaliset blobit ja vain valitut kansiot

Tässä käytetään osittaista kloonausta ja sparse-checkout-toimintoa (vaatii Git 2.25:n tai uudemman; suosituksena on nykyaikainen Git, joka tukee osittaista kloonausta):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Siirry repositoriokansioon:

```bash
cd ai-agents-for-beginners
```

Määritä sitten, mitkä kansiot haluat (alla oleva esimerkki näyttää kaksi kansiota):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Kun olet kloonannut ja varmistanut tiedostot, jos tarvitset vain tiedostot ja haluat vapauttaa levytilaa (ei Git-historiaa), poista repositorion metatiedot (💀peruuttamatonta — menetät kaikki Git-toiminnot):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespacesin käyttäminen (suositellaan suurten paikallisten latausten välttämiseksi)

- Luo tälle repositoriolle uusi Codespace käyttämällä [GitHub-käyttöliittymää](https://github.com/codespaces).  

- Suorita juuri luodun Codespacen terminaalissa jokin yllä olevista pintakloonaus- tai/harvan kloonauksen komennoista, jotta saat Codespacen työtilaan vain tarvitsemasi oppituntikansiot.
- Valinnainen: kun olet kloonannut Codespacesissa, poista .git vapauttaaksesi lisää tilaa (katso poistokomennot yllä).
- Huomaa: jos haluat avata repositorion suoraan Codespacesissa (ilman ylimääräistä kloonausta), huomaa, että Codespaces luo kehityssäiliöympäristön ja saattaa silti ottaa käyttöön enemmän kuin tarvitset.

#### Vinkkejä

- Vaihda kloonaus-URL aina omaan haarautukseesi, jos haluat muokata ja/tehdä commitin.
- Jos tarvitset myöhemmin lisää historiaa tai tiedostoja, voit noutaa niitä tai muuttaa sparse-checkout-asetuksia lisätäksesi mukaan muita kansioita.

## Koodin suorittaminen

Tämä kurssi sisältää Jupyter-muistikirjoja, joita suorittamalla pääset käytännössä rakentamaan tekoälyagentteja.

Foundry-muistikirjat käyttävät **Microsoft Agent Frameworkia (MAF)**. `FoundryChatClient` lähettää pyyntöjä **Foundry-projektisi Responses API:lle**. Agentti ja sen Python-työkalut suoritetaan ytimessä; kutsuminen `as_agent()` ei julkaise isännöityä agenttia.

Alla olevat ohjeet koskevat `*-python-agent-framework.ipynb` muistikirjoja. Muilla Python-esimerkeillä, kuten erillisillä Azure OpenAI- ja paikallisen mallin muistikirjoilla, on omat edellytyksensä.

## Vaatimukset

- Python 3.12+
  - **HUOMAUTUS**: Jos Python3.12 ei ole asennettuna, asenna se. Luo sitten virtuaaliympäristösi python3.12:lla, jotta requirements.txt-tiedostosta asennetaan oikeat versiot.
  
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

- .NET 10+: Jos käytät .NET-koodiesimerkkejä, varmista, että asennat [.NET 10 SDK:n](https://dotnet.microsoft.com/download/dotnet/10.0) tai uudemman version. Tarkista sitten asennetun .NET SDK:n versio:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — tarvitaan tunnistautumiseen. Asenna osoitteesta [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-tilaus** — tarvitaan Microsoft Foundryn ja Microsoft Foundry Agent Servicen käyttämiseen.
- **Microsoft Foundry -projekti** — projekti, johon on otettu käyttöön malli (esim. `gpt-5-mini`). Katso [vaihe 1](#step-1-create-a-microsoft-foundry-project) alta.

Olemme sisällyttäneet tämän `requirements.txt` tiedoston tämän repositorion juureen. Se sisältää kaikki koodiesimerkkien suorittamiseen tarvittavat Python-paketit.

Voit asentaa ne suorittamalla seuraavan komennon repositorion juuressa olevassa terminaalissa:

```bash
pip install -r requirements.txt
```

Suosittelemme luomaan Pythonin virtuaaliympäristön ristiriitojen ja ongelmien välttämiseksi.

## VS Coden käyttöönotto

Varmista, että käytät VS Codessa oikeaa Python-versiota.

![kuva](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundryn ja Microsoft Foundry Agent Servicen käyttöönotto

### Vaihe 1: Luo Microsoft Foundry -projekti

Muistikirjojen suorittamiseen tarvitaan Microsoft Foundry - **projekti** , johon on otettu käyttöön malli. Jos sinulla on jo pääsy sellaiseen, siirry vaiheeseen 2. Muussa tapauksessa luo projekti nykyisessä Microsoft Foundry -ympäristössä; hubia ei tarvita.

1. Siirry osoitteeseen [ai.azure.com](https://ai.azure.com) ja kirjaudu sisään Azure-tililläsi.
2. Valitse **Luo projekti** ja luo projekti seuraamalla ohjeita.
3. Siirry projektissa kohtaan **Rakenna** → **Mallit**, valitse tuettu malli ja ota se käyttöön.

### Vaihe 2: Hae projektisi päätepiste ja mallin käyttöönoton nimi

Microsoft Foundry -portaalin projektistasi:

- **Projektin päätepiste** — siirry **Yleiskatsaus** -sivulle ja kopioi päätepisteen URL-osoite.

![Projektin yhteysmerkkijono](../../../translated_images/fi/project-endpoint.8cf04c9975bbfbf1.webp)

- **Mallin käyttöönoton nimi** — siirry kohtaan **Rakenna** → **Mallit**, valitse käyttöönotettu mallisi ja merkitse sen käyttöönoton nimi muistiin.

### Vaihe 3: Kirjaudu Azureen komennolla `az login`

Suorita `az login` päätteessä **koneella tai Codespacessa, jossa Jupyter-ydin suoritetaan**. Valitse tilaus, joka sisältää vaiheen 1 projektin.

#### Henkilökohtaiset Microsoft-tilit

Henkilökohtaisella Microsoft-tilillä (kuten `@hotmail.com` tai `@outlook.com`) voi käyttää näitä muistikirjoja, jos siihen liittyy Azure-tilaus, jonka käyttö on maksutonta tai käytön mukaan laskutettavaa. Sinun ei **tarvitse** käyttää työ- tai koulutiliä eikä luoda uutta vuokraajaa. Tilauksesi on jo liitetty Microsoft Entra -vuokraajaan, jota kutsutaan usein nimellä **Oletushakemisto**. Käytettävissä olevan mallin käyttöönoton ja kiintiön on silti oltava olemassa; mallikutsut voivat aiheuttaa kuluja.

Vaihda Azure-portaalissa tilaustasi sisältävään hakemistoon ja kopioi **Microsoft Entra ID → Yleiskatsaus → Vuokraajan tunnus**. Jos CLI:ssä on jo valittuna oikea tilaus, `az account show --query tenantId -o tsv` antaa saman tunnuksen. Korvaa alla olevat paikkamerkit (kulmasulkeet mukaan lukien):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Miksi `az login`?** Nämä muistikirjat käyttävät `AzureCliCredential` eli ne käyttävät valitsemaasi CLI-identiteettiä eivätkä editoriin välimuistiin tallennettua toista tiliä. Mallin API-avainta ei tarvita. Tavallisesti sinun ei **tarvitse** välittää `--scope`: SDK pyytää palvelua varten tunnuksen. Jos CLI pyytää nimenomaisesti kirjautumaan uudelleen Foundry-kohdeyleisöä varten, käytä `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Säilytä `https://` etuliite.

#### Anna oppijalle käyttöoikeus projektiin

Jos haluat suorittaa nämä muistikirjat olemassa olevaa käyttöönottoa vasten, käytä roolia **Foundry User** (aiemmalta nimeltään **Azure AI User**) roolissa **Foundry-projektiin**, tai vastaavia ylätason resurssilta perittyjä tietotason käyttöoikeuksia. Tämä rooli mahdollistaa projektin päättelyn ja agenttien rakentamisen. Azure-resurssin tarkastelu- tai hallintaoikeus ei yksinään anna tietotason käyttöoikeutta. Projektin luominen ja mallin käyttöönotto vaiheessa 1 ovat erillisiä hallinnollisia tehtäviä.

Projektin **Käyttöoikeuksien hallinta (IAM)**, -osiossa tarkista oppijan käyttöoikeudet ennen roolin lisäämistä. Pyydä tarvittaessa henkilöä, jolla on kyseisessä laajuudessa roolien määritysoikeus (esimerkiksi **Omistajaa** kyseisessä laajuudessa) suorittamaan seuraava komento. Käytä oppijan **käyttäjäobjektin tunnusta projektin vuokraajassa**, älä sähköpostiosoitetta, vuokraajan tunnusta tai tilauksen tunnusta. Oppija voi hakea sen sisäänkirjautumisen jälkeen komennolla `az ad signed-in-user show --query id -o tsv`. Kopioi projektin täydellinen Azure- **resurssitunnus** (, joka päättyy merkkijonoon `/accounts/<account>/projects/<project>`) portaalin ominaisuuksissa; se **ei** ole HTTPS-päätepiste.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Tämä on vakaa roolitunnus, jota suositellaan ohjeessa [Microsoft Learn: roolipohjainen käyttöoikeuksien hallinta Foundryssa](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Uuden määrityksen voimaantulo voi kestää muutaman minuutin.

### Vaihe 4: Luo `.env` tiedostosi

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
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portaali → **Rakenna** → **Mallit** → käyttöönotetun mallisi käyttöönoton nimi |
| `AZURE_TENANT_ID` (valinnainen) | Aseta vaiheessa 3 saatuun vuokraajan tunnukseen, jotta tunnuspyynnöt kohdistetaan projektin hakemistoon. Jätä määrittämättä, jos haluat käyttää aktiivista CLI-hakemistoa. |

Useimpien oppituntien käyttöönotto on nyt valmis! Muistikirjat todentautuvat automaattisesti `az login` istunnon kautta.

### Vaihe 5: Asenna Python-riippuvuudet

```bash
pip install -r requirements.txt
```

Suorita tämä aiemmin luomassasi virtuaaliympäristössä ja valitse sitten kyseinen ympäristö muistikirjan Jupyter-ytimeksi.

### Varmista käyttöönotto

- [ ] Suorita `az account show` ytimen ympäristössä. Tarkista `tenantId` ja tilaus `id` Azure-portaalissa näkyvän Foundry-projektin hakemistoa ja tilausta vasten.
- [ ] Suorita `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Aikaleima tarkoittaa, että Entra myönsi Foundry-tunnuksen; kysely välttää itse tunnuksen tulostamisen. Tämä ei **testaa** projektin käyttöoikeuksia.
- [ ] Avaa kyseisen tilauksen Foundry-resurssi ja projekti. Vertaa sen **Yleiskatsaus → Projektin päätepiste** arvoa muuttujaan `AZURE_AI_PROJECT_ENDPOINT` tiedostossasi `.env`, mukaan lukien tilin isäntänimi ja `/api/projects/<project-name>`. Tarkista käyttöönoton nimi samasta projektista. Pelkkä URL-osoite ei yksilöi tilausta tai vuokraajaa.
- [ ] Kun olet tehnyt `az login`, `az account set` tai `.env` muokkauksen, käynnistä Jupyter-ydin uudelleen ja suorita sitten muistikirja ensimmäisestä solusta alkaen. Esitarkistukset varmistavat määritykset ja tunnuksen saamisen; ensimmäinen agentin suoritus tarkistaa palvelun käyttöoikeuden. Älä jaa tunnuksia tai muokkaamattomia tilitulosteita apua pyytäessäsi.

## Valinnainen käyttöönotto: Foundry IQ (Azure AI Search; oppitunnit 5 ja 16)

Oppitunneilla 5 ja 16 käytetään oletusarvoisesti **muistissa olevaa tietämyskanta** . Oppitunti 5 ei ota koskaan yhteyttä Search-palveluun. Oppitunti 16 käyttää olemassa olevaa indeksiä vain, kun **molemmat** `AZURE_SEARCH_SERVICE_ENDPOINT` ja `AZURE_SEARCH_API_KEY` on määritetty. Se tekee indeksiin vain kyselyjä, joten käytä **kyselyavainta**, älä järjestelmänvalvojan avainta. Katso [oppitunnin 16 edellytykset](../16-deploying-scalable-agents/README.md#prerequisites) indeksin kenttien osalta.

Alla olevat RBAC-vaiheet koskevat erillistä indeksin luontiohjetta ja omaa koodiasi. Ohita ne oppituntien muistikirjoissa; ne eivät ota käyttöön avaimetonta Search-toimintoa oppitunnilla 16.

1. **Ota roolipohjainen käyttöoikeuksien hallinta käyttöön** Search-palvelussasi:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Määritä itsellesi tarvittavat roolit** (luomista/indeksien lataamista ja kyselyjen tekemistä varten):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Lisää päätepiste** tiedostoosi `.env` :

| Muuttuja | Mistä se löytyy |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-portaali → **Azure AI Search** resurssisi → **Yleiskatsaus** → URL-osoite |
| `AZURE_SEARCH_API_KEY` | Valinnaista oppitunnin 16 integrointia varten: Azure-portaali → Search-palvelusi → **Asetukset** → **Avaimet** → **Hallitse kyselyavaimia** |

> **Miksi käyttää avaimetonta todennusta?** Järjestelmänvalvojan avaimet antavat täydet kirjoitusoikeudet Search-palveluusi ja voivat vuotaa `.env` tiedostojen kautta. RBAC:n avulla käytetään sen sijaan `az login` identiteettiäsi — samaa avaimetonta Entra ID -mallia, jota kurssin muistikirjat käyttävät (käyttäen `AzureCliCredential` / `DefaultAzureCredential`). Katso [Yhdistä Azure AI Searchiin rooleja käyttämällä](https://learn.microsoft.com/azure/search/search-security-rbac).

Katso [Azure AI Searchin käyttöönotto-oppaasta](./AzureSearch.md) Python- ja .NET-esimerkit indeksien täydellistä luontia varten.

## Muistikirjojen lisäkäyttöönotto Azure OpenAI -suorakutsuja varten

Oppitunnin 2 Azure OpenAI -versio ja oppitunnin 6 järjestelmäviestimuistikirja kutsuvat **Azure OpenAIta** suoraan Foundry-projektin sijaan. Aseta seuraavat muuttujat vain niitä käyttäville esimerkeille; niitä ei tarvita `*-python-agent-framework.ipynb`.

| Muuttuja | Mistä sen löytää |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-portaali → **Azure OpenAI** -resurssi → **Avaimet ja päätepiste** → Päätepiste (esim. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Käyttöönotetun mallin nimi (esim. `gpt-5-mini`) joka tukee Responses APIa |
| `AZURE_OPENAI_API_KEY` | Valinnainen — vain jos käytät avainpohjaista todennusta `az login` / Entra ID:n |

> Responses API käyttää vakaata `/openai/v1/` päätepistettä, joten `api-version` ei tarvita. Kirjaudu sisään käyttämällä `az login` avaimetonta Entra ID -todennusta.

## Vaihtoehtoinen palveluntarjoaja: MiniMax (OpenAI-yhteensopiva)

[MiniMax](https://platform.minimaxi.com/) tarjoaa suuren konteksti-ikkunan malleja (jopa 204 000 tokeniin asti) OpenAI-yhteensopivan API:n kautta. Koska Microsoft Agent Frameworkin `OpenAIChatClient` toimii minkä tahansa OpenAI-yhteensopivan päätepisteen kanssa, MiniMaxia voi käyttää suoraan vaihtoehtona oppitunneilla, joilla käytetään `OpenAIChatClient`.

Lisää nämä muuttujat tiedostoosi `.env` :

| Muuttuja | Mistä sen löytää |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax-alusta](https://platform.minimaxi.com/) → API-avaimet |
| `MINIMAX_BASE_URL` | Käytä `https://api.minimax.io/v1` (oletusarvoa) |
| `MINIMAX_MODEL_ID` | Käytettävän mallin nimi (esim. `MiniMax-M3`) |

**Esimerkkimalleja**: `MiniMax-M3` (suositeltu), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (nopeampia vastauksia). Mallien nimet ja saatavuus voivat muuttua ajan myötä, ja tietyn mallin käyttöoikeus voi riippua tilistäsi.

Koodiesimerkit, joissa käytetään `OpenAIChatClient` (esim. oppitunnin 14 hotellivaraustyönkulku) tunnistavat MiniMax-määrityksesi automaattisesti ja käyttävät sitä, kun `MINIMAX_API_KEY` on asetettu.

## Vaihtoehtoinen palveluntarjoaja: Novita AI (OpenAI-yhteensopiva)

[Novita AI](https://novita.ai/llm-api) tarjoaa OpenAI-yhteensopivan API:n avoimen lähdekoodin ja huipputason kielimalleille (DeepSeek, Llama, Qwen ja muita). Koska Microsoft Agent Frameworkin `OpenAIChatClient` toimii minkä tahansa OpenAI-yhteensopivan päätepisteen kanssa, Novita AI:ta voi käyttää suoraan Azure OpenAI:n tai OpenAI:n vaihtoehtona.

Lisää nämä muuttujat tiedostoosi `.env` :

| Muuttuja | Mistä sen löytää |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI -hallintapaneeli](https://novita.ai/settings/key-management) → API-avaimet |
| `NOVITA_BASE_URL` | Käytä `https://api.novita.ai/openai/v1` (oletusarvoa) |
| `NOVITA_MODEL_ID` | Käytettävän mallin nimi (esim. `moonshotai/kimi-k3`) |

**Esimerkkimalleja**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI tarjoaa myös monia muita avoimen lähdekoodin malliperheitä (Llama, Qwen, GLM ja muita) — katso [Novita AI:n mallikirjastosta](https://novita.ai/llm-api) ajantasainen luettelo saatavilla olevista malleista ja niiden tunnuksista.

Nykyiset esimerkit eivät käytä automaattisesti `NOVITA_*` muuttujia. Jos haluat käyttää Novita AI:ta, välitä nämä arvot eksplisiittisesti luodessasi `OpenAIChatClient` käynnissä olevan esimerkin yhteydessä.

## Vaihtoehtoinen palveluntarjoaja: Foundry Local (Suorita malleja laitteellasi)

[Foundry Local](https://foundrylocal.ai) on kevyt suoritusympäristö, joka lataa, hallinnoi ja tarjoaa kielimalleja **kokonaan omalla tietokoneellasi** OpenAI-yhteensopivan API:n kautta — pilvipalvelua ei tarvita.

Koska Microsoft Agent Frameworkin `OpenAIChatClient` toimii minkä tahansa OpenAI-yhteensopivan päätepisteen kanssa, Foundry Local on paikallinen suora vaihtoehto Azure OpenAI:lle.

**1. Asenna Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Lataa malli ja suorita se** (tämä käynnistää myös paikallisen palvelun):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Asenna Python SDK** jota käytetään mallin lataamiseen ja paikallisen päätepisteen käynnistämiseen:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Määritä Microsoft Agent Framework käyttämään paikallista malliasi:**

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

> **Huomautus:** Foundry Local tarjoaa OpenAI-yhteensopivan **Chat Completions** -päätepisteen. Käytä sitä paikalliseen kehitykseen ja offline-tilanteisiin. Jos haluat käyttää kaikkia **Responses API:n** ominaisuuksia (kuten tilallisia keskusteluja), käytä Azure OpenAIta tai Microsoft Foundry -projektia.

## Oppitunnin 8 lisäasetukset (Bing-tietojenhaku-työnkulku)

Oppitunnin 8 ehdollisessa työnkulkuesimerkissä käytetään **Bing-haun tietojenhakua**. Se edellyttää erillistä maksullista Bing-resurssia, joka on yhdistetty Foundry-projektiisi, sekä työkalua tukevaa mallin käyttöönottoa. Pyydä projektin järjestelmänvalvojaa ottamaan resurssi käyttöön ja yhdistämään se; muistikirjoja päivittäin käyttävät tarvitsevat vain oikeuden käyttää olemassa olevaa projektin yhteyttä. Katso ohjeet kohdasta [Bing-hakutyökaluja käyttävät tietojenhakuagentit](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) ajantasaiset määritysohjeet.

Aseta tämä muuttuja tiedostossa `.env` jos aiot suorittaa esimerkin:

| Muuttuja | Mistä sen löytää |
|----------|-----------------|
| `BING_CONNECTION_ID` | Avaa Foundry-projektissasi **Yhteydet**, valitse Bing Search -yhteys ja kopioi sen koko projektin yhteystunnus. Katso [Bing Searchin määritysoppaasta](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Vianmääritys

### ”Todennus vuokraajaa vasten epäonnistui” tai AADSTS-virheet

Tarkista projektin hakemisto ja suorita sitten `az login --tenant "<tenant-id>"` ja valitse sen tilaus uudelleen. Jos asetat `AZURE_TENANT_ID`, sen on vastattava. Suorita mahdolliset vuorovaikutteiset MFA- tai suostumuskehotteet. Jos virhe jatkuu, selvitä syy käyttämällä täsmällistä AADSTS-koodia; uuden hakemiston luominen ei anna käyttöoikeutta olemassa olevaan projektiin.

### 401- tai 403-käyttöoikeusvirhe

401 **401** tarkoittaa yleensä, ettei palvelu hyväksynyt tunnusta: tarkista kirjautuminen, vuokraaja, projektin päätepiste ja tunnuksen yleisö kohdassa [Tarkista määrityksesi](#verify-your-setup). **403** 403 **Foundry User -roolia** kyseisessä projektissa. Tarkista tehokas roolimäärittely, laajuus ja määrityksen voimaantuloon kuluva aika ennen uutta yritystä. Onnistunut suora Azure OpenAI -mallikutsu ei todista, että sinulla on pääsy Foundry Agent Serviceen.

### Pääte toimii, mutta muistikirja ei

Käytä VS Codessa toimintoa **Valitse ydin** valitaksesi Python-ympäristön, johon asensit `requirements.txt`. Jos et ole varma, tarkista `import sys; print(sys.executable)` muistikirjasta. Paikallisessa päätteessä, etäytimessä ja Codespacessa voi kussakin olla eri CLI-istunto. Kirjaudu sisään ytimen suoritusympäristössä, tarkista, etteivät vanhentuneet komentotulkin muuttujat ohita arvoa `.env`, käynnistä ydin uudelleen ja suorita solut uudelleen ensimmäisestä alkaen. VS Coden Azure-tili voi olla eri kuin `az account show`; nämä muistikirjat käyttävät tarkoituksella jälkimmäistä.

Jos toisessa esimerkissä käytetään `DefaultAzureCredential`, [sen tunnistetietojen ketju](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) voi valita CLI:tä ennen ympäristössä määritettyä palvelupääkäyttäjää, hallittua identiteettiä tai välimuistissa olevaa VS Code -identiteettiä. Tarkista, millä identiteetillä on projektin rooli. Paikallista CLI-pohjaista harjoitusta varten käytä `AzureCliCredential` sen sijaan, että antaisit käyttöoikeuksia väärälle identiteetille.

### Kirjautumisikkuna ei toimi Windowsissa tai sitä ei voi avata etänä

Jos Windows Web Account Managerin (WAM) kanssa ilmenee virhe, kokeile selaimella kirjautumista: suorita `az config set core.enable_broker_on_windows=false`ja sitten `az login --tenant "<tenant-id>"`. Palauta asetus arvoon `true` WAM:n ottamiseksi uudelleen käyttöön. Codespacesissa, SSH:ssa tai muussa ympäristössä, jossa ei ole selainta, suorita `az login --tenant "<tenant-id>" --use-device-code` **etäpäätteessä** ja noudata sen ohjeita. Katso [Azure CLI:n vuorovaikutteinen kirjautuminen](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL-varmenteen vahvistusvirheet macOS:ssä

Jos käytät macOS:ää ja saat esimerkiksi seuraavan virheen:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Tämä on tunnettu Python-ongelma macOS:ssä: järjestelmän SSL-varmenteita ei luoteta automaattisesti. Kokeile seuraavia ratkaisuja annetussa järjestyksessä:

**Vaihtoehto 1: Suorita Pythonin Install Certificates -komentosarja (suositeltu)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Vaihtoehto 2: Asenna ja käytä `truststore`**

```bash
pip install truststore
```

Lisää sitten seuraava muistikirjan tai komentosarjan alkuun ennen verkkokutsujen tekemistä:

```python
import truststore
truststore.inject_into_ssl()
```

## Jäikö jokin askarruttamaan?

Jos tämän määrityksen suorittamisessa ilmenee ongelmia, liity <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord -palvelimellemme</a> tai <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ilmoita ongelmasta</a>.

## Seuraava oppitunti

Nyt voit suorittaa tämän kurssin koodin. Mukavia oppimishetkiä tekoälyagenttien maailmassa! 

[Johdanto tekoälyagentteihin ja agenttien käyttötapauksiin](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->