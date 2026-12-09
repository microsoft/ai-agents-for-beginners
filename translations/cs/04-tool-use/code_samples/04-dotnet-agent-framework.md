# 🛠️ Pokročilé používání nástrojů s Microsoft Foundry (Responses API) (.NET)

## 📋 Cíle výuky

Tento notebook ukazuje vzory integrace nástrojů na podnikové úrovni s využitím Microsoft Agent Framework v .NET a Microsoft Foundry (Responses API). Naučíte se vytvářet sofistikované agenty s více specializovanými nástroji a využívat přitom silné typování jazyka C# a podnikové funkce .NET.

### Pokročilé možnosti nástrojů, které si osvojíte

- 🔧 **Architektura s více nástroji**: Vytváření agentů s více specializovanými schopnostmi
- 🎯 **Typově bezpečné spouštění nástrojů**: Využití validace při kompilaci v jazyce C#
- 📊 **Podnikové vzory pro nástroje**: Návrh nástrojů připravených pro produkční nasazení a zpracování chyb
- 🔗 **Kompozice nástrojů**: Kombinování nástrojů pro komplexní podnikové pracovní postupy

## 🎯 Výhody architektury nástrojů v .NET

### Funkce podnikových nástrojů

- **Validace při kompilaci**: Silné typování zajišťuje správnost parametrů nástrojů
- **Vkládání závislostí**: Integrace s kontejnerem IoC pro správu nástrojů
- **Vzory Async/Await**: Neblokující spouštění nástrojů se správou prostředků
- **Strukturované protokolování**: Vestavěná integrace protokolování pro monitorování spouštění nástrojů

### Vzory připravené pro produkční nasazení

- **Zpracování výjimek**: Komplexní správa chyb s typovanými výjimkami
- **Správa prostředků**: Správné vzory uvolňování prostředků a správa paměti
- **Monitorování výkonu**: Vestavěné metriky a čítače výkonu
- **Správa konfigurace**: Typově bezpečná konfigurace s validací

## 🔧 Technická architektura

### Základní komponenty nástrojů v .NET

- **Microsoft.Extensions.AI**: Jednotná abstraktní vrstva nástrojů
- **Microsoft.Agents.AI**: Orchestrace nástrojů na podnikové úrovni
- **Microsoft Foundry (Responses API)**: Vysoce výkonný klient API s fondem připojení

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

- **Ověřování vstupu**: Silné typování s datovými anotacemi
- **Transformační operace**: Typově bezpečný převod a formátování dat
- **Obchodní logika**: Nástroje pro výpočty a analýzu specifické pro danou doménu
- **Formátování výstupu**: Generování strukturovaných odpovědí

### 2. **Integrační nástroje** 

- **Konektory API**: Integrace služeb RESTful pomocí HttpClient
- **Databázové nástroje**: Integrace Entity Framework pro přístup k datům
- **Operace se soubory**: Zabezpečené operace se souborovým systémem s validací
- **Externí služby**: Vzory integrace služeb třetích stran

### 3. **Pomocné nástroje**

- **Zpracování textu**: Pomocné nástroje pro manipulaci s řetězci a jejich formátování
- **Operace s datem a časem**: Výpočty data a času zohledňující jazykové prostředí
- **Matematické nástroje**: Přesné výpočty a statistické operace
- **Nástroje pro validaci**: Ověřování obchodních pravidel a kontrola dat

Jste připraveni vytvářet agenty na podnikové úrovni s výkonnými, typově bezpečnými nástroji v .NET? Pojďme navrhnout profesionální řešení! 🏢⚡

## 🚀 Začínáme

Agenti v tomto ukázkovém příkladu běží v rámci procesu. Pro odvozování modelu volají projektové Responses API; nejde o verze agentů zaregistrované ve Foundry. Některé typy Responses a nástrojů jsou v připnutých balíčcích SDK označeny jako experimentální; příklady tyto diagnostické zprávy výslovně potlačují.

### Požadavky

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo novější
- [Předplatné Azure](https://azure.microsoft.com/free/) s projektem Microsoft Foundry a nasazením modelu podporujícím Responses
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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Nebo pomocí rozhraní příkazového řádku dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Úplný kód najdete v [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->