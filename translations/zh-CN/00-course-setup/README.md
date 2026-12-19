# 课程设置

## 简介

本课将介绍如何运行课程中的代码示例。

## 加入其他学习者并获取帮助

在开始克隆仓库之前，请加入 [AI Agents For Beginners Discord 频道](https://aka.ms/ai-agents/discord) 以获取设置方面的帮助、解答课程相关问题，或与其他学习者交流。

## 克隆或复刻此仓库

首先，请克隆或复刻此 GitHub 仓库。这样会创建一份课程材料副本，供你运行、测试和调整代码。!

你可以点击链接 <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">复刻此仓库</a>

现在，你应该已经在以下链接中拥有此课程的复刻版本：

![复刻的仓库](../../../translated_images/zh-CN/forked-repo.33f27ca1901baa6a.webp)

### 浅克隆 (研讨会推荐 / Codespaces)

  >完整仓库可能很大 (~3 GB) 下载完整历史记录和所有文件时就是如此。如果你只参加研讨会，或只需要几个课程文件夹，可以使用浅克隆 (或稀疏克隆) 以减少下载内容。

#### 快速浅克隆 — 最少历史记录，包含所有文件

将 `<your-username>` 替换为你的复刻仓库 URL (如果你愿意，也可以使用上游仓库 URL).

仅克隆最新提交历史记录 (小型下载):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

克隆特定分支：

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### 部分 (稀疏) 克隆 — 最少对象，仅包含选定文件夹

此方法使用部分克隆和稀疏检出 (需要 Git 2.25+；建议使用支持部分克隆的现代 Git 版本):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

进入仓库文件夹：

```bash
cd ai-agents-for-beginners
```

然后指定所需的文件夹 (以下示例展示两个文件夹):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

克隆并验证文件后，如果你只需要文件并想释放空间 (不需要 Git 历史记录)，请删除仓库元数据 (💀不可逆 — 你将失去所有 Git 功能):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### 使用 GitHub Codespaces (建议采用此方式以避免在本地下载大型文件)

- 通过 [GitHub UI](https://github.com/codespaces).  

- 在新建的 Codespace 终端中，运行上面的浅克隆或稀疏克隆命令之一/将所需的课程文件夹放入 Codespace 工作区。
- 可选：在 Codespaces 中克隆后，删除 .git 以释放额外空间 (请参阅上面的删除命令).
- 注意：如果你希望直接在 Codespaces 中打开仓库 (而不进行额外克隆)，请注意，Codespaces 会构建 devcontainer 环境，可能仍会配置超出你所需的内容。

#### 提示

- 如果想要编辑，请务必将克隆 URL 替换为你的复刻仓库 URL/并提交。
- 如果之后需要更多历史记录或文件，可以获取这些内容，或调整稀疏检出以包含其他文件夹。

## 运行代码

本课程提供了一系列 Jupyter Notebooks，你可以运行它们来获得构建 AI Agent 的实践经验。

Foundry 笔记本使用 **Microsoft Agent Framework (MAF)**. `FoundryChatClient` 向 Foundry 项目中的 **Responses API 发送请求**. Agent 及其 Python 工具在内核中运行；调用 `as_agent()` 不会发布托管的 Agent。

以下说明适用于 `*-python-agent-framework.ipynb` 笔记本。其他 Python 示例（包括单独的 Azure OpenAI 和本地模型笔记本）有各自的先决条件。

## 要求

- Python 3.12+
  - <strong>注意</strong>: 如果尚未安装 Python3.12，请确保安装它。然后使用 python3.12 创建 venv，以确保从 requirements.txt 文件安装正确的版本。
  
    >示例

    创建 Python venv 目录：

    ```bash
    python -m venv venv
    ```

    然后为以下用途激活 venv 环境：

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+：对于使用 .NET 的示例代码，请确保安装 [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更高版本。然后检查已安装的 .NET SDK 版本：

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — 身份验证所需。请从 [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure 订阅** — 用于访问 Microsoft Foundry 和 Microsoft Foundry Agent Service。
- **Microsoft Foundry 项目** — 已部署模型的项目 (例如， `gpt-5-mini`)。请参阅下方的 [步骤 1](#step-1-create-a-microsoft-foundry-project) 。

我们在此仓库根目录中附带了一个 `requirements.txt` 文件，其中包含运行代码示例所需的所有 Python 包。

你可以在仓库根目录的终端中运行以下命令来安装这些包：

```bash
pip install -r requirements.txt
```

我们建议创建 Python 虚拟环境，以避免冲突和问题。

## 设置 VSCode

确保在 VSCode 中使用正确版本的 Python。

![图片](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## 设置 Microsoft Foundry 和 Microsoft Foundry Agent Service

### 步骤 1：创建 Microsoft Foundry 项目

你需要一个 Microsoft Foundry <strong>项目</strong> 并在其中部署模型，才能运行笔记本。如果你已拥有该项目的访问权限，请跳至步骤 2。否则，请在当前 Microsoft Foundry 体验中创建项目；无需创建中心。

1. 前往 [ai.azure.com](https://ai.azure.com) 并使用 Azure 帐户登录。
2. 选择 <strong>创建项目</strong> 并按照提示创建项目。
3. 在项目中，前往 <strong>生成</strong> → <strong>模型</strong>, 选择受支持的模型并进行部署。

### 步骤 2：获取项目终结点和模型部署名称

在 Microsoft Foundry 门户的项目中：

- <strong>项目终结点</strong> — 前往 <strong>概述</strong> 页面并复制终结点 URL。

![项目连接字符串](../../../translated_images/zh-CN/project-endpoint.8cf04c9975bbfbf1.webp)

- <strong>模型部署名称</strong> — 前往 <strong>生成</strong> → <strong>模型</strong>, 选择已部署的模型并记下其部署名称。

### 步骤 3：登录 Azure，使用 `az login`

在终端中运行 `az login` 在终端中 **在运行 Jupyter 内核的计算机或 Codespace 上**. 选择包含步骤 1 中项目的订阅。

#### 个人 Microsoft 帐户

个人 Microsoft 帐户 (例如 `@hotmail.com` 或 `@outlook.com`) 可使用 Azure 免费订阅或即用即付订阅来运行这些笔记本。你 <strong>不</strong> 需要工作或学校帐户，也不需要新租户。你的订阅已关联到 Microsoft Entra 租户，通常称为 <strong>默认目录</strong>. 你仍需要可用的模型部署和配额；模型调用可能会产生费用。

在 Azure 门户中，切换到包含你订阅的目录并复制 **Microsoft Entra ID → 概述 → 租户 ID**. 如果 CLI 已选择正确的订阅， `az account show --query tenantId -o tsv` 会返回相同的 ID。替换下面的占位符 (包括尖括号):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **为什么 `az login`?** 这些笔记本使用 `AzureCliCredential` 因此会使用你选择的 CLI 身份，而不是编辑器缓存的其他帐户。无需模型 API 密钥。通常你 <strong>不</strong> 传递 `--scope`：SDK 会为该服务请求令牌。如果 CLI 明确要求你为 Foundry 受众重新登录，请使用 `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`。保留 `https://` 前缀。

#### 授予学习者对项目的访问权限

若要使用现有部署运行这些笔记本，请使用 **Foundry User** (以前称为 **Azure AI User**) 角色，并将其分配到 **Foundry 项目**, 或从其父资源继承的同等数据平面权限。此角色支持项目推理和构建 Agent。仅拥有查看或管理 Azure 资源的权限，并不会自动获得数据平面访问权限。步骤 1 中创建项目和部署模型是单独的管理任务。

在项目的 **访问控制 (IAM)**, 中，先检查学习者的访问权限，再添加角色。如有需要，请联系有权在该范围分配角色的人员 (例如，该范围内的 <strong>所有者</strong> ，) 以运行以下命令。请使用学习者的 **项目租户中的用户对象 ID**, 而不是其电子邮件、租户 ID 或订阅 ID。学习者登录后可以使用 `az ad signed-in-user show --query id -o tsv`获取此 ID。复制项目完整的 Azure **资源 ID** (其末尾为 `/accounts/<account>/projects/<project>`) ，可在门户属性中找到；它 <strong>不是</strong> HTTPS 终结点。

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

这是 [Microsoft Learn：Foundry 基于角色的访问控制](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)中推荐的稳定角色 ID。新分配的权限可能需要几分钟才能生效。

### 步骤 4：创建你的 `.env` 文件

复制示例文件：

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

打开 `.env` 并填写以下两个值：

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| 变量 | 查找位置 |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry 门户 → 你的项目 → <strong>概述</strong> 页面 |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry 门户 → <strong>生成</strong> → <strong>模型</strong> → 已部署模型的部署名称 |
| `AZURE_TENANT_ID` (可选) | 设置为步骤 3 中的租户 ID，以便将令牌请求固定到项目所在的目录。留空则使用当前 CLI 目录。 |

大多数课程到此即可完成设置! 笔记本会通过你的 `az login` 会话自动进行身份验证。

### 步骤 5：安装 Python 依赖项

```bash
pip install -r requirements.txt
```

在之前创建的虚拟环境中运行此命令，然后将该环境选作笔记本的 Jupyter 内核。

### 验证你的设置

- [ ] 运行 `az account show` 在内核环境中。检查 `tenantId` 以及订阅 `id` 是否与 Azure 门户中 Foundry 项目所示的目录和订阅一致。
- [ ] 运行 `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`。显示时间戳表示 Entra 已颁发 Foundry 令牌；此查询不会打印令牌本身。它 <strong>不会</strong> 测试项目权限。
- [ ] 打开该订阅中的 Foundry 资源和项目。将其中的 **概述 → 项目终结点** 与 `AZURE_AI_PROJECT_ENDPOINT` 你 `.env`中的内容进行比较，包括帐户主机名和 `/api/projects/<project-name>`。检查同一项目中的部署名称。仅凭 URL 无法确定订阅或租户。
- [ ] 在 `az login`, `az account set` 或 `.env` 编辑后，重启 Jupyter 内核，然后从第一个单元格开始运行笔记本。预检查会验证配置和令牌获取；首次运行 Agent 会检查服务访问权限。寻求帮助时，请勿分享令牌或未删减的帐户输出。

## 可选设置：Foundry IQ (Azure AI Search；课程 5 和 16)

课程 5 和 16 默认使用 <strong>内存知识库</strong> 。课程 5 不会连接 Search 服务。只有在同时设置 <strong>两者</strong> `AZURE_SEARCH_SERVICE_ENDPOINT` 和 `AZURE_SEARCH_API_KEY` 时，课程 16 才会切换到现有索引。它只会查询索引，因此请使用 <strong>查询密钥</strong>, 而不是管理员密钥。请参阅 [课程 16 的先决条件](../16-deploying-scalable-agents/README.md#prerequisites) 了解索引字段。

以下 RBAC 步骤适用于单独的索引创建指南和你自己的代码。笔记本课程无需执行这些步骤；它们不会在课程 16 中启用无密钥 Search。

1. <strong>启用基于角色的访问</strong> 在你的 Search 服务上：

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. <strong>为自己分配所需角色</strong> (创建/加载索引并查询):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. <strong>将终结点添加</strong> 到你的 `.env` 文件中：

| 变量 | 查找位置 |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure 门户 → 你的 **Azure AI Search** 资源 → <strong>概述</strong> → URL |
| `AZURE_SEARCH_API_KEY` | 对于可选的课程 16 集成：Azure 门户 → 你的 Search 服务 → <strong>设置</strong> → <strong>密钥</strong> → <strong>管理查询密钥</strong> |

> **为什么不使用密钥?** 管理员密钥可对 Search 服务进行完整写入操作，并可能通过 `.env` 文件泄露。使用 RBAC 时，会改用你的 `az login` 身份——这与课程笔记本使用的无密钥 Entra ID 模式相同 (通过 `AzureCliCredential` / `DefaultAzureCredential`)。请参阅 [使用角色连接到 Azure AI Search](https://learn.microsoft.com/azure/search/search-security-rbac).

请参阅 [Azure AI Search 设置指南](./AzureSearch.md) 了解完整的 Python 和 .NET 索引创建示例。

## 调用 Azure OpenAI 的笔记本的其他设置

第 2 课中的 Azure OpenAI 版本和第 6 课中的系统消息笔记本会直接调用 **Azure OpenAI** ，而不经过 Foundry 项目。仅为使用这些变量的示例设置以下变量；运行其他示例并不需要它们： `*-python-agent-framework.ipynb`.

| 变量 | 查找位置 |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure 门户 → 你的 **Azure OpenAI** 资源 → <strong>密钥和终结点</strong> → 终结点 (例如 `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | 已部署模型的名称 (例如 `gpt-5-mini`) 支持 Responses API |
| `AZURE_OPENAI_API_KEY` | 可选 — 仅在使用基于密钥的身份验证而非 `az login` / Entra ID |

> Responses API 使用稳定的 `/openai/v1/` 终结点，因此无需 `api-version` 。使用 `az login` 进行无密钥的 Entra ID 身份验证。

## 替代提供商：MiniMax (兼容 OpenAI)

[MiniMax](https://platform.minimaxi.com/) 提供具有超大上下文的模型 (最高可达 204K 个词元) ，并通过兼容 OpenAI 的 API 提供服务。由于 Microsoft Agent Framework 的 `OpenAIChatClient` 可与任何兼容 OpenAI 的终结点配合使用，因此你可以将 MiniMax 用作使用 `OpenAIChatClient`.

的课程的即插即用替代方案。将这些变量添加到你的 `.env` 文件中：

| 变量 | 查找位置 |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax 平台](https://platform.minimaxi.com/) → API 密钥 |
| `MINIMAX_BASE_URL` | 使用 `https://api.minimax.io/v1` (默认值) |
| `MINIMAX_MODEL_ID` | 要使用的模型名称 (例如， `MiniMax-M3`) |

<strong>示例模型</strong>: `MiniMax-M3` (推荐), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (响应速度更快)。模型名称和可用性可能随时间变化，能否访问特定模型也可能取决于你的账户。

使用 `OpenAIChatClient` (的代码示例，例如第 14 课的酒店预订工作流) 会在设置了 `MINIMAX_API_KEY` 后自动检测并使用你的 MiniMax 配置。

## 替代提供商：Novita AI (兼容 OpenAI)

[Novita AI](https://novita.ai/llm-api) 为开源模型和前沿大语言模型提供兼容 OpenAI 的 API (包括 DeepSeek、Llama、Qwen 等)。由于 Microsoft Agent Framework 的 `OpenAIChatClient` 可与任何兼容 OpenAI 的终结点配合使用，因此你可以将 Novita AI 用作 Azure OpenAI 或 OpenAI 的即插即用替代方案。

将这些变量添加到你的 `.env` 文件中：

| 变量 | 查找位置 |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI 控制面板](https://novita.ai/settings/key-management) → API 密钥 |
| `NOVITA_BASE_URL` | 使用 `https://api.novita.ai/openai/v1` (默认值) |
| `NOVITA_MODEL_ID` | 要使用的模型名称 (例如， `moonshotai/kimi-k3`) |

<strong>示例模型</strong>: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`。Novita AI 还托管许多其他开源模型系列 (包括 Llama、Qwen、GLM 等) — 请查看 [Novita AI 模型库](https://novita.ai/llm-api) 以获取当前可用模型及其模型 ID 的列表。

当前示例不会自动读取 `NOVITA_*` 变量。若要使用 Novita AI，请在构造 `OpenAIChatClient` 时，显式传入这些值。

## 替代提供商：Foundry Local (在设备上运行模型)

[Foundry Local](https://foundrylocal.ai) 是一个轻量级运行时，可下载、管理并提供语言模型服务 <strong>完全在你自己的计算机上运行</strong> 并通过兼容 OpenAI 的 API 提供服务 — 无需云端。

由于 Microsoft Agent Framework 的 `OpenAIChatClient` 可与任何兼容 OpenAI 的终结点配合使用，因此 Foundry Local 是 Azure OpenAI 的本地即插即用替代方案。

**1. 安装 Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. 下载并运行模型** (这也会启动本地服务):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. 安装 Python SDK** 用于加载模型并启动本地终结点：

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. 将 Microsoft Agent Framework 指向本地模型:**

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

> **注意:** Foundry Local 提供兼容 OpenAI 的 **Chat Completions** 终结点。可将其用于本地开发和离线场景。若要使用完整的 **Responses API** 功能集 (例如有状态对话等)，请使用 Azure OpenAI 或 Microsoft Foundry 项目。

## 第 8 课的其他设置 (Bing Grounding 工作流)

第 8 课中的条件工作流示例使用 **Grounding with Bing Search**. 它需要一个连接到 Foundry 项目的单独付费 Bing 资源，以及支持该工具的模型部署。请项目管理员预配并连接该资源；日常使用笔记本的用户只需有权使用现有项目连接即可。请参阅 [使用 Bing Search 工具的 Grounding 代理](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) 了解当前设置步骤。

如果计划运行此示例，请在 `.env` 中设置此变量：

| 变量 | 查找位置 |
|----------|-----------------|
| `BING_CONNECTION_ID` | 在 Foundry 项目中，打开 <strong>连接</strong>, 选择 Bing Search 连接，并复制其完整的项目连接 ID。请参阅 [Bing Search 设置指南](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## 故障排除

### “针对租户的身份验证失败”或 AADSTS 错误

检查项目的目录，然后运行 `az login --tenant "<tenant-id>"` 并重新选择其订阅。如果设置了 `AZURE_TENANT_ID`，它必须与之匹配。完成任何交互式 MFA 或授权提示。如果错误仍然存在，请使用具体的 AADSTS 代码进行诊断；创建新目录并不会授予对现有项目的访问权限。

### 401 或 403 PermissionDenied

通常 **401** 表示服务未接受令牌：请在 [验证你的设置](#verify-your-setup)中检查登录、租户、项目终结点和令牌受众。 **403** 成功获取令牌后出现 **Foundry User** 通常表示已登录主体缺少该项目上的角色。重试前，请检查有效分配、范围和传播时间。直接调用 Azure OpenAI 模型成功，并不能证明你有权访问 Foundry Agent Service。

### 终端可以运行，但笔记本不行

在 VS Code 中，使用 <strong>选择内核</strong> 来选择安装了 `requirements.txt`的 Python 环境。如果不确定，请在笔记本中检查 `import sys; print(sys.executable)` 。本地终端、远程内核和 Codespace 可能各自使用不同的 CLI 会话。请在内核运行的环境中登录，并检查是否有过时的 shell 变量覆盖了 `.env`；然后重启内核，并从第一个单元格开始重新运行。VS Code Azure 账户可能与 `az account show`不同；这些笔记本有意使用后者。

如果其他示例使用 `DefaultAzureCredential`, [其凭据链](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) 可能会优先于 CLI 选择通过环境配置的服务主体、托管标识或缓存的 VS Code 标识。请检查哪个标识具有项目角色。对于基于本地 CLI 的练习，请使用 `AzureCliCredential` ，而不要将权限分配给非预期的标识。

### Windows 上的登录窗口失败或无法远程打开

如果 Windows Web Account Manager (WAM) 出错，请尝试浏览器登录：运行 `az config set core.enable_broker_on_windows=false`，然后运行 `az login --tenant "<tenant-id>"`。将选项设回 `true` 以恢复 WAM。对于 Codespaces、SSH 或其他无法使用浏览器的环境，请在远程终端中运行 `az login --tenant "<tenant-id>" --use-device-code` **并按其说明操作。请参阅** 交互式 Azure CLI 登录 [。](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS 上的 SSL 证书验证错误

如果你使用 macOS 并遇到类似以下错误：

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

这是 macOS 上 Python 的一个已知问题：系统 SSL 证书不会自动受到信任。请按以下顺序尝试这些解决方案：

**选项 1：运行 Python 的 Install Certificates 脚本 (推荐)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**选项 2：安装并使用 `truststore`**

```bash
pip install truststore
```

然后，在进行任何网络调用之前，将以下内容添加到笔记本或脚本的开头：

```python
import truststore
truststore.inject_into_ssl()
```

## 遇到问题了？

如果运行此设置时遇到任何问题，请加入我们的 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> 或 <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">提交问题</a>.

## 下一课

现在你已经可以运行本课程的代码了。祝你继续愉快地探索 AI Agent 的世界！! 

[AI Agent 简介与 Agent 用例](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->