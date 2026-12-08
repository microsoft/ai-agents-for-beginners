# AGENTS.md

## Wetin Dis Project Be About

Dis repository get "AI Agents for Beginners" - one complete educational course wey dey teach everything wey person need to build AI Agents. Di course get 18 lessons (number dem from 00-18) wey cover fundamentals, design patterns, frameworks, how to deploy for production, local/on-device agents, and AI agents security.

**Main Technologies:**
- Python 3.12+
- Jupyter Notebooks for interactive learning
- AI Frameworks: Microsoft Agent Framework (MAF)
- Cloud platform: Microsoft Foundry and Microsoft Foundry Agent Service

**Architecture:**
- Lesson-based structure (00-18 directories)
- Each lesson get: README documentation, code samples (Jupyter notebooks), and images
- Support plenty languages through automated translation system
- Python notebooks dey across di lessons, mainly dey use Microsoft Agent Framework for cloud examples, with exceptions for some provider-specific and local-runtime examples

## Setup Commands

### Wetin You Need Before You Start
- Python 3.12 or higher
- Azure subscription (for Microsoft Foundry)
- Azure CLI don install and authenticate (`az login`)

### First Setup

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

For **Microsoft Foundry** (You Must Get Am):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry project endpoint
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Model deployment name (e.g., gpt-5-mini)

For di **optional search integration for Lesson 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) service endpoint
- `AZURE_SEARCH_API_KEY` - Query key for an existing index. Di Lesson 05 Python notebook dey use in-memory data.

Authentication: Run `az login` before you run notebooks (e dey use `AzureCliCredential`).

## How to Work for Development

### How to Run Jupyter Notebooks

Each lesson get plenty Jupyter notebooks for different frameworks:

1. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Go to one lesson directory** (for example, `01-intro-to-ai-agents/code_samples/`)

3. **Open and run notebooks:**
   - `*-python-agent-framework.ipynb` - E dey use Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - E dey use Microsoft Agent Framework (.NET)

### How to Work with Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- E need Azure subscription
- E dey use `FoundryChatClient` for di project Responses API; `as_agent()` dey create agent wey dey run inside di process, e no be portal resource.
- E ready for production, with observability wey don already dey inside
- File pattern: `*-python-agent-framework.ipynb`

## How to Test

Dis na educational repository wey get example code, no be production code wey get automated tests. To check say your setup and changes dey okay:

### Manual Testing

1. **Test Python environment:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Test how notebook dey run:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Check environment variables:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### How to Run Individual Notebooks

Open notebooks for Jupyter and run di cells one by one in order. Each notebook fit stand on im own and e get:
- Import statements
- Configuration loading
- Example agent implementations
- Expected outputs for markdown cells

### Smoke-Test Agents Wey Don Deploy

For lessons wey deploy agent as Microsoft Foundry hosted agent (01, 04, 05, 16), di repo get smoke-test catalogs inside `tests/` wey di `.github/workflows/smoke-test.yml` workflow dey run through di [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) action. Dis na quick check after deployment (agent fit respond and follow basic prompt expectations?), wey add to di evaluation pipeline for Lessons 10 and 16. See [tests/README.md](./tests/README.md) for how catalog, lesson, and agent match. Lesson 17 dey run locally with Foundry Local and e no get hosted endpoint, so you check am by running im notebook directly.

## Code Style

### Python Conventions

- **Python Version**: 3.12+
- **Code Style**: Follow normal Python PEP 8 conventions
- **Notebooks**: Use clear markdown cells to explain ideas
- **Imports**: Group am by standard library, third-party, and local imports

### Jupyter Notebook Conventions

- Put clear markdown cells before code cells
- Add output examples inside notebooks for reference
- Use clear variable names wey match lesson ideas
- Keep notebook execution order straight (cell 1 → 2 → 3...)

### How to Arrange Files

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## How to Build and Deploy

### How to Build Documentation

Dis repository dey use Markdown for documentation:
- README.md files inside each lesson folder
- Main README.md for repository root
- Automated translation system through GitHub Actions

### CI/CD Pipeline

E dey inside `.github/workflows/`:

1. **co-op-translator.yml** - Automatic translation to more than 50 languages
2. **welcome-issue.yml** - E dey welcome people wey open new issues
3. **welcome-pr.yml** - E dey welcome people wey contribute new pull requests

### Deployment

Dis na educational repository - e no get deployment process. Users go:
1. Fork or clone di repository
2. Run notebooks for their computer or inside GitHub Codespaces
3. Learn by changing and testing examples

## Guidelines for Pull Request

### Before You Submit

1. **Test your changes:**
   - Run all notebooks wey your changes affect
   - Check say all cells run without errors
   - Check say di outputs make sense

2. **Update documentation:**
   - Update README.md if you add new ideas
   - Add comments inside notebooks for code wey hard to understand
   - Make sure markdown cells explain wetin dem dey do

3. **Changes to files:**
   - No commit `.env` files (use `.env.example`)
   - No commit `venv/` or `__pycache__/` directories
   - Keep notebook outputs when dem dey show important ideas
   - Remove temporary files and backup notebooks (`*-backup.ipynb`)

### PR Title Format

Use titles wey explain wetin di change be:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Checks Wey Dem Need

- Make sure notebooks run without errors
- README files suppose clear and correct
- Follow code patterns wey don already dey for di repository
- Make sure things dey consistent with other lessons

## Extra Notes

### Common Things Wey Fit Cause Problem

1. **Python version no match:**
   - Make sure say na Python 3.12+ you dey use
   - Some packages fit no work with older versions
   - Use `python3 -m venv` to specify Python version directly

2. **Environment variables:**
   - Always create `.env` from `.env.example`
   - No commit `.env` file (e dey inside `.gitignore`)
   - Sign in with `az login` to authenticate with Entra ID without key

3. **Package conflicts:**
   - Use fresh virtual environment
   - Install from `requirements.txt` instead of installing packages one by one
   - Some notebooks fit need extra packages wey dem mention for their markdown cells

4. **Azure services:**
   - Azure AI services need active subscription
   - Some features dey work only for certain regions
   - Make sure your Azure OpenAI model deployment support Responses API

### Learning Path

Di order we recommend to follow for lessons:
1. **00-course-setup** - Start here to set up your environment
2. **01-intro-to-ai-agents** - Understand di basics of AI agents
3. **02-explore-agentic-frameworks** - Learn about different frameworks
4. **03-agentic-design-patterns** - Main design patterns
5. Continue with lessons wey get numbers, in order

### How to Choose Framework

Choose framework and runtime based on wetin you wan do:
- **Most cloud Python examples**: Microsoft Agent Framework (MAF) with `FoundryChatClient`; `as_agent()` dey create agent wey dey run inside di process.
- **Exceptions**: Some samples dey call Azure OpenAI directly, and Lesson 17 dey use Foundry Local. Check lesson README to see wetin you need before you start.
- **Server-side prompt agents** need you to call agent-version creation directly. Hosting framework code na separate deployment step; see Lessons 02 and 16.

### How to Get Help

- Join di [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Read lesson README files to get advice for specific lessons
- Check di main [README.md](./README.md) to understand di course
- Check [Course Setup](./00-course-setup/README.md) for detailed setup instructions

### How to Contribute

Dis na open educational project. We welcome contributions:
- Make code examples better
- Correct typos or mistakes
- Add comments wey go make things clear
- Suggest new lesson topics
- Translate am to more languages

See [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) to find out wetin people need now.

## Information About Dis Project

### Support for Plenty Languages

Dis repository dey use automated translation system:
- E support more than 50 languages
- Translations dey inside `/translations/<lang-code>/` directories
- GitHub Actions workflow dey handle translation updates
- Source files dey for English for repository root

### How Lessons Be Arranged

Each lesson dey follow di same pattern:
1. Video thumbnail with link
2. Written lesson content (README.md)
3. Code samples for different frameworks
4. Learning objectives and wetin you need before you start
5. Extra learning resources wey get links

### How to Name Code Samples

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lesson 1, MAF Python
- `14-sequential.ipynb` - Lesson 14, advanced MAF patterns
- `16-python-agent-framework.ipynb` - Lesson 16, production customer-support agent
- `17-local-agent-foundry-local.ipynb` - Lesson 17, local agent with Foundry Local + Qwen

### Special Directories

- `translated_images/` - Images wey translations dey use
- `images/` - Original images for English content
- `.devcontainer/` - VS Code development container configuration
- `.github/` - GitHub Actions workflows and templates

### Dependencies

Main packages from `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework and integrations for di course
- `azure-ai-projects` - Microsoft Foundry projects and agent versions
- `azure-identity` - Azure authentication (AzureCliCredential)
- `azure-search-documents` - Azure AI Search integration
- `mcp[cli]` - Model Context Protocol support

Optional remote A2A clients dey use `agent-framework-a2a` and `a2a-sdk`, and dem pin am separately inside `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->