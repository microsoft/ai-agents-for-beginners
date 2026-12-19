# 🎨 Agentalapú tervezési minták a Microsoft Foundryval (Responses API) (.NET)

## 📋 Tanulási célok

Ez a példa bemutatja, hogyan használhatók vállalati szintű tervezési minták intelligens ügynökök létrehozásához a Microsoft Agent Framework .NET-verziójával és a Microsoft Foundry (Responses API) integrációjával. Megismerheted azokat a professzionális mintákat és architekturális megközelítéseket, amelyekkel az ügynökök éles környezetben használhatók, karbantarthatók és skálázhatók lesznek.

### Vállalati tervezési minták

- 🏭 **Gyár (Factory) minta**: Ügynökök szabványosított létrehozása függőséginjektálással
- 🔧 **Építő (Builder) minta**: Ügynökök gördülékeny konfigurálása és beállítása
- 🧵 **Szálbiztos minták**: Párhuzamos beszélgetések kezelése
- 📋 **Adattár (Repository) minta**: Eszközök és képességek szervezett kezelése

## 🎯 A .NET-specifikus architekturális előnyök

### Vállalati funkciók

- **Erős típusosság**: Fordításkori ellenőrzés és IntelliSense-támogatás
- **Függőséginjektálás**: Beépített DI-konténerintegráció
- **Konfigurációkezelés**: IConfiguration és Options minták
- **Async/Await**: Elsőrangú támogatás az aszinkron programozáshoz

### Éles használatra kész minták

- **Naplózási integráció**: ILogger- és strukturált naplózási támogatás
- **Állapotellenőrzések**: Beépített monitorozás és diagnosztika
- **Konfiguráció érvényesítése**: Erős típusosság adatanotációkkal
- **Hibakezelés**: Strukturált kivételkezelés

## 🔧 Műszaki architektúra

### A .NET alapvető összetevői

- **Microsoft.Extensions.AI**: Egységes AI-szolgáltatási absztrakciók
- **Microsoft.Agents.AI**: Vállalati ügynökvezénylési keretrendszer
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

## 🏗️ Bemutatott vállalati minták

### 1. **Létrehozási minták**

- **Ügynökgyár**: Ügynökök központosított létrehozása egységes konfigurációval
- **Építő (Builder) minta**: Folyékony API összetett ügynökkonfigurációhoz
- **Singleton minta**: Megosztott erőforrások és konfigurációkezelés
- **Függőséginjektálás**: Laza csatolás és tesztelhetőség

### 2. **Viselkedési minták**

- **Stratégia minta**: Felcserélhető eszköz-végrehajtási stratégiák
- **Parancs minta**: Becsomagolt ügynökműveletek visszavonással/újra végrehajtással
- **Megfigyelő minta**: Eseményvezérelt ügynök-életcikluskezelés
- **Sablonmetódus**: Szabványosított ügynök-végrehajtási munkafolyamatok

### 3. **Strukturális minták**

- **Adapter minta**: Microsoft Foundry (Responses API) integrációs réteg
- **Dekorátor minta**: Az ügynökképességek bővítése
- **Homlokzat (Facade) minta**: Egyszerűsített ügynök-interfészek
- **Proxy minta**: Lusta betöltés és gyorsítótárazás a teljesítmény érdekében

## 📚 .NET-tervezési alapelvek

### SOLID-alapelvek

- **Egyszeres felelősség**: Minden összetevőnek egyértelmű célja van
- **Nyitott/Zárt**: Módosítás nélkül bővíthető
- **Liskov-helyettesítési elv**: Interfészalapú eszközmegvalósítások
- **Interfészszétválasztás**: Szűk fókuszú, összetartó interfészek
- **Függőséginverzió**: Konkrét megvalósítások helyett absztrakcióktól függjön

### Tiszta architektúra

- **Tartományréteg**: Alapvető ügynök- és eszközabsztrakciók
- **Alkalmazásréteg**: Ügynökök vezénylése és munkafolyamatok
- **Infrastruktúraréteg**: Microsoft Foundry (Responses API) integráció és külső szolgáltatások
- **Megjelenítési réteg**: Felhasználói interakció és válaszformázás

## 🔒 Vállalati szempontok

### Biztonság

- **Hitelesítő adatok kezelése**: API-kulcsok biztonságos kezelése IConfiguration használatával
- **Bemenet érvényesítése**: Erős típusosság és adatanotáció-alapú érvényesítés
- **Kimenet tisztítása**: Biztonságos válaszfeldolgozás és -szűrés
- **Naplózás auditálási célokra**: Műveletek átfogó nyomon követése

### Teljesítmény

- **Async minták**: Nem blokkoló I/O műveletek
- **Kapcsolatkészletezés**: Hatékony HTTP-klienskezelés
- **Gyorsítótárazás**: Válaszok gyorsítótárazása a teljesítmény javítása érdekében
- **Erőforrás-kezelés**: Megfelelő felszabadítási és takarítási minták

### Skálázhatóság

- **Szálbiztosság**: Párhuzamos ügynök-végrehajtás támogatása
- **Erőforrás-készletezés**: Hatékony erőforrás-kihasználás
- **Terheléskezelés**: Sebességkorlátozás és visszanyomás kezelése
- **Monitorozás**: Teljesítménymetrikák és állapotellenőrzések

## 🚀 Éles környezetbe telepítés

- **Konfigurációkezelés**: Környezetfüggő beállítások
- **Naplózási stratégia**: Strukturált naplózás korrelációs azonosítókkal
- **Hibakezelés**: Globális kivételkezelés megfelelő helyreállítással
- **Monitorozás**: Application Insights és teljesítményszámlálók
- **Tesztelés**: Egységtesztek, integrációs tesztek és terheléstesztelési minták

Készen állsz vállalati szintű intelligens ügynökök létrehozására .NET-tel? Tervezzünk valami robusztusat! 🏢✨

## 🚀 Első lépések

A mintában szereplő ügynökök a folyamaton belül futnak. Modellkövetkeztetéshez a projekt Responses API-ját hívják; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletinek jelölnek; a példák kifejezetten engedélyezik az ezekhez kapcsolódó diagnosztikát.

### Előfeltételek

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb
- Egy [Azure-előfizetés](https://azure.microsoft.com/free/) Microsoft Foundry-projekttel és Responses-kompatibilis modelltelepítéssel
- Az [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — jelentkezz be a következővel: `az login`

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

A kódpélda futtatásához

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Vagy a dotnet CLI használatával:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Lásd [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) a teljes kódért.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->