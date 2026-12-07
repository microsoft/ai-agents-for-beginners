# AGENTS.md

## 项目概述

本仓库包含“AI Agents for Beginners”（面向初学者的 AI 智能体）课程，这是一套全面的教育课程，教授构建 AI 智能体所需的一切知识。课程共 18 节课 (编号为 00-18) 涵盖基础知识、设计模式、框架、生产环境部署、本地/设备端智能体以及 AI 智能体安全。

**关键技术:**
- Python 3.12+
- 用于交互式学习的 Jupyter Notebook
- AI 框架：Microsoft Agent Framework (MAF)
- Azure AI 服务：Microsoft Foundry、Microsoft Foundry Agent Service V2

**架构:**
- 基于课程的结构 (00-18 目录)
- 每节课包含：README 文档、代码示例 (Jupyter Notebook)和图像
- 通过自动翻译系统支持多种语言
- 每节课提供一个使用 Microsoft Agent Framework 的 Python Notebook

## 设置命令

### 先决条件
- Python 3.12 或更高版本
- Azure 订阅 (用于 Microsoft Foundry)
- 已安装并完成身份验证的 Azure CLI (`az login`)

### 初始设置

1. **克隆或复刻此仓库:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **创建并激活 Python 虚拟环境:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **安装依赖项:**
   ```bash
   pip install -r requirements.txt
   ```

4. **设置环境变量:**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and endpoints
   ```

### 所需环境变量

对于 **Microsoft Foundry** (必需):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry 项目终结点
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - 模型部署名称 (例如 gpt-5-mini)

对于 **Azure AI Search** (第 05 课 - RAG):
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Azure AI Search 终结点
- `AZURE_SEARCH_API_KEY` - Azure AI Search API 密钥

身份验证：运行 `az login` 然后再运行 Notebook (使用 `AzureCliCredential`).

## 开发工作流

### 运行 Jupyter Notebook

每节课都包含多个适用于不同框架的 Jupyter Notebook：

1. **启动 Jupyter:**
   ```bash
   jupyter notebook
   ```

2. <strong>进入课程目录</strong> (例如， `01-intro-to-ai-agents/code_samples/`)

3. **打开并运行 Notebook:**
   - `*-python-agent-framework.ipynb` - 使用 Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - 使用 Microsoft Agent Framework (.NET)

### 使用 Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- 需要 Azure 订阅
- 使用 `FoundryChatClient` 作为 Agent Service V2 (可在 Foundry 门户中查看智能体)
- 具备内置可观测性的生产就绪方案
- 文件命名模式： `*-python-agent-framework.ipynb`

## 测试说明

这是一个包含示例代码的教育仓库，而非带有自动化测试的生产代码仓库。若要验证设置和更改：

### 手动测试

1. **测试 Python 环境:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **测试 Notebook 执行:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **验证环境变量:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### 运行单个 Notebook

在 Jupyter 中打开 Notebook 并按顺序执行各单元格。每个 Notebook 都是独立的，并包含：
- 导入语句
- 配置加载
- 智能体实现示例
- Markdown 单元格中的预期输出

### 对已部署的智能体进行冒烟测试

对于将智能体部署为 Microsoft Foundry 托管智能体的课程 (01, 04, 05, 16)，仓库在以下位置提供冒烟测试目录 `tests/` 这些测试由 `.github/workflows/smoke-test.yml` 工作流通过 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 操作运行。这是一项轻量级的部署后检查，用于确认 (智能体是否可访问且遵循基本的提示要求？)，并与第 10 和第 16 课中的评估流程相辅相成。请参阅 [tests/README.md](./tests/README.md) 了解目录、课程和智能体之间的对应关系。第 17 课使用 Foundry Local 在本地运行，没有托管终结点，因此应直接运行其 Notebook 进行验证。

## 代码风格

### Python 规范

- **Python 版本**: 3.12+
- <strong>代码风格</strong>: 遵循标准 Python PEP 8 规范
- **Notebook**: 使用清晰的 Markdown 单元格解释概念
- <strong>导入语句</strong>: 按标准库、第三方库、本地导入分组

### Jupyter Notebook 规范

- 在代码单元格前添加描述性 Markdown 单元格
- 在 Notebook 中添加输出示例以供参考
- 使用与课程概念相符且含义清晰的变量名
- 保持 Notebook 按线性顺序执行 (单元格 1 → 2 → 3...)

### 文件组织

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## 构建和部署

### 构建文档

本仓库使用 Markdown 编写文档：
- 每个课程文件夹中的 README.md 文件
- 仓库根目录中的主 README.md
- 通过 GitHub Actions 实现的自动翻译系统

### CI/CD 流水线

位于 `.github/workflows/`:

1. **co-op-translator.yml** - 自动翻译成 50 多种语言
2. **welcome-issue.yml** - 欢迎新建问题的用户
3. **welcome-pr.yml** - 欢迎贡献拉取请求的新用户

### 部署

这是一个教育仓库——没有部署流程。用户可以：
1. 复刻或克隆此仓库
2. 在本地或 GitHub Codespaces 中运行 Notebook
3. 通过修改和试验示例进行学习

## 拉取请求指南

### 提交前

1. **测试你的更改:**
   - 完整运行受影响的 Notebook
   - 确认所有单元格均能无错误执行
   - 检查输出是否恰当

2. **更新文档:**
   - 如果添加了新概念，请更新 README.md
   - 为 Notebook 中的复杂代码添加注释
   - 确保 Markdown 单元格说明代码用途

3. **文件更改:**
   - 避免提交 `.env` 文件 (使用 `.env.example`)
   - 不要提交 `venv/` 或 `__pycache__/` 目录
   - 保留用于展示概念的 Notebook 输出
   - 删除临时文件和备份 Notebook (`*-backup.ipynb`)

### PR 标题格式

使用描述性标题：
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### 必要检查

- Notebook 应能无错误执行
- README 文件应清晰准确
- 遵循仓库中现有的代码模式
- 与其他课程保持一致

## 补充说明

### 常见问题

1. **Python 版本不匹配:**
   - 确保使用 Python 3.12+
   - 某些软件包可能无法在较旧版本上运行
   - 使用 `python3 -m venv` 明确指定 Python 版本

2. **环境变量:**
   - 始终创建 `.env` 基于 `.env.example`
   - 不要提交 `.env` 文件 (它位于 `.gitignore`)
   - 使用以下方式登录 `az login` 以进行无密钥的 Entra ID 身份验证

3. **软件包冲突:**
   - 使用全新的虚拟环境
   - 从 `requirements.txt` 安装，而不是单独安装各个软件包
   - 某些 Notebook 可能需要其 Markdown 单元格中提到的其他软件包

4. **Azure 服务:**
   - Azure AI 服务需要有效的订阅
   - 某些功能仅适用于特定区域
   - 确保 Azure OpenAI 模型部署支持 Responses API

### 学习路径

建议按以下顺序学习各课程：
1. **00-course-setup** - 从这里开始设置环境
2. **01-intro-to-ai-agents** - 了解 AI 智能体基础知识
3. **02-explore-agentic-frameworks** - 了解不同的框架
4. **03-agentic-design-patterns** - 核心设计模式
5. 继续按编号顺序学习后续课程

### 框架选择

根据目标选择框架：
- <strong>所有课程</strong>: Microsoft Agent Framework (MAF) 使用 `FoundryChatClient`
- <strong>智能体在服务器端注册</strong> 于 Microsoft Foundry Agent Service V2 中，并可在 Foundry 门户中查看

### 获取帮助

- 加入 [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 查看课程 README 文件以获取具体指导
- 查看主 [README.md](./README.md) 了解课程概览
- 参阅 [课程设置](./00-course-setup/README.md) 了解详细的设置说明

### 贡献

这是一个开放的教育项目，欢迎贡献：
- 改进代码示例
- 修正错别字或错误
- 添加说明性注释
- 建议新的课程主题
- 翻译成更多语言

请参阅 [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) 了解当前需要解决的问题。

## 项目专属背景

### 多语言支持

本仓库使用自动翻译系统：
- 支持 50 多种语言
- 翻译位于 `/translations/<lang-code>/` 目录中
- GitHub Actions 工作流负责处理翻译更新
- 源文件为仓库根目录中的英文文件

### 课程结构

每节课都遵循一致的模式：
1. 带链接的视频缩略图
2. 课程书面内容 (README.md)
3. 多种框架的代码示例
4. 学习目标和先决条件
5. 附带链接的额外学习资源

### 代码示例命名

格式： `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - 第 1 课，MAF Python
- `14-sequential.ipynb` - 第 14 课，MAF 高级模式
- `16-python-agent-framework.ipynb` - 第 16 课，生产级客户支持智能体
- `17-local-agent-foundry-local.ipynb` - 第 17 课，使用 Foundry Local + Qwen 的本地智能体

### 特殊目录

- `translated_images/` - 用于翻译的本地化图像
- `images/` - 英文内容的原始图像
- `.devcontainer/` - VS Code 开发容器配置
- `.github/` - GitHub Actions 工作流和模板

### 依赖项

关键软件包来自 `requirements.txt`:
- `agent-framework` - Microsoft Agent Framework
- `a2a-sdk` - 智能体到智能体协议支持
- `azure-ai-inference`, `azure-ai-projects` - Azure AI 服务
- `azure-identity` - Azure 身份验证 (AzureCliCredential)
- `azure-search-documents` - Azure AI Search 集成
- `mcp[cli]` - 模型上下文协议支持

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->