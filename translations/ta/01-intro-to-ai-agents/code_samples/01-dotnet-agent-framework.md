# 🌍 Microsoft Agent Framework மூலம் உருவாக்கப்பட்ட AI பயண முகவர் (.NET)

## 📋 சூழ்நிலை மேலோட்டம்

இந்த எடுத்துக்காட்டு, .NET-க்கான Microsoft Agent Framework-ஐப் பயன்படுத்தி புத்திசாலித்தனமான பயணத் திட்டமிடும் முகவரை எவ்வாறு உருவாக்குவது என்பதைக் காட்டுகிறது. உலகெங்கிலும் உள்ள சீரற்ற இடங்களுக்கான தனிப்பயனாக்கப்பட்ட ஒருநாள் பயணத் திட்டங்களை இந்த முகவர் தானாக உருவாக்க முடியும்.

### முக்கிய திறன்கள்:

- 🎲 **சீரற்ற இடத் தேர்வு**: விடுமுறை இடங்களைத் தேர்ந்தெடுக்க தனிப்பயன் கருவியைப் பயன்படுத்துகிறது
- 🗺️ **புத்திசாலித்தனமான பயணத் திட்டமிடல்**: ஒவ்வொரு நாளுக்குமான விரிவான பயணத் திட்டங்களை உருவாக்குகிறது
- 🔄 **நிகழ்நேர ஸ்ட்ரீமிங்**: உடனடி மற்றும் ஸ்ட்ரீமிங் பதில்கள் இரண்டையும் ஆதரிக்கிறது
- 🛠️ **தனிப்பயன் கருவி ஒருங்கிணைப்பு**: முகவரின் திறன்களை எவ்வாறு விரிவாக்குவது என்பதைக் காட்டுகிறது

## 🔧 தொழில்நுட்பக் கட்டமைப்பு

### முக்கிய தொழில்நுட்பங்கள்

- **Microsoft Agent Framework**: AI முகவர் மேம்பாட்டிற்கான .NET-இன் சமீபத்திய செயலாக்கம்
- **Microsoft Foundry (Responses API)**: மாதிரி ஊகத்திற்காக Microsoft Foundry Responses API-ஐப் பயன்படுத்துகிறது
- **Azure Identity**: இதன் மூலம் பாதுகாப்பாக உள்நுழைதல் `AzureCliCredential` (`az login`)
- **பாதுகாப்பான உள்ளமைவு**: சுற்றுச்சூழல் அடிப்படையிலான endpoint மேலாண்மை

### முக்கிய கூறுகள்

1. **AIAgent**: உரையாடல் ஓட்டத்தைக் கையாளும் முதன்மை முகவர் ஒருங்கிணைப்பாளர்
2. **தனிப்பயன் கருவிகள்**: `GetRandomDestination()` முகவருக்குக் கிடைக்கும் செயல்பாடு
3. **Responses கிளையன்ட்**: Microsoft Foundry Responses அடிப்படையிலான உரையாடல் இடைமுகம்
4. **ஸ்ட்ரீமிங் ஆதரவு**: நிகழ்நேரப் பதில் உருவாக்கும் திறன்கள்

### ஒருங்கிணைப்பு முறை

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 தொடங்குதல்

இந்த மாதிரியில் உள்ள முகவர்கள் செயல்முறைக்குள் இயங்குகின்றன. மாதிரி ஊகத்திற்காக அவை திட்டத்தின் Responses API-ஐ அழைக்கின்றன; அவை Foundry-இல் பதிவுசெய்யப்பட்ட முகவர் பதிப்புகள் அல்ல. பதிப்பிட்ட SDK தொகுப்புகளில் உள்ள சில Responses மற்றும் கருவி வகைகள் சோதனை நிலையில் உள்ளன; எடுத்துக்காட்டுகள் அந்தக் கண்டறிதல்களுக்கு வெளிப்படையாக ஒப்புதல் அளிக்கின்றன.

### முன்தேவைகள்

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) அல்லது அதற்குப் பிந்தைய பதிப்பு
- ஒரு [Azure சந்தா](https://azure.microsoft.com/free/) Microsoft Foundry திட்டமும் Responses-ஐ ஆதரிக்கும் மாதிரி வரிசைப்படுத்தலும் கொண்ட
- இதில் [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — இதைப் பயன்படுத்தி உள்நுழைக `az login`

### தேவையான சுற்றுச்சூழல் மாறிகள்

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

### மாதிரிக் குறியீடு

குறியீட்டு எடுத்துக்காட்டை இயக்க,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

அல்லது dotnet CLI-ஐப் பயன்படுத்தி:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

பார்க்கவும் [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) முழுமையான குறியீட்டிற்கு.

## 🎓 முக்கியக் குறிப்புகள்

1. **முகவர் கட்டமைப்பு**: .NET-இல் AI முகவர்களை உருவாக்குவதற்கு Microsoft Agent Framework தெளிவான, வகை-பாதுகாப்பான அணுகுமுறையை வழங்குகிறது
2. **கருவி ஒருங்கிணைப்பு**: இதனால் அலங்கரிக்கப்பட்ட செயல்பாடுகள் `[Description]` பண்புக்கூறுகள் முகவருக்குக் கிடைக்கும் கருவிகளாக மாறுகின்றன
3. **உள்ளமைவு மேலாண்மை**: சுற்றுச்சூழல் மாறிகளும் பாதுகாப்பான நற்சான்றிதழ் கையாளுதலும் .NET சிறந்த நடைமுறைகளைப் பின்பற்றுகின்றன
4. **Microsoft Foundry Responses API**: Azure.AI.Projects SDK மூலம் Microsoft Foundry Responses API-ஐ முகவர் பயன்படுத்துகிறது

## 🔗 கூடுதல் ஆதாரங்கள்

- [Microsoft Agent Framework ஆவணங்கள்](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-கள்](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET ஒற்றைக் கோப்பு செயலிகள்](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->