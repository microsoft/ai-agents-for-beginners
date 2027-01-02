# 🛠️ Pokročilé používání nástrojů s Microsoft Foundry (Responses API) (.NET)

## 📋 Cíle výuky

Tento notebook ukazuje vzory integrace nástrojů na podnikové úrovni pomocí Microsoft Agent Frameworku v .NET s Microsoft Foundry (Responses API). Naučíte se vytvářet sofistikované agenty s několika specializovanými nástroji a využívat#silné typování jazyka C a podnikové funkce .NET.

### Pokročilé možnosti nástrojů, které si osvojíte

- 🔧 **Architektura s více nástroji**: Vytváření agentů s více specializovanými schopnostmi
- 🎯 **Typově bezpečné spouštění nástrojů**: Využití C#s kontrolou při kompilaci
- 📊 **Vzory podnikových nástrojů**: Návrh nástrojů a zpracování chyb připravené pro produkční prostředí
- 🔗 **Kompozice nástrojů**: Kombinování nástrojů pro složité podnikové pracovní postupy

## 🎯 Výhody architektury nástrojů v .NET

### Podnikové funkce nástrojů

- **Ověřování při kompilaci**: Silné typování zajišťuje správnost parametrů nástrojů
- **Vkládání závislostí**: Integrace kontejneru IoC pro správu nástrojů
- **Asynchronní//await vzory**: Neblokující spouštění nástrojů se správnou správou prostředků
- **Strukturované protokolování**: Vestavěná integrace protokolování pro sledování spouštění nástrojů

### Vzory připravené pro produkční prostředí

- **Zpracování výjimek**: Komplexní správa chyb pomocí typovaných výjimek
- **Správa prostředků**: Správné vzory uvolňování prostředků a správa paměti
- **Monitorování výkonu**: Vestavěné metriky a čítače výkonu
- **Správa konfigurace**: Typově bezpečná konfigurace s ověřováním

## 🔧 Technická architektura

### Základní komponenty nástrojů pro .NET

- **Microsoft.Extensions.AI**: Jednotná abstraktní vrstva nástrojů
- **Microsoft.Agents.AI**: Orchestrace nástrojů na podnikové úrovni
- **Microsoft Foundry (Responses API)**: Vysoce výkonný klient API s opakovaným využíváním připojení

### Proces spouštění nástrojů

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Kategorie nástrojů a vzory

### 1. **Nástroje pro zpracování dat**

- **Ověřování vstupů**: Silné typování s anotacemi dat
- **Transformační operace**: Typově bezpečný převod a formátování dat
- **Podniková logika**: Nástroje pro výpočty a analýzy specifické pro danou doménu
- **Formátování výstupu**: Generování strukturovaných odpovědí

### 2. **Integrační nástroje** 

- **Konektory API**: Integrace služeb RESTful pomocí HttpClient
- **Databázové nástroje**: Integrace Entity Frameworku pro přístup k datům
- **Operace se soubory**: Zabezpečené operace se souborovým systémem s ověřováním
- **Externí služby**: Vzory integrace služeb třetích stran

### 3. **Pomocné nástroje**

- **Zpracování textu**: Nástroje pro manipulaci s řetězci a jejich formátování
- **Datum//časové operace**: Výpočty data zohledňující místní nastavení//času
- **Matematické nástroje**: Přesné výpočty a statistické operace
- **Validační nástroje**: Ověřování podnikových pravidel a kontrola dat

Jste připraveni vytvářet agenty na podnikové úrovni s výkonnými, typově bezpečnými nástroji v .NET? Navrhněme profesionální řešení! 🏢⚡

## 🚀 Začínáme

Agenti v této ukázce běží v rámci procesu. Pro odvozování modelu volají projektové Responses API; nejde o registrované verze agentů ve Foundry. Připnuté balíčky SDK označují některé typy Responses a nástrojů jako experimentální; příklady tato diagnostická upozornění výslovně povolují.

### Předpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo novější
- Předplatné [Azure](https://azure.microsoft.com/free/) s projektem Microsoft Foundry a nasazeným modelem podporujícím Responses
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

Chcete-li spustit ukázkový kód,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Nebo pomocí rozhraní příkazového řádku dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Úplný kód najdete [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->