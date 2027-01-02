# Github MCP ਸਰਵਰ ਦੀ ਉਦਾਹਰਨ

## ਵੇਰਵਾ

ਇਹ Microsoft Reactor ਰਾਹੀਂ ਕਰਵਾਏ ਗਏ AI Agents Hackathon ਲਈ ਬਣਾਇਆ ਗਿਆ ਇੱਕ ਡੈਮੋ ਸੀ।

ਇਹ ਟੂਲ ਵਰਤੋਂਕਾਰ ਦੇ Github ਰਿਪੋਜ਼ ਦੇ ਆਧਾਰ ’ਤੇ ਹੈਕਾਥਾਨ ਪ੍ਰੋਜੈਕਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ।
ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਕੀਤਾ ਜਾਂਦਾ ਹੈ:

1. **Github Agent** - ਰਿਪੋਜ਼ ਅਤੇ ਉਨ੍ਹਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ Github MCP Server ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।
2. **Hackathon Agent** - Github Agent ਤੋਂ ਡਾਟਾ ਲੈਂਦਾ ਹੈ ਅਤੇ ਵਰਤੋਂਕਾਰ ਦੇ ਪ੍ਰੋਜੈਕਟਾਂ, ਵਰਤੀਆਂ ਗਈਆਂ ਭਾਸ਼ਾਵਾਂ ਅਤੇ AI Agents Hackathon ਦੇ ਪ੍ਰੋਜੈਕਟ ਟਰੈਕਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਰਚਨਾਤਮਕ ਹੈਕਾਥਾਨ ਪ੍ਰੋਜੈਕਟ ਵਿਚਾਰ ਪੇਸ਼ ਕਰਦਾ ਹੈ।
3. **Events Agent** - ਹੈਕਾਥਾਨ ਏਜੰਟ ਦੇ ਸੁਝਾਅ ਦੇ ਆਧਾਰ ’ਤੇ, ਇਵੈਂਟਸ ਏਜੰਟ AI Agent Hackathon ਲੜੀ ਵਿੱਚੋਂ ਸੰਬੰਧਿਤ ਇਵੈਂਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰੇਗਾ।
## ਕੋਡ ਚਲਾਉਣਾ 

### ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ

ਇਹ ਵਿਕਲਪਿਕ Chainlit UI, Chainlit ਦੇ ਬਿਲਟ-ਇਨ MCP ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। Chainlit
2.12.0 ਲਈ ਇਸ ਵੇਲੇ ਲੋੜ ਹੈ `mcp<2`, ਜਦਕਿ ਕੋਰਸ ਦੇ ਹੋਰ MCP ਨਮੂਨੇ ਵਰਤਦੇ ਹਨ
MCP SDK 2.3.0। ਇਸ ਡੈਮੋ ਨੂੰ ਆਪਣੇ ਵੱਖਰੇ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਿੱਚ ਰੱਖੋ:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਇਹ ਡੈਮੋ Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server ਅਤੇ Azure AI Search ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।

ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਨ੍ਹਾਂ ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ ਲਈ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਠੀਕ ਤਰ੍ਹਾਂ ਸੈੱਟ ਕੀਤੇ ਹੋਣ:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit ਸਰਵਰ ਚਲਾਉਣਾ

MCP ਸਰਵਰ ਨਾਲ ਜੁੜਨ ਲਈ, ਇਹ ਡੈਮੋ ਚੈਟ ਇੰਟਰਫੇਸ ਵਜੋਂ Chainlit ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। 

ਸਰਵਰ ਚਲਾਉਣ ਲਈ, ਆਪਣੇ ਟਰਮੀਨਲ ਵਿੱਚ ਇਹ ਕਮਾਂਡ ਵਰਤੋ:

```bash
chainlit run app.py -w
```

ਇਸ ਨਾਲ ਤੁਹਾਡਾ Chainlit ਸਰਵਰ ਇੱਥੇ ਸ਼ੁਰੂ ਹੋ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ `localhost:8000` ਅਤੇ ਨਾਲ ਹੀ ਤੁਹਾਡੇ Azure AI Search Index ਵਿੱਚ ਇਹ ਭਰਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ `event-descriptions.md` ਸਮੱਗਰੀ। 

## MCP ਸਰਵਰ ਨਾਲ ਜੁੜਨਾ

Github MCP Server ਨਾਲ ਜੁੜਨ ਲਈ, "Type your message here.." ਚੈਟ ਬਾਕਸ ਦੇ ਹੇਠਾਂ ਦਿੱਤੇ "plug" ਆਈਕਨ ਨੂੰ ਚੁਣੋ:

![MCP ਕਨੈਕਸ਼ਨ](../../../../../translated_images/pa/mcp-chainlit-1.7ed66d648e3cfb28.webp)

ਉੱਥੋਂ ਤੁਸੀਂ Github MCP Server ਨਾਲ ਜੁੜਨ ਵਾਲੀ ਕਮਾਂਡ ਜੋੜਨ ਲਈ "Connect an MCP" ’ਤੇ ਕਲਿੱਕ ਕਰ ਸਕਦੇ ਹੋ:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

" ਨੂੰ ਬਦਲੋ[YOUR PERSONAL ACCESS TOKEN]" ਨਾਲ ਆਪਣੇ ਅਸਲ Personal Access Token ਨੂੰ। 

ਜੁੜਨ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ ਇੱਕ (1) ਪਲੱਗ ਆਈਕਨ ਦੇ ਕੋਲ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ, ਜੋ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਕਿ ਇਹ ਜੁੜ ਗਿਆ ਹੈ। ਜੇ ਨਹੀਂ, ਤਾਂ chainlit ਸਰਵਰ ਨੂੰ ਇਸ ਨਾਲ ਮੁੜ ਚਾਲੂ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ `chainlit run app.py -w`.

## ਡੈਮੋ ਦੀ ਵਰਤੋਂ ਕਰਨਾ 

ਹੈਕਾਥਾਨ ਪ੍ਰੋਜੈਕਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਨ ਵਾਲਾ ਏਜੰਟ ਵਰਕਫ਼ਲੋ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਤੁਸੀਂ ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਸੁਨੇਹਾ ਲਿਖ ਸਕਦੇ ਹੋ: 

"Github ਵਰਤੋਂਕਾਰ koreyspace ਲਈ ਹੈਕਾਥਾਨ ਪ੍ਰੋਜੈਕਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰੋ"

Router Agent ਤੁਹਾਡੀ ਬੇਨਤੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੇਗਾ ਅਤੇ ਇਹ ਨਿਰਧਾਰਤ ਕਰੇਗਾ ਕਿ ਕਿਹੜੇ ਏਜੰਟਾਂ ਦਾ ਕਿਹੜਾ ਸੰਯੋਗ (GitHub, Hackathon ਅਤੇ Events) ਤੁਹਾਡੀ ਬੇਨਤੀ ਸੰਭਾਲਣ ਲਈ ਸਭ ਤੋਂ ਢੁੱਕਵਾਂ ਹੈ। ਏਜੰਟ ਮਿਲ ਕੇ GitHub ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣ, ਪ੍ਰੋਜੈਕਟ ਵਿਚਾਰਾਂ ਅਤੇ ਸੰਬੰਧਿਤ ਤਕਨੀਕੀ ਇਵੈਂਟਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਵਿਸਤ੍ਰਿਤ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦਿੰਦੇ ਹਨ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->