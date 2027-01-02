# Postavljanje tečaja

## Uvod

U ovoj ćemo lekciji pokazati kako pokrenuti primjere koda iz ovog tečaja.

## Povežite se s drugim polaznicima i zatražite pomoć

Prije nego što počnete klonirati svoj repozitorij, pridružite se kanalu [Discord kanal AI Agents For Beginners](https://aka.ms/ai-agents/discord) kako biste dobili pomoć pri postavljanju, postavili pitanja o tečaju ili se povezali s drugim polaznicima.

## Klonirajte ili račvanjem stvorite kopiju ovog repozitorija

Za početak klonirajte repozitorij na GitHubu ili račvanjem stvorite njegovu kopiju. Tako ćete dobiti vlastitu verziju materijala tečaja koju možete pokrenuti, testirati i prilagoditi!

To možete učiniti klikom na poveznicu za <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">stvaranje račvanja repozitorija</a>

Sada biste trebali imati vlastitu kopiju ovog tečaja na sljedećoj poveznici:

![Razgranati repozitorij](../../../translated_images/hr/forked-repo.33f27ca1901baa6a.webp)

### Plitko kloniranje (preporučeno za radionicu / Codespaces)

  >Cijeli repozitorij može biti velik (~3 GB) ako preuzmete cijelu povijest i sve datoteke. Ako sudjelujete samo na radionici ili vam treba samo nekoliko mapa s lekcijama, plitko kloniranje (ili djelomično kloniranje) preuzima mnogo manje podataka.

#### Brzo plitko kloniranje — minimalna povijest, sve datoteke

Zamijenite `<your-username>` u naredbama u nastavku URL-om svoje kopije (ili URL-om izvornog repozitorija ako vam to više odgovara).

Da biste klonirali samo najnoviju povijest potvrda (malo preuzimanje):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Da biste klonirali određenu granu:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Djelomično (rijetko) kloniranje — minimalan broj blobova i samo odabrane mape

Ovo koristi djelomično kloniranje i sparse-checkout (zahtijeva Git 2.25 ili noviji; preporučuje se moderna verzija Gita s podrškom za djelomično kloniranje):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Prijeđite u mapu repozitorija:

```bash
cd ai-agents-for-beginners
```

Zatim navedite koje mape želite (donji primjer prikazuje dvije mape):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Nakon kloniranja i provjere datoteka, ako vam trebaju samo datoteke i želite osloboditi prostor (bez povijesti Gita), izbrišite metapodatke repozitorija (💀nepovratno — izgubit ćete sve funkcije Gita):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Korištenje usluge GitHub Codespaces (preporučeno kako biste izbjegli velika lokalna preuzimanja)

- Stvorite novi Codespace za ovaj repozitorij putem [sučelja GitHuba](https://github.com/codespaces).  

- U terminalu novostvorenog Codespacea pokrenite jednu od gornjih naredbi za plitko/ili djelomično kloniranje kako biste u radni prostor Codespacea preuzeli samo mape s lekcijama koje su vam potrebne.
- Neobavezno: nakon kloniranja u Codespacesu uklonite .git kako biste oslobodili dodatni prostor (pogledajte gornje naredbe za uklanjanje).
- Napomena: ako želite otvoriti repozitorij izravno u Codespacesu (bez dodatnog kloniranja), imajte na umu da će Codespaces izraditi okruženje devcontainera i možda svejedno pripremiti više nego što vam je potrebno.

#### Savjeti

- Uvijek zamijenite URL za kloniranje URL-om svoje kopije ako želite uređivati/i potvrđivati promjene.
- Ako vam kasnije zatreba veći dio povijesti ili više datoteka, možete ih dohvatiti ili prilagoditi sparse-checkout tako da obuhvati dodatne mape.

## Pokretanje koda

Ovaj tečaj obuhvaća niz Jupyterovih bilježnica koje možete pokrenuti kako biste stekli praktično iskustvo u izradi AI agenata.

Bilježnice Foundryja koriste **Microsoft Agent Framework (MAF)**. `FoundryChatClient` šalje zahtjeve u **Responses API u vašem projektu Foundry**. Agent i njegovi alati za Python pokreću se u jezgri; pozivanje `as_agent()` ne objavljuje agenta kao hostanu uslugu.

Upute u nastavku odnose se na `*-python-agent-framework.ipynb` bilježnice. Ostali primjeri za Python, uključujući zasebne bilježnice za Azure OpenAI i lokalne modele, imaju vlastite preduvjete.

## Preduvjeti

- Python 3.12+
  - **NAPOMENA**: Ako nemate instaliran Python 3.12, instalirajte ga. Zatim izradite venv pomoću python3.12 kako biste osigurali instalaciju ispravnih verzija iz datoteke requirements.txt.
  
    >Primjer

    Stvorite mapu virtualnog okruženja za Python:

    ```bash
    python -m venv venv
    ```

    Zatim aktivirajte virtualno okruženje za:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: za primjere koda koji koriste .NET obavezno instalirajte [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviju verziju. Zatim provjerite instaliranu verziju .NET SDK-a:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — potreban za provjeru autentičnosti. Instalirajte ga s adrese [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Pretplata na Azure** — za pristup uslugama Microsoft Foundry i Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — projekt s implementiranim modelom (npr. `gpt-5-mini`). Pogledajte [1. korak](#step-1-create-a-microsoft-foundry-project) u nastavku.

Uključili smo `requirements.txt` datoteku u korijensku mapu ovog repozitorija koja sadrži sve potrebne Python pakete za pokretanje primjera koda.

Možete ih instalirati pokretanjem sljedeće naredbe u terminalu iz korijenske mape repozitorija:

```bash
pip install -r requirements.txt
```

Preporučujemo stvaranje Pythonova virtualnog okruženja kako biste izbjegli sukobe i probleme.

## Postavljanje VSCodea

Provjerite koristite li ispravnu verziju Pythona u VSCodeu.

![slika](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Postavljanje usluga Microsoft Foundry i Microsoft Foundry Agent Service

### 1. korak: Stvaranje projekta Microsoft Foundry

Za pokretanje bilježnica potreban vam je projekt Microsoft Foundry **projekta** s implementiranim modelom. Ako mu već imate pristup, prijeđite na 2. korak. U suprotnom stvorite projekt u trenutačnom sučelju Microsoft Foundry; čvorište nije potrebno.

1. Idite na [ai.azure.com](https://ai.azure.com) i prijavite se svojim Azure računom.
2. Odaberite **Stvori projekt** i slijedite upute za stvaranje projekta.
3. U projektu otvorite **Izradi** → **Modeli**, odaberite podržani model i implementirajte ga.

### 2. korak: Dohvaćanje krajnje točke projekta i naziva implementacije modela

U projektu na portalu Microsoft Foundry:

- **Krajnja točka projekta** — otvorite stranicu **Pregled** i kopirajte URL krajnje točke.

![Niz za povezivanje s projektom](../../../translated_images/hr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Naziv implementacije modela** — otvorite **Izradi** → **Modeli**, odaberite implementirani model i zabilježite njegov naziv implementacije.

### 3. korak: Prijava u Azure pomoću `az login`

Pokrenite `az login` u terminalu **na računalu ili u Codespaceu na kojem je pokrenuta vaša jezgra Jupytera**. Odaberite pretplatu koja sadrži projekt iz 1. koraka.

#### Osobni Microsoftovi računi

Osobni Microsoftov račun (kao što je `@hotmail.com` ili `@outlook.com`) s besplatnom pretplatom na Azure ili pretplatom s plaćanjem prema potrošnji može se koristiti za ove bilježnice. Ne **morate** imati poslovni ili školski račun ni novi klijent. Vaša je pretplata već povezana s klijentom Microsoft Entra, koji se često naziva **Zadani direktorij**. I dalje su vam potrebni dostupna implementacija modela i kvota; pozivi modelu mogu se naplaćivati.

Na portalu Azure prijeđite u direktorij koji sadrži vašu pretplatu i kopirajte **Microsoft Entra ID → Pregled → ID klijenta**. Ako je u CLI-ju već odabrana ispravna pretplata, `az account show --query tenantId -o tsv` vraća isti ID. Zamijenite rezervirana mjesta u nastavku (uključujući kutne zagrade):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Zašto `az login`?** Ove bilježnice koriste `AzureCliCredential` pa se koriste identitetom prijave u CLI-ju koji ste odabrali, a ne drugim računom koji je predmemorirao uređivač. Nije potreban API ključ za model. Uobičajeno ne **morate** proslijediti `--scope`: SDK zatraži token za uslugu. Ako CLI izričito zatraži da se ponovno prijavite za publiku Foundryja, upotrijebite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zadržite `https://` prefiks.

#### Dodijelite polazniku pristup projektu

Da biste pokrenuli ove bilježnice s postojećom implementacijom, dodijelite ulogu **Foundry User** (ranije poznatu kao **Azure AI User**) u **projektu Foundry**, ili dodijelite odgovarajuće dozvole za podatkovnu ravninu naslijeđene od nadređenog resursa. Ta uloga omogućuje izvođenje zaključivanja u projektu i izradu agenata. Dozvola za pregled ili upravljanje resursom Azure sama po sebi ne omogućuje pristup podatkovnoj ravnini. Stvaranje projekta i implementacija modela u 1. koraku zasebni su administrativni zadaci.

U projektu otvorite **Kontrola pristupa (IAM)**, provjerite pristup polaznika prije dodjele uloge. Ako je potrebno, zamolite osobu koja ima dozvolu za dodjelu uloga na toj razini (primjerice osobu s ulogom **Owner** na toj razini) da pokrene sljedeću naredbu. Upotrijebite **ID objekta korisnika u klijentu projekta**, a ne njegovu adresu e-pošte, ID klijenta ili ID pretplate. Polaznik ga može dohvatiti nakon prijave pomoću `az ad signed-in-user show --query id -o tsv`. Kopirajte puni Azureov **ID resursa** (koji završava s `/accounts/<account>/projects/<project>`) iz svojstava resursa na portalu; to **nije** krajnja točka HTTPS-a.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ovo je stabilni ID uloge koji se preporučuje u članku [Microsoft Learn: kontrola pristupa utemeljena na ulogama za Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Pričekajte nekoliko minuta da nova dodjela stupi na snagu.

### 4. korak: Stvaranje datoteke `.env` File

Kopirajte oglednu datoteku:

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
| `AZURE_AI_PROJECT_ENDPOINT` | Portal Foundry → vaš projekt → **Pregled** stranica |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal Foundry → **Izradi** → **Modeli** → naziv implementacije vašeg implementiranog modela |
| `AZURE_TENANT_ID` (neobavezno) | Postavite na ID klijenta iz 3. koraka kako biste zahtjeve za tokene usmjerili u direktorij projekta. Ostavite prazno da biste koristili aktivni direktorij CLI-ja. |

To je sve za većinu lekcija! Bilježnice će se automatski autentificirati putem vaše sesije `az login` .

### 5. korak: Instaliranje ovisnosti za Python

```bash
pip install -r requirements.txt
```

Pokrenite ovo u virtualnom okruženju koje ste ranije izradili, a zatim odaberite to okruženje kao jezgru Jupytera za bilježnicu.

### Provjera postavljanja

- [ ] Pokrenite `az account show` u okruženju jezgre. Provjerite podudaraju li se `tenantId` i pretplata `id` s direktorijem i pretplatom prikazanima za projekt Foundry na portalu Azure.
- [ ] Pokrenite `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Vremenska oznaka znači da je Entra izdao token za Foundry; upit ne ispisuje sam token. Time se ne **provjeravaju** dozvole za projekt.
- [ ] Otvorite resurs Foundry za tu pretplatu i projekt. Usporedite njegovu vrijednost **Pregled → Krajnja točka projekta** s vrijednošću `AZURE_AI_PROJECT_ENDPOINT` u vašoj `.env`, uključujući naziv glavnog računala računa i `/api/projects/<project-name>`. Provjerite naziv implementacije u istom projektu. Sam URL ne određuje pretplatu ni klijenta.
- [ ] Nakon `az login`, `az account set` ili `.env` izmjene, ponovno pokrenite jezgru Jupytera, a zatim pokrenite bilježnicu od prve ćelije. Prethodna provjera ispituje konfiguraciju i dohvaćanje tokena; prvi pokušaj pokretanja agenta provjerava pristup usluzi. Kad tražite pomoć, nemojte dijeliti tokene ni neanonimizirani izlaz računa.

## Neobavezno postavljanje: Foundry IQ (Azure AI Search; lekcije 5 i 16)

Lekcije 5 i 16 prema zadanim postavkama koriste **bazu znanja u memoriji** . Lekcija 5 nikad se ne povezuje s uslugom Search. Lekcija 16 koristi postojeći indeks samo kad su postavljene **obje** `AZURE_SEARCH_SERVICE_ENDPOINT` i `AZURE_SEARCH_API_KEY` . Indeks se samo pretražuje, stoga upotrijebite **ključ za upite**, a ne administratorski ključ. Pogledajte [preduvjete za lekciju 16](../16-deploying-scalable-agents/README.md#prerequisites) za polja indeksa.

Koraci za RBAC u nastavku odnose se na zasebni vodič za stvaranje indeksa i vaš vlastiti kod. Preskočite ih za bilježnice lekcija; oni ne omogućuju pristup usluzi Search bez ključa u lekciji 16.

1. **Omogućite kontrolu pristupa utemeljenu na ulogama** na usluzi Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Dodijelite sebi potrebne uloge** (za stvaranje/i učitavanje indeksa te slanje upita):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Dodajte krajnju točku** u svoju `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → vaš resurs **Azure AI Search** → **Pregled** → URL |
| `AZURE_SEARCH_API_KEY` | Za neobaveznu integraciju s lekcijom 16: portal Azure → vaša usluga Search → **Postavke** → **Ključevi** → **Upravljanje ključevima za upite** |

> **Zašto pristup bez ključa?** Administratorski ključevi omogućuju puni pristup za pisanje u uslugu Search i mogu procuriti putem `.env` datoteka. Uz RBAC se umjesto toga upotrebljava vaš `az login` identitet — isti obrazac Entra ID-a bez ključa koji koriste bilježnice tečaja (putem `AzureCliCredential` / `DefaultAzureCredential`). Pogledajte [Povezivanje s uslugom Azure AI Search pomoću uloga](https://learn.microsoft.com/azure/search/search-security-rbac).

Pogledajte [vodič za postavljanje usluge Azure AI Search](./AzureSearch.md) za cjelovite primjere stvaranja indeksa u Pythonu i .NET-u.

## Dodatno postavljanje za bilježnice koje izravno pozivaju Azure OpenAI

Varijanta Azure OpenAI u Lekciji 2 i bilježnica sa sistemskom porukom u Lekciji 6 pozivaju **Azure OpenAI** izravno umjesto putem projekta Foundry. Sljedeće varijable postavite samo za primjere koji ih upotrebljavaju; nisu potrebne za `*-python-agent-framework.ipynb`.

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → vaš **Azure OpenAI** resurs → **Keys and Endpoint** → Endpoint (npr. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Naziv implementiranog modela (npr. `gpt-5-mini`) koji podržava Responses API |
| `AZURE_OPENAI_API_KEY` | Neobavezno — samo ako upotrebljavate provjeru autentičnosti ključem umjesto `az login` / Entra ID |

> Responses API upotrebljava stabilnu `/openai/v1/` krajnju točku, pa `api-version` nije potrebna. Prijavite se pomoću `az login` za upotrebu provjere autentičnosti Entra ID bez ključa.

## Alternativni pružatelj: MiniMax (Kompatibilno s OpenAI-jem)

[MiniMax](https://platform.minimaxi.com/) nudi modele s velikim kontekstom (do 204 tisuće tokena) putem API-ja kompatibilnog s OpenAI-jem. Budući da `OpenAIChatClient` Microsoft Agent Framework radi s bilo kojom krajnjom točkom kompatibilnom s OpenAI-jem, MiniMax možete upotrebljavati kao izravnu zamjenu za lekcije koje koriste `OpenAIChatClient`.

Dodajte ove varijable u svoju `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → API ključevi |
| `MINIMAX_BASE_URL` | Upotrijebite `https://api.minimax.io/v1` (zadanu vrijednost) |
| `MINIMAX_MODEL_ID` | Naziv modela koji treba upotrijebiti (npr. `MiniMax-M3`) |

**Primjeri modela**: `MiniMax-M3` (preporučeno), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (brži odgovori). Nazivi modela i njihova dostupnost mogu se s vremenom promijeniti, a pristup pojedinom modelu može ovisiti o vašem računu.

Primjeri koda koji upotrebljavaju `OpenAIChatClient` (npr. tijek rada za rezervaciju hotela iz Lekcije 14) automatski će otkriti i upotrijebiti vašu konfiguraciju MiniMaxa kada `MINIMAX_API_KEY` je postavljeno.

## Alternativni pružatelj: Novita AI (Kompatibilno s OpenAI-jem)

[Novita AI](https://novita.ai/llm-api) nudi API kompatibilan s OpenAI-jem za otvorene i najsuvremenije LLM-ove (DeepSeek, Llama, Qwen i drugi). Budući da `OpenAIChatClient` Microsoft Agent Framework radi s bilo kojom krajnjom točkom kompatibilnom s OpenAI-jem, Novita AI možete upotrebljavati kao izravnu zamjenu za Azure OpenAI ili OpenAI.

Dodajte ove varijable u svoju `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `NOVITA_API_KEY` | [Nadzorna ploča Novita AI](https://novita.ai/settings/key-management) → API ključevi |
| `NOVITA_BASE_URL` | Upotrijebite `https://api.novita.ai/openai/v1` (zadanu vrijednost) |
| `NOVITA_MODEL_ID` | Naziv modela koji treba upotrijebiti (npr. `moonshotai/kimi-k3`) |

**Primjeri modela**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI također nudi mnoge druge obitelji otvorenih modela (Llama, Qwen, GLM i drugi) — provjerite [biblioteku modela Novita AI](https://novita.ai/llm-api) za aktualni popis dostupnih modela i njihovih ID-jeva.

Trenutačni primjeri ne upotrebljavaju automatski `NOVITA_*` varijable. Da biste upotrebljavali Novita AI, izričito proslijedite te vrijednosti prilikom konstruiranja `OpenAIChatClient` u primjeru koji pokrećete.

## Alternativni pružatelj: Foundry Local (Pokretanje modela na uređaju)

[Foundry Local](https://foundrylocal.ai) lagano je okruženje za izvođenje koje preuzima, upravlja jezičnim modelima i poslužuje ih **u cijelosti na vašem računalu** putem API-ja kompatibilnog s OpenAI-jem — bez potrebe za oblakom.

Budući da `OpenAIChatClient` Microsoft Agent Framework radi s bilo kojom krajnjom točkom kompatibilnom s OpenAI-jem, Foundry Local izravna je lokalna alternativa za Azure OpenAI.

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

**4. Usmjerite Microsoft Agent Framework na lokalni model:**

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

> **Napomena:** Foundry Local izlaže krajnju točku kompatibilnu s OpenAI-jem za **dovršetke razgovora** . Upotrebljavajte je za lokalni razvoj i scenarije bez mreže. Za potpuni skup značajki API-ja **Responses** API-ja (razgovori sa stanjem itd.), upotrebljavajte Azure OpenAI ili projekt Microsoft Foundry.

## Dodatno postavljanje za Lekciju 8 (Tijek rada s Bing Groundingom)

Primjer uvjetnog tijeka rada u Lekciji 8 upotrebljava **Grounding s Bing Searchom**. Zahtijeva zaseban plaćeni resurs Bing povezan s vašim projektom Foundry te implementaciju modela koja podržava taj alat. Zatražite od administratora projekta da dodijeli i poveže resurs; korisnicima koji svakodnevno upotrebljavaju bilježnice potrebna je samo dozvola za korištenje postojeće projektne veze. Pogledajte [Agenti za Grounding s alatima Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) za aktualne korake postavljanja.

Postavite ovu varijablu u `.env` ako planirate pokrenuti primjer:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `BING_CONNECTION_ID` | U projektu Foundry otvorite **Connections**, odaberite vezu Bing Search i kopirajte njezin puni ID veze projekta. Pogledajte [vodič za postavljanje Bing Searcha](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Otklanjanje poteškoća

### „Provjera autentičnosti s tenantom nije uspjela” ili pogreške AADSTS

Provjerite direktorij projekta, a zatim pokrenite `az login --tenant "<tenant-id>"` i ponovno odaberite njegovu pretplatu. Ako postavite `AZURE_TENANT_ID`, vrijednost se mora podudarati. Dovršite sve interaktivne MFA upite ili upite za pristanak. Ako se pogreška nastavi pojavljivati, upotrijebite konkretni kôd AADSTS da biste je dijagnosticirali; stvaranje novog direktorija ne omogućuje pristup postojećem projektu.

### Pogreška 401 ili 403 PermissionDenied

Pogreška **401** obično znači da usluga nije prihvatila token: provjerite prijavu, tenant, krajnju točku projekta i ciljnu skupinu tokena u odjeljku [Provjera postavljanja](#verify-your-setup). Pogreška **403** nakon uspješnog dohvaćanja tokena obično znači da prijavljeni principal nema ulogu **Foundry User** u tom projektu. Prije ponovnog pokušaja provjerite važeću dodjelu, opseg i vrijeme propagacije. Uspješan izravan poziv modelu Azure OpenAI ne dokazuje pristup usluzi Foundry Agent Service.

### Terminal radi, ali bilježnica ne radi

U VS Codeu upotrijebite **Select Kernel** da biste odabrali Pythonovo okruženje u koje ste instalirali `requirements.txt`. Ako niste sigurni, provjerite `import sys; print(sys.executable)` u bilježnici. Lokalni terminal, udaljena jezgra i Codespace mogu imati različite CLI sesije. Prijavite se ondje gdje se pokreće jezgra, provjerite da stare varijable ljuske ne nadjačavaju `.env`, ponovno pokrenite jezgru i pokrenite sve ćelije od početka. Azure račun u VS Codeu može se razlikovati od `az account show`; ove bilježnice namjerno upotrebljavaju potonji.

Ako neki drugi primjer upotrebljava `DefaultAzureCredential`, [njegov lanac vjerodajnica](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) može odabrati servisni principal konfiguriran u okruženju, upravljani identitet ili predmemorirani identitet iz VS Codea prije CLI-ja. Provjerite koji identitet ima ulogu u projektu. Za lokalnu vježbu koja se temelji na CLI-ju upotrijebite `AzureCliCredential` umjesto da dodjeljujete dozvole neželjenom identitetu.

### Prozor za prijavu ne radi u sustavu Windows ili se ne može otvoriti na udaljenom računalu

U slučaju pogreške Windows Web Account Managera (WAM) pokušajte se prijaviti putem preglednika: pokrenite `az config set core.enable_broker_on_windows=false`, a zatim `az login --tenant "<tenant-id>"`. Vratite opciju na `true` da biste ponovno omogućili WAM. Za Codespaces, SSH ili drugo okruženje bez preglednika pokrenite `az login --tenant "<tenant-id>" --use-device-code` **u udaljenom terminalu** i slijedite upute. Pogledajte [interaktivnu prijavu u Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Pogreške pri provjeri SSL certifikata u sustavu macOS

Ako upotrebljavate macOS i naiđete na pogrešku kao što je:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Riječ je o poznatom problemu s Pythonom u sustavu macOS, u kojem se sistemski SSL certifikati ne smatraju automatski pouzdanima. Isprobajte sljedeća rješenja navedenim redoslijedom:

**1. mogućnost: pokrenite Pythonovu skriptu Install Certificates (preporučeno)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2. mogućnost: instalirajte i upotrebljavajte `truststore`**

```bash
pip install truststore
```

Zatim dodajte sljedeće na početak bilježnice ili skripte prije bilo kakvih mrežnih poziva:

```python
import truststore
truststore.inject_into_ssl()
```

## Zapeli ste?

Ako imate poteškoća s pokretanjem ovog postavljanja, pridružite nam se na našem poslužitelju <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community na Discordu</a> ili <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">prijavite problem</a>.

## Sljedeća lekcija

Sada ste spremni pokrenuti kôd za ovaj tečaj. Želimo vam ugodno učenje o svijetu AI agenata! 

[Uvod u AI agente i slučajevi upotrebe agenata](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->