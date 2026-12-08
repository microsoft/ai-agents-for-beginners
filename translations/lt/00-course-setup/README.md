# Kurso paruošimas

## Įvadas

Šioje pamokoje sužinosite, kaip paleisti šio kurso kodo pavyzdžius.

## Prisijunkite prie kitų besimokančiųjų ir gaukite pagalbos

Prieš klonuodami saugyklą, prisijunkite prie [AI Agents For Beginners Discord kanalo](https://aka.ms/ai-agents/discord) ir gaukite pagalbos dėl paruošimo, atsakymų į klausimus apie kursą arba susisiekite su kitais besimokančiaisiais.

## Klonuokite šią saugyklą arba susikurkite jos atšaką

Norėdami pradėti, klonuokite GitHub saugyklą arba susikurkite jos atšaką. Taip turėsite savo kurso medžiagos versiją, kurioje galėsite paleisti, išbandyti ir keisti kodą!

Tai galite padaryti spustelėję nuorodą <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">sukurti saugyklos atšaką</a>

Dabar turėtumėte turėti savo šio kurso saugyklos atšaką, pasiekiamą šia nuoroda:

![Saugyklos atšaka](../../../translated_images/lt/forked-repo.33f27ca1901baa6a.webp)

### Paviršinis klonavimas (rekomenduojama praktiniams užsiėmimams / Codespaces)

  >Visa saugykla gali būti didelė (~3 GB) jei atsisiunčiate visą istoriją ir visus failus. Jei dalyvaujate tik praktiniuose užsiėmimuose arba jums reikia tik kelių pamokų aplankų, paviršinio klonavimo (arba pasirinktinio klonavimo) metu atsisiunčiama gerokai mažiau duomenų.

#### Greitas paviršinis klonavimas – minimali istorija, visi failai

Pakeiskite `<your-username>` toliau pateiktose komandose savo atšakos URL adresu (arba pirminės saugyklos URL adresu, jei pageidaujate).

Norėdami klonuoti tik naujausią įrašų istoriją (atsisiunčiama nedaug duomenų):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Norėdami klonuoti konkrečią šaką:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Dalinis (pasirinktinis) klonavimas – minimalus duomenų objektų kiekis ir tik pasirinkti aplankai

Čia naudojamas dalinis klonavimas ir sparse-checkout (reikia Git 2.25+; rekomenduojama nauja Git versija, palaikanti dalinį klonavimą):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pereikite į saugyklos aplanką:

```bash
cd ai-agents-for-beginners
```

Tada nurodykite, kurių aplankų norite (toliau pateiktame pavyzdyje nurodyti du aplankai):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Jei po klonavimo ir failų patikrinimo jums reikia tik failų ir norite atlaisvinti vietos (be git istorijos), ištrinkite saugyklos metaduomenis (💀negrįžtamas veiksmas – prarasite visas Git funkcijas):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces naudojimas (rekomenduojama, kad nereikėtų vietoje atsisiųsti didelio duomenų kiekio)

- Sukurkite naują šios saugyklos Codespace naudodami [GitHub sąsają](https://github.com/codespaces).  

- Naujai sukurtos Codespace aplinkos terminale paleiskite vieną iš pirmiau pateiktų paviršinio/pasirinktinio klonavimo komandų, kad į Codespace darbo sritį atsisiųstumėte tik reikiamus pamokų aplankus.
- Pasirinktinai: klonavę Codespaces aplinkoje, pašalinkite .git, kad atlaisvintumėte daugiau vietos (žr. pirmiau pateiktas šalinimo komandas).
- Pastaba: jei norite atidaryti saugyklą tiesiogiai Codespaces aplinkoje (papildomai neklonuodami), atminkite, kad Codespaces sukurs devcontainer aplinką ir vis tiek gali paruošti daugiau išteklių, nei jums reikia.

#### Patarimai

- Jei norite redaguoti/kurti įrašus, visada pakeiskite klonavimo URL savo atšakos adresu.
- Jei vėliau prireiks daugiau istorijos ar failų, galite juos atsisiųsti arba pakoreguoti sparse-checkout, kad būtų įtraukti papildomi aplankai.

## Kodo paleidimas

Šiame kurse pateikiama Jupyter užrašinių, kurias galite paleisti ir įgyti praktinės AI agentų kūrimo patirties.

Foundry užrašinėse naudojama **Microsoft Agent Framework (MAF)**. `FoundryChatClient` siunčia užklausas į **jūsų Foundry projekto Responses API**. Agentas ir jo Python įrankiai veikia branduolyje; iškvietus `as_agent()` priegloboje veikiantis agentas nepaskelbiamas.

Toliau pateiktos instrukcijos taikomos `*-python-agent-framework.ipynb` užrašinėms. Kiti Python pavyzdžiai, įskaitant atskiras Azure OpenAI ir vietinių modelių užrašines, turi savus išankstinius reikalavimus.

## Reikalavimai

- Python 3.12+
  - **PASTABA**: Jei nesate įdiegę Python3.12, būtinai ją įdiekite. Tada sukurkite venv naudodami python3.12, kad būtų įdiegtos tinkamos requirements.txt faile nurodytos versijos.
  
    >Pavyzdys

    Sukurkite Python venv katalogą:

    ```bash
    python -m venv venv
    ```

    Tada aktyvinkite venv aplinką atitinkamai sistemai:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: jei naudojate .NET kodo pavyzdžius, būtinai įdiekite [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnę versiją. Tada patikrinkite įdiegtą .NET SDK versiją:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** – reikalinga autentifikavimui. Įdiekite iš [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure prenumerata** – reikalinga prieigai prie Microsoft Foundry ir Microsoft Foundry Agent Service.
- **Microsoft Foundry projektas** – projektas su įdiegtu modeliu (pvz., `gpt-5-mini`). Žr. [1 veiksmą](#step-1-create-a-microsoft-foundry-project) toliau.

Šios saugyklos šakniniame kataloge pateikėme `requirements.txt` failą, kuriame yra visi Python paketai, reikalingi kodo pavyzdžiams paleisti.

Juos galite įdiegti saugyklos šakninio katalogo terminale paleidę šią komandą:

```bash
pip install -r requirements.txt
```

Rekomenduojame sukurti Python virtualiąją aplinką, kad išvengtumėte konfliktų ir problemų.

## VSCode paruošimas

Įsitikinkite, kad VSCode naudojate tinkamą Python versiją.

![paveikslėlis](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry ir Microsoft Foundry Agent Service paruošimas

### 1 veiksmas: sukurkite Microsoft Foundry projektą

Užrašinėms paleisti reikia Microsoft Foundry **projekto** su įdiegtu modeliu. Jei jau turite prieigą prie tokio projekto, pereikite prie 2 veiksmo. Kitu atveju sukurkite projektą dabartinėje Microsoft Foundry aplinkoje; telkinys nebūtinas.

1. Eikite į [ai.azure.com](https://ai.azure.com) ir prisijunkite naudodami savo Azure paskyrą.
2. Pasirinkite **Create project** ir vykdykite nurodymus, kad sukurtumėte projektą.
3. Projekte eikite į **Build** → **Models**, pasirinkite palaikomą modelį ir jį įdiekite.

### 2 veiksmas: raskite projekto galinį tašką ir modelio diegimo pavadinimą

Savo projekte Microsoft Foundry portale:

- **Projekto galinis taškas** – eikite į **Overview** puslapį ir nukopijuokite galinio taško URL adresą.

![Projekto ryšio eilutė](../../../translated_images/lt/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modelio diegimo pavadinimas** – eikite į **Build** → **Models**, pasirinkite įdiegtą modelį ir pasižymėkite jo diegimo pavadinimą.

### 3 veiksmas: prisijunkite prie Azure naudodami `az login`

Paleiskite `az login` terminale **kompiuteryje arba Codespace aplinkoje, kurioje veikia jūsų Jupyter branduolys**. Pasirinkite prenumeratą, kurioje yra 1 veiksmo projektas.

#### Asmeninės Microsoft paskyros

Asmeninė Microsoft paskyra (pvz., `@hotmail.com` arba `@outlook.com`) su nemokama arba pagal naudojimą apmokama Azure prenumerata gali naudotis šiomis užrašinėmis. Jums **nereikia** darbo ar mokymo įstaigos paskyros arba naujo nuomotojo. Jūsų prenumerata jau susieta su Microsoft Entra nuomotoju, dažnai vadinamu **Default Directory**. Vis tiek reikia prieinamo įdiegto modelio ir kvotos; modelio iškvietimai gali būti mokami.

Azure portale perjunkite į katalogą, kuriame yra jūsų prenumerata, ir nukopijuokite **Microsoft Entra ID → Overview → Tenant ID**. Jei CLI jau pasirinkta tinkama prenumerata, `az account show --query tenantId -o tsv` pateikia tą patį ID. Pakeiskite toliau pateiktus pakaitinius žymeklius (įskaitant kampinius skliaustus):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Kodėl `az login`?** Šios užrašinės naudoja `AzureCliCredential` todėl jos naudoja jūsų pasirinktą CLI tapatybę, o ne kitą rengyklės podėlyje saugomą paskyrą. Modelio API rakto nereikia. Paprastai **nereikia** perduoti `--scope`: SDK paprašo tarnybai skirto prieigos atpažinimo žetono. Jei CLI aiškiai prašo dar kartą prisijungti Foundry auditorijai, naudokite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Palikite `https://` priešdėlį.

#### Suteikite besimokančiajam prieigą prie projekto

Norėdami paleisti šias užrašines su jau įdiegtu modeliu, naudokite **Foundry User** (anksčiau vadintą **Azure AI User**) vaidmenį **Foundry projekte**, arba lygiavertes duomenų lygmens teises, paveldėtas iš pirminio ištekliaus. Šis vaidmuo suteikia galimybę vykdyti modelio užklausas projekte ir kurti agentus. Vien teisė peržiūrėti arba valdyti Azure išteklių nesuteikia duomenų lygmens prieigos. Projekto kūrimas ir modelio diegimas 1 veiksme yra atskiros administravimo užduotys.

Projekto **Access control (IAM)**, dalyje prieš pridėdami vaidmenį patikrinkite besimokančiojo prieigą. Jei reikia, paprašykite asmens, turinčio teisę priskirti vaidmenis toje srityje (pavyzdžiui, **Owner** vaidmenį turinčio asmens) paleisti šią komandą. Naudokite besimokančiojo **naudotojo objekto ID projekto nuomotojuje**, o ne el. pašto adresą, nuomotojo ar prenumeratos ID. Prisijungęs besimokantysis gali jį gauti naudodamas `az ad signed-in-user show --query id -o tsv`. Nukopijuokite visą projekto Azure **ištekliaus ID** (kuris baigiasi `/accounts/<account>/projects/<project>`) iš jo ypatybių portale; tai **nėra** HTTPS galinis taškas.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Tai stabilus vaidmens ID, rekomenduojamas [Microsoft Learn: vaidmenimis pagrįsta Foundry prieigos kontrolė](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Palaukite kelias minutes, kol naujas priskyrimas įsigalios.

### 4 veiksmas: sukurkite savo `.env` failą

Nukopijuokite pavyzdinį failą:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Atidarykite `.env` ir įrašykite šias dvi reikšmes:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Kintamasis | Kur rasti |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portalas → jūsų projektas → **Overview** puslapis |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portalas → **Build** → **Models** → jūsų įdiegto modelio diegimo pavadinimas |
| `AZURE_TENANT_ID` (pasirinktinai) | Nustatykite 3 veiksme gautą nuomotojo ID, kad žetonų užklausos būtų susietos su projekto katalogu. Palikite nenustatytą, jei norite naudoti aktyvų CLI katalogą. |

Daugumai pamokų to pakanka! Užrašinės automatiškai autentifikuosis per jūsų `az login` seansą.

### 5 veiksmas: įdiekite Python priklausomybes

```bash
pip install -r requirements.txt
```

Paleiskite tai anksčiau sukurtoje virtualiojoje aplinkoje, tada pasirinkite tą aplinką kaip užrašinės Jupyter branduolį.

### Patikrinkite paruoštą aplinką

- [ ] Paleiskite `az account show` branduolio aplinkoje. Patikrinkite `tenantId` ir prenumeratą `id` palygindami su Azure portale prie Foundry projekto nurodytais katalogu ir prenumerata.
- [ ] Paleiskite `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Laiko žyma reiškia, kad Entra išdavė Foundry žetoną; užklausa neleidžia išspausdinti paties žetono. Taip **netikrinamos** projekto teisės.
- [ ] Atidarykite tos prenumeratos Foundry išteklių ir projektą. Palyginkite jo **Overview → Project endpoint** su `AZURE_AI_PROJECT_ENDPOINT` savo faile `.env`, įskaitant paskyros pagrindinio kompiuterio vardą ir `/api/projects/<project-name>`. Patikrinkite diegimo pavadinimą tame pačiame projekte. Vien URL nenurodo prenumeratos ar nuomotojo.
- [ ] Po `az login`, `az account set` arba `.env` redagavimo iš naujo paleiskite Jupyter branduolį, tada paleiskite užrašinę nuo pirmojo langelio. Pirminė patikra tikrina konfigūraciją ir žetono gavimą; pirmasis agento paleidimas patikrina prieigą prie tarnybos. Prašydami pagalbos nesidalykite žetonais ar nenuasmeninta paskyros išvestimi.

## Pasirinktinis paruošimas: Foundry IQ (Azure AI Search; 5 ir 16 pamokos)

5 ir 16 pamokose pagal numatytuosius nustatymus naudojama **atmintyje laikoma žinių bazė** . 5 pamoka niekada nesijungia prie Search tarnybos. 16 pamoka pereina prie esamo indekso tik tada, kai **abu** `AZURE_SEARCH_SERVICE_ENDPOINT` ir `AZURE_SEARCH_API_KEY` yra nustatyti. Ji tik siunčia užklausas indeksui, todėl naudokite **užklausų raktą**, o ne administratoriaus raktą. Indekso laukus žr. [16 pamokos išankstiniuose reikalavimuose](../16-deploying-scalable-agents/README.md#prerequisites) .

Toliau pateikti RBAC veiksmai taikomi atskiram indekso kūrimo vadovui ir jūsų pačių kodui. Pamokų užrašinėms juos praleiskite; jie neįjungia Search naudojimo be rakto 16 pamokoje.

1. **Įjunkite vaidmenimis pagrįstą prieigą** savo paieškos tarnyboje:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Priskirkite sau reikiamus vaidmenis** (kurti/įkelti indeksus ir teikti užklausas):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Pridėkite galinį tašką** į savo `.env` failą:

| Kintamasis | Kur rasti |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portalas → jūsų **Azure AI Search** išteklius → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Pasirinktinei 16 pamokos integracijai: Azure portalas → jūsų paieškos tarnyba → **Settings** → **Keys** → **Manage query keys** |

> **Kodėl verta naudoti prieigą be rakto?** Administratoriaus raktai suteikia visas rašymo į paieškos tarnybą teises ir gali nutekėti per `.env` failus. Naudojant RBAC, vietoj jų naudojama jūsų `az login` tapatybė – tas pats Entra ID prieigos be rakto modelis, kurį naudoja kurso užrašinės (per `AzureCliCredential` / `DefaultAzureCredential`). Žr. [Prisijungimas prie Azure AI Search naudojant vaidmenis](https://learn.microsoft.com/azure/search/search-security-rbac).

Išsamius indeksų kūrimo naudojant Python ir .NET pavyzdžius rasite [Azure AI Search paruošimo vadove](./AzureSearch.md) .

## Papildomas užrašinių, tiesiogiai iškviečiančių Azure OpenAI, paruošimas

„Lesson 2“ „Azure OpenAI“ variantas ir „Lesson 6“ sistemos pranešimų užrašinė iškviečia **„Azure OpenAI“** tiesiogiai, nenaudodami „Foundry“ projekto. Toliau nurodytus kintamuosius nustatykite tik tiems pavyzdžiams, kuriuose jie naudojami; jų nereikia `*-python-agent-framework.ipynb`.

| Kintamasis | Kur jį rasti |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | „Azure“ portale → jūsų **„Azure OpenAI“** išteklius → **„Keys and Endpoint“** → galinis punktas (pvz., `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | jūsų įdiegto modelio pavadinimas (pvz., `gpt-5-mini`) kuris palaiko „Responses“ API |
| `AZURE_OPENAI_API_KEY` | Pasirenkama — tik jei vietoj `az login` / „Entra ID“ |

> „Responses“ API naudoja stabilią `/openai/v1/` galinio punkto versiją, todėl nereikia `api-version` . Prisijunkite naudodami `az login` ir naudokite autentifikavimą be raktų per „Entra ID“.

## Alternatyvus teikėjas: „MiniMax“ (suderinamas su „OpenAI“)

[„MiniMax“](https://platform.minimaxi.com/) teikia didelio konteksto modelius (iki 204 tūkst. žetonų) per su „OpenAI“ suderinamą API. Kadangi „Microsoft Agent Framework“ `OpenAIChatClient` veikia su bet kuriuo su „OpenAI“ suderinamu galiniu punktu, galite naudoti „MiniMax“ kaip tiesioginę alternatyvą pamokose, kuriose naudojamas `OpenAIChatClient`.

Įtraukite šiuos kintamuosius į savo `.env` failą:

| Kintamasis | Kur jį rasti |
|----------|-----------------|
| `MINIMAX_API_KEY` | [„MiniMax“ platforma](https://platform.minimaxi.com/) → API raktai |
| `MINIMAX_BASE_URL` | Naudokite `https://api.minimax.io/v1` (numatytąją reikšmę) |
| `MINIMAX_MODEL_ID` | naudojamo modelio pavadinimas (pvz., `MiniMax-M3`) |

**Modelių pavyzdžiai**: `MiniMax-M3` (rekomenduojamas), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (greitesni atsakymai). Modelių pavadinimai ir prieinamumas laikui bėgant gali keistis, o prieiga prie konkretaus modelio gali priklausyti nuo jūsų paskyros.

Kodo pavyzdžiai, kuriuose naudojamas `OpenAIChatClient` (pvz., „Lesson 14“ viešbučio rezervavimo darbo eiga) automatiškai aptiks ir naudos jūsų „MiniMax“ konfigūraciją, kai nustatytas `MINIMAX_API_KEY` .

## Alternatyvus teikėjas: „Novita AI“ (suderinamas su „OpenAI“)

[„Novita AI“](https://novita.ai/llm-api) teikia su „OpenAI“ suderinamą API atvirojo kodo ir pažangiausiems LLM modeliams („DeepSeek“, „Llama“, „Qwen“ ir kitiems). Kadangi „Microsoft Agent Framework“ `OpenAIChatClient` veikia su bet kuriuo su „OpenAI“ suderinamu galiniu punktu, galite naudoti „Novita AI“ kaip tiesioginę „Azure OpenAI“ arba „OpenAI“ alternatyvą.

Įtraukite šiuos kintamuosius į savo `.env` failą:

| Kintamasis | Kur jį rasti |
|----------|-----------------|
| `NOVITA_API_KEY` | [„Novita AI“ valdymo skydas](https://novita.ai/settings/key-management) → API raktai |
| `NOVITA_BASE_URL` | Naudokite `https://api.novita.ai/openai/v1` (numatytąją reikšmę) |
| `NOVITA_MODEL_ID` | naudojamo modelio pavadinimas (pvz., `moonshotai/kimi-k3`) |

**Modelių pavyzdžiai**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. „Novita AI“ taip pat teikia daug kitų atvirojo kodo modelių šeimų („Llama“, „Qwen“, „GLM“ ir kitų) — naujausią sąrašą rasite [„Novita AI“ modelių bibliotekoje](https://novita.ai/llm-api) su šiuo metu prieinamais modeliais ir jų ID.

Dabartiniai pavyzdžiai automatiškai nenaudoja `NOVITA_*` kintamųjų. Norėdami naudoti „Novita AI“, perduokite šias reikšmes aiškiai, kai kuriate `OpenAIChatClient` vykdomame pavyzdyje.

## Alternatyvus teikėjas: „Foundry Local“ (Modelių vykdymas įrenginyje)

[„Foundry Local“](https://foundrylocal.ai) yra lengva vykdymo aplinka, kuri atsisiunčia, tvarko ir pateikia kalbos modelius **visiškai jūsų kompiuteryje** per su „OpenAI“ suderinamą API — nereikia debesijos.

Kadangi „Microsoft Agent Framework“ `OpenAIChatClient` veikia su bet kuriuo su „OpenAI“ suderinamu galiniu punktu, „Foundry Local“ yra tiesioginė vietinė „Azure OpenAI“ alternatyva.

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

> **Pastaba:** „Foundry Local“ pateikia su „OpenAI“ suderinamą **„Chat Completions“** galinį punktą. Naudokite jį vietinei plėtrai ir darbui neprisijungus. Norėdami naudotis visomis **„Responses“ API** funkcijomis (būseną išsaugančiais pokalbiais ir kt.), naudokite „Azure OpenAI“ arba „Microsoft Foundry“ projektą.

## Papildoma „Lesson 8“ sąranka („Bing“ pagrindu veikianti darbo eiga)

Sąlyginės darbo eigos pavyzdyje iš „Lesson 8“ naudojama **„Grounding with Bing Search“**. Tam reikia atskiro mokamo „Bing“ ištekliaus, prijungto prie jūsų „Foundry“ projekto, ir įrankį palaikančio modelio dieginio. Paprašykite projekto administratoriaus paruošti ir prijungti išteklių; kasdieniam darbui su užrašine naudotojams tereikia teisės naudoti esamą projekto jungtį. Žr. [Agentų susiejimas su „Bing Search“ įrankiais](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) kur rasite naujausias sąrankos instrukcijas.

Nustatykite šį kintamąjį faile `.env` jei ketinate vykdyti pavyzdį:

| Kintamasis | Kur jį rasti |
|----------|-----------------|
| `BING_CONNECTION_ID` | „Foundry“ projekte atidarykite **„Connections“**, pasirinkite „Bing Search“ jungtį ir nukopijuokite visą projekto jungties ID. Žr. [„Bing Search“ sąrankos vadovą](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Trikčių šalinimas

### „Autentifikavimas nuomotojuje nepavyko“ arba AADSTS klaidos

Patikrinkite projekto katalogą, tada paleiskite `az login --tenant "<tenant-id>"` ir dar kartą pasirinkite jo prenumeratą. Jei nustatėte `AZURE_TENANT_ID`, jis turi sutapti. Užbaikite bet kokį interaktyvų MFA arba sutikimo veiksmą. Jei klaida išlieka, diagnozuokite ją pagal konkretų AADSTS kodą; naujo katalogo sukūrimas nesuteikia prieigos prie esamo projekto.

### 401 arba 403 „PermissionDenied“

A **401** paprastai reiškia, kad tarnyba nepriėmė prieigos raktą: patikrinkite prisijungimą, nuomotoją, projekto galinį punktą ir prieigos rakto auditoriją skiltyje [Sąrankos patikra](#verify-your-setup). A **403** po sėkmingo prieigos rakto gavimo paprastai reiškia, kad prisijungusiam subjektui nesuteikta **„Foundry User“** teisė tame projekte. Prieš bandydami dar kartą patikrinkite galiojantį priskyrimą, aprėptį ir pakeitimų įsigaliojimo laiką. Sėkmingas tiesioginis „Azure OpenAI“ modelio iškvietimas neįrodo, kad turite prieigą prie „Foundry Agent Service“.

### Terminalas veikia, bet užrašinė — ne

VS Code pasirinkite **„Select Kernel“** ir nurodykite „Python“ aplinką, kurioje įdiegėte `requirements.txt`. Jei nesate tikri, užrašinėje patikrinkite `import sys; print(sys.executable)` . Vietinis terminalas, nuotolinis branduolys ir „Codespace“ gali naudoti skirtingas CLI sesijas. Prisijunkite ten, kur veikia branduolys, patikrinkite, ar pasenusios aplinkos kintamųjų reikšmės nepakeičia `.env`, paleiskite branduolį iš naujo ir vykdykite iš naujo nuo pirmo langelio. VS Code „Azure“ paskyra gali skirtis nuo `az account show`; šiose užrašinėse sąmoningai naudojama pastaroji.

Jei kitame pavyzdyje naudojama `DefaultAzureCredential`, [jos kredencialų grandinė](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) gali pasirinkti aplinkoje sukonfigūruotą paslaugos pagrindinį subjektą, valdomą tapatybę arba talpykloje saugomą VS Code tapatybę anksčiau nei CLI. Patikrinkite, kuri tapatybė turi projekto vaidmenį. Vietinei užduočiai, kurioje naudojama CLI, rinkitės `AzureCliCredential` užuot priskyrę teises nenumatytai tapatybei.

### Prisijungimo langas neveikia sistemoje „Windows“ arba neatsidaro nuotoliniu būdu

Jei kyla „Windows Web Account Manager“ (WAM) klaida, pabandykite prisijungti per naršyklę: paleiskite `az config set core.enable_broker_on_windows=false`, tada `az login --tenant "<tenant-id>"`. Norėdami vėl naudoti WAM, nustatykite parinktį į `true` . „Codespaces“, SSH ar kitoje aplinkoje be naršyklės paleiskite `az login --tenant "<tenant-id>" --use-device-code` **nuotoliniame terminale** ir vykdykite nurodymus. Žr. [interaktyvų prisijungimą prie „Azure CLI“.](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL sertifikato tikrinimo klaidos sistemoje „macOS“

Jei naudojate „macOS“ ir susiduriate su tokia klaida:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Tai žinoma „Python“ problema sistemoje „macOS“: sistemos SSL sertifikatai automatiškai nepatvirtinami. Išbandykite šiuos sprendimus iš eilės:

**1 parinktis: paleiskite „Python“ sertifikatų diegimo scenarijų (rekomenduojama)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2 parinktis: įdiekite ir naudokite `truststore`**

```bash
pip install truststore
```

Tada, prieš atlikdami bet kokias tinklo užklausas, užrašinės arba scenarijaus pradžioje pridėkite:

```python
import truststore
truststore.inject_into_ssl()
```

## Užstrigote?

Jei kyla problemų vykdant šią sąranką, prisijunkite prie mūsų <a href="https://discord.gg/kzRShWzttr" target="_blank">„Azure AI Community“ „Discord“ serverio</a> arba <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">praneškite apie problemą</a>.

## Kita pamoka

Dabar galite vykdyti šio kurso kodą. Sėkmės toliau pažįstant dirbtinio intelekto agentų pasaulį! 

[Įvadas į DI agentus ir agentų naudojimo atvejus](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->