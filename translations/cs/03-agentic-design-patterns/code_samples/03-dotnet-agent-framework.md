# 🎨 Agentické návrhové vzory s Microsoft Foundry (Responses API) (.NET)

## 📋 Výukové cíle

Tento příklad ukazuje návrhové vzory podnikové úrovně pro vytváření inteligentních agentů pomocí Microsoft Agent Frameworku v .NET s integrací Microsoft Foundry (Responses API) . Naučíte se profesionální postupy a architektonické přístupy, díky nimž budou agenti připraveni na produkční nasazení, snadno udržovatelní a škálovatelní.

### Návrhové vzory pro podniková řešení

- 🏭 **Tovární vzor**: Standardizované vytváření agentů s vkládáním závislostí
- 🔧 **Vzor Builder**: Plynulá konfigurace a nastavení agentů
- 🧵 **Vzory bezpečné pro souběžný přístup**: Správa souběžných konverzací
- 📋 **Vzor Repository**: Organizovaná správa nástrojů a funkcí

## 🎯 Architektonické výhody specifické pro .NET

### Podnikové funkce

- **Silné typování**: Ověřování při kompilaci a podpora IntelliSense
- **Vkládání závislostí**: Integrace s integrovaným kontejnerem DI
- **Správa konfigurace**: Vzory IConfiguration a Options
- **Async/Await**: Prvotřídní podpora asynchronního programování

### Vzory připravené pro produkční nasazení

- **Integrace protokolování**: Podpora ILogger a strukturovaného protokolování
- **Kontroly stavu**: Integrované monitorování a diagnostika
- **Ověřování konfigurace**: Silné typování pomocí atributů dat
- **Zpracování chyb**: Strukturovaná správa výjimek

## 🔧 Technická architektura

### Základní komponenty .NET

- **Microsoft.Extensions.AI**: Jednotné abstrakce služeb AI
- **Microsoft.Agents.AI**: Podnikový framework pro orchestraci agentů
- **Microsoft Foundry (Responses API)**: Vzory vysoce výkonných klientů API
- **Systém konfigurace**: Integrace souboru appsettings.json a prostředí

### Implementace návrhových vzorů

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Ukázky podnikových vzorů

### 1. **Vzory pro vytváření objektů**

- **Továrna agentů**: Centralizované vytváření agentů s konzistentní konfigurací
- **Vzor Builder**: Plynulé rozhraní API pro složitou konfiguraci agentů
- **Vzor Singleton**: Správa sdílených prostředků a konfigurace
- **Vkládání závislostí**: Volná vazba a snadné testování

### 2. **Behaviorální vzory**

- **Vzor Strategy**: Zaměnitelné strategie spouštění nástrojů
- **Vzor Command**: Zapouzdřené operace agentů s možností vrácení zpět/opakování
- **Vzor Observer**: Správa životního cyklu agentů řízená událostmi
- **Metoda Template**: Standardizované pracovní postupy spouštění agentů

### 3. **Strukturální vzory**

- **Vzor Adapter**: Microsoft Foundry (Responses API) integrační vrstva
- **Vzor Decorator**: Rozšíření funkcí agenta
- **Vzor Facade**: Zjednodušená rozhraní pro interakci s agenty
- **Vzor Proxy**: Líné načítání a ukládání do mezipaměti pro vyšší výkon

## 📚 Principy návrhu pro .NET

### Principy SOLID

- **Jedna odpovědnost**: Každá komponenta má jeden jasně stanovený účel
- **Otevřený/Uzavřený**: Rozšiřitelný bez úprav
- **Liskovové substituční pravidlo**: Implementace nástrojů založené na rozhraních
- **Oddělení rozhraní**: Úzce zaměřená a soudržná rozhraní
- **Inverze závislostí**: Závislost na abstrakcích, nikoli na konkrétních implementacích

### Čistá architektura

- **Doménová vrstva**: Základní abstrakce agentů a nástrojů
- **Aplikační vrstva**: Orchestrace agentů a pracovní postupy
- **Infrastrukturní vrstva**: Microsoft Foundry (Responses API) integrace a externí služby
- **Prezentační vrstva**: Interakce s uživatelem a formátování odpovědí

## 🔒 Podniková hlediska

### Zabezpečení

- **Správa přihlašovacích údajů**: Bezpečné zpracování klíčů API pomocí IConfiguration
- **Ověřování vstupu**: Silné typování a ověřování pomocí atributů dat
- **Sanitizace výstupu**: Bezpečné zpracování a filtrování odpovědí
- **Protokolování auditu**: Komplexní sledování operací

### Výkon

- **Asynchronní vzory**: Neblokující I/O operace
- **Sdružování připojení**: Efektivní správa klientů HTTP
- **Ukládání do mezipaměti**: Ukládání odpovědí do mezipaměti pro vyšší výkon
- **Správa prostředků**: Správné uvolňování prostředků a vzory úklidu

### Škálovatelnost

- **Bezpečnost při souběžném přístupu**: Podpora souběžného spouštění agentů
- **Sdružování prostředků**: Efektivní využití prostředků
- **Správa zátěže**: Omezování rychlosti požadavků a řízení přetížení
- **Monitorování**: Metriky výkonu a kontroly stavu

## 🚀 Produkční nasazení

- **Správa konfigurace**: Nastavení specifická pro prostředí
- **Strategie protokolování**: Strukturované protokolování s korelačními ID
- **Zpracování chyb**: Globální zpracování výjimek se správnou obnovou
- **Monitorování**: Application Insights a čítače výkonu
- **Testování**: Vzory jednotkových, integračních a zátěžových testů

Jste připraveni vytvářet inteligentní agenty podnikové úrovně v .NET? Navrhněme robustní řešení! 🏢✨

## 🚀 Začínáme

Agenti v této ukázce běží v procesu. Pro odvozování modelu volají projektové rozhraní Responses API; nejde o registrované verze agentů ve Foundry. Některé typy Responses a nástrojů jsou v připnutých balíčcích SDK označeny jako experimentální; příklady tato diagnostická upozornění výslovně potlačují.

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Nebo pomocí rozhraní příkazového řádku dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Viz [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) pro úplný kód.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->