# 🌍 Microsoft Agent Framework ਨਾਲ AI ਯਾਤਰਾ ਏਜੰਟ (.NET)

## 📋 ਦ੍ਰਿਸ਼ ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਉਦਾਹਰਨ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ .NET ਲਈ Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੱਕ ਬੁੱਧੀਮਾਨ ਯਾਤਰਾ-ਯੋਜਨਾ ਏਜੰਟ ਕਿਵੇਂ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ। ਇਹ ਏਜੰਟ ਦੁਨੀਆ ਭਰ ਦੀਆਂ ਬੇਤਰਤੀਬ ਮੰਜ਼ਿਲਾਂ ਲਈ ਵਿਅਕਤੀਗਤ ਇੱਕ-ਦਿਨੀ ਯਾਤਰਾ-ਸੂਚੀਆਂ ਆਪਣੇ ਆਪ ਤਿਆਰ ਕਰ ਸਕਦਾ ਹੈ।

### ਮੁੱਖ ਸਮਰੱਥਾਵਾਂ:

- 🎲 **ਬੇਤਰਤੀਬ ਮੰਜ਼ਿਲ ਦੀ ਚੋਣ**: ਛੁੱਟੀਆਂ ਲਈ ਥਾਵਾਂ ਚੁਣਨ ਵਾਸਤੇ ਇੱਕ ਕਸਟਮ ਟੂਲ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ
- 🗺️ **ਬੁੱਧੀਮਾਨ ਯਾਤਰਾ-ਯੋਜਨਾ**: ਹਰ ਦਿਨ ਲਈ ਵਿਸਤ੍ਰਿਤ ਯਾਤਰਾ-ਸੂਚੀਆਂ ਤਿਆਰ ਕਰਦਾ ਹੈ
- 🔄 **ਰੀਅਲ-ਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ**: ਤੁਰੰਤ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ, ਦੋਵੇਂ ਤਰ੍ਹਾਂ ਦੇ ਜਵਾਬਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ
- 🛠️ **ਕਸਟਮ ਟੂਲ ਏਕੀਕਰਨ**: ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਵਧਾਉਣ ਦਾ ਤਰੀਕਾ ਦਿਖਾਉਂਦਾ ਹੈ

## 🔧 ਤਕਨੀਕੀ ਆਰਕੀਟੈਕਚਰ

### ਮੁੱਖ ਤਕਨਾਲੋਜੀਆਂ

- **Microsoft Agent Framework**: AI ਏਜੰਟ ਵਿਕਾਸ ਲਈ .NET ਦਾ ਨਵੀਨਤਮ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ
- **Microsoft Foundry (Responses API)**: ਮਾਡਲ ਇਨਫਰੈਂਸ ਲਈ Microsoft Foundry Responses API ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ
- **Azure Identity**: ਇਸ ਰਾਹੀਂ ਸੁਰੱਖਿਅਤ ਸਾਈਨ-ਇਨ `AzureCliCredential` (`az login`)
- **ਸੁਰੱਖਿਅਤ ਸੰਰਚਨਾ**: ਵਾਤਾਵਰਣ-ਆਧਾਰਿਤ ਐਂਡਪੌਇੰਟ ਪ੍ਰਬੰਧਨ

### ਮੁੱਖ ਭਾਗ

1. **AIAgent**: ਮੁੱਖ ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਟਰ, ਜੋ ਗੱਲਬਾਤ ਦੇ ਪ੍ਰਵਾਹ ਨੂੰ ਸੰਭਾਲਦਾ ਹੈ
2. **ਕਸਟਮ ਟੂਲ**: `GetRandomDestination()` ਏਜੰਟ ਲਈ ਉਪਲਬਧ function
3. **Responses ਕਲਾਇੰਟ**: Microsoft Foundry Responses-ਆਧਾਰਿਤ ਗੱਲਬਾਤ ਇੰਟਰਫੇਸ
4. **ਸਟ੍ਰੀਮਿੰਗ ਸਮਰਥਨ**: ਰੀਅਲ-ਟਾਈਮ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ

### ਏਕੀਕਰਨ ਦਾ ਪੈਟਰਨ

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 ਸ਼ੁਰੂਆਤ ਕਰੋ

ਇਸ ਨਮੂਨੇ ਦੇ ਏਜੰਟ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚੱਲਦੇ ਹਨ। ਮਾਡਲ ਇਨਫਰੈਂਸ ਲਈ ਇਹ ਪ੍ਰੋਜੈਕਟ Responses API ਨੂੰ ਕਾਲ ਕਰਦੇ ਹਨ; ਇਹ Foundry ਵਿੱਚ ਰਜਿਸਟਰ ਕੀਤੇ ਏਜੰਟ ਸੰਸਕਰਣ ਨਹੀਂ ਹਨ। ਪਿੰਨ ਕੀਤੇ SDK ਪੈਕੇਜ ਕੁਝ Responses ਅਤੇ tool ਕਿਸਮਾਂ ਨੂੰ ਪ੍ਰਯੋਗਾਤਮਕ ਦਰਸਾਉਂਦੇ ਹਨ; ਉਦਾਹਰਨਾਂ ਇਨ੍ਹਾਂ ਡਾਇਗਨੌਸਟਿਕਸ ਲਈ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ opt in ਕਰਦੀਆਂ ਹਨ।

### ਪੂਰਵ-ਲੋੜਾਂ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ਜਾਂ ਇਸ ਤੋਂ ਉੱਚਾ ਸੰਸਕਰਣ
- ਇੱਕ [Azure ਗਾਹਕੀ](https://azure.microsoft.com/free/) ਜਿਸ ਵਿੱਚ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਅਤੇ Responses-ਸਮਰੱਥ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਹੋਵੇ
- ਇਹ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ਇਸ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ `az login`

### ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### ਨਮੂਨਾ ਕੋਡ

ਕੋਡ ਦੀ ਉਦਾਹਰਨ ਚਲਾਉਣ ਲਈ,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

ਜਾਂ dotnet CLI ਦੀ ਵਰਤੋਂ ਕਰਕੇ:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

ਵੇਖੋ [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) ਪੂਰੇ ਕੋਡ ਲਈ।

## 🎓 ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

1. **ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ**: Microsoft Agent Framework .NET ਵਿੱਚ AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਇੱਕ ਸਾਫ਼-ਸੁਥਰਾ, ਕਿਸਮ-ਸੁਰੱਖਿਅਤ ਤਰੀਕਾ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ
2. **ਟੂਲ ਏਕੀਕਰਨ**: ਇਸ ਨਾਲ ਸਜਾਏ ਗਏ ਫੰਕਸ਼ਨ `[Description]` ਐਟਰੀਬਿਊਟ ਏਜੰਟ ਲਈ ਉਪਲਬਧ ਟੂਲ ਬਣ ਜਾਂਦੇ ਹਨ
3. **ਸੰਰਚਨਾ ਪ੍ਰਬੰਧਨ**: ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਅਤੇ ਸੁਰੱਖਿਅਤ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਪ੍ਰਬੰਧਨ .NET ਦੇ ਸਰਵੋਤਮ ਅਭਿਆਸਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹਨ
4. **Microsoft Foundry Responses API**: ਏਜੰਟ Azure.AI.Projects SDK ਰਾਹੀਂ Microsoft Foundry Responses API ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ

## 🔗 ਵਾਧੂ ਸਰੋਤ

- [Microsoft Agent Framework ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->