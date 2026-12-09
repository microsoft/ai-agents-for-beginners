# AGENTS.md

## ਪ੍ਰੋਜੈਕਟ ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ "AI Agents for Beginners" ਹੈ - AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਲੋੜੀਂਦੀ ਹਰ ਚੀਜ਼ ਸਿਖਾਉਣ ਵਾਲਾ ਇੱਕ ਵਿਆਪਕ ਵਿਦਿਅਕ ਕੋਰਸ। ਇਸ ਕੋਰਸ ਵਿੱਚ 18 ਪਾਠ ਹਨ (00-18 ਨੰਬਰ ਦਿੱਤੇ ਗਏ ਹਨ) ਜੋ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤਾਂ, ਡਿਜ਼ਾਈਨ ਪੈਟਰਨਾਂ, ਫਰੇਮਵਰਕਾਂ, ਪ੍ਰੋਡਕਸ਼ਨ ਡਿਪਲਾਇਮੈਂਟ, ਲੋਕਲ/ਡਿਵਾਈਸ ਉੱਤੇ ਚੱਲਣ ਵਾਲੇ ਏਜੰਟਾਂ ਅਤੇ AI ਏਜੰਟਾਂ ਦੀ ਸੁਰੱਖਿਆ ਨੂੰ ਕਵਰ ਕਰਦੇ ਹਨ।

**ਮੁੱਖ ਤਕਨਾਲੋਜੀਆਂ:**
- Python 3.12+
- ਇੰਟਰਐਕਟਿਵ ਸਿੱਖਣ ਲਈ Jupyter Notebooks
- AI ਫਰੇਮਵਰਕ: Microsoft Agent Framework (MAF)
- ਕਲਾਊਡ ਪਲੇਟਫਾਰਮ: Microsoft Foundry ਅਤੇ Microsoft Foundry Agent Service

**ਆਰਕੀਟੈਕਚਰ:**
- ਪਾਠ-ਅਧਾਰਿਤ ਬਣਤਰ (00-18 ਡਾਇਰੈਕਟਰੀਆਂ)
- ਹਰ ਪਾਠ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ: README ਦਸਤਾਵੇਜ਼, ਕੋਡ ਨਮੂਨੇ (Jupyter ਨੋਟਬੁੱਕਾਂ), ਅਤੇ ਤਸਵੀਰਾਂ
- ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਪ੍ਰਣਾਲੀ ਰਾਹੀਂ ਬਹੁ-ਭਾਸ਼ਾਈ ਸਹਾਇਤਾ
- ਪਾਠਾਂ ਵਿੱਚ Python ਨੋਟਬੁੱਕਾਂ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਕਲਾਊਡ ਉਦਾਹਰਨਾਂ ਲਈ ਮੁੱਖ ਤੌਰ 'ਤੇ Microsoft Agent Framework ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਪਰ ਕੁਝ ਪ੍ਰਦਾਤਾ-ਵਿਸ਼ੇਸ਼ ਅਤੇ ਲੋਕਲ-ਰਨਟਾਈਮ ਅਪਵਾਦ ਹਨ

## ਸੈੱਟਅੱਪ ਕਮਾਂਡਾਂ

### ਪੂਰਵ-ਲੋੜਾਂ
- Python 3.12 ਜਾਂ ਇਸ ਤੋਂ ਉੱਚਾ ਵਰਜਨ
- Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ (Microsoft Foundry ਲਈ)
- Azure CLI ਇੰਸਟਾਲ ਕੀਤਾ ਅਤੇ ਪ੍ਰਮਾਣਿਤ ਹੋਵੇ (`az login`)

### ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ

1. **ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਕਲੋਨ ਜਾਂ ਫੋਰਕ ਕਰੋ:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਓ ਅਤੇ ਸਰਗਰਮ ਕਰੋ:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ:**
   ```bash
   pip install -r requirements.txt
   ```

4. **ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰੋ:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਇਸ ਲਈ: **Microsoft Foundry** (ਲਾਜ਼ਮੀ):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਦਾ ਐਂਡਪੋਇੰਟ
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - ਮਾਡਲ ਡਿਪਲਾਇਮੈਂਟ ਦਾ ਨਾਮ (ਉਦਾਹਰਨ ਲਈ, gpt-5-mini)

ਇਸ ਲਈ: **ਪਾਠ 16 ਵਿੱਚ ਵਿਕਲਪਿਕ ਖੋਜ ਏਕੀਕਰਨ**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) ਸੇਵਾ ਦਾ ਐਂਡਪੋਇੰਟ
- `AZURE_SEARCH_API_KEY` - ਮੌਜੂਦਾ ਇੰਡੈਕਸ ਲਈ ਕਵੇਰੀ ਕੁੰਜੀ। ਪਾਠ 05 ਦੀ Python ਨੋਟਬੁੱਕ ਇਨ-ਮੈਮੋਰੀ ਡਾਟਾ ਵਰਤਦੀ ਹੈ।

ਪ੍ਰਮਾਣਿਕਤਾ: ਚਲਾਓ `az login` ਨੋਟਬੁੱਕਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ (ਇਹ ਵਰਤਦਾ ਹੈ: `AzureCliCredential`).

## ਡਿਵੈਲਪਮੈਂਟ ਵਰਕਫਲੋ

### Jupyter ਨੋਟਬੁੱਕਾਂ ਚਲਾਉਣਾ

ਹਰ ਪਾਠ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਫਰੇਮਵਰਕਾਂ ਲਈ ਕਈ Jupyter ਨੋਟਬੁੱਕਾਂ ਹਨ:

1. **Jupyter ਸ਼ੁਰੂ ਕਰੋ:**
   ```bash
   jupyter notebook
   ```

2. **ਕਿਸੇ ਪਾਠ ਦੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ** (ਉਦਾਹਰਨ ਲਈ, `01-intro-to-ai-agents/code_samples/`)

3. **ਨੋਟਬੁੱਕਾਂ ਖੋਲ੍ਹੋ ਅਤੇ ਚਲਾਓ:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ (.NET)

### Microsoft Agent Framework ਨਾਲ ਕੰਮ ਕਰਨਾ

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਲੋੜ ਹੈ
- ਵਰਤਦਾ ਹੈ: `FoundryChatClient` ਪ੍ਰੋਜੈਕਟ ਦੀ Responses API ਲਈ; `as_agent()` ਇੱਕ ਇਨ-ਪ੍ਰੋਸੈਸ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ, ਪੋਰਟਲ ਸਰੋਤ ਨਹੀਂ।
- ਬਿਲਟ-ਇਨ ਆਬਜ਼ਰਵੇਬਿਲਟੀ ਨਾਲ ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਤਿਆਰ
- ਫਾਈਲ ਪੈਟਰਨ: `*-python-agent-framework.ipynb`

## ਟੈਸਟਿੰਗ ਹਦਾਇਤਾਂ

ਇਹ ਸਵੈਚਾਲਿਤ ਟੈਸਟਾਂ ਵਾਲੇ ਪ੍ਰੋਡਕਸ਼ਨ ਕੋਡ ਦੀ ਬਜਾਏ ਉਦਾਹਰਨ ਕੋਡ ਵਾਲੀ ਇੱਕ ਵਿਦਿਅਕ ਰਿਪੋਜ਼ਟਰੀ ਹੈ। ਆਪਣੇ ਸੈੱਟਅੱਪ ਅਤੇ ਤਬਦੀਲੀਆਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ:

### ਮੈਨੂਅਲ ਟੈਸਟਿੰਗ

1. **Python ਵਾਤਾਵਰਣ ਦੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **ਨੋਟਬੁੱਕ ਚਲਾਉਣ ਦੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### ਵਿਅਕਤੀਗਤ ਨੋਟਬੁੱਕਾਂ ਚਲਾਉਣਾ

Jupyter ਵਿੱਚ ਨੋਟਬੁੱਕਾਂ ਖੋਲ੍ਹੋ ਅਤੇ ਸੈੱਲਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਚਲਾਓ। ਹਰ ਨੋਟਬੁੱਕ ਸਵੈ-ਸੰਪੂਰਨ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ:
- ਇੰਪੋਰਟ ਸਟੇਟਮੈਂਟਾਂ
- ਕੌਂਫਿਗਰੇਸ਼ਨ ਲੋਡ ਕਰਨਾ
- ਏਜੰਟਾਂ ਦੇ ਉਦਾਹਰਨ ਲਾਗੂਕਰਨ
- ਮਾਰਕਡਾਊਨ ਸੈੱਲਾਂ ਵਿੱਚ ਉਮੀਦ ਕੀਤੇ ਆਉਟਪੁੱਟ

### ਡਿਪਲੌਇ ਕੀਤੇ ਏਜੰਟਾਂ ਦੀ ਸਮੋਕ ਟੈਸਟਿੰਗ

ਉਨ੍ਹਾਂ ਪਾਠਾਂ ਲਈ ਜਿੱਥੇ ਕਿਸੇ ਏਜੰਟ ਨੂੰ Microsoft Foundry ਹੋਸਟਡ ਏਜੰਟ ਵਜੋਂ ਡਿਪਲੌਇ ਕੀਤਾ ਗਿਆ ਹੈ (01, 04, 05, 16), ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਇਸ ਦੇ ਹੇਠਾਂ ਸਮੋਕ-ਟੈਸਟ ਕੈਟਾਲਾਗ ਦਿੱਤੇ ਗਏ ਹਨ: `tests/` ਜਿਨ੍ਹਾਂ ਨੂੰ ਇਸ ਵਰਕਫਲੋ ਦੁਆਰਾ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ: `.github/workflows/smoke-test.yml` ਇਸ ਐਕਸ਼ਨ ਰਾਹੀਂ: [AI ਸਮੋਕ ਟੈਸਟ](https://github.com/marketplace/actions/ai-smoke-test) । ਇਹ ਡਿਪਲਾਇਮੈਂਟ ਤੋਂ ਬਾਅਦ ਦੀ ਇੱਕ ਹਲਕੀ ਜਾਂਚ ਹਨ (ਕੀ ਏਜੰਟ ਤੱਕ ਪਹੁੰਚ ਸੰਭਵ ਹੈ ਅਤੇ ਕੀ ਉਹ ਪ੍ਰੌਮਪਟ ਦੀਆਂ ਬੁਨਿਆਦੀ ਉਮੀਦਾਂ ਪੂਰੀਆਂ ਕਰਦਾ ਹੈ?), ਜੋ ਪਾਠ 10 ਅਤੇ 16 ਦੀ ਮੁਲਾਂਕਣ ਪਾਈਪਲਾਈਨ ਦੇ ਪੂਰਕ ਹਨ। ਵੇਖੋ: [tests/README.md](./tests/README.md) ਕੈਟਾਲਾਗ ਤੋਂ ਪਾਠ ਅਤੇ ਏਜੰਟ ਤੱਕ ਦੀ ਮੈਪਿੰਗ ਲਈ। ਪਾਠ 17 Foundry Local ਨਾਲ ਲੋਕਲ ਚੱਲਦਾ ਹੈ ਅਤੇ ਇਸਦਾ ਕੋਈ ਹੋਸਟਡ ਐਂਡਪੋਇੰਟ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਇਸਦੀ ਪੁਸ਼ਟੀ ਨੋਟਬੁੱਕ ਨੂੰ ਸਿੱਧਾ ਚਲਾ ਕੇ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

## ਕੋਡ ਸ਼ੈਲੀ

### Python ਨਿਯਮ

- **Python ਵਰਜਨ**: 3.12+
- **ਕੋਡ ਸ਼ੈਲੀ**: ਮਿਆਰੀ Python PEP 8 ਨਿਯਮਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
- **ਨੋਟਬੁੱਕਾਂ**: ਸੰਕਲਪਾਂ ਨੂੰ ਸਮਝਾਉਣ ਲਈ ਸਪਸ਼ਟ ਮਾਰਕਡਾਊਨ ਸੈੱਲ ਵਰਤੋ
- **ਇੰਪੋਰਟ**: ਸਟੈਂਡਰਡ ਲਾਇਬ੍ਰੇਰੀ, ਤੀਜੀ-ਧਿਰ ਅਤੇ ਲੋਕਲ ਇੰਪੋਰਟ ਨੂੰ ਸਮੂਹਾਂ ਵਿੱਚ ਰੱਖੋ

### Jupyter ਨੋਟਬੁੱਕ ਨਿਯਮ

- ਕੋਡ ਸੈੱਲਾਂ ਤੋਂ ਪਹਿਲਾਂ ਵਰਣਨਾਤਮਕ ਮਾਰਕਡਾਊਨ ਸੈੱਲ ਸ਼ਾਮਲ ਕਰੋ
- ਹਵਾਲੇ ਲਈ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਆਉਟਪੁੱਟ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ
- ਪਾਠ ਦੇ ਸੰਕਲਪਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸਪਸ਼ਟ ਵੇਰੀਏਬਲ ਨਾਮ ਵਰਤੋ
- ਨੋਟਬੁੱਕ ਚਲਾਉਣ ਦਾ ਕ੍ਰਮ ਸਿੱਧਾ ਰੱਖੋ (ਸੈੱਲ 1 → 2 → 3...)

### ਫਾਈਲ ਸੰਗਠਨ

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## ਬਿਲਡ ਅਤੇ ਡਿਪਲਾਇਮੈਂਟ

### ਦਸਤਾਵੇਜ਼ ਬਣਾਉਣਾ

ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਦਸਤਾਵੇਜ਼ਾਂ ਲਈ Markdown ਵਰਤਦੀ ਹੈ:
- ਹਰ ਪਾਠ ਦੇ ਫੋਲਡਰ ਵਿੱਚ README.md ਫਾਈਲਾਂ
- ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਵਿੱਚ ਮੁੱਖ README.md
- GitHub Actions ਰਾਹੀਂ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਪ੍ਰਣਾਲੀ

### CI/CD ਪਾਈਪਲਾਈਨ

ਇੱਥੇ ਸਥਿਤ ਹੈ: `.github/workflows/`:

1. **co-op-translator.yml** - 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ
2. **welcome-issue.yml** - ਨਵਾਂ issue ਬਣਾਉਣ ਵਾਲਿਆਂ ਦਾ ਸਵਾਗਤ ਕਰਦਾ ਹੈ
3. **welcome-pr.yml** - ਨਵੇਂ pull request ਯੋਗਦਾਨਕਾਰਾਂ ਦਾ ਸਵਾਗਤ ਕਰਦਾ ਹੈ

### ਡਿਪਲਾਇਮੈਂਟ

ਇਹ ਇੱਕ ਵਿਦਿਅਕ ਰਿਪੋਜ਼ਟਰੀ ਹੈ - ਕੋਈ ਡਿਪਲਾਇਮੈਂਟ ਪ੍ਰਕਿਰਿਆ ਨਹੀਂ ਹੈ। ਵਰਤੋਂਕਾਰ:
1. ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਫੋਰਕ ਜਾਂ ਕਲੋਨ ਕਰਦੇ ਹਨ
2. ਨੋਟਬੁੱਕਾਂ ਲੋਕਲ ਜਾਂ GitHub Codespaces ਵਿੱਚ ਚਲਾਉਂਦੇ ਹਨ
3. ਉਦਾਹਰਨਾਂ ਨੂੰ ਬਦਲ ਕੇ ਅਤੇ ਉਨ੍ਹਾਂ ਨਾਲ ਪ੍ਰਯੋਗ ਕਰਕੇ ਸਿੱਖਦੇ ਹਨ

## Pull Request ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### ਸਬਮਿਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

1. **ਆਪਣੀਆਂ ਤਬਦੀਲੀਆਂ ਦੀ ਜਾਂਚ ਕਰੋ:**
   - ਪ੍ਰਭਾਵਿਤ ਨੋਟਬੁੱਕਾਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਚਲਾਓ
   - ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਾਰੇ ਸੈੱਲ ਬਿਨਾਂ ਗਲਤੀਆਂ ਦੇ ਚੱਲਦੇ ਹਨ
   - ਜਾਂਚ ਕਰੋ ਕਿ ਆਉਟਪੁੱਟ ਢੁਕਵੇਂ ਹਨ

2. **ਦਸਤਾਵੇਜ਼ ਅੱਪਡੇਟ:**
   - ਨਵੇਂ ਸੰਕਲਪ ਸ਼ਾਮਲ ਕਰਨ ਵੇਲੇ README.md ਅੱਪਡੇਟ ਕਰੋ
   - ਗੁੰਝਲਦਾਰ ਕੋਡ ਲਈ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਟਿੱਪਣੀਆਂ ਸ਼ਾਮਲ ਕਰੋ
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮਾਰਕਡਾਊਨ ਸੈੱਲ ਮਕਸਦ ਸਮਝਾਉਂਦੇ ਹਨ

3. **ਫਾਈਲ ਤਬਦੀਲੀਆਂ:**
   - ਕਮਿਟ ਕਰਨ ਤੋਂ ਬਚੋ: `.env` ਫਾਈਲਾਂ (ਵਰਤੋ: `.env.example`)
   - ਕਮਿਟ ਨਾ ਕਰੋ: `venv/` ਜਾਂ `__pycache__/` ਡਾਇਰੈਕਟਰੀਆਂ
   - ਜਦੋਂ ਨੋਟਬੁੱਕ ਆਉਟਪੁੱਟ ਸੰਕਲਪਾਂ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹੋਣ ਤਾਂ ਉਨ੍ਹਾਂ ਨੂੰ ਰੱਖੋ
   - ਅਸਥਾਈ ਫਾਈਲਾਂ ਅਤੇ ਬੈਕਅੱਪ ਨੋਟਬੁੱਕਾਂ ਹਟਾਓ (`*-backup.ipynb`)

### PR ਸਿਰਲੇਖ ਦਾ ਫਾਰਮੈਟ

ਵਰਣਨਾਤਮਕ ਸਿਰਲੇਖ ਵਰਤੋ:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### ਲੋੜੀਂਦੀਆਂ ਜਾਂਚਾਂ

- ਨੋਟਬੁੱਕਾਂ ਬਿਨਾਂ ਗਲਤੀਆਂ ਦੇ ਚੱਲਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ
- README ਫਾਈਲਾਂ ਸਪਸ਼ਟ ਅਤੇ ਸਹੀ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ
- ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦਾ ਕੋਡ ਪੈਟਰਨਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
- ਹੋਰ ਪਾਠਾਂ ਨਾਲ ਇਕਸਾਰਤਾ ਬਣਾਈ ਰੱਖੋ

## ਵਾਧੂ ਨੋਟਸ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

1. **Python ਵਰਜਨ ਦਾ ਮੇਲ ਨਾ ਖਾਣਾ:**
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ Python 3.12+ ਵਰਤਿਆ ਗਿਆ ਹੈ
   - ਕੁਝ ਪੈਕੇਜ ਪੁਰਾਣੇ ਵਰਜਨਾਂ ਨਾਲ ਕੰਮ ਨਹੀਂ ਕਰ ਸਕਦੇ
   - ਵਰਤੋ: `python3 -m venv` Python ਵਰਜਨ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ

2. **ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ:**
   - ਹਮੇਸ਼ਾ ਬਣਾਓ: `.env` ਇਸ ਤੋਂ: `.env.example`
   - ਕਮਿਟ ਨਾ ਕਰੋ: `.env` ਫਾਈਲ (ਇਹ ਇਸ ਵਿੱਚ ਹੈ: `.gitignore`)
   - ਇਸ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ: `az login` ਕੁੰਜੀ-ਰਹਿਤ Entra ID ਪ੍ਰਮਾਣਿਕਤਾ ਲਈ

3. **ਪੈਕੇਜ ਟਕਰਾਅ:**
   - ਨਵਾਂ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਰਤੋ
   - ਇਸ ਤੋਂ ਇੰਸਟਾਲ ਕਰੋ: `requirements.txt` ਵੱਖਰੇ ਪੈਕੇਜਾਂ ਦੀ ਬਜਾਏ
   - ਕੁਝ ਨੋਟਬੁੱਕਾਂ ਨੂੰ ਉਨ੍ਹਾਂ ਦੇ ਮਾਰਕਡਾਊਨ ਸੈੱਲਾਂ ਵਿੱਚ ਦੱਸੇ ਵਾਧੂ ਪੈਕੇਜਾਂ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ

4. **Azure ਸੇਵਾਵਾਂ:**
   - Azure AI ਸੇਵਾਵਾਂ ਲਈ ਸਰਗਰਮ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਲੋੜ ਹੈ
   - ਕੁਝ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਖੇਤਰ-ਵਿਸ਼ੇਸ਼ ਹਨ
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡਾ Azure OpenAI ਮਾਡਲ ਡਿਪਲਾਇਮੈਂਟ Responses API ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ

### ਸਿੱਖਣ ਦਾ ਮਾਰਗ

ਪਾਠਾਂ ਵਿੱਚੋਂ ਲੰਘਣ ਦਾ ਸਿਫਾਰਸ਼ੀ ਕ੍ਰਮ:
1. **00-course-setup** - ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ ਲਈ ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ
2. **01-intro-to-ai-agents** - AI ਏਜੰਟਾਂ ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤ ਸਮਝੋ
3. **02-explore-agentic-frameworks** - ਵੱਖ-ਵੱਖ ਫਰੇਮਵਰਕਾਂ ਬਾਰੇ ਸਿੱਖੋ
4. **03-agentic-design-patterns** - ਮੁੱਖ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ
5. ਨੰਬਰ ਵਾਲੇ ਪਾਠਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਜਾਰੀ ਰੱਖੋ

### ਫਰੇਮਵਰਕ ਦੀ ਚੋਣ

ਆਪਣੇ ਟੀਚਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਫਰੇਮਵਰਕ ਅਤੇ ਰਨਟਾਈਮ ਚੁਣੋ:
- **ਜ਼ਿਆਦਾਤਰ ਕਲਾਊਡ Python ਉਦਾਹਰਨਾਂ**: Microsoft Agent Framework (MAF) ਇਸ ਨਾਲ: `FoundryChatClient`; `as_agent()` ਇੱਕ ਇਨ-ਪ੍ਰੋਸੈਸ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ।
- **ਅਪਵਾਦ**: ਕੁਝ ਨਮੂਨੇ Azure OpenAI ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਦੇ ਹਨ, ਅਤੇ ਪਾਠ 17 Foundry Local ਵਰਤਦਾ ਹੈ। ਪੂਰਵ-ਲੋੜਾਂ ਲਈ ਪਾਠ ਦੀ README ਵੇਖੋ।
- **ਸਰਵਰ-ਸਾਈਡ ਪ੍ਰੌਮਪਟ ਏਜੰਟਾਂ ਲਈ** ਏਜੰਟ ਵਰਜਨ ਬਣਾਉਣ ਦੀ ਸਪਸ਼ਟ ਕਾਲ ਦੀ ਲੋੜ ਹੈ। ਫਰੇਮਵਰਕ ਕੋਡ ਹੋਸਟ ਕਰਨਾ ਇੱਕ ਵੱਖਰਾ ਡਿਪਲਾਇਮੈਂਟ ਕਦਮ ਹੈ; ਪਾਠ 02 ਅਤੇ 16 ਵੇਖੋ।

### ਮਦਦ ਪ੍ਰਾਪਤ ਕਰਨਾ

- ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੋ: [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- ਖਾਸ ਮਾਰਗਦਰਸ਼ਨ ਲਈ ਪਾਠਾਂ ਦੀਆਂ README ਫਾਈਲਾਂ ਵੇਖੋ
- ਮੁੱਖ ਫਾਈਲ ਵੇਖੋ: [README.md](./README.md) ਕੋਰਸ ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ ਲਈ
- ਵੇਖੋ: [ਕੋਰਸ ਸੈੱਟਅੱਪ](./00-course-setup/README.md) ਵਿਸਤ੍ਰਿਤ ਸੈੱਟਅੱਪ ਹਦਾਇਤਾਂ ਲਈ

### ਯੋਗਦਾਨ

ਇਹ ਇੱਕ ਖੁੱਲ੍ਹਾ ਵਿਦਿਅਕ ਪ੍ਰੋਜੈਕਟ ਹੈ। ਯੋਗਦਾਨਾਂ ਦਾ ਸਵਾਗਤ ਹੈ:
- ਕੋਡ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਸੁਧਾਰ ਕਰੋ
- ਟਾਈਪੋ ਜਾਂ ਗਲਤੀਆਂ ਠੀਕ ਕਰੋ
- ਸਪਸ਼ਟ ਕਰਨ ਵਾਲੀਆਂ ਟਿੱਪਣੀਆਂ ਸ਼ਾਮਲ ਕਰੋ
- ਪਾਠਾਂ ਲਈ ਨਵੇਂ ਵਿਸ਼ੇ ਸੁਝਾਓ
- ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰੋ

ਵੇਖੋ: [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) ਮੌਜੂਦਾ ਲੋੜਾਂ ਲਈ।

## ਪ੍ਰੋਜੈਕਟ-ਵਿਸ਼ੇਸ਼ ਸੰਦਰਭ

### ਬਹੁ-ਭਾਸ਼ਾਈ ਸਹਾਇਤਾ

ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਇੱਕ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਪ੍ਰਣਾਲੀ ਵਰਤਦੀ ਹੈ:
- 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ ਦਾ ਸਮਰਥਨ
- ਅਨੁਵਾਦ ਇਨ੍ਹਾਂ ਵਿੱਚ ਹਨ: `/translations/<lang-code>/` ਡਾਇਰੈਕਟਰੀਆਂ
- GitHub Actions ਵਰਕਫਲੋ ਅਨੁਵਾਦ ਅੱਪਡੇਟ ਸੰਭਾਲਦਾ ਹੈ
- ਸਰੋਤ ਫਾਈਲਾਂ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਵਿੱਚ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਹਨ

### ਪਾਠ ਦੀ ਬਣਤਰ

ਹਰ ਪਾਠ ਇੱਕ ਇਕਸਾਰ ਪੈਟਰਨ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ:
1. ਲਿੰਕ ਨਾਲ ਵੀਡੀਓ ਥੰਬਨੇਲ
2. ਲਿਖਤੀ ਪਾਠ ਸਮੱਗਰੀ (README.md)
3. ਕਈ ਫਰੇਮਵਰਕਾਂ ਵਿੱਚ ਕੋਡ ਨਮੂਨੇ
4. ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼ ਅਤੇ ਪੂਰਵ-ਲੋੜਾਂ
5. ਵਾਧੂ ਸਿੱਖਣ ਸਰੋਤਾਂ ਦੇ ਲਿੰਕ

### ਕੋਡ ਨਮੂਨਿਆਂ ਦੇ ਨਾਮਕਰਨ

ਫਾਰਮੈਟ: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - ਪਾਠ 1, MAF Python
- `14-sequential.ipynb` - ਪਾਠ 14, MAF ਉੱਨਤ ਪੈਟਰਨ
- `16-python-agent-framework.ipynb` - ਪਾਠ 16, ਪ੍ਰੋਡਕਸ਼ਨ ਗਾਹਕ-ਸਹਾਇਤਾ ਏਜੰਟ
- `17-local-agent-foundry-local.ipynb` - ਪਾਠ 17, Foundry Local + Qwen ਨਾਲ ਲੋਕਲ ਏਜੰਟ

### ਵਿਸ਼ੇਸ਼ ਡਾਇਰੈਕਟਰੀਆਂ

- `translated_images/` - ਅਨੁਵਾਦਾਂ ਲਈ ਸਥਾਨਕ ਬਣਾਈਆਂ ਤਸਵੀਰਾਂ
- `images/` - ਅੰਗਰੇਜ਼ੀ ਸਮੱਗਰੀ ਲਈ ਅਸਲ ਤਸਵੀਰਾਂ
- `.devcontainer/` - VS Code ਡਿਵੈਲਪਮੈਂਟ ਕੰਟੇਨਰ ਕੌਂਫਿਗਰੇਸ਼ਨ
- `.github/` - GitHub Actions ਵਰਕਫਲੋ ਅਤੇ ਟੈਂਪਲੇਟ

### ਨਿਰਭਰਤਾਵਾਂ

ਇਸ ਤੋਂ ਮੁੱਖ ਪੈਕੇਜ: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ਅਤੇ ਕੋਰਸ ਏਕੀਕਰਨ
- `azure-ai-projects` - Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਏਜੰਟ ਵਰਜਨ
- `azure-identity` - Azure ਪ੍ਰਮਾਣਿਕਤਾ (AzureCliCredential)
- `azure-search-documents` - Azure AI Search ਏਕੀਕਰਨ
- `mcp[cli]` - Model Context Protocol ਸਮਰਥਨ

ਵਿਕਲਪਿਕ ਰਿਮੋਟ A2A ਕਲਾਇੰਟ ਇਹ ਵਰਤਦੇ ਹਨ: `agent-framework-a2a` ਅਤੇ `a2a-sdk`, ਜਿਨ੍ਹਾਂ ਦੇ ਵਰਜਨ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਇੱਥੇ ਪਿੰਨ ਕੀਤੇ ਗਏ ਹਨ: `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->