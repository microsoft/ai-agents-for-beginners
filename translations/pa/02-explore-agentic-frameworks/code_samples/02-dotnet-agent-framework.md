# 🔍 Microsoft Agent Framework ਦੀ ਪੜਚੋਲ - ਮੂਲਭੂਤ ਏਜੰਟ (.NET)

## 📋 ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਹ ਉਦਾਹਰਨ .NET ਵਿੱਚ ਇੱਕ ਮੂਲਭੂਤ ਏਜੰਟ ਲਾਗੂਕਰਨ ਰਾਹੀਂ Microsoft Agent Framework ਦੇ ਬੁਨਿਆਦੀ ਸੰਕਲਪਾਂ ਦੀ ਪੜਚੋਲ ਕਰਦੀ ਹੈ। ਤੁਸੀਂ ਮੁੱਖ ਏਜੰਟਿਕ ਪੈਟਰਨ ਸਿੱਖੋਗੇ ਅਤੇ ਸਮਝੋਗੇ ਕਿ C# ਅਤੇ .NET ਈਕੋਸਿਸਟਮ ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ ਬੁੱਧੀਮਾਨ ਏਜੰਟ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ।

### ਤੁਸੀਂ ਕੀ ਜਾਣੋਗੇ

- 🏗️ **ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ**: .NET ਵਿੱਚ AI ਏਜੰਟਾਂ ਦੀ ਮੂਲ ਬਣਤਰ ਨੂੰ ਸਮਝਣਾ
- 🛠️ **ਟੂਲ ਇੰਟੀਗ੍ਰੇਸ਼ਨ**: ਏਜੰਟ ਸਮਰੱਥਾਵਾਂ ਵਧਾਉਣ ਲਈ ਬਾਹਰੀ ਫੰਕਸ਼ਨਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਦੇ ਹਨ  
- 💬 **ਗੱਲਬਾਤ ਦਾ ਪ੍ਰਵਾਹ**: ਸੈਸ਼ਨ ਪ੍ਰਬੰਧਨ ਨਾਲ ਕਈ-ਵਾਰੀ ਗੱਲਬਾਤ ਅਤੇ ਸੰਦਰਭ ਦਾ ਪ੍ਰਬੰਧਨ
- 🔧 **ਸੰਰਚਨਾ ਪੈਟਰਨ**: .NET ਵਿੱਚ ਏਜੰਟ ਸੈੱਟਅੱਪ ਅਤੇ ਪ੍ਰਬੰਧਨ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਅਭਿਆਸ

## 🎯 ਸ਼ਾਮਲ ਕੀਤੇ ਮੁੱਖ ਸੰਕਲਪ

### ਏਜੰਟਿਕ ਫਰੇਮਵਰਕ ਦੇ ਸਿਧਾਂਤ

- **ਖੁਦਮੁਖਤਿਆਰੀ**: .NET AI ਐਬਸਟਰੈਕਸ਼ਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਏਜੰਟ ਸੁਤੰਤਰ ਫੈਸਲੇ ਕਿਵੇਂ ਲੈਂਦੇ ਹਨ
- **ਪ੍ਰਤੀਕਿਰਿਆਸ਼ੀਲਤਾ**: ਵਾਤਾਵਰਣ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਅਤੇ ਵਰਤੋਂਕਾਰ ਇਨਪੁੱਟਾਂ ਦਾ ਜਵਾਬ ਦੇਣਾ
- **ਪਹਿਲਕਦਮੀ**: ਟੀਚਿਆਂ ਅਤੇ ਸੰਦਰਭ ਦੇ ਆਧਾਰ 'ਤੇ ਪਹਿਲ ਕਰਨਾ
- **ਸਮਾਜਿਕ ਯੋਗਤਾ**: ਏਜੰਟ ਸੈਸ਼ਨਾਂ ਨਾਲ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਰਾਹੀਂ ਗੱਲਬਾਤ ਕਰਨਾ

### ਤਕਨੀਕੀ ਹਿੱਸੇ

- **AIAgent**: ਮੁੱਖ ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਗੱਲਬਾਤ ਪ੍ਰਬੰਧਨ (.NET)
- **ਟੂਲ ਫੰਕਸ਼ਨ**: C# ਵਿਧੀਆਂ ਅਤੇ ਐਟਰੀਬਿਊਟਾਂ ਨਾਲ ਏਜੰਟ ਸਮਰੱਥਾਵਾਂ ਦਾ ਵਿਸਤਾਰ
- **Microsoft Foundry ਇੰਟੀਗ੍ਰੇਸ਼ਨ**: Microsoft Foundry Responses API ਰਾਹੀਂ ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ
- **ਸੁਰੱਖਿਅਤ ਸੰਰਚਨਾ**: ਵਾਤਾਵਰਣ-ਆਧਾਰਿਤ ਐਂਡਪੁਆਇੰਟ ਪ੍ਰਬੰਧਨ

## 🔧 ਤਕਨੀਕੀ ਸਟੈਕ

### ਮੁੱਖ ਤਕਨਾਲੋਜੀਆਂ

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) ਇੰਟੀਗ੍ਰੇਸ਼ਨ
- Azure.AI.Projects ਕਲਾਇੰਟ ਪੈਟਰਨ
- ਪ੍ਰਕਿਰਿਆ ਦੇ ਵਾਤਾਵਰਣ ਤੋਂ ਵਾਤਾਵਰਣ-ਆਧਾਰਿਤ ਸੰਰਚਨਾ

### ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ

- ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਦੀ ਸਮਝ ਅਤੇ ਉਤਪੱਤੀ
- C# ਐਟਰੀਬਿਊਟਾਂ ਨਾਲ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਅਤੇ ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ
- ਗੱਲਬਾਤ ਸੈਸ਼ਨਾਂ ਨਾਲ ਸੰਦਰਭ-ਜਾਗਰੂਕ ਜਵਾਬ
- ਡਿਪੈਂਡੈਂਸੀ ਇੰਜੈਕਸ਼ਨ ਪੈਟਰਨਾਂ ਵਾਲਾ ਵਿਸਤਾਰਯੋਗ ਆਰਕੀਟੈਕਚਰ

## 📚 ਫਰੇਮਵਰਕ ਦੀ ਤੁਲਨਾ

ਇਹ ਉਦਾਹਰਨ ਹੋਰ ਏਜੰਟਿਕ ਫਰੇਮਵਰਕਾਂ ਦੇ ਮੁਕਾਬਲੇ Microsoft Agent Framework ਦੀ ਪਹੁੰਚ ਦਿਖਾਉਂਦੀ ਹੈ:

| ਵਿਸ਼ੇਸ਼ਤਾ | Microsoft Agent Framework | ਹੋਰ ਫਰੇਮਵਰਕ |
|---------|-------------------------|------------------|
| **ਇੰਟੀਗ੍ਰੇਸ਼ਨ** | ਮੂਲ Microsoft ਈਕੋਸਿਸਟਮ | ਵੱਖ-ਵੱਖ ਅਨੁਕੂਲਤਾ |
| **ਸਰਲਤਾ** | ਸਾਫ਼-ਸੁਥਰਾ, ਅਨੁਭਵੀ API | ਅਕਸਰ ਗੁੰਝਲਦਾਰ ਸੈੱਟਅੱਪ |
| **ਵਿਸਤਾਰਯੋਗਤਾ** | ਆਸਾਨ ਟੂਲ ਇੰਟੀਗ੍ਰੇਸ਼ਨ | ਫਰੇਮਵਰਕ 'ਤੇ ਨਿਰਭਰ |
| **ਐਂਟਰਪ੍ਰਾਈਜ਼ ਲਈ ਤਿਆਰ** | ਉਤਪਾਦਨ ਲਈ ਬਣਾਇਆ ਗਿਆ | ਫਰੇਮਵਰਕ ਅਨੁਸਾਰ ਵੱਖਰਾ |

## 🚀 ਸ਼ੁਰੂਆਤ

ਇਸ ਨਮੂਨੇ ਵਿੱਚ ਏਜੰਟ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚੱਲਦੇ ਹਨ। ਮਾਡਲ ਇਨਫਰੈਂਸ ਲਈ ਉਹ ਪ੍ਰੋਜੈਕਟ Responses API ਨੂੰ ਕਾਲ ਕਰਦੇ ਹਨ; ਉਹ Foundry ਵਿੱਚ ਰਜਿਸਟਰ ਕੀਤੇ ਏਜੰਟ ਸੰਸਕਰਣ ਨਹੀਂ ਹਨ। ਪਿੰਨ ਕੀਤੇ SDK ਪੈਕੇਜਾਂ ਵਿੱਚ Responses ਅਤੇ ਟੂਲ ਦੀਆਂ ਕੁਝ ਕਿਸਮਾਂ ਨੂੰ ਪ੍ਰਯੋਗਾਤਮਕ ਦਰਸਾਇਆ ਗਿਆ ਹੈ; ਉਦਾਹਰਨਾਂ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਉਨ੍ਹਾਂ ਡਾਇਗਨੌਸਟਿਕਾਂ ਨੂੰ ਸਵੀਕਾਰ ਕਰਦੀਆਂ ਹਨ।

### ਪੂਰਵ-ਲੋੜਾਂ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ਜਾਂ ਇਸ ਤੋਂ ਉੱਚਾ
- Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਅਤੇ Responses-ਸਮਰੱਥ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਵਾਲੀ ਇੱਕ [Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

ਜਾਂ dotnet CLI ਦੀ ਵਰਤੋਂ ਕਰਕੇ:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

ਪੂਰੇ ਕੋਡ ਲਈ [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) ਵੇਖੋ।

## 🎓 ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

1. **ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ**: Microsoft Agent Framework .NET ਵਿੱਚ AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਇੱਕ ਸਾਫ਼-ਸੁਥਰੀ, ਟਾਈਪ-ਸੁਰੱਖਿਅਤ ਪਹੁੰਚ ਦਿੰਦਾ ਹੈ
2. **ਟੂਲ ਇੰਟੀਗ੍ਰੇਸ਼ਨ**: `[Description]` ਐਟਰੀਬਿਊਟਾਂ ਨਾਲ ਸਜਾਏ ਫੰਕਸ਼ਨ ਏਜੰਟ ਲਈ ਉਪਲਬਧ ਟੂਲ ਬਣ ਜਾਂਦੇ ਹਨ
3. **ਗੱਲਬਾਤ ਦਾ ਸੰਦਰਭ**: ਸੈਸ਼ਨ ਪ੍ਰਬੰਧਨ ਪੂਰੇ ਸੰਦਰਭ ਦੀ ਸੂਝ ਨਾਲ ਕਈ-ਵਾਰੀ ਗੱਲਬਾਤ ਸੰਭਵ ਬਣਾਉਂਦਾ ਹੈ
4. **ਸੰਰਚਨਾ ਪ੍ਰਬੰਧਨ**: ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਅਤੇ ਸੁਰੱਖਿਅਤ ਕ੍ਰੈਡੈਂਸ਼ਲ ਹੈਂਡਲਿੰਗ .NET ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਭਿਆਸਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹਨ
5. **Microsoft Foundry Responses API**: ਏਜੰਟ Azure.AI.Projects SDK ਰਾਹੀਂ Microsoft Foundry Responses API ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ

## 🔗 ਵਾਧੂ ਸਰੋਤ

- [Microsoft Agent Framework ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET ਸਿੰਗਲ ਫ਼ਾਈਲ ਐਪਾਂ](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->