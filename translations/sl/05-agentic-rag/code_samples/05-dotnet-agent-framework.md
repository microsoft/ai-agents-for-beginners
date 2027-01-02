# 🔍 Enterprise RAG z Microsoft Foundry (.NET)

## 📋 Učni cilji

Uporabite Microsoft Agent Framework in različico agenta Microsoft Foundry, da odgovorite na vprašanje o potovalnem zavarovanju na podlagi priloženega `document.md`.

- Naložite dokument in počakajte, da se indeksiranje v vektorski shrambi zaključi.
- Agentu dodelite orodje File Search, omejeno na to shrambo.
- Zahtevajte odgovor z navedbami virov. Poskusite z nepovezanim vprašanjem in preverite, ali agent upošteva navodilo, naj odgovori, da ne more pomagati.
- Po vaji odstranite naloženo datoteko, shrambo in različico agenta.

## 🎯 Arhitektura RAG za podjetja

### Osrednje komponente za podjetja
- **Microsoft Foundry**: Upravljana platforma umetne inteligence za podjetja z varnostjo in skladnostjo
- **Različice agentov**: Deklarativna definicija agenta Foundry poveže File Search z vektorsko shrambo tega zagona
- **Upravljanje vektorskih shramb**: Indeksiranje in pridobivanje dokumentov na ravni podjetja
- **Integracija identitete**: Preverjanje pristnosti Microsoft Entra ID in nadzor dostopa na podlagi vlog

### Prednosti .NET za podjetja
- **Preverjanje tipov**: Preverjanje operacij RAG in podatkovnih struktur med prevajanjem
- **Asinhrona zmogljivost**: Nezaviralna obdelava dokumentov in operacije iskanja
- **Upravljanje pomnilnika**: Učinkovita uporaba virov za velike zbirke dokumentov
- **Vzorci integracije**: Izvorna integracija s storitvami Azure prek vstavljanja odvisnosti

## 🏗️ Tehnična arhitektura

### Cevovod RAG za podjetja
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Osrednje komponente .NET
- **Azure.AI.Projects**: Ustvarite različico agenta in pridobite odjemalce za datoteke, vektorske shrambe in Responses, omejene na projekt.
- **Azure.Identity**: Uporabite `AzureCliCredential` za `az login`.
- **Microsoft Agent Framework**: Prilagodite odjemalca Responses, vezanega na različico, v `AIAgent` in zastavite vprašanje v `AgentSession`.

## 🔧 Funkcije in prednosti za podjetja

Razdelki o varnosti, razširljivosti in uvajanju opisujejo vidike razširitve tega vzorca, ne pa kontrol, ki jih demonstracija dejansko izvaja.

### Varnost in skladnost
- **Integracija s storitvijo Microsoft Entra ID**: Upravljanje identitet in preverjanje pristnosti za podjetja
- **Dostop na podlagi vlog**: Natančno določena dovoljenja za dostop do dokumentov in operacije
- **Zaščita podatkov**: Šifriranje občutljivih dokumentov v mirovanju in med prenosom
- **Dnevniško beleženje revizij**: Celovito sledenje dejavnosti za izpolnjevanje zahtev glede skladnosti

### Zmogljivost in razširljivost
- **Združevanje povezav**: Učinkovito upravljanje povezav s storitvami Azure
- **Asinhrona obdelava**: Nezaviralne operacije za scenarije z visoko prepustnostjo
- **Strategije predpomnjenja**: Inteligentno predpomnjenje pogosto dostopnih dokumentov
- **Izravnavanje obremenitve**: Porazdeljena obdelava za uvajanja velikega obsega

### Upravljanje in spremljanje
- **Preverjanja stanja**: Vgrajeno spremljanje komponent sistema RAG
- **Meritve zmogljivosti**: Podrobna analitika kakovosti iskanja in odzivnih časov
- **Obravnava napak**: Celovito upravljanje izjem s pravilniki za ponovne poskuse
- **Upravljanje konfiguracije**: Nastavitve za posamezna okolja s preverjanjem veljavnosti

## ⚙️ Pogoji in nastavitev

Zaženite iz `05-agentic-rag/code_samples` tako da se `document.md` razreši. Uporabite jedro C# (.NET Interactive) za beležnico. Pripeti paketi SDK nekatere vrste Responses in orodij označujejo kot poskusne; primeri te diagnostike izrecno dovolijo.

**Razvojno okolje:**
- .NET 10 SDK ali novejši
- Visual Studio s podporo za .NET 10 ali VS Code z razširitvijo C# razširitev
- Naročnina Azure z dostopom do Microsoft Foundry

**Zahtevani paketi NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Okolje in dovoljenja:** Prijavite se z uporabo `az login`. Vaša identiteta potrebuje vlogo **Foundry User** v projektu, da lahko ustvarite različico agenta in uporabljate File Search. Sledite navodilom v razdelku [Nastavitev tečaja](../../00-course-setup/README.md) in preverite dostop do projekta. Nastavite te spremenljivke lupine ali jih shranite v datoteko, ki ni vključena v sledenje `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Uvajanje mora podpirati Responses in File Search. Aplikacija naloži samo priloženi dokument `document.md`, počaka na indeksiranje in nato poizveduje različico, ki jo je ustvarila. Poskuša izbrisati to različico, vektorsko shrambo in naloženo datoteko v `finally`. Če se izvajanje prekine, preverite, ali so v projektu ostali kakšni elementi.

## 📊 Vzorci RAG za podjetja

### Vzorci upravljanja dokumentov
- **Množično nalaganje**: Učinkovita obdelava velikih zbirk dokumentov
- **Postopne posodobitve**: Dodajanje in spreminjanje dokumentov v realnem času
- **Nadzor različic**: Različice dokumentov in sledenje spremembam
- **Upravljanje metapodatkov**: Bogati atributi dokumentov in taksonomija

### Vzorci iskanja in pridobivanja
- **Hibridno iskanje**: Združevanje semantičnega iskanja in iskanja po ključnih besedah za optimalne rezultate
- **Fasetno iskanje**: Večdimenzionalno filtriranje in kategorizacija
- **Prilagajanje relevantnosti**: Prilagojeni algoritmi točkovanja za potrebe posameznih področij
- **Razvrščanje rezultatov**: Napredno razvrščanje z integracijo poslovne logike

### Varnostni vzorci
- **Varnost na ravni dokumentov**: Natančno določen nadzor dostopa za vsak dokument posebej
- **Razvrščanje podatkov**: Samodejno označevanje občutljivosti in zaščita
- **Revizijske sledi**: Celovito beleženje vseh operacij RAG
- **Varstvo zasebnosti**: Zmožnosti zaznavanja in odstranjevanja osebnih podatkov

## 🔒 Varnostne funkcije za podjetja

### Preverjanje pristnosti in avtorizacija
`AIProjectClient` uporablja vašo identiteto Azure CLI. Dostop do ustvarjanja agentov ali branja naloženih datotek določajo dodelitve vlog v projektu, ne navodila v pozivu.

### Zaščita podatkov
- **Šifriranje**: Celovito šifriranje dokumentov in iskalnih indeksov
- **Nadzor dostopa**: Integracija z Microsoft Entra ID za dovoljenja uporabnikov in skupin
- **Lokacija podatkov**: Geografski nadzor lokacije podatkov za zagotavljanje skladnosti
- **Varnostno kopiranje in obnovitev**: Zmožnosti samodejnega varnostnega kopiranja in obnove po katastrofi

## 📈 Optimizacija zmogljivosti

### Vzorci asinhrone obdelave
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Upravljanje pomnilnika
- **Obdelava s pretakanjem**: Obdelujte velike dokumente brez težav s pomnilnikom
- **Združevanje virov**: Učinkovita ponovna uporaba virov, ki zahtevajo veliko stroškov
- **Zbiranje smeti**: Optimizirani vzorci dodeljevanja pomnilnika
- **Upravljanje povezav**: Ustrezno upravljanje življenjskega cikla povezav s storitvami Azure

### Strategije predpomnjenja
- **Predpomnjenje poizvedb**: Predpomnite pogosto izvajana iskanja
- **Predpomnjenje dokumentov**: Predpomnjenje pogosto uporabljanih dokumentov v pomnilniku
- **Predpomnjenje indeksov**: Optimizirano predpomnjenje vektorskih indeksov
- **Predpomnjenje rezultatov**: Inteligentno predpomnjenje ustvarjenih odgovorov

## 📊 Primeri uporabe v podjetjih

### Upravljanje znanja
- **Korporativni wiki**: Inteligentno iskanje po bazah znanja podjetja
- **Pravilniki in postopki**: Samodejno usmerjanje glede skladnosti in postopkov
- **Učna gradiva**: Inteligentna pomoč pri učenju in razvoju
- **Raziskovalne zbirke podatkov**: Sistemi za analizo akademskih in raziskovalnih člankov

### Podpora strankam
- **Baza znanja za podporo**: Samodejni odgovori za storitve za stranke
- **Dokumentacija izdelkov**: Inteligentno pridobivanje informacij o izdelkih
- **Navodila za odpravljanje težav**: Kontekstualna pomoč pri reševanju težav
- **Sistemi pogostih vprašanj**: Dinamično ustvarjanje pogostih vprašanj iz zbirk dokumentov

### Skladnost s predpisi
- **Analiza pravnih dokumentov**: Inteligentna obdelava pogodb in pravnih dokumentov
- **Spremljanje skladnosti**: Samodejno preverjanje skladnosti s predpisi
- **Ocena tveganja**: Analiza tveganj in poročanje na podlagi dokumentov
- **Podpora pri revizijah**: Inteligentno odkrivanje dokumentov za revizije

## 🚀 Uvajanje v produkcijo

### Spremljanje in opazljivost
- **Application Insights**: Podrobna telemetrija in spremljanje zmogljivosti
- **Meritve po meri**: Spremljanje ključnih kazalnikov uspešnosti in opozarjanje glede na potrebe poslovanja
- **Porazdeljeno sledenje**: Sledenje zahtevam od začetka do konca prek storitev
- **Nadzorne plošče stanja**: Vizualizacija stanja in zmogljivosti sistema v realnem času

### Razširljivost in zanesljivost
- **Samodejno prilagajanje obsega**: Samodejno prilagajanje obsega glede na obremenitev in meritve zmogljivosti
- **Visoka razpoložljivost**: Uvajanje v več regijah z možnostjo preklopa ob odpovedi
- **Preizkušanje obremenitve**: Preverjanje zmogljivosti pri obremenitvah za podjetja
- **Obnova po katastrofi**: Samodejni postopki varnostnega kopiranja in obnove

Ste pripravljeni graditi sisteme RAG za podjetja, ki lahko obdelujejo občutljive dokumente v velikem obsegu? Zasnujmo inteligentne sisteme znanja za podjetja! 🏢📖✨

## Implementacija kode

[Različica za beležnico](./05-dotnet-agent-framework.ipynb) · [Aplikacija na osnovi datotek](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Za zagon primera:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Ali pa neposredno uporabite `dotnet run` :

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Koda prikazuje:

1. **Namestitev paketov**: Namestitev zahtevanih paketov NuGet za Azure AI Agents
2. **Konfiguracija okolja**: Nalaganje nastavitev končne točke Microsoft Foundry in modela
3. **Nalaganje dokumenta**: Nalaganje dokumenta za obdelavo RAG
4. **Ustvarjanje vektorske shrambe**: Ustvarjanje vektorske shrambe za semantično iskanje
5. **Konfiguracija agenta**: Nastavitev agenta umetne inteligence z zmožnostmi iskanja po datotekah
6. **Izvajanje poizvedb**: Izvajanje poizvedb nad naloženim dokumentom

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->