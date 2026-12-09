# 🔍 Įmonės RAG su Microsoft Foundry (.NET)

## 📋 Mokymosi tikslai

Naudokite Microsoft Agent Framework ir versijuotą Microsoft Foundry agentą, kad atsakytumėte į kelionių draudimo klausimą pagal pateiktą `document.md`.

- Įkelkite dokumentą ir palaukite, kol bus baigtas jo indeksavimas vektorių saugykloje.
- Suteikite agentui File Search įrankį, apribotą šia saugykla.
- Paprašykite atsakymo su citatomis. Pabandykite užduoti nesusijusį klausimą ir patikrinkite, ar agentas laikosi nurodymo atsisakyti atsakyti.
- Atlikę pratimą pašalinkite įkeltą failą, saugyklą ir agento versiją.

## 🎯 Įmonės RAG architektūra

### Pagrindiniai įmonės komponentai
- **Microsoft Foundry**: valdoma įmonės DI platforma su saugumo ir atitikties funkcijomis
- **Versijuoti agentai**: deklaratyvus Foundry agento aprašas susieja File Search su šio vykdymo vektorių saugykla
- **Vektorių saugyklos valdymas**: įmonės lygio dokumentų indeksavimas ir paieška
- **Tapatybės integravimas**: Microsoft Entra ID autentifikavimas ir vaidmenimis pagrįsta prieigos kontrolė

### .NET privalumai įmonėms
- **Tipų sauga**: RAG operacijų ir duomenų struktūrų tikrinimas kompiliavimo metu
- **Asinchroninis našumas**: neblokuojamas dokumentų apdorojimas ir paieškos operacijos
- **Atminties valdymas**: efektyvus išteklių naudojimas dirbant su dideliais dokumentų rinkiniais
- **Integravimo šablonai**: savasis Azure paslaugų integravimas naudojant priklausomybių įterpimą

## 🏗️ Techninė architektūra

### Įmonės RAG konvejeris
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Pagrindiniai .NET komponentai
- **Azure.AI.Projects**: sukurkite versijuotą agentą ir gaukite su projektu susietus failų, vektorių saugyklos ir Responses klientus.
- **Azure.Identity**: naudokite `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: pritaikykite su versija susietą Responses klientą prie `AIAgent` ir užduokite klausimą naudodami `AgentSession`.

## 🔧 Įmonės funkcijos ir privalumai

Saugumo, mastelio keitimo ir diegimo skirsniuose aptariami aspektai, į kuriuos reikėtų atsižvelgti plečiant šį pavyzdį; demonstracinėje versijoje šios kontrolės priemonės neįdiegtos.

### Saugumas ir atitiktis
- **Microsoft Entra ID integravimas**: įmonės tapatybės valdymas ir autentifikavimas
- **Vaidmenimis pagrįsta prieiga**: detalūs dokumentų prieigos ir operacijų leidimai
- **Duomenų apsauga**: saugomų ir perduodamų slaptų dokumentų šifravimas
- **Audito žurnalai**: išsamus veiklos stebėjimas, atitinkantis atitikties reikalavimus

### Našumas ir mastelio keitimas
- **Ryšių telkiniai**: efektyvus ryšių su Azure paslaugomis valdymas
- **Asinchroninis apdorojimas**: neblokuojamos operacijos didelio pralaidumo scenarijams
- **Podėliavimo strategijos**: išmanus dažnai pasiekiamų dokumentų podėliavimas
- **Apkrovos balansavimas**: paskirstytasis apdorojimas didelio masto diegimams

### Valdymas ir stebėsena
- **Sveikatos patikros**: integruota RAG sistemos komponentų stebėsena
- **Našumo metrikos**: išsami paieškos kokybės ir atsakymo laiko analizė
- **Klaidų apdorojimas**: išsamus išimčių valdymas su pakartojimo strategijomis
- **Konfigūracijos valdymas**: konkrečiai aplinkai skirti parametrai su tikrinimu

## ⚙️ Būtinosios sąlygos ir sąranka

Vykdykite iš `05-agentic-rag/code_samples`, kad būtų išspręstas `document.md`. Užrašinei naudokite C# (.NET Interactive) branduolį. Prisegtuose SDK paketuose kai kurie Responses ir įrankių tipai pažymėti kaip eksperimentiniai; pavyzdžiuose šie diagnostiniai pranešimai aiškiai patvirtinami.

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

**Aplinka ir leidimai:** Prisijunkite naudodami `az login`. Kad galėtumėte sukurti agento versiją ir naudoti File Search, jūsų tapatybei projekte turi būti priskirtas **Foundry User** vaidmuo. Vykdykite [Kurso sąrankos](../../00-course-setup/README.md) instrukcijas ir patikrinkite prieigą prie projekto. Nustatykite šiuos apvalkalo kintamuosius arba įrašykite juos į nesekamą `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Diegimas turi palaikyti Responses ir File Search. Programa įkelia tik pateiktą `document.md`, palaukia, kol bus baigtas indeksavimas, ir tada pateikia užklausas savo sukurtai versijai. Ji bando ištrinti šią versiją, vektorių saugyklą ir įkeltą failą naudodama `finally`. Jei vykdymas nutrūksta, patikrinkite, ar projekte neliko šių išteklių.

## 📊 Įmonės RAG šablonai

### Dokumentų valdymo šablonai
- **Masinis įkėlimas**: efektyvus didelių dokumentų rinkinių apdorojimas
- **Laipsniškas atnaujinimas**: dokumentų pridėjimas ir keitimas realiuoju laiku
- **Versijų valdymas**: dokumentų versijavimas ir pakeitimų stebėjimas
- **Metaduomenų valdymas**: išsamūs dokumentų atributai ir taksonomija

### Paieškos ir gavimo šablonai
- **Mišri paieška**: semantinės ir raktažodžių paieškos derinimas siekiant geriausių rezultatų
- **Paieška pagal aspektus**: daugiamatis filtravimas ir skirstymas į kategorijas
- **Atitikties derinimas**: tinkintieji vertinimo algoritmai konkrečios srities poreikiams
- **Rezultatų reitingavimas**: pažangus reitingavimas, integruotas su verslo logika

### Saugumo šablonai
- **Dokumentų lygmens sauga**: detali kiekvieno dokumento prieigos kontrolė
- **Duomenų klasifikavimas**: automatinis slaptumo žymėjimas ir apsauga
- **Audito pėdsakai**: išsamus visų RAG operacijų registravimas
- **Privatumo apsauga**: asmens duomenų aptikimo ir slėpimo galimybės

## 🔒 Įmonės saugumo funkcijos

### Autentifikavimas ir autorizavimas
`AIProjectClient` naudoja jūsų Azure CLI tapatybę. Prieigą prie agentų kūrimo ir įkeltų failų skaitymo kontroliuoja projektui priskirti vaidmenys, o ne raginimo instrukcijos.

### Duomenų apsauga
- **Šifravimas**: visapusiškas dokumentų ir paieškos indeksų šifravimas
- **Prieigos kontrolė**: integravimas su Microsoft Entra ID naudotojų ir grupių leidimams valdyti
- **Duomenų rezidavimas**: geografinės duomenų vietos kontrolė, užtikrinanti atitiktį
- **Atsarginės kopijos ir atkūrimas**: automatinių atsarginių kopijų kūrimo ir atkūrimo po nelaimių galimybės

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
- **Srautinis apdorojimas**: apdorokite didelius dokumentus nesusidurdami su atminties problemomis
- **Išteklių telkiniai**: efektyvus brangių išteklių pakartotinis naudojimas
- **Šiukšlių surinkimas**: optimizuoti atminties paskirstymo šablonai
- **Ryšių valdymas**: tinkamas Azure paslaugų ryšių gyvavimo ciklo valdymas

### Podėliavimo strategijos
- **Užklausų podėliavimas**: dažnai vykdomų paieškų podėliavimas
- **Dokumentų podėliavimas**: dažnai naudojamų dokumentų podėliavimas atmintyje
- **Indeksų podėliavimas**: optimizuotas vektorių indeksų podėliavimas
- **Rezultatų podėliavimas**: išmanus sugeneruotų atsakymų podėliavimas

## 📊 Įmonės naudojimo atvejai

### Žinių valdymas
- **Įmonės vikis**: išmanioji paieška įmonės žinių bazėse
- **Politikos ir procedūros**: automatizuotos atitikties ir procedūrų gairės
- **Mokymo medžiaga**: išmanioji pagalba mokymosi ir tobulėjimo srityje
- **Mokslinių tyrimų duomenų bazės**: akademinių ir mokslinių straipsnių analizės sistemos

### Pagalba klientams
- **Pagalbos žinių bazė**: automatizuoti atsakymai klientų aptarnavimo klausimais
- **Produktų dokumentacija**: išmanus produktų informacijos gavimas
- **Trikčių šalinimo vadovai**: kontekstinė pagalba sprendžiant problemas
- **DUK sistemos**: dinamiškas dažnai užduodamų klausimų generavimas iš dokumentų rinkinių

### Teisės aktų reikalavimų laikymasis
- **Teisinių dokumentų analizė**: sutarčių ir teisinių dokumentų analizė
- **Atitikties stebėsena**: automatizuotas teisės aktų reikalavimų laikymosi tikrinimas
- **Rizikos vertinimas**: dokumentais pagrįsta rizikos analizė ir ataskaitų rengimas
- **Pagalba atliekant auditą**: išmanioji dokumentų paieška auditams

## 🚀 Diegimas gamybinėje aplinkoje

### Stebėsena ir stebimumas
- **Application Insights**: išsami telemetrija ir našumo stebėsena
- **Pasirinktinė metrika**: konkretaus verslo KPI stebėjimas ir įspėjimai
- **Paskirstytasis sekimas**: užklausų sekimas visuose paslaugų sluoksniuose
- **Sveikatos skydeliai**: sistemos būklės ir našumo vizualizavimas realiuoju laiku

### Mastelio keitimas ir patikimumas
- **Automatinis mastelio keitimas**: automatinis mastelio keitimas pagal apkrovą ir našumo metrikas
- **Aukštas pasiekiamumas**: kelių regionų diegimas su perjungimo į atsarginę sistemą galimybėmis
- **Apkrovos testavimas**: našumo tikrinimas esant įmonės masto apkrovai
- **Atkūrimas po nelaimių**: automatinės atsarginių kopijų kūrimo ir atkūrimo procedūros

Pasiruošę kurti įmonės lygio RAG sistemas, galinčias dideliu mastu apdoroti slaptus dokumentus? Kurkime įmonėms skirtas išmaniąsias žinių sistemas! 🏢📖✨

## Kodo įgyvendinimas

[Užrašinės versija](./05-dotnet-agent-framework.ipynb) · [Failais pagrįsta programa](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Norėdami paleisti pavyzdį:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Arba tiesiogiai naudokite `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kode demonstruojama:

1. **Paketų diegimas**: būtinų NuGet paketų, skirtų Azure AI Agents, diegimas
2. **Aplinkos konfigūravimas**: Microsoft Foundry galinio punkto ir modelio parametrų įkėlimas
3. **Dokumento įkėlimas**: dokumento įkėlimas RAG apdorojimui
4. **Vektorių saugyklos kūrimas**: vektorių saugyklos semantinei paieškai kūrimas
5. **Agento konfigūravimas**: DI agento su failų paieškos galimybėmis sąranka
6. **Užklausų vykdymas**: užklausų vykdymas pagal įkeltą dokumentą

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->