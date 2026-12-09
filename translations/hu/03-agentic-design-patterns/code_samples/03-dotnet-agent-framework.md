# 🎨 Agentikus tervezési minták Microsoft Foundry-val (Responses API) (.NET)

## 📋 Tanulási célok

Ez a példa nagyvállalati szintű tervezési mintákat mutat be intelligens ügynökök Microsoft Agent Framework használatával történő .NET-beli létrehozásához, Microsoft Foundry (Responses API) integrációval. Megismerheti azokat a professzionális mintákat és architekturális megközelítéseket, amelyek éles környezetre alkalmassá, karbantarthatóvá és skálázhatóvá teszik az ügynököket.

### Nagyvállalati tervezési minták

- 🏭 **Factory minta**: Ügynökök szabványosított létrehozása függőséginjektálással
- 🔧 **Builder minta**: Ügynökök konfigurálása és beállítása gördülékeny API-val
- 🧵 **Szálbiztos minták**: Párhuzamos beszélgetéskezelés
- 📋 **Repository minta**: Eszközök és képességek rendszerezett kezelése

## 🎯 A .NET architektúra sajátos előnyei

### Nagyvállalati funkciók

- **Erős típusosság**: Fordításkori ellenőrzés és IntelliSense-támogatás
- **Függőséginjektálás**: Beépített DI-tároló integrációja
- **Konfigurációkezelés**: IConfiguration és Options minták
- **Async/Await**: Elsőrangú támogatás az aszinkron programozáshoz

### Éles környezetre kész minták

- **Naplózási integráció**: ILogger és strukturált naplózási támogatás
- **Állapotellenőrzések**: Beépített felügyelet és diagnosztika
- **Konfiguráció-ellenőrzés**: Erős típusosság adatkiegészítésekkel
- **Hibakezelés**: Strukturált kivételkezelés

## 🔧 Műszaki architektúra

### Alapvető .NET-összetevők

- **Microsoft.Extensions.AI**: Egységesített AI-szolgáltatási absztrakciók
- **Microsoft.Agents.AI**: Nagyvállalati ügynökvezénylési keretrendszer
- **Microsoft Foundry (Responses API)**: Nagy teljesítményű API-kliensminták
- **Konfigurációs rendszer**: appsettings.json és környezeti integráció

### Tervezési minták megvalósítása

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Bemutatott nagyvállalati minták

### 1. **Létrehozási minták**

- **Ügynökgyár**: Ügynökök központi létrehozása egységes konfigurációval
- **Builder minta**: Gördülékeny API összetett ügynökkonfigurációhoz
- **Singleton minta**: Megosztott erőforrások és konfigurációkezelés
- **Függőséginjektálás**: Laza csatolás és tesztelhetőség

### 2. **Viselkedési minták**

- **Strategy minta**: Felcserélhető eszköz-végrehajtási stratégiák
- **Command minta**: Visszavonási és ismétlési lehetőséggel ellátott, beágyazott ügynökműveletek
- **Observer minta**: Eseményvezérelt ügynök-életcikluskezelés
- **Template Method**: Szabványosított ügynök-végrehajtási munkafolyamatok

### 3. **Strukturális minták**

- **Adapter minta**: Microsoft Foundry (Responses API) integrációs réteg
- **Decorator minta**: Az ügynök képességeinek bővítése
- **Facade minta**: Egyszerűsített ügynökinterakciós felületek
- **Proxy minta**: Lusta betöltés és gyorsítótárazás a teljesítményért

## 📚 .NET-tervezési alapelvek

### SOLID-alapelvek

- **Egyszeres felelősség**: Minden összetevőnek egyetlen világos célja van
- **Nyitott/zárt elv**: Módosítás nélkül bővíthető
- **Liskov-helyettesítési elv**: Interfészalapú eszközmegvalósítások
- **Interfészszétválasztás**: Célirányos, összetartó interfészek
- **Függőségmegfordítás**: Absztrakcióktól, ne konkrét megvalósításoktól függjön

### Tiszta architektúra

- **Doménréteg**: Alapvető ügynök- és eszközabsztrakciók
- **Alkalmazási réteg**: Ügynökvezénylés és munkafolyamatok
- **Infrastruktúraréteg**: Microsoft Foundry (Responses API) integrációja és külső szolgáltatások
- **Megjelenítési réteg**: Felhasználói interakció és válaszformázás

## 🔒 Nagyvállalati szempontok

### Biztonság

- **Hitelesítő adatok kezelése**: API-kulcsok biztonságos kezelése IConfiguration használatával
- **Bemenet-ellenőrzés**: Erős típusosság és adatkiegészítés-alapú ellenőrzés
- **Kimenet tisztítása**: Biztonságos válaszfeldolgozás és -szűrés
- **Auditnaplózás**: Átfogó műveletkövetés

### Teljesítmény

- **Aszinkron minták**: Nem blokkoló I/O-műveletek
- **Kapcsolatkészletezés**: Hatékony HTTP-klienskezelés
- **Gyorsítótárazás**: Válaszok gyorsítótárazása a teljesítmény javításáért
- **Erőforrás-kezelés**: Megfelelő felszabadítási és takarítási minták

### Skálázhatóság

- **Szálbiztosság**: Párhuzamos ügynök-végrehajtás támogatása
- **Erőforrás-készletezés**: Hatékony erőforrás-kihasználás
- **Terheléskezelés**: Rátakorlátozás és visszanyomás kezelése
- **Felügyelet**: Teljesítménymutatók és állapotellenőrzések

## 🚀 Éles környezetbe helyezés

- **Konfigurációkezelés**: Környezetspecifikus beállítások
- **Naplózási stratégia**: Strukturált naplózás korrelációs azonosítókkal
- **Hibakezelés**: Globális kivételkezelés megfelelő helyreállítással
- **Felügyelet**: Application Insights és teljesítményszámlálók
- **Tesztelés**: Egységtesztek, integrációs tesztek és terheléstesztelési minták

Készen áll nagyvállalati szintű intelligens ügynökök létrehozására .NET-tel? Tervezzünk valami robusztusat! 🏢✨

## 🚀 Első lépések

A példában szereplő ügynökök a folyamaton belül futnak. Következtetéshez a projekt Responses API-ját hívják meg; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok bizonyos Responses- és eszköztípusokat kísérleti jellegűként jelölnek; a példák ezekhez a diagnosztikai jelzésekhez kifejezetten hozzájárulnak.

### Előfeltételek

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb
- Egy [Azure-előfizetés](https://azure.microsoft.com/free/), benne Microsoft Foundry-projekttel és Responses-kompatibilis modelltelepítéssel
- Az [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — jelentkezzen be ezzel: `az login`

### Szükséges környezeti változók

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

### Mintakód

A kódpélda futtatásához,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Vagy a dotnet CLI használatával:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

A teljes kódért lásd: [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->