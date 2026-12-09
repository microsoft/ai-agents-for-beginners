# 🌍 AI utazási ügynök a Microsoft Agent Frameworkkel (.NET)

## 📋 A forgatókönyv áttekintése

Ez a példa bemutatja, hogyan építhető intelligens utazástervező ügynök a Microsoft Agent Framework for .NET használatával. Az ügynök automatikusan személyre szabott egynapos kirándulási útiterveket készíthet a világ véletlenszerű úti céljaihoz.

### Főbb képességek:

- 🎲 **Véletlenszerű úti cél kiválasztása**: Egyéni eszköz használatával választ nyaralási úti célokat
- 🗺️ **Intelligens utazástervezés**: Részletes, napokra lebontott útiterveket készít
- 🔄 **Valós idejű streamelés**: Azonnali és streamelt válaszokat egyaránt támogat
- 🛠️ **Egyéni eszközök integrációja**: Bemutatja, hogyan bővíthetők az ügynök képességei

## 🔧 Műszaki architektúra

### Alapvető technológiák

- **Microsoft Agent Framework**: A legújabb .NET-implementáció AI-ügynökök fejlesztéséhez
- **Microsoft Foundry (Responses API)**: A Microsoft Foundry Responses API-t használja a modellkövetkeztetéshez
- **Azure Identity**: Biztonságos bejelentkezés a `AzureCliCredential` használatával (`az login`)
- **Biztonságos konfiguráció**: Környezeti változókon alapuló végpontkezelés

### Főbb összetevők

1. **AIAgent**: A beszélgetés menetét kezelő fő ügynökvezérlő
2. **Egyéni eszközök**: Az ügynök számára elérhető `GetRandomDestination()` függvény
3. **Responses-ügyfél**: Microsoft Foundry Responses-alapú beszélgetési felület
4. **Streamelési támogatás**: Valós idejű válaszgenerálási képességek

### Integrációs minta

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Első lépések

A mintában szereplő ügynökök folyamaton belül futnak. A modellkövetkeztetéshez a projekt Responses API-ját hívják meg; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletiként jelölnek; a példák ezekre a diagnosztikai jelzésekre kifejezetten engedélyezik a feliratkozást.

### Előfeltételek

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb
- Egy [Azure-előfizetés](https://azure.microsoft.com/free/), amelyhez tartozik Microsoft Foundry-projekt és Responses-kompatibilis modelltelepítés
- Az [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — jelentkezzen be ezzel: `az login`

### Szükséges környezeti változók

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

### Mintakód

A kódpélda futtatásához,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Vagy a dotnet CLI használatával:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

A teljes kódért tekintse meg ezt: [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Főbb tanulságok

1. **Ügynökarchitektúra**: A Microsoft Agent Framework letisztult, típusbiztos megközelítést kínál AI-ügynökök .NET-ben történő létrehozásához
2. **Eszközintegráció**: A `[Description]` attribútummal ellátott függvények az ügynök számára elérhető eszközökké válnak
3. **Konfigurációkezelés**: A környezeti változók és a biztonságos hitelesítőadat-kezelés követi a .NET bevált gyakorlatait
4. **Microsoft Foundry Responses API**: Az ügynök az Azure.AI.Projects SDK-n keresztül használja a Microsoft Foundry Responses API-t

## 🔗 További források

- [Microsoft Agent Framework dokumentáció](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-k](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET egyfájlos alkalmazások](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->