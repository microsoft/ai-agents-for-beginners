# Nastavitev tečaja

## Uvod

V tej lekciji boste izvedeli, kako zagnati primere kode v tem tečaju.

## Pridružite se drugim udeležencem in poiščite pomoč

Preden začnete klonirati svoj repozitorij, se pridružite [kanalu Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) za pomoč pri nastavitvi, odgovore na vprašanja o tečaju ali povezovanje z drugimi udeleženci.

## Klonirajte ali razvejite ta repozitorij

Za začetek klonirajte ali razvejite repozitorij GitHub. Tako boste ustvarili svojo različico gradiva za tečaj, v kateri lahko zaganjate, preizkušate in prilagajate kodo!

To lahko storite s klikom na povezavo za <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">razvejitev repozitorija</a>

Zdaj bi morali imeti svojo razvejano različico tega tečaja na naslednji povezavi:

![Razvejani repozitorij](../../../translated_images/sl/forked-repo.33f27ca1901baa6a.webp)

### Plitvo kloniranje (priporočeno za delavnico / Codespaces)

  >Celoten repozitorij je lahko velik (~3 GB) če prenesete celotno zgodovino in vse datoteke. Če se udeležujete samo delavnice ali potrebujete le nekaj map z lekcijami, plitvo kloniranje (ali redko kloniranje) prenese precej manj podatkov.

#### Hitro plitvo kloniranje — minimalna zgodovina, vse datoteke

Zamenjajte `<your-username>` v spodnjih ukazih z URL-jem svoje razvejane različice (ali z URL-jem izvornega repozitorija, če želite).

Če želite klonirati samo najnovejši zapis v zgodovini (majhen prenos):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Če želite klonirati določeno vejo:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delno (redko) kloniranje — minimalno število objektov blob in samo izbrane mape

Ta postopek uporablja delno kloniranje in sparse-checkout (zahteva Git 2.25+; priporočena je sodobna različica Git s podporo za delno kloniranje):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Premaknite se v mapo repozitorija:

```bash
cd ai-agents-for-beginners
```

Nato določite želene mape (spodnji primer prikazuje dve mapi):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Če po kloniranju in preverjanju potrebujete samo datoteke in želite sprostiti prostor (brez zgodovine Git), izbrišite metapodatke repozitorija (💀nepovratno — izgubili boste vse funkcije Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Uporaba GitHub Codespaces (priporočeno, da se izognete velikim lokalnim prenosom)

- Ustvarite nov Codespace za ta repozitorij prek [vmesnika GitHub](https://github.com/codespaces).  

- V terminalu na novo ustvarjenega okolja Codespace zaženite enega od zgornjih ukazov za plitvo/redko kloniranje, da v delovni prostor Codespace prenesete samo potrebne mape z lekcijami.
- Izbirno: po kloniranju v Codespaces odstranite .git, da sprostite dodaten prostor (glejte zgornje ukaze za odstranitev).
- Opomba: Če želite repozitorij odpreti neposredno v Codespaces (brez dodatnega kloniranja), upoštevajte, da bo Codespaces ustvaril okolje devcontainer in morda še vedno dodelil več virov, kot jih potrebujete.

#### Nasveti

- URL za kloniranje vedno zamenjajte z URL-jem svoje razvejane različice, če želite urejati/ustvarjati objave.
- Če pozneje potrebujete več zgodovine ali datotek, jih lahko prenesete ali prilagodite sparse-checkout tako, da vključuje dodatne mape.

## Zagon kode

Ta tečaj ponuja vrsto zvezkov Jupyter, ki jih lahko zaženete in si tako pridobite praktične izkušnje z izdelavo agentov AI.

Zvezki Foundry uporabljajo **Microsoft Agent Framework (MAF)**. `FoundryChatClient` pošilja zahteve v **Responses API vašega projekta Foundry**. Agent in njegova orodja Python se izvajajo v jedru; klic `as_agent()` ne objavi gostovanega agenta.

Spodnja navodila veljajo za zvezke `*-python-agent-framework.ipynb` . Drugi primeri Python, vključno z ločenimi zvezki za Azure OpenAI in lokalne modele, imajo svoje predpogoje.

## Zahteve

- Python 3.12+
  - **OPOMBA**: Če Python 3.12 ni nameščen, ga namestite. Nato ustvarite venv s python3.12, da zagotovite namestitev pravilnih različic iz datoteke requirements.txt.
  
    >Primer

    Ustvarite imenik venv za Python:

    ```bash
    python -m venv venv
    ```

    Nato aktivirajte okolje venv za:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Za primere kode, ki uporabljajo .NET, namestite [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejšo različico. Nato preverite nameščeno različico .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Potreben za preverjanje pristnosti. Namestite ga s povezave [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Naročnina Azure** — Za dostop do Microsoft Foundry in Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — Projekt z uvedenim modelom (npr. `gpt-5-mini`). Glejte [1. korak](#step-1-create-a-microsoft-foundry-project) spodaj.

V korenski imenik tega repozitorija smo vključili datoteko `requirements.txt` , ki vsebuje vse pakete Python, potrebne za zagon primerov kode.

Namestite jih lahko tako, da v terminalu v korenskem imeniku repozitorija zaženete naslednji ukaz:

```bash
pip install -r requirements.txt
```

Priporočamo, da ustvarite navidezno okolje Python in se tako izognete sporom in težavam.

## Nastavitev VSCode

Prepričajte se, da v VSCode uporabljate pravilno različico Python.

![slika](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Nastavitev Microsoft Foundry in Microsoft Foundry Agent Service

### 1. korak: Ustvarite projekt Microsoft Foundry

Za zagon zvezkov potrebujete **projekt** Microsoft Foundry z uvedenim modelom. Če do njega že imate dostop, nadaljujte z 2. korakom. Sicer ustvarite projekt v trenutnem vmesniku Microsoft Foundry; zvezdišče ni potrebno.

1. Obiščite [ai.azure.com](https://ai.azure.com) in se prijavite s svojim računom Azure.
2. Izberite **Create project** in sledite navodilom za ustvarjanje projekta.
3. V projektu pojdite na **Build** → **Models**, izberite podprt model in ga uvedite.

### 2. korak: Pridobite končno točko projekta in ime uvedbe modela

V svojem projektu na portalu Microsoft Foundry:

- **Končna točka projekta** — Pojdite na stran **Overview** in kopirajte URL končne točke.

![Povezovalni niz projekta](../../../translated_images/sl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Ime uvedbe modela** — Pojdite na **Build** → **Models**, izberite svoj uvedeni model in si zabeležite ime njegove uvedbe.

### 3. korak: Prijavite se v Azure z ukazom `az login`

Zaženite `az login` v terminalu **na računalniku ali v okolju Codespace, kjer se izvaja vaše jedro Jupyter**. Izberite naročnino, ki vsebuje projekt iz 1. koraka.

#### Osebni računi Microsoft

Osebni račun Microsoft (kot je `@hotmail.com` ali `@outlook.com`) z brezplačno naročnino Azure ali naročnino s sprotnim plačilom lahko uporablja te zvezke. Službenega ali šolskega računa oziroma novega najemnika **ne** potrebujete. Vaša naročnina je že povezana z najemnikom Microsoft Entra, ki se pogosto imenuje **Default Directory**. . Še vedno potrebujete razpoložljivo uvedbo modela in kvoto; klici modela lahko povzročijo stroške.

Na portalu Azure preklopite v imenik, ki vsebuje vašo naročnino, in kopirajte **Microsoft Entra ID → Overview → Tenant ID**. . Če je v CLI že izbrana prava naročnina, `az account show --query tenantId -o tsv` vrne isti ID. Zamenjajte spodnja nadomestna mesta (vključno z lomljenimi oklepaji):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Zakaj `az login`?** Ti zvezki uporabljajo `AzureCliCredential` , zato uporabljajo identiteto CLI, ki ste jo izbrali, in ne drugega računa, shranjenega v predpomnilniku urejevalnika. Ključ API za model ni potreben. Običajno **ne** posredujete `--scope`: SDK zahteva žeton za storitev. Če vas CLI izrecno pozove k ponovni prijavi za občinstvo Foundry, uporabite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Ohranite predpono `https://` .

#### Dodelite udeležencu dostop do projekta

Za izvajanje teh zvezkov z obstoječo uvedbo uporabite vlogo **Foundry User** (prej **Azure AI User**) v **projektu Foundry**, ali enakovredna dovoljenja za podatkovno ravnino, podedovana od nadrejenega vira. Ta vloga omogoča sklepanje v projektu in izdelavo agentov. Dovoljenje za ogled ali upravljanje vira Azure samo po sebi ne omogoča dostopa do podatkovne ravnine. Ustvarjanje projekta in uvedba modela v 1. koraku sta ločeni skrbniški opravili.

V razdelku projekta **Access control (IAM)**, pred dodajanjem vloge preverite dostop udeleženca. Po potrebi prosite osebo z dovoljenjem za dodeljevanje vlog v tem obsegu (na primer osebo z vlogo **Owner** v tem obsegu) , naj zažene naslednji ukaz. Uporabite udeleženčev **ID uporabniškega objekta v najemniku projekta**, ne njegovega e-poštnega naslova, ID-ja najemnika ali ID-ja naročnine. Udeleženec ga lahko po prijavi pridobi z ukazom `az ad signed-in-user show --query id -o tsv`. Kopirajte celotni Azure **ID vira** (ki se konča z `/accounts/<account>/projects/<project>`) iz lastnosti projekta na portalu; to **ni** končna točka HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

To je nespremenljivi ID vloge, priporočen v [Microsoft Learn: nadzor dostopa na podlagi vlog za Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Počakajte nekaj minut, da nova dodelitev začne veljati.

### 4. korak: Ustvarite svojo datoteko `.env` .

Kopirajte vzorčno datoteko:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Odprite `.env` in vnesite ti dve vrednosti:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal Foundry → vaš projekt → stran **Overview** . |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal Foundry → **Build** → **Models** → ime uvedbe vašega uvedenega modela |
| `AZURE_TENANT_ID` (izbirno) | Nastavite na ID najemnika iz 3. koraka, da zahteve za žetone usmerite v imenik projekta. Pustite nenastavljeno za uporabo aktivnega imenika CLI. |

To je vse za večino lekcij! Zvezki bodo preverjanje pristnosti samodejno izvedli prek vaše seje `az login` .

### 5. korak: Namestite odvisnosti Python

```bash
pip install -r requirements.txt
```

To zaženite v prej ustvarjenem navideznem okolju, nato pa to okolje izberite kot jedro Jupyter za zvezek.

### Preverite nastavitev

- [ ] Zaženite `az account show` v okolju jedra. Preverite `tenantId` in naročnino `id` glede na imenik in naročnino, prikazana za projekt Foundry na portalu Azure.
- [ ] Zaženite `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Časovni žig pomeni, da je Entra izdala žeton Foundry; poizvedba ne izpiše samega žetona. S tem **ne** preverite dovoljenj za projekt.
- [ ] Odprite vir Foundry in projekt te naročnine. Primerjajte njegov **Overview → Project endpoint** z vrednostjo `AZURE_AI_PROJECT_ENDPOINT` v datoteki `.env`, vključno z imenom gostitelja računa in `/api/projects/<project-name>`. Preverite ime uvedbe v istem projektu. Sam URL ne določa naročnine ali najemnika.
- [ ] Po `az login`, `az account set` ali urejanju `.env` znova zaženite jedro Jupyter, nato pa zvezek zaženite od prve celice. Predhodno preverjanje preveri konfiguracijo in pridobitev žetona; prvi zagon agenta preveri dostop do storitve. Pri prošnji za pomoč ne delite žetonov ali nezakritih izpisov računa.

## Izbirna nastavitev: Foundry IQ (Azure AI Search; lekciji 5 in 16)

Lekciji 5 in 16 privzeto uporabljata **zbirko znanja v pomnilniku** . Lekcija 5 nikoli ne vzpostavi stika s storitvijo Search. Lekcija 16 preklopi na obstoječi indeks samo, če sta nastavljeni **obe** `AZURE_SEARCH_SERVICE_ENDPOINT` in `AZURE_SEARCH_API_KEY` . Indeks samo poizveduje, zato uporabite **ključ za poizvedbe**, ne skrbniškega ključa. Za polja indeksa glejte [predpogoje za lekcijo 16](../16-deploying-scalable-agents/README.md#prerequisites) .

Spodnji koraki RBAC veljajo za ločen vodnik za ustvarjanje indeksa in vašo lastno kodo. Pri zvezkih za lekcije jih preskočite; v lekciji 16 ne omogočajo uporabe Search brez ključa.

1. **Omogočite dostop na podlagi vlog** v storitvi za iskanje:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Dodelite si potrebne vloge** (ustvarjanje/nalaganje indeksov in poizvedovanje):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Dodajte končno točko** v svojo datoteko `.env` :

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → vaš vir **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Za izbirno integracijo v lekciji 16: portal Azure → vaša storitev za iskanje → **Settings** → **Keys** → **Manage query keys** |

> **Zakaj brez ključa?** Skrbniški ključi omogočajo popoln dostop za pisanje v storitev za iskanje in lahko uidejo prek datotek `.env` . Pri RBAC se namesto tega uporablja vaša identiteta `az login` — enak vzorec Entra ID brez ključa, kot ga uporabljajo zvezki tečaja (prek `AzureCliCredential` / `DefaultAzureCredential`). Glejte [Povezovanje z Azure AI Search z uporabo vlog](https://learn.microsoft.com/azure/search/search-security-rbac).

Za celotne primere ustvarjanja indeksa v Python in .NET glejte [vodnik za nastavitev Azure AI Search](./AzureSearch.md) .

## Dodatna nastavitev za zvezke, ki neposredno kličejo Azure OpenAI

Različica Azure OpenAI v lekciji 2 in zvezek s sistemskim sporočilom v lekciji 6 neposredno kličeta **Azure OpenAI**, namesto da bi dostopala prek projekta Foundry. Naslednje spremenljivke nastavite samo za vzorce, ki jih uporabljajo; za `*-python-agent-framework.ipynb` niso zahtevane.

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal Azure → vaš vir **Azure OpenAI** → **Keys and Endpoint** → Endpoint (npr. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Ime uvedenega modela (npr. `gpt-5-mini`), ki podpira API Responses |
| `AZURE_OPENAI_API_KEY` | Izbirno — samo če namesto `az login` / Entra ID uporabljate preverjanje pristnosti na podlagi ključa |

> API Responses uporablja stabilno končno točko `/openai/v1/`, zato `api-version` ni potreben. Za uporabo preverjanja pristnosti Entra ID brez ključa se vpišite z `az login`.

## Alternativni ponudnik: MiniMax (združljiv z OpenAI)

[MiniMax](https://platform.minimaxi.com/) prek API-ja, združljivega z OpenAI, ponuja modele z velikim kontekstnim oknom (do 204K žetonov). Ker `OpenAIChatClient` ogrodja Microsoft Agent Framework deluje s katero koli končno točko, združljivo z OpenAI, lahko MiniMax uporabite kot neposredno zamenjavo za lekcije, ki uporabljajo `OpenAIChatClient`.

Te spremenljivke dodajte v datoteko `.env`:

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Uporabite `https://api.minimax.io/v1` (privzeta vrednost) |
| `MINIMAX_MODEL_ID` | Ime modela, ki ga želite uporabiti (npr. `MiniMax-M3`) |

**Primeri modelov**: `MiniMax-M3` (priporočeno), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (hitrejši odgovori). Imena in razpoložljivost modelov se lahko sčasoma spremenijo, dostop do posameznega modela pa je lahko odvisen od vašega računa.

Vzorci kode, ki uporabljajo `OpenAIChatClient` (npr. potek rezervacije hotela v lekciji 14), bodo samodejno zaznali vašo konfiguracijo MiniMax in jo uporabili, ko je nastavljena spremenljivka `MINIMAX_API_KEY`.

## Alternativni ponudnik: Novita AI (združljiv z OpenAI)

[Novita AI](https://novita.ai/llm-api) ponuja API, združljiv z OpenAI, za odprtokodne in najsodobnejše velike jezikovne modele (DeepSeek, Llama, Qwen in druge). Ker `OpenAIChatClient` ogrodja Microsoft Agent Framework deluje s katero koli končno točko, združljivo z OpenAI, lahko Novita AI uporabite kot neposredno zamenjavo za Azure OpenAI ali OpenAI.

Te spremenljivke dodajte v datoteko `.env`:

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `NOVITA_API_KEY` | [Nadzorna plošča Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Uporabite `https://api.novita.ai/openai/v1` (privzeta vrednost) |
| `NOVITA_MODEL_ID` | Ime modela, ki ga želite uporabiti (npr. `moonshotai/kimi-k3`) |

**Primeri modelov**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI gosti tudi številne druge družine odprtokodnih modelov (Llama, Qwen, GLM in druge) — za trenutno seznam razpoložljivih modelov in njihove ID-je modelov si oglejte [knjižnico modelov Novita AI](https://novita.ai/llm-api).

Trenutni vzorci spremenljivk `NOVITA_*` ne uporabljajo samodejno. Če želite uporabiti Novita AI, te vrednosti izrecno podajte pri ustvarjanju `OpenAIChatClient` v vzorcu, ki ga izvajate.

## Alternativni ponudnik: Foundry Local (lokalno izvajanje modelov v napravi)

[Foundry Local](https://foundrylocal.ai) je lahko okolje izvajanja, ki prenese, upravlja in streže jezikovne modele **v celoti v vašem računalniku** prek API-ja, združljivega z OpenAI — brez potrebe po oblaku.

Ker `OpenAIChatClient` ogrodja Microsoft Agent Framework deluje s katero koli končno točko, združljivo z OpenAI, je Foundry Local neposredna lokalna alternativa za Azure OpenAI.

**1. Namestite Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Prenesite in zaženite model** (s tem zaženete tudi lokalno storitev):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Namestite Python SDK**, ki se uporablja za nalaganje modela in zagon lokalne končne točke:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Usmerite Microsoft Agent Framework na lokalni model:**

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

> **Opomba:** Foundry Local ponuja končno točko **Chat Completions**, združljivo z OpenAI. Uporabite jo za lokalni razvoj in scenarije brez povezave. Za celoten nabor funkcij API-ja **Responses** (pogovori s stanjem itd.) uporabite Azure OpenAI ali projekt Microsoft Foundry.

## Dodatna nastavitev za lekcijo 8 (potek Grounding with Bing Search)

Vzorec pogojnega poteka dela v lekciji 8 uporablja **Grounding with Bing Search**. Zahteva ločen plačljiv vir Bing, povezan z vašim projektom Foundry, in uvedbo modela, ki podpira to orodje. Skrbnika projekta prosite, naj pripravi in poveže vir; uporabniki zvezka za vsakodnevno delo potrebujejo samo dovoljenje za uporabo obstoječe projektne povezave. Za trenutne korake nastavitve glejte [Ozemljevanje agentov z orodji Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Če nameravate zagnati vzorec, nastavite to spremenljivko v `.env`:

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `BING_CONNECTION_ID` | V projektu Foundry odprite **Connections**, izberite povezavo Bing Search in kopirajte njen polni ID projektne povezave. Glejte [vodnik za nastavitev Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Odpravljanje težav

### »Preverjanje pristnosti v najemniku ni uspelo« ali napake AADSTS

Preverite imenik projekta, nato zaženite `az login --tenant "<tenant-id>"` in znova izberite njegovo naročnino. Če ste nastavili `AZURE_TENANT_ID`, se mora ujemati. Dokončajte vse interaktivne pozive za večfaktorsko preverjanje pristnosti ali soglasje. Če napaka ne izgine, jo diagnosticirajte z določeno kodo AADSTS; ustvarjanje novega imenika ne omogoči dostopa do obstoječega projekta.

### Napaka 401 ali 403 PermissionDenied

**401** običajno pomeni, da storitev ni sprejela žetona: preverite vpis, najemnika, končno točko projekta in ciljno skupino žetona v razdelku [Preverjanje nastavitve](#verify-your-setup). **403** po uspešni pridobitvi žetona običajno pomeni, da vpisana identiteta nima vloge **Foundry User** v tem projektu. Pred ponovnim poskusom preverite dejansko dodelitev, obseg in čas propagacije. Uspešen neposreden klic modela Azure OpenAI ne dokazuje dostopa do Foundry Agent Service.

### Terminal deluje, zvezek pa ne

V VS Code z možnostjo **Select Kernel** izberite okolje Python, v katero ste namestili `requirements.txt`. Če niste prepričani, preverite `import sys; print(sys.executable)` v zvezku. Lokalni terminal, oddaljeno jedro in Codespace imajo lahko različne seje CLI-ja. Vpišite se v okolju, kjer se izvaja jedro, preverite, ali zastarele spremenljivke lupine preglasijo `.env`, znova zaženite jedro in ponovno izvedite kodo od prve celice. Račun Azure v VS Code se lahko razlikuje od `az account show`; ti zvezki namerno uporabljajo slednjega.

Če drug vzorec uporablja `DefaultAzureCredential`, lahko [njegova veriga poverilnic](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) pred CLI-jem izbere glavnega uporabnika storitve, identiteto upravljane storitve ali predpomnjeno identiteto VS Code, konfigurirano v okolju. Preverite, katera identiteta ima vlogo v projektu. Za lokalno vajo, ki temelji na CLI-ju, uporabite `AzureCliCredential`, namesto da dovoljenja dodelite nenamerno izbrani identiteti.

### Okno za vpis v sistem Windows ne deluje ali se ne more odpreti v oddaljenem okolju

Če pride do napake Windows Web Account Manager (WAM), poskusite z vpisom prek brskalnika: zaženite `az config set core.enable_broker_on_windows=false`, nato pa `az login --tenant "<tenant-id>"`. Za ponovno uporabo WAM nastavitev povrnite na `true`. V okolju Codespaces, prek SSH-ja ali v drugem okolju brez brskalnika zaženite `az login --tenant "<tenant-id>" --use-device-code` **v oddaljenem terminalu** in sledite navodilom. Glejte [interaktivni vpis v Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Napake pri preverjanju potrdila SSL v sistemu macOS

Če uporabljate macOS in naletite na napako, kot je:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

To je znana težava Pythona v sistemu macOS, pri kateri sistemska potrdila SSL niso samodejno zaupanja vredna. Poskusite naslednje rešitve po vrsti:

**Možnost 1: Zaženite skript Install Certificates za Python (priporočeno)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Možnost 2: Namestite in uporabite `truststore`**

```bash
pip install truststore
```

Nato dodajte naslednje na začetek zvezka ali skripta, preden izvedete kakršne koli omrežne klice:

```python
import truststore
truststore.inject_into_ssl()
```

## Ste obtičali?

Če imate pri izvajanju te nastavitve kakršne koli težave, se pridružite našemu <a href="https://discord.gg/kzRShWzttr" target="_blank">strežniku Azure AI Community Discord</a> ali <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ustvarite prijavo težave</a>.

## Naslednja lekcija

Zdaj ste pripravljeni za zagon kode v tem tečaju. Želimo vam veliko uspeha pri nadaljnjem spoznavanju sveta agentov umetne inteligence!

[Uvod v agente umetne inteligence in primere njihove uporabe](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->