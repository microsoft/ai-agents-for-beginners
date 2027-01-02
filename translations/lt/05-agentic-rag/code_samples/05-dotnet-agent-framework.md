# 🔍 Įmonės RAG su Microsoft Foundry (.NET)

## 📋 Mokymosi tikslai

Naudokite Microsoft Agent Framework ir versijuotą Microsoft Foundry agentą, kad atsakytumėte į kelionių draudimo klausimą pagal pateiktą `document.md`.

- Įkelkite dokumentą ir palaukite, kol jis bus indeksuotas vektorių saugykloje.
- Suteikite agentui File Search įrankį, apribotą šia saugykla.
- Paprašykite atsakymo su nuorodomis į šaltinius. Užduokite nesusijusį klausimą ir patikrinkite, ar agentas laikosi nurodymo atsisakyti atsakyti.
- Baigę pratimą pašalinkite įkeltą failą, saugyklą ir agento versiją.

## 🎯 Įmonės RAG architektūra

### Pagrindiniai įmonės komponentai
- **Microsoft Foundry**: Valdoma įmonės AI platforma su saugos ir atitikties funkcijomis
- **Versijuoti agentai**: Deklaratyvus Foundry agento aprašas susieja File Search su šio paleidimo vektorių saugykla
- **Vektorių saugyklos valdymas**: Įmonės lygio dokumentų indeksavimas ir paieška
- **Tapatybės integravimas**: Microsoft Entra ID autentifikavimas ir vaidmenimis pagrįsta prieigos kontrolė

### .NET nauda įmonėms
- **Tipų sauga**: RAG operacijų ir duomenų struktūrų tikrinimas kompiliavimo metu
- **Asinchroninis našumas**: Neblokuojantis dokumentų apdorojimas ir paieškos operacijos
- **Atminties valdymas**: Efektyvus išteklių naudojimas apdorojant dideles dokumentų kolekcijas
- **Integravimo šablonai**: Savasis Azure paslaugų integravimas naudojant priklausomybių įterpimą

## 🏗️ Techninė architektūra

### Įmonės RAG konvejeris
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Pagrindiniai .NET komponentai
- **Azure.AI.Projects**: Sukurkite versijuotą agentą ir gaukite projektui priskirtus failų, vektorių saugyklos ir Responses klientus.
- **Azure.Identity**: Naudokite `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: Pritaikykite su versija susietą Responses klientą prie `AIAgent` ir užduokite klausimą naudodami `AgentSession`.

## 🔧 Įmonės funkcijos ir privalumai

Saugos, mastelio keitimo ir diegimo skiltyse aptariami aspektai, į kuriuos reikėtų atsižvelgti plečiant šį pavyzdį, o ne demonstracinėje versijoje įgyvendintos kontrolės priemonės.

### Sauga ir atitiktis
- **Microsoft Entra ID integravimas**: Įmonės tapatybių valdymas ir autentifikavimas
- **Vaidmenimis pagrįsta prieiga**: Tiksliai apibrėžti leidimai pasiekti dokumentus ir atlikti operacijas
- **Duomenų apsauga**: Slapto pobūdžio dokumentų šifravimas saugant ir perduodant
- **Audito žurnalai**: Išsamus veiklos sekimas, atitinkantis atitikties reikalavimus

### Našumas ir mastelio keitimas
- **Ryšių telkinys**: Efektyvus Azure paslaugų ryšių valdymas
- **Asinchroninis apdorojimas**: Neblokuojančios operacijos didelio pralaidumo scenarijams
- **Talpyklos strategijos**: Išmanus dažnai pasiekiamų dokumentų kaupimas talpykloje
- **Apkrovos balansavimas**: Paskirstytasis apdorojimas didelio masto diegimams

### Valdymas ir stebėsena
- **Veikimo būsenos patikros**: Integruota RAG sistemos komponentų stebėsena
- **Našumo metrikos**: Išsami paieškos kokybės ir atsakymo trukmės analizė
- **Klaidų apdorojimas**: Išsamus išimčių valdymas su pakartojimo strategijomis
- **Konfigūracijos valdymas**: Aplinkai pritaikyti parametrai su tikrinimu

## ⚙️ Būtinosios sąlygos ir sąranka

Paleiskite iš `05-agentic-rag/code_samples` kad būtų išspręstas `document.md` . Naudokite C# (.NET Interactive) branduolį bloknotui. Prisegtos SDK paketų versijos kai kuriuos Responses ir įrankių tipus žymi kaip eksperimentinius; pavyzdžiuose aiškiai įjungiama šių diagnostikos pranešimų rodymo galimybė.

**Kūrimo aplinka:**
- .NET 10 SDK arba naujesnė versija
- Visual Studio su .NET 10 palaikymu arba VS Code su C# plėtiniu
- Azure prenumerata su prieiga prie Microsoft Foundry

**Būtini NuGet paketai:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Aplinka ir teisės:** Prisijunkite naudodami `az login`. Jūsų tapatybei projektui reikia vaidmens **Foundry User** kad galėtumėte sukurti agento versiją ir naudoti File Search. Vadovaukitės [Kurso sąranka](../../00-course-setup/README.md) ir patikrinkite prieigą prie projekto. Nustatykite šiuos apvalkalo kintamuosius arba įrašykite juos į nesekamą `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Diegimas turi palaikyti Responses ir File Search. Programa įkelia tik pateiktą `document.md`, palaukia, kol indeksavimas bus baigtas, tada pateikia užklausas jos sukurtai versijai. Ji bando ištrinti šią versiją, vektorių saugyklą ir įkeltą failą `finally`. Jei vykdymas nutrūksta, patikrinkite, ar projekte neliko nepanaikintų išteklių.

## 📊 Įmonės RAG šablonai

### Dokumentų valdymo šablonai
- **Masinis įkėlimas**: Efektyvus didelių dokumentų kolekcijų apdorojimas
- **Laipsniškas atnaujinimas**: Dokumentų įtraukimas ir keitimas realiuoju laiku
- **Versijų valdymas**: Dokumentų versijavimas ir pakeitimų sekimas
- **Metaduomenų valdymas**: Išsamūs dokumentų atributai ir taksonomija

### Paieškos ir gavimo šablonai
- **Hibridinė paieška**: Semantinės paieškos ir paieškos pagal raktažodžius derinimas geriausiems rezultatams pasiekti
- **Paieška pagal aspektus**: Daugiamačio filtravimo ir kategorizavimo galimybės
- **Aktualumo derinimas**: Pasirinktiniai vertinimo algoritmai konkrečios srities poreikiams
- **Rezultatų reitingavimas**: Pažangus reitingavimas, integruojant verslo logiką

### Saugos šablonai
- **Dokumento lygmens sauga**: Tiksliai apibrėžta kiekvieno dokumento prieigos kontrolė
- **Duomenų klasifikavimas**: Automatinis slaptumo žymėjimas ir apsauga
- **Audito žurnalai**: Išsamus visų RAG operacijų registravimas
- **Privatumo apsauga**: Asmens duomenų aptikimo ir slėpimo galimybės

## 🔒 Įmonės saugos funkcijos

### Autentifikavimas ir autorizavimas
`AIProjectClient` naudoja jūsų Azure CLI tapatybę. Prieigą agentams kurti ar įkeltiems failams skaityti kontroliuoja projekto vaidmenų priskyrimai, o ne raginimo nurodymai.

### Duomenų apsauga
- **Šifravimas**: Visapusiškas dokumentų ir paieškos indeksų šifravimas
- **Prieigos kontrolė**: Integravimas su Microsoft Entra ID, skirtas naudotojų ir grupių teisėms valdyti
- **Duomenų vieta**: Geografinės duomenų vietos kontrolė, užtikrinanti atitiktį reikalavimams
- **Atsarginis kopijavimas ir atkūrimas**: Automatinio atsarginio kopijavimo ir atkūrimo po avarijų galimybės

## 📈 Našumo optimizavimas

### Asinchroninio apdorojimo šablonai
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Atminties valdymas
- **Srautinis apdorojimas**: Apdorokite didelius dokumentus nesusidurdami su atminties problemomis
- **Išteklių telkiniai**: Efektyvus brangių išteklių pakartotinis naudojimas
- **Šiukšlių surinkimas**: Optimizuoti atminties paskirstymo šablonai
- **Ryšių valdymas**: Tinkamas Azure paslaugų ryšių gyvavimo ciklo valdymas

### Talpyklos strategijos
- **Užklausų talpykla**: Talpykloje saugokite dažnai vykdomų paieškų rezultatus
- **Dokumentų talpykla**: Operatyviojoje atmintyje kaupiami dažnai naudojami dokumentai
- **Indekso talpykla**: Optimizuotas vektorių indekso kaupimas talpykloje
- **Rezultatų talpykla**: Išmanus sugeneruotų atsakymų kaupimas talpykloje

## 📊 Įmonės naudojimo atvejai

### Žinių valdymas
- **Įmonės wiki**: Išmani paieška įmonės žinių bazėse
- **Politika ir procedūros**: Automatizuotos atitikties ir procedūrų gairės
- **Mokymo medžiaga**: Išmani pagalba mokymosi ir tobulėjimo srityje
- **Mokslinių tyrimų duomenų bazės**: Akademinių ir mokslinių straipsnių analizės sistemos

### Klientų aptarnavimas
- **Pagalbos žinių bazė**: Automatizuoti atsakymai klientams
- **Produkto dokumentacija**: Išmanus informacijos apie produktus gavimas
- **Trikčių šalinimo vadovai**: Kontekstinė pagalba sprendžiant problemas
- **DUK sistemos**: Dinaminis DUK generavimas iš dokumentų kolekcijų

### Reguliavimo reikalavimų laikymasis
- **Teisinių dokumentų analizė**: Sutarčių ir teisinių dokumentų analizė
- **Atitikties stebėsena**: Automatizuotas reguliavimo reikalavimų laikymosi tikrinimas
- **Rizikos vertinimas**: Dokumentais pagrįsta rizikos analizė ir ataskaitų teikimas
- **Pagalba atliekant auditą**: Išmani dokumentų paieška auditui

## 🚀 Diegimas gamybinėje aplinkoje

### Stebėsena ir observabilumas
- **Application Insights**: Išsamūs telemetrijos duomenys ir našumo stebėsena
- **Pasirinktinės metrikos**: Konkrečiai veiklai skirtų KPI stebėjimas ir įspėjimai
- **Paskirstytasis sekimas**: Užklausų sekimas nuo pradžios iki pabaigos visose paslaugose
- **Būsenos skydeliai**: Sistemos būsenos ir našumo vizualizavimas realiuoju laiku

### Mastelio keitimas ir patikimumas
- **Automatinis mastelio keitimas**: Automatinis mastelio keitimas pagal apkrovą ir našumo metrikas
- **Aukštas pasiekiamumas**: Diegimas keliuose regionuose su perjungimo į atsarginę sistemą galimybėmis
- **Apkrovos testavimas**: Našumo tikrinimas esant įmonės lygio apkrovoms
- **Atkūrimas po avarijų**: Automatizuotos atsarginio kopijavimo ir atkūrimo procedūros

Pasiruošę kurti įmonės lygio RAG sistemas, galinčias dideliu mastu apdoroti slaptus dokumentus? Kurkime įmonei skirtas išmaniąsias žinių sistemas! 🏢📖✨

## Kodo įgyvendinimas

[Bloknoto versija](./05-dotnet-agent-framework.ipynb) · [Failais pagrįsta programa](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Pavyzdžio paleidimas:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Arba naudokite `dotnet run` tiesiogiai:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kodas demonstruoja:

1. **Paketų diegimas**: Reikiamų NuGet paketų, skirtų Azure AI Agents, diegimas
2. **Aplinkos konfigūravimas**: Microsoft Foundry galinio punkto ir modelio parametrų įkėlimas
3. **Dokumento įkėlimas**: Dokumento įkėlimas RAG apdorojimui
4. **Vektorių saugyklos kūrimas**: Vektorių saugyklos kūrimas semantinei paieškai
5. **Agento konfigūravimas**: AI agento su failų paieškos galimybėmis sąranka
6. **Užklausos vykdymas**: Užklausų vykdymas pagal įkeltą dokumentą

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->