# 🔍 Vállalati RAG a Microsoft Foundryval (.NET)

## 📋 Tanulási célok

A Microsoft Agent Framework és egy verziózott Microsoft Foundry-ügynök használata az utazási biztosítással kapcsolatos kérdés megválaszolására a megadott `document.md`.

- Töltse fel a dokumentumot, és várja meg, amíg befejeződik az indexelése egy vektortárban.
- Adjon az ügynöknek a vektortárra korlátozott File Search-eszközt.
- Kérjen hivatkozásokkal ellátott választ. Tegyen fel egy nem kapcsolódó kérdést, és figyelje meg, hogy az ügynök követi-e az elutasításra vonatkozó utasítást.
- A gyakorlat után távolítsa el a feltöltött fájlt, a vektortárat és az ügynökverziót.

## 🎯 Vállalati RAG-architektúra

### A vállalat alapvető összetevői
- **Microsoft Foundry**: Felügyelt vállalati AI-platform biztonsági és megfelelőségi funkciókkal
- **Verziózott ügynökök**: A deklaratív Foundry-ügynökdefiníció a File Search szolgáltatást az aktuális futtatás vektortárához köti
- **Vektortár-kezelés**: Vállalati szintű dokumentumindexelés és -lekérés
- **Identitásintegráció**: Microsoft Entra ID-hitelesítés és szerepköralapú hozzáférés-vezérlés

### .NET-vállalati előnyök
- **Típusbiztonság**: Fordítási idejű ellenőrzés a RAG-műveletekhez és az adatstruktúrákhoz
- **Aszinkron teljesítmény**: Nem blokkoló dokumentumfeldolgozási és keresési műveletek
- **Memóriakezelés**: Nagy dokumentumgyűjtemények erőforrásainak hatékony felhasználása
- **Integrációs minták**: Natív Azure-szolgáltatásintegráció függőséginjektálással

## 🏗️ Műszaki architektúra

### Vállalati RAG-folyamat
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### A .NET alapvető összetevői
- **Azure.AI.Projects**: Hozzon létre egy verziózott ügynököt, és szerezze be a projekthez kötött fájl-, vektortár- és Responses-ügyfeleket.
- **Azure.Identity**: Használja a következőt: `AzureCliCredential` után `az login`.
- **Microsoft Agent Framework**: Alakítsa át a verzióhoz kötött Responses-ügyfelet egy `AIAgent` és tegye fel a kérdést egy `AgentSession`.

## 🔧 Vállalati funkciók és előnyök

A biztonságról, a skálázásról és az üzembe helyezésről szóló részek az alkalmazás továbbfejlesztésével kapcsolatos szempontokat ismertetik, nem a bemutató által megvalósított vezérlőket.

### Biztonság és megfelelőség
- **Microsoft Entra ID-integráció**: Vállalati identitáskezelés és hitelesítés
- **Szerepköralapú hozzáférés**: Részletes engedélyek a dokumentumokhoz való hozzáféréshez és a műveletekhez
- **Adatvédelem**: Bizalmas dokumentumok titkosítása tárolás és továbbítás közben
- **Naplózás**: Átfogó tevékenységkövetés a megfelelőségi követelmények teljesítéséhez

### Teljesítmény és skálázhatóság
- **Kapcsolatkészletezés**: Az Azure-szolgáltatások kapcsolatainak hatékony kezelése
- **Aszinkron feldolgozás**: Nem blokkoló műveletek nagy áteresztőképességű helyzetekhez
- **Gyorsítótárazási stratégiák**: Intelligens gyorsítótárazás a gyakran elért dokumentumokhoz
- **Terheléselosztás**: Elosztott feldolgozás nagyléptékű üzembe helyezésekhez

### Kezelés és monitorozás
- **Állapot-ellenőrzések**: Beépített monitorozás a RAG-rendszer összetevőihez
- **Teljesítménymutatók**: Részletes elemzések a keresés minőségéről és a válaszidőkről
- **Hibakezelés**: Átfogó kivételkezelés újrapróbálkozási szabályokkal
- **Konfigurációkezelés**: Környezetfüggő beállítások ellenőrzéssel

## ⚙️ Előfeltételek és beállítás

Innen futtassa: `05-agentic-rag/code_samples` így a `document.md` feloldódik. Használjon egy C# (.NET Interactive) kernelt a jegyzetfüzethez. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletinek jelölnek; a példák kifejezetten engedélyezik ezeket a diagnosztikai üzeneteket.

**Fejlesztési környezet:**
- .NET 10 SDK vagy újabb
- Visual Studio .NET 10-támogatással vagy VS Code C# bővítménnyel
- Azure-előfizetés Microsoft Foundry-hozzáféréssel

**Szükséges NuGet-csomagok:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Környezet és engedélyek:** Jelentkezzen be a következővel: `az login`. Az identitásának rendelkeznie kell a projektben a következő **Foundry User** szerepkörrel az ügynökverzió létrehozásához és a File Search használatához. Kövesse a [Kurzus beállítása](../../00-course-setup/README.md) útmutatót a projekthozzáférés ellenőrzéséhez. Állítsa be ezeket a rendszerhéj-változókat, vagy helyezze őket egy verziókövetésbe nem vett `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

A telepítésnek támogatnia kell a Responses szolgáltatást és a File Search funkciót. Az alkalmazás csak a megadott `document.md`fájlt tölti fel, megvárja az indexelés befejeződését, majd lekérdezi az általa létrehozott verziót. Megpróbálja törölni ezt a verziót, a vektortárat és a feltöltött fájlt a `finally`mappában. Ha a futtatás megszakad, ellenőrizze, maradtak-e fájlok a projektben.

## 📊 Vállalati RAG-minták

### Dokumentumkezelési minták
- **Tömeges feltöltés**: Nagy dokumentumgyűjtemények hatékony feldolgozása
- **Növekményes frissítések**: Dokumentumok valós idejű hozzáadása és módosítása
- **Verziókezelés**: Dokumentumverziók és változások nyomon követése
- **Metaadat-kezelés**: Gazdag dokumentumattribútumok és taxonómia

### Keresési és lekérési minták
- **Hibrid keresés**: Szemantikus és kulcsszavas keresés kombinálása az optimális eredményekért
- **Szempontok szerinti keresés**: Többdimenziós szűrés és kategorizálás
- **Relevanciahangolás**: Egyéni pontozási algoritmusok az adott szakterület igényeihez
- **Eredmények rangsorolása**: Fejlett rangsorolás üzleti logikával

### Biztonsági minták
- **Dokumentumszintű biztonság**: Részletes hozzáférés-vezérlés dokumentumonként
- **Adatbesorolás**: Automatikus bizalmassági címkézés és védelem
- **Naplózási nyomvonalak**: Valamennyi RAG-művelet átfogó naplózása
- **Adatvédelem**: Személyazonosításra alkalmas adatok észlelése és kitakarása

## 🔒 Vállalati biztonsági funkciók

### Hitelesítés és jogosultságkezelés
`AIProjectClient` az Azure CLI-identitását használja. A projekt szerepkör-hozzárendelései – nem az utasítások a promptban – szabályozzák, hogy ki hozhat létre ügynököket, illetve ki olvashatja a feltöltött fájlokat.

### Adatvédelem
- **Titkosítás**: Végpontok közötti titkosítás a dokumentumokhoz és keresési indexekhez
- **Hozzáférés-vezérlés**: Microsoft Entra ID-integráció a felhasználói és csoportengedélyek kezeléséhez
- **Adattárolási hely**: Az adatok földrajzi helyének szabályozása a megfelelőség érdekében
- **Biztonsági mentés és helyreállítás**: Automatikus biztonsági mentés és katasztrófa utáni helyreállítás

## 📈 Teljesítményoptimalizálás

### Aszinkron feldolgozási minták
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Memóriakezelés
- **Folyamatos adatfolyamú feldolgozás**: Nagy dokumentumok kezelése memóriahasználati problémák nélkül
- **Erőforrás-készletezés**: A költséges erőforrások hatékony újrafelhasználása
- **Szemétgyűjtés**: Optimalizált memóriakiosztási minták
- **Kapcsolatkezelés**: Az Azure-szolgáltatási kapcsolatok életciklusának megfelelő kezelése

### Gyorsítótárazási stratégiák
- **Lekérdezések gyorsítótárazása**: A gyakran végrehajtott keresések gyorsítótárazása
- **Dokumentumok gyorsítótárazása**: Gyakran használt dokumentumok memóriabeli gyorsítótárazása
- **Indexek gyorsítótárazása**: Optimalizált vektorindex-gyorsítótárazás
- **Eredmények gyorsítótárazása**: A létrehozott válaszok intelligens gyorsítótárazása

## 📊 Vállalati felhasználási esetek

### Tudásmenedzsment
- **Vállalati wiki**: Intelligens keresés a vállalati tudásbázisokban
- **Szabályzatok és eljárások**: Automatizált megfelelőségi és eljárási útmutatás
- **Oktatási anyagok**: Intelligens támogatás a tanuláshoz és a fejlődéshez
- **Kutatási adatbázisok**: Tudományos és kutatási cikkeket elemző rendszerek

### Ügyfélszolgálat
- **Ügyfélszolgálati tudásbázis**: Automatizált ügyfélszolgálati válaszok
- **Termékdokumentáció**: Intelligens termékinformáció-lekérés
- **Hibaelhárítási útmutatók**: Kontextusfüggő problémamegoldási segítség
- **GYIK-rendszerek**: Dinamikus GYIK létrehozása dokumentumgyűjteményekből

### Szabályozási megfelelőség
- **Jogi dokumentumok elemzése**: Szerződések és jogi dokumentumok intelligens feldolgozása
- **Megfelelőség monitorozása**: Automatizált szabályozási megfelelőség-ellenőrzés
- **Kockázatértékelés**: Dokumentumalapú kockázatelemzés és jelentéskészítés
- **Audit támogatása**: Intelligens dokumentumfelderítés auditokhoz

## 🚀 Éles üzembe helyezés

### Monitorozás és megfigyelhetőség
- **Application Insights**: Részletes telemetria és teljesítményfigyelés
- **Egyéni metrikák**: Üzletspecifikus KPI-k követése és riasztások
- **Elosztott nyomkövetés**: Kérések végpontok közötti követése a szolgáltatásokon keresztül
- **Állapot-irányítópultok**: A rendszer állapotának és teljesítményének valós idejű megjelenítése

### Skálázhatóság és megbízhatóság
- **Automatikus skálázás**: Automatikus skálázás a terhelés és a teljesítménymutatók alapján
- **Magas rendelkezésre állás**: Többrégiós üzembe helyezés feladatátvételi lehetőségekkel
- **Terheléses tesztelés**: Teljesítmény ellenőrzése vállalati terhelési körülmények között
- **Katasztrófa utáni helyreállítás**: Automatizált biztonsági mentési és helyreállítási eljárások

Készen áll arra, hogy olyan vállalati szintű RAG-rendszereket építsen, amelyek nagy léptékben is képesek bizalmas dokumentumokat kezelni? Tervezzünk intelligens tudásrendszereket a vállalat számára! 🏢📖✨

## Kódmegvalósítás

[Jegyzetfüzetes változat](./05-dotnet-agent-framework.ipynb) · [Fájlszintű alkalmazás](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

A példa futtatása:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Vagy használja közvetlenül a `dotnet run` következőt:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

A kód a következőket mutatja be:

1. **Csomagok telepítése**: Az Azure AI Agents használatához szükséges NuGet-csomagok telepítése
2. **Környezet konfigurálása**: A Microsoft Foundry-végpont és modellbeállítások betöltése
3. **Dokumentum feltöltése**: Dokumentum feltöltése RAG-feldolgozáshoz
4. **Vektortár létrehozása**: Vektortár létrehozása szemantikus kereséshez
5. **Ügynök konfigurálása**: Fájlkeresési képességekkel rendelkező AI-ügynök beállítása
6. **Lekérdezés végrehajtása**: Lekérdezések futtatása a feltöltött dokumentumon

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->