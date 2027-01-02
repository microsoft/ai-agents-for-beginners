# 🛠️ Haladó eszközhasználat a Microsoft Foundryval (Responses API) (.NET)

## 📋 Tanulási célok

Ez a jegyzet bemutatja a Microsoft Agent Framework használatával .NET-ben megvalósítható, nagyvállalati szintű eszközintegrációs mintákat a Microsoft Foundryval (Responses API). Megtanulod, hogyan építs összetett, több specializált eszközt használó ügynököket a C#erős típusosságának és a .NET nagyvállalati funkcióinak kihasználásával.

### Elsajátítható haladó eszközképességek

- 🔧 **Többeszközös architektúra**: Több, specializált képességgel rendelkező ügynökök létrehozása
- 🎯 **Típusbiztos eszközvégrehajtás**: A C#fordítási idejű ellenőrzésének kihasználása
- 📊 **Nagyvállalati eszközhasználati minták**: Éles használatra kész eszköztervezés és hibakezelés
- 🔗 **Eszközök kombinálása**: Eszközök kombinálása összetett üzleti munkafolyamatokhoz

## 🎯 A .NET-eszközarchitektúra előnyei

### Nagyvállalati eszközfunkciók

- **Fordítási idejű ellenőrzés**: A szigorú típusosság biztosítja az eszközparaméterek helyességét
- **Függőséginjektálás**: IoC-tároló integrációja az eszközök kezeléséhez
- **Aszinkron/Await-minták**: Nem blokkoló eszközvégrehajtás megfelelő erőforrás-kezeléssel
- **Strukturált naplózás**: Beépített naplózási integráció az eszközvégrehajtás figyeléséhez

### Éles használatra kész minták

- **Kivételkezelés**: Átfogó hibakezelés típusos kivételekkel
- **Erőforrás-kezelés**: Megfelelő felszabadítási minták és memóriakezelés
- **Teljesítményfigyelés**: Beépített metrikák és teljesítményszámlálók
- **Konfigurációkezelés**: Típusbiztos, ellenőrzéssel ellátott konfiguráció

## 🔧 Technikai architektúra

### A .NET-eszközök alapvető összetevői

- **Microsoft.Extensions.AI**: Egységes eszközabsztrakciós réteg
- **Microsoft.Agents.AI**: Nagyvállalati szintű eszköz-vezénylés
- **Microsoft Foundry (Responses API)**: Nagy teljesítményű API-ügyfél kapcsolatkészletezéssel

### Eszközvégrehajtási folyamat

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

## 🛠️ Eszközkategóriák és minták

### 1. **Adatfeldolgozó eszközök**

- **Bemenet-ellenőrzés**: Szigorú típusosság adatokhoz kapcsolódó annotációkkal
- **Átalakítási műveletek**: Típusbiztos adatkonverzió és -formázás
- **Üzleti logika**: Doménspecifikus számítási és elemzési eszközök
- **Kimenet formázása**: Strukturált válaszok létrehozása

### 2. **Integrációs eszközök** 

- **API-csatlakozók**: RESTful szolgáltatások integrációja HttpClient használatával
- **Adatbázis-eszközök**: Entity Framework-integráció az adateléréshez
- **Fájlműveletek**: Biztonságos fájlrendszer-műveletek ellenőrzéssel
- **Külső szolgáltatások**: Harmadik féltől származó szolgáltatások integrációs mintái

### 3. **Segédeszközök**

- **Szövegfeldolgozás**: Szövegmanipulációs és -formázási segédprogramok
- **Dátum/Időműveletek**: Kultúrabeállításokat figyelembe vevő dátum-/és időszámítások
- **Matematikai eszközök**: Precíziós számítások és statisztikai műveletek
- **Ellenőrző eszközök**: Üzleti szabályok ellenőrzése és adatok validálása

Készen állsz nagyvállalati szintű ügynökök építésére hatékony, típusbiztos .NET-eszközökkel? Tervezzünk professzionális megoldásokat! 🏢⚡

## 🚀 Első lépések

A példában szereplő ügynökök folyamaton belül futnak. A projekt Responses API-ját hívják a modellkövetkeztetéshez; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletiként jelölnek; a példák kifejezetten engedélyezik ezeket a diagnosztikai jelzéseket.

### Előfeltételek

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb
- Egy [Azure-előfizetés](https://azure.microsoft.com/free/) Microsoft Foundry-projekttel és Responses-kompatibilis modelltelepítéssel
- Az [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — jelentkezz be ezzel: `az login`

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Vagy a dotnet CLI használatával:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Lásd [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) a teljes kódot.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->