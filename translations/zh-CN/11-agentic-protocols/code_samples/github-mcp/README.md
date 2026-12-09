# GitHub MCP 服务器示例

## 描述

这是为微软 Reactor 举办的 AI Agents 黑客松创建的演示。

这些工具用于根据用户的 GitHub 仓库推荐黑客松项目。
具体做法如下：

1. **GitHub Agent** - 使用 GitHub MCP 服务器检索仓库及其相关信息。
2. **Hackathon Agent** - 获取 GitHub Agent 提供的数据，并根据用户的项目、使用的语言以及 AI Agents 黑客松的项目赛道，提出创意黑客松项目构想。
3. **Events Agent** - 根据黑客松代理的建议，活动代理将推荐 AI Agent 黑客松系列中的相关活动。
## 运行代码 

### 安装依赖项

此可选的 Chainlit UI 使用 Chainlit 内置的 MCP 集成。Chainlit
2.12.0 当前需要 `mcp<2`，而课程中的其他 MCP 示例使用
MCP SDK 2.3.0。请在其独立的虚拟环境中运行此演示：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 环境变量

此演示使用 Microsoft Agent Framework、Azure OpenAI Service、GitHub MCP 服务器和 Azure AI Search。

确保已设置正确的环境变量，以便使用这些工具：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## 运行 Chainlit 服务器

为了连接到 MCP 服务器，此演示使用 Chainlit 作为聊天界面。 

要运行服务器，请在终端中使用以下命令：

```bash
chainlit run app.py -w
```

这将启动 Chainlit 服务器（地址为 `localhost:8000`），并使用 `event-descriptions.md` 内容填充 Azure AI Search 索引。 

## 连接到 MCP 服务器

要连接到 GitHub MCP 服务器，请点击“在此输入消息...”聊天框下方的“插头”图标：

![MCP 连接](../../../../../translated_images/zh-CN/mcp-chainlit-1.7ed66d648e3cfb28.webp)

然后，点击“连接 MCP”以添加连接到 GitHub MCP 服务器的命令：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

将“[YOUR PERSONAL ACCESS TOKEN]”替换为你的实际个人访问令牌。 

连接后，你应该会看到插头图标旁边显示 (1)，以确认已连接。如果没有，请尝试使用 `chainlit run app.py -w` 重启 Chainlit 服务器。

## 使用演示 

要启动推荐黑客松项目的代理工作流，你可以输入类似以下的消息： 

“为 GitHub 用户 koreyspace 推荐黑客松项目”

Router Agent 将分析你的请求，并确定由哪些代理（GitHub、Hackathon 和 Events）组合处理你的查询最为合适。这些代理协同工作，根据 GitHub 仓库分析、项目构思和相关技术活动提供全面的建议。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->