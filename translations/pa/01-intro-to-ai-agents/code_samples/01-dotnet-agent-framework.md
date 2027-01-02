# 🌍 Microsoft Agent Framework ਨਾਲ AI ਯਾਤਰਾ ਏਜੰਟ (.NET)

## 📋 ਦ੍ਰਿਸ਼ ਦਾ ਜਾਇਜ਼ਾ

ਇਹ ਉਦਾਹਰਨ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ .NET ਲਈ Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੱਕ ਬੁੱਧੀਮਾਨ ਯਾਤਰਾ-ਯੋਜਨਾ ਏਜੰਟ ਕਿਵੇਂ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ। ਇਹ ਏਜੰਟ ਦੁਨੀਆ ਭਰ ਦੀਆਂ ਬੇਤਰਤੀਬ ਮੰਜ਼ਿਲਾਂ ਲਈ ਵਿਅਕਤੀਗਤ ਦਿਨ-ਯਾਤਰਾ ਦੇ ਪ੍ਰੋਗਰਾਮ ਆਪਣੇ ਆਪ ਤਿਆਰ ਕਰ ਸਕਦਾ ਹੈ।

### ਮੁੱਖ ਸਮਰੱਥਾਵਾਂ:

- 🎲 **ਬੇਤਰਤੀਬ ਮੰਜ਼ਿਲ ਦੀ ਚੋਣ**: ਛੁੱਟੀਆਂ ਮਨਾਉਣ ਲਈ ਥਾਵਾਂ ਚੁਣਨ ਵਾਸਤੇ ਇੱਕ ਕਸਟਮ ਟੂਲ ਵਰਤਦਾ ਹੈ
- 🗺️ **ਬੁੱਧੀਮਾਨ ਯਾਤਰਾ ਯੋਜਨਾਬੰਦੀ**: ਦਿਨ-ਦਰ-ਦਿਨ ਦੇ ਵਿਸਤ੍ਰਿਤ ਯਾਤਰਾ ਪ੍ਰੋਗਰਾਮ ਤਿਆਰ ਕਰਦਾ ਹੈ
- 🔄 **ਰੀਅਲ-ਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ**: ਤੁਰੰਤ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬਾਂ ਦੋਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ
- 🛠️ **ਕਸਟਮ ਟੂਲ ਏਕੀਕਰਨ**: ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਕਿਵੇਂ ਵਧਾਇਆ ਜਾਵੇ

## 🔧 ਤਕਨੀਕੀ ਆਰਕੀਟੈਕਚਰ

### ਮੁੱਖ ਤਕਨੀਕਾਂ

- **Microsoft Agent Framework**: .NET ਵਿੱਚ AI ਏਜੰਟ ਵਿਕਾਸ ਲਈ ਨਵੀਨਤਮ ਲਾਗੂਕਰਨ
- **Microsoft Foundry (Responses API)**: ਮਾਡਲ ਅਨੁਮਾਨ ਲਈ Microsoft Foundry Responses API ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ
- **Azure Identity**: ਇਸ ਰਾਹੀਂ ਸੁਰੱਖਿਅਤ ਸਾਈਨ-ਇਨ `AzureCliCredential` (`az login`)
- **ਸੁਰੱਖਿਅਤ ਸੰਰਚਨਾ**: ਵਾਤਾਵਰਣ-ਅਧਾਰਿਤ ਐਂਡਪੌਇੰਟ ਪ੍ਰਬੰਧਨ

### ਮੁੱਖ ਹਿੱਸੇ

1. **AIAgent**: ਮੁੱਖ ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਟਰ, ਜੋ ਗੱਲਬਾਤ ਦੇ ਪ੍ਰਵਾਹ ਨੂੰ ਸੰਭਾਲਦਾ ਹੈ
2. **ਕਸਟਮ ਟੂਲ**: `GetRandomDestination()` ਫੰਕਸ਼ਨ ਜੋ ਏਜੰਟ ਲਈ ਉਪਲਬਧ ਹੈ
3. **Responses ਕਲਾਇੰਟ**: Microsoft Foundry Responses-ਅਧਾਰਿਤ ਗੱਲਬਾਤ ਇੰਟਰਫੇਸ
4. **ਸਟ੍ਰੀਮਿੰਗ ਸਹਾਇਤਾ**: ਰੀਅਲ-ਟਾਈਮ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ

### ਏਕੀਕਰਨ ਪੈਟਰਨ

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 ਸ਼ੁਰੂਆਤ ਕਰੋ

ਇਸ ਨਮੂਨੇ ਦੇ ਏਜੰਟ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚੱਲਦੇ ਹਨ। ਮਾਡਲ ਅਨੁਮਾਨ ਲਈ ਇਹ ਪ੍ਰੋਜੈਕਟ Responses API ਨੂੰ ਕਾਲ ਕਰਦੇ ਹਨ; ਇਹ Foundry ਵਿੱਚ ਰਜਿਸਟਰ ਕੀਤੇ ਏਜੰਟ ਸੰਸਕਰਣ ਨਹੀਂ ਹਨ। ਪਿੰਨ ਕੀਤੇ SDK ਪੈਕੇਜ ਕੁਝ Responses ਅਤੇ ਟੂਲ ਕਿਸਮਾਂ ਨੂੰ ਪ੍ਰਯੋਗਾਤਮਕ ਦਰਸਾਉਂਦੇ ਹਨ; ਉਦਾਹਰਨਾਂ ਇਨ੍ਹਾਂ ਡਾਇਗਨੌਸਟਿਕਸ ਲਈ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸਹਿਮਤੀ ਦਿੰਦੀਆਂ ਹਨ।

### ਪੂਰਵ-ਲੋੜਾਂ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ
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

ਕੋਡ ਉਦਾਹਰਨ ਚਲਾਉਣ ਲਈ,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

ਜਾਂ dotnet CLI ਦੀ ਵਰਤੋਂ ਕਰਕੇ:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

ਪੂਰਾ ਕੋਡ [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) ਲਈ ਵੇਖੋ।

## 🎓 ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

1. **ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ**: Microsoft Agent Framework .NET ਵਿੱਚ AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਇੱਕ ਸਾਫ਼-ਸੁਥਰਾ, ਕਿਸਮ-ਸੁਰੱਖਿਅਤ ਤਰੀਕਾ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ
2. **ਟੂਲ ਏਕੀਕਰਨ**: ਇਸ ਨਾਲ ਸਜਾਏ ਫੰਕਸ਼ਨ `[Description]` ਐਟ੍ਰਿਬਿਊਟ ਏਜੰਟ ਲਈ ਉਪਲਬਧ ਟੂਲ ਬਣ ਜਾਂਦੇ ਹਨ
3. **ਸੰਰਚਨਾ ਪ੍ਰਬੰਧਨ**: ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਅਤੇ ਸੁਰੱਖਿਅਤ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸੰਭਾਲ .NET ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹਨ
4. **Microsoft Foundry Responses API**: ਏਜੰਟ Azure.AI.Projects SDK ਰਾਹੀਂ Microsoft Foundry Responses API ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ

## 🔗 ਵਾਧੂ ਸਰੋਤ

- [Microsoft Agent Framework ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET ਦੀਆਂ ਸਿੰਗਲ-ਫਾਈਲ ਐਪਾਂ](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->