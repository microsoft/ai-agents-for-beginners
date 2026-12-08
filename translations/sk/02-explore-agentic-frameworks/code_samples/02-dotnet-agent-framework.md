# 🔍 Preskúmanie Microsoft Agent Framework – základný agent (.NET)

## 📋 Ciele vzdelávania

Tento príklad predstavuje základné koncepty Microsoft Agent Framework prostredníctvom implementácie základného agenta v .NET. Oboznámite sa so základnými vzormi agentov a pochopíte, ako inteligentní agenti fungujú na pozadí pomocou jazyka C# a ekosystému .NET.

### Čo sa dozviete

- 🏗️ **Architektúra agenta**: Pochopenie základnej štruktúry agentov AI v .NET
- 🛠️ **Integrácia nástrojov**: Ako agenti využívajú externé funkcie na rozšírenie svojich možností  
- 💬 **Priebeh konverzácie**: Správa viackolových konverzácií a kontextu pomocou správy relácií
- 🔧 **Vzory konfigurácie**: Odporúčané postupy pri nastavovaní a správe agentov v .NET

## 🎯 Kľúčové preberané koncepty

### Princípy agentských rámcov

- **Autonómia**: Ako agenti prijímajú nezávislé rozhodnutia pomocou abstrakcií AI v .NET
- **Reaktivita**: Reagovanie na zmeny prostredia a vstupy používateľov
- **Proaktivita**: Preberanie iniciatívy na základe cieľov a kontextu
- **Sociálne schopnosti**: Interakcia v prirodzenom jazyku prostredníctvom relácií agentov

### Technické komponenty

- **AIAgent**: Orchestrácia hlavného agenta a správa konverzácií (.NET)
- **Funkcie nástrojov**: Rozšírenie schopností agenta pomocou metód a atribútov jazyka C#
- **Integrácia s Microsoft Foundry**: Využívanie jazykových modelov prostredníctvom rozhrania Microsoft Foundry Responses API
- **Zabezpečená konfigurácia**: Správa koncových bodov na základe prostredia

## 🔧 Technologický zásobník

### Základné technológie

- Microsoft Agent Framework (.NET)
- Integrácia s Microsoft Foundry (Responses API)
- Vzory používania klienta Azure.AI.Projects
- Konfigurácia založená na premenných prostredia procesu

### Schopnosti agenta

- Porozumenie prirodzenému jazyku a jeho generovanie
- Volanie funkcií a používanie nástrojov pomocou atribútov jazyka C#
- Odpovede zohľadňujúce kontext v rámci konverzačných relácií
- Rozšíriteľná architektúra so vzormi vkladania závislostí

## 📚 Porovnanie rámcov

Tento príklad ukazuje prístup Microsoft Agent Framework v porovnaní s inými agentskými rámcami:

| Funkcia | Microsoft Agent Framework | Iné rámce |
|---------|-------------------------|------------------|
| **Integrácia** | Natívny ekosystém Microsoftu | Rôzna kompatibilita |
| **Jednoduchosť** | Čisté a intuitívne rozhranie API | Často zložité nastavenie |
| **Rozšíriteľnosť** | Jednoduchá integrácia nástrojov | Závisí od rámca |
| **Pripravenosť na podnikové nasadenie** | Vytvorené pre produkčné prostredie | Líši sa podľa rámca |

## 🚀 Začíname

Agenti v tejto ukážke bežia v procese. Na odvodzovanie modelu volajú projektové rozhranie Responses API; nejde o verzie agentov zaregistrované vo Foundry. Niektoré typy Responses a nástrojov sú v pripnutých balíkoch SDK označené ako experimentálne; príklady tieto diagnostické hlásenia výslovne povoľujú.

### Predpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novšie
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Alebo pomocou rozhrania príkazového riadka dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Úplný kód nájdete v súbore [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Kľúčové poznatky

1. **Architektúra agenta**: Microsoft Agent Framework ponúka čistý, typovo bezpečný spôsob vytvárania agentov AI v .NET
2. **Integrácia nástrojov**: Funkcie označené atribútmi `[Description]` sú pre agenta dostupné ako nástroje
3. **Kontext konverzácie**: Správa relácií umožňuje viackolové konverzácie s úplným zohľadnením kontextu
4. **Správa konfigurácie**: Premenné prostredia a bezpečné spracovanie poverení zodpovedajú odporúčaným postupom .NET
5. **Microsoft Foundry Responses API**: Agent používa Microsoft Foundry Responses API prostredníctvom SDK Azure.AI.Projects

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