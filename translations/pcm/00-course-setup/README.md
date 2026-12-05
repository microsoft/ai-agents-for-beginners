# Course Setup

## Introduction

Dis lesson go cover ow to run di code samples wey dey dis course.

## Join Other Learners and Get Help

Before you begin to clone your repo, join di [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) to get any help wit setup, any question about the course, or to connect wit oda learners dem.

## Clone or Fork dis Repo

To start, abeg clone or fork di GitHub Repository. Dis go make your own version of di course material so dat you fit run, test, and adjust di code!

You fit do dis by clicking di link to <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork di repo</a>

You suppose get your own forked version of dis course for di link wey dey below:

![Forked Repo](../../../translated_images/pcm/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (we recommend for workshop / Codespaces)

  >Di full repository fit big (~3 GB) when you download full history and all files. If you dey attend workshop only or you just need some few lesson folders, shallow clone (or sparse clone) go download less tins.

#### Quick shallow clone — minimal history, all files

Replace `<your-username>` for di commands below wit your fork URL (or di upstream URL if na dat you prefer).

To clone only di latest commit history (small download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

To clone a specific branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partial (sparse) clone — minimal blobs + only selected folders

Dis one dey use partial clone and sparse-checkout (require Git 2.25+ and we recommend modern Git wey get partial clone support):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Enter di repo folder:

```bash
cd ai-agents-for-beginners
```

Then specify di folders wey you want (example below show two folders):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

After you clone and confirm di files, if you just need di files and you want free space (no git history), abeg delete di repository metadata (💀di one no fit undo — you go lose all Git functionality):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Using GitHub Codespaces (we recommend to avoid big local downloads)

- Create new Codespace for dis repo through di [GitHub UI](https://github.com/codespaces).  

- For di terminal inside di new codespace, run one of di shallow/sparse clone commands wey dey above to bring only di lesson folders wey you need inside di Codespace workspace.
- Optional: after you clone inside Codespaces, remove .git to free extra space (check removal commands above).
- Note: If you like open di repo directly for Codespaces (without extra clone), sabi say Codespaces go build di devcontainer environment and fit still bring more tins pass wetin you need.

#### Tips

- Always change di clone URL to your fork if you wan edit/commit.
- If later you need more history or files, you fit fetch dem or adjust sparse-checkout to add more folders.

## Running the Code

Dis course get series of Jupyter Notebooks wey you fit run to get hands-on experience for building AI Agents.

Di code samples dey use **Microsoft Agent Framework (MAF)** wit di `FoundryChatClient`, wey connect to **Microsoft Foundry Agent Service V2** (di Responses API) through **Microsoft Foundry**.

All Python notebooks get label `*-python-agent-framework.ipynb`.

## Requirements

- Python 3.12+
  - **NOTE**: If you no get Python3.12 install, make sure say you install am. Then create your venv by using python3.12 to make sure say correct versions go dey install from requirements.txt file.
  
    >Example

    Create Python venv directory:

    ```bash
    python -m venv venv
    ```

    Then activate venv environment for:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: For di sample codes wey use .NET, make sure say you install [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or later. Then check your installed .NET SDK version:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — E dey required for authentication. Install am from [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — For access to Microsoft Foundry and Microsoft Foundry Agent Service.
- **Microsoft Foundry Project** — Project wey get model wey dem deploy (e.g., `gpt-5-mini`). Check [Step 1](#step-1-create-a-microsoft-foundry-project) below.

We include one `requirements.txt` file for root of dis repository wey get all di required Python packages to run the code samples.

You fit install dem by running di following command for your terminal for root of di repository:

```bash
pip install -r requirements.txt
```

We recommend say make you create Python virtual environment to avoid any conflicts and wahala.

## Setup VSCode

Make sure say you dey use di correct version of Python for VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Set Up Microsoft Foundry and Microsoft Foundry Agent Service

### Step 1: Create Microsoft Foundry Project

You need Microsoft Foundry **project** wey get deployed model to run di notebooks. Make project directly inside di current Microsoft Foundry experience; you no need hub.

1. Go to [ai.azure.com](https://ai.azure.com) and sign in wit your Azure account.
2. Choose **Create project** and follow di prompts to create your project.
3. For di project, deploy model (e.g., `gpt-5-mini`) from **Models + Endpoints** → **Deploy model**.

### Step 2: Retrieve Your Project Endpoint and Model Deployment Name

From your project for Microsoft Foundry portal:

- **Project Endpoint** — Go to **Overview** page and copy di endpoint URL.

![Project Connection String](../../../translated_images/pcm/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Go to **Models + Endpoints**, select your deployed model, and note di **Deployment name** (e.g., `gpt-5-mini`).

### Step 3: Sign in to Azure wit `az login`

Majority of notebooks authenticate through your **Azure CLI sign-in** — using `AzureCliCredential` or `DefaultAzureCredential` (both dey pick your `az login` session) from di `azure-identity` package — so no need API keys. Some lessons and optional integrations dey use API keys; check each lesson prerequisites for any extra environment variables. Dis one need say you sign in through Azure CLI.

1. **Install Azure CLI** if you never install before: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Sign in** by running:

    ```bash
    az login
    ```

    Or if you dey remote/Codespace environment wey no get browser:

    ```bash
    az login --use-device-code
    ```

3. **Choose your subscription** if e ask — pick di one wey get your Foundry project.

4. **Make sure** you sign in:

    ```bash
    az account show
    ```

> **Why `az login`?** Di notebooks dey authenticate using `AzureCliCredential` (or `DefaultAzureCredential`, wey still dey pick your Azure CLI sign-in) from di `azure-identity` package. Dis one mean say your Azure CLI session dey provide di credentials — no API keys or secrets for your `.env` file. Dis na [security best practice](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Step 4: Create Your `.env` File

Copy di example file:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Open `.env` and put these two values:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → your project → **Overview** page |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Models + Endpoints** → your deployed model name |

Na so e be for most lessons! Di notebooks go automatically authenticate through your `az login` session.

### Step 5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

We recommend say run dis inside di virtual environment wey you create before.

## Optional Setup: Azure AI Search (Lessons 5 and 16)

Lesson 5 (Agentic RAG) and Lesson 16 notebooks go run out of di box wit **in-memory knowledge base** — no extra Azure resources needed. If you want make dem use real **Azure AI Search** index, know say di **Lesson 16 notebook currently dey use key-based authentication**: e dey switch from in-memory search to Azure AI Search only if **both** `AZURE_SEARCH_SERVICE_ENDPOINT` **and** `AZURE_SEARCH_API_KEY` dey set, otherwise e go stay for in-memory search — so if you want run am for real index, you gats set di admin key too. Keyless authentication wit Microsoft Entra ID (RBAC) na di recommended way for your own production code, wey dey follow di `az login` flow wey dem dey use for everywhere else for dis course.

Di RBAC steps wey dey below apply to di setup-guide samples and your own code. Dem no dey enable keyless authentication for di Lesson 16 notebook; Lesson 16 still need both di endpoint and admin key to use Azure AI Search.

1. **Enable role-based access** for your search service:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Assign yourself di required roles** (create/load indexes and query):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Add di endpoint** to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → your **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Needed (with di endpoint) to enable Azure AI Search for di Lesson 16 notebook, wey dey use key-based auth. Azure portal → **Settings** → **Keys** → primary admin key |

> **Why keyless?** Admin keys dey give full write access to your search service and dem fit leak through `.env` files. Wit RBAC, your `az login` identity na im dey use — di same keyless Entra ID pattern wey di course notebooks dey use (via `AzureCliCredential` / `DefaultAzureCredential`). See [Connect to Azure AI Search using roles](https://learn.microsoft.com/azure/search/search-security-rbac).

Check di [Azure AI Search setup guide](./AzureSearch.md) for full index-creation samples for Python and .NET.

## Additional Setup for Lessons wey Call Azure OpenAI Directly (Lessons 6 and 8)

Some notebooks for lessons 6 and 8 dey call **Azure OpenAI** directly (using di **Responses API**) instead of going through a Microsoft Foundry project. Di samples before dem dey use GitHub Models, wey dem don stop to use and e no support Responses API. Add these variables to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → your **Azure OpenAI** resource → **Keys and Endpoint** → Endpoint (e.g. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Di name of your deployed model (e.g. `gpt-5-mini`) wey support di Responses API |
| `AZURE_OPENAI_API_KEY` | Optional — only if you dey use key-based auth instead of `az login` / Entra ID |

> Di Responses API dey use di stable `/openai/v1/` endpoint, so no `api-version` dey required. Sign in wit `az login` to use keyless Entra ID authentication.

## Alternative Provider: MiniMax (OpenAI-Compatible)

[MiniMax](https://platform.minimaxi.com/) dey provide large-context models (up to 204K tokens) through OpenAI-compatible API. Since Microsoft Agent Framework’s `OpenAIChatClient` fit work wit any OpenAI-compatible endpoint, you fit use MiniMax as drop-in alternative for lessons wey dey use `OpenAIChatClient`.

Add these variables to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Use `https://api.minimax.io/v1` (na di default value) |
| `MINIMAX_MODEL_ID` | Model name to use (e.g., `MiniMax-M3`) |

**Example models**: `MiniMax-M3` (we recommend), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (faster responses). Model names and availability fit change as time dey go, and access to model fit depend on your account.

Di code samples wey dey use `OpenAIChatClient` (e.g., Lesson 14 hotel booking workflow) go automatically detect and use your MiniMax configuration when `MINIMAX_API_KEY` dey set.

## Alternative Provider: Novita AI (OpenAI-Compatible)

[Novita AI](https://novita.ai/llm-api) dey provide OpenAI-compatible API for open-source and frontier LLMs (DeepSeek, Llama, Qwen, and more). As Microsoft Agent Framework's `OpenAIChatClient` fit work wit any OpenAI-compatible endpoint, you fit use Novita AI as better alternative to Azure OpenAI or OpenAI.

Add these variables for your `.env` file:

| Variable | Weh you go find am |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Use `https://api.novita.ai/openai/v1` (default value) |
| `NOVITA_MODEL_ID` | Model name wey you go use (e.g., `moonshotai/kimi-k3`) |

**Example models**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI still dey host plenty other open-source model families (Llama, Qwen, GLM, and more) — make you check the [Novita AI model library](https://novita.ai/llm-api) for the current list of models wey dey and their model IDs.

The current samples no dey automatically use `NOVITA_*` variables. To use Novita AI, make you pass these values clearly when you dey construct `OpenAIChatClient` for the sample wey you dey run.

## Alternative Provider: Foundry Local (Run Models On-Device)

[Foundry Local](https://foundrylocal.ai) na lightweight runtime wey dey download, manage, and serve language models **entirely on your own machine** through OpenAI-compatible API — no need cloud at all.

Because Microsoft Agent Framework's `OpenAIChatClient` fit work wit any OpenAI-compatible endpoint, Foundry Local na local drop-in replacement for Azure OpenAI.

**1. Install Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Download and run model** (this one go start local service too):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Install the Python SDK** wey you go take load the model and start the local endpoint:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Point Microsoft Agent Framework to your local model:**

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

> **Note:** Foundry Local dey provide OpenAI-compatible **Chat Completions** endpoint. Use am for local development and offline use cases. For full **Responses API** feature set (stateful conversations, etc.), use Azure OpenAI or Microsoft Foundry project.

## Additional Setup for Lesson 8 (Bing Grounding Workflow)

The conditional workflow notebook for lesson 8 dey use **Bing grounding** through Microsoft Foundry. If you want run that sample, add this variable to your `.env` file:

| Variable | Weh you go find am |
|----------|-----------------|
| `BING_CONNECTION_ID` | Microsoft Foundry portal → your project → **Management** → **Connected resources** → your Bing connection → copy the connection ID |

## Troubleshooting

### SSL Certificate Verification Errors for macOS

If you dey macOS and you see error like this one:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

This na common problem for Python on macOS wey system SSL certificates no dey automatically trusted. Try these solutions in order:

**Option 1: Run Python's Install Certificates script (recommended)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Option 2: Use `connection_verify=False` for your notebook (only for GitHub Models notebooks)**

For Lesson 6 notebook (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`), dem don already put commented-out workaround. Make you uncomment `connection_verify=False` if you face certificate errors:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Warning:** Disabling SSL verification (`connection_verify=False`) dey reduce security because e skip certificate validation. Make you use am only as temporary fix for development environment. No ever use am for production.

**Option 3: Install and use `truststore`**

```bash
pip install truststore
```

Then add this one for top of your notebook or script before you start any network calls:

```python
import truststore
truststore.inject_into_ssl()
```

## Stuck Somewhere?

If you get any wahala to run this setup, make you come join our <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> or <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">create issue</a>.

## Next Lesson

Now you don ready to run di code for dis course. Happy to learn more about di world of AI Agents!

[Introduction to AI Agents and Agent Use Cases](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->