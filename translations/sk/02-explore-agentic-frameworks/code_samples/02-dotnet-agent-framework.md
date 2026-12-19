# 🔍 Skúmanie Microsoft Agent Framework – základný agent (.NET)

## 📋 Ciele výučby

Tento príklad skúma základné koncepty Microsoft Agent Framework prostredníctvom implementácie základného agenta v .NET. Naučíte sa základné agentické vzory a pochopíte, ako inteligentní agenti fungujú v zákulisí pomocou C# a ekosystému .NET.

### Čo sa dozviete

- 🏗️ **Architektúra agenta**: Pochopenie základnej štruktúry agentov AI v .NET
- 🛠️ **Integrácia nástrojov**: Ako agenti používajú externé funkcie na rozšírenie svojich možností  
- 💬 **Priebeh konverzácie**: Správa viackolových konverzácií a kontextu pomocou správy relácií
- 🔧 **Vzory konfigurácie**: Osvedčené postupy pri nastavovaní a správe agentov v .NET

## 🎯 Preberané kľúčové koncepty

### Princípy agentického frameworku

- **Autonómia**: Ako agenti prijímajú nezávislé rozhodnutia pomocou abstrakcií AI v .NET
- **Reaktivita**: Reagovanie na zmeny prostredia a vstupy používateľov
- **Proaktivita**: Preberanie iniciatívy na základe cieľov a kontextu
- **Sociálne schopnosti**: Interakcia pomocou prirodzeného jazyka v rámci relácií agenta

### Technické komponenty

- **AIAgent**: Základná orchestrácia agenta a správa konverzácií (.NET)
- **Funkcie nástrojov**: Rozšírenie možností agenta pomocou C# metód a atribútov
- **Integrácia s Microsoft Foundry**: Využitie jazykových modelov prostredníctvom rozhrania Responses API služby Microsoft Foundry
- **Zabezpečená konfigurácia**: Správa koncových bodov na základe premenných prostredia

## 🔧 Technologický zásobník

### Základné technológie

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integrácia
- Vzory používania klienta Azure.AI.Projects
- Konfigurácia na základe prostredia procesu

### Schopnosti agenta

- Porozumenie prirodzenému jazyku a jeho generovanie
- Volanie funkcií a používanie nástrojov s C# atribútmi
- Odpovede zohľadňujúce kontext pomocou konverzačných relácií
- Rozšíriteľná architektúra so vzormi vkladania závislostí

## 📚 Porovnanie frameworkov

Tento príklad ukazuje prístup Microsoft Agent Framework v porovnaní s inými agentickými frameworkmi:

| Funkcia | Microsoft Agent Framework | Ostatné frameworky |
|---------|-------------------------|------------------|
| **Integrácia** | Prirodzená súčasť ekosystému Microsoft | Rôzna úroveň kompatibility |
| **Jednoduchosť** | Prehľadné a intuitívne API | Často zložitá konfigurácia |
| **Rozšíriteľnosť** | Jednoduchá integrácia nástrojov | Závisí od frameworku |
| **Pripravenosť na podnikové nasadenie** | Vytvorené na produkčné nasadenie | Líši sa podľa frameworku |

## 🚀 Začíname

Agenti v tejto ukážke bežia v rámci procesu. Na odvodzovanie modelu volajú rozhranie Responses API projektu; nejde o verzie agentov zaregistrované v Foundry. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; príklady tieto diagnostické hlásenia výslovne potláčajú.

### Predpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novší
- Predplatné [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry a nasadeným modelom podporujúcim Responses
- Rozhranie [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prihláste sa pomocou `az login`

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

Ak chcete spustiť ukážkový kód,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Alebo použite rozhranie príkazového riadka dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Pozrite si [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) pre kompletný kód.

## 🎓 Kľúčové poznatky

1. **Architektúra agenta**: Microsoft Agent Framework ponúka čistý, typovo bezpečný prístup k vytváraniu agentov AI v .NET
2. **Integrácia nástrojov**: Funkcie označené pomocou `[Description]` atribútov sú agentovi k dispozícii ako nástroje
3. **Kontext konverzácie**: Správa relácií umožňuje viackolové konverzácie s úplným zohľadňovaním kontextu
4. **Správa konfigurácie**: Premenné prostredia a bezpečná správa poverení zodpovedajú osvedčeným postupom v .NET
5. **Microsoft Foundry Responses API**: Agent používa Microsoft Foundry Responses API prostredníctvom SDK Azure.AI.Projects

## 🔗 Ďalšie zdroje

- [Dokumentácia k Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Súpravy SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikácie .NET v jednom súbore](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->