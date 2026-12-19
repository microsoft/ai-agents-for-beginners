# Kurso paruošimas

## Įvadas

Šioje pamokoje sužinosite, kaip paleisti kurso kodo pavyzdžius.

## Prisijunkite prie kitų besimokančiųjų ir gaukite pagalbos

Prieš pradėdami klonuoti savo saugyklą, prisijunkite prie [„AI Agents For Beginners“ „Discord“ kanalo](https://aka.ms/ai-agents/discord) kad gautumėte pagalbos dėl sąrankos, atsakymų į klausimus apie kursą arba galėtumėte susisiekti su kitais besimokančiaisiais.

## Klonuokite arba išsišakokite šią saugyklą

Norėdami pradėti, klonuokite arba išsišakokite „GitHub“ saugyklą. Taip susikursite savo kurso medžiagos versiją, kurioje galėsite paleisti, išbandyti ir keisti kodą!

Tai galite padaryti spustelėję nuorodą, kad <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">išsišakotumėte saugyklą</a>

Dabar turėtumėte turėti savo šio kurso išsišakotą versiją, pasiekiamą šioje nuorodoje:

![Išsišakota saugykla](../../../translated_images/lt/forked-repo.33f27ca1901baa6a.webp)

### Negilusis klonavimas (rekomenduojama praktiniam seminarui / „Codespaces“)

  >Visa saugykla gali būti didelė (~3 GB) kai atsisiunčiama visa istorija ir visi failai. Jei dalyvaujate tik praktiniame seminare arba jums reikia tik kelių pamokų aplankų, negilusis klonavimas (arba dalinis klonavimas) leidžia atsisiųsti daug mažiau duomenų.

#### Greitas negilusis klonavimas – minimali istorija, visi failai

Pakeiskite `<your-username>` toliau pateiktose komandose savo išsišakotos saugyklos URL (arba pradinės saugyklos URL, jei pageidaujate).

Norėdami klonuoti tik naujausio įrašo istoriją (nedidelis atsisiuntimas):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Norėdami klonuoti konkrečią šaką:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Dalinis (retasis) klonavimas – minimalūs objektai ir tik pasirinkti aplankai

Naudojamas dalinis klonavimas ir retasis išsiregistravimas (reikalinga Git 2.25 arba naujesnė versija; rekomenduojama naujesnė Git versija su dalinio klonavimo palaikymu):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pereikite į saugyklos aplanką:

```bash
cd ai-agents-for-beginners
```

Tada nurodykite, kurių aplankų jums reikia (toliau pateiktame pavyzdyje parodyti du aplankai):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Suklonavę ir patikrinę failus, jei jums reikia tik failų ir norite atlaisvinti vietos (be Git istorijos), ištrinkite saugyklos metaduomenis (💀negrįžtama – prarasite visas Git funkcijas):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### „GitHub Codespaces“ naudojimas (rekomenduojama, kad nereikėtų atsisiųsti didelių failų į vietinį kompiuterį)

- Sukurkite naują šios saugyklos „Codespace“ naudodami [„GitHub“ sąsają](https://github.com/codespaces).  

- Naujai sukurtoje „Codespace“ terminale paleiskite vieną iš pirmiau pateiktų negiliojo arba retojo klonavimo/komandų, kad į „Codespace“ darbo sritį perkeltumėte tik jums reikalingus pamokų aplankus.
- Pasirinktinai: suklonavę „Codespaces“ aplinkoje, pašalinkite .git, kad atlaisvintumėte papildomos vietos (žr. pirmiau pateiktas pašalinimo komandas).
- Pastaba: jei norite atidaryti saugyklą tiesiogiai „Codespaces“ aplinkoje (neatlikdami papildomo klonavimo), turėkite omenyje, kad „Codespaces“ sukurs devcontainer aplinką ir vis tiek gali parengti daugiau, nei jums reikia.

#### Patarimai

- Jei norite redaguoti, klonavimo URL visada pakeiskite savo išsišakotos saugyklos URL/ir atlikti įrašą.
- Jei vėliau prireiks daugiau istorijos ar failų, galite juos gauti arba pakoreguoti retojo išsiregistravimo nustatymus, įtraukdami papildomus aplankus.

## Kodo paleidimas

Šiame kurse pateikiama „Jupyter“ užrašinių serija, kurią galite paleisti ir praktiškai išbandyti DI agentų kūrimą.

„Foundry“ užrašinėse naudojama **„Microsoft Agent Framework“ (MAF)**. `FoundryChatClient` siunčia užklausas į jūsų „Foundry“ projekto **„Responses API“**. Agentas ir jo „Python“ įrankiai veikia branduolyje; iškvietus `as_agent()` priglobtas agentas nepaskelbiamas.

Toliau pateiktos instrukcijos taikomos `*-python-agent-framework.ipynb` užrašinėms. Kitiems „Python“ pavyzdžiams, įskaitant atskiras „Azure OpenAI“ ir vietinio modelio užrašines, taikomi atskiri būtini reikalavimai.

## Būtinos sąlygos

- Python 3.12 arba naujesnė versija
  - **PASTABA**: Jei nesate įdiegę Python3.12, būtinai jį įdiekite. Tada kurdami virtualiąją aplinką naudokite python3.12, kad iš requirements.txt failo būtų įdiegtos tinkamos versijos.
  
    >Pavyzdys

    Sukurkite Python virtualiosios aplinkos aplanką:

    ```bash
    python -m venv venv
    ```

    Tada suaktyvinkite venv aplinką, skirtą:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 arba naujesnė versija: jei naudojate .NET kodo pavyzdžius, būtinai įdiekite [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnę versiją. Tada patikrinkite įdiegtą .NET SDK versiją:

    ```bash
    dotnet --list-sdks
    ```

- **„Azure CLI“** — reikalinga autentifikavimui. Įdiekite iš [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **„Azure“ prenumerata** — reikalinga norint pasiekti „Microsoft Foundry“ ir „Microsoft Foundry Agent Service“.
- **„Microsoft Foundry“ projektas** — projektas su įdiegtu modeliu (pvz., `gpt-5-mini`). Žr. [1 veiksmą](#step-1-create-a-microsoft-foundry-project) toliau.

Į šią saugyklą įtraukėme `requirements.txt` failą su visais „Python“ paketais, reikalingais kodo pavyzdžiams paleisti.

Juos galite įdiegti paleidę šią komandą terminale, būdami saugyklos šakniniame aplanke:

```bash
pip install -r requirements.txt
```

Rekomenduojame sukurti „Python“ virtualiąją aplinką, kad išvengtumėte konfliktų ir problemų.

## „VSCode“ sąranka

Įsitikinkite, kad „VSCode“ naudojate tinkamą „Python“ versiją.

![vaizdas](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## „Microsoft Foundry“ ir „Microsoft Foundry Agent Service“ sąranka

### 1 veiksmas: sukurkite „Microsoft Foundry“ projektą

Užrašinėms paleisti reikia „Microsoft Foundry“ **projekto** su įdiegtu modeliu. Jei jau turite prieigą prie tokio projekto, pereikite prie 2 veiksmo. Kitu atveju sukurkite projektą dabartinėje „Microsoft Foundry“ aplinkoje; telkinio nereikia.

1. Eikite į [ai.azure.com](https://ai.azure.com) ir prisijunkite naudodami savo „Azure“ paskyrą.
2. Pasirinkite **Sukurti projektą** ir vykdykite nurodymus, kad sukurtumėte projektą.
3. Projekte eikite į **Kūrimas** → **Modeliai**, pasirinkite palaikomą modelį ir jį įdiekite.

### 2 veiksmas: gaukite projekto galinį punktą ir modelio diegimo pavadinimą

„Microsoft Foundry“ portale atidarykite savo projektą:

- **Projekto galinis punktas** — eikite į **puslapį „Apžvalga“** ir nukopijuokite galinio punkto URL.

![Projekto prisijungimo eilutė](../../../translated_images/lt/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modelio diegimo pavadinimas** — eikite į **Kūrimas** → **Modeliai**, pasirinkite įdiegtą modelį ir užsirašykite jo diegimo pavadinimą.

### 3 veiksmas: prisijunkite prie „Azure“ naudodami `az login`

Paleiskite `az login` terminale **kompiuteryje arba „Codespace“ aplinkoje, kurioje veikia jūsų „Jupyter“ branduolys**. Pasirinkite prenumeratą, kurioje yra 1 veiksme sukurtas projektas.

#### Asmeninės „Microsoft“ paskyros

Asmeninė „Microsoft“ paskyra (pavyzdžiui, `@hotmail.com` arba `@outlook.com`) su nemokama arba mokama „Azure“ prenumerata gali naudoti šias užrašines. Jums **nereikia** darbo ar mokyklos paskyros arba naujo nuomotojo. Jūsų prenumerata jau susieta su „Microsoft Entra“ nuomotoju, dažnai vadinamu **Numatytuoju katalogu**. Vis tiek reikės pasiekiamo modelio diegimo ir kvotos; už modelio iškvietimus gali būti taikomi mokesčiai.

„Azure“ portale perjunkite į katalogą, kuriame yra jūsų prenumerata, ir nukopijuokite **„Microsoft Entra ID“ → „Apžvalga“ → „Nuomotojo ID“**. Jei CLI jau pasirinkta tinkama prenumerata, `az account show --query tenantId -o tsv` pateikia tą patį ID. Toliau pateiktose vietose pakeiskite pakaitines reikšmes (įskaitant kampinius skliaustus):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Kodėl `az login`?** Šiose užrašinėse naudojamas `AzureCliCredential` todėl jos naudoja jūsų pasirinktą CLI tapatybę, o ne kitą paskyrą, išsaugotą redaktoriaus podėlyje. Modelio API rakto nereikia. Paprastai **nereikia** perduoti `--scope`: SDK paprašo paslaugai skirto prieigos raktą. Jei CLI aiškiai paprašys vėl prisijungti prie „Foundry“ auditorijos, naudokite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Išsaugokite `https://` prefiksą.

#### Suteikite besimokančiajam prieigą prie projekto

Norėdami vykdyti šias užrašines naudojant esamą diegimą, priskirkite **„Foundry User“** (anksčiau vadintą **„Azure AI User“**) „Foundry“ **projektui**, arba lygiavertes duomenų plokštumos teises, paveldėtas iš pirminio ištekliaus. Šis vaidmuo suteikia galimybę vykdyti išvadas projekte ir kurti agentus. Leidimas peržiūrėti ar tvarkyti „Azure“ išteklių savaime nesuteikia prieigos prie duomenų plokštumos. Projekto sukūrimas ir modelio diegimas 1 veiksme yra atskiros administravimo užduotys.

Projekto skiltyje **Prieigos valdymas (IAM)**, prieš priskirdami vaidmenį patikrinkite besimokančiojo prieigą. Jei reikia, paprašykite asmens, turinčio teises priskirti vaidmenis šioje aprėptyje, (pavyzdžiui, **savininko** teises turinčio asmens) paleisti šią komandą. Naudokite besimokančiojo **naudotojo objekto ID projekto nuomotojuje**, o ne jo el. pašto adresą, nuomotojo ID ar prenumeratos ID. Besimokantysis gali jį gauti prisijungęs naudodamas `az ad signed-in-user show --query id -o tsv`. Nukopijuokite visą projekto „Azure“ **ištekliaus ID** (kuris baigiasi `/accounts/<account>/projects/<project>`) ir kurį rasite portalo ypatybėse; tai **nėra** HTTPS galinis punktas.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Tai stabilus vaidmens ID, rekomenduojamas dokumente [„Microsoft Learn“: „Foundry“ vaidmenimis pagrįstas prieigos valdymas](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Naujam priskyrimui įsigalioti gali prireikti kelių minučių.

### 4 veiksmas: sukurkite savo `.env` failą

Nukopijuokite pavyzdžio failą:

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
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Kintamasis | Kur rasti |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | „Foundry“ portalas → jūsų projektas → **puslapis „Apžvalga“** puslapis |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | „Foundry“ portalas → **Kūrimas** → **Modeliai** → jūsų įdiegto modelio diegimo pavadinimas |
| `AZURE_TENANT_ID` (pasirenkama) | Nustatykite 3 veiksme gautą nuomotojo ID, kad prieigos rakto užklausos būtų nukreipiamos į projekto katalogą. Jei nenurodysite, bus naudojamas aktyvus CLI katalogas. |

Daugumoje pamokų to pakanka! Užrašinės automatiškai autentifikuosis per jūsų `az login` seansą.

### 5 veiksmas: įdiekite „Python“ priklausomybes

```bash
pip install -r requirements.txt
```

Paleiskite šią komandą anksčiau sukurtoje virtualiojoje aplinkoje, tada pasirinkite tą aplinką kaip užrašinės „Jupyter“ branduolį.

### Patikrinkite sąranką

- [ ] Paleiskite `az account show` branduolio aplinkoje. Patikrinkite `tenantId` ir prenumeratą `id` pagal katalogą ir prenumeratą, nurodytus „Azure“ portale esančiame „Foundry“ projekte.
- [ ] Paleiskite `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Laiko žyma reiškia, kad „Entra“ išdavė „Foundry“ prieigos raktą; užklausa neleidžia išspausdinti paties prieigos rakto. Tai **ne** patikrina projekto teises.
- [ ] Atidarykite tos prenumeratos „Foundry“ išteklių ir projektą. Palyginkite jų **„Apžvalga“ → „Projekto galinis punktas“** su `AZURE_AI_PROJECT_ENDPOINT` jūsų `.env`įrašu, įskaitant paskyros pagrindinio kompiuterio vardą ir `/api/projects/<project-name>`. Patikrinkite diegimo pavadinimą tame pačiame projekte. Vien URL neatskleidžia prenumeratos ar nuomotojo.
- [ ] Pakeitę `az login`, `az account set` arba `.env` reikšmę, paleiskite „Jupyter“ branduolį iš naujo, tada vykdykite užrašinę nuo pirmojo langelio. Išankstinis patikrinimas patikrina konfigūraciją ir prieigos rakto gavimą; pirmasis agento paleidimas patikrina prieigą prie paslaugos. Prašydami pagalbos nesidalykite prieigos raktais ar neredaguotais paskyros duomenimis.

## Pasirenkama sąranka: „Foundry IQ“ („Azure AI Search“; 5 ir 16 pamokos)

5 ir 16 pamokose pagal numatytuosius nustatymus naudojama **atmintyje esanti žinių bazė** 5 pamoka niekada nesijungia prie „Search“ paslaugos. 16 pamoka naudoja esamą indeksą tik tada, kai nustatytos **abi** `AZURE_SEARCH_SERVICE_ENDPOINT` ir `AZURE_SEARCH_API_KEY` reikšmės. Indeksas naudojamas tik užklausoms vykdyti, todėl naudokite **užklausos raktą**, o ne administratoriaus raktą. Žr. [16 pamokos būtinas sąlygas](../16-deploying-scalable-agents/README.md#prerequisites) dėl indekso laukų.

Toliau pateikti RBAC veiksmai taikomi atskiram indekso kūrimo vadovui ir jūsų kodui. Praleiskite juos vykdydami pamokų užrašines; jie nesuteikia 16 pamokai galimybės naudoti „Search“ be rakto.

1. **Įjunkite vaidmenimis pagrįstą prieigos valdymą** savo „Search“ tarnyboje:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Priskirkite sau reikiamus vaidmenis** (kurti/įkelti indeksus ir vykdyti užklausas):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Pridėkite galinį punktą** prie savo `.env` failo:

| Kintamasis | Kur rasti |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | „Azure“ portalas → jūsų **„Azure AI Search“** išteklius → **Apžvalga** → URL |
| `AZURE_SEARCH_API_KEY` | Pasirenkamai 16 pamokos integracijai: „Azure“ portalas → jūsų „Search“ tarnyba → **Parametrai** → **Raktai** → **Tvarkyti užklausų raktus** |

> **Kodėl verta nenaudoti rakto?** Administratoriaus raktai suteikia visas rašymo teises į „Search“ tarnybą ir gali nutekėti per `.env` failus. Naudojant RBAC, vietoj jų naudojama jūsų `az login` tapatybė – tas pats „Entra ID“ modelis be raktų, kurį naudoja šio kurso užrašinės (naudodamos `AzureCliCredential` / `DefaultAzureCredential`). Žr. [Prisijungimas prie „Azure AI Search“ naudojant vaidmenis](https://learn.microsoft.com/azure/search/search-security-rbac).

Žr. [„Azure AI Search“ sąrankos vadovą](./AzureSearch.md) visus indekso kūrimo pavyzdžius „Python“ ir .NET kalbomis.

## Papildoma užrašinių, kurios tiesiogiai iškviečia „Azure OpenAI“, sąranka

„Azure OpenAI“ variantas 2-ojoje pamokoje ir sistemos pranešimų užrašinė 6-ojoje pamokoje iškviečia **Azure OpenAI** tiesiogiai, o ne per „Foundry“ projektą. Toliau nurodytus kintamuosius nustatykite tik pavyzdžiams, kuriuose jie naudojami; jie nėra būtini `*-python-agent-framework.ipynb`.

| Kintamasis | Kur jį rasti |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portale → jūsų **Azure OpenAI** išteklius → **Raktai ir galinis punktas** → Galinis punktas (pvz., `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Jūsų įdiegto modelio pavadinimas (pvz., `gpt-5-mini`) palaikantis „Responses API“ |
| `AZURE_OPENAI_API_KEY` | Pasirinktinis — tik jei vietoj `az login` / Entra ID |

> „Responses API“ naudoja stabilią `/openai/v1/` galinio punkto versiją, todėl `api-version` nereikia. Prisijunkite naudodami `az login` kad galėtumėte naudoti autentifikavimą be rakto per „Entra ID“.

## Alternatyvus teikėjas: „MiniMax“ (Suderinama su „OpenAI“)

[„MiniMax“](https://platform.minimaxi.com/) teikia didelio konteksto modelius (iki 204 tūkst. žetonų) per su „OpenAI“ suderinamą API. Kadangi „Microsoft Agent Framework“ `OpenAIChatClient` veikia su bet kuriuo su „OpenAI“ suderinamu galiniu punktu, galite naudoti „MiniMax“ kaip tiesioginę alternatyvą pamokose, kuriose naudojamas `OpenAIChatClient`.

Įtraukite šiuos kintamuosius į savo `.env` failą:

| Kintamasis | Kur jį rasti |
|----------|-----------------|
| `MINIMAX_API_KEY` | [„MiniMax“ platforma](https://platform.minimaxi.com/) → API raktai |
| `MINIMAX_BASE_URL` | Naudokite `https://api.minimax.io/v1` (numatytąją reikšmę) |
| `MINIMAX_MODEL_ID` | Naudojamo modelio pavadinimas (pvz., `MiniMax-M3`) |

**Modelių pavyzdžiai**: `MiniMax-M3` (rekomenduojama), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (greitesni atsakymai). Modelių pavadinimai ir prieinamumas laikui bėgant gali keistis, o prieiga prie konkretaus modelio gali priklausyti nuo jūsų paskyros.

Kodo pavyzdžiai, kuriuose naudojamas `OpenAIChatClient` (pvz., 14-osios pamokos viešbučio rezervavimo darbo eiga) automatiškai aptiks ir naudos jūsų „MiniMax“ konfigūraciją, kai `MINIMAX_API_KEY` nustatytas.

## Alternatyvus teikėjas: „Novita AI“ (Suderinama su „OpenAI“)

[„Novita AI“](https://novita.ai/llm-api) teikia su „OpenAI“ suderinamą API atvirojo kodo ir pažangiems LLM modeliams („DeepSeek“, „Llama“, „Qwen“ ir kiti). Kadangi „Microsoft Agent Framework“ `OpenAIChatClient` veikia su bet kuriuo su „OpenAI“ suderinamu galiniu punktu, galite naudoti „Novita AI“ kaip tiesioginę „Azure OpenAI“ arba „OpenAI“ alternatyvą.

Įtraukite šiuos kintamuosius į savo `.env` failą:

| Kintamasis | Kur jį rasti |
|----------|-----------------|
| `NOVITA_API_KEY` | [„Novita AI“ valdymo skydas](https://novita.ai/settings/key-management) → API raktai |
| `NOVITA_BASE_URL` | Naudokite `https://api.novita.ai/openai/v1` (numatytąją reikšmę) |
| `NOVITA_MODEL_ID` | Naudojamo modelio pavadinimas (pvz., `moonshotai/kimi-k3`) |

**Modelių pavyzdžiai**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. „Novita AI“ taip pat siūlo daugybę kitų atvirojo kodo modelių šeimų („Llama“, „Qwen“, „GLM“ ir kitus) — peržiūrėkite [„Novita AI“ modelių biblioteką](https://novita.ai/llm-api) ir sužinokite, kokie modeliai šiuo metu prieinami ir kokie jų modelių ID.

Dabartiniuose pavyzdžiuose `NOVITA_*` kintamieji nenaudojami automatiškai. Norėdami naudoti „Novita AI“, perduokite šias reikšmes aiškiai, kai kuriate `OpenAIChatClient` naudojamame pavyzdyje.

## Alternatyvus teikėjas: „Foundry Local“ (Paleiskite modelius įrenginyje)

[„Foundry Local“](https://foundrylocal.ai) yra lengva vykdymo aplinka, kuri atsisiunčia, tvarko ir pateikia kalbos modelius **tiesiai jūsų kompiuteryje** per su „OpenAI“ suderinamą API — debesijos nereikia.

Kadangi „Microsoft Agent Framework“ `OpenAIChatClient` veikia su bet kuriuo su „OpenAI“ suderinamu galiniu punktu, „Foundry Local“ yra vietinė tiesioginė „Azure OpenAI“ alternatyva.

**1. Įdiekite „Foundry Local“**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Atsisiųskite ir paleiskite modelį** (taip pat paleidžiama vietinė tarnyba):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Įdiekite „Python“ SDK** naudojamą modeliui įkelti ir vietiniam galiniam punktui paleisti:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Nukreipkite „Microsoft Agent Framework“ į vietinį modelį:**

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

> **Pastaba:** „Foundry Local“ pateikia su „OpenAI“ suderinamą **pokalbių užbaigimo** galinį punktą. Naudokite jį vietiniam kūrimui ir darbui neprisijungus. Norėdami naudotis visomis **„Responses API“** funkcijomis (pvz., būsena pagrįstais pokalbiais ir kt.), naudokite „Azure OpenAI“ arba „Microsoft Foundry“ projektą.

## Papildoma 8-osios pamokos sąranka („Bing“ pagrįsto atsakymų generavimo darbo eiga)

Sąlyginės darbo eigos pavyzdyje 8-ojoje pamokoje naudojama **paieška „Bing“ pagrįstiems atsakymams generuoti**. Tam reikia atskiro mokamo „Bing“ ištekliaus, prijungto prie jūsų „Foundry“ projekto, taip pat įrankį palaikančio modelio diegimo. Paprašykite projekto administratoriaus parengti ir prijungti išteklių; kasdieniams užrašinės naudotojams tereikia turėti teisę naudotis esamu projekto ryšiu. Žr. [„Bing Search“ įrankius naudojančių agentų atsakymų pagrindimas](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) ir susipažinkite su dabartiniais sąrankos veiksmais.

Nustatykite šį kintamąjį faile `.env` jei ketinate paleisti pavyzdį:

| Kintamasis | Kur jį rasti |
|----------|-----------------|
| `BING_CONNECTION_ID` | Savo „Foundry“ projekte atidarykite **Ryšiai**, pasirinkite „Bing Search“ ryšį ir nukopijuokite visą projekto ryšio ID. Žr. [„Bing Search“ sąrankos vadovą](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Trikčių šalinimas

### „Nepavyko autentifikuotis nuomotojuje“ arba AADSTS klaidos

Patikrinkite projekto katalogą, tada paleiskite `az login --tenant "<tenant-id>"` ir dar kartą pasirinkite jo prenumeratą. Jei nustatėte `AZURE_TENANT_ID`, jo reikšmė turi sutapti. Užbaikite visus interaktyvaus MFA arba sutikimo veiksmus. Jei klaida išlieka, diagnozuokite ją pagal konkretų AADSTS kodą; naujo katalogo sukūrimas nesuteikia prieigos prie esamo projekto.

### 401 arba 403 „PermissionDenied“

Klaida **401** paprastai reiškia, kad tarnyba nepriėmė prieigos raktuko: patikrinkite prisijungimą, nuomotoją, projekto galinį punktą ir prieigos raktuko auditoriją puslapyje [Patikrinkite sąranką](#verify-your-setup). Klaida **403** po sėkmingo prieigos raktuko gavimo paprastai reiškia, kad prisijungusiam subjektui trūksta vaidmens **„Foundry User“** šiame projekte. Prieš bandydami dar kartą, patikrinkite efektyvų priskyrimą, aprėptį ir teisių įsigaliojimo laiką. Sėkmingas tiesioginis „Azure OpenAI“ modelio iškvietimas neįrodo, kad turite prieigą prie „Foundry Agent Service“.

### Terminalas veikia, bet užrašinė — ne

„VS Code“ pasirinkite **Pasirinkti branduolį** ir nurodykite „Python“ aplinką, kurioje įdiegėte `requirements.txt`. Jei nesate tikri, užrašinėje patikrinkite `import sys; print(sys.executable)` . Vietiniame terminale, nuotoliniame branduolyje ir „Codespace“ gali būti naudojamos skirtingos CLI sesijos. Prisijunkite aplinkoje, kurioje veikia branduolys, patikrinkite, ar pasenusios apvalkalo kintamųjų reikšmės nepakeičia `.env`, iš naujo paleiskite branduolį ir vykdykite nuo pirmosios langelio. „VS Code“ „Azure“ paskyra gali skirtis nuo `az account show`; šios užrašinės sąmoningai naudoja pastarąją.

Jei kitame pavyzdyje naudojamas `DefaultAzureCredential`, [jo kredencialų parinkimo mechanizmas](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) gali pirmiau už CLI pasirinkti aplinkoje sukonfigūruotą paslaugos pagrindinį subjektą, valdomąją tapatybę arba talpykloje saugomą „VS Code“ tapatybę. Patikrinkite, kuri tapatybė turi projekto vaidmenį. Vietinei CLI pagrįstai užduočiai naudokite `AzureCliCredential` o ne suteikite teises netinkamai tapatybei.

### Prisijungimo langas neveikia „Windows“ sistemoje arba jo negalima atidaryti nuotoliniu būdu

Jei kyla „Windows Web Account Manager“ (WAM) klaida, pabandykite prisijungti per naršyklę: paleiskite `az config set core.enable_broker_on_windows=false`, tada `az login --tenant "<tenant-id>"`. Norėdami vėl naudoti WAM, grąžinkite parinkties reikšmę į `true` . Jei naudojate „Codespaces“, SSH ar kitą aplinką be naršyklės, nuotoliniame terminale paleiskite `az login --tenant "<tenant-id>" --use-device-code` **ir nuotoliniame terminale** vykdykite nurodymus. Žr. [interaktyvų prisijungimą prie „Azure CLI“](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL sertifikatų tikrinimo klaidos „macOS“ sistemoje

Jei naudojate „macOS“ ir susiduriate su tokia klaida:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Tai žinoma „Python“ problema „macOS“ sistemoje, kurioje sistemos SSL sertifikatai automatiškai nepatvirtinami. Išbandykite šiuos sprendimus nurodyta tvarka:

**1 parinktis: paleiskite „Python“ scenarijų „Install Certificates“ (rekomenduojama)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2 parinktis: įdiekite ir naudokite `truststore`**

```bash
pip install truststore
```

Tada prieš atlikdami tinklo užklausas pridėkite toliau pateiktą eilutę užrašinės arba scenarijaus pradžioje:

```python
import truststore
truststore.inject_into_ssl()
```

## Įstrigote?

Jei kyla problemų vykdant šią sąranką, prisijunkite prie mūsų <a href="https://discord.gg/kzRShWzttr" target="_blank">„Azure AI Community“ „Discord“ serverio</a> arba <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">praneškite apie problemą</a>.

## Kita pamoka

Dabar galite vykdyti šio kurso kodą. Sėkmės toliau tyrinėjant dirbtinio intelekto agentų pasaulį! 

[Įvadas į DI agentus ir agentų naudojimo atvejus](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->