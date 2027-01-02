# AGENTS.md

## ਪ੍ਰੋਜੈਕਟ ਦਾ ਜਾਇਜ਼ਾ

ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ “AI Agents for Beginners” ਸ਼ਾਮਲ ਹੈ—AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਲੋੜੀਂਦੀ ਹਰ ਚੀਜ਼ ਸਿਖਾਉਣ ਵਾਲਾ ਇੱਕ ਵਿਆਪਕ ਸਿੱਖਿਆਤਮਕ ਕੋਰਸ। ਇਸ ਕੋਰਸ ਵਿੱਚ 18 ਪਾਠ ਹਨ (ਜਿਨ੍ਹਾਂ ਦੇ ਨੰਬਰ 00-18 ਹਨ) ਜੋ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤਾਂ, ਡਿਜ਼ਾਈਨ ਪੈਟਰਨਾਂ, ਫਰੇਮਵਰਕਾਂ, ਉਤਪਾਦਨ ਵਿੱਚ ਤੈਨਾਤੀ, ਸਥਾਨਕ/ਡਿਵਾਈਸ ਉੱਤੇ ਚੱਲਣ ਵਾਲੇ ਏਜੰਟਾਂ ਅਤੇ AI ਏਜੰਟਾਂ ਦੀ ਸੁਰੱਖਿਆ ਨੂੰ ਕਵਰ ਕਰਦੇ ਹਨ।

**ਮੁੱਖ ਤਕਨਾਲੋਜੀਆਂ:**
- Python 3.12+
- ਇੰਟਰਐਕਟਿਵ ਸਿੱਖਣ ਲਈ Jupyter Notebooks
- AI ਫਰੇਮਵਰਕ: Microsoft Agent Framework (MAF)
- ਕਲਾਉਡ ਪਲੇਟਫਾਰਮ: Microsoft Foundry ਅਤੇ Microsoft Foundry Agent Service

**ਆਰਕੀਟੈਕਚਰ:**
- ਪਾਠ-ਅਧਾਰਿਤ ਬਣਤਰ (00-18 ਡਾਇਰੈਕਟਰੀਆਂ)
- ਹਰ ਪਾਠ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹਨ: README ਦਸਤਾਵੇਜ਼, ਕੋਡ ਨਮੂਨੇ (Jupyter ਨੋਟਬੁੱਕਾਂ)ਅਤੇ ਚਿੱਤਰ
- ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਪ੍ਰਣਾਲੀ ਰਾਹੀਂ ਬਹੁ-ਭਾਸ਼ਾਈ ਸਹਾਇਤਾ
- ਪਾਠਾਂ ਵਿੱਚ Python ਨੋਟਬੁੱਕਾਂ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਕਲਾਉਡ ਉਦਾਹਰਨਾਂ ਲਈ ਮੁੱਖ ਤੌਰ 'ਤੇ Microsoft Agent Framework ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਜਦਕਿ ਕੁਝ ਅਪਵਾਦਾਂ ਵਿੱਚ ਖ਼ਾਸ ਪ੍ਰੋਵਾਈਡਰ ਅਤੇ ਸਥਾਨਕ ਰਨਟਾਈਮ ਵਰਤੇ ਜਾਂਦੇ ਹਨ

## ਸੈੱਟਅੱਪ ਕਮਾਂਡਾਂ

### ਪੂਰਵ-ਲੋੜਾਂ
- Python 3.12 ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ
- Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ (Microsoft Foundry ਲਈ)
- Azure CLI ਸਥਾਪਤ ਹੋਵੇ ਅਤੇ ਪ੍ਰਮਾਣਿਤ ਕੀਤਾ ਹੋਵੇ (`az login`)

### ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ

1. **ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰੋ ਜਾਂ ਫੋਰਕ ਬਣਾਓ:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ ਬਣਾਓ ਅਤੇ ਸਰਗਰਮ ਕਰੋ:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **ਨਿਰਭਰਤਾਵਾਂ ਸਥਾਪਤ ਕਰੋ:**
   ```bash
   pip install -r requirements.txt
   ```

4. **ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ ਸੈੱਟ ਅੱਪ ਕਰੋ:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### ਲੋੜੀਂਦੇ ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ

ਲਈ **Microsoft Foundry** (ਲੋੜੀਂਦੇ):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਐਂਡਪੌਇੰਟ
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - ਮਾਡਲ ਡਿਪਲਾਇਮੈਂਟ ਦਾ ਨਾਮ (ਜਿਵੇਂ, gpt-5-mini)

ਲਈ **ਪਾਠ 16 ਵਿੱਚ ਵਿਕਲਪਿਕ ਖੋਜ ਇੰਟੀਗ੍ਰੇਸ਼ਨ**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) ਸੇਵਾ ਐਂਡਪੌਇੰਟ
- `AZURE_SEARCH_API_KEY` - ਮੌਜੂਦਾ ਇੰਡੈਕਸ ਲਈ ਕਿਊਰੀ ਕੁੰਜੀ। ਪਾਠ 05 ਦੀ Python ਨੋਟਬੁੱਕ ਇਨ-ਮੈਮਰੀ ਡਾਟਾ ਵਰਤਦੀ ਹੈ।

ਪ੍ਰਮਾਣੀਕਰਨ: ਚਲਾਓ `az login` ਨੋਟਬੁੱਕਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ (ਵਰਤਦਾ ਹੈ `AzureCliCredential`).

## ਵਿਕਾਸ ਵਰਕਫ਼ਲੋ

### Jupyter ਨੋਟਬੁੱਕਾਂ ਚਲਾਉਣਾ

ਹਰ ਪਾਠ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਫਰੇਮਵਰਕਾਂ ਲਈ ਕਈ Jupyter ਨੋਟਬੁੱਕਾਂ ਹਨ:

1. **Jupyter ਸ਼ੁਰੂ ਕਰੋ:**
   ```bash
   jupyter notebook
   ```

2. **ਪਾਠ ਦੀ ਡਾਇਰੈਕਟਰੀ 'ਤੇ ਜਾਓ** (ਜਿਵੇਂ, `01-intro-to-ai-agents/code_samples/`)

3. **ਨੋਟਬੁੱਕਾਂ ਖੋਲ੍ਹੋ ਅਤੇ ਚਲਾਓ:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਨਾਲ (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਨਾਲ (.NET)

### Microsoft Agent Framework ਨਾਲ ਕੰਮ ਕਰਨਾ

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਲੋੜੀਂਦੀ ਹੈ
- ਵਰਤਦਾ ਹੈ `FoundryChatClient` ਪ੍ਰੋਜੈਕਟ Responses API ਲਈ `as_agent()` ਇਨ-ਪ੍ਰੋਸੈਸ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ, ਪੋਰਟਲ ਸਰੋਤ ਨਹੀਂ।
- ਬਿਲਟ-ਇਨ ਨਿਗਰਾਨੀ ਨਾਲ ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ
- ਫ਼ਾਈਲ ਪੈਟਰਨ: `*-python-agent-framework.ipynb`

## ਟੈਸਟਿੰਗ ਹਦਾਇਤਾਂ

ਇਹ ਉਤਪਾਦਨ ਕੋਡ ਦੀ ਬਜਾਏ ਉਦਾਹਰਨ ਕੋਡ ਵਾਲੀ ਇੱਕ ਸਿੱਖਿਆਤਮਕ ਰਿਪੋਜ਼ਟਰੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਸਵੈਚਾਲਿਤ ਟੈਸਟ ਨਹੀਂ ਹਨ। ਆਪਣੇ ਸੈੱਟਅੱਪ ਅਤੇ ਤਬਦੀਲੀਆਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ:

### ਹੱਥੀਂ ਟੈਸਟਿੰਗ

1. **Python ਇਨਵਾਇਰਨਮੈਂਟ ਦੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **ਨੋਟਬੁੱਕ ਚਲਾਉਣ ਦੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### ਵੱਖ-ਵੱਖ ਨੋਟਬੁੱਕਾਂ ਚਲਾਉਣਾ

Jupyter ਵਿੱਚ ਨੋਟਬੁੱਕਾਂ ਖੋਲ੍ਹੋ ਅਤੇ ਸੈੱਲਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਚਲਾਓ। ਹਰ ਨੋਟਬੁੱਕ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰੀ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹਨ:
- ਇੰਪੋਰਟ ਸਟੇਟਮੈਂਟਾਂ
- ਕੌਂਫਿਗਰੇਸ਼ਨ ਲੋਡ ਕਰਨਾ
- ਏਜੰਟ ਲਾਗੂ ਕਰਨ ਦੀਆਂ ਉਦਾਹਰਨਾਂ
- ਮਾਰਕਡਾਊਨ ਸੈੱਲਾਂ ਵਿੱਚ ਉਮੀਦ ਕੀਤੇ ਨਤੀਜੇ

### ਤੈਨਾਤ ਕੀਤੇ ਏਜੰਟਾਂ ਦੀ ਸਮੋਕ-ਟੈਸਟਿੰਗ

ਉਹਨਾਂ ਪਾਠਾਂ ਲਈ ਜਿੱਥੇ ਏਜੰਟ ਨੂੰ Microsoft Foundry 'ਤੇ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਜੋਂ ਤੈਨਾਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ (01, 04, 05, 16), ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸਮੋਕ-ਟੈਸਟ ਕੈਟਾਲੌਗ ਸ਼ਾਮਲ ਹਨ, ਜੋ ਇੱਥੇ ਹਨ `tests/` ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ `.github/workflows/smoke-test.yml` ਵਰਕਫ਼ਲੋ ਰਾਹੀਂ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ਕਾਰਵਾਈ। ਇਹ ਤੈਨਾਤੀ ਤੋਂ ਬਾਅਦ ਦੀ ਇੱਕ ਹਲਕੀ ਜਾਂਚ ਹੈ (ਕੀ ਏਜੰਟ ਤੱਕ ਪਹੁੰਚਿਆ ਜਾ ਸਕਦਾ ਹੈ ਅਤੇ ਕੀ ਉਹ ਮੁੱਢਲੀਆਂ ਪ੍ਰੌਂਪਟ ਉਮੀਦਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ?), ਜੋ ਪਾਠ 10 ਅਤੇ 16 ਦੀ ਮੁਲਾਂਕਣ ਪਾਈਪਲਾਈਨ ਦੇ ਨਾਲ-ਨਾਲ ਕੰਮ ਕਰਦੀ ਹੈ। ਵੇਖੋ [ਟੈਸਟਾਂ ਦੀ/README.md](./tests/README.md) ਕੈਟਾਲੌਗ ਤੋਂ ਪਾਠ ਅਤੇ ਫਿਰ ਏਜੰਟ ਤੱਕ ਦੀ ਮੈਪਿੰਗ ਲਈ। ਪਾਠ 17 Foundry Local ਨਾਲ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚੱਲਦਾ ਹੈ ਅਤੇ ਇਸਦਾ ਕੋਈ ਹੋਸਟ ਕੀਤਾ ਐਂਡਪੌਇੰਟ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਇਸਦੀ ਜਾਂਚ ਸਿੱਧੀ ਨੋਟਬੁੱਕ ਚਲਾ ਕੇ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

## ਕੋਡ ਸ਼ੈਲੀ

### Python ਸੰਬੰਧੀ ਰੀਤਾਂ

- **Python ਵਰਜਨ**: 3.12+
- **ਕੋਡ ਸ਼ੈਲੀ**: Python ਦੀਆਂ ਮਿਆਰੀ PEP 8 ਰੀਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
- **ਨੋਟਬੁੱਕਾਂ**: ਧਾਰਨਾਵਾਂ ਸਮਝਾਉਣ ਲਈ ਸਪਸ਼ਟ ਮਾਰਕਡਾਊਨ ਸੈੱਲ ਵਰਤੋ
- **ਇੰਪੋਰਟ**: ਸਟੈਂਡਰਡ ਲਾਇਬ੍ਰੇਰੀ, ਤੀਜੀ-ਧਿਰ ਅਤੇ ਸਥਾਨਕ ਇੰਪੋਰਟਾਂ ਨੂੰ ਸਮੂਹਾਂ ਵਿੱਚ ਰੱਖੋ

### Jupyter ਨੋਟਬੁੱਕ ਰੀਤਾਂ

- ਕੋਡ ਸੈੱਲਾਂ ਤੋਂ ਪਹਿਲਾਂ ਵੇਰਵੇ ਵਾਲੇ ਮਾਰਕਡਾਊਨ ਸੈੱਲ ਸ਼ਾਮਲ ਕਰੋ
- ਹਵਾਲੇ ਲਈ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਆਉਟਪੁੱਟ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ
- ਪਾਠ ਦੀਆਂ ਧਾਰਨਾਵਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਸਪਸ਼ਟ ਵੇਰੀਏਬਲ ਨਾਮ ਵਰਤੋ
- ਨੋਟਬੁੱਕ ਚਲਾਉਣ ਦਾ ਕ੍ਰਮ ਲੜੀਵਾਰ ਰੱਖੋ (ਸੈੱਲ 1 → 2 → 3...)

### ਫ਼ਾਈਲਾਂ ਦੀ ਵਿਵਸਥਾ

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## ਬਿਲਡ ਅਤੇ ਤੈਨਾਤੀ

### ਦਸਤਾਵੇਜ਼ ਬਣਾਉਣਾ

ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਦਸਤਾਵੇਜ਼ਾਂ ਲਈ Markdown ਵਰਤਦੀ ਹੈ:
- ਹਰ ਪਾਠ ਫੋਲਡਰ ਵਿੱਚ README.md ਫ਼ਾਈਲਾਂ
- ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਵਿੱਚ ਮੁੱਖ README.md
- GitHub Actions ਰਾਹੀਂ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਪ੍ਰਣਾਲੀ

### CI/CD ਪਾਈਪਲਾਈਨ

ਇੱਥੇ ਸਥਿਤ `.github/workflows/`:

1. **co-op-translator.yml** - 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ
2. **welcome-issue.yml** - ਨਵੇਂ ਇਸ਼ੂ ਬਣਾਉਣ ਵਾਲਿਆਂ ਦਾ ਸਵਾਗਤ ਕਰਦਾ ਹੈ
3. **welcome-pr.yml** - ਨਵੇਂ ਪੁੱਲ ਰਿਕਵੈਸਟ ਯੋਗਦਾਨਕਰਤਿਆਂ ਦਾ ਸਵਾਗਤ ਕਰਦਾ ਹੈ

### ਤੈਨਾਤੀ

ਇਹ ਇੱਕ ਸਿੱਖਿਆਤਮਕ ਰਿਪੋਜ਼ਟਰੀ ਹੈ—ਇਸਦੀ ਕੋਈ ਤੈਨਾਤੀ ਪ੍ਰਕਿਰਿਆ ਨਹੀਂ। ਵਰਤੋਂਕਾਰ:
1. ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਫੋਰਕ ਬਣਾਓ ਜਾਂ ਕਲੋਨ ਕਰੋ
2. ਨੋਟਬੁੱਕਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਜਾਂ GitHub Codespaces ਵਿੱਚ ਚਲਾਓ
3. ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਕਰਕੇ ਅਤੇ ਪ੍ਰਯੋਗ ਕਰਕੇ ਸਿੱਖੋ

## ਪੁੱਲ ਰਿਕਵੈਸਟ ਲਈ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### ਜਮ੍ਹਾਂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

1. **ਆਪਣੀਆਂ ਤਬਦੀਲੀਆਂ ਦੀ ਜਾਂਚ ਕਰੋ:**
   - ਪ੍ਰਭਾਵਿਤ ਨੋਟਬੁੱਕਾਂ ਪੂਰੀਆਂ ਚਲਾਓ
   - ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਾਰੇ ਸੈੱਲ ਬਿਨਾਂ ਗਲਤੀ ਦੇ ਚੱਲਦੇ ਹਨ
   - ਜਾਂਚੋ ਕਿ ਆਉਟਪੁੱਟ ਢੁੱਕਵੇਂ ਹਨ

2. **ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਤਬਦੀਲੀਆਂ:**
   - ਨਵੇਂ ਸੰਕਲਪ ਜੋੜਨ 'ਤੇ README.md ਅੱਪਡੇਟ ਕਰੋ
   - ਜਟਿਲ ਕੋਡ ਲਈ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਟਿੱਪਣੀਆਂ ਜੋੜੋ
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮਾਰਕਡਾਊਨ ਸੈੱਲ ਮਕਸਦ ਸਮਝਾਉਂਦੇ ਹਨ

3. **ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਤਬਦੀਲੀਆਂ:**
   - ਕਮਿਟ ਕਰਨ ਤੋਂ ਬਚੋ `.env` ਫ਼ਾਈਲਾਂ (ਵਰਤੋ `.env.example`)
   - ਕਮਿਟ ਨਾ ਕਰੋ `venv/` ਜਾਂ `__pycache__/` ਡਾਇਰੈਕਟਰੀਆਂ
   - ਜਦੋਂ ਨੋਟਬੁੱਕ ਆਉਟਪੁੱਟ ਧਾਰਨਾਵਾਂ ਦਰਸਾਉਂਦੇ ਹੋਣ ਤਾਂ ਉਹਨਾਂ ਨੂੰ ਰੱਖੋ
   - ਅਸਥਾਈ ਫ਼ਾਈਲਾਂ ਅਤੇ ਬੈਕਅੱਪ ਨੋਟਬੁੱਕਾਂ ਹਟਾਓ (`*-backup.ipynb`)

### PR ਸਿਰਲੇਖ ਦਾ ਫ਼ਾਰਮੈਟ

ਵੇਰਵੇ ਵਾਲੇ ਸਿਰਲੇਖ ਵਰਤੋ:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### ਲਾਜ਼ਮੀ ਜਾਂਚਾਂ

- ਨੋਟਬੁੱਕਾਂ ਬਿਨਾਂ ਗਲਤੀਆਂ ਦੇ ਚੱਲਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ
- README ਫ਼ਾਈਲਾਂ ਸਪਸ਼ਟ ਅਤੇ ਸਹੀ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ
- ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦਾ ਕੋਡ ਪੈਟਰਨਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
- ਹੋਰ ਪਾਠਾਂ ਨਾਲ ਇਕਸਾਰਤਾ ਬਣਾਈ ਰੱਖੋ

## ਵਾਧੂ ਨੋਟ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

1. **Python ਵਰਜਨ ਦਾ ਨਾ ਮਿਲਣਾ:**
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ Python 3.12+ ਵਰਤਿਆ ਜਾ ਰਿਹਾ ਹੈ
   - ਕੁਝ ਪੈਕੇਜ ਪੁਰਾਣੇ ਵਰਜਨਾਂ ਨਾਲ ਕੰਮ ਨਹੀਂ ਕਰ ਸਕਦੇ
   - ਵਰਤੋ `python3 -m venv` Python ਵਰਜਨ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ

2. **ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ:**
   - ਹਮੇਸ਼ਾ ਬਣਾਓ `.env` ਇਸ ਤੋਂ `.env.example`
   - ਕਮਿਟ ਨਾ ਕਰੋ `.env` ਫ਼ਾਈਲ (ਇਹ ਇੱਥੇ ਹੈ `.gitignore`)
   - ਇਸ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ `az login` ਕੀ-ਰਹਿਤ Entra ID ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ

3. **ਪੈਕੇਜਾਂ ਦੇ ਟਕਰਾਅ:**
   - ਨਵਾਂ ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ ਵਰਤੋ
   - ਇਸ ਤੋਂ ਸਥਾਪਤ ਕਰੋ `requirements.txt` ਵੱਖ-ਵੱਖ ਪੈਕੇਜਾਂ ਦੀ ਬਜਾਏ
   - ਕੁਝ ਨੋਟਬੁੱਕਾਂ ਲਈ ਉਹਨਾਂ ਦੇ ਮਾਰਕਡਾਊਨ ਸੈੱਲਾਂ ਵਿੱਚ ਦੱਸੇ ਵਾਧੂ ਪੈਕੇਜਾਂ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ

4. **Azure ਸੇਵਾਵਾਂ:**
   - Azure AI ਸੇਵਾਵਾਂ ਲਈ ਸਰਗਰਮ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਲੋੜੀਂਦੀ ਹੈ
   - ਕੁਝ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਖੇਤਰ-ਵਿਸ਼ੇਸ਼ ਹਨ
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੀ Azure OpenAI ਮਾਡਲ ਤੈਨਾਤੀ Responses API ਨੂੰ ਸਮਰਥਨ ਦਿੰਦੀ ਹੈ

### ਸਿੱਖਣ ਦਾ ਮਾਰਗ

ਪਾਠਾਂ ਰਾਹੀਂ ਸਿਫ਼ਾਰਸ਼ੀ ਤਰੱਕੀ:
1. **00-course-setup** - ਇਨਵਾਇਰਨਮੈਂਟ ਸੈੱਟਅੱਪ ਲਈ ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ
2. **01-intro-to-ai-agents** - AI ਏਜੰਟਾਂ ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤ ਸਮਝੋ
3. **02-explore-agentic-frameworks** - ਵੱਖ-ਵੱਖ ਫਰੇਮਵਰਕਾਂ ਬਾਰੇ ਸਿੱਖੋ
4. **03-agentic-design-patterns** - ਮੁੱਖ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ
5. ਨੰਬਰ ਵਾਲੇ ਪਾਠ ਕ੍ਰਮਵਾਰ ਜਾਰੀ ਰੱਖੋ

### ਫਰੇਮਵਰਕ ਦੀ ਚੋਣ

ਆਪਣੇ ਟੀਚਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਫਰੇਮਵਰਕ ਅਤੇ ਰਨਟਾਈਮ ਚੁਣੋ:
- **ਜ਼ਿਆਦਾਤਰ ਕਲਾਉਡ Python ਉਦਾਹਰਨਾਂ**: Microsoft Agent Framework (MAF) ਨਾਲ `FoundryChatClient`; `as_agent()` ਇਨ-ਪ੍ਰੋਸੈਸ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ।
- **ਅਪਵਾਦ**: ਕੁਝ ਨਮੂਨੇ Azure OpenAI ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਦੇ ਹਨ ਅਤੇ ਪਾਠ 17 Foundry Local ਵਰਤਦਾ ਹੈ। ਪੂਰਵ-ਲੋੜਾਂ ਲਈ ਪਾਠ ਦੀ README ਵੇਖੋ।
- **ਸਰਵਰ-ਸਾਈਡ ਪ੍ਰੌਂਪਟ ਏਜੰਟ** ਲਈ ਏਜੰਟ-ਵਰਜਨ ਬਣਾਉਣ ਵਾਲੀ ਸਪਸ਼ਟ ਕਾਲ ਲੋੜੀਂਦੀ ਹੈ। ਫਰੇਮਵਰਕ ਕੋਡ ਨੂੰ ਹੋਸਟ ਕਰਨਾ ਇੱਕ ਵੱਖਰਾ ਤੈਨਾਤੀ ਪੜਾਅ ਹੈ; ਪਾਠ 02 ਅਤੇ 16 ਵੇਖੋ।

### ਮਦਦ ਲਵੋ

- ਸ਼ਾਮਲ ਹੋਵੋ [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- ਖ਼ਾਸ ਹਦਾਇਤਾਂ ਲਈ ਪਾਠਾਂ ਦੀਆਂ README ਫ਼ਾਈਲਾਂ ਵੇਖੋ
- ਮੁੱਖ [README.md](./README.md) ਕੋਰਸ ਦੀ ਜਾਣਕਾਰੀ ਲਈ
- ਵੇਖੋ [Course Setup](./00-course-setup/README.md) ਵਿਸਥਾਰਪੂਰਵਕ ਸੈੱਟਅੱਪ ਹਦਾਇਤਾਂ ਲਈ

### ਯੋਗਦਾਨ ਦੇਣਾ

ਇਹ ਇੱਕ ਖੁੱਲ੍ਹਾ ਸਿੱਖਿਆਤਮਕ ਪ੍ਰੋਜੈਕਟ ਹੈ। ਯੋਗਦਾਨਾਂ ਦਾ ਸਵਾਗਤ ਹੈ:
- ਕੋਡ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸੁਧਾਰੋ
- ਟਾਈਪ ਦੀਆਂ ਗਲਤੀਆਂ ਜਾਂ ਖਾਮੀਆਂ ਠੀਕ ਕਰੋ
- ਸਪਸ਼ਟੀਕਰਨ ਵਾਲੀਆਂ ਟਿੱਪਣੀਆਂ ਜੋੜੋ
- ਨਵੇਂ ਪਾਠ ਵਿਸ਼ਿਆਂ ਦੇ ਸੁਝਾਅ ਦਿਓ
- ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰੋ

ਵੇਖੋ [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) ਮੌਜੂਦਾ ਲੋੜਾਂ ਲਈ।

## ਪ੍ਰੋਜੈਕਟ-ਵਿਸ਼ੇਸ਼ ਸੰਦਰਭ

### ਬਹੁ-ਭਾਸ਼ਾਈ ਸਹਾਇਤਾ

ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਇੱਕ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਪ੍ਰਣਾਲੀ ਵਰਤਦੀ ਹੈ:
- 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ ਲਈ ਸਹਾਇਤਾ
- ਅਨੁਵਾਦ ਇਨ੍ਹਾਂ `/translations/<lang-code>/` ਡਾਇਰੈਕਟਰੀਆਂ ਵਿੱਚ ਹਨ
- GitHub Actions ਵਰਕਫ਼ਲੋ ਅਨੁਵਾਦ ਅੱਪਡੇਟ ਸੰਭਾਲਦਾ ਹੈ
- ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਵਿੱਚ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਹਨ

### ਪਾਠ ਦੀ ਬਣਤਰ

ਹਰ ਪਾਠ ਇੱਕ ਇਕਸਾਰ ਪੈਟਰਨ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ:
1. ਲਿੰਕ ਵਾਲਾ ਵੀਡੀਓ ਥੰਬਨੇਲ
2. ਲਿਖਤੀ ਪਾਠ ਸਮੱਗਰੀ (README.md)
3. ਕਈ ਫਰੇਮਵਰਕਾਂ ਵਿੱਚ ਕੋਡ ਦੇ ਨਮੂਨੇ
4. ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼ ਅਤੇ ਪੂਰਵ-ਲੋੜਾਂ
5. ਲਿੰਕ ਕੀਤੇ ਵਾਧੂ ਸਿੱਖਣ ਸਰੋਤ

### ਕੋਡ ਨਮੂਨਿਆਂ ਦੇ ਨਾਮਕਰਨ

ਫ਼ਾਰਮੈਟ: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - ਪਾਠ 1, MAF Python
- `14-sequential.ipynb` - ਪਾਠ 14, MAF ਦੇ ਉੱਨਤ ਪੈਟਰਨ
- `16-python-agent-framework.ipynb` - ਪਾਠ 16, ਉਤਪਾਦਨ ਲਈ ਗਾਹਕ-ਸਹਾਇਤਾ ਏਜੰਟ
- `17-local-agent-foundry-local.ipynb` - ਪਾਠ 17, Foundry Local + Qwen ਨਾਲ ਸਥਾਨਕ ਏਜੰਟ

### ਖ਼ਾਸ ਡਾਇਰੈਕਟਰੀਆਂ

- `translated_images/` - ਅਨੁਵਾਦਾਂ ਲਈ ਸਥਾਨਕੀਕ੍ਰਿਤ ਚਿੱਤਰ
- `images/` - ਅੰਗਰੇਜ਼ੀ ਸਮੱਗਰੀ ਲਈ ਮੂਲ ਚਿੱਤਰ
- `.devcontainer/` - VS Code ਵਿਕਾਸ ਕੰਟੇਨਰ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ
- `.github/` - GitHub Actions ਵਰਕਫ਼ਲੋ ਅਤੇ ਟੈਂਪਲੇਟ

### ਨਿਰਭਰਤਾਵਾਂ

ਮੁੱਖ ਪੈਕੇਜ ਇੱਥੋਂ `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ਅਤੇ ਕੋਰਸ ਇੰਟੀਗ੍ਰੇਸ਼ਨ
- `azure-ai-projects` - Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਏਜੰਟ ਵਰਜਨ
- `azure-identity` - Azure ਪ੍ਰਮਾਣੀਕਰਨ (AzureCliCredential)
- `azure-search-documents` - Azure AI Search ਇੰਟੀਗ੍ਰੇਸ਼ਨ
- `mcp[cli]` - Model Context Protocol ਲਈ ਸਹਾਇਤਾ

ਵਿਕਲਪਿਕ ਰਿਮੋਟ A2A ਕਲਾਇੰਟ ਵਰਤਦੇ ਹਨ `agent-framework-a2a` ਅਤੇ `a2a-sdk`, ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਪਿੰਨ ਕੀਤੇ ਹੋਏ ਹਨ `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->