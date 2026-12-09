# 🎨 Návrhové vzory agentov s Microsoft Foundry (Responses API) (.NET)

## 📋 Ciele vzdelávania

Tento príklad predstavuje návrhové vzory na podnikovej úrovni na vytváranie inteligentných agentov pomocou Microsoft Agent Framework v .NET s integráciou Microsoft Foundry (Responses API). Naučíte sa profesionálne vzory a architektonické prístupy, vďaka ktorým sú agenti pripravení na produkčné nasadenie, ľahko udržiavateľní a škálovateľní.

### Podnikové návrhové vzory

- 🏭 **Vzor Factory**: Štandardizované vytváranie agentov s vkladaním závislostí
- 🔧 **Vzor Builder**: Plynulá konfigurácia a nastavenie agentov
- 🧵 **Vzory bezpečné pri súbežnom používaní**: Správa súbežných konverzácií
- 📋 **Vzor Repository**: Organizovaná správa nástrojov a funkcií

## 🎯 Architektonické výhody špecifické pre .NET

### Podnikové funkcie

- **Silné typovanie**: Overovanie pri kompilácii a podpora IntelliSense
- **Vkladanie závislostí**: Integrovaná podpora kontajnera DI
- **Správa konfigurácie**: Vzory IConfiguration a Options
- **Async/Await**: Plnohodnotná podpora asynchrónneho programovania

### Vzory pripravené na produkčné nasadenie

- **Integrácia logovania**: Podpora ILogger a štruktúrovaného logovania
- **Kontroly stavu**: Integrované monitorovanie a diagnostika
- **Overovanie konfigurácie**: Silné typovanie s anotáciami údajov
- **Spracovanie chýb**: Štruktúrovaná správa výnimiek

## 🔧 Technická architektúra

### Základné komponenty .NET

- **Microsoft.Extensions.AI**: Zjednotené abstrakcie služieb AI
- **Microsoft.Agents.AI**: Podnikový rámec na orchestráciu agentov
- **Microsoft Foundry (Responses API)**: Vzory vysoko výkonného klienta API
- **Systém konfigurácie**: Integrácia appsettings.json a prostredia

### Implementácia návrhových vzorov

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Predstavené podnikové vzory

### 1. **Tvorivé vzory**

- **Factory agentov**: Centralizované vytváranie agentov s jednotnou konfiguráciou
- **Vzor Builder**: Plynulé API na zložitú konfiguráciu agentov
- **Vzor Singleton**: Zdieľané zdroje a správa konfigurácie
- **Vkladanie závislostí**: Voľná väzba a testovateľnosť

### 2. **Behaviorálne vzory**

- **Vzor Strategy**: Zameniteľné stratégie vykonávania nástrojov
- **Vzor Command**: Zapuzdrené operácie agenta s funkciami späť a znova
- **Vzor Observer**: Správa životného cyklu agenta riadená udalosťami
- **Vzor Template Method**: Štandardizované pracovné postupy vykonávania agentov

### 3. **Štrukturálne vzory**

- **Vzor Adapter**: Integračná vrstva Microsoft Foundry (Responses API)
- **Vzor Decorator**: Rozšírenie možností agenta
- **Vzor Facade**: Zjednodušené rozhrania na interakciu s agentmi
- **Vzor Proxy**: Odložené načítanie a ukladanie do vyrovnávacej pamäte na zvýšenie výkonu

## 📚 Návrhové princípy .NET

### Princípy SOLID

- **Jedna zodpovednosť**: Každý komponent má jeden jasný účel
- **Otvorenosť/zatvorenosť**: Možnosť rozšírenia bez úprav
- **Liskovova substitúcia**: Implementácie nástrojov založené na rozhraniach
- **Oddelenie rozhraní**: Úzko zamerané, súdržné rozhrania
- **Inverzia závislostí**: Závisieť od abstrakcií, nie od konkrétnych implementácií

### Čistá architektúra

- **Doménová vrstva**: Základné abstrakcie agentov a nástrojov
- **Aplikačná vrstva**: Orchestrácia agentov a pracovné postupy
- **Infraštruktúrna vrstva**: Integrácia Microsoft Foundry (Responses API) a externé služby
- **Prezentačná vrstva**: Interakcia s používateľom a formátovanie odpovedí

## 🔒 Podnikové aspekty

### Zabezpečenie

- **Správa poverení**: Bezpečné spracovanie kľúčov API pomocou IConfiguration
- **Overovanie vstupov**: Silné typovanie a overovanie pomocou anotácií údajov
- **Sanitizácia výstupov**: Bezpečné spracovanie a filtrovanie odpovedí
- **Auditné logovanie**: Komplexné sledovanie operácií

### Výkon

- **Asynchrónne vzory**: Neblokujúce operácie I/O
- **Združovanie pripojení**: Efektívna správa klienta HTTP
- **Ukladanie do vyrovnávacej pamäte**: Ukladanie odpovedí do vyrovnávacej pamäte na zvýšenie výkonu
- **Správa zdrojov**: Správne vzory uvoľňovania a čistenia

### Škálovateľnosť

- **Bezpečnosť vlákien**: Podpora súbežného vykonávania agentov
- **Združovanie zdrojov**: Efektívne využívanie zdrojov
- **Správa záťaže**: Obmedzovanie rýchlosti a spracovanie protitlaku
- **Monitorovanie**: Metriky výkonu a kontroly stavu

## 🚀 Produkčné nasadenie

- **Správa konfigurácie**: Nastavenia špecifické pre prostredie
- **Stratégia logovania**: Štruktúrované logovanie s korelačnými ID
- **Spracovanie chýb**: Globálne spracovanie výnimiek so správnou obnovou
- **Monitorovanie**: Application Insights a počítadlá výkonu
- **Testovanie**: Jednotkové testy, integračné testy a vzory záťažového testovania

Ste pripravení vytvárať inteligentných agentov na podnikovej úrovni pomocou .NET? Poďme navrhnúť niečo robustné! 🏢✨

## 🚀 Začíname

Agenti v tejto ukážke bežia v rámci procesu. Na odvodzovanie modelu volajú projektové rozhranie Responses API; nejde o registrované verzie agentov vo Foundry. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; príklady tieto diagnostické upozornenia výslovne povoľujú.

### Predpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo vyššia verzia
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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Alebo pomocou dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Úplný kód nájdete v súbore [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->