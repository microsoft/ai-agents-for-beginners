# Github MCP Server 示例

## 说明

这是为 Microsoft Reactor 举办的 AI Agents Hackathon 创建的演示项目。

该工具用于根据用户的 Github 仓库推荐黑客马拉松项目。
具体方式如下：

1. **Github Agent** - 使用 Github MCP Server 获取仓库及其相关信息。
2. **Hackathon Agent** - 获取 Github Agent 提供的数据，并根据用户的项目、所用语言以及 AI Agents Hackathon 的项目赛道，提出富有创意的黑客马拉松项目创意。
3. **Events Agent** - 根据 Hackathon Agent 的建议，Events Agent 会从 AI Agent Hackathon 系列活动中推荐相关活动。
## 运行代码 

### 安装依赖项

此 Chainlit UI 为可选项，它使用 Chainlit 内置的 MCP 集成。Chainlit
2.12.0 目前要求使用 `mcp<2`，而课程中的其他 MCP 示例使用
MCP SDK 2.3.0。请在单独的虚拟环境中运行此演示：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 环境变量

此演示使用 Microsoft Agent Framework、Azure OpenAI Service、Github MCP Server 和 Azure AI Search。

请确保已正确设置环境变量，以便使用这些工具：

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## 运行 Chainlit Server

为连接到 MCP Server，此演示使用 Chainlit 作为聊天界面。 

要运行服务器，请在终端中使用以下命令：

```bash
chainlit run app.py -w
```

这将启动 Chainlit 服务器，地址为 `localhost:8000` 并使用 `event-descriptions.md` 内容填充 Azure AI Search 索引。 

## 连接到 MCP Server

要连接到 Github MCP Server，请点击“在此输入消息...”聊天框下方的“插头”图标：

![MCP 连接](../../../../../translated_images/zh-CN/mcp-chainlit-1.7ed66d648e3cfb28.webp)

然后，您可以点击“连接 MCP”，添加用于连接到 Github MCP Server 的命令：

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

将“[YOUR PERSONAL ACCESS TOKEN]”替换为您自己的个人访问令牌。 

连接后，您应该会看到一个 (1) 显示在插头图标旁边，以确认已连接。如果没有，请尝试使用 `chainlit run app.py -w`.

## 使用演示 

要启动用于推荐黑客马拉松项目的智能体工作流，可以输入类似这样的消息： 

“为 Github 用户 koreyspace 推荐黑客马拉松项目”

Router Agent 会分析您的请求，并确定由哪些智能体组合 (GitHub、Hackathon 和 Events) 最适合处理您的查询。这些智能体会协同工作，根据 GitHub 仓库分析、项目构思和相关技术活动提供全面的推荐。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->