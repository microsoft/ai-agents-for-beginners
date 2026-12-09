# Github MCP ਸਰਵਰ ਦੀ ਉਦਾਹਰਨ

## ਵੇਰਵਾ

ਇਹ Microsoft Reactor ਵੱਲੋਂ ਆਯੋਜਿਤ AI Agents Hackathon ਲਈ ਬਣਾਇਆ ਗਿਆ ਇੱਕ ਡੈਮੋ ਸੀ।

ਇਹ ਟੂਲ ਵਰਤੋਂਕਾਰ ਦੇ Github ਰਿਪੋਜ਼ ਦੇ ਆਧਾਰ 'ਤੇ ਹੈਕਾਥਾਨ ਪ੍ਰੋਜੈਕਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਨ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।
ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਕੀਤਾ ਜਾਂਦਾ ਹੈ:

1. **Github Agent** - ਰਿਪੋਜ਼ ਅਤੇ ਉਨ੍ਹਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ Github MCP Server ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।
2. **Hackathon Agent** - Github Agent ਤੋਂ ਡਾਟਾ ਲੈਂਦਾ ਹੈ ਅਤੇ ਪ੍ਰੋਜੈਕਟਾਂ, ਵਰਤੋਂਕਾਰ ਵੱਲੋਂ ਵਰਤੀਆਂ ਗਈਆਂ ਭਾਸ਼ਾਵਾਂ ਅਤੇ AI Agents ਹੈਕਾਥਾਨ ਦੇ ਪ੍ਰੋਜੈਕਟ ਟਰੈਕਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਰਚਨਾਤਮਕ ਹੈਕਾਥਾਨ ਪ੍ਰੋਜੈਕਟ ਵਿਚਾਰ ਪੇਸ਼ ਕਰਦਾ ਹੈ।
3. **Events Agent** - ਹੈਕਾਥਾਨ ਏਜੰਟ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਦੇ ਆਧਾਰ 'ਤੇ, ਇਵੈਂਟਸ ਏਜੰਟ AI Agent Hackathon ਲੜੀ ਦੇ ਸੰਬੰਧਿਤ ਇਵੈਂਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰੇਗਾ।
## ਕੋਡ ਚਲਾਉਣਾ 

### ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ

ਇਹ ਵਿਕਲਪਿਕ Chainlit UI, Chainlit ਦੇ ਬਿਲਟ-ਇਨ MCP ਏਕੀਕਰਨ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। Chainlit
2.12.0 ਲਈ ਇਸ ਵੇਲੇ `mcp<2` ਲੋੜੀਂਦਾ ਹੈ, ਜਦਕਿ ਕੋਰਸ ਦੇ ਹੋਰ MCP ਨਮੂਨੇ
MCP SDK 2.3.0 ਵਰਤਦੇ ਹਨ। ਇਸ ਡੈਮੋ ਨੂੰ ਆਪਣੇ ਵੱਖਰੇ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਿੱਚ ਰੱਖੋ:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਇਹ ਡੈਮੋ Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server ਅਤੇ Azure AI Search ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।

ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਨ੍ਹਾਂ ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ ਲਈ ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕੀਤੇ ਹੋਣ:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chainlit ਸਰਵਰ ਚਲਾਉਣਾ

MCP ਸਰਵਰ ਨਾਲ ਜੁੜਨ ਲਈ, ਇਹ ਡੈਮੋ ਚੈਟ ਇੰਟਰਫੇਸ ਵਜੋਂ Chainlit ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। 

ਸਰਵਰ ਚਲਾਉਣ ਲਈ, ਆਪਣੇ ਟਰਮੀਨਲ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤੀ ਕਮਾਂਡ ਵਰਤੋ:

```bash
chainlit run app.py -w
```

ਇਸ ਨਾਲ ਤੁਹਾਡਾ Chainlit ਸਰਵਰ `localhost:8000` 'ਤੇ ਸ਼ੁਰੂ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਨਾਲ ਹੀ ਤੁਹਾਡੇ Azure AI Search Index ਵਿੱਚ `event-descriptions.md` ਸਮੱਗਰੀ ਭਰੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ। 

## MCP ਸਰਵਰ ਨਾਲ ਜੁੜਨਾ

Github MCP Server ਨਾਲ ਜੁੜਨ ਲਈ, "Type your message here.." ਚੈਟ ਬਾਕਸ ਦੇ ਹੇਠਾਂ ਦਿੱਤੇ "plug" ਆਈਕਨ ਨੂੰ ਚੁਣੋ:

![MCP ਨਾਲ ਜੁੜੋ](../../../../../translated_images/pa/mcp-chainlit-1.7ed66d648e3cfb28.webp)

ਉੱਥੋਂ ਤੁਸੀਂ Github MCP Server ਨਾਲ ਜੁੜਨ ਦੀ ਕਮਾਂਡ ਜੋੜਨ ਲਈ "Connect an MCP" 'ਤੇ ਕਲਿੱਕ ਕਰ ਸਕਦੇ ਹੋ:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

"[YOUR PERSONAL ACCESS TOKEN]" ਦੀ ਥਾਂ ਆਪਣਾ ਅਸਲ Personal Access Token ਦਿਓ। 

ਜੁੜਨ ਤੋਂ ਬਾਅਦ, ਪੁਸ਼ਟੀ ਲਈ plug ਆਈਕਨ ਦੇ ਨਾਲ (1) ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਇਹ ਜੁੜ ਗਿਆ ਹੈ। ਜੇ ਨਹੀਂ, ਤਾਂ `chainlit run app.py -w` ਨਾਲ chainlit ਸਰਵਰ ਮੁੜ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ।

## ਡੈਮੋ ਦੀ ਵਰਤੋਂ ਕਰਨਾ 

ਹੈਕਾਥਾਨ ਪ੍ਰੋਜੈਕਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਨ ਵਾਲਾ ਏਜੰਟ ਵਰਕਫ਼ਲੋ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਤੁਸੀਂ ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਸੁਨੇਹਾ ਲਿਖ ਸਕਦੇ ਹੋ: 

"Github ਵਰਤੋਂਕਾਰ koreyspace ਲਈ ਹੈਕਾਥਾਨ ਪ੍ਰੋਜੈਕਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰੋ"

Router Agent ਤੁਹਾਡੀ ਬੇਨਤੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੇਗਾ ਅਤੇ ਇਹ ਨਿਰਧਾਰਤ ਕਰੇਗਾ ਕਿ ਤੁਹਾਡੀ ਪੁੱਛਗਿੱਛ ਸੰਭਾਲਣ ਲਈ ਏਜੰਟਾਂ ਦਾ ਕਿਹੜਾ ਸੁਮੇਲ (GitHub, Hackathon ਅਤੇ Events) ਸਭ ਤੋਂ ਢੁੱਕਵਾਂ ਹੈ। GitHub ਰਿਪੋਜ਼ਟਰੀਆਂ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣ, ਪ੍ਰੋਜੈਕਟਾਂ ਦੇ ਵਿਚਾਰ ਤਿਆਰ ਕਰਨ ਅਤੇ ਸੰਬੰਧਿਤ ਤਕਨੀਕੀ ਇਵੈਂਟਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਵਿਆਪਕ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦੇਣ ਲਈ ਏਜੰਟ ਇਕੱਠੇ ਕੰਮ ਕਰਦੇ ਹਨ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->