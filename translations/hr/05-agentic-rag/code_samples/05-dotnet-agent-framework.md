# 🔍 Enterprise RAG s Microsoft Foundryjem (.NET)

## 📋 Ciljevi učenja

Upotrijebite Microsoft Agent Framework i verzioniranog agenta Microsoft Foundryja da biste odgovorili na pitanje o putnom osiguranju iz priloženog `document.md`.

- Prenesite dokument i pričekajte da dovrši indeksiranje u spremištu vektora.
- Dodijelite agentu alat File Search ograničen na to spremište.
- Zatražite odgovor s citatima. Postavite nepovezano pitanje da biste vidjeli pridržava li se agent upute da odbije odgovor.
- Nakon vježbe uklonite prenesenu datoteku, spremište i verziju agenta.

## 🎯 Arhitektura RAG-a za poduzeća

### Ključne komponente za poduzeća
- **Microsoft Foundry**: Upravljana platforma za AI za poduzeća sa sigurnosnim značajkama i usklađenošću
- **Verzionirani agenti**: Deklarativna definicija agenta u Foundryju povezuje File Search sa spremištem vektora za ovo pokretanje
- **Upravljanje spremištem vektora**: Indeksiranje i dohvaćanje dokumenata na razini poduzeća
- **Integracija identiteta**: Provjera autentičnosti Microsoft Entra ID i kontrola pristupa na temelju uloga

### Prednosti .NET-a za poduzeća
- **Sigurnost tipova**: Provjera RAG operacija i struktura podataka tijekom kompilacije
- **Asinkrona izvedba**: Nezaustavno obrađivanje dokumenata i operacije pretraživanja
- **Upravljanje memorijom**: Učinkovito iskorištavanje resursa za velike zbirke dokumenata
- **Obrasci integracije**: Izvorna integracija s uslugama Azure uz ubrizgavanje ovisnosti

## 🏗️ Tehnička arhitektura

### RAG cjevovod za poduzeća
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Ključne .NET komponente
- **Azure.AI.Projects**: Stvorite verzioniranog agenta i dohvatite klijente za datoteke, spremište vektora i Responses ograničene na projekt.
- **Azure.Identity**: Upotrijebite `AzureCliCredential` nakon `az login`.
- **Microsoft Agent Framework**: Prilagodite klijent Responses vezan uz verziju u `AIAgent` i postavite pitanje u `AgentSession`.

## 🔧 Značajke i prednosti za poduzeća

Odjeljci o sigurnosti, skaliranju i implementaciji opisuju čimbenike koje treba uzeti u obzir pri proširivanju ovog primjera, a ne kontrole koje demonstracija provodi.

### Sigurnost i usklađenost
- **Integracija s Microsoft Entra ID-jem**: Upravljanje identitetima i provjera autentičnosti za poduzeća
- **Pristup na temelju uloga**: Precizna dopuštenja za pristup dokumentima i operacije
- **Zaštita podataka**: Šifriranje pohranjenih podataka i podataka u prijenosu za osjetljive dokumente
- **Zapisivanje revizijskih događaja**: Sveobuhvatno praćenje aktivnosti radi ispunjavanja zahtjeva za usklađenost

### Performanse i skalabilnost
- **Udruživanje veza**: Učinkovito upravljanje vezama s uslugama Azure
- **Asinkrona obrada**: Nezaustavne operacije za scenarije s velikom propusnošću
- **Strategije predmemoriranja**: Inteligentno predmemoriranje često dohvaćanih dokumenata
- **Uravnoteženje opterećenja**: Distribuirana obrada za implementacije velikih razmjera

### Upravljanje i nadzor
- **Provjere ispravnosti**: Ugrađeni nadzor komponenti RAG sustava
- **Metrički podaci o performansama**: Detaljna analitika kvalitete pretraživanja i vremena odziva
- **Rukovanje pogreškama**: Sveobuhvatno upravljanje iznimkama uz pravila ponovnih pokušaja
- **Upravljanje konfiguracijom**: Postavke specifične za okruženje uz provjeru valjanosti

## ⚙️ Preduvjeti i postavljanje

Pokrenite iz `05-agentic-rag/code_samples` da bi se `document.md` ispravno razriješio. Za bilježnicu upotrijebite jezgru C# (.NET Interactive). Prikvačeni SDK paketi označavaju neke vrste Responses i alata kao eksperimentalne; u primjerima se izričito prihvaćaju ta upozorenja dijagnostike.

**Razvojno okruženje:**
- .NET 10 SDK ili noviji
- Visual Studio s podrškom za .NET 10 ili VS Code s proširenjem za C#
- Pretplata na Azure s pristupom usluzi Microsoft Foundry

**Obavezni NuGet paketi:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Okruženje i dopuštenja:** Prijavite se pomoću `az login`. Vašem su identitetu potrebne uloga **Foundry User** u projektu da bi mogao stvoriti verziju agenta i koristiti File Search. Slijedite [Postavljanje tečaja](../../00-course-setup/README.md) da biste provjerili pristup projektu. Postavite ove varijable ljuske ili ih stavite u datoteku `.env` koju ne pratite u sustavu za upravljanje verzijama:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Implementacija mora podržavati Responses i File Search. Aplikacija prenosi samo priloženi `document.md`, čeka indeksiranje, a zatim šalje upite verziji koju je stvorila. Pokušava izbrisati tu verziju, spremište vektora i prenesenu datoteku u `finally`. Ako se pokretanje prekine, provjerite ima li zaostalih resursa u projektu.

## 📊 Obrasci RAG-a za poduzeća

### Obrasci upravljanja dokumentima
- **Skupni prijenos**: Učinkovita obrada velikih zbirki dokumenata
- **Postupna ažuriranja**: Dodavanje i izmjena dokumenata u stvarnom vremenu
- **Kontrola verzija**: Verzije dokumenata i praćenje promjena
- **Upravljanje metapodacima**: Bogati atributi i taksonomija dokumenata

### Obrasci pretraživanja i dohvaćanja
- **Hibridno pretraživanje**: Kombiniranje semantičkog pretraživanja i pretraživanja po ključnim riječima radi optimalnih rezultata
- **Fasetno pretraživanje**: Višedimenzionalno filtriranje i kategorizacija
- **Podešavanje relevantnosti**: Prilagođeni algoritmi bodovanja za potrebe specifične za domenu
- **Rangiranje rezultata**: Napredno rangiranje integrirano s poslovnom logikom

### Sigurnosni obrasci
- **Sigurnost na razini dokumenta**: Precizna kontrola pristupa za svaki dokument
- **Klasifikacija podataka**: Automatsko označavanje osjetljivosti i zaštita
- **Revizijski tragovi**: Sveobuhvatno zapisivanje svih RAG operacija
- **Zaštita privatnosti**: Mogućnosti otkrivanja i uklanjanja osobnih podataka (PII)

## 🔒 Sigurnosne značajke za poduzeća

### Provjera autentičnosti i autorizacija
`AIProjectClient` upotrebljava vaš identitet iz Azure CLI-ja. Dodjele uloga u projektu, a ne upute u upitu, određuju tko može stvarati agente ili čitati prenesene datoteke.

### Zaštita podataka
- **Šifriranje**: Sveobuhvatno šifriranje dokumenata i indeksa pretraživanja
- **Kontrole pristupa**: Integracija s Microsoft Entra ID-jem za dopuštenja korisnika i grupa
- **Lokacija podataka**: Kontrole geografske lokacije podataka radi usklađenosti
- **Sigurnosno kopiranje i oporavak**: Mogućnosti automatiziranog sigurnosnog kopiranja i oporavka od katastrofe

## 📈 Optimizacija performansi

### Obrasci asinkrone obrade
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Upravljanje memorijom
- **Obrada strujanjem**: Obrada velikih dokumenata bez problema s memorijom
- **Udruživanje resursa**: Učinkovita ponovna upotreba skupih resursa
- **Prikupljanje smeća**: Optimizirani obrasci dodjele memorije
- **Upravljanje vezama**: Ispravan životni ciklus veza s uslugama Azure

### Strategije predmemoriranja
- **Predmemoriranje upita**: Predmemoriranje često izvršavanih pretraživanja
- **Predmemoriranje dokumenata**: Predmemoriranje često korištenih dokumenata u memoriji
- **Predmemoriranje indeksa**: Optimizirano predmemoriranje vektorskog indeksa
- **Predmemoriranje rezultata**: Inteligentno predmemoriranje generiranih odgovora

## 📊 Slučajevi upotrebe RAG-a u poduzećima

### Upravljanje znanjem
- **Korporacijski wiki**: Inteligentno pretraživanje baza znanja tvrtke
- **Pravila i postupci**: Automatizirano usmjeravanje za usklađenost i postupke
- **Materijali za obuku**: Inteligentna podrška za učenje i razvoj
- **Istraživačke baze podataka**: Sustavi za analizu akademskih i istraživačkih radova

### Podrška korisnicima
- **Baza znanja za podršku**: Automatizirani odgovori korisničke službe
- **Dokumentacija proizvoda**: Inteligentno dohvaćanje informacija o proizvodu
- **Vodiči za otklanjanje poteškoća**: Kontekstualna pomoć pri rješavanju problema
- **Sustavi često postavljanih pitanja**: Dinamičko generiranje često postavljanih pitanja iz zbirki dokumenata

### Usklađenost s propisima
- **Analiza pravnih dokumenata**: Inteligentna analiza ugovora i pravnih dokumenata
- **Praćenje usklađenosti**: Automatizirana provjera usklađenosti s propisima
- **Procjena rizika**: Analiza i izvješćivanje o rizicima na temelju dokumenata
- **Podrška revizijama**: Inteligentno pronalaženje dokumenata za revizije

## 🚀 Implementacija u produkciji

### Nadzor i vidljivost
- **Application Insights**: Detaljna telemetrija i nadzor performansi
- **Prilagođeni metrički podaci**: Praćenje i upozoravanje na ključne pokazatelje uspješnosti specifične za poslovanje
- **Distribuirano praćenje**: Praćenje zahtjeva od početka do kraja kroz usluge
- **Nadzorne ploče ispravnosti**: Vizualizacija ispravnosti i performansi sustava u stvarnom vremenu

### Skalabilnost i pouzdanost
- **Automatsko skaliranje**: Automatsko skaliranje na temelju opterećenja i metričkih podataka o performansama
- **Visoka dostupnost**: Implementacija u više regija s mogućnostima prebacivanja u slučaju pogreške
- **Testiranje opterećenja**: Provjera performansi u uvjetima opterećenja na razini poduzeća
- **Oporavak od katastrofe**: Automatizirani postupci sigurnosnog kopiranja i oporavka

Spremni ste izgraditi RAG sustave za poduzeća koji mogu obrađivati osjetljive dokumente u velikom opsegu? Osmislimo inteligentne sustave znanja za poduzeća! 🏢📖✨

## Implementacija koda

[Izdanje za bilježnicu](./05-dotnet-agent-framework.ipynb) · [Aplikacija temeljena na datotekama](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Za pokretanje primjera:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Ili izravno upotrijebite `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kod prikazuje:

1. **Instalacija paketa**: Instaliranje potrebnih NuGet paketa za Azure AI Agents
2. **Konfiguracija okruženja**: Učitavanje krajnje točke Microsoft Foundryja i postavki modela
3. **Prijenos dokumenta**: Prijenos dokumenta za obradu RAG-om
4. **Stvaranje spremišta vektora**: Stvaranje spremišta vektora za semantičko pretraživanje
5. **Konfiguracija agenta**: Postavljanje AI agenta s mogućnostima pretraživanja datoteka
6. **Izvršavanje upita**: Pokretanje upita nad prenesenim dokumentom

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->