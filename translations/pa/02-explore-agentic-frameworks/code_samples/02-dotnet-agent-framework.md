# 🔍 Microsoft Agent Framework ਦੀ ਪੜਚੋਲ — ਬੁਨਿਆਦੀ ਏਜੰਟ (.NET)

## 📋 ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ .NET ਵਿੱਚ ਇੱਕ ਬੁਨਿਆਦੀ ਏਜੰਟ ਲਾਗੂਕਰਨ ਰਾਹੀਂ Microsoft Agent Framework ਦੇ ਮੁੱਢਲੇ ਸੰਕਲਪਾਂ ਦੀ ਪੜਚੋਲ ਕੀਤੀ ਗਈ ਹੈ। ਤੁਸੀਂ ਮੁੱਖ ਏਜੰਟਿਕ ਪੈਟਰਨ ਸਿੱਖੋਗੇ ਅਤੇ ਸਮਝੋਗੇ ਕਿ C# ਅਤੇ .NET ਇਕੋਸਿਸਟਮ ਦੀ ਵਰਤੋਂ ਕਰਕੇ

### ਤੁਸੀਂ ਕੀ ਜਾਣੋਗੇ

- 🏗️ **ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ**: .NET ਵਿੱਚ AI ਏਜੰਟਾਂ ਦੀ ਮੁੱਢਲੀ ਬਣਤਰ ਨੂੰ ਸਮਝਣਾ
- 🛠️ **ਟੂਲ ਏਕੀਕਰਨ**: ਏਜੰਟ ਸਮਰੱਥਾਵਾਂ ਵਧਾਉਣ ਲਈ ਬਾਹਰੀ ਫੰਕਸ਼ਨਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਦੇ ਹਨ  
- 💬 **ਗੱਲਬਾਤ ਦਾ ਪ੍ਰਵਾਹ**: ਸੈਸ਼ਨ ਪ੍ਰਬੰਧਨ ਨਾਲ ਕਈ ਵਾਰੀ ਹੋਣ ਵਾਲੀਆਂ ਗੱਲਬਾਤਾਂ ਅਤੇ ਸੰਦਰਭ ਦਾ ਪ੍ਰਬੰਧਨ
- 🔧 **ਸੰਰਚਨਾ ਦੇ ਪੈਟਰਨ**: .NET ਵਿੱਚ ਏਜੰਟ ਸੈੱਟਅੱਪ ਅਤੇ ਪ੍ਰਬੰਧਨ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ

## 🎯 ਸ਼ਾਮਲ ਕੀਤੇ ਮੁੱਖ ਸੰਕਲਪ

### ਏਜੰਟਿਕ ਫਰੇਮਵਰਕ ਦੇ ਸਿਧਾਂਤ

- **ਖੁਦਮੁਖਤਿਆਰੀ**: .NET AI ਐਬਸਟ੍ਰੈਕਸ਼ਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਏਜੰਟ ਸੁਤੰਤਰ ਫ਼ੈਸਲੇ ਕਿਵੇਂ ਲੈਂਦੇ ਹਨ
- **ਪ੍ਰਤੀਕਿਰਿਆਸ਼ੀਲਤਾ**: ਵਾਤਾਵਰਣ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਅਤੇ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁੱਟਾਂ ਦਾ ਜਵਾਬ ਦੇਣਾ
- **ਸਰਗਰਮ ਪਹਿਲਕਦਮੀ**: ਟੀਚਿਆਂ ਅਤੇ ਸੰਦਰਭ ਦੇ ਆਧਾਰ 'ਤੇ ਪਹਿਲ ਕਰਨਾ
- **ਸਮਾਜਿਕ ਯੋਗਤਾ**: ਏਜੰਟ ਸੈਸ਼ਨਾਂ ਰਾਹੀਂ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਗੱਲਬਾਤ ਕਰਨਾ

### ਤਕਨੀਕੀ ਭਾਗ

- **AIAgent**: ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਗੱਲਬਾਤ ਪ੍ਰਬੰਧਨ ਦਾ ਮੁੱਖ ਹਿੱਸਾ (.NET)
- **ਟੂਲ ਫੰਕਸ਼ਨ**: C ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਵਧਾਉਣਾ# ਵਿਧੀਆਂ ਅਤੇ ਐਟਰੀਬਿਊਟ
- **Microsoft Foundry ਏਕੀਕਰਨ**: Microsoft Foundry Responses API ਰਾਹੀਂ ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ
- **ਸੁਰੱਖਿਅਤ ਸੰਰਚਨਾ**: ਵਾਤਾਵਰਣ-ਆਧਾਰਿਤ ਐਂਡਪੁਆਇੰਟ ਪ੍ਰਬੰਧਨ

## 🔧 ਤਕਨੀਕੀ ਸਟੈਕ

### ਮੁੱਖ ਤਕਨੀਕਾਂ

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) ਏਕੀਕਰਨ
- Azure.AI.Projects ਕਲਾਇੰਟ ਪੈਟਰਨ
- ਪ੍ਰਕਿਰਿਆ ਦੇ ਵਾਤਾਵਰਣ ਤੋਂ ਵਾਤਾਵਰਣ-ਆਧਾਰਿਤ ਸੰਰਚਨਾ

### ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ

- ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਨੂੰ ਸਮਝਣਾ ਅਤੇ ਤਿਆਰ ਕਰਨਾ
- C ਦੀ ਵਰਤੋਂ ਨਾਲ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਅਤੇ ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ# ਐਟਰੀਬਿਊਟ
- ਗੱਲਬਾਤੀ ਸੈਸ਼ਨਾਂ ਨਾਲ ਸੰਦਰਭ-ਜਾਗਰੂਕ ਜਵਾਬ
- ਡਿਪੈਂਡੈਂਸੀ ਇੰਜੈਕਸ਼ਨ ਪੈਟਰਨਾਂ ਨਾਲ ਵਿਸਤਾਰਯੋਗ ਆਰਕੀਟੈਕਚਰ

## 📚 ਫਰੇਮਵਰਕਾਂ ਦੀ ਤੁਲਨਾ

ਇਹ ਉਦਾਹਰਨ ਹੋਰ ਏਜੰਟਿਕ ਫਰੇਮਵਰਕਾਂ ਦੇ ਮੁਕਾਬਲੇ Microsoft Agent Framework ਦੀ ਪਹੁੰਚ ਦਰਸਾਉਂਦੀ ਹੈ:

| ਵਿਸ਼ੇਸ਼ਤਾ | Microsoft Agent Framework | ਹੋਰ ਫਰੇਮਵਰਕ |
|---------|-------------------------|------------------|
| **ਏਕੀਕਰਨ** | Microsoft ਇਕੋਸਿਸਟਮ ਨਾਲ ਮੂਲ ਏਕੀਕਰਨ | ਵੱਖ-ਵੱਖ ਪੱਧਰਾਂ ਦੀ ਅਨੁਕੂਲਤਾ |
| **ਸਰਲਤਾ** | ਸਾਫ਼-ਸੁਥਰਾ, ਸਮਝਣ ਵਿੱਚ ਆਸਾਨ API | ਅਕਸਰ ਗੁੰਝਲਦਾਰ ਸੈੱਟਅੱਪ |
| **ਵਿਸਤਾਰਯੋਗਤਾ** | ਟੂਲਾਂ ਦਾ ਆਸਾਨ ਏਕੀਕਰਨ | ਫਰੇਮਵਰਕ 'ਤੇ ਨਿਰਭਰ |
| **ਐਂਟਰਪ੍ਰਾਈਜ਼ ਲਈ ਤਿਆਰ** | ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਬਣਾਇਆ ਗਿਆ | ਫਰੇਮਵਰਕ ਅਨੁਸਾਰ ਵੱਖਰਾ |

## 🚀 ਸ਼ੁਰੂਆਤ ਕਰੋ

ਇਸ ਨਮੂਨੇ ਦੇ ਏਜੰਟ ਉਸੇ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਚੱਲਦੇ ਹਨ। ਮਾਡਲ ਇਨਫ਼ਰੈਂਸ ਲਈ ਉਹ ਪ੍ਰੋਜੈਕਟ Responses API ਨੂੰ ਕਾਲ ਕਰਦੇ ਹਨ; ਉਹ Foundry ਵਿੱਚ ਰਜਿਸਟਰ ਕੀਤੇ ਏਜੰਟ ਸੰਸਕਰਣ ਨਹੀਂ ਹਨ। ਪਿੰਨ ਕੀਤੇ SDK ਪੈਕੇਜ ਕੁਝ Responses ਅਤੇ tool ਕਿਸਮਾਂ ਨੂੰ ਪ੍ਰਯੋਗਾਤਮਕ ਵਜੋਂ ਦਰਸਾਉਂਦੇ ਹਨ; ਉਦਾਹਰਨਾਂ ਇਨ੍ਹਾਂ ਡਾਇਗਨੋਸਟਿਕਸ ਲਈ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ opt in ਕਰਦੀਆਂ ਹਨ।

### ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ
- ਇੱਕ [Azure ਗਾਹਕੀ](https://azure.microsoft.com/free/) ਜਿਸ ਵਿੱਚ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਅਤੇ Responses-ਸਮਰੱਥ ਮਾਡਲ ਡਿਪਲਾਇਮੈਂਟ ਹੋਵੇ
- ਇਸ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ਇਸ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

ਜਾਂ dotnet CLI ਦੀ ਵਰਤੋਂ ਕਰਕੇ:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

ਪੂਰਾ ਕੋਡ [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) ਦੇਖੋ।

## 🎓 ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

1. **ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ**: Microsoft Agent Framework .NET ਵਿੱਚ AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਇੱਕ ਸਾਫ਼-ਸੁਥਰੀ, ਕਿਸਮ-ਸੁਰੱਖਿਅਤ ਪਹੁੰਚ ਦਿੰਦਾ ਹੈ
2. **ਟੂਲ ਏਕੀਕਰਨ**: ਇਨ੍ਹਾਂ ਨਾਲ ਸਜਾਏ ਗਏ ਫੰਕਸ਼ਨ `[Description]` ਐਟਰੀਬਿਊਟ ਏਜੰਟ ਲਈ ਉਪਲਬਧ ਟੂਲ ਬਣ ਜਾਂਦੇ ਹਨ
3. **ਗੱਲਬਾਤ ਦਾ ਸੰਦਰਭ**: ਸੈਸ਼ਨ ਪ੍ਰਬੰਧਨ ਪੂਰੇ ਸੰਦਰਭ ਦੀ ਸਮਝ ਨਾਲ ਕਈ ਵਾਰੀ ਹੋਣ ਵਾਲੀਆਂ ਗੱਲਬਾਤਾਂ ਨੂੰ ਸੰਭਵ ਬਣਾਉਂਦਾ ਹੈ
4. **ਸੰਰਚਨਾ ਪ੍ਰਬੰਧਨ**: ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਅਤੇ ਸੁਰੱਖਿਅਤ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਪ੍ਰਬੰਧਨ .NET ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹਨ
5. **Microsoft Foundry Responses API**: ਏਜੰਟ Azure.AI.Projects SDK ਰਾਹੀਂ Microsoft Foundry Responses API ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ

## 🔗 ਹੋਰ ਸਰੋਤ

- [Microsoft Agent Framework ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->