# Course Setup

## Introduction

This lesson will cover how to run the code samples of this course.

## Join Other Learners and Get Help

Before you begin cloning your repo, join the [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) to get any help with setup, any questions about the course, or to connect with other learners.

## Clone or Fork this Repo

To begin, please clone or fork the GitHub Repository. This will make your own version of the course material so that you can run, test, and tweak the code!

This can be done by clicking the link to <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork the repo</a>

You should now have your own forked version of this course at the following link:

![Forked Repo](../../../translated_images/en/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (recommended for workshop / Codespaces)

  >The full repository can be large (~3 GB) when you download the full history and all files. If you're only attending the workshop or only need a few lesson folders, a shallow clone (or a sparse clone) downloads much less.

#### Quick shallow clone — minimal history, all files

Replace `<your-username>` in the commands below with your fork URL (or the upstream URL if you prefer).

To clone only the latest commit history (small download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

To clone a specific branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partial (sparse) clone — minimal blobs + only selected folders

This uses partial clone and sparse-checkout (requires Git 2.25+ and recommends a modern Git version with partial clone support):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Traverse into the repo folder:

```bash
cd ai-agents-for-beginners
```

Then specify which folders you want (the example below shows two folders):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

After cloning and verifying the files, if you only need the files and want to free up space (no Git history), please delete the repository metadata (💀 irreversible — you will lose all Git functionality):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Using GitHub Codespaces (recommended to avoid large local downloads)

- Create a new Codespace for this repo via the [GitHub UI](https://github.com/codespaces).  

- In the terminal of the newly created Codespace, run one of the shallow/or sparse clone commands above to bring only the lesson folders you need into the Codespace workspace.
- Optional: after cloning inside Codespaces, remove .git to reclaim extra space (see removal commands above).
- Note: If you prefer to open the repo directly in Codespaces (without an extra clone), be aware that Codespaces will construct the devcontainer environment and may still provision more than you need.

#### Tips

- Always replace the clone URL with your fork if you want to edit/and commit.
- If you later need more history or files, you can fetch them or adjust sparse-checkout to include additional folders.

## Running the Code

This course offers a series of Jupyter Notebooks that you can run to get hands-on experience building AI Agents.

The Foundry notebooks use **Microsoft Agent Framework (MAF)**. `FoundryChatClient` sends requests to the **Responses API on your Foundry project**. The agent and its Python tools run in the kernel; calling `as_agent()` does not publish a hosted agent.

The instructions below apply to the `*-python-agent-framework.ipynb` notebooks. Other Python samples, including the separate Azure OpenAI and local-model notebooks, have their own prerequisites.

## Requirements

- Python 3.12+
  - **NOTE**: If you don't have Python 3.12 installed, make sure to install it. Then create your venv using python3.12 to ensure the correct versions are installed from the requirements.txt file.
  
    >Example

    Create a Python venv directory:

    ```bash
    python -m venv venv
    ```

    Then activate the venv environment for:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: For the sample code using .NET, make sure to install [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) or later. Then, check your installed .NET SDK version:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Required for authentication. Install from [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Subscription** — For access to Microsoft Foundry and Microsoft Foundry Agent Service.
- **Microsoft Foundry Project** — A project with a deployed model (e.g., `gpt-5-mini`). See [Step 1](#step-1-create-a-microsoft-foundry-project) below.

We have included a `requirements.txt` file in the root of this repository that contains all the Python packages required to run the code samples.

You can install them by running the following command in your terminal at the root of the repository:

```bash
pip install -r requirements.txt
```

We recommend creating a Python virtual environment to avoid any conflicts and issues.

## Setup VSCode

Make sure that you are using the right version of Python in VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Set Up Microsoft Foundry and Microsoft Foundry Agent Service

### Step 1: Create a Microsoft Foundry Project

You need a Microsoft Foundry **project** with a deployed model to run the notebooks. If you already have access to one, skip to Step 2. Otherwise, create the project in the current Microsoft Foundry experience; a hub is not required.

1. Go to [ai.azure.com](https://ai.azure.com) and sign in with your Azure account.
2. Select **Create project** and follow the prompts to create your project.
3. In the project, go to **Build** → **Models**, select a supported model and deploy it.

### Step 2: Retrieve Your Project Endpoint and Model Deployment Name

From your project in the Microsoft Foundry portal:

- **Project Endpoint** — Go to the **Overview** page and copy the endpoint URL.

![Project Connection String](../../../translated_images/en/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Go to **Build** → **Models**, select your deployed model and note its deployment name.

### Step 3: Sign in to Azure with `az login`

Run `az login` in a terminal **on the machine or in the Codespace that runs your Jupyter kernel**. Choose the subscription containing the project from Step 1.

#### Personal Microsoft accounts

A personal Microsoft account (such as `@hotmail.com` or `@outlook.com`) with an Azure free or pay-as-you-go subscription can use these notebooks. You do **not** need a work or school account or a new tenant. Your subscription is already associated with a Microsoft Entra tenant, often called **Default Directory**. You still need an available model deployment and quota; model calls can incur charges.

In the Azure portal, switch to the directory containing your subscription and copy **Microsoft Entra ID → Overview → Tenant ID**. If the CLI already has the right subscription selected, `az account show --query tenantId -o tsv` gives the same ID. Replace the placeholders below (including the angle brackets):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Why `az login`?** These notebooks use `AzureCliCredential` so they use the CLI identity you chose, not another account cached by your editor. No model API key is required. Normally, you do **not** pass `--scope`: the SDK requests a token for the service. If the CLI explicitly asks you to sign in again for the Foundry audience, use `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Keep the `https://` prefix.

#### Give the learner access to the project

To run these notebooks against an existing deployment, use **Foundry User** (formerly **Azure AI User**) on the **Foundry project**, or equivalent data-plane permissions inherited from its parent resource. This role supports project inference and building agents. Permission to view or manage the Azure resource does not by itself grant data-plane access. Creating a project and deploying a model in Step 1 are separate administrative tasks.

In the project's **Access control (IAM)**, check the learner's access before adding a role. If needed, ask someone with permission to assign roles at that scope (for example, an **Owner** there) to run the following command. Use the learner's **user object ID in the project's tenant**, not their email, tenant ID, or subscription ID. The learner can get it after signing in with `az ad signed-in-user show --query id -o tsv`. Copy the project's full Azure **resource ID** (ending in `/accounts/<account>/projects/<project>`) from its portal properties; it is **not** the HTTPS endpoint.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

This is the stable role ID recommended in [Microsoft Learn: role-based access control for Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Allow a few minutes for a new assignment to take effect.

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

Open `.env` and fill in these two values:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | Where to find it |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portal → your project → **Overview** page |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portal → **Build** → **Models** → your deployed model's deployment name |
| `AZURE_TENANT_ID` (optional) | Set to the tenant ID from Step 3 to pin token requests to the project's directory. Leave unset to use the active CLI directory. |

That's it for most lessons! The notebooks will authenticate automatically through your `az login` session.

### Step 5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Run this inside the virtual environment you created earlier, then select that environment as the notebook's Jupyter kernel.

### Verify your setup

- [ ] Run `az account show` in the kernel's environment. Check `tenantId` and the subscription `id` against the directory and subscription shown for the Foundry project in the Azure portal.
- [ ] Run `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. A timestamp means Entra issued a Foundry token; the query avoids printing the token itself. This does **not** test project permissions.
- [ ] Open that subscription's Foundry resource and project. Compare its **Overview → Project endpoint** with `AZURE_AI_PROJECT_ENDPOINT` in your `.env`, including the account hostname and `/api/projects/<project-name>`. Check the deployment name in that same project. The URL alone does not identify the subscription or tenant.
- [ ] After `az login`, `az account set` or an `.env` edit, restart the Jupyter kernel, then run the notebook from the first cell. The preflight checks configuration and token acquisition; the first agent run checks service access. Do not share tokens or unredacted account output when asking for help.

## Optional Setup: Foundry IQ (Azure AI Search; Lessons 5 and 16)

Lessons 5 and 16 use an **in-memory knowledge base** by default. Lesson 5 never contacts a Search service. Lesson 16 switches to an existing index only when **both** `AZURE_SEARCH_SERVICE_ENDPOINT` and `AZURE_SEARCH_API_KEY` are set. It only queries the index, so use a **query key**, not an admin key. See the [Lesson 16 prerequisites](../16-deploying-scalable-agents/README.md#prerequisites) for the index fields.

The RBAC steps below apply to the separate index-creation guide and your own code. Skip them for the lesson notebooks; they do not enable keyless Search in Lesson 16.

1. **Enable role-based access** on your search service:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Assign yourself the required roles** (create/load indexes and query):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Add the endpoint** to your `.env` file:

| Variable | Where to find it |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portal → your **Azure AI Search** resource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | For the optional Lesson 16 integration: Azure portal → your search service → **Settings** → **Keys** → **Manage query keys** |

> **Why keyless?** Admin keys grant full write access to your search service and can leak via `.env` files. With RBAC, your `az login` identity is used instead — the same keyless Entra ID pattern the course notebooks use (via `AzureCliCredential` / `DefaultAzureCredential`). See [Connect to Azure AI Search using roles](https://learn.microsoft.com/azure/search/search-security-rbac).

See the [Azure AI Search setup guide](./AzureSearch.md) for full index-creation samples in Python and .NET.

## Additional Setup for Notebooks that Call Azure OpenAI Directly

The Azure OpenAI variant in Lesson 2 and the system-message notebook in Lesson 6 call **Azure OpenAI** directly instead of going through a Foundry project. Only set the following variables for samples that use them; they are not required for `*-python-agent-framework.ipynb`.

| Variable | Where to find it |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → your **Azure OpenAI** resource → **Keys and Endpoint** → Endpoint (e.g. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | The name of your deployed model (e.g. `gpt-5-mini`) that supports the Responses API |
| `AZURE_OPENAI_API_KEY` | Optional — only if you use key-based auth instead of `az login` / Entra ID |

> The Responses API uses the stable `/openai/v1/` endpoint, so no `api-version` is required. Sign in with `az login` to use keyless Entra ID authentication.

## Alternative Provider: MiniMax (OpenAI-Compatible)

[MiniMax](https://platform.minimaxi.com/) provides large-context models (up to 204K tokens) through an OpenAI-compatible API. Since the Microsoft Agent Framework's `OpenAIChatClient` works with any OpenAI-compatible endpoint, you can use MiniMax as a drop-in alternative for lessons that use `OpenAIChatClient`.

Add these variables to your `.env` file:

| Variable | Where to find it |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Use `https://api.minimax.io/v1` (default value) |
| `MINIMAX_MODEL_ID` | Model name to use (e.g., `MiniMax-M3`) |

**Example models**: `MiniMax-M3` (recommended), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (faster responses). Model names and availability can change over time, and access to a given model may depend on your account.

The code samples that use `OpenAIChatClient` (e.g., Lesson 14 hotel booking workflow) will automatically detect and use your MiniMax configuration when `MINIMAX_API_KEY` is set.

## Alternative Provider: Novita AI (OpenAI-Compatible)

[Novita AI](https://novita.ai/llm-api) provides an OpenAI-compatible API for open-source and frontier LLMs (DeepSeek, Llama, Qwen, and more). Since the Microsoft Agent Framework's `OpenAIChatClient` works with any OpenAI-compatible endpoint, you can use Novita AI as a drop-in alternative to Azure OpenAI or OpenAI.

Add these variables to your `.env` file:

| Variable | Where to find it |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Use `https://api.novita.ai/openai/v1` (default value) |
| `NOVITA_MODEL_ID` | Model name to use (e.g., `moonshotai/kimi-k3`) |

**Example models**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI also hosts many other open-source model families (Llama, Qwen, GLM, and more) — check the [Novita AI model library](https://novita.ai/llm-api) for the current list of available models and their model IDs.

The current samples do not automatically consume `NOVITA_*` variables. To use Novita AI, pass these values explicitly when constructing `OpenAIChatClient` in the sample you are running.

## Alternative Provider: Foundry Local (Run Models On-Device)

[Foundry Local](https://foundrylocal.ai) is a lightweight runtime that downloads, manages, and serves language models **entirely on your own machine** through an OpenAI-compatible API — no cloud required.

Because the Microsoft Agent Framework's `OpenAIChatClient` works with any OpenAI-compatible endpoint, Foundry Local is a drop-in local alternative to Azure OpenAI.

**1. Install Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Download and run a model** (this also starts the local service):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Install the Python SDK** used to load the model and start the local endpoint:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Point the Microsoft Agent Framework at your local model:**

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

> **Note:** Foundry Local exposes an OpenAI-compatible **Chat Completions** endpoint. Use it for local development and offline scenarios. For the full **Responses API** feature set (stateful conversations, etc.), use Azure OpenAI or a Microsoft Foundry project.

## Additional Setup for Lesson 8 (Bing Grounding Workflow)

The conditional workflow sample in Lesson 8 uses **Grounding with Bing Search**. It requires a separate, paid Bing resource connected to your Foundry project, as well as a model deployment that supports the tool. Ask a project administrator to provision and connect the resource; day-to-day notebook users only need permission to use the existing project connection. See [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) for the current setup steps.

Set this variable in `.env` if you plan to run the sample:

| Variable | Where to find it |
|----------|-----------------|
| `BING_CONNECTION_ID` | In your Foundry project, open **Connections**, select the Bing Search connection, and copy its full project connection ID. See the [Bing Search setup guide](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Troubleshooting

### “Authentication failed against tenant” or AADSTS errors

Check the project's directory, then run `az login --tenant "<tenant-id>"` and select its subscription again. If you set `AZURE_TENANT_ID`, it must match. Complete any interactive MFA or consent prompt. If the error persists, use the specific AADSTS code to diagnose it; creating a new directory does not grant access to the existing project.

### 401 or 403 PermissionDenied

A **401** usually means the service did not accept the token: check sign-in, tenant, project endpoint and token audience in [Verify your setup](#verify-your-setup). A **403** after successful token acquisition usually means the signed-in principal lacks **Foundry User** on that project. Check the effective assignment, scope and propagation time before retrying. A successful direct Azure OpenAI model call does not prove access to Foundry Agent Service.

### The terminal works but the notebook does not

In VS Code, use **Select Kernel** to choose the Python environment where you installed `requirements.txt`. Check `import sys; print(sys.executable)` in the notebook if unsure. A local terminal, remote kernel and Codespace can each have different CLI sessions. Sign in where the kernel runs, check for stale shell variables overriding `.env`, restart the kernel and rerun from the first cell. The VS Code Azure account may differ from `az account show`; these notebooks deliberately use the latter.

If a different sample uses `DefaultAzureCredential`, [its credential chain](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) can select an environment-configured service principal, managed identity or cached VS Code identity before the CLI. Check which identity has the project role. For a local CLI-based exercise, use `AzureCliCredential` rather than assigning permissions to an unintended identity.

### The sign-in window fails on Windows or cannot open remotely

For a Windows Web Account Manager (WAM) error, try browser sign-in: run `az config set core.enable_broker_on_windows=false`, then `az login --tenant "<tenant-id>"`. Set the option back to `true` to restore WAM. For Codespaces, SSH or another environment without a browser, run `az login --tenant "<tenant-id>" --use-device-code` **in the remote terminal** and follow its instructions. See [interactive Azure CLI sign-in](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL Certificate Verification Errors on macOS

If you are on macOS and encounter an error like:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

This is a known issue with Python on macOS where the system SSL certificates are not automatically trusted. Try the following solutions in order:

**Option 1: Run Python's Install Certificates script (recommended)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Option 2: Install and use `truststore`**

```bash
pip install truststore
```

Then add the following at the top of your notebook or script before making any network calls:

```python
import truststore
truststore.inject_into_ssl()
```

## Stuck Somewhere?

If you have any issues running this setup, hop into our <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> or <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">create an issue</a>.

## Next Lesson

You are now ready to run the code for this course. Happy learning more about the world of AI Agents! 

[Introduction to AI Agents and Agent Use Cases](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->