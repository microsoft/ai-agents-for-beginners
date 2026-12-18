# Set Up Course

## Introduction

Dis lesson go show how to run code samples for dis course.

## Join Other Learners and Get Help

Before you start to clone your repo, join [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) to get help with setup, ask any question about di course, or connect with other learners.

## Clone or Fork Dis Repo

To start, abeg clone or fork di GitHub Repository. Dis go make your own copy of di course materials wey you fit run, test, and adjust.!

You fit do dis by clicking di link to <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork di repo</a>

You suppose don get your own forked copy of dis course for dis link:

![Forked Repo](../../../translated_images/pcm/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (recommended for workshop / Codespaces)

  >Di full repository fit big (~3 GB) when you download di full history and all files. If na workshop you dey attend or you only need a few lesson folders, shallow clone (or sparse clone) go download much less.

#### Quick shallow clone — small history, all files

Replace `<your-username>` for di commands below with your fork URL (or di upstream URL if you prefer).

To clone only di latest commit history (small download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

To clone one particular branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partial (sparse) clone — small blobs + only selected folders

Dis one use partial clone and sparse-checkout (e need Git 2.25+ and we recommend modern Git wey support partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Go inside di repo folder:

```bash
cd ai-agents-for-beginners
```

Then choose di folders wey you want (example below show two folders):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

After you don clone and check di files, if na only files you need and you wan free space (no git history), abeg delete di repository metadata (💀e no fit reverse — you go lose all Git functions):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Use GitHub Codespaces (we recommend am so you no need download plenty files to your computer)

- Create new Codespace for dis repo through di [GitHub UI](https://github.com/codespaces).  

- For di terminal of di new codespace, run one of di shallow/or sparse clone commands above to bring only di lesson folders wey you need enter di Codespace workspace.
- Optional: after you clone am inside Codespaces, remove .git to free more space (see removal commands above).
- Note: If you prefer to open di repo directly inside Codespaces (without another clone), remember say Codespaces go set up di devcontainer environment and e fit still prepare more things pass wetin you need.

#### Tips

- Always replace di clone URL with your fork if you wan edit/and commit.
- If you later need more history or files, you fit fetch them or change sparse-checkout to include more folders.

## Run di Code

Dis course get different Jupyter Notebooks wey you fit run to get practical experience building AI Agents.

Di Foundry notebooks use **Microsoft Agent Framework (MAF)**. `FoundryChatClient` dey send requests to di **Responses API for your Foundry project**. Di agent and im Python tools dey run for di kernel; calling `as_agent()` no publish hosted agent.

Di instructions below apply to di `*-python-agent-framework.ipynb` notebooks. Other Python samples, including di separate Azure OpenAI and local-model notebooks, get their own requirements.

## Requirements

- Python 3.12+
  - **NOTE**: If Python3.12 no dey installed for your system, make sure say you install am. Then create your venv with python3.12 so e go install di correct versions from di requirements.txt file.
  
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

- .NET 10+: For sample codes wey use .NET, make sure say you install [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or newer. Then check di version of .NET SDK wey you don install:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Na am you need for authentication. Install am from [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — To access Microsoft Foundry and Microsoft Foundry Agent Service.
- **Microsoft Foundry Project** — Project wey get deployed model (for example, `gpt-5-mini`). See [Step 1](#step-1-create-a-microsoft-foundry-project) below.

We don include one `requirements.txt` file for di root of dis repository wey get all di Python packages wey you need to run di code samples.

You fit install them by running dis command for your terminal at di root of di repository:

```bash
pip install -r requirements.txt
```

We recommend make you create Python virtual environment so you no go get conflicts or problems.

## Set Up VSCode

Make sure say you dey use di correct Python version for VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Set Up Microsoft Foundry and Microsoft Foundry Agent Service

### Step 1: Create Microsoft Foundry Project

You need Microsoft Foundry **project** wey get deployed model to run di notebooks. If you already get access to one, skip go Step 2. If not, create di project for di current Microsoft Foundry experience; hub no dey required.

1. Go to [ai.azure.com](https://ai.azure.com) and sign in with your Azure account.
2. Choose **Create project** and follow di instructions to create your project.
3. Inside di project, go to **Build** → **Models**, choose model wey dem support and deploy am.

### Step 2: Get Your Project Endpoint and Model Deployment Name

From your project for di Microsoft Foundry portal:

- **Project Endpoint** — Go to di **Overview** page and copy di endpoint URL.

![Project Connection String](../../../translated_images/pcm/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Go to **Build** → **Models**, choose di model wey you deploy and note im deployment name.

### Step 3: Sign in to Azure with `az login`

Run `az login` for terminal **for di machine or Codespace wey dey run your Jupyter kernel**. Choose di subscription wey get di project from Step 1.

#### Personal Microsoft accounts

Personal Microsoft account (like `@hotmail.com` or `@outlook.com`) wey get Azure free or pay-as-you-go subscription fit use dis notebooks. You no **need** work or school account or new tenant. Your subscription already dey connected to Microsoft Entra tenant, wey dem dey often call **Default Directory**. You still need model deployment and quota wey dey available; model calls fit cost money.

For Azure portal, switch to di directory wey get your subscription and copy **Microsoft Entra ID → Overview → Tenant ID**. If di CLI don already choose di correct subscription, `az account show --query tenantId -o tsv` go show di same ID. Replace di placeholders below (including di angle brackets):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Why `az login`?** Dis notebooks use `AzureCliCredential` so dem dey use di CLI identity wey you choose, no be another account wey your editor don save. You no need model API key. Normally you no **need** pass `--scope`: di SDK dey request token for di service. If di CLI directly ask you to sign in again for di Foundry audience, use `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Keep di `https://` prefix.

#### Give di learner access to di project

To run dis notebooks against deployment wey already dey, use **Foundry User** (formerly **Azure AI User**) for di **Foundry project**, or equivalent data-plane permissions wey dem inherit from im parent resource. Dis role support project inference and building agents. Permission to view or manage di Azure resource no mean say e don automatically give data-plane access. Creating project and deploying model for Step 1 na separate admin tasks.

For di project **Access control (IAM)**, check di learner access before you add role. If e need am, ask person wey get permission to assign roles for dat scope (for example, an **Owner** for there) to run dis command. Use di learner **user object ID for di project's tenant**, no be their email, tenant ID or subscription ID. Di learner fit get am after dem sign in with `az ad signed-in-user show --query id -o tsv`. Copy di full Azure of di project **resource ID** (wey end with `/accounts/<account>/projects/<project>`) from im portal properties; na **no be** di HTTPS endpoint.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Na dis stable role ID dem recommend for [Microsoft Learn: role-based access control for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Wait a few minutes make new assignment start to work.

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

Open `.env` and enter dis two values:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → your project → **Overview** page |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Build** → **Models** → deployment name of your deployed model |
| `AZURE_TENANT_ID` (optional) | Set am to di tenant ID from Step 3 to make token requests use di project's directory. Leave am unset to use di active CLI directory. |

Na dat be all for most lessons! Di notebooks go authenticate automatically through your `az login` session.

### Step 5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Run dis inside di virtual environment wey you create before, then choose dat environment as di notebook Jupyter kernel.

### Check your setup

- [ ] Run `az account show` for di kernel environment. Check `tenantId` and di subscription `id` against di directory and subscription wey dey show for di Foundry project inside Azure portal.
- [ ] Run `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Timestamp mean say Entra don issue Foundry token; di query no print di token itself. Dis no **mean** say e don test project permissions.
- [ ] Open di Foundry resource and project for dat subscription. Compare im **Overview → Project endpoint** with `AZURE_AI_PROJECT_ENDPOINT` inside your `.env`, including di account hostname and `/api/projects/<project-name>`. Check di deployment name for dat same project. Di URL alone no show which subscription or tenant e belong to.
- [ ] After `az login`, `az account set` or `.env` edit, restart di Jupyter kernel, then run di notebook from di first cell. Di preflight checks configuration and token acquisition; di first agent run checks service access. No share tokens or account output wey never hide sensitive details when you dey ask for help.

## Optional Setup: Foundry IQ (Azure AI Search; Lessons 5 and 16)

Lessons 5 and 16 use **in-memory knowledge base** by default. Lesson 5 no ever connect to Search service. Lesson 16 go use existing index only when **both** `AZURE_SEARCH_SERVICE_ENDPOINT` and `AZURE_SEARCH_API_KEY` dey set. E only query di index, so use **query key**, no be admin key. See di [Lesson 16 prerequisites](../16-deploying-scalable-agents/README.md#prerequisites) for di index fields.

Di RBAC steps below apply to di separate index-creation guide and your own code. Skip them for di lesson notebooks; dem no enable keyless Search for Lesson 16.

1. **Enable role-based access** for your search service:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Assign di required roles to yourself** (create/load indexes and query):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Add di endpoint** to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → your **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | For optional Lesson 16 integration: Azure portal → your search service → **Settings** → **Keys** → **Manage query keys** |

> **Why use no key?** Admin keys get full write access to your search service and fit leak through `.env` files. With RBAC, na your `az login` identity dem use instead — na di same keyless Entra ID pattern wey di course notebooks use (through `AzureCliCredential` / `DefaultAzureCredential`). See [Connect to Azure AI Search using roles](https://learn.microsoft.com/azure/search/search-security-rbac).

See di [Azure AI Search setup guide](./AzureSearch.md) for full index-creation samples for Python and .NET.

## Extra Setup for Notebooks Wey Call Azure OpenAI Directly

Di Azure OpenAI version for Lesson 2 and di system-message notebook for Lesson 6 dey call **Azure OpenAI** directly instead of passing through a Foundry project. Set di following variables only for samples wey use dem; dem no dey required for `*-python-agent-framework.ipynb`.

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → your **Azure OpenAI** resource → **Keys and Endpoint** → Endpoint (for example, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Di name of your deployed model (for example, `gpt-5-mini`) wey dey support di Responses API |
| `AZURE_OPENAI_API_KEY` | Optional — na only if you dey use key-based auth instead of `az login` / Entra ID |

> Di Responses API dey use di stable `/openai/v1/` endpoint, so e no need `api-version` . Sign in with `az login` to use Entra ID authentication without key.

## Alternative Provider: MiniMax (wey dey OpenAI-Compatible)

[MiniMax](https://platform.minimaxi.com/) dey provide models wey fit handle large context (up to 204K tokens) through an OpenAI-compatible API. Since di Microsoft Agent Framework `OpenAIChatClient` dey work with any OpenAI-compatible endpoint, you fit use MiniMax as direct replacement for lessons wey use `OpenAIChatClient`.

Add dese variables to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Use `https://api.minimax.io/v1` (default value) |
| `MINIMAX_MODEL_ID` | Model name to use (for example, `MiniMax-M3`) |

**Example models**: `MiniMax-M3` (recommended), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (faster responses). Model names and availability fit change over time, and access to any model fit depend on your account.

Di code samples wey use `OpenAIChatClient` (for example, di hotel booking workflow for Lesson 14) go automatically detect and use your MiniMax configuration when `MINIMAX_API_KEY` dey set.

## Alternative Provider: Novita AI (wey dey OpenAI-Compatible)

[Novita AI](https://novita.ai/llm-api) dey provide OpenAI-compatible API for open-source and frontier LLMs (DeepSeek, Llama, Qwen, and others). Since di Microsoft Agent Framework `OpenAIChatClient` dey work with any OpenAI-compatible endpoint, you fit use Novita AI as direct replacement for Azure OpenAI or OpenAI.

Add dese variables to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Use `https://api.novita.ai/openai/v1` (default value) |
| `NOVITA_MODEL_ID` | Model name to use (for example, `moonshotai/kimi-k3`) |

**Example models**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI dey host plenty other open-source model families too (Llama, Qwen, GLM, and others) — check di [Novita AI model library](https://novita.ai/llm-api) to see di current list of available models and their model IDs.

Di current samples no dey automatically use `NOVITA_*` variables. To use Novita AI, pass dese values by yourself when you dey construct `OpenAIChatClient` inside di sample wey you dey run.

## Alternative Provider: Foundry Local (Run Models On-Device)

[Foundry Local](https://foundrylocal.ai) na lightweight runtime wey dey download, manage, and serve language models **completely for your own machine** through an OpenAI-compatible API — no cloud needed.

Because di Microsoft Agent Framework `OpenAIChatClient` dey work with any OpenAI-compatible endpoint, Foundry Local na local alternative wey fit directly replace Azure OpenAI.

**1. Install Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Download and run one model** (dis one go also start di local service):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Install di Python SDK** wey dem dey use to load di model and start di local endpoint:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Point di Microsoft Agent Framework to your local model:**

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

> **Note:** Foundry Local dey provide an OpenAI-compatible **Chat Completions** endpoint. Use am for local development and offline situations. For di full **Responses API** feature set (stateful conversations, and so on), use Azure OpenAI or one Microsoft Foundry project.

## Extra Setup for Lesson 8 (Bing Grounding Workflow)

Di conditional workflow sample for Lesson 8 dey use **Grounding with Bing Search**. E need separate, paid Bing resource wey dem connect to your Foundry project, plus model deployment wey dey support di tool. Ask project administrator to set up and connect di resource; notebook users wey dey use am every day only need permission to use di existing project connection. See [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) to see di current setup steps.

Set dis variable inside `.env` if you plan to run di sample:

| Variable | Where to find am |
|----------|-----------------|
| `BING_CONNECTION_ID` | Inside your Foundry project, open **Connections**, choose di Bing Search connection, and copy di full project connection ID. See di [Bing Search setup guide](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Troubleshooting

### “Authentication failed against tenant” or AADSTS errors

Check di project's directory, then run `az login --tenant "<tenant-id>"` and select di subscription again. If you set `AZURE_TENANT_ID`, e must match. Complete any interactive MFA or consent prompt. If di error continue, use di specific AADSTS code to find di cause; creating new directory no go give you access to di existing project.

### 401 or 403 PermissionDenied

A **401** usually mean say di service no accept di token: check sign-in, tenant, project endpoint and token audience inside [Verify your setup](#verify-your-setup). A **403** wey happen after token acquisition succeed usually mean say di signed-in principal no get **Foundry User** for dat project. Check di effective assignment, scope and propagation time before you try again. Successful direct Azure OpenAI model call no prove say you get access to Foundry Agent Service.

### Di terminal dey work but di notebook no dey work

Inside VS Code, use **Select Kernel** to choose di Python environment wey you install `requirements.txt`inside. Check `import sys; print(sys.executable)` inside di notebook if you no sure. Local terminal, remote kernel and Codespace fit each get different CLI sessions. Sign in for where di kernel dey run, check for old shell variables wey dey override `.env`, restart di kernel and run again from di first cell. Di VS Code Azure account fit different from `az account show`; na di latter dem notebooks dey use on purpose.

If another sample dey use `DefaultAzureCredential`, [its credential chain](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) fit choose service principal wey environment configure, managed identity or cached VS Code identity before CLI. Check which identity get di project role. For local CLI-based exercise, use `AzureCliCredential` instead of giving permissions to identity wey no suppose get dem.

### Di sign-in window dey fail for Windows or e no fit open remotely

For Windows Web Account Manager (WAM) error, try browser sign-in: run `az config set core.enable_broker_on_windows=false`, then `az login --tenant "<tenant-id>"`. Set di option back to `true` to restore WAM. For Codespaces, SSH or another environment wey no get browser, run `az login --tenant "<tenant-id>" --use-device-code` **inside di remote terminal** and follow di instructions. See [interactive Azure CLI sign-in](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL Certificate Verification Errors for macOS

If you dey use macOS and you see error like dis:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Na known issue with Python for macOS, where di system SSL certificates no dey trusted automatically. Try dese solutions one after di other:

**Option 1: Run Python's Install Certificates script (wey dem recommend)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Option 2: Install and use `truststore`**

```bash
pip install truststore
```

Then add dis to di top of your notebook or script before you make any network calls:

```python
import truststore
truststore.inject_into_ssl()
```

## You Stuck Somewhere?

If you get any problem while you dey run dis setup, join our <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> or <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">create one issue</a>.

## Next Lesson

You don ready now to run di code for dis course. Enjoy learning more about di world of AI Agents! 

[Introduction to AI Agents and Agent Use Cases](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->