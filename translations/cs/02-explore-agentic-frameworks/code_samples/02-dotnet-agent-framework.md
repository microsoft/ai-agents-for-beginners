# 🔍 Prozkoumání Microsoft Agent Framework – základní agent (.NET)

## 📋 Cíle vzdělávání

Tento příklad představuje základní koncepty Microsoft Agent Framework prostřednictvím implementace základního agenta v .NET. Seznámíte se se základními agentickými vzorci a pochopíte, jak inteligentní agenti fungují na pozadí s využitím C# a ekosystému .NET.

### Co objevíte

- 🏗️ **Architektura agentů**: Porozumění základní struktuře agentů AI v .NET
- 🛠️ **Integrace nástrojů**: Jak agenti používají externí funkce k rozšiřování svých možností  
- 💬 **Průběh konverzace**: Správa vícekolových konverzací a kontextu pomocí správy relací
- 🔧 **Vzory konfigurace**: Osvědčené postupy pro nastavení a správu agentů v .NET

## 🎯 Klíčové probírané koncepty

### Principy agentického frameworku

- **Autonomie**: Jak agenti provádějí nezávislá rozhodnutí pomocí abstrakcí AI v .NET
- **Reaktivita**: Reakce na změny prostředí a vstupy uživatelů
- **Proaktivita**: Přijímání iniciativy na základě cílů a kontextu
- **Sociální schopnosti**: Komunikace v přirozeném jazyce prostřednictvím relací agentů

### Technické komponenty

- **AIAgent**: Základní orchestrace agentů a správa konverzací (.NET)
- **Funkce nástrojů**: Rozšiřování možností agentů pomocí metod a atributů C#
- **Integrace s Microsoft Foundry**: Využití jazykových modelů prostřednictvím rozhraní Responses API služby Microsoft Foundry
- **Zabezpečená konfigurace**: Správa koncových bodů na základě prostředí

## 🔧 Technologická sada

### Základní technologie

- Microsoft Agent Framework (.NET)
- Integrace Microsoft Foundry (Responses API)
- Vzory klienta Azure.AI.Projects
- Konfigurace na základě proměnných prostředí procesu

### Možnosti agenta

- Porozumění přirozenému jazyku a jeho generování
- Volání funkcí a používání nástrojů s atributy C#
- Odpovědi zohledňující kontext pomocí konverzačních relací
- Rozšiřitelná architektura se vzory vkládání závislostí

## 📚 Porovnání frameworků

Tento příklad ukazuje přístup Microsoft Agent Framework v porovnání s jinými agentickými frameworky:

| Funkce | Microsoft Agent Framework | Jiné frameworky |
|---------|-------------------------|------------------|
| **Integrace** | Nativní ekosystém Microsoftu | Různá míra kompatibility |
| **Jednoduchost** | Přehledné a intuitivní rozhraní API | Často složité nastavení |
| **Rozšiřitelnost** | Snadná integrace nástrojů | Závisí na frameworku |
| **Připravenost pro podnikové nasazení** | Vytvořeno pro produkční prostředí | Liší se podle frameworku |

## 🚀 Začínáme

Agenti v této ukázce běží v rámci procesu. Pro odvozování modelu volají rozhraní Responses API projektu; nejde o verze agentů registrované ve Foundry. Některé typy Responses a nástrojů jsou v připnutých balíčcích SDK označeny jako experimentální; příklady tyto diagnostické zprávy výslovně povolují.

### Požadavky

- [Sada .NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo novější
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

Spuštění příkladu kódu:

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Nebo pomocí rozhraní příkazového řádku dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Úplný kód najdete v souboru [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Klíčová zjištění

1. **Architektura agentů**: Microsoft Agent Framework nabízí přehledný a typově bezpečný přístup k vytváření agentů AI v .NET
2. **Integrace nástrojů**: Funkce opatřené atributy `[Description]` jsou agentovi k dispozici jako nástroje
3. **Kontext konverzace**: Správa relací umožňuje vícekolové konverzace s plným zohledněním kontextu
4. **Správa konfigurace**: Proměnné prostředí a bezpečné zpracování přihlašovacích údajů se řídí osvědčenými postupy .NET
5. **Responses API služby Microsoft Foundry**: Agent používá Responses API služby Microsoft Foundry prostřednictvím sady SDK Azure.AI.Projects

## 🔗 Další zdroje

- [Dokumentace k Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Sady SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Jednosouborové aplikace .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->