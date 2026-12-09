# 🌍 Cestovný agent s AI a Microsoft Agent Framework (.NET)

## 📋 Prehľad scenára

Tento príklad ukazuje, ako vytvoriť inteligentného agenta na plánovanie ciest pomocou Microsoft Agent Framework pre .NET. Agent dokáže automaticky generovať personalizované itineráre jednodňových výletov do náhodne vybraných destinácií po celom svete.

### Kľúčové funkcie:

- 🎲 **Výber náhodnej destinácie**: Pomocou vlastného nástroja vyberá miesta na dovolenku
- 🗺️ **Inteligentné plánovanie výletu**: Vytvára podrobné itineráre na každý deň
- 🔄 **Streamovanie v reálnom čase**: Podporuje okamžité aj streamované odpovede
- 🛠️ **Integrácia vlastných nástrojov**: Ukazuje, ako rozšíriť možnosti agenta

## 🔧 Technická architektúra

### Základné technológie

- **Microsoft Agent Framework**: Najnovšia implementácia pre .NET určená na vývoj agentov AI
- **Microsoft Foundry (Responses API)**: Na odvodzovanie modelu používa Microsoft Foundry Responses API
- **Azure Identity**: Zabezpečené prihlásenie cez `AzureCliCredential` (`az login`)
- **Zabezpečená konfigurácia**: Správa koncových bodov na základe premenných prostredia

### Kľúčové komponenty

1. **AIAgent**: Hlavný koordinátor agenta, ktorý riadi priebeh konverzácie
2. **Vlastné nástroje**: Agent má k dispozícii funkciu `GetRandomDestination()`
3. **Klient Responses**: Rozhranie konverzácie založené na Microsoft Foundry Responses
4. **Podpora streamovania**: Možnosti generovania odpovedí v reálnom čase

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

Agenti v tejto ukážke sa spúšťajú v rámci procesu. Na odvodzovanie modelu volajú Responses API projektu; nejde o registrované verzie agentov vo Foundry. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; príklady tieto diagnostické hlásenia výslovne povoľujú.

### Požiadavky

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novšia verzia
- [Predplatné Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry a nasadeným modelom podporujúcim Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prihláste sa pomocou `az login`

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

Alebo pomocou dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Kompletný kód nájdete v súbore [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Kľúčové poznatky

1. **Architektúra agentov**: Microsoft Agent Framework ponúka prehľadný a typovo bezpečný prístup k tvorbe agentov AI v .NET
2. **Integrácia nástrojov**: Funkcie označené atribútmi `[Description]` sú agentovi k dispozícii ako nástroje
3. **Správa konfigurácie**: Premenné prostredia a bezpečná správa poverení zodpovedajú osvedčeným postupom .NET
4. **Microsoft Foundry Responses API**: Agent používa Microsoft Foundry Responses API prostredníctvom súpravy SDK Azure.AI.Projects

## 🔗 Ďalšie zdroje

- [Dokumentácia k Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Súpravy SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Jednosúborové aplikácie .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->