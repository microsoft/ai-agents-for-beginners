# 🎨 Agentické návrhové vzory s Microsoft Foundry (Responses API) (.NET)

## 📋 Ciele vzdelávania

Tento príklad ukazuje návrhové vzory podnikovej úrovne na vytváranie inteligentných agentov pomocou Microsoft Agent Frameworku v .NET s integráciou Microsoft Foundry (Responses API) . Naučíte sa profesionálne vzory a architektonické prístupy, vďaka ktorým budú agenti pripravení na produkčné nasadenie, ľahko udržiavateľní a škálovateľní.

### Podnikové návrhové vzory

- 🏭 **Továrenský vzor**: Štandardizované vytváranie agentov s vkladaním závislostí
- 🔧 **Vzor Builder**: Plynulá konfigurácia a nastavenie agenta
- 🧵 **Vzory bezpečné pri súbežnom používaní**: Správa súbežných konverzácií
- 📋 **Vzor Repository**: Organizovaná správa nástrojov a schopností

## 🎯 Architektonické výhody špecifické pre .NET

### Podnikové funkcie

- **Statické typovanie**: Validácia pri kompilácii a podpora IntelliSense
- **Vkladanie závislostí**: Integrácia so vstavaným kontajnerom DI
- **Správa konfigurácie**: Vzory IConfiguration a Options
- **Async/Await**: Plnohodnotná podpora asynchrónneho programovania

### Vzory pripravené na produkčné nasadenie

- **Integrácia protokolovania**: Podpora ILogger a štruktúrovaného protokolovania
- **Kontroly stavu**: Vstavané monitorovanie a diagnostika
- **Validácia konfigurácie**: Statické typovanie pomocou anotácií údajov
- **Spracovanie chýb**: Štruktúrovaná správa výnimiek

## 🔧 Technická architektúra

### Základné komponenty .NET

- **Microsoft.Extensions.AI**: Jednotné abstrakcie služieb AI
- **Microsoft.Agents.AI**: Podnikový rámec na orchestráciu agentov
- **Microsoft Foundry (Responses API)**: Vzory vysokovýkonného klienta API
- **Konfiguračný systém**: Integrácia appsettings.json a prostredia

### Implementácia návrhových vzorov

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Predvedené podnikové vzory

### 1. **Tvorivé vzory**

- **Továreň agentov**: Centralizované vytváranie agentov s jednotnou konfiguráciou
- **Vzor Builder**: Plynulé API na komplexnú konfiguráciu agentov
- **Vzor Singleton**: Správa zdieľaných zdrojov a konfigurácie
- **Vkladanie závislostí**: Voľná previazanosť a testovateľnosť

### 2. **Behaviorálne vzory**

- **Vzor Strategy**: Vymeniteľné stratégie vykonávania nástrojov
- **Vzor Command**: Zapuzdrené operácie agenta s možnosťou vrátenia späť/opakovania
- **Vzor Observer**: Správa životného cyklu agenta založená na udalostiach
- **Vzor Template Method**: Štandardizované pracovné postupy vykonávania agenta

### 3. **Štrukturálne vzory**

- **Vzor Adapter**: Microsoft Foundry (Responses API) integračná vrstva
- **Vzor Decorator**: Rozšírenie schopností agenta
- **Vzor Facade**: Zjednodušené rozhrania na interakciu s agentmi
- **Vzor Proxy**: Odložené načítavanie a ukladanie do vyrovnávacej pamäte na zvýšenie výkonu

## 📚 Návrhové princípy .NET

### Princípy SOLID

- **Jedna zodpovednosť**: Každý komponent má jeden jasne vymedzený účel
- **Otvorený/Uzavretý**: Rozšíriteľný bez úprav
- **Liskovovej substitúcie**: Implementácie nástrojov založené na rozhraniach
- **Oddelenie rozhraní**: Úzko zamerané a súdržné rozhrania
- **Obrátenie závislostí**: Závisieť od abstrakcií, nie od konkrétnych implementácií

### Čistá architektúra

- **Doménová vrstva**: Základné abstrakcie agentov a nástrojov
- **Aplikačná vrstva**: Orchestrácia agentov a pracovné postupy
- **Infraštruktúrna vrstva**: Microsoft Foundry (Responses API) integrácia a externé služby
- **Prezentačná vrstva**: Interakcia s používateľom a formátovanie odpovedí

## 🔒 Podnikové aspekty

### Zabezpečenie

- **Správa prihlasovacích údajov**: Bezpečné spracovanie kľúčov API pomocou IConfiguration
- **Validácia vstupov**: Statické typovanie a validácia pomocou anotácií údajov
- **Sanitizácia výstupu**: Zabezpečené spracovanie a filtrovanie odpovedí
- **Protokolovanie auditu**: Komplexné sledovanie operácií

### Výkon

- **Asynchrónne vzory**: Neblokujúce I/O operácie
- **Združovanie pripojení**: Efektívna správa klienta HTTP
- **Ukladanie do vyrovnávacej pamäte**: Ukladanie odpovedí do vyrovnávacej pamäte na zvýšenie výkonu
- **Správa zdrojov**: Správne vzory uvoľňovania a čistenia zdrojov

### Škálovateľnosť

- **Bezpečnosť pri súbežnom používaní**: Podpora súbežného vykonávania agentov
- **Združovanie zdrojov**: Efektívne využívanie zdrojov
- **Správa záťaže**: Obmedzovanie frekvencie požiadaviek a riadenie spätného tlaku
- **Monitorovanie**: Metriky výkonu a kontroly stavu

## 🚀 Produkčné nasadenie

- **Správa konfigurácie**: Nastavenia špecifické pre jednotlivé prostredia
- **Stratégia protokolovania**: Štruktúrované protokolovanie s identifikátormi korelácie
- **Spracovanie chýb**: Globálne spracovanie výnimiek so správnym obnovením po chybe
- **Monitorovanie**: Application Insights a počítadlá výkonu
- **Testovanie**: Vzory jednotkových, integračných a záťažových testov

Ste pripravení vytvárať inteligentných agentov podnikovej úrovne v .NET? Navrhnime robustné riešenie! 🏢✨

## 🚀 Začíname

Agenti v tejto ukážke sa spúšťajú v rámci procesu. Na inferenciu modelu volajú Responses API projektu; nejde o verzie agentov zaregistrované vo Foundry. Niektoré typy Responses a nástrojov sú v pripnutých balíkoch SDK označené ako experimentálne; príklady tieto diagnostické upozornenia výslovne povoľujú.

### Predpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novšia verzia
- Predplatné [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry a nasadeným modelom podporujúcim Responses
- Rozhranie [príkazového riadka Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — prihláste sa pomocou `az login`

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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Alebo pomocou rozhrania príkazového riadka dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Pozrite si [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) celý kód.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->