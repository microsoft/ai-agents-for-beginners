# AGENTS.md

## Overview of di Project

Dis repository get "AI Agents for Beginners" - one complete educational course wey dey teach everything wey person need to build AI Agents. Di course get 18 lessons (wey dem number 00-18) wey cover fundamentals, design patterns, frameworks, production deployment, local/agents for device, and security of AI agents.

**Key Technologies:**
- Python 3.12+
- Jupyter Notebooks for interactive learning
- AI Frameworks: Microsoft Agent Framework (MAF)
- Cloud platform: Microsoft Foundry and Microsoft Foundry Agent Service

**Architecture:**
- Structure based on lessons (directories 00-18)
- Each lesson get: README documentation, code samples (Jupyter notebooks), and images
- Support for many languages through automated translation system
- Python notebooks across di lessons, wey mostly dey use Microsoft Agent Framework for cloud examples, with exceptions wey depend on provider and local runtime

## Setup Commands

### Wetin You Need Before You Start
- Python 3.12 or higher
- Azure subscription (for Microsoft Foundry)
- Azure CLI installed and you don sign in (`az login`)

### Initial Setup

1. **Clone or fork di repository:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Create and activate Python virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Environment Variables Wey You Need

For **Microsoft Foundry** (Wey You Need):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry project endpoint
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Model deployment name (for example, gpt-5-mini)

For di **optional search integration for Lesson 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) service endpoint
- `AZURE_SEARCH_API_KEY` - Query key for existing index. Di Lesson 05 Python notebook dey use data wey dey memory.

Authentication: Run `az login` before you run notebooks (dey use `AzureCliCredential`).

## Development Workflow

### Run Jupyter Notebooks

Each lesson get plenty Jupyter notebooks for different frameworks:

1. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Go to one lesson directory** (for example, `01-intro-to-ai-agents/code_samples/`)

3. **Open and run notebooks:**
   - `*-python-agent-framework.ipynb` - Wey dey use Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Wey dey use Microsoft Agent Framework (.NET)

### Work with Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- E need Azure subscription
- E dey use `FoundryChatClient` for di project Responses API; `as_agent()` e dey create agent wey dey run inside di process, no be portal resource.
- E ready for production, with observability wey dey inside
- File pattern: `*-python-agent-framework.ipynb`

## Testing Instructions

Dis na educational repository wey get example code, no be production code wey get automated tests. To check say your setup and changes dey work:

### Manual Testing

1. **Test Python environment:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Test notebook execution:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Check environment variables:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Run Individual Notebooks

Open notebooks for Jupyter and run di cells one after di other. Each notebook fit stand by itself and e get:
- Import statements
- Configuration loading
- Example agent implementations
- Expected outputs for markdown cells

### Smoke-Test Agents Wey Don Deploy

For lessons wey dem deploy agent as Microsoft Foundry hosted agent (01, 04, 05, 16), di repo get smoke-test catalogs for `tests/` wey di `.github/workflows/smoke-test.yml` workflow dey run through di [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) action. Dis na small check after deployment (whether di agent dey reachable and dey follow basic prompt expectations?), wey dey complement di evaluation pipeline for Lessons 10 and 16. See [tests/README.md](./tests/README.md) to see how catalog, lesson, and agent dey match. Lesson 17 dey run locally with Foundry Local and e no get hosted endpoint, so run di notebook directly to validate am.

## Code Style

### Python Conventions

- **Python Version**: 3.12+
- **Code Style**: Follow standard Python PEP 8 conventions
- **Notebooks**: Use clear markdown cells to explain concepts
- **Imports**: Group by standard library, third-party, and local imports

### Jupyter Notebook Conventions

- Put descriptive markdown cells before code cells
- Add output examples inside notebooks for reference
- Use clear variable names wey match lesson concepts
- Make notebook execution order dey one straight line (cell 1 → 2 → 3...)

### File Organization

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Build and Deployment

### Build Documentation

Dis repository dey use Markdown for documentation:
- README.md files for each lesson folder
- Main README.md for repository root
- Automated translation system through GitHub Actions

### CI/CD Pipeline

E dey inside `.github/workflows/`:

1. **co-op-translator.yml** - Automatic translation to more than 50 languages
2. **welcome-issue.yml** - E dey welcome people wey create new issue
3. **welcome-pr.yml** - E dey welcome people wey contribute new pull request

### Deployment

Dis na educational repository - no deployment process dey. Users fit:
1. Fork or clone di repository
2. Run notebooks for your computer or for GitHub Codespaces
3. Learn by changing and trying di examples

## Pull Request Guidelines

### Before You Submit

1. **Test your changes:**
   - Run affected notebooks finish
   - Check say all cells run without errors
   - Check say di outputs make sense

2. **Documentation updates:**
   - Update README.md if you add new concepts
   - Add comments for notebooks to explain complex code
   - Make sure markdown cells explain di purpose

3. **File changes:**
   - No commit `.env` files (use `.env.example`)
   - No commit `venv/` or `__pycache__/` directories
   - Keep notebook outputs when dem dey show concepts
   - Remove temporary files and backup notebooks (`*-backup.ipynb`)

### PR Title Format

Use titles wey explain di change:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Checks Wey You Need

- Notebooks suppose run without errors
- README files suppose dey clear and correct
- Follow code patterns wey already dey for di repository
- Keep things consistent with other lessons

## Extra Notes

### Common Problems

1. **Python version no match:**
   - Make sure say na Python 3.12+ you dey use
   - Some packages fit no work with older versions
   - Use `python3 -m venv` to set Python version clearly

2. **Environment variables:**
   - Always create `.env` from `.env.example`
   - No commit `.env` file (e dey inside `.gitignore`)
   - Sign in with `az login` for keyless Entra ID authentication

3. **Package conflicts:**
   - Use fresh virtual environment
   - Install from `requirements.txt` instead of installing packages one by one
   - Some notebooks fit need extra packages wey dem mention for their markdown cells

4. **Azure services:**
   - Azure AI services need active subscription
   - Some features dey work only for certain regions
   - Make sure your Azure OpenAI model deployment support Responses API

### Learning Path

Recommended order to go through di lessons:
1. **00-course-setup** - Start here to set up your environment
2. **01-intro-to-ai-agents** - Understand di fundamentals of AI agents
3. **02-explore-agentic-frameworks** - Learn about different frameworks
4. **03-agentic-design-patterns** - Main design patterns
5. Continue through numbered lessons one after di other

### Choose Framework

Choose framework and runtime based on wetin you wan do:
- **Most cloud Python examples**: Microsoft Agent Framework (MAF) with `FoundryChatClient`; `as_agent()` dey create agent wey dey run inside di process.
- **Exceptions**: Some samples dey call Azure OpenAI directly, and Lesson 17 dey use Foundry Local. Check di lesson README for wetin you need before you start.
- **Server-side prompt agents** need one clear agent-version creation call. Hosting framework code na separate deployment step; see Lessons 02 and 16.

### Get Help

- Join di [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Check lesson README files for specific guidance
- Check di main [README.md](./README.md) for course overview
- Check [Course Setup](./00-course-setup/README.md) for detailed setup instructions

### Contributing

Dis na open educational project. We welcome contributions:
- Improve code examples
- Fix typos or errors
- Add comments to make things clearer
- Suggest new lesson topics
- Translate to more languages

See [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) to see wetin people need now.

## Context Wey Special to Dis Project

### Support for Many Languages

Dis repository dey use automated translation system:
- More than 50 languages dey supported
- Translations dey inside `/translations/<lang-code>/` directories
- GitHub Actions workflow dey handle translation updates
- Source files dey for English for repository root

### Lesson Structure

Each lesson follow one consistent pattern:
1. Video thumbnail with link
2. Written lesson content (README.md)
3. Code samples for plenty frameworks
4. Learning objectives and wetin you need before you start
5. Extra learning resources wey get links

### Code Sample Naming

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lesson 1, MAF Python
- `14-sequential.ipynb` - Lesson 14, MAF advanced patterns
- `16-python-agent-framework.ipynb` - Lesson 16, production customer-support agent
- `17-local-agent-foundry-local.ipynb` - Lesson 17, local agent with Foundry Local + Qwen

### Special Directories

- `translated_images/` - Images wey don localize for translations
- `images/` - Original images for English content
- `.devcontainer/` - VS Code development container configuration
- `.github/` - GitHub Actions workflows and templates

### Dependencies

Main packages from `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework and course integrations
- `azure-ai-projects` - Microsoft Foundry projects and agent versions
- `azure-identity` - Azure authentication (AzureCliCredential)
- `azure-search-documents` - Azure AI Search integration
- `mcp[cli]` - Model Context Protocol support

Optional remote A2A clients dey use `agent-framework-a2a` and `a2a-sdk`, wey dem pin separately inside `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->