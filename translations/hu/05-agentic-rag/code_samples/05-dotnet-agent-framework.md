# 🔍 Vállalati RAG a Microsoft Foundry használatával (.NET)

## 📋 Tanulási célok

A Microsoft Agent Framework és egy verziózott Microsoft Foundry-ügynök használatával válaszoljon a megadott `document.md`-ban szereplő utasításra vonatkozó utasbiztosítási kérdésre.

- Töltse fel a dokumentumot, és várja meg, amíg befejeződik az indexelése egy vektortárolóban.
- Adjon az ügynöknek az adott tárolóra korlátozott File Search eszközt.
- Kérjen hivatkozásokkal ellátott választ. Tegyen fel egy nem kapcsolódó kérdést is, hogy lássa, követi-e az ügynök az utasítást, hogy utasítsa vissza a választ.
- A gyakorlat után távolítsa el a feltöltött fájlt, a tárolót és az ügynökverziót.

## 🎯 Vállalati RAG-architektúra

### Alapvető vállalati összetevők
- **Microsoft Foundry**: Felügyelt vállalati AI-platform biztonsági és megfelelőségi funkciókkal
- **Verziózott ügynökök**: A deklaratív Foundry-ügynökdefiníció ehhez a futtatáshoz tartozó vektortárolóhoz köti a File Search funkciót
- **Vektortárolók kezelése**: Vállalati szintű dokumentumindexelés és -visszakeresés
- **Identitásintegráció**: Microsoft Entra ID-hitelesítés és szerepköralapú hozzáférés-vezérlés

### A .NET vállalati előnyei
- **Típusbiztonság**: Fordítási idejű ellenőrzés a RAG-műveletekhez és adatstruktúrákhoz
- **Aszinkron teljesítmény**: Nem blokkoló dokumentumfeldolgozási és keresési műveletek
- **Memóriakezelés**: Hatékony erőforrás-kihasználás nagyméretű dokumentumgyűjtemények esetén
- **Integrációs minták**: Natív Azure-szolgáltatásintegráció függőséginjektálással

## 🏗️ Technikai architektúra

### Vállalati RAG-folyamat
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Alapvető .NET-összetevők
- **Azure.AI.Projects**: Verziózott ügynök létrehozása és a projekthez kötött fájl-, vektortároló- és Responses-ügyfelek lekérése.
- **Azure.Identity**: Használja a `AzureCliCredential` értéket a `az login` után.
- **Microsoft Agent Framework**: A verzióhoz kötött Responses-ügyfél átalakítása `AIAgent` típusúvá, majd a kérdés feltevése egy `AgentSession` példányban.

## 🔧 Vállalati funkciók és előnyök

A biztonságról, skálázásról és üzembe helyezésről szóló szakaszok a minta továbbfejlesztésével kapcsolatos szempontokat ismertetik, nem pedig a bemutatóban megvalósított vezérlőket.

### Biztonság és megfelelőség
- **Microsoft Entra ID-integráció**: Vállalati identitáskezelés és -hitelesítés
- **Szerepköralapú hozzáférés**: Részletes jogosultságok a dokumentumokhoz való hozzáféréshez és a műveletekhez
- **Adatvédelem**: Az érzékeny dokumentumok titkosítása tárolás és továbbítás közben
- **Naplózás**: Átfogó tevékenységkövetés a megfelelőségi követelmények teljesítéséhez

### Teljesítmény és skálázhatóság
- **Kapcsolatkezelés**: Az Azure-szolgáltatások kapcsolatainak hatékony kezelése
- **Aszinkron feldolgozás**: Nem blokkoló műveletek nagy áteresztőképességű helyzetekben
- **Gyorsítótárazási stratégiák**: Gyakran használt dokumentumok intelligens gyorsítótárazása
- **Terheléselosztás**: Elosztott feldolgozás nagyméretű üzembe helyezéseknél

### Kezelés és monitorozás
- **Állapotellenőrzések**: Beépített monitorozás a RAG-rendszer összetevőihez
- **Teljesítménymutatók**: Részletes elemzések a keresés minőségéről és a válaszidőkről
- **Hibakezelés**: Átfogó kivételkezelés újrapróbálkozási szabályzatokkal
- **Konfigurációkezelés**: Környezetenkénti beállítások ellenőrzéssel

## ⚙️ Előfeltételek és beállítás

Futtassa a `05-agentic-rag/code_samples` könyvtárból, hogy a `document.md` feloldható legyen. A jegyzetfüzethez C#- ( .NET Interactive-) kernelt használjon. A rögzített SDK-csomagok egyes Responses- és eszköztípusokat kísérletinek jelölnek; a példák kifejezetten engedélyezik ezeket a diagnosztikai üzeneteket.

**Fejlesztői környezet:**
- .NET 10 SDK vagy újabb
- Visual Studio .NET 10-támogatással vagy VS Code C#-bővítménnyel
- Azure-előfizetés Microsoft Foundry-hozzáféréssel

**Szükséges NuGet-csomagok:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Környezet és jogosultságok:** Jelentkezzen be a `az login` használatával. Az identitásának **Foundry User** szerepkörre van szüksége a projekten az ügynökverzió létrehozásához és a File Search használatához. A projekt-hozzáférés ellenőrzéséhez kövesse a [Kurzus beállítása](../../00-course-setup/README.md) útmutatót. Állítsa be ezeket a shell-változókat, vagy helyezze el őket egy nem verziókövetett `.env` fájlban:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Az üzembe helyezésnek támogatnia kell a Responses és a File Search funkciót. Az alkalmazás csak a megadott `document.md` fájlt tölti fel, megvárja az indexelést, majd lekérdezi az általa létrehozott verziót. Megpróbálja törölni ezt a verziót, a vektortárolót és a feltöltött fájlt a `finally` során. Ha a futtatás megszakad, ellenőrizze, hogy maradtak-e elemek a projektben.

## 📊 Vállalati RAG-minták

### Dokumentumkezelési minták
- **Tömeges feltöltés**: Nagy dokumentumgyűjtemények hatékony feldolgozása
- **Növekményes frissítések**: Dokumentumok valós idejű hozzáadása és módosítása
- **Verziókezelés**: Dokumentumverziók kezelése és a változások nyomon követése
- **Metaadat-kezelés**: Részletes dokumentumattribútumok és taxonómia

### Keresési és visszakeresési minták
- **Hibrid keresés**: Szemantikus és kulcsszavas keresés kombinálása az optimális eredményekért
- **Szempontok szerinti keresés**: Többdimenziós szűrés és kategorizálás
- **Relevanciahangolás**: Egyedi pontozási algoritmusok a szakterület-specifikus igényekhez
- **Eredmények rangsorolása**: Fejlett rangsorolás üzleti logika integrálásával

### Biztonsági minták
- **Dokumentumszintű biztonság**: Részletes hozzáférés-vezérlés dokumentumonként
- **Adatbesorolás**: Automatikus érzékenységi címkézés és védelem
- **Naplózási nyomvonalak**: Minden RAG-művelet átfogó naplózása
- **Adatvédelem**: Személyes adatok észlelése és kitakarása

## 🔒 Vállalati biztonsági funkciók

### Hitelesítés és engedélyezés
`AIProjectClient` az Azure CLI-identitását használja. A projekt szerepkör-hozzárendelései szabályozzák, hogy ki hozhat létre ügynököket vagy olvashatja a feltöltött fájlokat, nem pedig a promptban szereplő utasítások.

### Adatvédelem
- **Titkosítás**: Végpontok közötti titkosítás a dokumentumok és keresési indexek esetén
- **Hozzáférés-vezérlés**: Integráció a Microsoft Entra ID-val a felhasználói és csoportos jogosultságok kezeléséhez
- **Adattárolási hely**: Földrajzi alapú adattárolás-szabályozás a megfelelőség érdekében
- **Biztonsági mentés és helyreállítás**: Automatikus biztonsági mentési és katasztrófa-helyreállítási lehetőségek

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
- **Folyamfeldolgozás**: Nagy dokumentumok kezelése memóriaproblémák nélkül
- **Erőforrás-készletezés**: Költséges erőforrások hatékony újrafelhasználása
- **Szemétgyűjtés**: Optimalizált memóriakiosztási minták
- **Kapcsolatkezelés**: Az Azure-szolgáltatások kapcsolatainak megfelelő életciklus-kezelése

### Gyorsítótárazási stratégiák
- **Lekérdezések gyorsítótárazása**: Gyakran futtatott keresések gyorsítótárazása
- **Dokumentumok gyorsítótárazása**: Gyakran használt dokumentumok memóriabeli gyorsítótárazása
- **Indexek gyorsítótárazása**: Vektorindexek optimalizált gyorsítótárazása
- **Eredmények gyorsítótárazása**: Létrehozott válaszok intelligens gyorsítótárazása

## 📊 Vállalati felhasználási esetek

### Tudásmenedzsment
- **Vállalati wiki**: Intelligens keresés a vállalati tudásbázisokban
- **Szabályzatok és eljárások**: Automatizált megfelelőségi és eljárási útmutatás
- **Oktatási anyagok**: Intelligens segítségnyújtás a tanuláshoz és fejlődéshez
- **Kutatási adatbázisok**: Tudományos és kutatási publikációkat elemző rendszerek

### Ügyféltámogatás
- **Ügyféltámogatási tudásbázis**: Automatizált ügyfélszolgálati válaszok
- **Termékdokumentáció**: Intelligens termékinformáció-visszakeresés
- **Hibaelhárítási útmutatók**: Kontextusfüggő segítségnyújtás a problémamegoldáshoz
- **GYIK-rendszerek**: Dinamikus GYIK létrehozása dokumentumgyűjteményekből

### Szabályozási megfelelőség
- **Jogi dokumentumok elemzése**: Szerződések és jogi dokumentumok intelligens feldolgozása
- **Megfelelőség monitorozása**: Automatizált szabályozási megfelelőség-ellenőrzés
- **Kockázatértékelés**: Dokumentumalapú kockázatelemzés és jelentéskészítés
- **Auditálás támogatása**: Intelligens dokumentumfelderítés az auditokhoz

## 🚀 Éles környezetbe történő üzembe helyezés

### Monitorozás és megfigyelhetőség
- **Application Insights**: Részletes telemetria és teljesítmény-monitorozás
- **Egyéni metrikák**: Üzletspecifikus KPI-k követése és riasztások
- **Elosztott nyomkövetés**: Kérések végpontok közötti nyomon követése a szolgáltatások között
- **Állapot-irányítópultok**: A rendszer állapotának és teljesítményének valós idejű megjelenítése

### Skálázhatóság és megbízhatóság
- **Automatikus skálázás**: Automatikus skálázás a terhelés és a teljesítménymutatók alapján
- **Magas rendelkezésre állás**: Több régióra kiterjedő üzembe helyezés feladatátvételi lehetőséggel
- **Terheléses tesztelés**: Teljesítmény-ellenőrzés vállalati terhelési feltételek mellett
- **Katasztrófa utáni helyreállítás**: Automatizált biztonsági mentési és helyreállítási eljárások

Készen áll olyan vállalati szintű RAG-rendszerek építésére, amelyek nagy léptékben is képesek érzékeny dokumentumokat kezelni? Tervezzünk intelligens tudásrendszereket vállalatok számára! 🏢📖✨

## Kódmegvalósítás

[Jegyzetfüzetes kiadás](./05-dotnet-agent-framework.ipynb) · [Fájlalapú alkalmazás](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

A példa futtatásához:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Vagy használja közvetlenül a `dotnet run` értéket:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

A kód a következőket mutatja be:

1. **Csomagtelepítés**: Az Azure AI Agents számára szükséges NuGet-csomagok telepítése
2. **Környezet konfigurálása**: A Microsoft Foundry-végpont és modellbeállítások betöltése
3. **Dokumentumfeltöltés**: Dokumentum feltöltése RAG-feldolgozáshoz
4. **Vektortároló létrehozása**: Vektortároló létrehozása szemantikus kereséshez
5. **Ügynök konfigurálása**: Fájlkeresési képességekkel rendelkező AI-ügynök beállítása
6. **Lekérdezések végrehajtása**: Lekérdezések futtatása a feltöltött dokumentumon

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->