# 🌍 Microsoft Agent Framework ಬಳಸಿ AI ಪ್ರಯಾಣ ಸಹಾಯಕ (.NET)

## 📋 ಸನ್ನಿವೇಶದ ಅವಲೋಕನ

ಈ ಉದಾಹರಣೆಯು .NET ಗಾಗಿ Microsoft Agent Framework ಬಳಸಿ ಬುದ್ಧಿವಂತ ಪ್ರಯಾಣ ಯೋಜನಾ ಏಜೆಂಟ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ಮಿಸುವುದು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ. ಪ್ರಪಂಚದಾದ್ಯಂತದ ಯಾದೃಚ್ಛಿಕ ಸ್ಥಳಗಳಿಗಾಗಿ ವೈಯಕ್ತಿಕಗೊಳಿಸಿದ ಒಂದು ದಿನದ ಪ್ರವಾಸದ ಪ್ರಯಾಣಯೋಜನೆಗಳನ್ನು ಏಜೆಂಟ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚಿಸಬಹುದು.

### ಪ್ರಮುಖ ಸಾಮರ್ಥ್ಯಗಳು:

- 🎲 **ಯಾದೃಚ್ಛಿಕ ಸ್ಥಳದ ಆಯ್ಕೆ**: ರಜೆಯ ತಾಣಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಲು ಕಸ್ಟಮ್ ಟೂಲ್ ಬಳಸುತ್ತದೆ
- 🗺️ **ಬುದ್ಧಿವಂತ ಪ್ರಯಾಣ ಯೋಜನೆ**: ದಿನದಿಂದ ದಿನಕ್ಕೆ ವಿವರವಾದ ಪ್ರಯಾಣಯೋಜನೆಗಳನ್ನು ರಚಿಸುತ್ತದೆ
- 🔄 **ನೈಜ-ಸಮಯದ ಸ್ಟ್ರೀಮಿಂಗ್**: ತಕ್ಷಣದ ಮತ್ತು ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳೆರಡನ್ನೂ ಬೆಂಬಲಿಸುತ್ತದೆ
- 🛠️ **ಕಸ್ಟಮ್ ಟೂಲ್ ಏಕೀಕರಣ**: ಏಜೆಂಟ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೇಗೆ ವಿಸ್ತರಿಸಬಹುದು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ

## 🔧 ತಾಂತ್ರಿಕ ವಾಸ್ತುಶಿಲ್ಪ

### ಪ್ರಮುಖ ತಂತ್ರಜ್ಞಾನಗಳು

- **Microsoft Agent Framework**: AI ಏಜೆಂಟ್ ಅಭಿವೃದ್ಧಿಗಾಗಿ .NET ನ ಇತ್ತೀಚಿನ ಅನುಷ್ಠಾನ
- **Microsoft Foundry (Responses API)**: ಮಾದರಿ ಇನ್‌ಫರೆನ್ಸ್‌ಗಾಗಿ Microsoft Foundry Responses API ಬಳಸುತ್ತದೆ
- **Azure Identity**: ಇದರ ಮೂಲಕ ಸುರಕ್ಷಿತವಾಗಿ ಸೈನ್ ಇನ್ ಮಾಡಿ `AzureCliCredential` (`az login`)
- **ಸುರಕ್ಷಿತ ಸಂರಚನೆ**: ಪರಿಸರ-ಆಧಾರಿತ ಎಂಡ್‌ಪಾಯಿಂಟ್ ನಿರ್ವಹಣೆ

### ಪ್ರಮುಖ ಘಟಕಗಳು

1. **AIAgent**: ಸಂಭಾಷಣೆಯ ಹರಿವನ್ನು ನಿರ್ವಹಿಸುವ ಮುಖ್ಯ ಏಜೆಂಟ್ ಸಂಯೋಜಕ
2. **ಕಸ್ಟಮ್ ಟೂಲ್‌ಗಳು**: `GetRandomDestination()` ಏಜೆಂಟ್‌ಗೆ ಲಭ್ಯವಿರುವ ಫಂಕ್ಷನ್
3. **Responses ಕ್ಲೈಂಟ್**: Microsoft Foundry Responses ಆಧಾರಿತ ಸಂಭಾಷಣಾ ಇಂಟರ್ಫೇಸ್
4. **ಸ್ಟ್ರೀಮಿಂಗ್ ಬೆಂಬಲ**: ನೈಜ-ಸಮಯದ ಪ್ರತಿಕ್ರಿಯೆ ರಚನೆ ಸಾಮರ್ಥ್ಯಗಳು

### ಏಕೀಕರಣ ಮಾದರಿ

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 ಪ್ರಾರಂಭಿಸುವುದು

ಈ ಮಾದರಿಯಲ್ಲಿನ ಏಜೆಂಟ್‌ಗಳು ಪ್ರಕ್ರಿಯೆಯೊಳಗೆ ರನ್ ಆಗುತ್ತವೆ. ಮಾದರಿ ಇನ್‌ಫರೆನ್ಸ್‌ಗಾಗಿ ಅವು ಪ್ರಾಜೆಕ್ಟ್‌ನ Responses API ಅನ್ನು ಕರೆಯುತ್ತವೆ; Foundry ನಲ್ಲಿ ನೋಂದಾಯಿಸಲಾದ ಏಜೆಂಟ್ ಆವೃತ್ತಿಗಳಲ್ಲ. ಪಿನ್ ಮಾಡಲಾದ SDK ಪ್ಯಾಕೇಜ್‌ಗಳು ಕೆಲವು Responses ಮತ್ತು ಟೂಲ್ ಪ್ರಕಾರಗಳನ್ನು ಪ್ರಾಯೋಗಿಕ ಎಂದು ಗುರುತಿಸುತ್ತವೆ; ಉದಾಹರಣೆಗಳು ಆ ಡಯಾಗ್ನೋಸ್ಟಿಕ್‌ಗಳಿಗೆ ಸ್ಪಷ್ಟವಾಗಿ ಅನುಮತಿ ನೀಡುತ್ತವೆ.

### ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ಅಥವಾ ಹೆಚ್ಚಿನದು
- ಒಂದು [Azure ಚಂದಾದಾರಿಕೆ](https://azure.microsoft.com/free/) Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು Responses ಬೆಂಬಲಿಸುವ ಮಾದರಿ ನಿಯೋಜನೆಯೊಂದಿಗೆ
- ಈ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ಇದರೊಂದಿಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `az login`

### ಅಗತ್ಯವಿರುವ ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳು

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

### ಮಾದರಿ ಕೋಡ್

ಕೋಡ್ ಉದಾಹರಣೆಯನ್ನು ರನ್ ಮಾಡಲು,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

ಅಥವಾ dotnet CLI ಬಳಸಿ:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

ಪೂರ್ಣ ಕೋಡ್‌ಗಾಗಿ [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) ನೋಡಿ.

## 🎓 ಮುಖ್ಯ ಅಂಶಗಳು

1. **ಏಜೆಂಟ್ ವಾಸ್ತುಶಿಲ್ಪ**: Microsoft Agent Framework .NET ನಲ್ಲಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಸರಳವಾದ, ಪ್ರಕಾರ-ಸುರಕ್ಷಿತ ವಿಧಾನವನ್ನು ಒದಗಿಸುತ್ತದೆ
2. **ಟೂಲ್ ಏಕೀಕರಣ**: ಇವುಗಳಿಂದ ಅಲಂಕರಿಸಲಾದ ಫಂಕ್ಷನ್‌ಗಳು `[Description]` ಗುಣಲಕ್ಷಣಗಳು ಏಜೆಂಟ್‌ಗೆ ಲಭ್ಯವಿರುವ ಟೂಲ್‌ಗಳಾಗುತ್ತವೆ
3. **ಸಂರಚನಾ ನಿರ್ವಹಣೆ**: ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳು ಮತ್ತು ಸುರಕ್ಷಿತ ರುಜುವಾತು ನಿರ್ವಹಣೆ .NET ನ ಉತ್ತಮ ಪದ್ಧತಿಗಳನ್ನು ಅನುಸರಿಸುತ್ತವೆ
4. **Microsoft Foundry Responses API**: ಏಜೆಂಟ್ Azure.AI.Projects SDK ಮೂಲಕ Microsoft Foundry Responses API ಅನ್ನು ಬಳಸುತ್ತದೆ

## 🔗 ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [Microsoft Agent Framework ದಸ್ತಾವೇಜು](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKಗಳು](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->