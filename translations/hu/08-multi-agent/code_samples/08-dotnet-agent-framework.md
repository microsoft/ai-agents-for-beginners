# 🤝 Vállalati többügynökös munkafolyamat-rendszerek (.NET)

## 📋 Tanulási célok

Ez a jegyzetfüzet bemutatja, hogyan építhetők kifinomult, vállalati szintű többügynökös rendszerek a Microsoft Agent Framework használatával .NET-ben, a Microsoft Foundry (Responses API)segítségével. Megtanulod, hogyan hangolj össze több együttműködő, specializált ügynököt strukturált munkafolyamatokon keresztül, kihasználva a .NET vállalati funkcióit az éles használatra kész megoldásokhoz.

**Megvalósítandó vállalati többügynökös képességek:**
- 👥 **Ügynökök együttműködése**: Típusbiztos ügynökkoordináció fordítási idejű ellenőrzéssel
- 🔄 **Munkafolyamatok összehangolása**: Deklaratív munkafolyamat-definíció a .NET aszinkron mintáival
- 🎭 **Szerepkör-specializáció**: Erősen típusos ügynökszemélyiségek és szakterületek
- 🏢 **Vállalati integráció**: Éles használatra kész minták monitorozással és hibakezeléssel

## ⚙️ Előfeltételek és beállítás

A mintában szereplő ügynökök a folyamaton belül futnak. A modellkövetkeztetéshez a projekt Responses API-ját hívják; nem a Foundryben regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletinek jelölnek; a példák kifejezetten engedélyezik ezeket a diagnosztikai jelzéseket.

**Fejlesztői környezet:**
- .NET 10 SDK vagy újabb
- Visual Studio .NET 10-támogatással vagy VS Code C# bővítmény
- Microsoft Foundry-projekt Responses-kompatibilis modelltelepítéssel; jelentkezz be a következővel `az login`

**Szükséges NuGet-csomagok:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Környezeti konfiguráció** (shell-változók vagy egy nem verziókövetett `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kódminta

A lecke teljes, működő kódja a mellékelt C# fájl: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

A minta futtatása:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Vagy a .NET CLI használatával:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Mit mutat be ez a minta

Ez a többügynökös munkafolyamat-rendszer egy szállodai utazási ajánlószolgáltatást hoz létre két specializált ügynökkel:

1. **FrontDesk Agent**: Utazási ügynök, amely program- és helyszínajánlásokat ad
2. **Concierge Agent**: Átnézi az ajánlásokat, hogy azok hiteles, nem turistás élményeket kínáljanak

Az ügynökök egy munkafolyamatban működnek együtt, amelyben:
- A FrontDesk ügynök megkapja a kezdeti utazási kérést
- A Concierge ügynök átnézi és finomítja az ajánlást
- A munkafolyamat valós időben közvetíti a válaszokat

## Főbb fogalmak

### Ügynökkoordináció
A minta a Microsoft Agent Framework használatával megvalósított, fordítási idejű ellenőrzéssel ellátott típusbiztos ügynökkoordinációt mutatja be.

### Munkafolyamatok összehangolása
Deklaratív munkafolyamat-definíciót használ a .NET aszinkron mintáival több ügynök összekapcsolására egy folyamatban.

### Válaszok adatfolyamként
Valós idejű ügynökválasz-adatfolyamot valósít meg aszinkron felsorolhatókkal és eseményvezérelt architektúrával.

### Vállalati integráció
Éles használatra kész mintákat mutat be, többek között:
- Környezeti változók konfigurálása
- Biztonságos hitelesítőadat-kezelés
- Hibakezelés
- Aszinkron eseményfeldolgozás

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->