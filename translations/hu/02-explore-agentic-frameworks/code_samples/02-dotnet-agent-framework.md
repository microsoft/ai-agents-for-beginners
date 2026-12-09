# 🔍 A Microsoft Agent Framework felfedezése – Alapügynök (.NET)

## 📋 Tanulási célok

Ez a példa a Microsoft Agent Framework alapvető fogalmait mutatja be egy egyszerű .NET-es ügynök megvalósításán keresztül. Megismerheted az alapvető ügynökalapú mintákat, és megértheted, hogyan működnek a háttérben az intelligens ügynökök a C# és a .NET ökoszisztéma használatával.

### Mit fogsz felfedezni?

- 🏗️ **Ügynökarchitektúra**: A .NET-es MI-ügynökök alapvető felépítésének megismerése
- 🛠️ **Eszközintegráció**: Hogyan bővítik az ügynökök képességeiket külső függvények használatával  
- 💬 **Párbeszédfolyamat**: Többfordulós párbeszédek és kontextus kezelése munkamenet-kezeléssel
- 🔧 **Konfigurációs minták**: Ajánlott eljárások az ügynökök .NET-es beállításához és kezeléséhez

## 🎯 Tárgyalt alapfogalmak

### Az ügynökalapú keretrendszerek alapelvei

- **Autonómia**: Hogyan hoznak az ügynökök önálló döntéseket a .NET MI-absztrakcióinak használatával
- **Reaktivitás**: Reagálás a környezet változásaira és a felhasználói bevitelekre
- **Proaktivitás**: Kezdeményezés a célok és a kontextus alapján
- **Társas képesség**: Természetes nyelvű kommunikáció az ügynökmunkameneteken keresztül

### Technikai összetevők

- **AIAgent**: Az ügynökök központi vezérlése és a párbeszédek kezelése (.NET)
- **Eszközfüggvények**: Az ügynökképességek bővítése C#-metódusokkal és attribútumokkal
- **Microsoft Foundry-integráció**: Nyelvi modellek használata a Microsoft Foundry Responses API-n keresztül
- **Biztonságos konfiguráció**: Végpontok kezelése környezeti változók használatával

## 🔧 Technológiai stack

### Alaptechnológiák

- Microsoft Agent Framework (.NET)
- Microsoft Foundry-integráció (Responses API)
- Azure.AI.Projects kliensminták
- Környezeti változókon alapuló konfiguráció a folyamat környezetéből

### Ügynökképességek

- Természetes nyelv megértése és létrehozása
- Függvényhívás és eszközhasználat C#-attribútumokkal
- Kontextusfüggő válaszok párbeszéd-munkamenetekkel
- Bővíthető architektúra függőséginjektálási mintákkal

## 📚 Keretrendszerek összehasonlítása

Ez a példa a Microsoft Agent Framework megközelítését szemlélteti más ügynökalapú keretrendszerekkel összehasonlítva:

| Funkció | Microsoft Agent Framework | Egyéb keretrendszerek |
|---------|-------------------------|------------------|
| **Integráció** | Natív Microsoft-ökoszisztéma | Változó kompatibilitás |
| **Egyszerűség** | Letisztult, intuitív API | Gyakran bonyolult beállítás |
| **Bővíthetőség** | Egyszerű eszközintegráció | Keretrendszertől függ |
| **Vállalati használatra kész** | Éles környezetre készült | Keretrendszerenként változó |

## 🚀 Bevezetés

Ebben a mintában az ügynökök a folyamaton belül futnak. A modellkövetkeztetéshez a projekt Responses API-ját hívják meg; nem a Foundryban regisztrált ügynökverziók. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletiként jelölnek; a példák ezekre a diagnosztikákra kifejezetten feliratkoznak.

### Előfeltételek

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb
- Egy [Azure-előfizetés](https://azure.microsoft.com/free/), amelyhez Microsoft Foundry-projekt és Responses-kompatibilis modelltelepítés tartozik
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

A teljes kódért lásd: [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Legfontosabb tanulságok

1. **Ügynökarchitektúra**: A Microsoft Agent Framework letisztult, típusbiztos módszert kínál MI-ügynökök .NET-ben történő létrehozásához
2. **Eszközintegráció**: A `[Description]` attribútummal megjelölt függvények elérhető eszközökké válnak az ügynök számára
3. **Párbeszédkontextus**: A munkamenet-kezelés lehetővé teszi a teljes kontextust figyelembe vevő, többfordulós párbeszédeket
4. **Konfigurációkezelés**: A környezeti változók és a biztonságos hitelesítőadat-kezelés követi a .NET ajánlott eljárásait
5. **Microsoft Foundry Responses API**: Az ügynök az Azure.AI.Projects SDK-n keresztül használja a Microsoft Foundry Responses API-t

## 🔗 További források

- [A Microsoft Agent Framework dokumentációja](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-k](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-es egyfájlos alkalmazások](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->