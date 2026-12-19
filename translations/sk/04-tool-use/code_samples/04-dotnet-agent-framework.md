# 🛠️ Pokročilé používanie nástrojov s Microsoft Foundry (Responses API) (.NET)

## 📋 Ciele vzdelávania

Tento zápisník ukazuje vzory integrácie nástrojov na podnikovej úrovni pomocou Microsoft Agent Framework v .NET s Microsoft Foundry (Responses API). Naučíte sa vytvárať sofistikovaných agentov s viacerými špecializovanými nástrojmi a využívať#silné typovanie jazyka C# a podnikové funkcie platformy .NET.

### Pokročilé možnosti nástrojov, ktoré si osvojíte

- 🔧 **Architektúra s viacerými nástrojmi**: Tvorba agentov s viacerými špecializovanými schopnosťami
- 🎯 **Typovo bezpečné vykonávanie nástrojov**: Využitie možností jazyka C#pri validácii počas kompilácie
- 📊 **Podnikové vzory používania nástrojov**: Návrh nástrojov pripravený na produkčné nasadenie a spracovanie chýb
- 🔗 **Kombinovanie nástrojov**: Kombinovanie nástrojov pre komplexné podnikové pracovné postupy

## 🎯 Výhody architektúry nástrojov v .NET

### Podnikové funkcie nástrojov

- **Validácia počas kompilácie**: Silné typovanie zaručuje správnosť parametrov nástrojov
- **Vkladanie závislostí**: Integrácia kontajnera IoC na správu nástrojov
- **Async/Await vzory**: Nezablokujúce vykonávanie nástrojov so správnou správou prostriedkov
- **Štruktúrované zaznamenávanie**: Zabudovaná integrácia zaznamenávania na monitorovanie vykonávania nástrojov

### Vzory pripravené na produkčné nasadenie

- **Spracovanie výnimiek**: Komplexná správa chýb pomocou typovaných výnimiek
- **Správa prostriedkov**: Správne vzory uvoľňovania prostriedkov a správa pamäte
- **Monitorovanie výkonu**: Zabudované metriky a počítadlá výkonu
- **Správa konfigurácie**: Typovo bezpečná konfigurácia s validáciou

## 🔧 Technická architektúra

### Základné komponenty nástrojov .NET

- **Microsoft.Extensions.AI**: Jednotná abstraktná vrstva nástrojov
- **Microsoft.Agents.AI**: Orchestrácia nástrojov na podnikovej úrovni
- **Microsoft Foundry (Responses API)**: Vysokovýkonný klient API s opätovným využívaním pripojení

### Postupnosť vykonávania nástrojov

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

## 🛠️ Kategórie a vzory nástrojov

### 1. **Nástroje na spracovanie údajov**

- **Validácia vstupu**: Silné typovanie pomocou anotácií údajov
- **Transformácie**: Typovo bezpečný prevod a formátovanie údajov
- **Obchodná logika**: Nástroje na výpočty a analýzu špecifické pre danú doménu
- **Formátovanie výstupu**: Generovanie štruktúrovaných odpovedí

### 2. **Integračné nástroje** 

- **Konektory API**: Integrácia služieb RESTful pomocou HttpClient
- **Databázové nástroje**: Integrácia Entity Framework na prístup k údajom
- **Operácie so súbormi**: Zabezpečené operácie so súborovým systémom s validáciou
- **Externé služby**: Vzory integrácie služieb tretích strán

### 3. **Pomocné nástroje**

- **Spracovanie textu**: Pomocné nástroje na manipuláciu s reťazcami a ich formátovanie
- **Dátumové/a časové operácie**: Výpočty dátumov/a času zohľadňujúce kultúrne nastavenia
- **Matematické nástroje**: Presné výpočty a štatistické operácie
- **Validačné nástroje**: Overovanie obchodných pravidiel a údajov

Ste pripravení vytvárať agentov na podnikovej úrovni s výkonnými a typovo bezpečnými nástrojmi v .NET? Navrhnime profesionálne riešenia! 🏢⚡

## 🚀 Začíname

Agenti v tejto ukážke bežia v rámci procesu. Na odvodzovanie výstupov modelu volajú projektové rozhranie Responses API; nejde o registrované verzie agentov v Foundry. Pripnuté balíky SDK označujú niektoré typy Responses a nástrojov ako experimentálne; ukážky tieto diagnostické hlásenia výslovne potláčajú.

### Predpoklady

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novšia verzia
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

Ak chcete spustiť ukážku kódu,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Alebo pomocou rozhrania dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Pozrite si [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) kde nájdete celý kód.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->