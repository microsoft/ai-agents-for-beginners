# 🔍 Ettevõtte RAG Microsoft Foundryga (.NET)

## 📋 Õpieesmärgid

Kasuta Microsoft Agent Frameworki ja versioonitud Microsoft Foundry agenti, et vastata reisikindlustuse küsimusele, kasutades kaasasolevat `document.md`.

- Laadi dokument üles ja oota, kuni selle indekseerimine vektorp poes lõpeb.
- Anna agendile failide otsimise tööriist, mille kasutusala on piiratud selle poega.
- Küsi viidetega vastust. Esita ka teemaväline küsimus, et näha, kas agent järgib juhist vastamisest keelduda.
- Eemalda pärast harjutust üles laaditud fail, pood ja agendi versioon.

## 🎯 Ettevõtte RAG-arhitektuur

### Ettevõtte põhikomponendid
- **Microsoft Foundry**: Hallatav ettevõtte tehisintellekti platvorm turbe- ja vastavusfunktsioonidega
- **Versioonitud agendid**: Deklaratiivne Foundry agendi määratlus seob failide otsingu selle käivituse vektorp poega
- **Vektorp poe haldus**: Ettevõtte tasemel dokumentide indekseerimine ja otsing
- **Identiteediintegratsioon**: Microsoft Entra ID autentimine ja rollipõhine juurdepääsu reguleerimine

### .NET-i eelised ettevõttes
- **Tüübikindlus**: RAG-toimingute ja andmestruktuuride valideerimine kompileerimise ajal
- **Asünkroonne jõudlus**: Dokumentide töötlemine ja otsing ilma blokeerimiseta
- **Mäluhaldus**: Suurte dokumendikogude ressursside tõhus kasutamine
- **Integratsioonimustrid**: Azure'i teenuste loomulik integratsioon sõltuvuste sisestamisega

## 🏗️ Tehniline arhitektuur

### Ettevõtte RAG-konveier
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### .NET-i põhikomponendid
- **Azure.AI.Projects**: Loo versioonitud agent ning hanki projektipõhised failide, vektorp poe ja Responses'i kliendid.
- **Azure.Identity**: Kasuta `AzureCliCredential` järel `az login`.
- **Microsoft Agent Framework**: Kohanda versiooniga seotud Responses'i klienti `AIAgent` ja esita küsimus `AgentSession`.

## 🔧 Ettevõtte funktsioonid ja eelised

Turbe, skaleerimise ja juurutamise jaotistes kirjeldatakse näidise laiendamisega seotud kaalutlusi, mitte demoga rakendatud juhtnuppe.

### Turve ja vastavus
- **Microsoft Entra ID integratsioon**: Ettevõtte identiteedihaldus ja autentimine
- **Rollipõhine juurdepääs**: Dokumentidele juurdepääsu ja toimingute üksikasjalikud õigused
- **Andmekaitse**: Tundlike dokumentide krüpteerimine salvestamisel ja edastamisel
- **Auditilogimine**: Põhjalik tegevuste jälgimine vastavusnõuete täitmiseks

### Jõudlus ja skaleeritavus
- **Ühenduste ühiskasutus**: Azure'i teenuste ühenduste tõhus haldamine
- **Asünkroonne töötlemine**: Toimingud ilma blokeerimiseta suure läbilaskevõimega olukordades
- **Vahemällu salvestamise strateegiad**: Sageli kasutatavate dokumentide nutikas vahemällu salvestamine
- **Koormuse tasakaalustamine**: Hajutatud töötlemine suuremahuliste juurutuste jaoks

### Haldus ja seire
- **Seisundikontrollid**: RAG-süsteemi komponentide sisseehitatud seire
- **Jõudlusmõõdikud**: Üksikasjalik analüütika otsingu kvaliteedi ja vastamisaegade kohta
- **Tõrgete käsitlemine**: Põhjalik erandihaldus korduskatsete reeglitega
- **Konfiguratsioonihaldus**: Keskkonnapõhised sätted koos valideerimisega

## ⚙️ Eeltingimused ja seadistus

Käivita `05-agentic-rag/code_samples` nii, et `document.md` laheneks. Kasuta C# (.NET Interactive) tuuma sülearvutis. Fikseeritud SDK-pakettide mõned Responses'i ja tööriistade tüübid on katsejärgus; näidetes lubatakse nende diagnostikate kasutamine selgesõnaliselt.

**Arenduskeskkond:**
- .NET 10 SDK või uuem
- Visual Studio .NET 10 toega või VS Code C# laiendiga
- Azure'i tellimus, millel on juurdepääs Microsoft Foundryle

**Nõutavad NuGeti paketid:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Keskkond ja õigused:** Logi sisse käsuga `az login`. Sinu identiteedil peab olema projekti **Foundry User** roll, et luua agendi versioon ja kasutada failide otsingut. Järgi juhiseid [Kursuse seadistus](../../00-course-setup/README.md) projekti juurdepääsu kontrollimiseks. Määra need shelli muutujad või lisa need jälgimata `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Juurutus peab toetama Responses'i ja failide otsingut. Rakendus laadib üles ainult kaasasoleva `document.md`, ootab indekseerimise lõppu ja esitab seejärel päringu enda loodud versioonile. See proovib selle versiooni, vektorp poe ja üles laaditud faili kustutada `finally`. Kui käivitus katkeb, kontrolli, kas projekti on jäänud kustutamata üksusi.

## 📊 Ettevõtte RAG-mustrid

### Dokumendihalduse mustrid
- **Hulgilaadimine**: Suurte dokumendikogude tõhus töötlemine
- **Järk-järgulised uuendused**: Dokumentide lisamine ja muutmine reaalajas
- **Versioonihaldus**: Dokumentide versioonimine ja muudatuste jälgimine
- **Metaandmete haldus**: Rikkalikud dokumendiatribuudid ja taksonoomia

### Otsingu- ja päringumustrid
- **Hübriidotsing**: Semantilise ja märksõnaotsingu ühendamine parimate tulemuste saamiseks
- **Tahkotsing**: Mitmemõõtmeline filtreerimine ja kategoriseerimine
- **Asjakohasuse häälestamine**: Kohandatud hindamisalgoritmid valdkonnapõhiste vajaduste jaoks
- **Tulemuste järjestamine**: Täiustatud järjestamine koos äriloogika integreerimisega

### Turbemustrid
- **Dokumenditaseme turve**: Üksikasjalik juurdepääsu reguleerimine iga dokumendi jaoks
- **Andmete klassifitseerimine**: Tundlikkuse automaatne märgistamine ja kaitse
- **Auditijäljed**: Kõigi RAG-toimingute põhjalik logimine
- **Privaatsuse kaitse**: Isikuandmete tuvastamise ja redigeerimise võimalused

## 🔒 Ettevõtte turbefunktsioonid

### Autentimine ja autoriseerimine
`AIProjectClient` kasutab sinu Azure CLI identiteeti. Projektile määratud rollid, mitte viibas olevad juhised, määravad, kes saab agente luua või üles laaditud faile lugeda.

### Andmekaitse
- **Krüpteerimine**: Dokumentide ja otsinguindeksite täielik krüpteerimine
- **Juurdepääsukontrollid**: Microsoft Entra ID integratsioon kasutajate ja rühmade õiguste jaoks
- **Andmete asukoht**: Andmete geograafilise asukoha kontroll vastavusnõuete täitmiseks
- **Varundamine ja taastamine**: Automaatse varundamise ja avariitaaste võimalused

## 📈 Jõudluse optimeerimine

### Asünkroonse töötlemise mustrid
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Mäluhaldus
- **Voogtöötlus**: Suurte dokumentide töötlemine mäluprobleemideta
- **Ressursside ühiskasutus**: Kulukate ressursside tõhus taaskasutamine
- **Prügikoristus**: Optimeeritud mälu eraldamise mustrid
- **Ühenduste haldus**: Azure'i teenuseühenduste elutsükli korrektne haldamine

### Vahemällu salvestamise strateegiad
- **Päringute vahemällu salvestamine**: Sageli käivitatavate otsingute vahemällu salvestamine
- **Dokumentide vahemällu salvestamine**: Kuumade dokumentide vahemällu salvestamine mälus
- **Indeksi vahemällu salvestamine**: Vektorindeksi optimeeritud vahemällu salvestamine
- **Tulemuste vahemällu salvestamine**: Genereeritud vastuste nutikas vahemällu salvestamine

## 📊 Ettevõtte kasutusjuhud

### Teadmushaldus
- **Ettevõtte viki**: Ettevõtte teadmistebaaside nutikas otsing
- **Poliitikad ja protseduurid**: Automatiseeritud juhised vastavuse ja protseduuride kohta
- **Koolitusmaterjalid**: Nutikas tugi õppimiseks ja arendamiseks
- **Teadusandmebaasid**: Akadeemiliste ja teadusartiklite analüüsisüsteemid

### Klienditugi
- **Toe teadmistebaas**: Automatiseeritud klienditeeninduse vastused
- **Tootedokumentatsioon**: Tooteteabe nutikas otsing
- **Tõrkeotsingu juhendid**: Kontekstipõhine probleemide lahendamise tugi
- **KKK-süsteemid**: KKK dünaamiline koostamine dokumendikogudest

### Õigusnormidele vastavus
- **Juriidiliste dokumentide analüüs**: Lepingute ja juriidiliste dokumentide nutikas käsitlemine
- **Vastavuse seire**: Õigusnormidele vastavuse automaatne kontrollimine
- **Riskihindamine**: Dokumentidel põhinev riskianalüüs ja aruandlus
- **Audititugi**: Dokumentide nutikas otsing auditite jaoks

## 🚀 Tootmiskeskkonda juurutamine

### Seire ja jälgitavus
- **Application Insights**: Üksikasjalik telemeetria ja jõudluse seire
- **Kohandatud mõõdikud**: Äripõhiste KPI-de jälgimine ja hoiatuste seadistamine
- **Hajutatud jälitus**: Päringute jälgimine teenuste lõikes algusest lõpuni
- **Seisundi armatuurlauad**: Süsteemi seisundi ja jõudluse visualiseerimine reaalajas

### Skaleeritavus ja töökindlus
- **Automaatne skaleerimine**: Automaatne skaleerimine koormuse ja jõudlusmõõdikute alusel
- **Kõrge käideldavus**: Mitme regiooniga juurutus koos tõrkesiirde võimalustega
- **Koormustestimine**: Jõudluse valideerimine ettevõtte koormustingimustes
- **Avariitaaste**: Automaatsed varundus- ja taasteprotseduurid

Kas oled valmis looma ettevõtte tasemel RAG-süsteeme, mis suudavad tundlikke dokumente suures mahus käsitleda? Kavandame ettevõtte jaoks nutikaid teadmussüsteeme! 🏢📖✨

## Koodi teostus

[Märkmikuvariant](./05-dotnet-agent-framework.ipynb) · [Failipõhine rakendus](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Näite käivitamiseks:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Või kasuta otse `dotnet run` :

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kood demonstreerib järgmist:

1. **Pakettide installimine**: Azure AI Agentsi jaoks vajalike NuGeti pakettide installimine
2. **Keskkonna konfigureerimine**: Microsoft Foundry lõpp-punkti ja mudeli sätete laadimine
3. **Dokumendi üleslaadimine**: Dokumendi üleslaadimine RAG-töötluseks
4. **Vektorp poe loomine**: Vektorp poe loomine semantiliseks otsinguks
5. **Agendi konfigureerimine**: Failide otsimise võimalustega tehisintellekti agendi seadistamine
6. **Päringu käivitamine**: Üles laaditud dokumendile päringute esitamine

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->