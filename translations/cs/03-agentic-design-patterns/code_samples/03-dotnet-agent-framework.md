# 🎨 Návrhové vzory agentních systémů s Microsoft Foundry (Responses API) (.NET)

## 📋 Cíle výuky

Tento příklad představuje návrhové vzory na podnikové úrovni pro vytváření inteligentních agentů pomocí Microsoft Agent Framework v .NET s integrací Microsoft Foundry (Responses API). Seznámíte se s profesionálními vzory a architektonickými přístupy, díky nimž budou agenti připraveni pro produkční prostředí, snadno udržovatelní a škálovatelní.

### Podnikové návrhové vzory

- 🏭 **Vzorec Factory**: Standardizovaná tvorba agentů s vkládáním závislostí
- 🔧 **Vzorec Builder**: Plynulá konfigurace a nastavení agentů
- 🧵 **Vzory bezpečné pro vlákna**: Správa souběžných konverzací
- 📋 **Vzorec Repository**: Organizovaná správa nástrojů a schopností

## 🎯 Architektonické výhody specifické pro .NET

### Podnikové funkce

- **Silné typování**: Ověřování při kompilaci a podpora IntelliSense
- **Vkládání závislostí**: Integrace vestavěného kontejneru DI
- **Správa konfigurace**: Vzory IConfiguration a Options
- **Async/Await**: Plnohodnotná podpora asynchronního programování

### Vzory připravené pro produkční prostředí

- **Integrace protokolování**: Podpora ILogger a strukturovaného protokolování
- **Kontroly stavu**: Vestavěné monitorování a diagnostika
- **Ověřování konfigurace**: Silné typování s atributy dat
- **Zpracování chyb**: Strukturovaná správa výjimek

## 🔧 Technická architektura

### Základní komponenty .NET

- **Microsoft.Extensions.AI**: Sjednocené abstrakce služeb AI
- **Microsoft.Agents.AI**: Podnikový framework pro orchestraci agentů
- **Microsoft Foundry (Responses API)**: Vzory vysoce výkonného klienta API
- **Systém konfigurace**: Integrace appsettings.json a prostředí

### Implementace návrhových vzorů

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Představené podnikové vzory

### 1. **Vzory pro vytváření**

- **Továrna agentů**: Centralizovaná tvorba agentů s jednotnou konfigurací
- **Vzorec Builder**: Plynulé API pro komplexní konfiguraci agentů
- **Vzorec Singleton**: Sdílené prostředky a správa konfigurace
- **Vkládání závislostí**: Volná provázanost a testovatelnost

### 2. **Behaviorální vzory**

- **Vzorec Strategy**: Zaměnitelné strategie spouštění nástrojů
- **Vzorec Command**: Zapouzdřené operace agentů s možností vrácení a opakování
- **Vzorec Observer**: Správa životního cyklu agentů řízená událostmi
- **Metoda Template**: Standardizované pracovní postupy spouštění agentů

### 3. **Strukturální vzory**

- **Vzorec Adapter**: Integrační vrstva Microsoft Foundry (Responses API)
- **Vzorec Decorator**: Rozšíření schopností agentů
- **Vzorec Facade**: Zjednodušená rozhraní pro interakci s agenty
- **Vzorec Proxy**: Líné načítání a ukládání do mezipaměti pro vyšší výkon

## 📚 Návrhové principy .NET

### Principy SOLID

- **Jedna odpovědnost**: Každá komponenta má jeden jasný účel
- **Otevřenost/uzavřenost**: Rozšiřitelnost bez úprav
- **Liskovova substituce**: Implementace nástrojů založené na rozhraních
- **Oddělení rozhraní**: Úzce zaměřená a soudržná rozhraní
- **Obrácení závislostí**: Závislost na abstrakcích, nikoli na konkrétních implementacích

### Čistá architektura

- **Doménová vrstva**: Základní abstrakce agentů a nástrojů
- **Aplikační vrstva**: Orchestrace agentů a pracovní postupy
- **Infrastrukturní vrstva**: Integrace Microsoft Foundry (Responses API) a externí služby
- **Prezentační vrstva**: Interakce s uživatelem a formátování odpovědí

## 🔒 Podniková hlediska

### Zabezpečení

- **Správa přihlašovacích údajů**: Bezpečné zpracování klíčů API pomocí IConfiguration
- **Ověřování vstupů**: Silné typování a ověřování atributů dat
- **Sanitizace výstupů**: Bezpečné zpracování a filtrování odpovědí
- **Protokolování auditu**: Komplexní sledování operací

### Výkon

- **Asynchronní vzory**: Neblokující operace I/O
- **Sdružování připojení**: Efektivní správa klientů HTTP
- **Ukládání do mezipaměti**: Ukládání odpovědí do mezipaměti pro vyšší výkon
- **Správa prostředků**: Správné vzory uvolňování a čištění prostředků

### Škálovatelnost

- **Bezpečnost vláken**: Podpora souběžného spouštění agentů
- **Sdružování prostředků**: Efektivní využívání prostředků
- **Správa zátěže**: Omezení rychlosti požadavků a zpracování zpětného tlaku
- **Monitorování**: Metriky výkonu a kontroly stavu

## 🚀 Nasazení do produkčního prostředí

- **Správa konfigurace**: Nastavení specifická pro jednotlivá prostředí
- **Strategie protokolování**: Strukturované protokolování s ID korelace
- **Zpracování chyb**: Globální zpracování výjimek se správným obnovením
- **Monitorování**: Application Insights a čítače výkonu
- **Testování**: Vzory pro jednotkové, integrační a zátěžové testy

Jste připraveni vytvářet inteligentní agenty na podnikové úrovni s .NET? Navrhněme něco robustního! 🏢✨

## 🚀 Začínáme

Agenti v tomto příkladu běží v procesu. Pro inferenci modelu volají projektové Responses API; nejde o registrované verze agentů ve Foundry. Verze balíčků SDK jsou pevně připnuté a některé typy Responses a nástrojů označují jako experimentální; příklady výslovně povolují příslušná diagnostická upozornění.

### Požadavky

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo vyšší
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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Nebo pomocí rozhraní příkazového řádku dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Úplný kód najdete v souboru [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->