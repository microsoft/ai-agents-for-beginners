# Kursuse seadistamine

## Sissejuhatus

Selles õppetükis käsitletakse, kuidas käivitada selle kursuse koodinäiteid.

## Liitu teiste õppijatega ja saa abi

Enne oma hoidla kloonimise alustamist liitu [AI Agents For Beginners Discordi kanaliga](https://aka.ms/ai-agents/discord), et saada abi seadistamisel, esitada küsimusi kursuse kohta või suhelda teiste õppijatega.

## Klooni või hargne see hoidla

Alustamiseks klooni või hargne GitHubi hoidla. See loob sinu enda versiooni kursuse materjalist, et saaksid koodi käivitada, testida ja kohandada!

Seda saab teha klõpsates lingil <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">hargne hoidla</a>

Nüüd peaks sul olema selle kursuse oma hargnenud versioon järgmise lingi kaudu:

![Hargnenud hoidla](../../../translated_images/et/forked-repo.33f27ca1901baa6a.webp)

### Madalalolev kloon (soovitatav töötubade ja Codespaces'i jaoks)

  > Täielik hoidla võib olla suur (~3 GB), kui laadid alla kogu ajaloo ja kõik failid. Kui osaled ainult töötubades või vajad vaid mõnda õppetükikataloogi, laadib madalalolev kloon (või hõre kloon) palju vähem alla.

#### Kiire madalalolev kloon — minimaalne ajalugu, kõik failid

Asenda allolevates käskudes `<your-username>` oma hargne URL-iga (või eelistusel ülalhoidla URL-iga).

Klooni ainult viimase commit'i ajalugu (väike allalaadimine):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Konkreetse haru kloonimiseks:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Osaline (hõre) kloon — minimaalsed mahud + ainult valitud kaustad

See kasutab osalist klooni ja sparse-checkout'i (nõuab Git 2.25+ ja on soovitatav kaasaegne Git osalise klooni toega):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Liigu hoidla kausta:

```bash
cd ai-agents-for-beginners
```

Seejärel määra, milliseid kaustu soovid (alltoodud näide näitab kahte kausta):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Pärast kloonimist ja failide kontrollimist, kui vajad ainult faile ja soovid ruumi vabastada (ilma git ajaloota), palun kustuta hoidla metaandmed (💀 pöördumatu — kaotad kogu Git funktsionaalsuse):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces'i kasutamine (soovitatav, et vältida kohalikke suuri allalaadimisi)

- Loo uus Codespace selle hoidla jaoks [GitHub UI-s](https://github.com/codespaces).  

- Uue loodud Codespace'i terminalis käivita üks ülaltoodud madalaloleva või hõreda klooni käskudest, et tuua Codespace'i tööruumi vaid vajalikud õppetükikataloogid.
- Valikuline: pärast kloonimist Codespaces'i sees eemalda .git, et vabastada lisaruumi (vt ülaltoodud eemaldamiskäske).
- Märkus: kui eelistad avada hoidla otse Codespaces'is (ilma lisakloonita), ole teadlik, et Codespaces konstrueerib devcontainer keskkonna ja võib endiselt ette valmistada rohkem kui vajad.

#### Näpunäited

- Asenda klooni URL alati oma hargnega, kui soovid muuta/commiteerida.
- Kui vajad hiljem rohkem ajalugu või faile, võid neid hankida või muuta sparse-checkout seadeid täiendavate kaustade lisamiseks.

## Koodi käivitamine

See kursus pakub sarja Jupyter Notebokse, mida saad käivitada, et saada praktilist kogemust AI agendide loomisel.

Koodinäited kasutavad **Microsoft Agent Frameworki (MAF)** koos `FoundryChatClient`, mis ühendub **Microsoft Foundry Agent Service V2** (Responses API) kaudu **Microsoft Foundry'ga**.

Kõik Python märkmikud on märgistatud kui `*-python-agent-framework.ipynb`.

## Nõuded

- Python 3.12+
  - **MÄRKUS**: Kui sul pole Python3.12 installitud, veendu, et installiksid selle. Seejärel loo oma venv kasutades python3.12, et tagada õige versioonide paigaldamine requirements.txt failist.
  
    >Näide

    Loo Python venv kataloog:

    ```bash
    python -m venv venv
    ```

    Seejärel aktiveeri venv keskkond:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Näidiskoodide jaoks .NET kasutamisel veenduge, et olete installinud [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuema versiooni. Seejärel kontrollige oma installitud .NET SDK versiooni:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Nõutud autentimiseks. Paigaldage aadressilt [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure tellimus** — Microsoft Foundry ja Microsoft Foundry Agent Service'i juurdepääsuks.
- **Microsoft Foundry projekt** — Projekt, kus on kasutusel mudel (nt `gpt-5-mini`). Vaata [1. sammu](#step-1-create-a-microsoft-foundry-project) allpool.

Oleme lisanud sellesse hoidla juurkausta faili `requirements.txt`, mis sisaldab kõiki vajalikke Python pakette näidiskoodide käivitamiseks.

Saate need paigaldada, käivitades oma terminalis hoidla juurest järgmise käsu:

```bash
pip install -r requirements.txt
```

Soovitame luua Pythoni virtuaalse keskkonna, et vältida konflikte ja probleeme.

## VSCode seadistamine

Veendu, et kasutad VSCode'is õiget Pythoni versiooni.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry ja Microsoft Foundry Agent teenuse seadistamine

### Samm 1: Loo Microsoft Foundry projekt

Sülearvutite käitamiseks vajad Microsoft Foundry **projekti** koos juurutatud mudeliga. Loo projekt otse praeguses Microsoft Foundry kogemuses; keskpunkt (hub) ei ole vajalik.

1. Mine aadressile [ai.azure.com](https://ai.azure.com) ja logi sisse oma Azure kontoga.
2. Vali **Create project** ja järgi juhiseid, et luua oma projekt.
3. Projekti sees juuruta mudel (nt `gpt-5-mini`) valides **Models + Endpoints** → **Deploy model**.

### Samm 2: Leia oma projekti lõpp-punkti (endpoint) ja mudeli juurutamise nimi

Oma projekti Microsoft Foundry portaalis:

- **Project Endpoint** — Mine lehele **Overview** ja kopeeri lõpp-punkti URL.

![Project Connection String](../../../translated_images/et/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Mine **Models + Endpoints** ja vali oma juurutatud mudel ning märgi üles **Deployment name** (nt `gpt-5-mini`).

### Samm 3: Logi sisse Azure'i kasutades `az login`

Enamik märkmikke autentib teie **Azure CLI sisselogimise** kaudu — kasutades `AzureCliCredential` või `DefaultAzureCredential` (mõlemad võtavad teie `az login` seansi) paketist `azure-identity` — nii et neil ei ole vaja API-võtmeid. Mõned õppetunnid ja valikulised integratsioonid kasutavad API-võtmeid; lisatingimuste jaoks kontrollige iga õppetunni eeltingimusi. Selleks peate olema sisse logitud Azure CLI kaudu.

1. **Paigaldage Azure CLI**, kui seda veel pole: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Logige sisse**, käivitades:

    ```bash
    az login
    ```

    Või kui olete eemal/Kohtkode keskkonnas ilma brauserita:

    ```bash
    az login --use-device-code
    ```

3. **Valige tellimus**, kui seda küsitakse — valige see, mis sisaldab teie Foundry projekti.

4. **Kontrollige**, et olete sisse logitud:

    ```bash
    az account show
    ```

> **Miks `az login`?** Märkmikud autentivad kasutades `AzureCliCredential` (või `DefaultAzureCredential`, mis võtab samuti teie Azure CLI sisselogimise) paketist `azure-identity`. See tähendab, et teie Azure CLI seanss tagab mandaadid — API-võtmeid ega saladusi ei ole teie `.env` failis. See on [turvalisuse parim tava](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Samm 4: Looge oma `.env` fail

Kopeerige näidiskaust:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Avage `.env` ja täitke need kaks väärtust:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Muutuja | Kus seda leida |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portaali → teie projekt → **Ülevaade** leht |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portaali → **Mudelite + lõpp-punktid** → teie juurutatud mudeli nimi |

See ongi kõik enamikuks õppetundideks! Märkmikud autentivad automaatselt teie `az login` seansi kaudu.

### Samm 5: Paigaldage Pythoni sõltuvused

```bash
pip install -r requirements.txt
```

Soovitame seda käivitada selles virtuaalses keskkonnas, mille varem loomise tegite.

## Valikuline seadistamine: Azure AI Search (õppetunnid 5 ja 16)

Õppetunni 5 (Agentic RAG) ja õppetunni 16 märkmikud töötavad kohe välja pakutuna **mälu-põhise teadmistebaasiga** — lisaks Azure ressurssideta. Kui soovite neid toetada tõelise **Azure AI Search** indeksiga, on oluline märkida, et **õppetunni 16 märkmik kasutab praegu võtmega autentimist**: see lülitub mälupõhiselt otsingult Azure AI Searchile ainult siis, kui on määratud **nii** `AZURE_SEARCH_SERVICE_ENDPOINT` **kui ka** `AZURE_SEARCH_API_KEY`, ja muidu jääb mälupõhisele otsingule — seega tõelise indeksi vastu käivitamiseks peate määrama ka administraatori võtme. Võtmeta autentimine Microsoft Entra ID-ga (RBAC) on soovitatav lähenemine teie enda tootmiskoodis, kooskõlas `az login` vooga, mida selles kursuses igal pool kasutatakse.

RBAC sammud allpool kehtivad seadistusjuhendi näidistele ja teie enda koodile. Need ei lülita võtmeta autentimist sisse õppetunni 16 märkmikus; õppetund 16 nõuab endiselt nii lõpp-punkti kui ka administraatori võtit Azure AI Searchi kasutamiseks.

1. **Lülitage rollipõhine juurdepääs sisse** oma otsinguteenusel:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Määra endale vajalikud rollid** (indeksite loomine/laadimine ja päringute tegemine):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Lisa lõpp-punkt** oma `.env` faili:

| Muutuja | Kus see asub |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portaal → sinu **Azure AI Search** ressurss → **Ülevaade** → URL |
| `AZURE_SEARCH_API_KEY` | Nõutud (lõpp-punktiga) Azure AI Search lubamiseks õppetunni 16 märkmikus, mis kasutab võtmepõhist autentimist. Azure portaal → **Seaded** → **Võtmed** → peamine administraatori võti |

> **Miks võtmeta?** Administraatori võtmed annavad täieliku kirjutamisõiguse sinu otsinguteenusele ja võivad lekkida `.env` failide kaudu. RBAC-iga kasutatakse selle asemel sinu `az login` identiteeti — sama võtmeta Entra ID mustrit, mida kursuse märkmikud kasutavad (kaudu `AzureCliCredential` / `DefaultAzureCredential`). Vaata lähemalt [Ühenda Azure AI Searchiga rollide abil](https://learn.microsoft.com/azure/search/search-security-rbac).

Vaata [Azure AI Search ülesseadmise juhendit](./AzureSearch.md) täispikkade näidete jaoks indeksite loomisel Pythonis ja .NET-is.

## Täiendav seadistus õppetundidele, mis kutsuvad Azure OpenAI otseselt (õppetunnid 6 ja 8)

Mõned märkmikud õppetundides 6 ja 8 kutsuvad **Azure OpenAI** otseselt (kasutades **Responses API-t**) ilma Microsoft Foundry projekti kasutamata. Need näited kasutasid varem GitHubi mudeleid, mis on aegunud ja ei toeta Responses API-t. Lisa need muutujad oma `.env` faili:

| Muutuja | Kus seda leida |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portaal → teie **Azure OpenAI** ressurss → **Võtmed ja lõpp-punkt** → Lõpp-punkt (nt `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Teie kasutusele võetud mudeli nimi (nt `gpt-5-mini`), mis toetab Responses API-t |
| `AZURE_OPENAI_API_KEY` | Valikuline — ainult kui kasutate võtmepõhist autentimist `az login` / Entra ID asemel |

> Responses API kasutab stabiilset `/openai/v1/` lõpp-punkti, seega `api-version` pole vajalik. Logige sisse `az login` abil, et kasutada võtmeta Entra ID autentimist.

## Alternatiivne pakkuja: MiniMax (OpenAI-ga ühilduv)

[MiniMax](https://platform.minimaxi.com/) pakub suure kontekstiga mudeleid (kuni 204K tokenit) OpenAI-ga ühilduva API kaudu. Kuna Microsoft Agent Frameworki `OpenAIChatClient` töötab mis tahes OpenAI-ga ühilduva lõpp-punktiga, saate kasutada MiniMaxi kui plug-and-play alternatiivi õppetundidele, mis kasutavad `OpenAIChatClient`.

Lisage need muutujad oma `.env` faili:

| Muutuja | Kus seda leida |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax platvorm](https://platform.minimaxi.com/) → API võtmed |
| `MINIMAX_BASE_URL` | Kasutage `https://api.minimax.io/v1` (vaikeväärtus) |
| `MINIMAX_MODEL_ID` | Kasutatava mudeli nimi (nt `MiniMax-M3`) |

**Näidismudelid**: `MiniMax-M3` (soovitatav), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (kiirem vastamine). Mudelitenimed ja saadavus võivad aja jooksul muutuda ning juurdepääs konkreetsele mudelile võib sõltuda teie kontost.

Koodi näited, mis kasutavad `OpenAIChatClient` (nt õppetund 14 hotelli broneerimise töövoog), tuvastavad ja kasutavad automaatselt teie MiniMax konfiguratsiooni, kui `MINIMAX_API_KEY` on määratud.

## Alternatiivne pakkuja: Novita AI (OpenAI-ühilduv)

[Novita AI](https://novita.ai/llm-api) pakub OpenAI-ga ühilduvat API-t avatud lähtekoodiga ja tipptasemel LLM-idele (DeepSeek, Llama, Qwen ja teised). Kuna Microsoft Agent Frameworki `OpenAIChatClient` töötab iga OpenAI-ga ühilduva lõpp-punktiga, võid kasutada Novita AI-d Azure OpenAI või OpenAI asemel.

Lisa need muutujad oma `.env` faili:

| Muutuja | Kus seda leida |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI juhtpaneel](https://novita.ai/settings/key-management) → API võtmed |
| `NOVITA_BASE_URL` | Kasuta `https://api.novita.ai/openai/v1` (vaikimisi väärtus) |
| `NOVITA_MODEL_ID` | Kasutatava mudeli nimi (nt `moonshotai/kimi-k3`) |

**Näidismudelid**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI majutab ka palju teisi avatud lähtekoodiga mudeliperekondi (Llama, Qwen, GLM ja teised) — vaata [Novita AI mudelite raamatukogu](https://novita.ai/llm-api), et näha praegust saadavate mudelite ja nende mudeli ID-de nimekirja.

Praegused näited ei kasuta automaatselt `NOVITA_*` muutujaid. Novita AI kasutamiseks anna need väärtused selgesõnaliselt, kui koostad `OpenAIChatClient` näites, mida käivitad.

## Alternatiivne pakkuja: Foundry Local (käivita mudelid seadmes)

[Foundry Local](https://foundrylocal.ai) on kerge jooksutamiskeskkond, mis laeb alla, haldab ja pakub keelemudeleid **täielikult sinu enda masinas** OpenAI-ga ühilduva API kaudu — pilve ei ole vaja.

Kuna Microsoft Agent Frameworki `OpenAIChatClient` töötab iga OpenAI-ga ühilduva lõpp-punktiga, on Foundry Local kohalikuks vahetuks alternatiiviks Azure OpenAI-le.

**1. Paigalda Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Lae alla ja käivita mudel** (see käivitab ka kohaliku teenuse):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Paigalda Python SDK**, mida kasutatakse mudeli laadimiseks ja kohaliku lõpp-punkti käivitamiseks:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Suuna Microsoft Agent Framework oma kohalikule mudelile:**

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

> **Märkus:** Foundry Local pakub OpenAI-ga ühilduvat **Chat Completions** lõpp-punkti. Kasuta seda kohaliku arenduse ja võrguühenduseta stsenaariumite jaoks. Täieliku **Responses API** funktsionaalsuse (seisundiga vestlused jne) jaoks kasuta Azure OpenAI või Microsoft Foundry projekti.

## Täiendav seadistus 8. õppetunni jaoks (Bing Grounding töövoog)

Tingimuslik töövoo märkmik 8. õppetunnis kasutab **Bing groundingu** Microsoft Foundry kaudu. Kui plaanid seda näidet käivitada, lisa see muutuja oma `.env` faili:

| Muutuja | Kus seda leida |
|----------|-----------------|
| `BING_CONNECTION_ID` | Microsoft Foundry portaal → sinu projekt → **Haldus** → **Ühendatud ressursid** → sinu Bing ühendus → kopeeri ühenduse ID |

## Tõrkeotsing

### SSL sertifikaadi kinnituse vead macOS-il

Kui kasutad macOS-i ja ilmneb selline viga:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

See on tuntud probleem Pythoniga macOS-il, kus süsteemi SSL sertifikaate ei usaldata automaatselt. Proovi järgnevaid lahendusi selles järjekorras:

**Variant 1: Käivita Pythoni Install Certificates skript (soovitatav)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Variant 2: Kasuta `connection_verify=False` oma märkmikus (ainult GitHub Models märkmike jaoks)**

6. õppetunni märkmikus (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) on juba lisatud välja kommenteeritud ajutine lahendus. Eemalda kommentaar `connection_verify=False`, kui satud sertifikaadi vigadele:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Hoiatus:** SSL kinnituse keelamine (`connection_verify=False`) vähendab turvalisust, vahele jättes sertifikaadi kontrolli. Kasuta seda ainult arengukeskkonnas ajutise lahendusena. Ära kunagi kasuta tootmiskeskkonnas.

**Variant 3: Paigalda ja kasuta `truststore`**

```bash
pip install truststore
```

Seejärel lisa alljärgnev oma märkmiku või skripti algusesse enne mis tahes võrgukõnesid:

```python
import truststore
truststore.inject_into_ssl()
```

## Kas on takerdunud kuhugi?

Kui sul tekib selles seadistuses probleeme, liitu meie <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI kogukonna Discordiga</a> või <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">loo probleem</a>.

## Järgmine õppetund

Oled nüüd valmis selle kursuse koodi jooksma. Edu AI agentide maailma avastamisel!

[Sissejuhatus AI agentidesse ja agentide kasutusjuhtudesse](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->