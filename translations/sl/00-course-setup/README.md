# Priprava tečaja

## Uvod

V tej lekciji bomo pokazali, kako zagnati vzorčno kodo tega tečaja.

## Pridružite se drugim udeležencem in poiščite pomoč

Preden začnete klonirati svoj repozitorij, se pridružite kanalu [AI Agents For Beginners Discord](https://aka.ms/ai-agents/discord) kjer lahko poiščete pomoč pri nastavitvah, zastavite vprašanja o tečaju ali se povežete z drugimi udeleženci.

## Klonirajte ali razvejite ta repozitorij

Za začetek klonirajte ali razvejite repozitorij GitHub. Tako boste ustvarili svojo različico gradiva tečaja, v kateri boste lahko zagnali, preizkusili in prilagodili kodo!

To lahko storite tako, da kliknete povezavo za <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">razvejitev repozitorija</a>

Zdaj bi morali imeti svojo razvejano različico tega tečaja na naslednji povezavi:

![Razvejeni repozitorij](../../../translated_images/sl/forked-repo.33f27ca1901baa6a.webp)

### Plitvo kloniranje (priporočeno za delavnico / Codespaces)

  >Celoten repozitorij je lahko velik (~3 GB) če prenesete celotno zgodovino in vse datoteke. Če se udeležujete samo delavnice ali potrebujete le nekaj map z lekcijami, bo plitvo kloniranje (ali redko kloniranje) preneslo precej manj podatkov.

#### Hitro plitvo kloniranje — minimalna zgodovina, vse datoteke

V spodnjih ukazih zamenjajte `<your-username>` z URL-jem svojega razvejenega repozitorija (ali z URL-jem izvornega repozitorija, če vam to bolj ustreza).

Če želite klonirati samo zgodovino zadnje objave (majhen prenos):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Če želite klonirati določeno vejo:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delno (redko) kloniranje — minimalne vsebine in samo izbrane mape

Ta način uporablja delno kloniranje in sparse-checkout (zahteva Git 2.25+; priporočamo sodobno različico Gita s podporo za delno kloniranje):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pomaknite se v mapo repozitorija:

```bash
cd ai-agents-for-beginners
```

Nato določite, katere mape želite (spodnji primer prikazuje dve mapi):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Ko klonirate in preverite datoteke, lahko izbrišete metapodatke repozitorija, če potrebujete samo datoteke in želite sprostiti prostor (brez zgodovine Gita), (💀 nepovratno — izgubili boste vso funkcionalnost Gita):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Uporaba GitHub Codespaces (priporočeno, da se izognete velikim lokalnim prenosom)

- Ustvarite nov Codespace za ta repozitorij prek [uporabniškega vmesnika GitHub](https://github.com/codespaces).  

- V terminalu novo ustvarjenega okolja Codespace zaženite enega od zgornjih ukazov za plitvo ali redko/kloniranje, da v delovni prostor Codespace prenesete samo mape z lekcijami, ki jih potrebujete.
- Izbirno: po kloniranju v okolju Codespaces odstranite .git, da sprostite dodaten prostor (glejte zgornje ukaze za odstranitev).
- Opomba: če želite repozitorij odpreti neposredno v okolju Codespaces (brez dodatnega kloniranja), upoštevajte, da bo Codespaces ustvaril okolje devcontainer in morda vseeno pripravil več, kot potrebujete.

#### Namigi

- Če želite urejati in objavljati spremembe/vedno zamenjajte URL za kloniranje z URL-jem svojega razvejenega repozitorija.
- Če pozneje potrebujete več zgodovine ali datotek, jih lahko pridobite ali prilagodite sparse-checkout, da vključuje dodatne mape.

## Zagon kode

Ta tečaj ponuja zbirko zvezkov Jupyter, s katerimi lahko praktično preizkusite ustvarjanje agentov umetne inteligence.

Zvezki Foundry uporabljajo **Microsoft Agent Framework (MAF)**. `FoundryChatClient` pošilja zahteve v **Responses API v vašem projektu Foundry**. Agent in njegova orodja Python se izvajajo v jedru; klic `as_agent()` ne objavi gostovanega agenta.

Spodnja navodila veljajo za `*-python-agent-framework.ipynb` zvezke. Drugi vzorci Python, vključno z ločenimi zvezki za Azure OpenAI in lokalne modele, imajo svoje predpogoje.

## Zahteve

- Python 3.12+
  - **OPOMBA**: Če Python 3.12 še ni nameščen, ga namestite. Nato ustvarite svoje okolje venv z ukazom python3.12, da zagotovite namestitev ustreznih različic iz datoteke requirements.txt.
  
    >Primer

    Ustvarite mapo za navidezno okolje Python:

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

- .NET 10+: Za vzorčno kodo, ki uporablja .NET, namestite [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejšo različico. Nato preverite nameščeno različico .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Potreben za preverjanje pristnosti. Namestite ga z [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Naročnina Azure** — Za dostop do Microsoft Foundry in Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — Projekt z uvedenim modelom (npr. `gpt-5-mini`). Glejte [1. korak](#step-1-create-a-microsoft-foundry-project) spodaj.

Vključili smo `requirements.txt` datoteko v korenski mapi tega repozitorija, ki vsebuje vse pakete Python, potrebne za zagon vzorčne kode.

Namestite jih tako, da v terminalu v korenski mapi repozitorija zaženete naslednji ukaz:

```bash
pip install -r requirements.txt
```

Priporočamo, da ustvarite navidezno okolje Python, da se izognete sporom in težavam.

## Nastavitev VSCode

Prepričajte se, da v VSCode uporabljate ustrezno različico Pythona.

![slika](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Nastavitev Microsoft Foundry in Microsoft Foundry Agent Service

### 1. korak: Ustvarite projekt Microsoft Foundry

Za zagon zvezkov potrebujete **projekt** Microsoft Foundry z uvedenim modelom. Če že imate dostop do takega projekta, preskočite na 2. korak. V nasprotnem primeru ustvarite projekt v trenutni izkušnji Microsoft Foundry; hub ni potreben.

1. Obiščite [ai.azure.com](https://ai.azure.com) in se vpišite z računom Azure.
2. Izberite **Ustvari projekt** in sledite navodilom za ustvarjanje projekta.
3. V projektu pojdite na **Build** → **Models**, izberite podprt model in ga uvedite.

### 2. korak: Pridobite končno točko projekta in ime uvedbe modela

V projektu na portalu Microsoft Foundry:

- **Končna točka projekta** — Pojdite na stran **Pregled** in kopirajte URL končne točke.

![Niz povezave projekta](../../../translated_images/sl/project-endpoint.8cf04c9975bbfbf1.webp)

- **Ime uvedbe modela** — Pojdite na **Build** → **Models**, izberite uvedeni model in si zabeležite njegovo ime uvedbe.

### 3. korak: Vpišite se v Azure z ukazom `az login`

Zaženite `az login` v terminalu **v računalniku ali okolju Codespace, v katerem se izvaja jedro Jupyter**. Izberite naročnino, ki vsebuje projekt iz 1. koraka.

#### Osebni Microsoftovi računi

Osebni Microsoftov račun (na primer `@hotmail.com` ali `@outlook.com`) z brezplačno naročnino Azure ali naročnino s plačilom po porabi lahko uporablja te zvezke. Ne **potrebujete** službenega ali šolskega računa oziroma novega najemnika. Vaša naročnina je že povezana z najemnikom Microsoft Entra, ki se pogosto imenuje **Privzeti imenik**. Še vedno potrebujete razpoložljivo uvedbo modela in kvoto; klici modela lahko povzročijo stroške.

Na portalu Azure preklopite na imenik, ki vsebuje vašo naročnino, in kopirajte **Microsoft Entra ID → Pregled → ID najemnika**. Če je v CLI že izbrana prava naročnina, `az account show --query tenantId -o tsv` vrne isti ID. Spodaj zamenjajte nadomestne oznake (vključno z lomljenimi oklepaji):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Zakaj `az login`?** Ti zvezki uporabljajo `AzureCliCredential` in zato identiteto CLI, ki ste jo izbrali, ne pa drugega računa, shranjenega v urejevalniku. Ključ API-ja modela ni potreben. Običajno **ne** posredujete `--scope`: SDK zahteva žeton za storitev. Če vas CLI izrecno pozove, da se znova vpišete za občinstvo Foundry, uporabite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Ohranite predpono `https://` .

#### Omogočite udeležencu dostop do projekta

Če želite te zvezke zagnati z obstoječo uvedbo, uporabite vlogo **Foundry User** (prej imenovano **Azure AI User**) v **projektu Foundry**, ali enakovredna dovoljenja za podatkovno ravnino, podedovana iz nadrejenega vira. Ta vloga omogoča sklepanje v projektu in ustvarjanje agentov. Dovoljenje za ogled ali upravljanje vira Azure samo po sebi ne omogoča dostopa do podatkovne ravnine. Ustvarjanje projekta in uvedba modela v 1. koraku sta ločeni skrbniški opravili.

V razdelku projekta **Nadzor dostopa (IAM)**, preverite dostop udeleženca, preden dodate vlogo. Po potrebi prosite osebo z dovoljenjem za dodeljevanje vlog na tem obsegu (na primer **Lastnik** na tem obsegu) za zagon naslednjega ukaza. Uporabite **ID uporabniškega objekta udeleženca v najemniku projekta**, in ne njegovega e-poštnega naslova, ID-ja najemnika ali ID-ja naročnine. Udeleženec ga lahko pridobi po vpisu z ukazom `az ad signed-in-user show --query id -o tsv`. Kopirajte celoten Azure **ID vira** (ki se konča z `/accounts/<account>/projects/<project>`) iz lastnosti vira na portalu; to **ni** končna točka HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

To je stabilni ID vloge, priporočen v viru [Microsoft Learn: nadzor dostopa na podlagi vlog za Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Upoštevajte, da lahko traja nekaj minut, da nova dodelitev začne veljati.

### 4. korak: Ustvarite datoteko `.env` File

Kopirajte primer datoteke:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Odprite `.env` in izpolnite ti dve vrednosti:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal Foundry → vaš projekt → stran **Pregled** stran |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal Foundry → **Build** → **Models** → ime uvedbe uvedenega modela |
| `AZURE_TENANT_ID` (izbirno) | Nastavite ID najemnika iz 3. koraka, da bodo zahteve za žeton usmerjene v imenik projekta. Če vrednosti ne nastavite, bo uporabljen aktivni imenik CLI. |

To zadostuje za večino lekcij! Zvezki bodo samodejno preverili pristnost prek vaše seje `az login` .

### 5. korak: Namestite odvisnosti Pythona

```bash
pip install -r requirements.txt
```

To zaženite v prej ustvarjenem navideznem okolju, nato pa to okolje izberite kot jedro Jupyter za zvezek.

### Preverite nastavitev

- [ ] Zaženite `az account show` v okolju jedra. Preverite, ali se `tenantId` in naročnina `id` ujemata z imenikom in naročnino, prikazanima za projekt Foundry na portalu Azure.
- [ ] Zaženite `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Časovni žig pomeni, da je Entra izdal žeton Foundry; poizvedba ne izpiše samega žetona. To **ne** preveri dovoljenj za projekt.
- [ ] Odprite vir Foundry in projekt te naročnine. Primerjajte njuno vrednost **Pregled → Končna točka projekta** z vrednostjo `AZURE_AI_PROJECT_ENDPOINT` v vašem `.env`, vključno z imenom gostitelja računa in `/api/projects/<project-name>`. Preverite ime uvedbe v istem projektu. Sam URL ne določa naročnine ali najemnika.
- [ ] Po spremembi `az login`, `az account set` ali `.env` urejanju znova zaženite jedro Jupyter in nato zaženite zvezek od prve celice. Predhodna preverjanja preverijo konfiguracijo in pridobitev žetona; prvi zagon agenta preveri dostop do storitve. Ko prosite za pomoč, ne delite žetonov ali neanonimiziranega izpisa računa.

## Izbirna nastavitev: Foundry IQ (Azure AI Search; lekciji 5 in 16)

Lekciji 5 in 16 privzeto uporabljata **bazo znanja v pomnilniku** Lekcija 5 nikoli ne vzpostavi povezave s storitvijo Search. Lekcija 16 preklopi na obstoječi indeks samo, če sta nastavljeni **obe** `AZURE_SEARCH_SERVICE_ENDPOINT` in `AZURE_SEARCH_API_KEY` spremenljivki. Indeks samo poizveduje, zato uporabite **ključ za poizvedbe**, in ne skrbniškega ključa. Glejte [predpogoje za lekcijo 16](../16-deploying-scalable-agents/README.md#prerequisites) za polja indeksa.

Spodnji koraki RBAC veljajo za ločena navodila za ustvarjanje indeksa in vašo lastno kodo. Za zvezke lekcij jih preskočite; ne omogočajo dostopa do Search brez ključa v lekciji 16.

1. **Omogočite dostop na podlagi vlog** v storitvi iskanja:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Dodelite si zahtevane vloge** (ustvarjanje/nalaganje indeksov in poizvedovanje):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Dodajte končno točko** v svojo `.env` datoteko:

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → vaš vir **Azure AI Search** → vir → **Pregled** → URL |
| `AZURE_SEARCH_API_KEY` | Za izbirno integracijo z lekcijo 16: Portal Azure → vaša storitev iskanja → **Nastavitve** → **Ključi** → **Upravljanje ključev za poizvedbe** |

> **Zakaj brez ključa?** Skrbniški ključi omogočajo poln dostop za pisanje v vašo storitev iskanja in lahko uidejo prek datotek `.env` . Pri RBAC se namesto tega uporabi vaša `az login` identiteta — enak vzorec Entra ID brez ključev, kot ga uporabljajo zvezki tečaja (prek `AzureCliCredential` / `DefaultAzureCredential`). Glejte [Vzpostavljanje povezave z Azure AI Search z vlogami](https://learn.microsoft.com/azure/search/search-security-rbac).

Za [celoten vodnik za nastavitev Azure AI Search](./AzureSearch.md) z vzorci za ustvarjanje indeksov v Pythonu in .NET.

## Dodatna nastavitev za zvezke, ki neposredno kličejo Azure OpenAI

Različica Azure OpenAI v lekciji 2 in zvezek s sistemskim sporočilom v lekciji 6 kličeta **Azure OpenAI** neposredno namesto prek projekta Foundry. Naslednje spremenljivke nastavite samo za vzorce, ki jih uporabljajo; za `*-python-agent-framework.ipynb`.

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal Azure → vaš **Azure OpenAI** vir → **Ključi in končna točka** → Končna točka (npr. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Ime nameščenega modela (npr. `gpt-5-mini`) ki podpira Responses API |
| `AZURE_OPENAI_API_KEY` | Izbirno — samo če namesto `az login` / Entra ID |

> API Responses uporablja stabilno `/openai/v1/` končno točko, zato `api-version` ni potrebno. Prijavite se z `az login` za uporabo preverjanja pristnosti Entra ID brez ključa.

## Alternativni ponudnik: MiniMax (Združljivo z OpenAI)

[MiniMax](https://platform.minimaxi.com/) ponuja modele z velikim kontekstnim oknom (do 204K žetonov) prek API-ja, združljivega z OpenAI. Ker `OpenAIChatClient` deluje s katero koli končno točko, združljivo z OpenAI, lahko MiniMax uporabite kot neposredno zamenjavo v lekcijah, ki uporabljajo `OpenAIChatClient`.

Te spremenljivke dodajte v svojo `.env` datoteko:

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → Ključi API |
| `MINIMAX_BASE_URL` | Uporabite `https://api.minimax.io/v1` (privzeto vrednost) |
| `MINIMAX_MODEL_ID` | Ime modela za uporabo (npr. `MiniMax-M3`) |

**Primeri modelov**: `MiniMax-M3` (priporočeni), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (hitrejši odzivi). Imena modelov in njihova razpoložljivost se lahko sčasoma spreminjajo, dostop do določenega modela pa je lahko odvisen od vašega računa.

Vzorci kode, ki uporabljajo `OpenAIChatClient` (npr. potek hotelske rezervacije v lekciji 14) bodo samodejno zaznali in uporabili vašo konfiguracijo MiniMax, ko bo `MINIMAX_API_KEY` nastavljena.

## Alternativni ponudnik: Novita AI (Združljivo z OpenAI)

[Novita AI](https://novita.ai/llm-api) ponuja API, združljiv z OpenAI, za odprtokodne in najsodobnejše LLM-je (DeepSeek, Llama, Qwen in drugi). Ker ogrodje Microsoft Agent Framework `OpenAIChatClient` deluje s katero koli končno točko, združljivo z OpenAI, lahko Novita AI uporabite kot neposredno zamenjavo za Azure OpenAI ali OpenAI.

Te spremenljivke dodajte v svojo `.env` datoteko:

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `NOVITA_API_KEY` | [Nadzorna plošča Novita AI](https://novita.ai/settings/key-management) → Ključi API |
| `NOVITA_BASE_URL` | Uporabite `https://api.novita.ai/openai/v1` (privzeto vrednost) |
| `NOVITA_MODEL_ID` | Ime modela za uporabo (npr. `moonshotai/kimi-k3`) |

**Primeri modelov**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI gosti tudi številne druge družine odprtokodnih modelov (Llama, Qwen, GLM in drugi) — aktualni seznam [Knjižnica modelov Novita AI](https://novita.ai/llm-api) razpoložljivih modelov in njihovih ID-jev modelov.

Trenutni vzorci ne uporabljajo samodejno `NOVITA_*` spremenljivk. Če želite uporabljati Novita AI, te vrednosti izrecno posredujte pri ustvarjanju `OpenAIChatClient` v vzorcu, ki ga izvajate.

## Alternativni ponudnik: Foundry Local (Zagon modelov v napravi)

[Foundry Local](https://foundrylocal.ai) je lahek izvajalnik, ki prenaša, upravlja in streže jezikovne modele **v celoti v vašem računalniku** prek API-ja, združljivega z OpenAI — brez potrebe po oblaku.

Ker ogrodje Microsoft Agent Framework `OpenAIChatClient` deluje s katero koli končno točko, združljivo z OpenAI, je Foundry Local neposredna lokalna alternativa Azure OpenAI.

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

**3. Namestite Python SDK** za nalaganje modela in zagon lokalne končne točke:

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

> **Opomba:** Foundry Local izpostavlja končno točko, združljivo z OpenAI, za **Chat Completions** . Uporabljajte jo za lokalni razvoj in scenarije brez povezave. Za celoten nabor funkcij API-ja **Responses API** in (pogovori s stanjem itd.), uporabite Azure OpenAI ali projekt Microsoft Foundry.

## Dodatna nastavitev za lekcijo 8 (Potek dela z Bing Grounding)

Vzorec pogojnega poteka dela v lekciji 8 uporablja funkcijo **Grounding z iskanjem Bing**. Zahteva ločen, plačljiv vir Bing, povezan z vašim projektom Foundry, ter namestitev modela, ki podpira to orodje. Prosite skrbnika projekta, naj zagotovi in poveže vir; uporabniki zvezka, ki ga uporabljajo vsak dan, potrebujejo le dovoljenje za uporabo obstoječe povezave projekta. Glejte [Agenti Grounding z orodji Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) za aktualna navodila za nastavitev.

To spremenljivko nastavite v `.env` če nameravate zagnati vzorec:

| Spremenljivka | Kje jo najdete |
|----------|-----------------|
| `BING_CONNECTION_ID` | V projektu Foundry odprite **Povezave**, izberite povezavo Bing Search in kopirajte njen celoten ID povezave projekta. Glejte [vodnik za nastavitev Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Odpravljanje težav

### »Preverjanje pristnosti zoper najemnika ni uspelo« ali napake AADSTS

Preverite imenik projekta, nato zaženite `az login --tenant "<tenant-id>"` in znova izberite njegovo naročnino. Če ste nastavili `AZURE_TENANT_ID`, se mora ujemati. Dokončajte vse interaktivne pozive za MFA ali soglasje. Če se napaka ponavlja, jo diagnosticirajte z določeno kodo AADSTS; ustvarjanje novega imenika ne podeli dostopa do obstoječega projekta.

### Napaka 401 ali 403 PermissionDenied

Napaka **401** običajno pomeni, da storitev ni sprejela žetona: preverite prijavo, najemnika, končno točko projekta in ciljno skupino žetona v razdelku [Preverite nastavitev](#verify-your-setup). Napaka **403** po uspešni pridobitvi žetona običajno pomeni, da prijavljeni principal nima vloge **Foundry User** v tem projektu. Pred ponovnim poskusom preverite dejansko dodelitev, obseg in čas razširitve spremembe. Uspešen neposreden klic modela Azure OpenAI ne dokazuje dostopa do storitve Foundry Agent Service.

### Terminal deluje, zvezek pa ne

V VS Code uporabite možnost **Izberi jedro** za izbiro okolja Python, v katerega ste namestili `requirements.txt`. Če niste prepričani, preverite `import sys; print(sys.executable)` v zvezku. Lokalni terminal, oddaljeno jedro in Codespace imajo lahko vsak svojo sejo CLI. Prijavite se tam, kjer se izvaja jedro, preverite, ali zastarele spremenljivke lupine preglasijo `.env`, znova zaženite jedro in ponovno zaženite vse od prve celice. Račun Azure v VS Code se lahko razlikuje od `az account show`; ti zvezki namenoma uporabljajo slednjega.

Če drug vzorec uporablja `DefaultAzureCredential`, [njegova veriga poverilnic](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) lahko pred CLI izbere glavno storitveno ime, konfigurirano v okolju, upravljano identiteto ali predpomnjeno identiteto VS Code. Preverite, katera identiteta ima vlogo v projektu. `AzureCliCredential` za lokalno vajo, ki temelji na CLI, namesto da dovoljenja dodelite nenamerni identiteti.

### Okno za prijavo v sistemu Windows ne deluje ali se ne odpre na daljavo

Pri napaki Windows Web Account Manager (WAM) poskusite prijavo prek brskalnika: zaženite `az config set core.enable_broker_on_windows=false`, nato `az login --tenant "<tenant-id>"`. Možnost znova nastavite na `true` za ponovno vzpostavitev WAM. V okolju Codespaces, SSH ali drugem okolju brez brskalnika zaženite `az login --tenant "<tenant-id>" --use-device-code` **v oddaljenem terminalu** in sledite navodilom. Glejte [interaktivno prijavo Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Napake pri preverjanju potrdila SSL v macOS

Če uporabljate macOS in naletite na napako, kot je:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

To je znana težava s Pythonom v macOS, pri kateri sistemska potrdila SSL niso samodejno zaupanja vredna. Poskusite naslednje rešitve po vrsti:

**Možnost 1: Zaženite Pythonov skript Install Certificates (priporočeno)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Možnost 2: Namestite in uporabite `truststore`**

```bash
pip install truststore
```

Nato dodajte naslednje na vrh zvezka ali skripta, preden izvedete kakršne koli omrežne klice:

```python
import truststore
truststore.inject_into_ssl()
```

## Ste obtičali?

Če imate težave pri izvajanju te nastavitve, se oglasite na našem <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> ali <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">prijavite težavo</a>.

## Naslednja lekcija

Zdaj ste pripravljeni zagnati kodo tega tečaja. Želimo vam veliko veselja pri nadaljnjem spoznavanju sveta agentov UI! 

[Uvod v agente UI in primere uporabe agentov](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->