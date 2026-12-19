# 🔍 Prozkoumání Microsoft Agent Framework – základní agent (.NET)

## 📋 Cíle výuky

Tento příklad zkoumá základní koncepty Microsoft Agent Framework prostřednictvím implementace jednoduchého agenta v .NET. Seznámíte se se základními agentními vzory a pochopíte, jak inteligentní agenti fungují v zákulisí s využitím C# a ekosystému .NET.

### Co se dozvíte

- 🏗️ **Architektura agenta**: Pochopení základní struktury agentů AI v .NET
- 🛠️ **Integrace nástrojů**: Jak agenti využívají externí funkce k rozšíření svých možností  
- 💬 **Průběh konverzace**: Správa vícetahových konverzací a kontextu pomocí správy relací
- 🔧 **Vzory konfigurace**: Osvědčené postupy pro nastavení a správu agentů v .NET

## 🎯 Probrané klíčové koncepty

### Principy agentních frameworků

- **Autonomie**: Jak agenti samostatně rozhodují pomocí abstrakcí .NET AI
- **Reaktivita**: Reakce na změny prostředí a vstupy uživatelů
- **Proaktivita**: Přebírání iniciativy na základě cílů a kontextu
- **Sociální schopnosti**: Interakce prostřednictvím přirozeného jazyka v relacích agenta

### Technické komponenty

- **AIAgent**: Základní orchestrace agenta a správa konverzace (.NET)
- **Funkce nástrojů**: Rozšíření možností agenta pomocí C# metod a atributů
- **Integrace s Microsoft Foundry**: Využití jazykových modelů prostřednictvím Responses API Microsoft Foundry
- **Zabezpečená konfigurace**: Správa koncových bodů na základě prostředí

## 🔧 Technologický stack

### Základní technologie

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integrace
- Vzory použití klienta Azure.AI.Projects
- Konfigurace založená na proměnných prostředí procesu

### Možnosti agenta

- Porozumění přirozenému jazyku a jeho generování
- Volání funkcí a používání nástrojů pomocí C# atributů
- Odpovědi zohledňující kontext prostřednictvím konverzačních relací
- Rozšiřitelná architektura s využitím vzorů vkládání závislostí

## 📚 Srovnání frameworků

Tento příklad ukazuje přístup Microsoft Agent Framework ve srovnání s jinými agentními frameworky:

| Funkce | Microsoft Agent Framework | Jiné frameworky |
|---------|-------------------------|------------------|
| **Integrace** | Nativní ekosystém Microsoft | Různá úroveň kompatibility |
| **Jednoduchost** | Přehledné a intuitivní API | Často složité nastavení |
| **Rozšiřitelnost** | Snadná integrace nástrojů | Závisí na frameworku |
| **Připravenost pro podnikové nasazení** | Vytvořeno pro produkční prostředí | Liší se podle frameworku |

## 🚀 Začínáme

Agenti v této ukázce běží v rámci procesu. Pro odvozování modelu volají Responses API projektu; nejde o registrované verze agentů ve Foundry. Některé typy Responses a nástrojů jsou v připnutých balíčcích SDK označeny jako experimentální; příklady tato diagnostická upozornění výslovně potlačují.

### Požadavky

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo novější
- Předplatné [Azure](https://azure.microsoft.com/free/) s projektem Microsoft Foundry a nasazeným modelem podporujícím Responses
- Rozhraní [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — přihlaste se pomocí `az login`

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

Chcete-li spustit ukázkový kód,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Nebo pomocí rozhraní příkazového řádku dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Úplný kód najdete [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) .

## 🎓 Klíčové poznatky

1. **Architektura agenta**: Microsoft Agent Framework nabízí přehledný, typově bezpečný přístup k vytváření agentů AI v .NET
2. **Integrace nástrojů**: Funkce označené atributy `[Description]` jsou agentovi k dispozici jako nástroje
3. **Kontext konverzace**: Správa relací umožňuje vícetahové konverzace s plným povědomím o kontextu
4. **Správa konfigurace**: Proměnné prostředí a bezpečná práce s přihlašovacími údaji odpovídají osvědčeným postupům .NET
5. **Microsoft Foundry Responses API**: Agent používá Microsoft Foundry Responses API prostřednictvím sady SDK Azure.AI.Projects

## 🔗 Další zdroje

- [Dokumentace Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Sady SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Jednosouborové aplikace .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->