# 🌍 Cestovný agent s AI a Microsoft Agent Framework (.NET)

## 📋 Prehľad scenára

Tento príklad ukazuje, ako vytvoriť inteligentného agenta na plánovanie ciest pomocou Microsoft Agent Framework pre .NET. Agent dokáže automaticky vytvárať personalizované itineráre jednodňových výletov do náhodne vybraných destinácií po celom svete.

### Kľúčové možnosti:

- 🎲 **Výber náhodnej destinácie**: Pomocou vlastného nástroja vyberá miesta na dovolenku
- 🗺️ **Inteligentné plánovanie výletov**: Vytvára podrobné itineráre na jednotlivé dni
- 🔄 **Streamovanie v reálnom čase**: Podporuje okamžité aj streamované odpovede
- 🛠️ **Integrácia vlastných nástrojov**: Ukazuje, ako rozšíriť možnosti agenta

## 🔧 Technická architektúra

### Základné technológie

- **Microsoft Agent Framework**: Najnovšia implementácia .NET na vývoj agentov AI
- **Microsoft Foundry (Responses API)**: Na odvodenie modelu používa Responses API služby Microsoft Foundry
- **Azure Identity**: Bezpečné prihlásenie pomocou `AzureCliCredential` (`az login`)
- **Bezpečná konfigurácia**: Správa koncových bodov na základe premenných prostredia

### Kľúčové komponenty

1. **AIAgent**: Hlavný orchestrátor agenta, ktorý riadi priebeh konverzácie
2. **Vlastné nástroje**: `GetRandomDestination()` funkcia dostupná agentovi
3. **Klient Responses**: Rozhranie konverzácie založené na Microsoft Foundry Responses
4. **Podpora streamovania**: Možnosť generovať odpovede v reálnom čase

### Vzor integrácie

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Začíname

Agenti v tejto ukážke bežia v rámci procesu. Na odvodenie modelu volajú rozhranie Responses API projektu; nejde o registrované verzie agentov v službe Foundry. Verzie balíkov SDK sú pevne určené a niektoré typy Responses a nástrojov označujú ako experimentálne; príklady tieto diagnostické upozornenia výslovne povolujú.

### Predpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novší
- Predplatné [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry a nasadeným modelom podporujúcim Responses
- Nástroj [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prihláste sa pomocou `az login`

### Požadované premenné prostredia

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

### Ukážkový kód

Ak chcete spustiť príklad kódu,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Alebo pomocou rozhrania príkazového riadka dotnet:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Pozrite si [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) úplný kód.

## 🎓 Kľúčové poznatky

1. **Architektúra agenta**: Microsoft Agent Framework ponúka prehľadný a typovo bezpečný prístup k vytváraniu agentov AI v jazyku .NET
2. **Integrácia nástrojov**: Funkcie označené `[Description]` atribútmi sa agentovi sprístupnia ako nástroje
3. **Správa konfigurácie**: Premenné prostredia a bezpečné spracovanie poverení zodpovedajú osvedčeným postupom pre .NET
4. **Microsoft Foundry Responses API**: Agent používa Microsoft Foundry Responses API prostredníctvom súpravy SDK Azure.AI.Projects

## 🔗 Ďalšie zdroje

- [Dokumentácia k Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Súpravy SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->