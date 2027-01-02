# 🌍 AI agent pro cestování s Microsoft Agent Framework (.NET)

## 📋 Přehled scénáře

Tento příklad ukazuje, jak vytvořit inteligentního agenta pro plánování cest pomocí Microsoft Agent Framework pro .NET. Agent dokáže automaticky generovat personalizované itineráře jednodenních výletů do náhodně vybraných destinací po celém světě.

### Klíčové možnosti:

- 🎲 **Náhodný výběr destinace**: Používá vlastní nástroj k výběru míst pro dovolenou
- 🗺️ **Inteligentní plánování výletů**: Vytváří podrobné itineráře den po dni
- 🔄 **Streamování v reálném čase**: Podporuje okamžité i streamované odpovědi
- 🛠️ **Integrace vlastních nástrojů**: Ukazuje, jak rozšířit možnosti agenta

## 🔧 Technická architektura

### Základní technologie

- **Microsoft Agent Framework**: Nejnovější implementace pro .NET určená k vývoji AI agentů
- **Microsoft Foundry (Responses API)**: Používá Microsoft Foundry Responses API k inferenci modelu
- **Azure Identity**: Zabezpečené přihlášení pomocí `AzureCliCredential` (`az login`)
- **Zabezpečená konfigurace**: Správa koncových bodů na základě proměnných prostředí

### Klíčové komponenty

1. **AIAgent**: Hlavní orchestrátor agenta, který řídí průběh konverzace
2. **Vlastní nástroje**: `GetRandomDestination()` funkce dostupná agentovi
3. **Klient Responses**: Rozhraní konverzace založené na Microsoft Foundry Responses
4. **Podpora streamování**: Možnost generovat odpovědi v reálném čase

### Integrační vzor

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Začínáme

Agenti v této ukázce běží v rámci procesu. Pro inferenci modelu volají projektové rozhraní Responses API; nejde o registrované verze agentů ve Foundry. Připnuté balíčky SDK označují některé typy Responses a nástrojů jako experimentální; příklady tato diagnostická upozornění výslovně povolují.

### Předpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo novější
- Jedno [předplatné Azure](https://azure.microsoft.com/free/) s projektem Microsoft Foundry a nasazeným modelem podporujícím Responses
- Nástroj [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — přihlaste se pomocí `az login`

### Požadované proměnné prostředí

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

### Ukázkový kód

Chcete-li spustit ukázku kódu,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Nebo pomocí dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Viz [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) úplný kód.

## 🎓 Hlavní poznatky

1. **Architektura agentů**: Microsoft Agent Framework nabízí čistý, typově bezpečný přístup k vytváření AI agentů v .NET
2. **Integrace nástrojů**: Funkce označené atributy `[Description]` jsou agentovi k dispozici jako nástroje
3. **Správa konfigurace**: Proměnné prostředí a bezpečné zpracování přihlašovacích údajů odpovídají osvědčeným postupům .NET
4. **Microsoft Foundry Responses API**: Agent používá Microsoft Foundry Responses API prostřednictvím sady SDK Azure.AI.Projects

## 🔗 Další zdroje

- [Dokumentace Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Sady SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET aplikace v jediném souboru](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->