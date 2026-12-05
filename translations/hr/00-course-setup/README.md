# Postavljanje tečaja

## Uvod

Ova lekcija će objasniti kako pokrenuti primjere koda iz ovog tečaja.

## Pridružite se drugim polaznicima i zatražite pomoć

Prije nego što počnete klonirati svoj repozitorij, pridružite se [AI Agents For Beginners Discord kanalu](https://aka.ms/ai-agents/discord) kako biste dobili pomoć s postavkama, postavili pitanja o tečaju ili povezali se s drugim polaznicima.

## Klonirajte ili Forkajte ovaj repozitorij

Za početak, molimo vas da klonirate ili forkate GitHub repozitorij. Time ćete dobiti vlastitu verziju materijala iz tečaja kako biste mogli pokretati, testirati i prilagođavati kod!

To možete napraviti klikom na poveznicu za <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forkanje repozitorija</a>

Sada biste trebali imati vlastitu forkanu verziju ovog tečaja na sljedećem linku:

![Forkani Repo](../../../translated_images/hr/forked-repo.33f27ca1901baa6a.webp)

### Površno kloniranje (preporučeno za radionice / Codespaces)

  >Puni repozitorij može biti velik (~3 GB) ako preuzmete cijelu povijest i sve datoteke. Ako sudjelujete samo u radionici ili trebate samo nekoliko mapa s lekcijama, površno kloniranje (ili rijetko kloniranje) preuzima mnogo manje.

#### Brzo površno kloniranje — minimalna povijest, sve datoteke

Zamijenite `<your-username>` u donjim naredbama sa URL-om vašeg forka (ili upstream URL-om ako preferirate).

Za kloniranje samo najnovijih promjena (mali download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Za kloniranje određene grane:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Djelomično (rijetko) kloniranje — minimalni blobovi + samo odabrane mape

Koristi djelomično kloniranje i sparse-checkout (zahtijeva Git 2.25+ i preporučuje se moderna verzija Gita s podrškom za djelomično kloniranje):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Uđite u mapu repozitorija:

```bash
cd ai-agents-for-beginners
```

Zatim odredite koje mape želite (primjer ispod prikazuje dvije mape):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Nakon kloniranja i provjere datoteka, ako trebate samo datoteke i želite osloboditi prostor (bez povijesti git-a), molimo obrišite podatke o repozitoriju (💀nepovratno — izgubiti ćete svu Git funkcionalnost):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Korištenje GitHub Codespaces (preporučeno za izbjegavanje velikih lokalnih preuzimanja)

- Kreirajte novi Codespace za ovaj repozitorij putem [GitHub sučelja](https://github.com/codespaces).  

- U terminalu novokreiranog Codespace-a pokrenite jednu od površnih/rijetkih naredbi za kloniranje kako biste u workspace učitali samo mape lekcija koje trebate.
- Opcionalno: nakon kloniranja unutar Codespaces, uklonite .git da oslobodite dodatni prostor (pogledajte naredbe za uklanjanje gore).
- Napomena: Ako želite izravno otvoriti repozitorij u Codespaces (bez dodatnog kloniranja), imajte na umu da Codespaces može kreirati razvojno okruženje i možda će i dalje pripremiti više nego što trebate.

#### Savjeti

- Uvijek zamijenite URL za kloniranje s vašim forkom ako želite uređivati ili commitati.
- Ako vam kasnije zatreba više povijesti ili datoteka, možete ih dohvatiti ili prilagoditi sparse-checkout da uključuje dodatne mape.

## Pokretanje koda

Ovaj tečaj nudi niz Jupyter bilježnica koje možete pokretati za praktično iskustvo u izradi AI agenata.

Primjeri koda koriste **Microsoft Agent Framework (MAF)** s `FoundryChatClient`, koji se povezuje na **Microsoft Foundry Agent Service V2** (Responses API) preko **Microsoft Foundry**.

Sve Python bilježnice su označene kao `*-python-agent-framework.ipynb`.

## Zahtjevi

- Python 3.12+
  - **NAPOMENA**: Ako nemate instaliran Python 3.12, osigurajte da ga instalirate. Zatim napravite svoj venv koristeći python3.12 da se osiguraju točne verzije instalirane iz datoteke requirements.txt.
  
    >Primjer

    Kreiranje Python venv direktorija:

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

- .NET 10+: Za uzorke koda koristeći .NET, osigurajte da ste instalirali [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviji. Zatim provjerite verziju instaliranog .NET SDK-a:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Potrebno za autentifikaciju. Instalirajte sa [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Pretplata** — Za pristup Microsoft Foundry i Microsoft Foundry Agent Service.
- **Microsoft Foundry Projekt** — Projekt s implementiranim modelom (npr. `gpt-5-mini`). Pogledajte [Korak 1](#step-1-create-a-microsoft-foundry-project) dolje.

U root direktoriju ovog repozitorija smo uključili datoteku `requirements.txt` koja sadrži sve potrebne Python pakete za pokretanje primjera koda.

Možete ih instalirati pokretanjem sljedeće naredbe u terminalu u root direktoriju repozitorija:

```bash
pip install -r requirements.txt
```

Preporučujemo da napravite Python virtualno okruženje kako biste izbjegli sukobe i probleme.

## Postavljanje VSCode

Provjerite koristite li ispravnu verziju Pythona u VSCode-u.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Postavljanje Microsoft Foundry i Microsoft Foundry Agent Service

### Korak 1: Kreirajte Microsoft Foundry projekt

Potreban vam je Microsoft Foundry **projekt** s implementiranim modelom za pokretanje bilježnica. Kreirajte projekt izravno u trenutnom Microsoft Foundry sučelju; hub nije potreban.

1. Posjetite [ai.azure.com](https://ai.azure.com) i prijavite se sa svojim Azure računom.
2. Odaberite **Create project** i slijedite upute za kreiranje projekta.
3. U projektu implementirajte model (npr. `gpt-5-mini`) iz **Models + Endpoints** → **Deploy model**.

### Korak 2: Dohvatite Endpoint projekta i naziv implementiranog modela

Iz vašeg projekta u Microsoft Foundry portalu:

- **Projektni Endpoint** — Posjetite stranicu **Overview** i kopirajte URL endpointa.

![Project Connection String](../../../translated_images/hr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Naziv implementacije modela** — Posjetite **Models + Endpoints**, odaberite implementirani model i zabilježite **Deployment name** (npr. `gpt-5-mini`).

### Korak 3: Prijavite se u Azure s `az login`

Većina bilježnica se autentificira preko vaše **Azure CLI prijave** — koristeći `AzureCliCredential` ili `DefaultAzureCredential` (obje koriste vašu `az login` sesiju) iz paketa `azure-identity` — tako da nisu potrebni API ključevi. Neke lekcije i opcionalne integracije koriste API ključeve; provjerite preduvjete za svaku lekciju za dodatne varijable okoline. Potreban je prijavljeni korisnik preko Azure CLI.

1. **Instalirajte Azure CLI** ako već nije instalirano: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Prijavite se** pokretanjem naredbe:

    ```bash
    az login
    ```

    Ili ako ste u remote/Codespace okruženju bez preglednika:

    ```bash
    az login --use-device-code
    ```

3. **Odaberite svoju pretplatu** ako će vam biti ponuđeno — izaberite onu koja sadrži Foundry projekt.

4. **Provjerite** da ste prijavljeni:

    ```bash
    az account show
    ```

> **Zašto `az login`?** Bilježnice se autentificiraju koristeći `AzureCliCredential` (ili `DefaultAzureCredential`, koji također koristi vašu Azure CLI prijavu) iz paketa `azure-identity`. To znači da vaša Azure CLI sesija pruža vjerodajnice — nema API ključeva ili tajni u vašoj `.env` datoteci. Ovo je [sigurnosno najbolje praksa](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Korak 4: Kreirajte svoju `.env` datoteku

Kopirajte primjer datoteke:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Otvorite `.env` i ispunite ove dvije vrijednosti:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → vaš projekt → **Overview** stranica |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Models + Endpoints** → naziv vašeg implementiranog modela |

To je to za većinu lekcija! Bilježnice će se automatski autentificirati preko vaše `az login` sesije.

### Korak 5: Instalirajte Python ovisnosti

```bash
pip install -r requirements.txt
```

Preporučujemo da ovo pokrenete unutar virtualnog okruženja koje ste ranije kreirali.

## Opcijsko postavljanje: Azure AI Search (Lekcije 5 i 16)

Lekcija 5 (Agentic RAG) i Lekcija 16 bilježnice rade odmah s **pamtivom bazom znanja** — nije potreban dodatni Azure resursi. Ako ih želite potkrijepiti pravim **Azure AI Search** indeksom, napominjemo da **Lekcija 16 bilježnica trenutno koristi ključem baziranu autentifikaciju**: prelazi s pamtive tražilice na Azure AI Search samo ako su **oba** `AZURE_SEARCH_SERVICE_ENDPOINT` **i** `AZURE_SEARCH_API_KEY` postavljena, inače ostaje na pamtivoj tražilici — dakle, za rad protiv pravog indeksa morate postaviti i administrativni ključ. Autentifikacija bez ključeva s Microsoft Entra ID (RBAC) je preporučeni način za vlastiti produkcijski kod, u skladu s `az login` tijekom korištenim u ostatku tečaja.

Koraci RBAC dolje odnose se na primjere iz vodiča za postavljanje i vaš vlastiti kod. Ne omogućuju autentifikaciju bez ključeva u Lekciji 16 bilježnici; Lekcija 16 i dalje zahtijeva i endpoint i administratorski ključ za korištenje Azure AI Search.

1. **Omogućite pristup temeljen na ulozi** na vašoj tražilici:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Dodijelite si potrebne uloge** (kreiranje/učitavanje indeksa i upiti):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Dodajte endpoint** u vašu `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → vaš **Azure AI Search** resurs → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Potrebno (uz endpoint) za omogućavanje Azure AI Search u Lekciji 16 bilježnici, koja koristi autentifikaciju po ključu. Azure portal → **Settings** → **Keys** → primarni administratorski ključ |

> **Zašto bez ključa?** Administratorski ključevi daju puni pristup za upis u vašu tražilicu i mogu procuriti preko `.env` datoteka. S RBAC-om se koristi vaša `az login` identitet — isti bezključni Entra ID obrazac koji bilježnice tečaja koriste (preko `AzureCliCredential` / `DefaultAzureCredential`). Pogledajte [Povezivanje s Azure AI Search koristeći uloge](https://learn.microsoft.com/azure/search/search-security-rbac).

Pogledajte [Azure AI Search vodič za postavljanje](./AzureSearch.md) za čitave primjere kreiranja indeksa u Pythonu i .NET-u.

## Dodatno postavljanje za lekcije koje pozivaju Azure OpenAI direktno (Lekcije 6 i 8)

Neke bilježnice u lekcijama 6 i 8 pozivaju **Azure OpenAI** direktno (koristeći **Responses API**) umjesto preko Microsoft Foundry projekta. Ovi primjeri su prije koristili GitHub Models, koji je zastario i ne podržava Responses API. Dodajte ove varijable u vašu `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → vaš **Azure OpenAI** resurs → **Keys and Endpoint** → Endpoint (npr. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Naziv vašeg implementiranog modela (npr. `gpt-5-mini`) koji podržava Responses API |
| `AZURE_OPENAI_API_KEY` | Opcionalno — samo ako koristite autentifikaciju po ključu umjesto `az login` / Entra ID |

> Responses API koristi stabilni `/openai/v1/` endpoint, tako da nije potreban `api-version`. Prijavite se koristeći `az login` za korištenje bezključne Entra ID autentifikacije.

## Alternativni pružatelj: MiniMax (kompatibilan s OpenAI)

[MiniMax](https://platform.minimaxi.com/) nudi modele s velikim kontekstom (do 204K tokena) putem OpenAI-kompatibilnog API-ja. Budući da Microsoft Agent Framework-ov `OpenAIChatClient` radi sa svakim OpenAI-kompatibilnim endpointom, možete koristiti MiniMax kao zamjenu za lekcije koje koriste `OpenAIChatClient`.

Dodajte ove varijable u vašu `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API ključevi |
| `MINIMAX_BASE_URL` | Koristite `https://api.minimax.io/v1` (zadana vrijednost) |
| `MINIMAX_MODEL_ID` | Ime modela za korištenje (npr. `MiniMax-M3`) |

**Primjeri modela**: `MiniMax-M3` (preporučeno), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (brži odgovori). Imena modela i dostupnost mogu se mijenjati tijekom vremena, a pristup pojedinom modelu može ovisiti o vašem računu.

Primjeri koda koji koriste `OpenAIChatClient` (npr. tijek rada za rezervaciju hotela u Lekciji 14) automatski će detektirati i koristiti vašu MiniMax konfiguraciju kad je postavljeno `MINIMAX_API_KEY`.

## Alternativni pružatelj: Novita AI (kompatibilan s OpenAI)

[Novita AI](https://novita.ai/llm-api) pruža OpenAI-kompatibilan API za open-source i napredne LLM-ove (DeepSeek, Llama, Qwen i druge). Budući da Microsoft Agent Frameworkov `OpenAIChatClient` radi s bilo kojom OpenAI-kompatibilnom krajnjom točkom, možete koristiti Novita AI kao izravnu zamjenu za Azure OpenAI ili OpenAI.

Dodajte ove varijable u vaš `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Nadzorna ploča](https://novita.ai/settings/key-management) → API ključevi |
| `NOVITA_BASE_URL` | Koristite `https://api.novita.ai/openai/v1` (zadana vrijednost) |
| `NOVITA_MODEL_ID` | Ime modela za korištenje (npr., `moonshotai/kimi-k3`) |

**Primjeri modela**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI također hosta mnoge druge obitelji open-source modela (Llama, Qwen, GLM i druge) — provjerite [Novita AI biblioteku modela](https://novita.ai/llm-api) za trenutni popis dostupnih modela i njihove ID-jeve.

Trenutni uzorci ne koriste automatski `NOVITA_*` varijable. Za korištenje Novita AI, proslijedite ove vrijednosti eksplicitno prilikom konstrukcije `OpenAIChatClient` u uzorku koji pokrećete.

## Alternativni pružatelj usluge: Foundry Local (pokretanje modela lokalno)

[Foundry Local](https://foundrylocal.ai) je lagano runtime okruženje koje preuzima, upravlja i poslužuje jezične modele **potpuno na vašem računalu** putem OpenAI-kompatibilnog API-ja — bez potrebe za oblakom.

Budući da Microsoft Agent Frameworkov `OpenAIChatClient` radi s bilo kojom OpenAI-kompatibilnom krajnjom točkom, Foundry Local je lokalna izravna alternativa Azure OpenAI-u.

**1. Instalirajte Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Preuzmite i pokrenite model** (ovo također pokreće lokalnu uslugu):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Instalirajte Python SDK** koji se koristi za učitavanje modela i pokretanje lokalnog endpointa:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Usmjerite Microsoft Agent Framework na vaš lokalni model:**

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

> **Napomena:** Foundry Local izlaže OpenAI-kompatibilni **Chat Completions** endpoint. Koristite ga za lokalni razvoj i offline scenarije. Za cijeli skup značajki **Responses API** (stanja razgovora itd.), koristite Azure OpenAI ili Microsoft Foundry projekt.

## Dodatno postavljanje za Lekciju 8 (Bing Grounding Workflow)

Uvjetni tijek rada bilježnice u lekciji 8 koristi **Bing grounding** preko Microsoft Foundry. Ako planirate pokrenuti taj uzorak, dodajte ovu varijablu u vašu `.env` datoteku:

| Varijabla | Gdje je pronaći |
|----------|-----------------|
| `BING_CONNECTION_ID` | Microsoft Foundry portal → vaš projekt → **Upravljanje** → **Povezani resursi** → vaša Bing veza → kopirajte ID veze |

## Rješavanje problema

### Pogreške provjere SSL certifikata na macOS-u

Ako ste na macOS-u i naiđete na pogrešku poput:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ovo je poznati problem s Pythonom na macOS-u gdje sistemski SSL certifikati nisu automatski povjereni. Isprobajte sljedeća rješenja po redu:

**Opcija 1: Pokrenite Pythonov Install Certificates skript (preporučeno)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opcija 2: Koristite `connection_verify=False` u vašoj bilježnici (samo za GitHub Models bilježnice)**

U bilježnici lekcije 6 (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) već je uključen zakomentirani radni okoliš. Odkomentirajte `connection_verify=False` kad naiđete na pogreške certifikata:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Upozorenje:** Onemogućavanje SSL provjere (`connection_verify=False`) smanjuje sigurnost preskakanjem validacije certifikata. Koristite ovo samo kao privremeno rješenje u razvojnom okruženju. Nikada ne koristite u produkciji.

**Opcija 3: Instalirajte i koristite `truststore`**

```bash
pip install truststore
```

Zatim dodajte sljedeće na početak vaše bilježnice ili skripte prije bilo kakvih mrežnih poziva:

```python
import truststore
truststore.inject_into_ssl()
```

## Zapeli ste negdje?

Ako imate problema pri pokretanju ove postavke, pridružite nam se na <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> ili <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">otvorite problem</a>.

## Sljedeća lekcija

Sada ste spremni pokrenuti kôd za ovaj tečaj. Sretno u učenju o svijetu AI agenata!

[Uvod u AI agente i primjere korištenja agenata](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->