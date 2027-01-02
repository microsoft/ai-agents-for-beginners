# 🔍 A Microsoft Agent Framework felfedezése – Alapügynök (.NET)

## 📋 Tanulási célok

Ez a példa a Microsoft Agent Framework alapvető fogalmait mutatja be egy .NET-ben megvalósított alapügynökön keresztül. Megismered az alapvető ágensmintákat, és megtudod, hogyan működnek a mesterséges intelligencián alapuló ügynökök a háttérben a C# és a .NET-ökoszisztéma használatával.

### Amit megismerhetsz

- 🏗️ **Ügynökarchitektúra**: A .NET-ben megvalósított MI-ügynökök alapvető felépítése
- 🛠️ **Eszközintegráció**: Hogyan bővítik az ügynökök a képességeiket külső függvények használatával  
- 💬 **Beszélgetésfolyam**: Többfordulós beszélgetések és kontextus kezelése munkamenet-kezeléssel
- 🔧 **Konfigurációs minták**: Bevált módszerek az ügynökök .NET-beli beállításához és kezeléséhez

## 🎯 Bemutatott kulcsfogalmak

### Az ágenskeretrendszer alapelvei

- **Autonómia**: Hogyan hoznak az ügynökök önálló döntéseket a .NET MI-absztrakcióinak használatával
- **Reaktivitás**: Reagálás a környezet változásaira és a felhasználói bemenetekre
- **Proaktivitás**: Kezdeményezés a célok és a kontextus alapján
- **Társas képesség**: Természetes nyelvű interakció ügynökmunkameneteken keresztül

### Technikai összetevők

- **AIAgent**: Az ügynökök vezérlésének és a beszélgetések kezelésének alapja (.NET)
- **Eszközfüggvények**: Az ügynökképességek bővítése C# metódusokkal és attribútumokkal
- **Microsoft Foundry-integráció**: Nyelvi modellek használata a Microsoft Foundry Responses API-n keresztül
- **Biztonságos konfiguráció**: Végpontok kezelése környezeti változók alapján

## 🔧 Technológiai stack

### Alapvető technológiák

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integráció
- Azure.AI.Projects-ügyfélminták
- Környezeti konfiguráció a folyamat környezetéből

### Ügynökképességek

- Természetes nyelv megértése és létrehozása
- Függvényhívás és eszközhasználat C# attribútumokkal
- Kontextusérzékeny válaszok beszélgetési munkamenetekkel
- Bővíthető architektúra függőséginjektálási mintákkal

## 📚 Keretrendszerek összehasonlítása

Ez a példa bemutatja a Microsoft Agent Framework megközelítését más ágenskeretrendszerekhez képest:

| Funkció | Microsoft Agent Framework | Más keretrendszerek |
|---------|-------------------------|------------------|
| **Integráció** | A Microsoft-ökoszisztémába natívan illeszkedik | Változó kompatibilitás |
| **Egyszerűség** | Átlátható, intuitív API | Gyakran összetett beállítás |
| **Bővíthetőség** | Egyszerű eszközintegráció | Keretrendszerfüggő |
| **Vállalati használatra kész** | Éles környezetre tervezve | Keretrendszerenként változó |

## 🚀 Első lépések

A mintában szereplő ügynökök folyamaton belül futnak. A modell következtetéseihez a projekt Responses API-ját hívják; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérleti jellegűként jelölnek; a példák kifejezetten engedélyezik ezeket a diagnosztikai jelzéseket.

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Vagy a dotnet CLI használatával:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

A teljes kódért lásd: [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) .

## 🎓 Főbb tanulságok

1. **Ügynökarchitektúra**: A Microsoft Agent Framework letisztult, típusbiztos megközelítést kínál MI-ügynökök .NET-beli létrehozásához
2. **Eszközintegráció**: A következővel díszített függvények: `[Description]` attribútumok az ügynök számára elérhető eszközökké válnak
3. **Beszélgetési kontextus**: A munkamenet-kezelés teljes kontextusfigyelem mellett teszi lehetővé a többfordulós beszélgetéseket
4. **Konfigurációkezelés**: A környezeti változók és a biztonságos hitelesítőadat-kezelés követi a .NET bevált gyakorlatait
5. **Microsoft Foundry Responses API**: Az ügynök az Azure.AI.Projects SDK-n keresztül használja a Microsoft Foundry Responses API-t

## 🔗 További források

- [Microsoft Agent Framework dokumentáció](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-k](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->