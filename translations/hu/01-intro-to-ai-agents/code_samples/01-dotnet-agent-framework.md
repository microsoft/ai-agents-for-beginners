# 🌍 AI-utazási ügynök a Microsoft Agent Frameworkkel (.NET)

## 📋 A példa áttekintése

Ez a példa bemutatja, hogyan építhető intelligens utazástervező ügynök a Microsoft Agent Framework for .NET használatával. Az ügynök automatikusan személyre szabott egynapos útiterveket készít véletlenszerű úti célokhoz a világ minden táján.

### Főbb képességek:

- 🎲 **Véletlenszerű úti cél kiválasztása**: Egy egyéni eszközzel kiválasztja a nyaralási úti célokat
- 🗺️ **Intelligens utazástervezés**: Részletes, napokra lebontott útiterveket készít
- 🔄 **Valós idejű streamelés**: Azonnali és streamelt válaszokat is támogat
- 🛠️ **Egyéni eszközök integrációja**: Bemutatja, hogyan bővíthetők az ügynök képességei

## 🔧 Technikai architektúra

### Alapvető technológiák

- **Microsoft Agent Framework**: A .NET legújabb megvalósítása AI-ügynökök fejlesztéséhez
- **Microsoft Foundry (Responses API)**: A Microsoft Foundry Responses API-t használja a modell következtetési feladataihoz
- **Azure Identity**: Biztonságos bejelentkezés ezzel: `AzureCliCredential` (`az login`)
- **Biztonságos konfiguráció**: Környezeti változókon alapuló végpontkezelés

### Főbb összetevők

1. **AIAgent**: A fő ügynökkoordinátor, amely kezeli a beszélgetés menetét
2. **Egyéni eszközök**: `GetRandomDestination()` függvény, amely elérhető az ügynök számára
3. **Responses-ügyfél**: A Microsoft Foundry Responses alapú beszélgetési felülete
4. **Streamelés támogatása**: Valós idejű válaszgenerálási képességek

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

Az ebben a mintában szereplő ügynökök a folyamaton belül futnak. A modell következtetési feladataihoz a projekt Responses API-ját hívják meg; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletiként jelölnek; a példák kifejezetten engedélyezik ezeket a diagnosztikai jelzéseket.

### Előfeltételek

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb
- Egy [Azure-előfizetés](https://azure.microsoft.com/free/) Microsoft Foundry-projekttel és Responses-kompatibilis modelltelepítéssel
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

A kódpélda futtatásához

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Vagy a dotnet CLI használatával:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Lásd [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) a teljes kódot.

## 🎓 Főbb tanulságok

1. **Ügynökarchitektúra**: A Microsoft Agent Framework letisztult, típusbiztos megközelítést kínál AI-ügynökök .NET-ben történő építéséhez
2. **Eszközintegráció**: Az ezzel ellátott függvények `[Description]` attribútumok az ügynök számára elérhető eszközökké válnak
3. **Konfigurációkezelés**: A környezeti változók és a biztonságos hitelesítőadat-kezelés követi a .NET bevált gyakorlatait
4. **Microsoft Foundry Responses API**: Az ügynök a Microsoft Foundry Responses API-t használja az Azure.AI.Projects SDK-n keresztül

## 🔗 További források

- [Microsoft Agent Framework-dokumentáció](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-k](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->