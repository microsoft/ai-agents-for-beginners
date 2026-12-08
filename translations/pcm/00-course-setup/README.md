# Setup Kɔɔs

## Introdɔkshɔn

Dis lesson go cover how to run code samples for dis kɔɔs.

## Join Other Learners and Get Help

Before you start to clone your repo, join [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) make you fit get help with setup, ask any question about the kɔɔs, or connect with other learners.

## Clone or Fork Dis Repo

To start, abeg clone or fork the GitHub Repository. Dis go make your own version of the kɔɔs material so you fit run, test, and adjust the code!

You fit do dis by clicking the link to <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork the repo</a>

You suppose don get your own forked version of dis kɔɔs for dis link:

![Forked Repo](../../../translated_images/pcm/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (na wetin we recommend for workshop / Codespaces)

  >The full repository fit big (~3 GB) wen you download full history and all files. If na only workshop you dey attend or you only need small number of lesson folders, shallow clone (or sparse clone) go download much less.

#### Quick shallow clone — small history, all files

Replace `<your-username>` for the commands below with your fork URL (or the upstream URL if na wetin you prefer).

To clone only the latest commit history (small download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

To clone one particular branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partial (sparse) clone — small blobs + only folders wey you select

Dis dey use partial clone and sparse-checkout (e need Git 2.25+ and modern Git with partial clone support na wetin we recommend):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Enter inside the repo folder:

```bash
cd ai-agents-for-beginners
```

Then show which folders you want (example below show two folders):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

After you don clone and confirm the files, if na only files you need and you wan free space (without git history), abeg delete the repository metadata (💀you no fit reverse am — you go lose all Git functionality):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Use GitHub Codespaces (na wetin we recommend to avoid big local downloads)

- Create new Codespace for dis repo through the [GitHub UI](https://github.com/codespaces).  

- For terminal of the new codespace wey you don create, run one of the shallow/sparse clone commands above to bring only the lesson folders wey you need enter the Codespace workspace.
- Optional: after you clone inside Codespaces, remove .git to reclaim extra space (see the removal commands above).
- Note: If you prefer to open the repo directly inside Codespaces (without another clone), remember say Codespaces go build the devcontainer environment and e fit still provide more than wetin you need.

#### Tips

- Always replace the clone URL with your fork if you wan edit/commit.
- If you need more history or files later, you fit fetch dem or adjust sparse-checkout to include more folders.

## How to Run the Code

Dis kɔɔs get some Jupyter Notebooks wey you fit run to get practical experience building AI Agents.

The Foundry notebooks dey use **Microsoft Agent Framework (MAF)**. `FoundryChatClient` dey send requests to the **Responses API for your Foundry project**. The agent and im Python tools dey run for the kernel; when you call `as_agent()`, e no publish hosted agent.

The instructions below na for the `*-python-agent-framework.ipynb` notebooks. Other Python samples, including the separate Azure OpenAI and local-model notebooks, get their own prerequisites.

## Wetin You Need

- Python 3.12+
  - **NOTE**: If you never install Python3.12, make sure say you install am. Then create your venv with python3.12 so say the correct versions go install from the requirements.txt file.
  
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

- .NET 10+: For the sample codes wey dey use .NET, make sure say you install [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or later. Then check the .NET SDK version wey you don install:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — You need am for authentication. Install am from [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — To access Microsoft Foundry and Microsoft Foundry Agent Service.
- **Microsoft Foundry Project** — Project wey get deployed model (e.g., `gpt-5-mini`). See [Step 1](#step-1-create-a-microsoft-foundry-project) below.

We don put `requirements.txt` file for the root of dis repository wey get all the Python packages wey you need to run the code samples.

You fit install dem by running dis command for your terminal at the root of the repository:

```bash
pip install -r requirements.txt
```

We recommend make you create Python virtual environment to avoid any conflicts and wahala.

## Setup VSCode

Make sure say you dey use the correct Python version for VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Set Up Microsoft Foundry and Microsoft Foundry Agent Service

### Step 1: Create Microsoft Foundry Project

You need Microsoft Foundry **project** wey get deployed model to run the notebooks. If you already fit access one, skip go Step 2. If not, create the project for the current Microsoft Foundry experience; you no need hub.

1. Go to [ai.azure.com](https://ai.azure.com) and sign in with your Azure account.
2. Select **Create project** and follow the prompts to create your project.
3. For the project, go to **Build** → **Models**, select supported model and deploy am.

### Step 2: Get Your Project Endpoint and Model Deployment Name

From your project for the Microsoft Foundry portal:

- **Project Endpoint** — Go to the **Overview** page and copy the endpoint URL.

![Project Connection String](../../../translated_images/pcm/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Go to **Build** → **Models**, select your deployed model and note the deployment name.

### Step 3: Sign in to Azure with `az login`

Run `az login` for a terminal **on the machine or inside the Codespace wey dey run your Jupyter kernel**. Choose the subscription wey get the project from Step 1.

#### Personal Microsoft accounts

Personal Microsoft account (like `@hotmail.com` or `@outlook.com`) wey get Azure free or pay-as-you-go subscription fit use these notebooks. You **no** need work or school account or new tenant. Your subscription don already connect to Microsoft Entra tenant, wey dem dey often call **Default Directory**. You still need model deployment and quota wey dey available; model calls fit cost money.

For the Azure portal, switch go the directory wey get your subscription and copy **Microsoft Entra ID → Overview → Tenant ID**. If the CLI don already select the correct subscription, `az account show --query tenantId -o tsv` go give the same ID. Replace the placeholders below (including the angle brackets):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Why `az login`?** These notebooks dey use `AzureCliCredential` so dem go use the CLI identity wey you choose, no be another account wey your editor keep for cache. You no need model API key. Normally you **no** pass `--scope`: the SDK dey request token for the service. If the CLI clearly ask you to sign in again for the Foundry audience, use `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Keep the `https://` prefix.

#### Give the learner access to the project

To run these notebooks with an existing deployment, use **Foundry User** (wey dem call **Azure AI User** before) for the **Foundry project**, or equivalent data-plane permissions wey you inherit from the parent resource. This role dey support project inference and agent building. Permission to view or manage the Azure resource no mean say you get data-plane access. Creating project and deploying model for Step 1 na separate administrative tasks.

For the project's **Access control (IAM)**, check the learner's access before you add role. If e necessary, ask person wey get permission to assign roles for that scope (for example, an **Owner** there) to run the command below. Use the learner's **user object ID for the project's tenant**, no be their email, tenant ID or subscription ID. The learner fit get am after sign-in with `az ad signed-in-user show --query id -o tsv`. Copy the project's full Azure **resource ID** (wey end with `/accounts/<account>/projects/<project>`) from im portal properties; e **no be** the HTTPS endpoint.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Na this stable role ID Microsoft Learn recommend for [role-based access control for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Wait small minutes make new assignment start to work.

### Step 4: Create Your `.env` File

Copy the example file:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Open `.env` and fill these two values:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → your project → **Overview** page |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Build** → **Models** → the deployment name for your deployed model |
| `AZURE_TENANT_ID` (optional) | Set am to the tenant ID from Step 3 to make token requests use the project's directory. Leave am unset to use the active CLI directory. |

Na so e be for most lessons! The notebooks go authenticate automatically through your `az login` session.

### Step 5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Run am inside the virtual environment wey you create earlier, then select that environment as the notebook's Jupyter kernel.

### Check say your setup dey work

- [ ] Run `az account show` inside the kernel's environment. Check `tenantId` and the subscription `id` against the directory and subscription wey dem show for the Foundry project in the Azure portal.
- [ ] Run `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Timestamp mean say Entra don issue Foundry token; the query no print the token itself. Dis one **no** test project permissions.
- [ ] Open the Foundry resource and project for that subscription. Compare its **Overview → Project endpoint** with `AZURE_AI_PROJECT_ENDPOINT` inside your `.env`, including the account hostname and `/api/projects/<project-name>`. Check the deployment name for that same project. The URL alone no show which subscription or tenant e belong to.
- [ ] After `az login`, `az account set` or any `.env` edit, restart the Jupyter kernel, then run the notebook from the first cell. The preflight checks configuration and token acquisition; the first agent run checks service access. No share tokens or account output wey no redact am when you dey ask for help.

## Optional Setup: Foundry IQ (Azure AI Search; Lessons 5 and 16)

Lessons 5 and 16 dey use **in-memory knowledge base** by default. Lesson 5 no ever connect to Search service. Lesson 16 go switch to existing index only if **both** `AZURE_SEARCH_SERVICE_ENDPOINT` and `AZURE_SEARCH_API_KEY` dey set. E only query the index, so use **query key**, no be admin key. See [Lesson 16 prerequisites](../16-deploying-scalable-agents/README.md#prerequisites) to see the index fields.

The RBAC steps below na for the separate index-creation guide and your own code. Skip dem for the lesson notebooks; dem no enable keyless Search for Lesson 16.

1. **Enable role-based access** for your search service:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Give yourself the roles wey you need** (create/load indexes and query):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Add the endpoint** to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → your **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | For the optional Lesson 16 integration: Azure portal → your search service → **Settings** → **Keys** → **Manage query keys** |

> **Why keyless?** Admin keys dey give full write access to your search service and fit leak through `.env` files. With RBAC, dem go use your `az login` identity instead — na the same keyless Entra ID pattern wey the course notebooks dey use (through `AzureCliCredential` / `DefaultAzureCredential`). See [Connect to Azure AI Search using roles](https://learn.microsoft.com/azure/search/search-security-rbac).

See [Azure AI Search setup guide](./AzureSearch.md) for full index-creation samples in Python and .NET.

## Extra Setup for Notebooks Wey Call Azure OpenAI Directly

The Azure OpenAI version for Lesson 2 and the system-message notebook for Lesson 6 call **Azure OpenAI** directly instead of passing through a Foundry project. Set the variables wey dey below only for samples wey dey use them; dem no dey needed for `*-python-agent-framework.ipynb`.

| Variable | Where to find am |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → your **Azure OpenAI** resource → **Keys and Endpoint** → Endpoint (e.g. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | The name of your deployed model (e.g. `gpt-5-mini`) wey dey support the Responses API |
| `AZURE_OPENAI_API_KEY` | Optional — only if you dey use key-based auth instead of `az login` / Entra ID |

> The Responses API dey use the stable `/openai/v1/` endpoint, so e no need `api-version`. Sign in with `az login` to use Entra ID authentication wey no need key.

## Another Provider: MiniMax (OpenAI-Compatible)

[MiniMax](https://platform.minimaxi.com/) dey provide models wey fit handle plenty context (up to 204K tokens) through OpenAI-compatible API. Since Microsoft Agent Framework's `OpenAIChatClient` dey work with any OpenAI-compatible endpoint, you fit use MiniMax as direct alternative for lessons wey dey use `OpenAIChatClient`.

Add these variables to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Use `https://api.minimax.io/v1` (default value) |
| `MINIMAX_MODEL_ID` | Model name to use (e.g., `MiniMax-M3`) |

**Models wey you fit use**: `MiniMax-M3` (recommended), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (responses faster). Model names and availability fit change over time, and whether you fit access one model fit depend on your account.

The code samples wey dey use `OpenAIChatClient` (e.g., Lesson 14 hotel booking workflow) go automatically detect and use your MiniMax setup when `MINIMAX_API_KEY` dey set.

## Another Provider: Novita AI (OpenAI-Compatible)

[Novita AI](https://novita.ai/llm-api) dey provide OpenAI-compatible API for open-source and frontier LLMs (DeepSeek, Llama, Qwen, and more). Since Microsoft Agent Framework's `OpenAIChatClient` dey work with any OpenAI-compatible endpoint, you fit use Novita AI as direct alternative to Azure OpenAI or OpenAI.

Add these variables to your `.env` file:

| Variable | Where to find am |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Use `https://api.novita.ai/openai/v1` (default value) |
| `NOVITA_MODEL_ID` | Model name to use (e.g., `moonshotai/kimi-k3`) |

**Models wey you fit use**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI dey host plenty other open-source model families too (Llama, Qwen, GLM, and more) — check [Novita AI model library](https://novita.ai/llm-api) for the current list of models wey dey available and their model IDs.

The current samples no dey automatically use `NOVITA_*` variables. To use Novita AI, pass these values by yourself when you dey construct `OpenAIChatClient` in the sample wey you dey run.

## Another Provider: Foundry Local (Run Models On-Device)

[Foundry Local](https://foundrylocal.ai) na lightweight runtime wey dey download, manage, and serve language models **entirely for your own machine** through OpenAI-compatible API — cloud no dey needed.

Because Microsoft Agent Framework's `OpenAIChatClient` dey work with any OpenAI-compatible endpoint, Foundry Local na direct local alternative to Azure OpenAI.

**1. Install Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Download and run one model** (this one go start the local service too):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Install the Python SDK** wey dem dey use to load the model and start the local endpoint:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Direct Microsoft Agent Framework to your local model:**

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

> **Note:** Foundry Local dey expose OpenAI-compatible **Chat Completions** endpoint. Use am for local development and when you dey work offline. For all the features of the **Responses API** (stateful conversations, etc.), use Azure OpenAI or Microsoft Foundry project.

## Extra Setup for Lesson 8 (Bing Grounding Workflow)

The conditional workflow sample for Lesson 8 dey use **Grounding with Bing Search**. E need separate Bing resource wey you go pay for, connected to your Foundry project, plus model deployment wey dey support the tool. Ask project administrator make e set up and connect the resource; people wey dey use the notebook every day only need permission to use the project connection wey dey already. See [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) for the latest setup steps.

Set this variable for `.env` if you plan to run the sample:

| Variable | Where to find am |
|----------|-----------------|
| `BING_CONNECTION_ID` | For your Foundry project, open **Connections**, select the Bing Search connection, and copy the full project connection ID. See [Bing Search setup guide](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## How to Fix Problems

### “Authentication failed against tenant” or AADSTS errors

Check the project's directory, then run `az login --tenant "<tenant-id>"` and select the subscription again. If you set `AZURE_TENANT_ID`, e must match. Complete any interactive MFA or consent prompt. If the error continue, use the specific AADSTS code to find the cause; creating new directory no go give you access to the existing project.

### 401 or 403 PermissionDenied

**401** usually mean say the service no accept the token: check sign-in, tenant, project endpoint and token audience for [Verify your setup](#verify-your-setup). **403** after successful token acquisition usually mean say the signed-in principal no get **Foundry User** role for that project. Check the assignment wey dey active, scope and propagation time before you try again. If direct Azure OpenAI model call work, e no prove say you get access to Foundry Agent Service.

### The terminal dey work but the notebook no dey work

For VS Code, use **Select Kernel** to choose the Python environment wey you install `requirements.txt` into. Check `import sys; print(sys.executable)` for the notebook if you no sure. Local terminal, remote kernel and Codespace fit each get different CLI sessions. Sign in for where the kernel dey run, check whether old shell variables dey override `.env`, restart the kernel and run am again from the first cell. The VS Code Azure account fit different from `az account show`; these notebooks dey deliberately use the second one.

If another sample dey use `DefaultAzureCredential`, [the credential chain](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) fit choose an environment-configured service principal, managed identity or cached VS Code identity before the CLI. Check which identity get the project role. For local CLI-based exercise, use `AzureCliCredential` instead of giving permissions to identity wey you no mean to use.

### The sign-in window no dey work for Windows or e no fit open remotely

For Windows Web Account Manager (WAM) error, try browser sign-in: run `az config set core.enable_broker_on_windows=false`, then `az login --tenant "<tenant-id>"`. Set the option back to `true` to turn WAM back on. For Codespaces, SSH or another environment wey no get browser, run `az login --tenant "<tenant-id>" --use-device-code` **for the remote terminal** and follow the instructions. See [interactive Azure CLI sign-in](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL Certificate Verification Errors for macOS

If you dey use macOS and you see error like this:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

This na known issue with Python for macOS where the system SSL certificates no dey trusted automatically. Try these solutions one by one:

**Option 1: Run Python's Install Certificates script (recommended)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Option 2: Install and use `truststore`**

```bash
pip install truststore
```

Then add the following for the top of your notebook or script before you make any network calls:

```python
import truststore
truststore.inject_into_ssl()
```

## You Need Help?

If you get any problem while you dey run this setup, join our <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> or <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">create an issue</a>.

## Next Lesson

You don ready to run the code for this course now. Enjoy learning more about the world of AI Agents!

[Introduction to AI Agents and Agent Use Cases](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->