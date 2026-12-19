# 🌍 Microsoft Agent Framework ಬಳಸಿ AI ಪ್ರಯಾಣ ಸಹಾಯಕ (.NET)

## 📋 ಸನ್ನಿವೇಶದ ಅವಲೋಕನ

ಈ ಉದಾಹರಣೆಯು .NET ಗಾಗಿ Microsoft Agent Framework ಬಳಸಿ ಬುದ್ಧಿವಂತ ಪ್ರಯಾಣ ಯೋಜನಾ ಏಜೆಂಟ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ಮಿಸುವುದು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ. ಈ ಏಜೆಂಟ್ ಪ್ರಪಂಚದಾದ್ಯಂತದ ಯಾದೃಚ್ಛಿಕ ತಾಣಗಳಿಗೆ ವೈಯಕ್ತಿಕಗೊಳಿಸಿದ ಒಂದು ದಿನದ ಪ್ರವಾಸದ ವೇಳಾಪಟ್ಟಿಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚಿಸಬಹುದು.

### ಪ್ರಮುಖ ಸಾಮರ್ಥ್ಯಗಳು:

- 🎲 **ಯಾದೃಚ್ಛಿಕ ತಾಣದ ಆಯ್ಕೆ**: ರಜಾದಿನದ ತಾಣಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಲು ಕಸ್ಟಮ್ ಸಾಧನವನ್ನು ಬಳಸುತ್ತದೆ
- 🗺️ **ಬುದ್ಧಿವಂತ ಪ್ರವಾಸ ಯೋಜನೆ**: ದಿನದಿಂದ ದಿನಕ್ಕೆ ವಿವರವಾದ ಪ್ರವಾಸ ವೇಳಾಪಟ್ಟಿಗಳನ್ನು ರಚಿಸುತ್ತದೆ
- 🔄 **ನೈಜ-ಸಮಯದ ಸ್ಟ್ರೀಮಿಂಗ್**: ತಕ್ಷಣದ ಮತ್ತು ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರತಿಕ್ರಿಯೆಗಳೆರಡನ್ನೂ ಬೆಂಬಲಿಸುತ್ತದೆ
- 🛠️ **ಕಸ್ಟಮ್ ಸಾಧನದ ಏಕೀಕರಣ**: ಏಜೆಂಟ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೇಗೆ ವಿಸ್ತರಿಸುವುದು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ

## 🔧 ತಾಂತ್ರಿಕ ವಿನ್ಯಾಸ

### ಪ್ರಮುಖ ತಂತ್ರಜ್ಞಾನಗಳು

- **Microsoft Agent Framework**: AI ಏಜೆಂಟ್ ಅಭಿವೃದ್ಧಿಗಾಗಿ ಇತ್ತೀಚಿನ .NET ಅನುಷ್ಠಾನ
- **Microsoft Foundry (Responses API)**: ಮಾದರಿ ನಿರ್ಣಯಕ್ಕಾಗಿ Microsoft Foundry Responses API ಅನ್ನು ಬಳಸುತ್ತದೆ
- **Azure Identity**: ಇದರ ಮೂಲಕ ಸುರಕ್ಷಿತ ಸೈನ್-ಇನ್ `AzureCliCredential` (`az login`)
- **ಸುರಕ್ಷಿತ ಸಂರಚನೆ**: ಪರಿಸರ ಆಧಾರಿತ ಎಂಡ್‌ಪಾಯಿಂಟ್ ನಿರ್ವಹಣೆ

### ಪ್ರಮುಖ ಘಟಕಗಳು

1. **AIAgent**: ಸಂಭಾಷಣೆಯ ಹರಿವನ್ನು ನಿರ್ವಹಿಸುವ ಮುಖ್ಯ ಏಜೆಂಟ್ ಸಂಯೋಜಕ
2. **ಕಸ್ಟಮ್ ಸಾಧನಗಳು**: `GetRandomDestination()` ಏಜೆಂಟ್‌ಗೆ ಲಭ್ಯವಿರುವ function
3. **Responses ಕ್ಲೈಂಟ್**: Microsoft Foundry Responses ಆಧಾರಿತ ಸಂಭಾಷಣಾ ಇಂಟರ್ಫೇಸ್
4. **ಸ್ಟ್ರೀಮಿಂಗ್ ಬೆಂಬಲ**: ನೈಜ-ಸಮಯದ ಪ್ರತಿಕ್ರಿಯೆ ರಚಿಸುವ ಸಾಮರ್ಥ್ಯಗಳು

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

ಈ ಮಾದರಿಯಲ್ಲಿರುವ ಏಜೆಂಟ್‌ಗಳು ಪ್ರಕ್ರಿಯೆಯೊಳಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ. ಮಾದರಿ ನಿರ್ಣಯಕ್ಕಾಗಿ ಅವು ಪ್ರಾಜೆಕ್ಟ್‌ನ Responses API ಅನ್ನು ಕರೆಯುತ್ತವೆ; ಅವು Foundryಯಲ್ಲಿ ನೋಂದಾಯಿಸಲಾದ ಏಜೆಂಟ್ ಆವೃತ್ತಿಗಳಲ್ಲ. ಪಿನ್ ಮಾಡಲಾದ SDK ಪ್ಯಾಕೇಜ್‌ಗಳು ಕೆಲವು Responses ಮತ್ತು ಸಾಧನ ಪ್ರಕಾರಗಳನ್ನು ಪ್ರಾಯೋಗಿಕವೆಂದು ಗುರುತಿಸುತ್ತವೆ; ಉದಾಹರಣೆಗಳು ಆ ಡಯಾಗ್ನೊಸ್ಟಿಕ್‌ಗಳಿಗೆ ಸ್ಪಷ್ಟವಾಗಿ ಅನುಮತಿ ನೀಡುತ್ತವೆ.

### ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ಅಥವಾ ಅದಕ್ಕಿಂತ ಹೆಚ್ಚಿನದು
- ಒಂದು [Azure ಚಂದಾದಾರಿಕೆ](https://azure.microsoft.com/free/) Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು Responses ಬೆಂಬಲಿಸುವ ಮಾದರಿ ನಿಯೋಜನೆಯೊಂದಿಗೆ
- ಇದಕ್ಕಾಗಿ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ಇದರೊಂದಿಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `az login`

### ಅಗತ್ಯವಿರುವ ಪರಿಸರ ಚರಗಳು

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

ಕೋಡ್ ಉದಾಹರಣೆಯನ್ನು ಚಲಾಯಿಸಲು,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

ಅಥವಾ dotnet CLI ಬಳಸಿ:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

ನೋಡಿ [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) ಸಂಪೂರ್ಣ ಕೋಡ್‌ಗಾಗಿ.

## 🎓 ಮುಖ್ಯ ತಿಳಿವಳಿಕೆಗಳು

1. **ಏಜೆಂಟ್ ವಿನ್ಯಾಸ**: .NET ನಲ್ಲಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು Microsoft Agent Framework ಸ್ವಚ್ಛವಾದ, ಪ್ರಕಾರ-ಸುರಕ್ಷಿತ ವಿಧಾನವನ್ನು ಒದಗಿಸುತ್ತದೆ
2. **ಸಾಧನ ಏಕೀಕರಣ**: ಇವುಗಳಿಂದ ಅಲಂಕರಿಸಲಾದ ಕಾರ್ಯಗಳು `[Description]` ಗುಣಲಕ್ಷಣಗಳು ಏಜೆಂಟ್‌ಗೆ ಲಭ್ಯವಿರುವ ಸಾಧನಗಳಾಗುತ್ತವೆ
3. **ಸಂರಚನೆ ನಿರ್ವಹಣೆ**: ಪರಿಸರ ಚರಗಳು ಮತ್ತು ಸುರಕ್ಷಿತ ರುಜುವಾತು ನಿರ್ವಹಣೆಯು .NET ನ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳನ್ನು ಅನುಸರಿಸುತ್ತವೆ
4. **Microsoft Foundry Responses API**: ಏಜೆಂಟ್ Azure.AI.Projects SDK ಮೂಲಕ Microsoft Foundry Responses API ಅನ್ನು ಬಳಸುತ್ತದೆ

## 🔗 ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [Microsoft Agent Framework ದಸ್ತಾವೇಜುಗಳು](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKಗಳು](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->