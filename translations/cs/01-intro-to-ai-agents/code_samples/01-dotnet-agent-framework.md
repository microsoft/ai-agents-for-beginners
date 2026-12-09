# 🌍 Cestovní agent s AI a Microsoft Agent Frameworkem (.NET)

## 📋 Přehled scénáře

Tento příklad ukazuje, jak pomocí Microsoft Agent Frameworku pro .NET vytvořit inteligentního agenta pro plánování cest. Agent dokáže automaticky generovat personalizované itineráře jednodenních výletů do náhodně vybraných destinací po celém světě.

### Klíčové funkce:

- 🎲 **Výběr náhodné destinace**: Pomocí vlastního nástroje vybírá místa pro dovolenou
- 🗺️ **Inteligentní plánování výletů**: Vytváří podrobné itineráře den po dni
- 🔄 **Streamování v reálném čase**: Podporuje okamžité i streamované odpovědi
- 🛠️ **Integrace vlastních nástrojů**: Ukazuje, jak rozšířit možnosti agenta

## 🔧 Technická architektura

### Základní technologie

- **Microsoft Agent Framework**: Nejnovější implementace pro .NET určená k vývoji agentů AI
- **Microsoft Foundry (Responses API)**: K odvozování modelu používá Microsoft Foundry Responses API
- **Azure Identity**: Zabezpečené přihlášení pomocí `AzureCliCredential` (`az login`)
- **Zabezpečená konfigurace**: Správa koncových bodů na základě prostředí

### Klíčové komponenty

1. **AIAgent**: Hlavní orchestrátor agenta, který řídí průběh konverzace
2. **Vlastní nástroje**: Funkce `GetRandomDestination()` dostupná agentovi
3. **Klient Responses**: Rozhraní pro konverzaci založené na Microsoft Foundry Responses
4. **Podpora streamování**: Možnost generovat odpovědi v reálném čase

### Vzorec integrace

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Začínáme

Agenti v této ukázce běží v rámci procesu. K odvozování modelu volají Responses API projektu; nejde o registrované verze agentů ve Foundry. Připnuté balíčky SDK označují některé typy Responses a nástrojů jako experimentální; ukázky tato diagnostická hlášení výslovně povolují.

### Předpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo novější
- [Předplatné Azure](https://azure.microsoft.com/free/) s projektem Microsoft Foundry a nasazeným modelem podporujícím Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — přihlaste se pomocí `az login`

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

Nebo pomocí rozhraní příkazového řádku dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Kompletní kód najdete v souboru [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Klíčová zjištění

1. **Architektura agentů**: Microsoft Agent Framework nabízí čistý, typově bezpečný přístup k vytváření agentů AI v .NET
2. **Integrace nástrojů**: Funkce označené atributy `[Description]` jsou agentovi k dispozici jako nástroje
3. **Správa konfigurace**: Proměnné prostředí a zabezpečená správa přihlašovacích údajů odpovídají osvědčeným postupům pro .NET
4. **Microsoft Foundry Responses API**: Agent používá Microsoft Foundry Responses API prostřednictvím sady SDK Azure.AI.Projects

## 🔗 Další zdroje

- [Dokumentace k Microsoft Agent Frameworku](https://learn.microsoft.com/agent-framework)
- [Sady SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikace .NET v jediném souboru](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->