# Postavljanje tečaja

## Uvod

U ovoj lekciji naučit ćete kako pokrenuti primjere koda iz ovog tečaja.

## Pridružite se drugim polaznicima i potražite pomoć

Prije nego što počnete klonirati svoj repozitorij, pridružite se [Discord kanalu AI Agents For Beginners](https://aka.ms/ai-agents/discord) kako biste dobili pomoć pri postavljanju, postavili pitanja o tečaju ili se povezali s drugim polaznicima.

## Klonirajte ili forkajte ovaj repozitorij

Za početak klonirajte ili forkajte GitHub repozitorij. Tako ćete dobiti vlastitu verziju materijala tečaja kako biste mogli pokretati, testirati i prilagođavati kod!

To možete učiniti klikom na poveznicu za <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forkanje repozitorija</a>

Sada biste na sljedećoj poveznici trebali imati vlastitu forkiranu verziju ovog tečaja:

![Forkirani repozitorij](../../../translated_images/hr/forked-repo.33f27ca1901baa6a.webp)

### Plitki klon (preporučeno za radionicu / Codespaces)

  >Puni repozitorij može biti velik (~3 GB) kada preuzmete cijelu povijest i sve datoteke. Ako samo sudjelujete u radionici ili vam treba samo nekoliko mapa s lekcijama, plitki klon (ili djelomični klon s odabranim mapama) preuzima mnogo manje podataka.

#### Brzi plitki klon — minimalna povijest, sve datoteke

Zamijenite `<your-username>` u naredbama u nastavku URL-om svojeg forka (ili URL-om izvornog repozitorija ako želite).

Za kloniranje samo najnovije povijesti commitova (malo preuzimanje):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Za kloniranje određene grane:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Djelomični (sparse) klon — minimalan broj blobova i samo odabrane mape

Ovo koristi djelomično kloniranje i sparse-checkout (zahtijeva Git 2.25+ i preporučuje se suvremena verzija Gita s podrškom za djelomično kloniranje):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Prijeđite u mapu repozitorija:

```bash
cd ai-agents-for-beginners
```

Zatim navedite koje mape želite (primjer u nastavku prikazuje dvije mape):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Nakon kloniranja i provjere datoteka, ako su vam potrebne samo datoteke i želite osloboditi prostor (bez povijesti Gita), izbrišite metapodatke repozitorija (💀nepovratno — izgubit ćete sve funkcionalnosti Gita):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Upotreba GitHub Codespacesa (preporučeno za izbjegavanje velikih lokalnih preuzimanja)

- Stvorite novi Codespace za ovaj repozitorij putem [sučelja GitHuba](https://github.com/codespaces).  

- U terminalu novostvorenog Codespacea pokrenite jednu od prethodnih naredbi za plitko/sparse kloniranje kako biste u radni prostor Codespacea preuzeli samo mape s lekcijama koje su vam potrebne.
- Neobavezno: nakon kloniranja unutar Codespacesa uklonite .git kako biste oslobodili dodatni prostor (pogledajte prethodne naredbe za uklanjanje).
- Napomena: Ako radije želite otvoriti repozitorij izravno u Codespacesu (bez dodatnog kloniranja), imajte na umu da će Codespaces izgraditi okruženje devcontainer i možda ipak dodijeliti više resursa nego što vam je potrebno.

#### Savjeti

- Uvijek zamijenite URL za kloniranje URL-om svojeg forka ako želite uređivati/stvarati commitove.
- Ako vam kasnije zatreba više povijesti ili datoteka, možete ih dohvatiti ili prilagoditi sparse-checkout tako da uključuje dodatne mape.

## Pokretanje koda

Ovaj tečaj nudi niz Jupyter bilježnica koje možete pokrenuti kako biste stekli praktično iskustvo u izgradnji AI agenata.

Foundry bilježnice koriste **Microsoft Agent Framework (MAF)**. `FoundryChatClient` šalje zahtjeve na **Responses API vašeg projekta u Foundryju**. Agent i njegovi Python alati izvode se u kernelu; pozivanje `as_agent()` ne objavljuje hostiranog agenta.

Upute u nastavku odnose se na `*-python-agent-framework.ipynb` bilježnice. Drugi Python primjeri, uključujući zasebne bilježnice za Azure OpenAI i lokalne modele, imaju vlastite preduvjete.

## Preduvjeti

- Python 3.12+
  - **NAPOMENA**: Ako nemate instaliran Python3.12, svakako ga instalirajte. Zatim stvorite svoj venv pomoću python3.12 kako biste osigurali instalaciju ispravnih verzija iz datoteke requirements.txt.
  
    >Primjer

    Stvorite direktorij za Python venv:

    ```bash
    python -m venv venv
    ```

    Zatim aktivirajte venv okruženje za:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Za primjere koda koji koriste .NET svakako instalirajte [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviju verziju. Zatim provjerite instaliranu verziju .NET SDK-a:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Potreban za autentifikaciju. Instalirajte ga putem [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Pretplata na Azure** — Za pristup uslugama Microsoft Foundry i Microsoft Foundry Agent Service.
- **Projekt u Microsoft Foundryju** — Projekt s implementiranim modelom (npr. `gpt-5-mini`). Pogledajte [1. korak](#step-1-create-a-microsoft-foundry-project) u nastavku.

Uključili smo `requirements.txt` datoteku u korijenski direktorij ovog repozitorija koja sadrži sve Python pakete potrebne za pokretanje primjera koda.

Možete ih instalirati pokretanjem sljedeće naredbe u terminalu u korijenskom direktoriju repozitorija:

```bash
pip install -r requirements.txt
```

Preporučujemo stvaranje virtualnog Python okruženja kako biste izbjegli sukobe i poteškoće.

## Postavljanje VSCodea

Provjerite koristite li ispravnu verziju Pythona u VSCodeu.

![slika](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Postavljanje usluga Microsoft Foundry i Microsoft Foundry Agent Service

### 1. korak: Stvorite projekt u Microsoft Foundryju

Za pokretanje bilježnica potreban vam je **projekt** u Microsoft Foundryju s implementiranim modelom. Ako već imate pristup takvom projektu, prijeđite na 2. korak. U suprotnom stvorite projekt u trenutačnom sučelju Microsoft Foundryja; čvorište nije potrebno.

1. Idite na [ai.azure.com](https://ai.azure.com) i prijavite se svojim Azure računom.
2. Odaberite **Create project** i slijedite upute za stvaranje projekta.
3. U projektu idite na **Build** → **Models**, odaberite podržani model i implementirajte ga.

### 2. korak: Dohvatite krajnju točku projekta i naziv implementacije modela

U svojem projektu na portalu Microsoft Foundry:

- **Krajnja točka projekta** — Idite na stranicu **Overview** i kopirajte URL krajnje točke.

![Niz za povezivanje s projektom](../../../translated_images/hr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Naziv implementacije modela** — Idite na **Build** → **Models**, odaberite implementirani model i zabilježite naziv njegove implementacije.

### 3. korak: Prijavite se u Azure pomoću `az login`

Pokrenite `az login` u terminalu **na računalu ili u Codespaceu na kojem se izvodi vaš Jupyter kernel**. Odaberite pretplatu koja sadrži projekt iz 1. koraka.

#### Osobni Microsoft računi

Osobni Microsoft račun (kao što su `@hotmail.com` ili `@outlook.com`) s besplatnom ili Azure pretplatom s plaćanjem po potrošnji može se koristiti za ove bilježnice. Radni ili školski račun ni novi tenant **nisu** potrebni. Vaša je pretplata već povezana s Microsoft Entra tenantom, koji se često naziva **Default Directory**. I dalje su vam potrebne dostupna implementacija modela i kvota; pozivi modela mogu uzrokovati troškove.

Na portalu Azure prijeđite u direktorij koji sadrži vašu pretplatu i kopirajte **Microsoft Entra ID → Overview → Tenant ID**. Ako je u CLI-ju već odabrana ispravna pretplata, `az account show --query tenantId -o tsv` vraća isti ID. Zamijenite rezervirana mjesta u nastavku (uključujući uglate zagrade):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Zašto `az login`?** Ove bilježnice koriste `AzureCliCredential` pa upotrebljavaju CLI identitet koji ste odabrali, a ne neki drugi račun spremljen u predmemoriji uređivača. API ključ modela nije potreban. U pravilu **ne** prosljeđujete `--scope`: SDK traži token za uslugu. Ako CLI izričito zatraži ponovnu prijavu za publiku Foundryja, upotrijebite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zadržite prefiks `https://` ispred vrijednosti.

#### Omogućite polazniku pristup projektu

Za pokretanje ovih bilježnica na postojećoj implementaciji upotrijebite ulogu **Foundry User** (prije **Azure AI User**) na **projektu u Foundryju**, ili ekvivalentne dozvole za podatkovnu razinu naslijeđene od nadređenog resursa. Ta uloga podržava izvođenje zaključivanja u projektu i izgradnju agenata. Dozvola za pregled ili upravljanje Azure resursom sama po sebi ne daje pristup podatkovnoj razini. Stvaranje projekta i implementacija modela u 1. koraku zasebni su administrativni zadaci.

U odjeljku projekta **Access control (IAM)**, provjerite pristup polaznika prije dodavanja uloge. Ako je potrebno, zamolite osobu koja ima dozvolu za dodjelu uloga u tom opsegu (primjerice osobu s ulogom **Owner** u tom opsegu) da pokrene sljedeću naredbu. Upotrijebite **ID korisničkog objekta polaznika u tenantu projekta**, a ne njegovu adresu e-pošte, ID tenanta ili ID pretplate. Polaznik ga može dobiti nakon prijave pomoću `az ad signed-in-user show --query id -o tsv`. Kopirajte puni Azure **ID resursa** (koji završava s `/accounts/<account>/projects/<project>`) iz svojstava projekta na portalu; to **nije** HTTPS krajnja točka.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ovo je stabilni ID uloge preporučen u dokumentaciji [Microsoft Learn: kontrola pristupa utemeljena na ulogama za Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Pričekajte nekoliko minuta da nova dodjela stupi na snagu.

### 4. korak: Stvorite svoju `.env` datoteku

Kopirajte primjer datoteke:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Otvorite `.env` i unesite ove dvije vrijednosti:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal Foundry → vaš projekt → stranica **Overview** s pregledom |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal Foundry → **Build** → **Models** → naziv implementacije vašeg implementiranog modela |
| `AZURE_TENANT_ID` (neobavezno) | Postavite na ID tenanta iz 3. koraka kako biste zahtjeve za token usmjerili na direktorij projekta. Ostavite nepostavljeno za upotrebu aktivnog direktorija CLI-ja. |

To je sve za većinu lekcija! Bilježnice će se automatski autentificirati putem vaše `az login` sesije.

### 5. korak: Instalirajte Python ovisnosti

```bash
pip install -r requirements.txt
```

Pokrenite ovo unutar virtualnog okruženja koje ste prethodno stvorili, a zatim odaberite to okruženje kao Jupyter kernel bilježnice.

### Provjerite svoje postavke

- [ ] Pokrenite `az account show` u okruženju kernela. Usporedite `tenantId` i pretplatu `id` s direktorijem i pretplatom prikazanima za projekt u Foundryju na portalu Azure.
- [ ] Pokrenite `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Vremenska oznaka znači da je Entra izdala token za Foundry; upit ne ispisuje sam token. Time se **ne** provjeravaju dozvole projekta.
- [ ] Otvorite Foundry resurs i projekt te pretplate. Usporedite njihov **Overview → Project endpoint** s vrijednošću `AZURE_AI_PROJECT_ENDPOINT` u svojoj datoteci `.env`, uključujući naziv glavnog računala računa i `/api/projects/<project-name>`. Provjerite naziv implementacije u tom istom projektu. Sam URL ne određuje pretplatu ni tenant.
- [ ] Nakon `az login`, `az account set` ili izmjene datoteke `.env` ponovno pokrenite Jupyter kernel, a zatim pokrenite bilježnicu od prve ćelije. Prethodna provjera provjerava konfiguraciju i dobivanje tokena; prvo pokretanje agenta provjerava pristup usluzi. Kada tražite pomoć, nemojte dijeliti tokene ni izlazne podatke računa bez uklonjenih osjetljivih podataka.

## Neobavezno postavljanje: Foundry IQ (Azure AI Search; lekcije 5 i 16)

Lekcije 5 i 16 prema zadanim postavkama koriste **bazu znanja u memoriji** Lekcija 5 nikada ne kontaktira uslugu Search. Lekcija 16 prelazi na postojeći indeks samo kada su **oba** `AZURE_SEARCH_SERVICE_ENDPOINT` i `AZURE_SEARCH_API_KEY` postavljena. Ona samo pretražuje indeks, stoga upotrijebite **ključ za upite**, a ne administratorski ključ. Pogledajte [preduvjete za lekciju 16](../16-deploying-scalable-agents/README.md#prerequisites) za polja indeksa.

Koraci za RBAC u nastavku odnose se na zasebni vodič za stvaranje indeksa i vaš vlastiti kod. Preskočite ih za bilježnice lekcija; oni ne omogućuju Search bez ključa u lekciji 16.

1. **Omogućite pristup utemeljen na ulogama** na svojoj usluzi pretraživanja:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Dodijelite si potrebne uloge** (stvaranje/učitavanje indeksa i izvršavanje upita):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Dodajte krajnju točku** u svoju `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → vaš resurs **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Za neobaveznu integraciju u lekciji 16: portal Azure → vaša usluga pretraživanja → **Settings** → **Keys** → **Manage query keys** |

> **Zašto bez ključa?** Administratorski ključevi daju puni pristup za pisanje vašoj usluzi pretraživanja i mogu procuriti putem `.env` datoteka. Uz RBAC se umjesto toga koristi vaš `az login` identitet — isti obrazac Entra ID-a bez ključa koji koriste bilježnice tečaja (putem `AzureCliCredential` / `DefaultAzureCredential`). Pogledajte [Povezivanje s Azure AI Searchom pomoću uloga](https://learn.microsoft.com/azure/search/search-security-rbac).

Pogledajte [vodič za postavljanje Azure AI Searcha](./AzureSearch.md) za potpune primjere stvaranja indeksa u Pythonu i .NET-u.

## Dodatno postavljanje za bilježnice koje izravno pozivaju Azure OpenAI

Varijanta Azure OpenAI u lekciji 2 i bilježnica sa sistemskom porukom u lekciji 6 pozivaju **Azure OpenAI** izravno, umjesto preko projekta Foundry. Sljedeće varijable postavite samo za primjere koji ih koriste; nisu obavezne za `*-python-agent-framework.ipynb`.

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal Azure → vaš resurs **Azure OpenAI** → **Keys and Endpoint** → Endpoint (npr. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Naziv implementiranog modela (npr. `gpt-5-mini`) koji podržava Responses API |
| `AZURE_OPENAI_API_KEY` | Neobavezno — samo ako upotrebljavate provjeru autentičnosti pomoću ključa umjesto `az login` / Entra ID |

> Responses API upotrebljava stabilnu krajnju točku `/openai/v1/`, pa nije potreban `api-version`. Prijavite se pomoću `az login` da biste koristili provjeru autentičnosti Entra ID bez ključa.

## Alternativni davatelj usluga: MiniMax (kompatibilan s OpenAI-jem)

[MiniMax](https://platform.minimaxi.com/) pruža modele velikog konteksta (do 204K tokena) putem API-ja kompatibilnog s OpenAI-jem. Budući da `OpenAIChatClient` okvira Microsoft Agent Framework radi s bilo kojom krajnjom točkom kompatibilnom s OpenAI-jem, MiniMax možete upotrijebiti kao izravnu zamjenu za lekcije koje upotrebljavaju `OpenAIChatClient`.

Dodajte ove varijable u datoteku `.env`:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Upotrijebite `https://api.minimax.io/v1` (zadana vrijednost) |
| `MINIMAX_MODEL_ID` | Naziv modela za upotrebu (npr. `MiniMax-M3`) |

**Primjeri modela**: `MiniMax-M3` (preporučeno), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (brži odgovori). Nazivi i dostupnost modela mogu se s vremenom promijeniti, a pristup određenom modelu može ovisiti o vašem računu.

Primjeri koda koji upotrebljavaju `OpenAIChatClient` (npr. tijek rada rezervacije hotela u lekciji 14) automatski će otkriti i upotrijebiti vašu konfiguraciju MiniMax kada postavite `MINIMAX_API_KEY`.

## Alternativni davatelj usluga: Novita AI (kompatibilan s OpenAI-jem)

[Novita AI](https://novita.ai/llm-api) pruža API kompatibilan s OpenAI-jem za modele otvorenog koda i najsuvremenije LLM-ove (DeepSeek, Llama, Qwen i druge). Budući da `OpenAIChatClient` okvira Microsoft Agent Framework radi s bilo kojom krajnjom točkom kompatibilnom s OpenAI-jem, Novita AI možete upotrijebiti kao izravnu zamjenu za Azure OpenAI ili OpenAI.

Dodajte ove varijable u datoteku `.env`:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Upotrijebite `https://api.novita.ai/openai/v1` (zadana vrijednost) |
| `NOVITA_MODEL_ID` | Naziv modela za upotrebu (npr. `moonshotai/kimi-k3`) |

**Primjeri modela**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI ugošćuje i mnoge druge obitelji modela otvorenog koda (Llama, Qwen, GLM i druge) — na [stranici s bibliotekom modela Novita AI](https://novita.ai/llm-api) provjerite trenutačni popis dostupnih modela i njihove ID-jeve.

Trenutačni primjeri ne upotrebljavaju automatski varijable `NOVITA_*`. Da biste upotrijebili Novita AI, izričito proslijedite te vrijednosti prilikom stvaranja `OpenAIChatClient` u primjeru koji pokrećete.

## Alternativni davatelj usluga: Foundry Local (pokretanje modela na uređaju)

[Foundry Local](https://foundrylocal.ai) lagano je okruženje za izvođenje koje preuzima, upravlja jezičnim modelima i poslužuje ih **u potpunosti na vašem računalu** putem API-ja kompatibilnog s OpenAI-jem — bez potrebe za oblakom.

Budući da `OpenAIChatClient` okvira Microsoft Agent Framework radi s bilo kojom krajnjom točkom kompatibilnom s OpenAI-jem, Foundry Local izravna je lokalna zamjena za Azure OpenAI.

**1. Instalirajte Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Preuzmite i pokrenite model** (time se pokreće i lokalna usluga):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Instalirajte Python SDK** koji se upotrebljava za učitavanje modela i pokretanje lokalne krajnje točke:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Usmjerite Microsoft Agent Framework na svoj lokalni model:**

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

> **Napomena:** Foundry Local izlaže krajnju točku **Chat Completions** kompatibilnu s OpenAI-jem. Upotrijebite je za lokalni razvoj i scenarije izvan mreže. Za potpuni skup značajki **Responses API-ja** (razgovori sa stanjem itd.) upotrijebite Azure OpenAI ili projekt Microsoft Foundry.

## Dodatno postavljanje za lekciju 8 (tijek rada Bing Grounding)

Primjer uvjetnog tijeka rada u lekciji 8 upotrebljava **Grounding with Bing Search**. Potreban je zaseban Bingov resurs koji se naplaćuje i povezuje s projektom Foundry, kao i implementacija modela koja podržava taj alat. Zatražite od administratora projekta da dodijeli resurs i poveže ga; korisnicima bilježnica za svakodnevni rad potrebna je samo dozvola za upotrebu postojeće veze s projektom. Trenutačne korake postavljanja potražite u članku [Utemeljivanje agenata pomoću alata Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Postavite ovu varijablu u `.env` ako planirate pokrenuti primjer:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `BING_CONNECTION_ID` | U projektu Foundry otvorite **Connections**, odaberite vezu Bing Search i kopirajte njezin puni ID veze s projektom. Pogledajte [vodič za postavljanje Bing Searcha](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Otklanjanje poteškoća

### „Provjera autentičnosti nije uspjela za klijenta” ili pogreške AADSTS

Provjerite direktorij projekta, zatim pokrenite `az login --tenant "<tenant-id>"` i ponovno odaberite njegovu pretplatu. Ako ste postavili `AZURE_TENANT_ID`, mora odgovarati. Dovršite sve interaktivne upite za MFA ili pristanak. Ako se pogreška nastavi pojavljivati, dijagnosticirajte je pomoću određenog koda AADSTS; stvaranjem novog direktorija nećete dobiti pristup postojećem projektu.

### 401 ili 403 PermissionDenied

**401** obično znači da usluga nije prihvatila token: provjerite prijavu, klijenta, krajnju točku projekta i ciljnu publiku tokena u odjeljku [Provjera postavljanja](#verify-your-setup). **403** nakon uspješnog dohvaćanja tokena obično znači da prijavljeni principal nema ulogu **Foundry User** u tom projektu. Prije ponovnog pokušaja provjerite efektivnu dodjelu, opseg i vrijeme propagacije. Uspješan izravan poziv modela Azure OpenAI ne dokazuje pristup usluzi Foundry Agent Service.

### Terminal radi, ali bilježnica ne

U VS Codeu upotrijebite **Select Kernel** da biste odabrali Pythonovo okruženje u kojem ste instalirali `requirements.txt`. Ako niste sigurni, provjerite `import sys; print(sys.executable)` u bilježnici. Lokalni terminal, udaljena jezgra i Codespace mogu imati različite CLI sesije. Prijavite se ondje gdje se izvršava jezgra, provjerite nadjačavaju li zastarjele varijable ljuske `.env`, ponovno pokrenite jezgru i pokrenite sve ispočetka od prve ćelije. Račun Azure u VS Codeu može se razlikovati od `az account show`; ove bilježnice namjerno upotrebljavaju potonje.

Ako neki drugi primjer upotrebljava `DefaultAzureCredential`, [njegov lanac vjerodajnica](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) može odabrati glavni servis konfiguriran u okruženju, upravljani identitet ili predmemorirani identitet VS Codea prije CLI-ja. Provjerite koji identitet ima ulogu u projektu. Za lokalnu vježbu koja se temelji na CLI-ju upotrijebite `AzureCliCredential` umjesto dodjeljivanja dozvola nenamjeravanom identitetu.

### Prozor za prijavu ne radi u sustavu Windows ili se ne može otvoriti na daljinu

U slučaju pogreške sustava Windows Web Account Manager (WAM) pokušajte se prijaviti putem preglednika: pokrenite `az config set core.enable_broker_on_windows=false`, a zatim `az login --tenant "<tenant-id>"`. Vratite opciju na `true` da biste ponovno omogućili WAM. Za Codespaces, SSH ili drugo okruženje bez preglednika pokrenite `az login --tenant "<tenant-id>" --use-device-code` **u udaljenom terminalu** i slijedite upute. Pogledajte [interaktivnu prijavu u Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Pogreške provjere SSL certifikata u sustavu macOS

Ako koristite macOS i naiđete na pogrešku poput ove:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ovo je poznati problem s Pythonom u sustavu macOS, gdje se sistemski SSL certifikati ne smatraju automatski pouzdanima. Isprobajte sljedeća rješenja navedenim redoslijedom:

**1. mogućnost: Pokrenite Pythonovu skriptu Install Certificates (preporučeno)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2. mogućnost: Instalirajte i upotrijebite `truststore`**

```bash
pip install truststore
```

Zatim dodajte sljedeće na početak bilježnice ili skripte prije bilo kakvih mrežnih poziva:

```python
import truststore
truststore.inject_into_ssl()
```

## Zapeli ste?

Ako naiđete na poteškoće pri pokretanju ovog postavljanja, pridružite nam se na <a href="https://discord.gg/kzRShWzttr" target="_blank">Discordu zajednice Azure AI</a> ili <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">prijavite problem</a>.

## Sljedeća lekcija

Sada ste spremni pokrenuti kod za ovaj tečaj. Želimo vam ugodno učenje o svijetu AI agenata!

[Uvod u AI agente i slučajeve njihove upotrebe](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->