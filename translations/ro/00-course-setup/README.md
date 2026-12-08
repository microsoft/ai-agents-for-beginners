# Configurarea cursului

## Introducere

În această lecție vei afla cum să rulezi exemplele de cod din acest curs.

## Alătură-te altor cursanți și primește ajutor

Înainte să începi să-ți clonezi depozitul, alătură-te canalului Discord [AI Agents For Beginners](https://aka.ms/ai-agents/discord) pentru a primi ajutor cu configurarea, pentru a pune întrebări despre curs sau pentru a intra în legătură cu alți cursanți.

## Clonează sau fă un fork al acestui depozit

Pentru început, clonează sau fă un fork al depozitului GitHub. Astfel vei avea propria versiune a materialelor cursului, pe care o poți rula, testa și modifica!

Poți face acest lucru dând clic pe linkul pentru <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">a face un fork al depozitului</a>

Acum ar trebui să ai propria versiune fork-uită a acestui curs, disponibilă la următorul link:

![Depozit fork-uit](../../../translated_images/ro/forked-repo.33f27ca1901baa6a.webp)

### Clonare superficială (recomandată pentru atelier / Codespaces)

  >Depozitul complet poate fi mare (~3 GB) când descarci întregul istoric și toate fișierele. Dacă participi doar la atelier sau ai nevoie doar de câteva dosare de lecții, o clonare superficială (sau o clonare rară) descarcă mult mai puține date.

#### Clonare superficială rapidă — istoric minim, toate fișierele

Înlocuiește `<your-username>` din comenzile de mai jos cu URL-ul fork-ului tău (sau cu URL-ul depozitului din amonte, dacă preferi).

Pentru a clona doar istoricul celui mai recent commit (descărcare mică):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pentru a clona o anumită ramură:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clonare (rară) — blob-uri minime + doar dosarele selectate

Aceasta folosește clonarea parțială și sparse-checkout (necesită Git 2.25+; se recomandă o versiune modernă de Git care acceptă clonarea parțială):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Navighează în dosarul depozitului:

```bash
cd ai-agents-for-beginners
```

Apoi specifică dosarele dorite (exemplul de mai jos prezintă două dosare):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

După clonare și verificarea fișierelor, dacă ai nevoie doar de fișiere și vrei să eliberezi spațiu (fără istoric Git), șterge metadatele depozitului (💀 ireversibil — vei pierde toate funcționalitățile Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Utilizarea GitHub Codespaces (recomandată pentru a evita descărcările mari pe calculatorul local)

- Creează un Codespace nou pentru acest depozit folosind [interfața GitHub](https://github.com/codespaces).  

- În terminalul Codespace-ului nou creat, rulează una dintre comenzile de clonare superficială sau/rară de mai sus pentru a aduce în spațiul de lucru Codespace doar dosarele de lecții de care ai nevoie.
- Opțional: după clonarea în Codespaces, șterge .git pentru a elibera spațiu suplimentar (vezi comenzile de ștergere de mai sus).
- Notă: dacă preferi să deschizi depozitul direct în Codespaces (fără o clonare suplimentară), reține că Codespaces va configura mediul devcontainer și este posibil să aloce totuși mai multe resurse decât ai nevoie.

#### Sfaturi

- Înlocuiește întotdeauna URL-ul de clonare cu cel al fork-ului tău dacă vrei să editezi și să faci/commit.
- Dacă mai târziu ai nevoie de mai mult istoric sau de alte fișiere, le poți prelua sau poți modifica sparse-checkout pentru a include dosare suplimentare.

## Rularea codului

Acest curs oferă o serie de notebook-uri Jupyter pe care le poți rula pentru a dobândi experiență practică în construirea agenților AI.

Notebook-urile Foundry folosesc **Microsoft Agent Framework (MAF)**. `FoundryChatClient` trimite solicitări către **Responses API din proiectul tău Foundry**. Agentul și instrumentele sale Python rulează în kernel; apelarea `as_agent()` nu publică un agent găzduit.

Instrucțiunile de mai jos se aplică `*-python-agent-framework.ipynb` notebook-urilor. Celelalte exemple Python, inclusiv notebook-urile separate pentru Azure OpenAI și modele locale, au propriile cerințe preliminare.

## Cerințe

- Python 3.12+
  - **NOTĂ**: Dacă nu ai instalat Python 3.12, asigură-te că îl instalezi. Apoi creează-ți mediul virtual folosind python3.12, pentru a te asigura că sunt instalate versiunile corecte din fișierul requirements.txt.
  
    >Exemplu

    Creează dosarul pentru mediul virtual Python:

    ```bash
    python -m venv venv
    ```

    Apoi activează mediul virtual pentru:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Pentru exemplele de cod care folosesc .NET, asigură-te că instalezi [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) sau o versiune ulterioară. Apoi verifică versiunea instalată a .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Necesar pentru autentificare. Instalează-l de la [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Abonament Azure** — Pentru acces la Microsoft Foundry și Microsoft Foundry Agent Service.
- **Proiect Microsoft Foundry** — Un proiect cu un model distribuit (de exemplu, `gpt-5-mini`). Vezi [Pasul 1](#step-1-create-a-microsoft-foundry-project) de mai jos.

Am inclus un `requirements.txt` fișier în rădăcina acestui depozit, care conține toate pachetele Python necesare pentru a rula exemplele de cod.

Le poți instala rulând următoarea comandă în terminal, din rădăcina depozitului:

```bash
pip install -r requirements.txt
```

Îți recomandăm să creezi un mediu virtual Python pentru a evita conflictele și problemele.

## Configurarea VSCode

Asigură-te că folosești versiunea corectă de Python în VSCode.

![imagine](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurarea Microsoft Foundry și Microsoft Foundry Agent Service

### Pasul 1: Creează un proiect Microsoft Foundry

Ai nevoie de un **proiect Microsoft Foundry** cu un model distribuit pentru a rula notebook-urile. Dacă ai deja acces la unul, treci la Pasul 2. În caz contrar, creează proiectul în experiența Microsoft Foundry actuală; nu este necesar un hub.

1. Accesează [ai.azure.com](https://ai.azure.com) și conectează-te cu contul tău Azure.
2. Selectează **Create project** și urmează instrucțiunile pentru a crea proiectul.
3. În proiect, accesează **Build** → **Models**, selectează un model acceptat și distribuie-l.

### Pasul 2: Obține endpoint-ul proiectului și numele modelului distribuit

Din proiectul tău din portalul Microsoft Foundry:

- **Endpoint-ul proiectului** — Accesează pagina **Overview** și copiază URL-ul endpoint-ului.

![Șirul de conexiune al proiectului](../../../translated_images/ro/project-endpoint.8cf04c9975bbfbf1.webp)

- **Numele modelului distribuit** — Accesează **Build** → **Models**, selectează modelul distribuit și notează numele distribuției.

### Pasul 3: Conectează-te la Azure cu `az login`

Rulează `az login` într-un terminal **de pe calculatorul sau din Codespace-ul care rulează kernel-ul Jupyter**. Alege abonamentul care conține proiectul de la Pasul 1.

#### Conturi Microsoft personale

Un cont Microsoft personal (cum ar fi `@hotmail.com` sau `@outlook.com`) cu un abonament Azure gratuit sau cu plata în funcție de utilizare poate folosi aceste notebook-uri. Nu ai **nevoie** de un cont profesional sau școlar ori de un tenant nou. Abonamentul tău este deja asociat unui tenant Microsoft Entra, numit adesea **Default Directory**. Ai în continuare nevoie de o distribuție de model și de cotă disponibile; apelurile către model pot genera costuri.

În portalul Azure, comută la directorul care conține abonamentul tău și copiază **Microsoft Entra ID → Overview → Tenant ID**. Dacă în CLI este deja selectat abonamentul corect, `az account show --query tenantId -o tsv` returnează același ID. Înlocuiește substituenții de mai jos (inclusiv parantezele unghiulare):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **De ce `az login`?** Aceste notebook-uri folosesc `AzureCliCredential` și, prin urmare, folosesc identitatea CLI pe care ai ales-o, nu un alt cont memorat în editor. Nu este necesară o cheie API pentru model. În mod normal, nu **este** nevoie să transmiți `--scope`: SDK-ul solicită un token pentru serviciu. Dacă CLI îți cere explicit să te conectezi din nou pentru publicul Foundry, folosește `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Păstrează `https://` prefixul.

#### Acordă cursantului acces la proiect

Pentru a rula aceste notebook-uri cu o distribuție existentă, folosește rolul **Foundry User** (denumit anterior **Azure AI User**) pentru **proiectul Foundry**, sau permisiuni echivalente pentru planul de date, moștenite de la resursa părinte. Acest rol permite inferența în proiect și construirea agenților. Permisiunea de a vizualiza sau gestiona resursa Azure nu acordă, de una singură, acces la planul de date. Crearea unui proiect și distribuirea unui model la Pasul 1 sunt sarcini administrative separate.

În secțiunea **Access control (IAM)**, a proiectului, verifică accesul cursantului înainte de a adăuga un rol. Dacă este necesar, cere-i unei persoane cu permisiunea de a atribui roluri la acel nivel (de exemplu, unui **Owner** la acel nivel) să ruleze următoarea comandă. Folosește **ID-ul obiectului utilizatorului în tenantul proiectului**, nu adresa sa de e-mail, ID-ul tenantului sau ID-ul abonamentului. Cursantul îl poate obține după conectare cu `az ad signed-in-user show --query id -o tsv`. Copiază ID-ul complet al resursei Azure a proiectului **resource ID** (care se termină cu `/accounts/<account>/projects/<project>`) din proprietățile proiectului din portal; acesta **nu este** endpoint-ul HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Acesta este ID-ul de rol stabil recomandat în [Microsoft Learn: controlul accesului bazat pe roluri pentru Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Așteaptă câteva minute pentru ca noua atribuire să intre în vigoare.

### Pasul 4: Creează fișierul `.env` de configurare

Copiază fișierul exemplu:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Deschide `.env` și completează aceste două valori:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabilă | Unde o găsești |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portalul Foundry → proiectul tău → pagina **Overview** pagina |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portalul Foundry → **Build** → **Models** → numele distribuției modelului implementat |
| `AZURE_TENANT_ID` (opțional) | Setează această valoare la ID-ul tenantului de la Pasul 3 pentru a fixa solicitările de token la directorul proiectului. Las-o nesetată pentru a folosi directorul CLI activ. |

Atât pentru majoritatea lecțiilor! Notebook-urile se vor autentifica automat prin sesiunea ta `az login` .

### Pasul 5: Instalează dependențele Python

```bash
pip install -r requirements.txt
```

Rulează această comandă în mediul virtual creat anterior, apoi selectează acel mediu drept kernel Jupyter al notebook-ului.

### Verifică configurarea

- [ ] Rulează `az account show` în mediul kernel-ului. Verifică dacă `tenantId` și abonamentul `id` corespund directorului și abonamentului afișate pentru proiectul Foundry în portalul Azure.
- [ ] Rulează `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. O marcă temporală înseamnă că Entra a emis un token Foundry; interogarea evită afișarea tokenului. Acest lucru **nu** verifică permisiunile proiectului.
- [ ] Deschide resursa Foundry și proiectul din acel abonament. Compară **Overview → Project endpoint** cu `AZURE_AI_PROJECT_ENDPOINT` din `.env`al tău, inclusiv numele de gazdă al contului și `/api/projects/<project-name>`. Verifică numele distribuției în același proiect. URL-ul singur nu identifică abonamentul sau tenantul.
- [ ] După `az login`, `az account set` sau după o `.env` modificare, repornește kernel-ul Jupyter, apoi rulează notebook-ul de la prima celulă. Verificările preliminare validează configurarea și obținerea tokenului; prima rulare a agentului verifică accesul la serviciu. Nu distribui tokenuri sau informații despre cont care nu au fost redactate când ceri ajutor.

## Configurare opțională: Foundry IQ (Azure AI Search; lecțiile 5 și 16)

Lecțiile 5 și 16 folosesc o bază de cunoștințe **în memorie** în mod implicit. Lecția 5 nu se conectează niciodată la un serviciu Search. Lecția 16 folosește un index existent numai dacă sunt setate **ambele** `AZURE_SEARCH_SERVICE_ENDPOINT` și `AZURE_SEARCH_API_KEY` . Interoghează doar indexul, așadar folosește o **cheie de interogare**, nu o cheie de administrator. Vezi [cerințele preliminare pentru Lecția 16](../16-deploying-scalable-agents/README.md#prerequisites) pentru câmpurile indexului.

Pașii RBAC de mai jos se aplică ghidului separat pentru crearea indexului și propriului tău cod. Omite-i pentru notebook-urile lecțiilor; aceștia nu activează accesul la Search fără cheie în Lecția 16.

1. **Activează accesul bazat pe roluri** în serviciul tău Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Atribuie-ți rolurile necesare** (pentru crearea/și încărcarea indexurilor și interogarea acestora):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Adaugă endpoint-ul** în fișierul tău `.env` :

| Variabilă | Unde o găsești |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portalul Azure → resursa ta **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Pentru integrarea opțională din Lecția 16: portalul Azure → serviciul tău Search → **Settings** → **Keys** → **Manage query keys** |

> **De ce fără cheie?** Cheile de administrator oferă acces complet la scriere în serviciul tău Search și pot fi divulgate prin fișiere `.env` . Cu RBAC, se folosește identitatea ta `az login` în schimb — același model Entra ID fără cheie folosit de notebook-urile cursului (prin `AzureCliCredential` / `DefaultAzureCredential`). Vezi [Conectarea la Azure AI Search folosind roluri](https://learn.microsoft.com/azure/search/search-security-rbac).

Consultă [ghidul de configurare Azure AI Search](./AzureSearch.md) pentru exemple complete de creare a indexului în Python și .NET.

## Configurare suplimentară pentru notebook-urile care apelează direct Azure OpenAI

Varianta Azure OpenAI din Lecția 2 și notebookul cu mesaje de sistem din Lecția 6 apelează direct **Azure OpenAI**, în loc să treacă printr-un proiect Foundry. Setați următoarele variabile doar pentru exemplele care le folosesc; acestea nu sunt necesare pentru `*-python-agent-framework.ipynb`.

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portalul Azure → resursa dvs. **Azure OpenAI** → **Keys and Endpoint** → Endpoint (de exemplu, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Numele modelului implementat (de exemplu, `gpt-5-mini`) care acceptă Responses API |
| `AZURE_OPENAI_API_KEY` | Opțional — numai dacă folosiți autentificarea bazată pe chei în loc de `az login` / Entra ID |

> Responses API folosește endpointul stabil `/openai/v1/`, deci nu este necesar niciun `api-version`. Conectați-vă cu `az login` pentru a folosi autentificarea Entra ID fără cheie.

## Furnizor alternativ: MiniMax (compatibil cu OpenAI)

[MiniMax](https://platform.minimaxi.com/) oferă modele cu context mare (până la 204K tokenuri) printr-un API compatibil cu OpenAI. Deoarece `OpenAIChatClient` din Microsoft Agent Framework funcționează cu orice endpoint compatibil cu OpenAI, puteți folosi MiniMax ca alternativă directă pentru lecțiile care folosesc `OpenAIChatClient`.

Adăugați aceste variabile în fișierul `.env`:

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Folosiți `https://api.minimax.io/v1` (valoarea implicită) |
| `MINIMAX_MODEL_ID` | Numele modelului de folosit (de exemplu, `MiniMax-M3`) |

**Exemple de modele**: `MiniMax-M3` (recomandat), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (răspunsuri mai rapide). Numele și disponibilitatea modelelor se pot schimba în timp, iar accesul la un anumit model poate depinde de contul dvs.

Exemplele de cod care folosesc `OpenAIChatClient` (de exemplu, fluxul de lucru pentru rezervarea hotelului din Lecția 14) vor detecta și vor folosi automat configurația MiniMax atunci când este setat `MINIMAX_API_KEY`.

## Furnizor alternativ: Novita AI (compatibil cu OpenAI)

[Novita AI](https://novita.ai/llm-api) oferă un API compatibil cu OpenAI pentru modele LLM open-source și de ultimă generație (DeepSeek, Llama, Qwen și altele). Deoarece `OpenAIChatClient` din Microsoft Agent Framework funcționează cu orice endpoint compatibil cu OpenAI, puteți folosi Novita AI ca alternativă directă la Azure OpenAI sau OpenAI.

Adăugați aceste variabile în fișierul `.env`:

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Folosiți `https://api.novita.ai/openai/v1` (valoarea implicită) |
| `NOVITA_MODEL_ID` | Numele modelului de folosit (de exemplu, `moonshotai/kimi-k3`) |

**Exemple de modele**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI găzduiește și multe alte familii de modele open-source (Llama, Qwen, GLM și altele) — consultați [biblioteca de modele Novita AI](https://novita.ai/llm-api) pentru lista actuală a modelelor disponibile și ID-urile acestora.

Exemplele actuale nu folosesc automat variabilele `NOVITA_*`. Pentru a folosi Novita AI, transmiteți explicit aceste valori când construiți `OpenAIChatClient` în exemplul pe care îl rulați.

## Furnizor alternativ: Foundry Local (rulați modele pe dispozitiv)

[Foundry Local](https://foundrylocal.ai) este un mediu de execuție ușor, care descarcă, gestionează și servește modele lingvistice **integral pe propriul computer**, printr-un API compatibil cu OpenAI — fără a fi nevoie de cloud.

Deoarece `OpenAIChatClient` din Microsoft Agent Framework funcționează cu orice endpoint compatibil cu OpenAI, Foundry Local este o alternativă locală directă la Azure OpenAI.

**1. Instalați Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Descărcați și rulați un model** (aceasta pornește și serviciul local):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Instalați SDK-ul Python** folosit pentru a încărca modelul și a porni endpointul local:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Direcționați Microsoft Agent Framework către modelul local:**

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

> **Notă:** Foundry Local expune un endpoint **Chat Completions** compatibil cu OpenAI. Folosiți-l pentru dezvoltare locală și scenarii offline. Pentru setul complet de funcționalități **Responses API** (conversații cu stare etc.), folosiți Azure OpenAI sau un proiect Microsoft Foundry.

## Configurare suplimentară pentru Lecția 8 (flux de lucru cu Bing Grounding)

Exemplul de flux de lucru condițional din Lecția 8 folosește **Grounding with Bing Search**. Este necesară o resursă Bing separată, contra cost, conectată la proiectul Foundry, precum și o implementare de model care acceptă instrumentul. Rugați un administrator de proiect să configureze și să conecteze resursa; utilizatorii obișnuiți ai notebookului au nevoie doar de permisiunea de a folosi conexiunea existentă a proiectului. Consultați [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) pentru pașii actuali de configurare.

Setați această variabilă în `.env` dacă intenționați să rulați exemplul:

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `BING_CONNECTION_ID` | În proiectul Foundry, deschideți **Connections**, selectați conexiunea Bing Search și copiați ID-ul complet al conexiunii proiectului. Consultați [ghidul de configurare Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Depanare

### „Authentication failed against tenant” sau erori AADSTS

Verificați directorul proiectului, apoi rulați `az login --tenant "<tenant-id>"` și selectați din nou abonamentul acestuia. Dacă ați setat `AZURE_TENANT_ID`, valoarea trebuie să corespundă. Finalizați orice solicitare interactivă de MFA sau consimțământ. Dacă eroarea persistă, folosiți codul AADSTS specific pentru a o diagnostica; crearea unui director nou nu acordă acces la proiectul existent.

### PermissionDenied 401 sau 403

Un **401** înseamnă de obicei că serviciul nu a acceptat tokenul: verificați autentificarea, tenantul, endpointul proiectului și publicul tokenului în [Verificați configurarea](#verify-your-setup). Un **403** după obținerea cu succes a tokenului înseamnă de obicei că principalului autentificat îi lipsește rolul **Foundry User** pentru proiectul respectiv. Verificați atribuirea efectivă, domeniul de aplicare și timpul de propagare înainte de a reîncerca. Un apel direct reușit către un model Azure OpenAI nu dovedește că aveți acces la Foundry Agent Service.

### Terminalul funcționează, dar notebookul nu

În VS Code, folosiți **Select Kernel** pentru a alege mediul Python în care ați instalat `requirements.txt`. Dacă nu sunteți sigur, verificați `import sys; print(sys.executable)` în notebook. Un terminal local, un kernel la distanță și un Codespace pot avea sesiuni CLI diferite. Autentificați-vă în mediul în care rulează kernelul, verificați dacă există variabile de shell vechi care suprascriu `.env`, reporniți kernelul și reluați execuția de la prima celulă. Contul Azure din VS Code poate fi diferit de `az account show`; aceste notebookuri folosesc intenționat cel din urmă.

Dacă un alt exemplu folosește `DefaultAzureCredential`, [lanțul său de acreditări](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) poate selecta un principal de serviciu configurat în mediu, o identitate gestionată sau o identitate VS Code din cache înaintea CLI-ului. Verificați ce identitate are rolul pentru proiect. Pentru un exercițiu local bazat pe CLI, folosiți `AzureCliCredential` în loc să atribuiți permisiuni unei identități neintenționate.

### Fereastra de autentificare nu funcționează în Windows sau nu se poate deschide de la distanță

În cazul unei erori Windows Web Account Manager (WAM), încercați autentificarea prin browser: rulați `az config set core.enable_broker_on_windows=false`, apoi `az login --tenant "<tenant-id>"`. Setați din nou opțiunea la `true` pentru a restabili WAM. Pentru Codespaces, SSH sau alt mediu fără browser, rulați `az login --tenant "<tenant-id>" --use-device-code` **în terminalul la distanță** și urmați instrucțiunile. Consultați [autentificarea interactivă Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Erori de verificare a certificatului SSL în macOS

Dacă folosiți macOS și întâmpinați o eroare precum:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Aceasta este o problemă cunoscută a Python pe macOS, unde certificatele SSL ale sistemului nu sunt considerate automat de încredere. Încercați următoarele soluții în ordine:

**Opțiunea 1: Rulați scriptul Python Install Certificates (recomandat)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opțiunea 2: Instalați și folosiți `truststore`**

```bash
pip install truststore
```

Apoi adăugați următoarele la începutul notebookului sau scriptului, înainte de a efectua apeluri de rețea:

```python
import truststore
truststore.inject_into_ssl()
```

## Aveți nevoie de ajutor?

Dacă întâmpinați probleme la rularea acestei configurări, intrați pe <a href="https://discord.gg/kzRShWzttr" target="_blank">Discordul comunității Azure AI</a> sau <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">creați o problemă</a>.

## Lecția următoare

Acum sunteți gata să rulați codul pentru acest curs. Spor la învățat despre lumea agenților AI! 

[Introducere în agenții AI și cazurile de utilizare a agenților](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->