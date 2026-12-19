# Muutosloki

Kaikki merkittävät muutokset **AI Agents for Beginners** -kurssiin on dokumentoitu tässä tiedostossa.

## [Released] — 2026-12-07

### Lisätty

- **Azureen kirjautumisen ohjeet henkilökohtaisella tilillä** kohdassa [Kurssin käyttöönotto](./00-course-setup/README.md), mukaan lukien vuokraajan valinta, valinnainen vuokraajan kiinnitys, Foundry-projektin käyttöoikeus, käyttöönoton vahvistaminen ja todennuksen vianmääritys.
- **Suoritettavat Foundry-prompttiagentti- ja Copilot-harness-esimerkit** Lesson 02:ssa sekä ohjeet promptti-, isännöityjen ja muiden Microsoft-agenttityyppien vertailuun.
- **Valinnaiset A2A-etäriippuvuudet** kohdassa [Lesson 11](./11-agentic-protocols/README.md), erotettuna kurssin oletusasennuksesta, koska työnkulkumuistikirjassa esitellään prosessin sisäistä yhteistyötä.
- **Korjattu Lesson 08:n rinnakkainen matkaesimerkki** niin, että suunnittelija toimii itsenäisesti, jokainen suoratoistettu vastaus merkitään suorittajan tunnuksella ja opas vastaa muistikirjan fan-out-kaaviota sekä selittää, milloin peräkkäistä riippuvuutta kannattaa käyttää.

### Muutettu

- **Päivitetty kurssin yleiskuvaus ja oppimisohjeet** README-tiedostossa ja [Study Guide](./STUDY_GUIDE.md), selkeyttäen Foundry-, suoran Azure OpenAI- ja paikallisen palveluntarjoajan vaihtoehtoja sekä linkittäen oppituntien esitietovaatimuksiin.
- **Foundry-pohjaisten Python Agent Framework -muistikirjojen todennus yhdenmukaistettu** käyttämään Azure CLI -tunnistetietoja valinnaisella vuokraajan määrittämisellä ja käytännöllisillä ennakkotarkistuksilla. Mukana ei ole aktiivisia Azure-asetuksia eikä tunnistetietoja.
- **SDK:n oletusriippuvuusversiot päivitetty** ja valinnainen A2A-sovitin ja SDK dokumentoitu erikseen kohdassa `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11:n MCP-palvelin siirretty MCP SDK 2.x:n `MCPServer` APIin**, ja sen suora asiakas päivitetty `streamable_http_client`, ja Chainlit-demon MCP 1.x -riippuvuusjoukko eristetty. Protokollanäyte esittelee edistymisen ja tietojen pyytämisen ilman vanhentuneita palvelimen käynnistämiä näytteenotto- tai lokitusilmoituksia.
- **Savukoetestauksen valtuutusohjeet korjattu** käyttämään työkuorman identiteetille Foundry Agent Consumer -roolia kehittäjän Foundry User -roolin sijaan.

### Validointi ja rajoitukset

- Nykyiset juuritason ja eristetyn Chainlitin riippuvuusjoukot ratkesivat onnistuneesti komennolla `pip install --dry-run`; julkaistujen pakettihakemistojen mukaan kiinnitetyt Agent Framework-, Azure- ja MCP-versiot ovat ajan tasalla.
- Kuusi MCP-tapahtumavaraston testiä läpäistiin. MCP SDK 2.3.0:n silmukkaliitäntätestissä työkalut listattiin, tietojen pyyntö hyväksyttiin, kaikki kolme palvelintyökalua suoritettiin ja edistymisen takaisinkutsut vastaanotettiin; myös rinnakkainen matka-kaavio läpäisi testin Agent Framework Core 1.26.0:ssa paikallisia testiagentteja käyttäen.
- Aiemmassa aktiivisessa validoinnissa testattiin kymmenen keskeistä Python Agent Framework -muistikirjaa sekä Lesson 02:n prompttiagentti- ja harness-esimerkkejä, ja viisi kohdennettua todennustestiä läpäistiin. Validointi tehtiin ennen nykyistä riippuvuuspäivitystä, eikä se osoita, että jokainen muistikirja toimii nykyisillä versioilla.
- Valinnainen A2A-pakettipari läpäisi riippuvuustarkistukset ja paikallisen asiakkaan luonnin. A2A-etäyhteentoimivuutta ei testattu.
- Kirjautumista henkilökohtaisella tilillä, isännöityä Foundry-suoritusta, Azure-pohjaisia muistikirja-ajoja, Lesson 08:n Bing-yhteyden työnkulkua tai isännöidyn agentin käyttöönottoa ei testattu aktiivisesti; Lesson 08:n työnkulkua testattiin paikallisilla testiagenteilla.
- Aktiivisia projektiasetuksia tai tunnistetietoja ei lisätty, eikä käännöstiedostoja muutettu.

## [Released] — 2026-12-02

### Lisätty

- **Microsoft-agenttityyppien yleiskatsaus** kohtaan [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): vertailutaulukot Microsoft 365 Copilotin deklaratiivisista/mukautetun moottorin agenteista sekä Microsoft Foundryn promptti-, äänipromptti- ja isännöidyistä agenteista; Microsoft Copilot -harnessin (esiversion) suoritusaikaympäristön ohjeet, valintaopas ja kolme tietotarkistuskysymystä.
- **Ristiviittaukset** kohdista [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), ja [Lesson 16](./16-deploying-scalable-agents/README.md), sekä linkit kontekstin suunnitteluun ja muistiin Lessons 12 ja 13 -oppitunneilla.

### Muutettu

- **Lesson 02:n palveluohjeissa** käytetään nyt Microsoft Foundry Agent Serviceä (aiemmin Azure AI Agent Service), poistetaan yleinen maininta julkisesta esiversiosta, erotetaan kurssin V2-pino vanhoista thread/run SDK -esimerkeistä ja linkitetään nykyiseen dokumentaatioon.
- **Lesson 16:n isännöintiohjeissa** erotetaan nyt isännöidyn agentin oma orkestrointi prompttiagentin Foundry-hallitsemasta orkestroinnista. Microsoft Copilot -harnessin esiversiota ei suositella tuotantotyökuormiin.
- **Nykyisiin lähteisiin tehdyt korjaukset** suosittelevat Work IQ Dev Toolsia pro-code-vaihtoehdoksi tuettuihin Microsoft 365:n deklaratiivisten agenttien käyttötapauksiin ja huomioivat Copilot Studion mahdollisuuden luoda harness-pohjainen agentti tavallisesta harness-agentista.

### Huomautukset ja tunnetut rajoitukset

- Foundryn deklaratiiviset työnkulut (esiversiona) poistuivat käytöstä **1. joulukuuta 2026**; yleiskatsaus viittaa Microsoft Agent Frameworkin koodipohjaiseen orkestrointiin ja siirtymisohjeisiin.
- Lähteet tarkistettu **2. joulukuuta 2026**. Koodiesimerkkejä, muistikirjoja, riippuvuuksia ja CI:tä ei muutettu. Käännökset ja käännetyt kuvat jätetään Co-op Translatorin tehtäväksi yhdistämisen jälkeen.

## [Released] — 2026-07-14

Tässä julkaisussa kurssi siirretään pois kahdesta hiljattain vanhentuneeksi merkitystä mallista, jäljellä olevat Lesson-muistikirjat siirretään vakaaseen Microsoft Agent Framework -APIin ja Python-muistikirjat validoidaan aktiivista Microsoft Foundry -käyttöönottoa vasten.

### Muutettu

- **Siirrytty pois vanhentuneista malleista (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Molemmat mallit `gpt-4.1` ja `gpt-4.1-mini` ovat nyt vanhentuneita (julkaistu käytöstä poistamisen päivämäärä **14. lokakuuta 2026**). Kaikki kurssin viittaukset on korvattu (dokumentaatiossa, `.env.example`, Python-/.NET-muistikirjoissa ja näytteissä) vanhentumattomalla mallilla `gpt-5-mini`. Lesson 16:n mallin reititysesimerkissä säilytetään pieni/ja suuri -vertailu käyttäen malleja `gpt-5-nano` (pieni) ja `gpt-5-mini` (suuri). Kolmannen osapuolen vendoroidut tiedostot ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historiallista GitHub Models -tekstiä ja `azure-openai-to-responses` skillin ominaisuushuomautuksia ei tarkoituksella muutettu.
- **Lesson 14:n handoff-muistikirja siirretty vakaaseen APIin.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) käyttää nyt `agent_framework.orchestrations.HandoffBuilder` pohjaista suoratoistoa sekä `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-pohjaista suoratoistoa ja `FoundryChatClient` (korvaa poistetut versiota 1.0 edeltävät `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbolit).
- **Lesson 14:n human-in-the-loop-muistikirja siirretty vakaaseen APIin.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) keskeyttää nyt suorituksen käyttäen `ctx.request_info(...)` + `@response_handler` (ja korvaa poistetun `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), rakentuu komennolla `WorkflowBuilder(start_executor=..., output_executors=[...])`, tuottaa jäsennellyn tulosteen käyttäen `default_options={"response_format": ...}`ja käyttää käsikirjoitettua vastausta, jotta muistikirja toimii ilman valvontaa (ei estävää `input()`).
- **Ympäristön määritys** ([.env.example](../../.env.example)): mallien käyttöönottonimet vaihdettiin muotoon `gpt-5-mini`; lisättiin `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16:n reititys) ja aiemmin puuttunut `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15:n selainkäyttö).
- **Riippuvuudet** ([requirements.txt](../../requirements.txt)): versiot kiinnitettiin `agent-framework`, `agent-framework-foundry`, ja `agent-framework-openai` versioon `~=1.10.0` yhtenäisen, validoidun joukon varmistamiseksi (1.11.0 tuo kokeellisia rikkovia muutoksia tämän oppitunnin käyttämille rajapinnoille).

### Huomautukset ja tunnetut rajoitukset

- **Validoitu aktiivista Microsoft Foundryta vasten.** Python-muistikirjat suoritettiin ilman käyttöliittymää käyttäen komentoa `nbconvert` Microsoft Foundry -projektia vasten, käyttäen `gpt-5-mini` (ja `gpt-5-nano` Lesson 16:n reititykseen). Ota omassa projektissasi käyttöön vastaavat vanhentumattomat mallit; muistikirjat lukevat käyttöönoton nimen tiedostosta `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Jotkin oppitunnit vaativat edelleen lisäresursseja.** Lesson 05 tarvitsee Azure AI Searchin; Lesson 08:n Bing-pohjainen ankkurointityönkulku (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) tarvitsee Bing-yhteyden ja Microsoft Foundry Agent Servicen isännöityjä työkaluja; Lesson 13 (Cognee) ja Lesson 17 (Foundry Local) tarvitsevat omat suorituksenaikaiset ympäristönsä.

## [Released] — 2026-07-13

Tässä julkaisussa lisätään kaksi uutta oppituntia, jotka täydentävät käyttöönoton kokonaisuuden – agenttien skaalaamisen Microsoft Foundryyn ja supistamisen yhdelle työasemalle – sekä savukoetestauksen putki, päivitetty kurssinavigointi, uusia oppijan taitoja ja päivitetty brändi-ilme.

### Lisätty

- **Lesson 16 — Skaalautuvien agenttien käyttöönotto Microsoft Foundrylla.** Uusi oppitunti [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ja suoritettava muistikirja [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) tuotantokäyttöön soveltuvan asiakastukiagentin rakentamisesta (työkaluilla, RAGilla, muistilla, mallin reitityksellä, vastausten välimuistilla, ihmisen hyväksynnällä, arviointirajalla ja OpenTelemetry-jäljityksellä), sekä kehitys-/käyttöönotto-/ja suorituksenaikaisilla Mermaid-kaavioilla, tietotarkistuksella, tehtävällä ja haasteella.
- **Lesson 17 — Paikallisten tekoälyagenttien luominen Foundry Localilla ja Qwenillä.** Uusi oppitunti [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ja muistikirja [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) täysin paikallisesti toimivan tekniikka-avustajan rakentamisesta (Qwen-funktiokutsuilla Foundry Localin kautta, eristetyillä tiedostotyökaluilla, paikallisella RAGilla Chroman avulla ja valinnaisella paikallisella MCP:llä), sekä vain paikallista käyttöä varten tarkoitetuilla / paikallisen RAGin / ja työkalukutsujen kaavioilla, tietotarkistuksella, tehtävällä ja haasteella.
- **Savukoestauksen putki.** Uusi [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) työnkulku [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) sekä oppituntikohtaiset luettelot hakemistossa [tests/](./tests/README.md) Lessons 01, 04, 05 ja 16 käyttöön otettaville agenteille; lisäksi indeksin README yhdistää jokaisen luettelon oppituntiin ja isännöidyn agentin nimeen. Lesson 16:een lisätään osio ”Käyttöönotetun agentin validointi savutesteillä”; Lessons 01/04/ja 05 saavat valinnaisen viittauksen savutestaukseen.
- **Oppijan taidot.** Uudet Agent Skills -taidot hakemistossa `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (paketoivat Lessons 16 ja 17 ohjeet), ja [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (kuvaa, miten muistikirjanäytteet validoidaan aktiivista Microsoft Foundryta vasten / ja Azure OpenAI -määritystä).
- **Muistikirjojen validointia suorittava työkalu.** Uusi [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) suorittaa jokaisen Python-muistikirjan ilman käyttöliittymää käyttäen komentoa `nbconvert` ja tulostaa LÄPÄISI-/EPÄONNISTUI-matriisin (sekä `results.json`). Se tunnistaa automaattisesti repositorion juuren ja Pythonin, jättää oletusarvoisesti pois muut kuin kurssin muistikirjat (`.venv`, `site-packages`, `translations`, skill-mallipohjien resurssit) ja `.NET` muistikirjat oletusarvoisesti, ja tukee `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, sekä `-Python`.
- **Kurssinavigointi.** Lisättiin edellinen-/ja seuraava oppitunti -linkit Lessons 11–15 -oppitunneille (joilta ne aiemmin puuttuivat) jotta koko kurssi muodostaa ketjun 00 → 18 molempiin suuntiin.
- **Uudet pikkukuvat.** Oppituntien 16 ja 17 pikkukuvat sekä päivitetty repositorion sosiaalisen median kuva [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (mainostaa nyt kahta uutta oppituntia sekä `aka.ms/ai-agents-beginners` URL-osoitetta).
- **Riippuvuudet** ([requirements.txt](../../requirements.txt)): lisättiin `foundry-local-sdk` ja `chromadb` Lesson 17:ää varten.

### Muutettu

- **Pää- [README.md](./README.md)** oppituntitaulukko: Lessons 16 ja 17 sisältävät nyt linkit sisältöönsä (joiden tila oli aiemmin ”Tulossa pian”); repositorion kuva päivitettiin versioon `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: lisättiin Lessons 16 ja 17 oppituntikohtaiseen oppaaseen ja oppimispolkuihin sekä osio ”Käyttöönotettujen agenttien validointi savutesteillä”.
- **[AGENTS.md](./AGENTS.md)**: oppituntien lukumäärä/kuvaus (00–18)päivitettiin; lisättiin savutestauksen validointiosio ja Lesson 16:n/ja 17:n näytteiden nimeämisesimerkit.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Edellinen oppitunti” osoittaa nyt Lesson 17:ään (aiemmin Lesson 15:een), mikä sulkee ketjun.
- **Malliviittaukset yhdenmukaistettiin käytöstä poistamattomiin malleihin.** Kaikki `gpt-4o` / `gpt-4o-mini` viittaukset kurssilla (dokumentaatiossa, `.env.example`, Python-/.NET-muistikirjoissa ja esimerkeissä) seuraavilla: `gpt-4.1-mini` — `gpt-4o` (kaikki versiot) poistuu käytöstä vuonna 2026. Oppitunnin 16 mallin reititysesimerkissä säilytetään pieni/suuri vertailu käyttäen `gpt-4.1-mini` (pientä) ja `gpt-4.1` (suurta). Python-muistikirjat valitsevat nyt mallin ympäristömuuttujista (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) sen sijaan, että mallin nimi olisi kovakoodattu.

### Huomioita ja tunnettuja rajoituksia

- **Valtuutuksen savutestaus.** Määritä Azure OIDC -salaisuudet (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ja määritä työkuormaidentiteetille rooli **Foundry Agent Consumer** kullekin kohdeagentille tai projektitasolla, kun testaat useita agentteja. Työnkulun identiteetti ei tarvitse kehittäjän **Foundry User** roolia. Katso [testien/README.md](./tests/README.md).
- **Oppitunti 17 toimii vain paikallisesti.** Sille ei ole Foundry Responses -päätepistettä, joten savutestaustoimintoa ei voi käyttää; varmista toiminta suorittamalla muistikirja työasemallasi.

## [Released] — 2026-07-06

Tässä julkaisussa kurssi siirtyy käyttämään **Azure OpenAI Responses APIa**, tuotenimet yhdenmukaistetaan muotoon **Microsoft Foundry** ja **Microsoft Agent Framework (MAF)**, GitHub Models poistuu käytöstä, SDK-versiot päivitetään ja sisältöön lisätään uutta materiaalia paikallisista malleista sekä muiden kehysten isännöinnistä Foundryssa.

### Lisätty

- **Migraatiotaito** — Asennettiin [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (lähteestä [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) kansioon `.agents/skills/`, mukaan lukien sen viitteet ja skanneriskripti.
- **Foundry Local (suorita malleja laitteella)** — Uusi "Vaihtoehtoinen palveluntarjoaja: Foundry Local" -osio tiedostossa [00-course-setup/README.md](./00-course-setup/README.md) kattaa asennuksen (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`sekä kytkennän `FoundryLocalManager` Microsoft Agent Frameworkiin seuraavasti: `OpenAIChatClient`.
- **LangChain-agenttien isännöinti / LangGraph-agenttien Microsoft Foundryssa** — Uusi osio tiedostossa [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) sekä suoritettava esimerkki [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) käyttäen `langchain-azure-ai[hosting]` ja `ResponsesHostServer` (protokollaa `/responses` protokollaa), joka perustuu lähteeseen [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Uusi "Tosielämän esimerkki: Microsoft Project Opal" -osio tiedostossa [15-browser-use/README.md](./15-browser-use/README.md) kuvaa Opalin yrityskäyttöön tarkoitettuna tietokoneenkäyttöagenttina ja yhdistää sen kurssin käsitteisiin (ihminen mukana prosessissa, luottamus/tietoturva, suunnittelu, Skills).
- **Toinen Python-esimerkki oppitunnille 02** — Lisättiin [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (katso "Muutettu" — siirretty aiemmasta Semantic Kernel -muistikirjasta) ja linkitetty oppitunnin README-tiedostoon.
- **Mallit ja palveluntarjoajat** osio lisätty tiedostoon [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Muutettu

- **Chat Completions → Responses API (Python).** Suoraan mallia kutsuneet esimerkit siirrettiin Chat Completionsista Responses APIin (`client.responses.create(input=..., store=False)`, `resp.output_text`), käyttäen `OpenAI` asiakasohjelmaa vakaan Azure OpenAI - `/openai/v1/` päätepisteen (ei `api_version`). Muutetut esimerkit:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — koko funktionkutsun läpikäynti (työkalun skeema muunnettiin Responses-muotoon, ja työkalun tulokset palautetaan muodossa `function_call_output`, `max_output_tokens`jne.).
- **GitHub Models → Azure OpenAI.** GitHub Models on vanhentunut (poistuu käytöstä **heinäkuussa 2026**) eikä tue Responses APIa. Kaikki GitHub Models -koodipolut muunnettiin Azure OpenAIksi / Microsoft Foundryksi Python- ja .NET-esimerkeissä:
  - Python: oppitunnin 08 työnkulkumuistikirjat (`01`–`03`), oppitunti 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + siihen liittyvä `.md` dokumentaatio sekä oppitunnin 08 dotNET-työnkulkumuistikirjat/`.md` (`01`–`03`) käyttävät nyt `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` sekä `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Aiempi `02-semantic-kernel.ipynb` kirjoitettiin uudelleen käyttämään Microsoft Agent Frameworkia Azure OpenAI (Responses APIlla) ja nimettiin uudelleen muotoon `02-python-agent-framework-azure-openai.ipynb`.
- **Yhdenmukaistettu käytäntöön `FoundryChatClient` + `as_agent`.** README-tiedostot ja muistikirjojen koodi, joissa viitattiin `AzureAIProjectAgentProvider` yhdenmukaistettiin oppitunnin 01 ja kehyksen omissa esimerkeissä käytetyn vakiintuneen mallin mukaisiksi: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` sekä `provider.as_agent(...)`. Päivitetty oppituntien 02–14 README-tiedostoissa ja muistikirjoissa (esim. oppitunnin 13 muisti, kaikki oppitunnin 14 muistikirjat, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Tuotenimien käyttö.** Nimet muutettiin kaikkialla englanninkielisessä sisällössä:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Muuttumattomina säilyvät: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" sekä ympäristömuuttujien nimet.)
- **Riippuvuudet** ([requirements.txt](../../requirements.txt)):
  - Kiinnitettiin versioon `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Kiinnitettiin versioon `openai>=1.108.1` (Responses APIa varten).
  - Poistettiin `azure-ai-inference` (oli käytössä vain siirretyissä GitHub Models -esimerkeissä).
- **Ympäristön määritys** ([.env.example](../../.env.example)): GitHub Models -muuttujat poistettiin (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)lisättiin `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`sekä valinnainen `AZURE_OPENAI_API_KEY`; nimistö päivitettiin vastaamaan Microsoft Foundrya.
- **Dokumentaatio** — Päivitettiin [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)sekä [STUDY_GUIDE.md](./STUDY_GUIDE.md) edellä mainittuja varten (ympäristömuuttujien määritys, tarkistuskatkelma, palveluntarjoajan ohjeet ja nimistö).

### Poistettu

- GitHub Modelsin käyttöönoton vaiheet ja ympäristömuuttujat määritysohjeista (Azure OpenAI korvasi ne / Microsoft Foundry).

### Tietoturva / Tietosuoja (julkisen jakamisen siivous)

- Tyhjennettiin Jupyter-muistikirjojen suoritustulokset, joista oli paljastunut oikea **Azure-tilauksen tunnus**, resurssiryhmän / resurssien nimet sekä Bing-yhteyden tunnus, samoin kehittäjän **paikalliset tiedostopolut ja käyttäjätunnukset**, kohdissa:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Varmistettiin, ettei seurattuun englanninkieliseen sisältöön jäänyt API-avaimia, tunnuksia, tilaustunnuksia tai henkilökohtaisia polkuja (ainoat `GITHUB_TOKEN` jäljelle jäävät viittaukset ovat työnkulkujen GitHub Actions -tunnus ja oppitunnin 11 määrityksessä käytetty GitHub MCP -palvelimen PAT-tunnus — molemmat ovat asianmukaisia eivätkä liity GitHub Modelsiin).

### Huomioita ja tunnettuja rajoituksia

- **Ei suoritettu/käännetty.** Nämä ovat opetuskäyttöön tarkoitettuja esimerkkejä, jotka päivitettiin API- ja/nimien oikeellisuuden osalta; niitä ei suoritettu Azure-resursseja vasten, eikä .NET-esimerkkejä käännetty tässä ympäristössä. Testaa ne omassa Microsoft Foundry- / Azure OpenAI -käyttöönotossasi.
- **Mallin käyttöönoton on tuettava Responses APIa.** Käytä esimerkiksi käyttöönottoa `gpt-4.1-mini`, `gpt-4.1`tai `gpt-5.x` mallia. Vanhemmat mallit tukevat Responses API:n perustoimintoja, mutta eivät kaikkia ominaisuuksia.
- **Agenttikehyksen versio.** Esimerkit on tarkoitettu uusimmalle MAF-versiolle (`>=1.10.0`). Kanoninen agentin luontikutsu on `client.as_agent(...)`; API-rajapintojen toimivuus tarkistettiin kehyksen julkaistusta dokumentaatiosta ja asennetusta koontiversiosta. Jos kiinnität käytettäväksi muun version, varmista metodien saatavuus (`as_agent` verrattuna versioon `create_agent`).
- **Oppitunnin 08 työnkulkumuistikirja 04** säilyttää tarkoituksella `AzureAIAgentClient` (käyttöliittymän `agent-framework-azure-ai`) koska se käyttää Microsoft Foundry Agent Servicen isännöimiä työkaluja (Bing-grounding, koodin tulkinta); se käyttää jo Responses APIa.
- **..NET-oletuskäyttöönotto.** Kahdessa oppitunnin 08 dotNET-työnkulun esimerkissä oli aiemmin kovakoodattuna tietty malli; nyt niissä käytetään oletuksena `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jos esimerkki käyttää monimuotoista/näkösyötettä, aseta `AZURE_OPENAI_DEPLOYMENT` sopivaksi malliksi.
- **Foundry Local** tarjoaa OpenAI-yhteensopivan **Chat Completions -** päätepisteen ja on tarkoitettu paikalliseen kehitykseen; käytä Azure OpenAIa / tai Microsoft Foundrya, jos tarvitset kaikki Responses API -ominaisuudet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->