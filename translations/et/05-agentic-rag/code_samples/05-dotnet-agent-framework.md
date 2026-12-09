# 🔍 Ettevõtte RAG Microsoft Foundryga (.NET)

## 📋 Õpieesmärgid

Kasutage Microsoft Agent Frameworki ja versioonitud Microsoft Foundry agenti, et vastata reisikindlustuse küsimusele kaasasoleva `document.md`.

- Laadige dokument üles ja oodake, kuni selle indekseerimine vektorisalves lõpeb.
- Andke agendile File Searchi tööriist, mille ulatus on piiratud selle salvega.
- Küsige viidetega vastust. Proovige esitada teemaväline küsimus ja vaadake, kas agent järgib juhist sellest keelduda.
- Pärast harjutust eemaldage üleslaaditud fail, salv ja agendi versioon.

## 🎯 Ettevõtte RAG-arhitektuur

### Ettevõtte põhilised komponendid
- **Microsoft Foundry**: Hallatud ettevõtte tehisintellekti platvorm turvalisuse ja vastavusnõuetega
- **Versioonitud agendid**: Deklaratiivne Foundry agendi määratlus seob File Searchi selle käivituse vektorisalvega
- **Vektorisalve haldus**: Ettevõttetasemel dokumentide indekseerimine ja otsing
- **Identiteediintegratsioon**: Microsoft Entra ID autentimine ja rollipõhine juurdepääsukontroll

### .NETi eelised ettevõtetele
- **Tüübikindlus**: RAG-toimingute ja andmestruktuuride kompileerimisaegne valideerimine
- **Asünkroonne jõudlus**: Mitteblokeeriv dokumentide töötlemine ja otsing
- **Mäluhaldus**: Suurte dokumendikogude ressursside tõhus kasutamine
- **Integratsioonimustrid**: Azure’i teenuste natiivne integreerimine sõltuvussüstiga

## 🏗️ Tehniline arhitektuur

### Ettevõtte RAG-konveier
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Põhilised .NETi komponendid
- **Azure.AI.Projects**: Looge versioonitud agent ning hankige projektipõhised failide, vektorisalve ja Responsesi kliendid.
- **Azure.Identity**: Kasutage `AzureCliCredential` pärast `az login`.
- **Microsoft Agent Framework**: Kohandage versiooniga seotud Responsesi klient `AIAgent` ja esitage küsimus `AgentSession`.

## 🔧 Ettevõtte funktsioonid ja eelised

Turvalisuse, skaleerimise ja juurutamise jaotistes kirjeldatakse selle näidise laiendamisega seotud kaalutlusi, mitte demo rakendatud turvameetmeid.

### Turvalisus ja vastavusnõuded
- **Microsoft Entra ID integratsioon**: Ettevõtte identiteedihaldus ja autentimine
- **Rollipõhine juurdepääs**: Dokumentidele ja toimingutele juurdepääsu üksikasjalikud õigused
- **Andmekaitse**: Tundlike dokumentide krüptimine salvestamisel ja edastamisel
- **Auditilogimine**: Vastavusnõuete täitmiseks vajalik põhjalik tegevuste jälgimine

### Jõudlus ja skaleeritavus
- **Ühenduste ühendamine**: Azure’i teenuste ühenduste tõhus haldamine
- **Asünkroonne töötlemine**: Mitteblokeerivad toimingud suure läbilaskevõimega stsenaariumide jaoks
- **Vahemällu salvestamise strateegiad**: Sageli kasutatavate dokumentide nutikas vahemällu salvestamine
- **Koormuse tasakaalustamine**: Suurte juurutuste hajus töötlemine

### Haldus ja jälgimine
- **Seisundikontrollid**: RAG-süsteemi komponentide sisseehitatud jälgimine
- **Jõudlusmõõdikud**: Üksikasjalik analüütika otsingu kvaliteedi ja vastamisaegade kohta
- **Tõrgete käsitlemine**: Põhjalik erandihaldus korduskatsete reeglitega
- **Konfiguratsiooni haldus**: Keskkonnapõhised valideerimisega sätted

## ⚙️ Eeltingimused ja seadistus

Käivitage asukohast `05-agentic-rag/code_samples` nii et `document.md` laheneks. Kasutage C# (.NET Interactive) tuuma märkmikus. Kinnitatud SDK paketid märgivad osa Responsesi ja tööriistade tüüpe eksperimentaalseteks; näidetes lubatakse vastavad diagnostikateated selgesõnaliselt.

**Arenduskeskkond:**
- .NET 10 SDK või uuem
- Visual Studio .NET 10 toega või VS Code koos C# laiendiga
- Azure’i tellimus, millel on juurdepääs Microsoft Foundryle

**Vajalikud NuGeti paketid:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Keskkond ja õigused:** Logige sisse käsuga `az login`. Teie identiteedil peab olema projektis roll **Foundry User** agendi versiooni loomiseks ja File Searchi kasutamiseks. Järgige juhiseid jaotises [Kursuse seadistamine](../../00-course-setup/README.md) projekti juurdepääsu kontrollimiseks. Määrake need shelli muutujad või lisage need jälgimata faili `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Juurutus peab toetama Responsesi ja File Searchi. Rakendus laadib üles ainult kaasasoleva `document.md`, ootab indekseerimise lõppu ja esitab seejärel päringu loodud versioonile. Rakendus püüab selles kustutada agendi versiooni, vektorisalve ja üleslaaditud faili `finally`. Kui käivitus katkeb, kontrollige, kas projekti jäi kustutamata üksusi.

## 📊 Ettevõtte RAG-mustrid

### Dokumendihalduse mustrid
- **Hulgüleslaadimine**: Suurte dokumendikogude tõhus töötlemine
- **Järk-järguline uuendamine**: Dokumentide lisamine ja muutmine reaalajas
- **Versioonihaldus**: Dokumentide versioonimine ja muudatuste jälgimine
- **Metaandmete haldus**: Rikkalikud dokumendiatribuudid ja taksonoomia

### Otsingu- ja päringumustrid
- **Hübriidotsing**: Semantilise ja märksõnaotsingu ühendamine parimate tulemuste saavutamiseks
- **Tahkotsing**: Mitmemõõtmeline filtreerimine ja kategoriseerimine
- **Asjakohasuse häälestamine**: Domeenipõhiste vajaduste jaoks kohandatud hindamisalgoritmid
- **Tulemuste järjestamine**: Täiustatud järjestamine äriloogika integreerimisega

### Turvamustrid
- **Dokumendipõhine turvalisus**: Iga dokumendi üksikasjalik juurdepääsukontroll
- **Andmete klassifitseerimine**: Tundlikkuse automaatne märgistamine ja kaitsmine
- **Auditijäljed**: Kõigi RAG-toimingute põhjalik logimine
- **Privaatsuse kaitse**: Isikuandmete tuvastamise ja eemaldamise võimalused

## 🔒 Ettevõtte turbefunktsioonid

### Autentimine ja autoriseerimine
`AIProjectClient` kasutab teie Azure CLI identiteeti. Õigused agentide loomiseks ja üleslaaditud failide lugemiseks määratakse projekti rollidega, mitte viipas olevate juhistega.

### Andmekaitse
- **Krüptimine**: Dokumentide ja otsinguindeksite täielik krüptimine
- **Juurdepääsukontrollid**: Microsoft Entra ID integratsioon kasutajate ja rühmade õiguste haldamiseks
- **Andmete asukoht**: Andmete geograafilise asukoha kontroll vastavusnõuete täitmiseks
- **Varundamine ja taaste**: Automaatse varundamise ja avariitaaste võimalused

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
- **Voogedastusega töötlemine**: Töödelge suuri dokumente mäluprobleemideta
- **Ressursside ühendamine**: Kulukate ressursside tõhus korduskasutus
- **Prügikoristus**: Optimeeritud mälujaotuse mustrid
- **Ühenduste haldamine**: Azure’i teenuste ühenduste elutsükli korrektne haldamine

### Vahemällu salvestamise strateegiad
- **Päringute vahemällu salvestamine**: Salvestage sageli käivitatavad otsingud vahemällu
- **Dokumentide vahemällu salvestamine**: Sageli kasutatavate dokumentide mälus vahemällu salvestamine
- **Indeksite vahemällu salvestamine**: Optimeeritud vektorindeksi vahemällu salvestamine
- **Tulemuste vahemällu salvestamine**: Genereeritud vastuste nutikas vahemällu salvestamine

## 📊 Ettevõtte kasutusjuhtumid

### Teadmushaldus
- **Ettevõtte wiki**: Nutikas otsing ettevõtte teadmistebaasides
- **Poliitikad ja protseduurid**: Automatiseeritud juhised vastavusnõuete ja protseduuride kohta
- **Koolitusmaterjalid**: Nutikas abi õppimiseks ja arenguks
- **Teadusuuringute andmebaasid**: Akadeemiliste ja teadusartiklite analüüsi süsteemid

### Klienditugi
- **Klienditoe teadmistebaas**: Klienditeeninduse automatiseeritud vastused
- **Tootedokumentatsioon**: Nutikas tooteteabe otsing
- **Tõrkeotsingu juhendid**: Kontekstipõhine probleemide lahendamise tugi
- **KKK-süsteemid**: KKK dünaamiline koostamine dokumendikogudest

### Regulatiivne vastavus
- **Õigusdokumentide analüüs**: Lepingute ja õigusdokumentide analüüs
- **Vastavuse jälgimine**: Regulatiivsete nõuete automaatne kontrollimine
- **Riskihindamine**: Dokumendipõhine riskianalüüs ja aruandlus
- **Auditi tugi**: Nutikas dokumentide leidmine auditite jaoks

## 🚀 Tootmiskeskkonda juurutamine

### Jälgimine ja vaadeldavus
- **Application Insights**: Üksikasjalik telemeetria ja jõudluse jälgimine
- **Kohandatud mõõdikud**: Ärivaldkonnapõhiste KPI-de jälgimine ja hoiatused
- **Hajus jälitus**: Taotluste jälgimine teenusteüleselt algusest lõpuni
- **Seisundi armatuurlauad**: Süsteemi seisundi ja jõudluse reaalajas visualiseerimine

### Skaleeritavus ja töökindlus
- **Automaatne skaleerimine**: Automaatne skaleerimine koormuse ja jõudlusmõõdikute alusel
- **Kõrge käideldavus**: Mitme regiooniga juurutus tõrkesiirde võimalustega
- **Koormustestimine**: Jõudluse valideerimine ettevõttetasemel koormuse korral
- **Avariitaaste**: Automatiseeritud varundus- ja taasteprotseduurid

Kas olete valmis looma ettevõttetasemel RAG-süsteeme, mis suudavad tundlikke dokumente ulatuslikult töödelda? Projekteerime ettevõtetele nutikaid teadmussüsteeme! 🏢📖✨

## Koodi teostus

[Märkmikuversioon](./05-dotnet-agent-framework.ipynb) · [Failipõhine rakendus](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Näite käivitamiseks:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Või kasutage otse `dotnet run` :

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kood demonstreerib järgmist:

1. **Pakettide installimine**: Azure AI Agentsi jaoks vajalike NuGeti pakettide installimine
2. **Keskkonna konfigureerimine**: Microsoft Foundry lõpp-punkti ja mudeli sätete laadimine
3. **Dokumendi üleslaadimine**: Dokumendi üleslaadimine RAG-töötluseks
4. **Vektorisalve loomine**: Vektorisalve loomine semantiliseks otsinguks
5. **Agendi konfigureerimine**: Failiotsingu võimalustega tehisintellekti agendi seadistamine
6. **Päringu käivitamine**: Üleslaaditud dokumendi kohta päringute tegemine

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->