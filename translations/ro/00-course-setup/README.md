# Configurarea cursului

## Introducere

Această lecție va explica cum să rulați exemplele de cod ale acestui curs.

## Alăturați-vă altor cursanți și primiți ajutor

Înainte de a începe să vă clonați depozitul, alăturați-vă canalului [AI Agents For Beginners de pe Discord](https://aka.ms/ai-agents/discord) pentru a primi ajutor la configurare, pentru a pune întrebări despre curs sau pentru a intra în legătură cu alți cursanți.

## Clonați sau bifurcați acest depozit

Pentru a începe, clonați sau bifurcați depozitul GitHub. Astfel, veți avea propria versiune a materialelor cursului, pe care o puteți rula, testa și modifica!

Puteți face acest lucru făcând clic pe linkul pentru <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">a bifurca depozitul</a>

Acum ar trebui să aveți propria versiune bifurcată a acestui curs la următorul link:

![Depozit bifurcat](../../../translated_images/ro/forked-repo.33f27ca1901baa6a.webp)

### Clonare superficială (recomandată pentru atelier / Codespaces)

  >Depozitul complet poate fi mare (~3 GB) când descărcați întregul istoric și toate fișierele. Dacă participați doar la atelier sau aveți nevoie doar de câteva dosare ale lecțiilor, o clonare superficială (sau o clonare rară) descarcă mult mai puține date.

#### Clonare superficială rapidă — istoric minim, toate fișierele

Înlocuiți `<your-username>` din comenzile de mai jos cu URL-ul bifurcării dvs. (sau cu URL-ul depozitului-sursă, dacă preferați).

Pentru a clona doar istoricul celui mai recent commit (descărcare mică):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pentru a clona o anumită ramură:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clonare (rară) — bloburi minime + doar dosarele selectate

Aceasta folosește clonarea parțială și sparse-checkout (necesită Git 2.25+; se recomandă o versiune modernă de Git cu suport pentru clonare parțială):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Accesați dosarul depozitului:

```bash
cd ai-agents-for-beginners
```

Apoi specificați dosarele dorite (exemplul de mai jos prezintă două dosare):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

După clonare și verificarea fișierelor, dacă aveți nevoie doar de fișiere și doriți să eliberați spațiu (fără istoric Git), ștergeți metadatele depozitului (💀ireversibil — veți pierde toate funcționalitățile Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Utilizarea GitHub Codespaces (recomandată pentru a evita descărcările locale mari)

- Creați un Codespace nou pentru acest depozit prin intermediul [interfeței GitHub](https://github.com/codespaces).  

- În terminalul codespace-ului nou creat, rulați una dintre comenzile de clonare superficială/sau rară de mai sus pentru a aduce în spațiul de lucru Codespace doar dosarele lecțiilor de care aveți nevoie.
- Opțional: după clonarea în Codespaces, eliminați .git pentru a recupera spațiu suplimentar (consultați comenzile de eliminare de mai sus).
- Notă: dacă preferați să deschideți depozitul direct în Codespaces (fără o clonare suplimentară), rețineți că Codespaces va configura mediul devcontainer și este posibil să aloce în continuare mai multe resurse decât aveți nevoie.

#### Sfaturi

- Înlocuiți întotdeauna URL-ul de clonare cu cel al bifurcării dvs. dacă doriți să editați și să/faceți commit.
- Dacă mai târziu aveți nevoie de mai mult istoric sau de mai multe fișiere, le puteți prelua sau puteți ajusta sparse-checkout pentru a include dosare suplimentare.

## Rularea codului

Acest curs oferă o serie de notebookuri Jupyter pe care le puteți rula pentru a dobândi experiență practică în crearea agenților AI.

Notebookurile Foundry folosesc **Microsoft Agent Framework (MAF)**. `FoundryChatClient` trimite solicitări către **API-ul Responses din proiectul Foundry**. Agentul și instrumentele sale Python rulează în kernel; apelarea `as_agent()` nu publică un agent găzduit.

Instrucțiunile de mai jos se aplică `*-python-agent-framework.ipynb` notebookurilor. Alte exemple Python, inclusiv notebookurile separate pentru Azure OpenAI și modelele locale, au propriile cerințe preliminare.

## Cerințe

- Python 3.12+
  - **NOTĂ**: Dacă nu aveți instalat Python3.12, asigurați-vă că îl instalați. Apoi creați mediul virtual folosind python3.12 pentru a vă asigura că din fișierul requirements.txt sunt instalate versiunile corecte.
  
    >Exemplu

    Creați dosarul mediului virtual Python:

    ```bash
    python -m venv venv
    ```

    Apoi activați mediul virtual pentru:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Pentru exemplele de cod care folosesc .NET, asigurați-vă că instalați [SDK-ul .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) sau o versiune ulterioară. Apoi verificați versiunea SDK-ului .NET instalat:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Necesar pentru autentificare. Instalați-l de la [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Abonament Azure** — Pentru acces la Microsoft Foundry și Microsoft Foundry Agent Service.
- **Proiect Microsoft Foundry** — Un proiect cu un model implementat (de exemplu, `gpt-5-mini`). Consultați [Pasul 1](#step-1-create-a-microsoft-foundry-project) de mai jos.

Am inclus un fișier `requirements.txt` în rădăcina acestui depozit, care conține toate pachetele Python necesare pentru a rula exemplele de cod.

Le puteți instala rulând următoarea comandă în terminal, din rădăcina depozitului:

```bash
pip install -r requirements.txt
```

Vă recomandăm să creați un mediu virtual Python pentru a evita conflictele și problemele.

## Configurarea VSCode

Asigurați-vă că folosiți versiunea corectă de Python în VSCode.

![imagine](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurarea Microsoft Foundry și Microsoft Foundry Agent Service

### Pasul 1: Creați un proiect Microsoft Foundry

Aveți nevoie de un **proiect Microsoft Foundry** cu un model implementat pentru a rula notebookurile. Dacă aveți deja acces la unul, treceți la Pasul 2. În caz contrar, creați proiectul în experiența actuală Microsoft Foundry; nu este necesar un hub.

1. Accesați [ai.azure.com](https://ai.azure.com) și conectați-vă cu contul Azure.
2. Selectați **Creați un proiect** și urmați instrucțiunile pentru a vă crea proiectul.
3. În proiect, accesați **Build** → **Models**, selectați un model acceptat și implementați-l.

### Pasul 2: Obțineți punctul final al proiectului și numele implementării modelului

Din proiectul dvs. în portalul Microsoft Foundry:

- **Punct final al proiectului** — Accesați pagina **Prezentare generală** și copiați URL-ul punctului final.

![Șir de conexiune al proiectului](../../../translated_images/ro/project-endpoint.8cf04c9975bbfbf1.webp)

- **Numele implementării modelului** — Accesați **Build** → **Models**, selectați modelul implementat și notați numele implementării.

### Pasul 3: Conectați-vă la Azure cu `az login`

Rulați `az login` într-un terminal **pe computerul sau în Codespace-ul care rulează kernelul Jupyter**. Alegeți abonamentul care conține proiectul de la Pasul 1.

#### Conturi Microsoft personale

Un cont Microsoft personal (cum ar fi `@hotmail.com` sau `@outlook.com`) cu un abonament Azure gratuit sau cu plata în funcție de utilizare poate folosi aceste notebookuri. Nu **aveți** nevoie de un cont de serviciu sau de școală și nici de un tenant nou. Abonamentul dvs. este deja asociat cu un tenant Microsoft Entra, denumit adesea **Director implicit**. Aveți în continuare nevoie de o implementare de model disponibilă și de cotă; apelurile către model pot genera costuri.

În portalul Azure, comutați la directorul care conține abonamentul și copiați **Microsoft Entra ID → Prezentare generală → Tenant ID**. Dacă CLI are deja selectat abonamentul corect, `az account show --query tenantId -o tsv` returnează același ID. Înlocuiți substituenții de mai jos (inclusiv parantezele unghiulare):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **De ce `az login`?** Aceste notebookuri folosesc `AzureCliCredential` astfel încât folosesc identitatea CLI aleasă de dvs., nu un alt cont memorat în editor. Nu este necesară nicio cheie API pentru model. În mod normal, nu **trebuie** să transmiteți `--scope`: SDK-ul solicită un token pentru serviciu. Dacă CLI vă cere în mod explicit să vă conectați din nou pentru publicul Foundry, folosiți `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Păstrați `https://` prefixul.

#### Acordarea accesului cursantului la proiect

Pentru a rula aceste notebookuri folosind o implementare existentă, utilizați rolul **Foundry User** (denumit anterior **Azure AI User**) în **proiectul Foundry**, sau permisiuni echivalente pentru planul de date, moștenite de la resursa părinte. Acest rol permite inferența în proiect și crearea agenților. Permisiunea de a vizualiza sau gestiona resursa Azure nu acordă, prin ea însăși, acces la planul de date. Crearea unui proiect și implementarea unui model la Pasul 1 sunt sarcini administrative separate.

În secțiunea **Control acces (IAM)**, a proiectului, verificați accesul cursantului înainte de a adăuga un rol. Dacă este necesar, cereți cuiva care are permisiunea de a atribui roluri la acel nivel (de exemplu, unui **proprietar** la acel nivel) să ruleze următoarea comandă. Folosiți ID-ul obiectului utilizatorului **cursantului din tenantul proiectului**, nu adresa de e-mail, ID-ul tenantului sau ID-ul abonamentului. Cursantul îl poate obține după autentificare cu `az ad signed-in-user show --query id -o tsv`. Copiați ID-ul complet al resursei Azure a proiectului **ID-ul resursei** (care se termină în `/accounts/<account>/projects/<project>`) din proprietățile proiectului în portal; acesta **nu este** punctul final HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Acesta este ID-ul de rol stabil recomandat în [Microsoft Learn: controlul accesului bazat pe roluri pentru Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Așteptați câteva minute pentru ca noua atribuire să intre în vigoare.

### Pasul 4: Creați fișierul `.env` de configurare

Copiați fișierul exemplu:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Deschideți `.env` și completați aceste două valori:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portalul Foundry → proiectul dvs. → pagina **Prezentare generală** a proiectului |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portalul Foundry → **Build** → **Models** → numele implementării modelului implementat |
| `AZURE_TENANT_ID` (opțional) | Setați-l la ID-ul tenantului de la Pasul 3 pentru a fixa solicitările de token în directorul proiectului. Lăsați-l necompletat pentru a folosi directorul CLI activ. |

Atât pentru majoritatea lecțiilor! Notebookurile se vor autentifica automat prin sesiunea dvs. `az login` de

### Pasul 5: Instalați dependențele Python

```bash
pip install -r requirements.txt
```

Rulați această comandă în mediul virtual creat anterior, apoi selectați acel mediu drept kernel Jupyter al notebookului.

### Verificați configurarea

- [ ] Rulați `az account show` în mediul kernelului. Verificați `tenantId` și abonamentul `id` în raport cu directorul și abonamentul afișate pentru proiectul Foundry în portalul Azure.
- [ ] Rulați `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. O marcă temporală înseamnă că Entra a emis un token Foundry; interogarea evită afișarea tokenului propriu-zis. Aceasta nu **verifică** permisiunile proiectului.
- [ ] Deschideți resursa Foundry și proiectul din abonamentul respectiv. Comparați **Punct final al proiectului → Prezentare generală** cu `AZURE_AI_PROJECT_ENDPOINT` din fișierul dvs. `.env`, inclusiv numele gazdei contului și `/api/projects/<project-name>`. Verificați numele implementării în același proiect. Doar URL-ul nu indică abonamentul sau tenantul.
- [ ] După `az login`, `az account set` sau după o `.env` modificare, reporniți kernelul Jupyter, apoi rulați notebookul de la prima celulă. Verificările preliminare validează configurarea și obținerea tokenului; prima rulare a agentului verifică accesul la serviciu. Nu partajați tokenuri sau rezultate de cont care nu au fost redactate atunci când cereți ajutor.

## Configurare opțională: Foundry IQ (Azure AI Search; lecțiile 5 și 16)

Lecțiile 5 și 16 folosesc în mod implicit o bază de cunoștințe **în memorie** . Lecția 5 nu contactează niciodată un serviciu Search. Lecția 16 comută la un index existent doar dacă sunt setate **ambele** `AZURE_SEARCH_SERVICE_ENDPOINT` și `AZURE_SEARCH_API_KEY` . Interoghează doar indexul, așadar folosiți o **cheie de interogare**, nu o cheie de administrator. Consultați [cerințele preliminare ale lecției 16](../16-deploying-scalable-agents/README.md#prerequisites) pentru câmpurile indexului.

Pașii RBAC de mai jos se aplică ghidului separat pentru crearea indexului și propriului cod. Omiteți-i pentru notebookurile lecțiilor; aceștia nu activează accesul la Search fără cheie în Lecția 16.

1. **Activați accesul bazat pe roluri** în serviciul Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Atribuiți-vă rolurile necesare** (pentru a crea/și a încărca indexuri și a le interoga):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Adăugați punctul final** în fișierul `.env` dvs.:

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portalul Azure → resursa dvs. **Azure AI Search** → **Prezentare generală** → URL |
| `AZURE_SEARCH_API_KEY` | Pentru integrarea opțională din Lecția 16: portalul Azure → serviciul dvs. Search → **Setări** → **Chei** → **Gestionați cheile de interogare** |

> **De ce fără cheie?** Cheile de administrator oferă acces complet la scriere în serviciul Search și se pot scurge prin fișierele `.env` . Cu RBAC, se folosește în schimb identitatea dvs. `az login` — același model Entra ID fără cheie folosit de notebookurile cursului (prin `AzureCliCredential` / `DefaultAzureCredential`). Consultați [Conectarea la Azure AI Search folosind roluri](https://learn.microsoft.com/azure/search/search-security-rbac).

Consultați [ghidul de configurare Azure AI Search](./AzureSearch.md) pentru exemple complete de creare a indexurilor în Python și .NET.

## Configurare suplimentară pentru notebookurile care apelează direct Azure OpenAI

Varianta Azure OpenAI din Lecția 2 și notebookul cu mesaj de sistem din Lecția 6 apelează **Azure OpenAI** direct, în loc să treacă printr-un proiect Foundry. Setați următoarele variabile numai pentru exemplele care le folosesc; acestea nu sunt necesare pentru `*-python-agent-framework.ipynb`.

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portalul Azure → resursa dvs. **Azure OpenAI** → **Chei și punct final** → Punct final (de ex. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Numele modelului implementat (de ex. `gpt-5-mini`) care acceptă API-ul Responses |
| `AZURE_OPENAI_API_KEY` | Opțional — numai dacă utilizați autentificarea pe bază de cheie în loc de `az login` / Entra ID |

> API-ul Responses folosește punctul final stabil `/openai/v1/` endpointul, deci nu este necesar niciun `api-version` Autentificați-vă cu `az login` pentru a utiliza autentificarea Entra ID fără cheie.

## Furnizor alternativ: MiniMax (Compatibil cu OpenAI)

[MiniMax](https://platform.minimaxi.com/) oferă modele cu context extins (până la 204 K de tokenuri) printr-un API compatibil cu OpenAI. Deoarece `OpenAIChatClient` funcționează cu orice punct final compatibil cu OpenAI, puteți folosi MiniMax ca alternativă directă pentru lecțiile care utilizează `OpenAIChatClient`.

Adăugați aceste variabile în fișierul `.env` :

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → Chei API |
| `MINIMAX_BASE_URL` | Utilizați `https://api.minimax.io/v1` (valoarea implicită) |
| `MINIMAX_MODEL_ID` | Numele modelului de utilizat (de ex., `MiniMax-M3`) |

**Modele de exemplu**: `MiniMax-M3` (recomandat), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (răspunsuri mai rapide). Numele și disponibilitatea modelelor se pot schimba în timp, iar accesul la un anumit model poate depinde de contul dvs.

Exemplele de cod care utilizează `OpenAIChatClient` (de ex., fluxul de lucru pentru rezervarea hotelului din Lecția 14) vor detecta și utiliza automat configurația MiniMax atunci când `MINIMAX_API_KEY` este setat.

## Furnizor alternativ: Novita AI (Compatibil cu OpenAI)

[Novita AI](https://novita.ai/llm-api) oferă un API compatibil cu OpenAI pentru modele LLM open-source și de ultimă generație (DeepSeek, Llama, Qwen și altele). Deoarece `OpenAIChatClient` funcționează cu orice punct final compatibil cu OpenAI, puteți folosi Novita AI ca alternativă directă la Azure OpenAI sau OpenAI.

Adăugați aceste variabile în fișierul `.env` :

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `NOVITA_API_KEY` | [Tabloul de bord Novita AI](https://novita.ai/settings/key-management) → Chei API |
| `NOVITA_BASE_URL` | Utilizați `https://api.novita.ai/openai/v1` (valoarea implicită) |
| `NOVITA_MODEL_ID` | Numele modelului de utilizat (de ex., `moonshotai/kimi-k3`) |

**Modele de exemplu**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI găzduiește și multe alte familii de modele open-source (Llama, Qwen, GLM și altele) — consultați [biblioteca de modele Novita AI](https://novita.ai/llm-api) pentru lista actuală a modelelor disponibile și a ID-urilor acestora.

Exemplele actuale nu utilizează automat variabilele `NOVITA_*` variabile. Pentru a folosi Novita AI, transmiteți explicit aceste valori la construirea `OpenAIChatClient` în exemplul pe care îl rulați.

## Furnizor alternativ: Foundry Local (Rulați modele pe dispozitiv)

[Foundry Local](https://foundrylocal.ai) este un runtime ușor care descarcă, gestionează și servește modele lingvistice **în întregime pe propriul dvs. computer** printr-un API compatibil cu OpenAI — fără a fi necesar un serviciu cloud.

Deoarece `OpenAIChatClient` funcționează cu orice punct final compatibil cu OpenAI, Foundry Local este o alternativă locală directă la Azure OpenAI.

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

**3. Instalați SDK-ul Python** utilizat pentru a încărca modelul și a porni punctul final local:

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

> **Notă:** Foundry Local oferă un punct final compatibil cu OpenAI pentru **Chat Completions** . Folosiți-l pentru dezvoltare locală și scenarii offline. Pentru setul complet de funcționalități al API-ului **Responses** API (conversații cu stare etc.), folosiți Azure OpenAI sau un proiect Microsoft Foundry.

## Configurare suplimentară pentru Lecția 8 (Flux de lucru Bing Grounding)

Exemplul de flux de lucru condițional din Lecția 8 utilizează **Grounding cu Bing Search**. Necesită o resursă Bing separată, cu plată, conectată la proiectul Foundry, precum și o implementare de model care acceptă instrumentul. Rugați un administrator de proiect să configureze și să conecteze resursa; utilizatorii obișnuiți ai notebookului au nevoie doar de permisiunea de a folosi conexiunea existentă a proiectului. Consultați [Agenți Grounding cu instrumentele Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) pentru pașii actuali de configurare.

Setați această variabilă în `.env` dacă intenționați să rulați exemplul:

| Variabilă | Unde o găsiți |
|----------|-----------------|
| `BING_CONNECTION_ID` | În proiectul Foundry, deschideți **Conexiuni**, selectați conexiunea Bing Search și copiați ID-ul complet al conexiunii proiectului. Consultați [ghidul de configurare Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Depanare

### „Autentificarea a eșuat pentru tenant” sau erori AADSTS

Verificați directorul proiectului, apoi rulați `az login --tenant "<tenant-id>"` și selectați din nou abonamentul acestuia. Dacă ați setat `AZURE_TENANT_ID`, acesta trebuie să corespundă. Finalizați orice solicitare interactivă de MFA sau consimțământ. Dacă eroarea persistă, folosiți codul AADSTS specific pentru a o diagnostica; crearea unui director nou nu acordă acces la proiectul existent.

### Eroare 401 sau 403 PermissionDenied

Un **401** înseamnă de obicei că serviciul nu a acceptat tokenul: verificați autentificarea, tenantul, punctul final al proiectului și publicul tokenului în [Verificați configurarea](#verify-your-setup). O eroare **403** după obținerea cu succes a tokenului înseamnă, de obicei, că identitatea autentificată nu are rolul **Foundry User** în proiectul respectiv. Verificați atribuirea efectivă, domeniul de aplicare și timpul de propagare înainte de a încerca din nou. Un apel direct reușit la modelul Azure OpenAI nu dovedește că aveți acces la Foundry Agent Service.

### Terminalul funcționează, dar notebookul nu

În VS Code, utilizați **Select Kernel** pentru a alege mediul Python în care ați instalat `requirements.txt`. Dacă nu sunteți sigur, verificați `import sys; print(sys.executable)` în notebook. Un terminal local, un kernel la distanță și un Codespace pot avea sesiuni CLI diferite. Autentificați-vă în mediul în care rulează kernelul, verificați dacă variabilele shell vechi suprascriu `.env`, reporniți kernelul și rulați din nou de la prima celulă. Contul Azure din VS Code poate fi diferit de `az account show`; aceste notebookuri îl folosesc în mod deliberat pe acesta din urmă.

Dacă un alt exemplu utilizează `DefaultAzureCredential`, [lanțul său de acreditări](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) poate selecta, înaintea CLI-ului, un principal de serviciu configurat în mediu, o identitate gestionată sau o identitate VS Code memorată în cache. Verificați ce identitate are rolul pentru proiect. Pentru un exercițiu local bazat pe CLI, utilizați `AzureCliCredential` în loc să atribuiți permisiuni unei identități neintenționate.

### Fereastra de autentificare nu funcționează în Windows sau nu se poate deschide de la distanță

Pentru o eroare a Windows Web Account Manager (WAM) încercați autentificarea prin browser: rulați `az config set core.enable_broker_on_windows=false`, apoi `az login --tenant "<tenant-id>"`. Setați din nou opțiunea la `true` Pentru Codespaces, SSH sau alt mediu fără browser, rulați `az login --tenant "<tenant-id>" --use-device-code` **în terminalul de la distanță** și urmați instrucțiunile acestuia. Consultați [autentificarea interactivă prin Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Erori de verificare a certificatelor SSL pe macOS

Dacă utilizați macOS și întâmpinați o eroare precum:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Aceasta este o problemă cunoscută a Python pe macOS, unde certificatele SSL ale sistemului nu sunt considerate automat de încredere. Încercați următoarele soluții, în ordine:

**Opțiunea 1: Rulați scriptul Python de instalare a certificatelor (recomandată)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opțiunea 2: Instalați și utilizați `truststore`**

```bash
pip install truststore
```

Apoi adăugați următoarele la începutul notebookului sau al scriptului, înainte de a efectua apeluri de rețea:

```python
import truststore
truststore.inject_into_ssl()
```

## Ați rămas blocat?

Dacă întâmpinați probleme la rularea acestei configurări, alăturați-vă comunității noastre de pe <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> sau <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">deschideți o problemă</a>.

## Lecția următoare

Acum sunteți gata să rulați codul acestui curs. Spor la aprofundarea lumii agenților IA! 

[Introducere în agenții IA și cazuri de utilizare a agenților](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->