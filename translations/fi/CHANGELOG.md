# Muutosloki

Kaikki **AI Agents for Beginners** -kurssin merkittävät muutokset dokumentoidaan tähän tiedostoon.

## [Julkaistu] — 2026-12-07

### Lisätty

- **Ohjeet Azureen kirjautumiseen henkilökohtaisella tilillä** kohdassa [Kurssin määritys](./00-course-setup/README.md), mukaan lukien vuokraajan valinta, valinnainen vuokraajan kiinnittäminen, Foundry-projektin käyttö, määrityksen tarkistus ja todennuksen vianmääritys.
- **Suoritettavat Foundry-kehotusagentin ja Copilot-harnessin esimerkit** oppitunnilla 02 sekä ohjeet, joissa verrataan kehoteagentteja, isännöityjä agentteja ja muita Microsoft-agenttityyppejä.
- **Valinnaiset etä-A2A-riippuvuudet** kohdassa [Oppitunti 11](./11-agentic-protocols/README.md), erotettu kurssin oletusasennuksesta, koska sen työnkulkumuistikirja havainnollistaa prosessin sisäistä yhteistyötä.
- **Oppitunnin 08 samanaikainen matkustusesimerkki korjattu** niin, että suunnittelija toimii itsenäisesti, jokainen suoratoistettu vastaus merkitään suorittajan tunnuksella ja opas vastaa muistikirjan haarautumisgraafia sekä selittää, milloin peräkkäistä riippuvuutta kannattaa käyttää.

### Muutettu

- **Kurssin yleiskuvausta ja opiskelun ohjeita päivitetty** päätason README-tiedostossa ja [Opinto-oppaassa](./STUDY_GUIDE.md), selventäen Foundry-, suora Azure OpenAI- ja paikallisten palveluntarjoajien polkuja sekä linkittäen oppituntien ennakkoedellytyksiin.
- **Foundryta käyttävien Python Agent Framework -muistikirjojen todennus yhdenmukaistettu** käyttämään Azure CLI -tunnistetietoja ja valinnaista vuokraajan kohdistusta sekä toimivia esitarkistuksia. Mukana ei ole aktiivisia Azure-asetuksia tai tunnistetietoja.
- **SDK-riippuvuuksien oletusversiot päivitetty** ja valinnainen A2A-sovitin sekä SDK dokumentoitu erikseen tiedostossa `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Oppitunnin 11 MCP-palvelin siirretty MCP SDK 2.x `MCPServer` -rajapintaan**, sen suora asiakas päivitetty käyttämään `streamable_http_client`-versiota ja Chainlit-esittelyn MCP 1.x -riippuvuudet eristetty. Protokollanäyte havainnollistaa edistymistä ja tietojen pyytämistä ilman vanhentuneita palvelimen käynnistämiä näytteenotto- tai lokitusilmoituksia.
- **Savutestin valtuutusohjeet korjattu** käyttämään työkuorman identiteetille Foundry Agent Consumer -roolia kehittäjän Foundry User -roolin sijaan.

### Vahvistus ja rajoitukset

- Nykyiset juuritason ja eristetyt Chainlit-riippuvuusjoukot ratkesivat onnistuneesti komennolla `pip install --dry-run`; julkaistujen pakettihakemistojen mukaan kiinnitetyt Agent Framework-, Azure- ja MCP-versiot ovat ajan tasalla.
- Kuusi MCP-tapahtumavaraston testiä läpäistiin. MCP SDK 2.3.0:lla suoritetussa silmukkaliitäntäintegraatiossa työkalut listattiin, tietojen pyytäminen hyväksyttiin, kaikki kolme palvelintyökalua suoritettiin ja edistymisen takaisinkutsut vastaanotettiin; samanaikainen matkustusgraafi läpäisi testin myös Agent Framework Core 1.26.0:lla paikallisia testausagentteja käyttäen.
- Aiempi aktiivinen vahvistus kattoi kymmenen keskeistä Python Agent Framework -muistikirjaa sekä oppitunnin 02 kehoteagentin ja harness-esimerkit; viisi kohdennettua todennustestiä läpäistiin. Se tehtiin ennen nykyistä riippuvuuksien päivitystä, eikä se vahvista, että kaikki muistikirjat toimivat nykyisillä versioilla.
- Valinnainen A2A-pakettipari läpäisi riippuvuustarkistukset ja paikallisen asiakkaan luonnin. Etä-A2A-yhteentoimivuutta ei testattu.
- Kirjautumista henkilökohtaisella tilillä, isännöityä Foundry-suoritusta, Azurea käyttäviä muistikirjojen ajoja, oppitunnin 08 Bing-yhteystyönkulkua ja isännöidyn agentin käyttöönottoa ei testattu aktiivisesti; oppitunnin 08 työnkulkua kokeiltiin paikallisilla testausagenteilla.
- Aktiivisia projektiasetuksia tai tunnistetietoja ei lisätty, eikä käännöstiedostoja muutettu.

## [Julkaistu] — 2026-12-02

### Lisätty

- **Microsoft-agenttityyppien yleiskuvaus** kohdassa [Oppitunti 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): vertailutaulukot Microsoft 365 Copilotin deklaratiivisista agenteista ja mukautetun moottorin agenteista sekä Microsoft Foundryn kehoteagenteista, äänipohjaisista kehoteagenteista ja isännöidyistä agenteista; Microsoft Copilot harnessin (esiversio) ajoaikainen ohjeistus; valintaopas ja kolme osaamisen tarkistuskysymystä.
- **Ristiviittaukset** kohdista [Oppitunti 01](./01-intro-to-ai-agents/README.md), [Oppitunti 14](./14-microsoft-agent-framework/README.md) ja [Oppitunti 16](./16-deploying-scalable-agents/README.md) sekä linkit kontekstin suunnitteluun ja muistiin oppitunneilla 12 ja 13.

### Muutettu

- **Oppitunnin 02 palveluohjeistus** käyttää nyt Microsoft Foundry Agent Service -palvelua (aiemmin Azure AI Agent Service), poistaa yleisen julkisen esiversion maininnan, erottaa kurssin V2-pinon vanhoista thread/run SDK -esimerkeistä ja linkittää ajantasaiseen dokumentaatioon.
- **Oppitunnin 16 isännöintiohjeistus** erottaa nyt isännöidyssä agentissa itse hallitun orkestroinnin Foundryn hallitsemasta orkestroinnista kehoteagentissa. Microsoft Copilot harnessin esiversiota ei suositella tuotantotyökuormille.
- **Ajantasaisiin lähteisiin perustuvat korjaukset** sisältävät Work IQ Dev Toolsin suositeltuna pro-code-polkuvaihtoehtona tuetuille Microsoft 365:n deklaratiivisten agenttien tilanteille sekä Copilot Studion mahdollisuuden luoda harnessilla toimiva agentti vakiomuotoisen harness-agentin pohjalta.

### Huomautukset ja tunnetut rajoitukset

- Foundryn deklaratiiviset työnkulut (esiversio) poistettiin käytöstä **1. joulukuuta 2026**; yleiskuvaus ohjaa Microsoft Agent Frameworkin koodipohjaiseen orkestrointiin ja siirto-ohjeisiin.
- Lähteet tarkistettu **2. joulukuuta 2026**. Koodiesimerkkejä, muistikirjoja, riippuvuuksia ja CI:tä ei muutettu. Käännökset ja käännetyt kuvat jätetään Co-op Translatorin tehtäväksi yhdistämisen jälkeen.

## [Julkaistu] — 2026-07-14

Tässä julkaisussa kurssi siirtyy pois kahdesta äskettäin vanhentuneeksi merkitystä mallista, jäljellä olevat oppituntien muistikirjat siirretään Microsoft Agent Frameworkin vakaaseen rajapintaan ja Python-muistikirjat vahvistetaan aktiivista Microsoft Foundry -käyttöönottoa vasten.

### Muutettu

- **Siirrytty pois vanhentuneista malleista (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Sekä `gpt-4.1` että `gpt-4.1-mini` ovat nyt vanhentuneita (julkaistu käytöstäpoistopäivä **14. lokakuuta 2026**). Kaikki kurssiviittaukset (dokumentaatio, `.env.example`, Python/.NET-muistikirjat ja esimerkit) on korvattu mallilla `gpt-5-mini`, jota ei ole merkitty vanhentuneeksi. Oppitunnin 16 mallin reititysesimerkissä säilytetään pienen ja suuren mallin vertailu käyttämällä malleja `gpt-5-nano` (pieni) ja `gpt-5-mini` (suuri). Kolmannen osapuolen toimittajan tiedostot ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historiallinen GitHub Models -teksti ja `azure-openai-to-responses`-taidon ominaisuuksia koskevat huomautukset jätettiin tarkoituksella ennalleen.
- **Oppitunnin 14 luovutusmuistikirja siirretty vakaaseen rajapintaan.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) käyttää nyt `agent_framework.orchestrations.HandoffBuilder`-toimintoa yhdessä `.with_start_agent(...)`-, `HandoffAgentUserRequest.create_response(...)`- ja `event.type`-pohjaisen suoratoiston kanssa sekä käyttää `FoundryChatClient`-toimintoa (korvaa poistetut, versiota 1.0 edeltäneet symbolit `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent`).
- **Oppitunnin 14 ihminen silmukassa -muistikirja siirretty vakaaseen rajapintaan.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) keskeyttää nyt suorituksen toimintojen `ctx.request_info(...)` + `@response_handler` avulla (korvaa poistetut toiminnot `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), muodostaa koontiversion komennolla `WorkflowBuilder(start_executor=..., output_executors=[...])`, ohjaa rakenteisen tulosteen komennon `default_options={"response_format": ...}` kautta ja käyttää ohjelmoitua vastausta, jotta muistikirja toimii ilman valvontaa (ei estävää `input()`-kutsua).
- **Ympäristön määritys** ([.env.example](../../.env.example)): mallien käyttöönottonimet vaihdettiin arvoon `gpt-5-mini`; lisättiin `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (oppitunnin 16 reititys) sekä aiemmin puuttunut `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (oppitunnin 15 selaimen käyttö).
- **Riippuvuudet** ([requirements.txt](../../requirements.txt)): versiot `agent-framework`, `agent-framework-foundry` ja `agent-framework-openai` kiinnitettiin versioon `~=1.10.0`, jotta riippuvuusjoukko on yhdenmukainen ja vahvistettu (versio 1.11.0 sisältää kokeellisia rikkovia muutoksia näihin oppitunteihin liittyvissä rajapinnoissa).

### Huomautukset ja tunnetut rajoitukset

- **Vahvistettu aktiivista Microsoft Foundryä vasten.** Python-muistikirjat suoritettiin ilman käyttöliittymää komennolla `nbconvert` Microsoft Foundry -projektia vasten käyttäen mallia `gpt-5-mini` (ja mallia `gpt-5-nano` oppitunnin 16 reitityksessä). Ota omassa projektissasi käyttöön vastaavat mallit, joita ei ole merkitty vanhentuneiksi; muistikirjat lukevat käyttöönoton nimen tiedostosta `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Joihinkin oppitunteihin tarvitaan edelleen lisäresursseja.** Oppitunti 05 tarvitsee Azure AI Searchin; oppitunnin 08 Bing-pohjainen kontekstintarjontatyönkulku (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) tarvitsee Bing-yhteyden ja Microsoft Foundry Agent Service -palvelun isännöityjä työkaluja; oppitunnit 13 (Cognee) ja 17 (Foundry Local) tarvitsevat omat ajoaikaympäristönsä.

## [Julkaistu] — 2026-07-13

Tässä julkaisussa lisätään kaksi uutta oppituntia, jotka täydentävät käyttöönoton kokonaisuuden — agenttien skaalaamisen Microsoft Foundryyn ja supistamisen yhteen työasemaan — sekä savutestiputki, päivitetty kurssinavigointi, uusia oppijan taitoja ja päivitetty brändäys.

### Lisätty

- **Oppitunti 16 — Skaalautuvien agenttien käyttöönotto Microsoft Foundrylla.** Uusi oppitunti [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ja suoritettava muistikirja [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb), jossa rakennetaan tuotantokäyttöön tarkoitettu asiakastukipalvelun agentti (työkalut, RAG, muisti, mallin reititys, vastausten välimuisti, ihmisen hyväksyntä, arviointiportti ja OpenTelemetry-jäljitys). Mukana ovat kehitys-, käyttöönotto- ja ajoaikaympäristön Mermaid-kaaviot, osaamisen tarkistus, tehtävä ja haaste.
- **Oppitunti 17 — Paikallisten tekoälyagenttien luominen Foundry Localilla ja Qwenillä.** Uusi oppitunti [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ja muistikirja [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb), jossa rakennetaan kokonaan laitteella toimiva tekninen avustaja (Qwenin funktiokutsut Foundry Localin kautta, eristetyt tiedostotyökalut, paikallinen RAG Chroma-palvelulla ja valinnainen paikallinen MCP). Mukana ovat vain paikallista käyttöä, paikallista RAGia ja työkalukutsuja kuvaavat kaaviot, osaamisen tarkistus, tehtävä ja haaste.
- **Savutestiputki.** Uusi [AI-savustesti](https://github.com/marketplace/actions/ai-smoke-test)-työnkulku [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) sekä oppituntikohtaiset luettelot kohdassa [tests/](./tests/README.md) oppituntien 01, 04, 05 ja 16 käyttöönotettaville agenteille; mukana on indeksin README-tiedosto, joka yhdistää kunkin luettelon oppituntiin ja isännöidyn agentin nimeen. Oppitunnille 16 lisätään osio "Käyttöönotetun agentin vahvistaminen savutesteillä"; oppitunneille 01/04/05 lisätään valinnainen viittaus savutesteihin.
- **Oppijan taidot.** Uudet Agent Skills -taidot hakemistossa `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (paketoi oppituntien 16 ja 17 ohjeistuksen) ja [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (ohjeet muistikirjaesimerkkien vahvistamiseen aktiivista Microsoft Foundry / Azure OpenAI -määritystä vasten).
- **Muistikirjojen vahvistuksen suorittaja.** Uusi [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), joka suorittaa jokaisen Python-muistikirjan ilman käyttöliittymää komennolla `nbconvert` ja tulostaa HYVÄKSYTTY/HYLÄTTY-matriisin (sekä `results.json`). Tunnistaa automaattisesti repositorion juuren ja Pythonin, jättää oletusarvoisesti pois muut kuin kurssin muistikirjat (`.venv`, `site-packages`, `translations`, taitomallien resurssitiedostot) sekä `.NET`-muistikirjat ja tukee valitsimia `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` ja `-Python`.
- **Kurssinavigointi.** Oppitunneille 11–15 lisättiin linkit edelliseen/seuraavaan oppituntiin (ne puuttuivat aiemmin), jotta koko kurssi etenee molempiin suuntiin 00 → 18.
- **Uudet pikkukuvat.** Oppituntien 16 ja 17 pikkukuvat sekä päivitetty repositorion sosiaalisen median kuva [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (mainostaa nyt kahta uutta oppituntia ja `aka.ms/ai-agents-beginners`-URL-osoitetta).
- **Riippuvuudet** ([requirements.txt](../../requirements.txt)): lisättiin `foundry-local-sdk` ja `chromadb` oppitunnille 17.

### Muutettu

- **Päätason [README.md](./README.md)** -tiedoston oppituntitaulukko: oppitunnit 16 ja 17 linkittävät nyt sisältöönsä (aiemmin "Tulossa pian"); repositorion kuvan versio päivitettiin arvoon `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: oppitunnit 16 ja 17 lisättiin oppituntikohtaiseen oppaaseen ja oppimispolkuihin sekä lisättiin osio "Käyttöönotettujen agenttien vahvistaminen savutesteillä".
- **[AGENTS.md](./AGENTS.md)**: oppituntien lukumäärä ja kuvaus päivitettiin (00–18), lisättiin savutestien vahvistusosio sekä oppituntien 16 ja 17 esimerkit näytteiden nimeämisestä.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Edellinen oppitunti" osoittaa nyt oppitunnille 17 (aiemmin oppitunnille 15), mikä sulkee ketjun.
- **Malliviittausten yhtenäistäminen edelleen tuettuihin malleihin.** Korvattiin kaikki `gpt-4o` / `gpt-4o-mini` viittaukset koko kurssilla (dokumentaatio, `.env.example`, Python-/.NET-muistikirjat ja esimerkit) seuraavalla: `gpt-4.1-mini` — `gpt-4o` (kaikki versiot) poistuu käytöstä vuonna 2026. Oppitunnin 16 mallien reititysesimerkissä verrataan pientä/suurta mallia käyttäen malleja `gpt-4.1-mini` (pieni) ja `gpt-4.1` (suuri). Python-muistikirjat valitsevat nyt mallin ympäristömuuttujista (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) sen sijaan, että mallin nimi olisi koodattu kiinteästi.

### Huomautukset ja tunnetut rajoitukset

- **Savutestin käyttöoikeudet.** Määritä Azure OIDC -salaisuudet (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ja myönnä työkuorman identiteetille **Foundry Agent Consumer** -rooli kullekin kohdeagentille tai projektin tasolla, kun testaat useita agentteja. Työnkulun identiteetti ei tarvitse kehittäjän **Foundry User** -roolia. Katso [tests/README.md](./tests/README.md).
- **Oppitunti 17 toimii vain paikallisesti.** Sillä ei ole Foundry Responses -päätepistettä, joten savutestitoimintoa ei voi käyttää. Tarkista se suorittamalla muistikirja omalla työasemallasi.

## [Released] — 2026-07-06

Tässä julkaisussa kurssi siirtyy käyttämään rajapintaa **Azure OpenAI Responses API**, ja tuotenimet yhtenäistetään nimiin **Microsoft Foundry** ja **Microsoft Agent Framework (MAF)**, GitHub Models poistetaan käytöstä, SDK-versiot päivitetään ja lisätään uutta sisältöä paikallisista malleista sekä muiden kehysten isännöinnistä Foundryssa.

### Lisätty

- **Migraatiotaito** — Asennettiin [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (lähteestä [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) sijaintiin `.agents/skills/`, mukaan lukien sen viitteet ja tarkistusskripti.
- **Foundry Local (mallien suorittaminen laitteella)** — Uusi osio ”Alternative Provider: Foundry Local” tiedostossa [00-course-setup/README.md](./00-course-setup/README.md) käsittelee asennusta (`winget` / `brew`), `foundry model run`, komponenttia `foundry-local-sdk`ja liittämistä: `FoundryLocalManager` Microsoft Agent Frameworkiin käyttämällä `OpenAIChatClient`.
- **LangChain- ja / LangGraph-agenttien isännöinti Microsoft Foundryssa** — Uusi osio tiedostossa [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) sekä suoritettava esimerkki [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) käyttäen `langchain-azure-ai[hosting]` ja `ResponsesHostServer` (protokollaa `/responses` protokollan); perustuu lähteeseen [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Uusi osio ”Real-World Example: Microsoft Project Opal” tiedostossa [15-browser-use/README.md](./15-browser-use/README.md) esittelee Opalin yrityskäyttöön tarkoitettuna tietokonetta käyttävänä agenttina ja yhdistää sen kurssin käsitteisiin (ihminen mukana päätöksenteossa, luottamus/tietoturva, suunnittelu, Skills).
- **Oppitunnin 02 toinen Python-esimerkki** — Lisättiin [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (katso ”Muutettu” — siirretty aiemmasta Semantic Kernel -muistikirjasta) ja linkitettiin se oppitunnin README-tiedostoon.
- **Mallit ja palveluntarjoajat** -osio lisätty tiedostoon [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Muutettu

- **Chat Completions → Responses API (Python).** Mallia suoraan kutsuneet esimerkit siirrettiin Chat Completionsista Responses APIin (`client.responses.create(input=..., store=False)`, `resp.output_text`)käyttäen `OpenAI` -asiakasta vakaata Azure OpenAI -päätepistettä vasten: `/openai/v1/` päätepiste (ei `api_version`). Muutettuja esimerkkejä ovat:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — koko funktiokutsujen läpikäynti (työkalun skeema on litistetty Responses-muotoon, työkalujen tulokset palautetaan muodossa `function_call_output`, `max_output_tokens`, jne.).
- **GitHub Models → Azure OpenAI.** GitHub Models on vanhentunut (poistuu käytöstä **heinäkuussa 2026**) eikä tue Responses APIa. Kaikki GitHub Models -koodipolut muunnettiin käyttämään Azure OpenAIta / Microsoft Foundrya Python- ja .NET-esimerkeissä:
  - Python: oppitunnin 08 työnkulkumuistikirjat (`01`–`03`), oppitunnin 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` ja siihen liittyvä `.md` -dokumentaatio sekä oppitunnin 08 dotNET-työnkulkumuistikirjat/`.md` (`01`–`03`) käyttävät nyt `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` yhdessä seuraavan kanssa: `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Aiempi `02-semantic-kernel.ipynb` kirjoitettiin uudelleen käyttämään Microsoft Agent Frameworkia Azure OpenAIn kanssa (Responses API) ja nimettiin uudelleen: `02-python-agent-framework-azure-openai.ipynb`.
- **Yhtenäistetty käyttämään `FoundryChatClient` + `as_agent`.** README- ja muistikirjakoodi, jossa viitattiin tunnisteeseen `AzureAIProjectAgentProvider` yhtenäistettiin oppitunnin 01 ja kehyksen omien esimerkkien käyttämän vakiomallin mukaiseksi: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` yhdessä seuraavan kanssa: `provider.as_agent(...)`. Päivitetty oppituntien 02–14 README-tiedostoihin ja muistikirjoihin (esim. oppitunnin 13 muisti, kaikki oppitunnin 14 muistikirjat, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Tuotenimet.** Nimet muutettiin kauttaaltaan englanninkielisessä sisällössä:
  - ”Azure AI Foundry” / ”Azure AI Studio” → **Microsoft Foundry**
  - ”Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Ennallaan: ”Azure OpenAI”, ”Azure AI Search”, ”Azure AI Inference” ja ympäristömuuttujien nimet.)
- **Riippuvuudet** ([requirements.txt](../../requirements.txt)):
  - Kiinnitettiin versio `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Kiinnitettiin versio `openai>=1.108.1` (Responses APIn vähimmäisversio).
  - Poistettiin `azure-ai-inference` (oli käytössä vain siirretyissä GitHub Models -esimerkeissä).
- **Ympäristöasetukset** ([.env.example](../../.env.example)): poistettiin GitHub Models -muuttujat (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); lisättiin `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`ja valinnainen `AZURE_OPENAI_API_KEY`; nimeksi päivitettiin Microsoft Foundry.
- **Dokumentaatio** — Päivitettiin tiedostot [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)ja [STUDY_GUIDE.md](./STUDY_GUIDE.md) yllä olevien muutosten mukaisesti (asennuksen ympäristömuuttujat, tarkistuskoodiesimerkki, palveluntarjoajaohjeet, nimet).

### Poistettu

- GitHub Modelsin käyttöönoton vaiheet ja ympäristömuuttujat asennusdokumentaatiosta (korvattu Azure OpenAIlla / Microsoft Foundrylla).

### Tietoturva / Yksityisyys (julkisen jakamisen siivous)

- Tyhjennettiin Jupyter-muistikirjojen suoritustulokset, jotka paljastivat todellisen **Azure-tilaustunnuksen**, resurssiryhmän / resurssien nimet ja Bing-yhteystunnuksen sekä kehittäjän **paikalliset tiedostopolut ja käyttäjänimet**, seuraavista:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Varmistettiin, ettei versionhallinnassa olevaan englanninkieliseen sisältöön jäänyt API-avaimia, tokeneita, tilaustunnuksia tai henkilökohtaisia polkuja (jäljellä olevat `GITHUB_TOKEN` -viittaukset ovat työnkulkujen GitHub Actions -token ja oppitunnin 11 asennuksen GitHub MCP -palvelimen PAT — molemmat ovat asianmukaisia eivätkä liity GitHub Modelsiin).

### Huomautukset ja tunnetut rajoitukset

- **Ei suoritettu/käännetty.** Nämä ovat opetusesimerkkejä, jotka on päivitetty vastaamaan APIa/oikeita nimiä; niitä ei ole suoritettu todellisilla Azure-resursseilla eikä .NET-esimerkkejä ole käännetty tässä ympäristössä. Tarkista ne omalla Microsoft Foundry- / Azure OpenAI -käyttöönotollasi.
- **Mallin käyttöönoton on tuettava Responses APIa.** Käytä käyttöönottoa, kuten `gpt-4.1-mini`, `gpt-4.1`, tai `gpt-5.x` -mallia. Vanhemmat mallit tukevat Responsesin ydintoimintoja mutta eivät kaikkia ominaisuuksia.
- **Agenttikehyksen versio.** Esimerkit on tarkoitettu uusimmalle MAF-versiolle (`>=1.10.0`). Agentin vakiomuotoinen luontikutsu on `client.as_agent(...)`; API-rajapinnat tarkistettiin kehyksen julkaistusta dokumentaatiosta ja asennetusta versiosta. Jos kiinnität eri version, varmista metodien saatavuus (`as_agent` verrattuna seuraavaan: `create_agent`).
- **Oppitunnin 08 työnkulkumuistikirja 04** säilyttää tarkoituksella `AzureAIAgentClient` (lähteestä `agent-framework-azure-ai`) koska se käyttää Microsoft Foundry Agent Servicen isännöimiä työkaluja (Bing-maadoitus, kooditulkki); se perustuu jo Responses APIin.
- **.NET-oletuskäyttöönotto.** Kahteen oppitunnin 08 dotNET-työnkulkuesimerkkiin oli aiemmin koodattu tietty malli; nyt niiden oletus on `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jos esimerkki perustuu multimodaaliseen/kuvasyötteeseen, aseta `AZURE_OPENAI_DEPLOYMENT` sopivaksi malliksi.
- **Foundry Local** tarjoaa OpenAI-yhteensopivan **Chat Completions** -päätepisteen ja on tarkoitettu paikalliseen kehitykseen; käytä Azure OpenAIta / Microsoft Foundrya saadaksesi käyttöön Responses APIn kaikki ominaisuudet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->