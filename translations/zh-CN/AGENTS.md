# AGENTS.md

## 项目概述

本仓库包含“AI Agents for Beginners”，这是一门全面的教育课程，涵盖构建 AI 智能体所需的一切知识。课程包含 18 节课 (编号为 00-18) 涵盖基础知识、设计模式、框架、生产部署、本地/设备端智能体以及 AI 智能体的安全性。

**关键技术:**
- Python 3.12+
- 用于交互式学习的 Jupyter Notebooks
- AI 框架：Microsoft Agent Framework (MAF)
- 云平台：Microsoft Foundry 和 Microsoft Foundry Agent Service

**架构:**
- 基于课程的结构 (00-18 目录)
- 每节课包含：README 文档、代码示例 (Jupyter notebooks)和图片
- 通过自动翻译系统提供多语言支持
- 各课程中的 Python notebooks，云端示例主要使用 Microsoft Agent Framework，个别示例使用特定提供商或本地运行时

## 设置命令

### 先决条件
- Python 3.12 或更高版本
- Azure 订阅 (用于 Microsoft Foundry)
- 已安装并完成身份验证的 Azure CLI (`az login`)

### 初始设置

1. **克隆或 fork 仓库:**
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
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### 必需的环境变量

适用于 **Microsoft Foundry** (必需):
- `AZURE_AI_PROJECT_ENDPOINT` — Microsoft Foundry 项目终结点
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` — 模型部署名称 (例如 gpt-5-mini)

适用于 **第 16 课的可选搜索集成**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` — Foundry IQ (Azure AI Search) 服务终结点
- `AZURE_SEARCH_API_KEY` — 现有索引的查询密钥。第 05 课的 Python notebook 使用内存数据。

身份验证：运行 `az login` 然后再运行 notebooks (使用 `AzureCliCredential`).

## 开发工作流程

### 运行 Jupyter Notebooks

每节课都包含适用于不同框架的多个 Jupyter notebooks：

1. **启动 Jupyter:**
   ```bash
   jupyter notebook
   ```

2. <strong>进入课程目录</strong> (例如 `01-intro-to-ai-agents/code_samples/`)

3. **打开并运行 notebooks:**
   - `*-python-agent-framework.ipynb` — 使用 Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` — 使用 Microsoft Agent Framework (.NET)

### 使用 Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- 需要 Azure 订阅
- 使用 `FoundryChatClient` 访问项目的 Responses API； `as_agent()` 创建的是进程内智能体，而不是门户资源。
- 可用于生产环境，内置可观测性功能
- 文件模式： `*-python-agent-framework.ipynb`

## 测试说明

这是一个包含示例代码的教育仓库，而不是包含自动化测试的生产代码仓库。要验证环境设置和更改：

### 手动测试

1. **测试 Python 环境:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **测试 notebook 执行:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **验证环境变量:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### 运行单个 Notebook

在 Jupyter 中打开 notebooks 并依次执行单元格。每个 notebook 都是独立的，包含：
- 导入语句
- 配置加载
- 智能体实现示例
- Markdown 单元格中的预期输出

### 对已部署智能体进行冒烟测试

对于将智能体部署为 Microsoft Foundry 托管智能体的课程 (01, 04, 05, 16)，仓库在 (01, 04, 05, 16)下提供了冒烟测试目录，这些测试由 `tests/` 工作流通过 `.github/workflows/smoke-test.yml` 运行，使用 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 操作。这些测试是轻量级的部署后检查 (智能体是否可访问，是否符合基本的提示预期？)，用于补充第 10 课和第 16 课中的评估流水线。有关目录、课程和智能体之间的映射，请参阅 [tests/README.md](./tests/README.md) 。第 17 课使用 Foundry Local 在本地运行，没有托管终结点，因此通过直接运行其 notebook 进行验证。

## 代码风格

### Python 约定

- **Python 版本**: 3.12+
- <strong>代码风格</strong>: 遵循标准 Python PEP 8 约定
- **Notebooks**: 使用清晰的 Markdown 单元格解释概念
- <strong>导入</strong>: 按标准库、第三方库、本地模块分组

### Jupyter Notebook 约定

- 在代码单元格之前添加描述性 Markdown 单元格
- 在 notebooks 中添加输出示例供参考
- 使用与课程概念相符的清晰变量名
- 保持 notebook 执行顺序线性 (单元格 1 → 2 → 3...)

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

1. **co-op-translator.yml** — 自动翻译为 50 多种语言
2. **welcome-issue.yml** — 欢迎新 issue 创建者
3. **welcome-pr.yml** — 欢迎新 pull request 贡献者

### 部署

这是一个教育仓库，没有部署流程。用户可以：
1. Fork 或克隆仓库
2. 在本地或 GitHub Codespaces 中运行 notebooks
3. 通过修改和尝试示例进行学习

## Pull Request 指南

### 提交前

1. **测试更改:**
   - 完整运行受影响的 notebooks
   - 确认所有单元格执行时没有错误
   - 检查输出是否恰当

2. **文档更新:**
   - 添加新概念时更新 README.md
   - 为 notebooks 中的复杂代码添加注释
   - 确保 Markdown 单元格说明其用途

3. **文件更改:**
   - 避免提交 `.env` 文件 (使用 `.env.example`)
   - 不要提交 `venv/` 或 `__pycache__/` 目录
   - 当 notebook 输出有助于展示概念时予以保留
   - 删除临时文件和备份 notebooks (`*-backup.ipynb`)

### PR 标题格式

使用具有描述性的标题：
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### 必需的检查

- Notebooks 应能无错误地执行
- README 文件应清晰准确
- 遵循仓库中现有的代码模式
- 与其他课程保持一致

## 其他说明

### 常见注意事项

1. **Python 版本不匹配:**
   - 确保使用 Python 3.12+
   - 某些包可能无法在旧版本上运行
   - 使用 `python3 -m venv` 明确指定 Python 版本

2. **环境变量:**
   - 始终创建 `.env` ，其内容基于 `.env.example`
   - 不要提交 `.env` 文件 (它位于 `.gitignore`)
   - 使用 `az login` 登录，以进行无密钥 Entra ID 身份验证

3. **包冲突:**
   - 使用全新的虚拟环境
   - 从 `requirements.txt` 安装，而不是逐个安装包
   - 某些 notebooks 可能需要其 Markdown 单元格中提到的额外包

4. **Azure 服务:**
   - Azure AI 服务需要有效订阅
   - 某些功能仅在特定区域提供
   - 确保 Azure OpenAI 模型部署支持 Responses API

### 学习路径

建议按以下顺序学习课程：
1. **00-course-setup** — 从这里开始设置环境
2. **01-intro-to-ai-agents** — 了解 AI 智能体基础知识
3. **02-explore-agentic-frameworks** — 了解不同的框架
4. **03-agentic-design-patterns** — 核心设计模式
5. 按编号顺序继续学习后续课程

### 框架选择

根据目标选择框架和运行时：
- **大多数云端 Python 示例**: Microsoft Agent Framework (MAF) 配合 `FoundryChatClient`; `as_agent()` 创建进程内智能体。
- <strong>例外</strong>: 某些示例直接调用 Azure OpenAI，第 17 课使用 Foundry Local。请查看课程 README 了解其先决条件。
- <strong>服务端提示智能体</strong> 需要显式调用以创建智能体版本。托管框架代码是单独的部署步骤；请参阅第 02 课和第 16 课。

### 获取帮助

- 加入 [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- 查阅各课程的 README 文件以获取具体指导
- 查看主 [README.md](./README.md) 了解课程概述
- 参阅 [Course Setup](./00-course-setup/README.md) 获取详细设置说明

### 贡献

这是一个开放的教育项目，欢迎贡献：
- 改进代码示例
- 修复拼写错误或其他错误
- 添加说明性注释
- 建议新的课程主题
- 翻译为更多语言

请查看 [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) 了解当前需求。

## 项目特定信息

### 多语言支持

本仓库使用自动翻译系统：
- 支持 50 多种语言
- 翻译文件位于 `/translations/<lang-code>/` 目录中
- GitHub Actions 工作流负责翻译更新
- 英文源文件位于仓库根目录

### 课程结构

每节课遵循统一的结构：
1. 带链接的视频缩略图
2. 书面课程内容 (README.md)
3. 多个框架的代码示例
4. 学习目标和先决条件
5. 附有额外学习资源链接

### 代码示例命名

格式： `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` — 第 1 课，MAF Python
- `14-sequential.ipynb` — 第 14 课，MAF 高级模式
- `16-python-agent-framework.ipynb` — 第 16 课，生产环境客户支持智能体
- `17-local-agent-foundry-local.ipynb` — 第 17 课，使用 Foundry Local + Qwen 的本地智能体

### 特殊目录

- `translated_images/` — 翻译内容的本地化图片
- `images/` — 英文内容的原始图片
- `.devcontainer/` — VS Code 开发容器配置
- `.github/` — GitHub Actions 工作流和模板

### 依赖项

主要包来自 `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` — Microsoft Agent Framework 和课程集成
- `azure-ai-projects` — Microsoft Foundry 项目和智能体版本
- `azure-identity` — Azure 身份验证 (AzureCliCredential)
- `azure-search-documents` — Azure AI Search 集成
- `mcp[cli]` — Model Context Protocol 支持

可选的远程 A2A 客户端使用 `agent-framework-a2a` 和 `a2a-sdk`，版本单独固定于 `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->