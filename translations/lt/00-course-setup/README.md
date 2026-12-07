# Kurso sąranka

## Įvadas

Ši pamoka apims, kaip paleisti šio kurso kodo pavyzdžius.

## Prisijunkite prie kitų mokinių ir gaukite pagalbą

Prieš pradėdami klonuoti savo repo, prisijunkite prie [AI Agents For Beginners Discord kanalo](https://aka.ms/ai-agents/discord), kad gautumėte pagalbos su sąranką, užduotumėte klausimus apie kursą arba susisiektumėte su kitais mokiniais.

## Nukopijuokite arba Fork’inkite šį repo

Norėdami pradėti, prašome nuklonuoti arba forkinte GitHub saugyklą. Taip sukursite savo kurso medžiagos versiją, kad galėtumėte paleisti, testuoti ir modifikuoti kodą!

Tai galite padaryti spustelėję nuorodą <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork'inant repozitoriją</a>

Dabar turėtumėte turėti savo forkinamą šio kurso versiją šioje nuorodoje:

![Forked Repo](../../../translated_images/lt/forked-repo.33f27ca1901baa6a.webp)

### Paviršinis klonavimas (rekomenduojama dirbtuvių / Codespaces atveju)

  > Pilnas saugyklos turinys gali būti didelis (~3 GB), jei atsisiunčiate visą istoriją ir visus failus. Jei dalyvaujate tik dirbtuvėse arba jums reikia tik kelių pamokų katalogų, paviršinis (shallow) arba retas (sparse) klonavimas atsisiunčia žymiai mažiau.

#### Greitas paviršinis klonavimas — minimali istorija, visi failai

Žemiau esančiuose komandose pakeiskite `<your-username>` savo fork URL (arba upstream URL, jei norite).

Klonavimui tik naujausios commit istorijos (mažas atsisiuntimas):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Klonavimui konkretaus šakos:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Dalinis (retas) klonavimas — minimalūs blob’ai + tik pasirinktini katalogai

Tai naudoja dalinį klonavimą ir sparse-checkout (reikalauja Git 2.25+ ir rekomenduojama naudoti modernų Git su dalinio klonavimo palaikymu):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Nueikite į repozitorijos katalogą:

```bash
cd ai-agents-for-beginners
```

Tada nurodykite, kuriuos katalogus norite (žemiau pavyzdyje rodomi du katalogai):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Po klonavimo ir failų patikrinimo, jei jums reikia tik failų ir norite atlaisvinti vietos (be git istorijos), ištrinkite repozitorijos metaduomenis (💀nesugrįžtama — prarasite visas Git funkcijas):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Naudojant GitHub Codespaces (rekomenduojama, norint išvengti didelių vietinių atsisiuntimų)

- Sukurkite naują Codespace šiai repozitorijai per [GitHub UI](https://github.com/codespaces).  

- Naujojo codespace terminale paleiskite vieną iš aukščiau nurodytų paviršinio/sparso klonavimo komandų, kad į Codespace darbo aplinką atneštumėte tik reikalingus pamokų katalogus.
- Papildomai: po klonavimo Codespaces galite pašalinti .git, kad atlaisvintumėte papildomos vietos (žr. aukščiau pateiktas šalinimo komandas).
- Pastaba: Jeigu norite atidaryti repo tiesiogiai Codespaces (be papildomo klonavimo), žinokite, kad Codespaces sukurs devcontainer aplinką ir gali paruošti daugiau, nei jums reikia.

#### Patarimai

- Visada pakeiskite klonavimo URL į savo fork, jei norite redaguoti/ar įsipareigoti.
- Jei vėliau reikės daugiau istorijos ar failų, galite juos parsisiųsti arba pakeisti sparse-checkout įtraukiant papildomus katalogus.

## Kodo paleidimas

Šis kursas siūlo seriją Jupyter užrašų knygų, kurias galite paleisti norėdami įgyti praktinės patirties kuriant AI agentus.

Kodo pavyzdžiai naudoja **Microsoft Agent Framework (MAF)** su `FoundryChatClient`, kuris jungiasi prie **Microsoft Foundry Agent Service V2** (Responses API) per **Microsoft Foundry**.

Visos Python užrašų knygos pažymėtos `*-python-agent-framework.ipynb`.

## Reikalavimai

- Python 3.12+
  - **PASTABA**: Jei neturite įdiegto Python3.12, būtinai jį įdiekite. Tada sukurkite savo venv naudodami python3.12, kad įdiegtumėte tinkamas versijas iš requirements.txt failo.
  
    >Pavyzdys

    Sukurkite Python venv katalogą:

    ```bash
    python -m venv venv
    ```

    Tada aktyvuokite venv aplinką:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Jei naudosite pavyzdinius kodus su .NET, įdiekite [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnę versiją. Patikrinkite savo įdiegtą .NET SDK versiją:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — reikalingas autentifikacijai. Įdiekite iš [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure prenumerata** — Norint prieiti prie Microsoft Foundry ir Microsoft Foundry Agent Service.
- **Microsoft Foundry projektas** — Projektas su išdiegtu modeliu (pvz., `gpt-5-mini`). Žr. [1 žingsnį](#step-1-create-a-microsoft-foundry-project) žemiau.

Šioje saugykloje įtraukėme `requirements.txt` failą, kuriame yra visi reikalingi Python paketai kodo pavyzdžiams paleisti.

Juos galite įdiegti paleisdami šią komandą terminale repozitorijos šaknyje:

```bash
pip install -r requirements.txt
```

Rekomenduojame sukurti Python virtualią aplinką, kad būtų išvengta konfliktų ir problemų.

## VSCode sąranka

Įsitikinkite, kad VSCode naudojate tinkamą Python versiją.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## „Microsoft Foundry“ ir „Microsoft Foundry Agent Service“ sąranka

### 1 žingsnis: Sukurkite Microsoft Foundry projektą

Norint paleisti užrašų knygas, jums reikia Microsoft Foundry **projekto** su išdiegtu modeliu. Projektą sukurkite tiesiogiai dabartinėje Microsoft Foundry aplinkoje; hub'as nereikalingas.

1. Eikite į [ai.azure.com](https://ai.azure.com) ir prisijunkite su savo Azure paskyra.
2. Pasirinkite **Create project** ir vykdykite nurodymus, kad sukurtumėte projektą.
3. Projekte išdiekite modelį (pvz., `gpt-5-mini`) iš **Models + Endpoints** → **Deploy model**.

### 2 žingsnis: Gaukite projekto endpoint ir modelio išdiegimo pavadinimą

Iš savo projekto Microsoft Foundry portale:

- **Project Endpoint** — Eikite į **Overview** puslapį ir nukopijuokite endpoint URL.

![Project Connection String](../../../translated_images/lt/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Eikite į **Models + Endpoints**, pasirinkite išdiegto modelio pavadinimą ir užsirašykite **Deployment name** (pvz., `gpt-5-mini`).

### 3 žingsnis: Prisijunkite prie Azure naudodami `az login`

Dauguma užrašų knygų autentifikuojasi per jūsų **Azure CLI prisijungimą** — naudodamos `AzureCliCredential` arba `DefaultAzureCredential` (abi pasinaudoja jūsų `az login` sesija) iš `azure-identity` paketo — tad jiems nereikia API raktų. Keletas pamokų ir pasirenkamos integracijos naudoja API raktus; patikrinkite kiekvienos pamokos reikalavimus dėl papildomų aplinkos kintamųjų. Tam reikia būti prisijungus per Azure CLI.

1. **Įdiekite Azure CLI**, jei to dar nepadarėte: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Prisijunkite** vykdydami:

    ```bash
    az login
    ```

    Arba jei esate nuotolinėje/Codespace aplinkoje be naršyklės:

    ```bash
    az login --use-device-code
    ```

3. **Pasirinkite prenumeratą**, jei bus prašoma — rinkitės tą, kurioje yra jūsų Foundry projektas.

4. **Patikrinkite**, ar esate prisijungęs:

    ```bash
    az account show
    ```

> **Kodėl `az login`?** Užrašų knygos autentifikuojasi naudodamos `AzureCliCredential` (arba `DefaultAzureCredential`, kuris taip pat pasinaudoja jūsų Azure CLI prisijungimu) iš `azure-identity` paketo. Tai reiškia, kad jūsų Azure CLI sesija suteikia kredencialus — nereikia API raktų ar slapčiųjų duomenų `.env` faile. Tai yra [saugumo geriausia praktika](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### 4 žingsnis: Sukurkite savo `.env` failą

Nukopijuokite pavyzdinį failą:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Atidarykite `.env` ir užpildykite šias dvi reikšmes:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Kintamasis | Kur rasti |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → jūsų projektas → **Overview** puslapis |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Models + Endpoints** → jūsų išdiegto modelio pavadinimas |

Tai viskas daugumai pamokų! Užrašų knygos automatiškai autentifikuosis per jūsų `az login` sesiją.

### 5 žingsnis: Įdiekite Python priklausomybes

```bash
pip install -r requirements.txt
```

Rekomenduojame tai vykdyti virtualioje aplinkoje, kurią sukūrėte anksčiau.

## Pasirenkama sąranka: Azure AI Search (5 ir 16 pamokos)

5 pamokos (Agentic RAG) ir 16 pamokos užrašų knygos paleidžiamos iš karto su **atmintyje laikoma žinių baze** — nereikia jokių papildomų Azure resursų. Jei norite naudoti tikrą **Azure AI Search** indeksą, atkreipkite dėmesį, kad **16 pamokos užrašų knygoje šiuo metu naudojama autentifikacija pagal raktą**: ji pereina iš atminties paieškos į Azure AI Search tik kai **tiek** `AZURE_SEARCH_SERVICE_ENDPOINT` **ir** `AZURE_SEARCH_API_KEY` yra nustatyti, o kitu atveju lieka su atminties paieška — taigi norint naudoti tikrą indeksą, reikia nustatyti ir administratoriaus raktą. Be raktų autentifikacija su Microsoft Entra ID (RBAC) yra rekomenduojamas būdas jūsų gamybiniam kodui, nuoseklus su `az login` srautu, naudojamu visame kurse.

Toliau pateikti RBAC veiksmai taikomi sąrankos pavyzdžiams ir jūsų kodui. Jie neįjungia be raktų autentifikacijos 16 pamokos užrašų knygoje; 16 pamoka vis dar reikalauja tiek endpoint, tiek administratoriaus rakto Azure AI Search naudojimui.

1. **Įjunkite vaidmenų pagrindu pagrįstą prieigą** savo paieškos paslaugoje:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Priskirkite sau būtinus vaidmenis** (sukurti/įkelti indeksus ir užklausas):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Pridėkite endpoint** į savo `.env` failą:

| Kintamasis | Kur rasti |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → jūsų **Azure AI Search** resursas → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Būtina (kartu su endpoint) norint įjungti Azure AI Search 16 pamokos užrašų knygoje, kuri naudoja autentifikaciją pagal raktą. Azure portal → **Settings** → **Keys** → pirminis administratoriaus raktas |

> **Kodėl be raktų?** Administratoriaus raktai suteikia pilną rašymo prieigą prie jūsų paieškos paslaugos ir gali nutekėti per `.env` failus. Naudojant RBAC vietoje to naudojama jūsų `az login` tapatybė — tas pats be raktų Entra ID modelis, kurį naudoja kurso užrašų knygos (per `AzureCliCredential` / `DefaultAzureCredential`). Žr. [Connect to Azure AI Search using roles](https://learn.microsoft.com/azure/search/search-security-rbac).

Pilną indeksų kūrimo pavyzdžių Python ir .NET rasite [Azure AI Search sąrankos vadove](./AzureSearch.md).

## Papildoma sąranka pamokoms, kurios tiesiogiai kviečia Azure OpenAI (6 ir 8 pamokos)

Kai kurios 6 ir 8 pamokos užrašų knygos kviečia **Azure OpenAI** tiesiogiai (naudodamos **Responses API**) vietoj Microsoft Foundry projekto. Šie pavyzdžiai anksčiau naudojo GitHub Models, kuris dabar yra pasenęs ir nepalaiko Responses API. Pridėkite šiuos kintamuosius į savo `.env` failą:

| Kintamasis | Kur rasti |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → jūsų **Azure OpenAI** resursas → **Keys and Endpoint** → Endpoint (pvz. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Jūsų išdiegto modelio pavadinimas (pvz. `gpt-5-mini`), kuris palaiko Responses API |
| `AZURE_OPENAI_API_KEY` | Pasirinktinai — tik jei naudojate autentifikaciją pagal raktą vietoje `az login` / Entra ID |

> Responses API naudoja pastovų `/openai/v1/` endpointą, todėl nereikia `api-version`. Prisijunkite su `az login`, kad naudotumėte be raktų Entra ID autentifikaciją.

## Alternatyvus tiekėjas: MiniMax (OpenAI suderinamas)

[MiniMax](https://platform.minimaxi.com/) siūlo didelės apimties konteksto modelius (iki 204K ženklų) per OpenAI suderinamą API. Kadangi Microsoft Agent Framework's `OpenAIChatClient` veikia su bet kuriuo OpenAI suderinamu endpoint'u, galite naudoti MiniMax kaip tiesioginę alternatyvą pamokoms, kurios naudoja `OpenAIChatClient`.

Pridėkite šiuos kintamuosius į savo `.env` failą:

| Kintamasis | Kur rasti |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API raktai |
| `MINIMAX_BASE_URL` | Naudokite `https://api.minimax.io/v1` (numatytoji reikšmė) |
| `MINIMAX_MODEL_ID` | Modelio pavadinimas naudoti (pvz., `MiniMax-M3`) |

**Pavyzdiniai modeliai**: `MiniMax-M3` (rekomenduojama), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (greitesni atsakymai). Modelių pavadinimai ir prieinamumas gali keistis, o prieiga prie konkretaus modelio gali priklausyti nuo paskyros.

Kodo pavyzdžiai, kurie naudoja `OpenAIChatClient` (pvz., 14 pamokos viešbučio užsakymo procesą) automatiškai aptiks ir naudos jūsų MiniMax konfigūraciją, kai nustatytas `MINIMAX_API_KEY`.

## Alternatyvus tiekėjas: Novita AI (OpenAI suderinamas)

[Novita AI](https://novita.ai/llm-api) teikia OpenAI suderinamą API atvirojo kodo ir pažangiems LLM modeliams (DeepSeek, Llama, Qwen ir kt.). Kadangi Microsoft Agent Framework `OpenAIChatClient` veikia su bet kuriuo OpenAI suderinamu galiniu tašku, galite naudoti Novita AI kaip tiesioginę Azure OpenAI arba OpenAI alternatyvą.

Įtraukite šiuos kintamuosius į savo `.env` failą:

| Kintamasis | Kur rasti |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI valdymo skydelis](https://novita.ai/settings/key-management) → API raktai |
| `NOVITA_BASE_URL` | Naudokite `https://api.novita.ai/openai/v1` (numatytoji reikšmė) |
| `NOVITA_MODEL_ID` | Naudojamo modelio pavadinimas (pvz., `moonshotai/kimi-k3`) |

**Pavyzdiniai modeliai**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI taip pat talpina daug kitų atvirojo kodo modelių šeimų (Llama, Qwen, GLM ir kt.) — patikrinkite [Novita AI modelių biblioteką](https://novita.ai/llm-api) dėl dabartinio prieinamų modelių sąrašo ir jų modelių ID.

Dabartiniai pavyzdžiai automatiškai nepriima `NOVITA_*` kintamųjų. Norėdami naudoti Novita AI, perduokite šias reikšmes tiesiogiai kuriant `OpenAIChatClient` pavyzdyje, kurį vykdote.

## Alternatyvus tiekėjas: Foundry Local (modelių vykdymas įrenginyje)

[Foundry Local](https://foundrylocal.ai) yra lengvas vykdymo laikas, kuris atsisiunčia, valdo ir tiekia kalbos modelius **visiškai jūsų pačių kompiuteryje** per OpenAI suderinamą API — nereikia debesijos.

Kadangi Microsoft Agent Framework `OpenAIChatClient` veikia su bet kuriuo OpenAI suderinamu galiniu tašku, Foundry Local yra tiesioginė vietinė Azure OpenAI alternatyva.

**1. Įdiekite Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Atsisiųskite ir paleiskite modelį** (tai taip pat paleidžia vietinę paslaugą):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Įdiekite Python SDK**, kuris naudojamas modelio įkėlimui ir vietinio galinio taško paleidimui:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Nukreipkite Microsoft Agent Framework į savo vietinį modelį:**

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

> **Pastaba:** Foundry Local atskleidžia OpenAI suderinamą **Chat Completions** galinį tašką. Naudokite jį vietiniam kūrimui ir neprisijungusioms situacijoms. Norėdami pilno **Responses API** funkcionalumo (būseniškos pokalbių sesijos ir kt.), naudokite Azure OpenAI arba Microsoft Foundry projektą.

## Papildomas nustatymas 8 pamokai (Bing atramos darbo eiga)

Sąlyginio darbo eigos sąsiuvinis 8 pamokoje naudoja **Bing atramą** per Microsoft Foundry. Jei planuojate vykdyti tą pavyzdį, įtraukite šį kintamąjį į savo `.env` failą:

| Kintamasis | Kur rasti |
|----------|-----------------|
| `BING_CONNECTION_ID` | Microsoft Foundry portalas → jūsų projektas → **Valdymas** → **Sujungti ištekliai** → jūsų Bing jungtis → nukopijuokite jungties ID |

## Gedimų šalinimas

### SSL sertifikato patikros klaidos macOS

Jei naudojate macOS ir susiduriate su klaida panašiai:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Tai žinoma problema su Python macOS, kai sistemos SSL sertifikatai nėra automatiškai patikimi. Išbandykite šiuos sprendimus paeiliui:

**1 parinktis: paleiskite Python sertifikatų diegimo skriptą (rekomenduojama)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2 parinktis: naudokite `connection_verify=False` savo sąsiuvinyje (tik GitHub modelių sąsiuviniams)**

6 pamokos sąsiuvinyje (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) yra jau įtraukta iškomentuota šios problemos apgaulė. Iškomentuokite `connection_verify=False`, kai susidursite su sertifikato klaidomis:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Įspėjimas:** SSL patikros išjungimas (`connection_verify=False`) sumažina saugumą praleidžiant sertifikato patvirtinimą. Naudokite tai tik kaip laikino sprendimo kūrimo aplinkoje priemonę. Niekada nenaudokite produkcijoje.

**3 parinktis: įdiekite ir naudokite `truststore`**

```bash
pip install truststore
```

Tada pridėkite šį kodą sąsiuvinio arba skripto viršuje prieš vykdant bet kokius tinklo skambučius:

```python
import truststore
truststore.inject_into_ssl()
```

## Užstrigote?

Jei kyla problemų vykdant šį nustatymą, prisijunkite prie mūsų <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI bendruomenės Discord</a> arba <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">sukurkite klaidą</a>.

## Kita pamoka

Dabar esate pasiruošę vykdyti šio kurso kodą. Sėkmės mokantis daugiau apie AI agentų pasaulį!

[Įvadas į AI agentus ir jų panaudojimo atvejus](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->