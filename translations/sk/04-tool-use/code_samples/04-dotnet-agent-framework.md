# 🛠️ Pokročilé používanie nástrojov s Microsoft Foundry (Responses API) (.NET)

## 📋 Ciele vzdelávania

Tento notebook demonštruje vzory integrácie nástrojov na podnikovej úrovni pomocou Microsoft Agent Framework v .NET s Microsoft Foundry (Responses API). Naučíte sa vytvárať sofistikovaných agentov s viacerými špecializovanými nástrojmi a využívať silné typovanie jazyka C# a podnikové funkcie .NET.

### Pokročilé funkcie nástrojov, ktoré si osvojíte

- 🔧 **Architektúra s viacerými nástrojmi**: Vytváranie agentov s viacerými špecializovanými funkciami
- 🎯 **Typovo bezpečné spúšťanie nástrojov**: Využitie validácie jazyka C# pri kompilácii
- 📊 **Vzory podnikových nástrojov**: Návrh nástrojov pripravený na produkčné nasadenie a spracovanie chýb
- 🔗 **Kombinovanie nástrojov**: Kombinovanie nástrojov pre komplexné podnikové pracovné postupy

## 🎯 Výhody architektúry nástrojov .NET

### Funkcie podnikových nástrojov

- **Validácia pri kompilácii**: Silné typovanie zaisťuje správnosť parametrov nástrojov
- **Vkladanie závislostí**: Integrácia kontajnera IoC na správu nástrojov
- **Vzory Async/Await**: Neblokujúce spúšťanie nástrojov so správou prostriedkov
- **Štruktúrované protokolovanie**: Zabudovaná integrácia protokolovania na monitorovanie spúšťania nástrojov

### Vzory pripravené na produkčné nasadenie

- **Spracovanie výnimiek**: Komplexná správa chýb pomocou typovaných výnimiek
- **Správa prostriedkov**: Správne vzory uvoľňovania prostriedkov a správa pamäte
- **Monitorovanie výkonu**: Zabudované metriky a počítadlá výkonu
- **Správa konfigurácie**: Typovo bezpečná konfigurácia s validáciou

## 🔧 Technická architektúra

### Základné komponenty nástrojov .NET

- **Microsoft.Extensions.AI**: Zjednotená abstrakčná vrstva nástrojov
- **Microsoft.Agents.AI**: Orchestrácia nástrojov na podnikovej úrovni
- **Microsoft Foundry (Responses API)**: Vysokovýkonný klient API s fondom pripojení

### Proces spúšťania nástrojov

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

- **Validácia vstupu**: Silné typovanie s anotáciami údajov
- **Transformačné operácie**: Typovo bezpečná konverzia a formátovanie údajov
- **Obchodná logika**: Nástroje na výpočty a analýzy špecifické pre doménu
- **Formátovanie výstupu**: Generovanie štruktúrovaných odpovedí

### 2. **Integračné nástroje** 

- **Konektory API**: Integrácia služieb RESTful pomocou HttpClient
- **Databázové nástroje**: Integrácia Entity Framework na prístup k údajom
- **Operácie so súbormi**: Zabezpečené operácie so súborovým systémom s validáciou
- **Externé služby**: Vzory integrácie služieb tretích strán

### 3. **Pomocné nástroje**

- **Spracovanie textu**: Pomocné nástroje na manipuláciu s reťazcami a ich formátovanie
- **Operácie s dátumom a časom**: Výpočty dátumu a času zohľadňujúce jazykové prostredie
- **Matematické nástroje**: Presné výpočty a štatistické operácie
- **Validačné nástroje**: Validácia obchodných pravidiel a overovanie údajov

Ste pripravení vytvárať agentov na podnikovej úrovni s výkonnými typovo bezpečnými nástrojmi v .NET? Poďme navrhnúť profesionálne riešenia! 🏢⚡

## 🚀 Začíname

Agenti v tejto ukážke sa spúšťajú v procese. Na inferenciu modelu volajú projektové rozhranie Responses API; nejde o verzie agentov zaregistrované vo Foundry. Verzie balíkov SDK s pevne stanovenými číslami označujú niektoré typy Responses a nástrojov ako experimentálne; v príkladoch sa tieto diagnostické hlásenia výslovne potláčajú.

### Požiadavky

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novšia verzia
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

Ak chcete spustiť ukážku kódu,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Alebo pomocou dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Úplný kód nájdete v súbore [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->