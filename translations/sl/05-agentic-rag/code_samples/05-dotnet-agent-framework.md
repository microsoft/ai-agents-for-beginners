# 🔍 RAG za podjetja z Microsoft Foundry (.NET)

## 📋 Cilji učenja

Uporabite Microsoft Agent Framework in različico agenta Microsoft Foundry, da odgovorite na vprašanje o potovalnem zavarovanju na podlagi priložene datoteke `document.md`.

- Naložite dokument in počakajte, da se indeksiranje v vektorski shrambi konča.
- Agentu dodelite orodje File Search, omejeno na to shrambo.
- Zahtevajte odgovor z navedbami virov. Poskusite zastaviti nepovezano vprašanje in preverite, ali agent upošteva navodilo, naj zavrne odgovor.
- Po vaji odstranite naloženo datoteko, shrambo in različico agenta.

## 🎯 Arhitektura RAG za podjetja

### Osrednje komponente za podjetja
- **Microsoft Foundry**: Upravljana platforma za umetno inteligenco za podjetja z varnostjo in skladnostjo
- **Različice agentov**: Deklarativna definicija agenta Foundry poveže File Search z vektorsko shrambo za ta zagon
- **Upravljanje vektorskih shramb**: Indeksiranje in iskanje dokumentov na ravni podjetij
- **Integracija identitete**: Preverjanje pristnosti Microsoft Entra ID in nadzor dostopa na podlagi vlog

### Prednosti .NET za podjetja
- **Varnost tipov**: Preverjanje operacij RAG in podatkovnih struktur med prevajanjem
- **Učinkovitost asinhronega izvajanja**: Nezaviralna obdelava dokumentov in iskalne operacije
- **Upravljanje pomnilnika**: Učinkovita uporaba virov za velike zbirke dokumentov
- **Vzorci integracije**: Izvorna integracija z Azureovimi storitvami z vbrizgavanjem odvisnosti

## 🏗️ Tehnična arhitektura

### Cevovod RAG za podjetja
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Osrednje komponente .NET
- **Azure.AI.Projects**: Ustvarite različico agenta in pridobite odjemalce za datoteke, vektorske shrambe in Responses, omejene na projekt.
- **Azure.Identity**: Uporabite `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: Prilagodite odjemalca Responses, vezanega na različico, v `AIAgent` in zastavite vprašanje v `AgentSession`.

## 🔧 Funkcije in prednosti za podjetja

Razdelki o varnosti, skaliranju in uvajanju opisujejo vidike razširitve tega vzorca, ne pa kontrol, ki jih izvaja predstavitveni primer.

### Varnost in skladnost
- **Integracija Microsoft Entra ID**: Upravljanje identitet in preverjanje pristnosti za podjetja
- **Dostop na podlagi vlog**: Natančno določena dovoljenja za dostop do dokumentov in izvajanje operacij
- **Zaščita podatkov**: Šifriranje občutljivih dokumentov v mirovanju in med prenosom
- **Dnevniško beleženje revizij**: Celovito sledenje dejavnostim za izpolnjevanje zahtev glede skladnosti

### Zmogljivost in razširljivost
- **Združevanje povezav**: Učinkovito upravljanje povezav z Azureovimi storitvami
- **Asinhrona obdelava**: Nezaviralne operacije za scenarije z velikim pretokom
- **Strategije predpomnjenja**: Inteligentno predpomnjenje pogosto dostopanih dokumentov
- **Izravnavanje obremenitve**: Porazdeljena obdelava za uvedbe velikega obsega

### Upravljanje in spremljanje
- **Preverjanja stanja**: Vgrajeno spremljanje komponent sistema RAG
- **Meritve zmogljivosti**: Podrobna analitika kakovosti iskanja in odzivnih časov
- **Obravnavanje napak**: Celovito upravljanje izjem s pravilniki ponovnih poskusov
- **Upravljanje konfiguracije**: Nastavitve za posamezna okolja s preverjanjem veljavnosti

## ⚙️ Predpogoji in nastavitev

Zaženite iz `05-agentic-rag/code_samples`, da se `document.md` pravilno razreši. Za zvezek uporabite jedro C# (.NET Interactive). Pripeti paketi SDK nekatere tipe Responses in orodij označujejo kot poskusne; primeri izrecno dovolijo ta opozorila.

**Razvojno okolje:**
- .NET 10 SDK ali novejša različica
- Visual Studio s podporo za .NET 10 ali VS Code z razširitvijo C#
- Naročnina Azure z dostopom do Microsoft Foundry

**Zahtevani paketi NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Okolje in dovoljenja:** Vpišite se z `az login`. Vaša identiteta mora imeti v projektu vlogo **Foundry User**, da lahko ustvari različico agenta in uporablja File Search. Upoštevajte [Nastavitev tečaja](../../00-course-setup/README.md), da preverite dostop do projekta. Nastavite te spremenljivke lupine ali jih dodajte v nesledeno datoteko `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Uvedba mora podpirati Responses in File Search. Aplikacija naloži samo priloženo datoteko `document.md`, počaka na indeksiranje in nato poizveduje po različici, ki jo je ustvarila. Poskusi izbrisati to različico, vektorsko shrambo in naloženo datoteko v `finally`. Če se izvajanje prekine, preverite, ali so v projektu ostali kakšni elementi.

## 📊 Vzorci RAG za podjetja

### Vzorci upravljanja dokumentov
- **Množično nalaganje**: Učinkovita obdelava velikih zbirk dokumentov
- **Postopne posodobitve**: Dodajanje in spreminjanje dokumentov v realnem času
- **Nadzor različic**: Različice dokumentov in sledenje spremembam
- **Upravljanje metapodatkov**: Bogati atributi dokumentov in taksonomija

### Vzorci iskanja in pridobivanja
- **Hibridno iskanje**: Združevanje semantičnega iskanja in iskanja po ključnih besedah za optimalne rezultate
- **Fasetno iskanje**: Večdimenzionalno filtriranje in razvrščanje v kategorije
- **Uravnavanje ustreznosti**: Prilagojeni algoritmi točkovanja za potrebe posameznih domen
- **Razvrščanje rezultatov**: Napredno razvrščanje z integracijo poslovne logike

### Varnostni vzorci
- **Varnost na ravni dokumenta**: Natančen nadzor dostopa za vsak dokument posebej
- **Klasifikacija podatkov**: Samodejno označevanje občutljivosti in zaščita
- **Revizijske sledi**: Celovito beleženje vseh operacij RAG
- **Varstvo zasebnosti**: Zmogljivosti za zaznavanje in anonimizacijo osebnih podatkov

## 🔒 Varnostne funkcije za podjetja

### Preverjanje pristnosti in avtorizacija
`AIProjectClient` uporablja vašo identiteto Azure CLI. Dodelitve vlog v projektu, ne navodila v pozivu, določajo, kdo lahko ustvarja agente ali bere naložene datoteke.

### Zaščita podatkov
- **Šifriranje**: Šifriranje dokumentov in iskalnih indeksov od začetka do konca
- **Kontrole dostopa**: Integracija z Microsoft Entra ID za dovoljenja uporabnikov in skupin
- **Lokacija podatkov**: Nadzor geografske lokacije podatkov za zagotavljanje skladnosti
- **Varnostno kopiranje in obnovitev**: Zmogljivosti za samodejno varnostno kopiranje in obnovitev po nesreči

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
- **Pretakanje obdelave**: Obdelujte velike dokumente brez težav s pomnilnikom
- **Združevanje virov**: Učinkovita ponovna uporaba virov, ki zahtevajo veliko sredstev
- **Zbiranje smeti**: Optimizirani vzorci dodeljevanja pomnilnika
- **Upravljanje povezav**: Ustrezno upravljanje življenjskega cikla povezav z Azureovimi storitvami

### Strategije predpomnjenja
- **Predpomnjenje poizvedb**: Predpomnite pogosto izvajana iskanja
- **Predpomnjenje dokumentov**: Predpomnjenje pogosto uporabljenih dokumentov v pomnilniku
- **Predpomnjenje indeksov**: Optimizirano predpomnjenje vektorskih indeksov
- **Predpomnjenje rezultatov**: Inteligentno predpomnjenje ustvarjenih odgovorov

## 📊 Primeri uporabe RAG v podjetjih

### Upravljanje znanja
- **Korporativni wiki**: Inteligentno iskanje po zbirkah znanja podjetja
- **Pravilniki in postopki**: Samodejno usmerjanje glede skladnosti in postopkov
- **Učna gradiva**: Inteligentna pomoč pri učenju in razvoju
- **Raziskovalne zbirke podatkov**: Sistemi za analizo akademskih in raziskovalnih člankov

### Podpora strankam
- **Zbirka znanja za podporo**: Samodejni odgovori službe za pomoč strankam
- **Dokumentacija izdelkov**: Inteligentno pridobivanje informacij o izdelkih
- **Navodila za odpravljanje težav**: Kontekstualna pomoč pri reševanju težav
- **Sistemi s pogostimi vprašanji**: Dinamično ustvarjanje pogostih vprašanj iz zbirk dokumentov

### Skladnost s predpisi
- **Analiza pravnih dokumentov**: Inteligentna obdelava pogodb in pravnih dokumentov
- **Spremljanje skladnosti**: Samodejno preverjanje skladnosti s predpisi
- **Ocena tveganja**: Analiza in poročanje o tveganjih na podlagi dokumentov
- **Podpora pri revizijah**: Inteligentno odkrivanje dokumentov za revizije

## 🚀 Uvajanje v produkcijo

### Spremljanje in opazljivost
- **Application Insights**: Podrobna telemetrija in spremljanje zmogljivosti
- **Meritve po meri**: Sledenje ključnim kazalnikom uspešnosti in opozarjanje za posamezne poslovne potrebe
- **Porazdeljeno sledenje**: Sledenje zahtevam od začetka do konca med storitvami
- **Nadzorne plošče stanja**: Vizualizacija stanja in zmogljivosti sistema v realnem času

### Razširljivost in zanesljivost
- **Samodejno skaliranje**: Samodejno prilagajanje obsega glede na obremenitev in meritve zmogljivosti
- **Visoka razpoložljivost**: Večregionalna uvedba z možnostmi preklopa ob odpovedi
- **Testiranje obremenitve**: Preverjanje zmogljivosti pri obremenitvah na ravni podjetij
- **Obnovitev po nesreči**: Samodejni postopki varnostnega kopiranja in obnovitve

Ste pripravljeni ustvariti sisteme RAG za podjetja, ki lahko obsežno obdelujejo občutljive dokumente? Načrtujmo inteligentne sisteme znanja za podjetja! 🏢📖✨

## Izvedba kode

[Različica za zvezek](./05-dotnet-agent-framework.ipynb) · [Aplikacija na osnovi datotek](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Za zagon primera:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Lahko pa uporabite neposredno `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Koda prikazuje:

1. **Namestitev paketov**: Namestitev zahtevanih paketov NuGet za Azure AI Agents
2. **Konfiguracija okolja**: Nalaganje nastavitev končne točke in modela Microsoft Foundry
3. **Nalaganje dokumenta**: Nalaganje dokumenta za obdelavo RAG
4. **Ustvarjanje vektorske shrambe**: Ustvarjanje vektorske shrambe za semantično iskanje
5. **Konfiguracija agenta**: Nastavitev agenta umetne inteligence z zmogljivostmi iskanja po datotekah
6. **Izvajanje poizvedb**: Izvajanje poizvedb glede na naloženi dokument

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->