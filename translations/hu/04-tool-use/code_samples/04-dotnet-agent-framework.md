# 🛠️ Haladó eszközhasználat a Microsoft Foundryval (Responses API) (.NET)

## 📋 Tanulási célok

Ez a jegyzetfüzet bemutatja a vállalati szintű eszközintegrációs mintákat a Microsoft Agent Framework használatával .NET-ben, a Microsoft Foundryval (Responses API). Megtanulod, hogyan építhetsz kifinomult ügynököket több, speciális eszközzel, kihasználva a C# erős típusosságát és a .NET vállalati funkcióit.

### Az elsajátítható haladó eszközfunkciók

- 🔧 **Többeszközös architektúra**: Ügynökök építése több, speciális képességgel
- 🎯 **Típusbiztos eszközvégrehajtás**: A C# fordításkori ellenőrzésének kihasználása
- 📊 **Vállalati eszközminták**: Éles használatra kész eszköztervezés és hibakezelés
- 🔗 **Eszközök összeállítása**: Eszközök kombinálása összetett üzleti munkafolyamatokhoz

## 🎯 A .NET-eszközarchitektúra előnyei

### Vállalati eszközfunkciók

- **Fordításkori ellenőrzés**: Az erős típusosság biztosítja az eszközparaméterek helyességét
- **Függőséginjektálás**: IoC-konténer integrálása az eszközök kezeléséhez
- **Async/Await minták**: Nem blokkoló eszközvégrehajtás megfelelő erőforrás-kezeléssel
- **Strukturált naplózás**: Beépített naplózási integráció az eszközvégrehajtás felügyeletéhez

### Éles használatra kész minták

- **Kivételkezelés**: Átfogó hibakezelés típusos kivételekkel
- **Erőforrás-kezelés**: Megfelelő felszabadítási minták és memóriakezelés
- **Teljesítményfelügyelet**: Beépített metrikák és teljesítményszámlálók
- **Konfigurációkezelés**: Típusbiztos konfiguráció ellenőrzéssel

## 🔧 Műszaki architektúra

### A .NET-eszközök alapvető összetevői

- **Microsoft.Extensions.AI**: Egységes eszközabsztrakciós réteg
- **Microsoft.Agents.AI**: Vállalati szintű eszközvezénylés
- **Microsoft Foundry (Responses API)**: Nagy teljesítményű API-ügyfél kapcsolatpoolozással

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

- **Bemenetellenőrzés**: Erős típusosság adatanotációkkal
- **Átalakítási műveletek**: Típusbiztos adatkonverzió és formázás
- **Üzleti logika**: Tartományspecifikus számítási és elemzési eszközök
- **Kimenetformázás**: Strukturált válaszok létrehozása

### 2. **Integrációs eszközök** 

- **API-csatlakozók**: RESTful szolgáltatások integrációja HttpClienttel
- **Adatbázis-eszközök**: Entity Framework-integráció az adateléréshez
- **Fájlműveletek**: Biztonságos fájlrendszer-műveletek ellenőrzéssel
- **Külső szolgáltatások**: Harmadik féltől származó szolgáltatások integrációs mintái

### 3. **Segédeszközök**

- **Szövegfeldolgozás**: Karakterlánc-manipulációs és -formázási segédprogramok
- **Dátum-/időműveletek**: Kultúrafüggő dátum- és időszámítások
- **Matematikai eszközök**: Precíziós számítások és statisztikai műveletek
- **Ellenőrző eszközök**: Üzleti szabályok ellenőrzése és adatok validálása

Készen állsz arra, hogy .NET-ben nagy teljesítményű, típusbiztos eszközképességekkel rendelkező, vállalati szintű ügynököket építs? Tervezzünk néhány professzionális szintű megoldást! 🏢⚡

## 🚀 Első lépések

Az ebben a példában szereplő ügynökök a folyamaton belül futnak. A modell következtetéseihez a projekt Responses API-ját hívják; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok kísérletinek jelölnek néhány Responses- és eszköztípust; a példák ezekre a diagnosztikákra kifejezetten feliratkoznak.

### Előfeltételek

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb
- Egy [Azure-előfizetés](https://azure.microsoft.com/free/), benne Microsoft Foundry-projekttel és Responses API-t támogató modelltelepítéssel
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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Vagy a dotnet CLI használatával:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

A teljes kódért lásd: [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->