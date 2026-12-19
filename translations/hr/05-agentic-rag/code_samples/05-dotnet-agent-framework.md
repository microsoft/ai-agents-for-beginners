# 🔍 Enterprise RAG s Microsoft Foundryjem (.NET)

## 📋 Ciljevi učenja

Upotrijebite Microsoft Agent Framework i verzioniranog agenta Microsoft Foundryja da biste odgovorili na pitanje o putnom osiguranju na temelju priloženog `document.md`.

- Prenesite dokument i pričekajte da se indeksiranje u vektorskoj trgovini dovrši.
- Dodijelite agentu alat File Search ograničen na tu trgovinu.
- Zatražite odgovor s citatima. Isprobajte nepovezano pitanje da biste vidjeli hoće li agent slijediti uputu da odbije odgovor.
- Nakon vježbe uklonite prenesenu datoteku, trgovinu i verziju agenta.

## 🎯 Arhitektura poslovnog RAG-a

### Ključne poslovne komponente
- **Microsoft Foundry**: Upravljana poslovna platforma za umjetnu inteligenciju sa sigurnošću i usklađenošću
- **Verzionirani agenti**: Deklarativna definicija agenta Foundryja povezuje File Search s vektorskom trgovinom ovog izvođenja
- **Upravljanje vektorskom trgovinom**: Indeksiranje i dohvaćanje dokumenata na poslovnoj razini
- **Integracija identiteta**: Autentifikacija Microsoft Entra ID-om i kontrola pristupa na temelju uloga

### Prednosti .NET-a za poslovnu upotrebu
- **Sigurnost tipova**: Provjera valjanosti RAG operacija i struktura podataka tijekom prevođenja
- **Asinkrona izvedba**: Ne blokira obradu dokumenata ni operacije pretraživanja
- **Upravljanje memorijom**: Učinkovito korištenje resursa za velike zbirke dokumenata
- **Obrasci integracije**: Izvorna integracija s uslugama Azurea putem ubrizgavanja ovisnosti

## 🏗️ Tehnička arhitektura

### RAG cjevovod za poslovnu upotrebu
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Ključne .NET komponente
- **Azure.AI.Projects**: Stvorite verzioniranog agenta i dohvatite klijente za datoteke, vektorsku trgovinu i Responses u okviru projekta.
- **Azure.Identity**: Upotrijebite `AzureCliCredential` nakon `az login`.
- **Microsoft Agent Framework**: Prilagodite klijenta Responses vezanog uz verziju na `AIAgent` i postavite pitanje u `AgentSession`.

## 🔧 Poslovne značajke i prednosti

Odjeljci o sigurnosti, skaliranju i implementaciji opisuju razmatranja za proširenje ovog primjera, a ne kontrole koje demo implementira.

### Sigurnost i usklađenost
- **Integracija s Microsoft Entra ID-om**: Upravljanje poslovnim identitetima i autentifikacija
- **Pristup na temelju uloga**: Precizne dozvole za pristup dokumentima i operacije
- **Zaštita podataka**: Šifriranje pohranjenih i prenesenih osjetljivih dokumenata
- **Zapisivanje revizijskih događaja**: Sveobuhvatno praćenje aktivnosti radi ispunjavanja zahtjeva usklađenosti

### Izvedba i skalabilnost
- **Udruživanje veza**: Učinkovito upravljanje vezama s uslugama Azurea
- **Asinkrona obrada**: Neblokirajuće operacije za scenarije s velikom propusnošću
- **Strategije predmemoriranja**: Pametno predmemoriranje često korištenih dokumenata
- **Uravnoteživanje opterećenja**: Distribuirana obrada za implementacije velikih razmjera

### Upravljanje i nadzor
- **Provjere stanja**: Ugrađeni nadzor komponenti RAG sustava
- **Pokazatelji izvedbe**: Detaljna analitika kvalitete pretraživanja i vremena odgovora
- **Rukovanje pogreškama**: Sveobuhvatno upravljanje iznimkama s pravilima ponovnog pokušaja
- **Upravljanje konfiguracijom**: Postavke specifične za okruženje s provjerom valjanosti

## ⚙️ Preduvjeti i postavljanje

Pokrenite iz `05-agentic-rag/code_samples` kako bi se `document.md` razriješio. Upotrijebite C# (.NET Interactive) jezgru za bilježnicu. Prikvačeni SDK paketi označavaju neke vrste Responses i alata kao eksperimentalne; primjeri izričito prihvaćaju ta upozorenja dijagnostike.

**Razvojno okruženje:**
- .NET 10 SDK ili noviji
- Visual Studio s podrškom za .NET 10 ili VS Code s proširenjem za C# proširenje
- Pretplata na Azure s pristupom Microsoft Foundryju

**Potrebni NuGet paketi:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Okruženje i dozvole:** Prijavite se pomoću `az login`. Vaš identitet mora imati ulogu **Foundry User** u projektu da biste mogli stvoriti verziju agenta i koristiti File Search. Slijedite upute u odjeljku [Postavljanje tečaja](../../00-course-setup/README.md) da biste provjerili pristup projektu. Postavite ove varijable ljuske ili ih unesite u datoteku koja se ne prati `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Implementacija mora podržavati Responses i File Search. Aplikacija prenosi samo priloženi `document.md`, čeka indeksiranje, a zatim postavlja upit verziji koju je stvorila. Pokušava izbrisati tu verziju, vektorsku trgovinu i prenesenu datoteku `finally`. Ako se izvođenje prekine, provjerite ima li zaostalih resursa u projektu.

## 📊 Obrasci poslovnog RAG-a

### Obrasci upravljanja dokumentima
- **Skupno učitavanje**: Učinkovita obrada velikih zbirki dokumenata
- **Postupna ažuriranja**: Dodavanje i izmjena dokumenata u stvarnom vremenu
- **Kontrola verzija**: Verzioniranje dokumenata i praćenje promjena
- **Upravljanje metapodacima**: Bogati atributi i taksonomija dokumenata

### Obrasci pretraživanja i dohvaćanja
- **Hibridno pretraživanje**: Kombiniranje semantičkog pretraživanja i pretraživanja po ključnim riječima za optimalne rezultate
- **Fasetno pretraživanje**: Višedimenzionalno filtriranje i kategorizacija
- **Podešavanje relevantnosti**: Prilagođeni algoritmi bodovanja za potrebe specifične za domenu
- **Rangiranje rezultata**: Napredno rangiranje s integracijom poslovne logike

### Sigurnosni obrasci
- **Sigurnost na razini dokumenta**: Precizna kontrola pristupa za svaki dokument
- **Klasifikacija podataka**: Automatsko označavanje osjetljivosti i zaštita
- **Revizijski tragovi**: Sveobuhvatno zapisivanje svih RAG operacija
- **Zaštita privatnosti**: Mogućnosti otkrivanja i uklanjanja osobnih podataka

## 🔒 Značajke poslovne sigurnosti

### Autentifikacija i autorizacija
`AIProjectClient` koristi vaš identitet iz Azure CLI-ja. Dodjele uloga projekta, a ne upute u promptu, određuju tko može stvarati agente ili čitati prenesene datoteke.

### Zaštita podataka
- **Šifriranje**: Sveobuhvatno šifriranje dokumenata i indeksa pretraživanja
- **Kontrole pristupa**: Integracija s Microsoft Entra ID-om za dozvole korisnika i grupa
- **Lokacija pohrane podataka**: Kontrola geografske lokacije podataka radi usklađenosti
- **Sigurnosno kopiranje i oporavak**: Mogućnosti automatiziranog sigurnosnog kopiranja i oporavka od katastrofe

## 📈 Optimizacija izvedbe

### Obrasci asinkrone obrade
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Upravljanje memorijom
- **Obrada u toku**: Obrađujte velike dokumente bez problema s memorijom
- **Udruživanje resursa**: Učinkovita ponovna upotreba resursa koji zahtijevaju mnogo resursa
- **Prikupljanje smeća**: Optimizirani obrasci dodjele memorije
- **Upravljanje vezama**: Pravilno upravljanje životnim ciklusom veza s uslugama Azurea

### Strategije predmemoriranja
- **Predmemoriranje upita**: Predmemorirajte često izvršavana pretraživanja
- **Predmemoriranje dokumenata**: Predmemoriranje često korištenih dokumenata u memoriji
- **Predmemoriranje indeksa**: Optimizirano predmemoriranje vektorskog indeksa
- **Predmemoriranje rezultata**: Pametno predmemoriranje generiranih odgovora

## 📊 Slučajevi poslovne upotrebe

### Upravljanje znanjem
- **Poslovni wiki**: Pametno pretraživanje poslovnih baza znanja
- **Pravila i postupci**: Automatizirane smjernice za usklađenost i postupke
- **Materijali za obuku**: Pametna podrška za učenje i razvoj
- **Istraživačke baze podataka**: Sustavi za analizu akademskih i istraživačkih radova

### Korisnička podrška
- **Baza znanja za podršku**: Automatizirani odgovori korisničke službe
- **Dokumentacija proizvoda**: Pametno dohvaćanje informacija o proizvodu
- **Vodiči za otklanjanje poteškoća**: Kontekstualna pomoć pri rješavanju problema
- **Sustavi s čestim pitanjima**: Dinamičko generiranje čestih pitanja iz zbirki dokumenata

### Usklađenost s propisima
- **Analiza pravnih dokumenata**: Pametna obrada ugovora i pravnih dokumenata
- **Praćenje usklađenosti**: Automatizirana provjera usklađenosti s propisima
- **Procjena rizika**: Analiza rizika i izvješćivanje na temelju dokumenata
- **Podrška reviziji**: Pametno pronalaženje dokumenata za revizije

## 🚀 Implementacija u produkciju

### Nadzor i vidljivost
- **Application Insights**: Detaljna telemetrija i nadzor izvedbe
- **Prilagođeni pokazatelji**: Praćenje i upozoravanje na ključne pokazatelje uspješnosti specifične za poslovanje
- **Distribuirano praćenje**: Praćenje zahtjeva od početka do kraja u svim uslugama
- **Nadzorne ploče stanja**: Vizualni prikaz stanja sustava i izvedbe u stvarnom vremenu

### Skalabilnost i pouzdanost
- **Automatsko skaliranje**: Automatsko skaliranje na temelju opterećenja i pokazatelja izvedbe
- **Visoka dostupnost**: Implementacija u više regija s mogućnostima prebacivanja u slučaju pogreške
- **Testiranje opterećenja**: Provjera izvedbe u uvjetima poslovnog opterećenja
- **Oporavak od katastrofe**: Automatizirani postupci sigurnosnog kopiranja i oporavka

Jeste li spremni izgraditi RAG sustave poslovne razine koji mogu obrađivati osjetljive dokumente u velikom opsegu? Osmislimo pametne sustave znanja za poslovnu upotrebu! 🏢📖✨

## Implementacija koda

[Verzija za bilježnicu](./05-dotnet-agent-framework.ipynb) · [Aplikacija temeljena na datotekama](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Da biste pokrenuli primjer:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Ili izravno upotrijebite `dotnet run` :

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kod prikazuje:

1. **Instalacija paketa**: Instaliranje potrebnih NuGet paketa za Azure AI Agents
2. **Konfiguracija okruženja**: Učitavanje postavki krajnje točke i modela za Microsoft Foundry
3. **Prijenos dokumenta**: Prijenos dokumenta za obradu RAG-om
4. **Stvaranje vektorske trgovine**: Stvaranje vektorske trgovine za semantičko pretraživanje
5. **Konfiguracija agenta**: Postavljanje agenta umjetne inteligencije s mogućnostima pretraživanja datoteka
6. **Izvršavanje upita**: Izvršavanje upita nad prenesenim dokumentom

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->