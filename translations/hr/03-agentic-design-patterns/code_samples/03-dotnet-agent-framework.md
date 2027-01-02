# 🎨 Obrasci dizajna agentskih sustava uz Microsoft Foundry (Responses API) (.NET)

## 📋 Ciljevi učenja

Ovaj primjer prikazuje obrasce dizajna poslovne razine za izradu inteligentnih agenata pomoću okvira Microsoft Agent Framework u .NET-u uz (Responses API) integraciju. Naučit ćete profesionalne obrasce i arhitekturne pristupe koji agente čine spremnima za produkciju, jednostavnima za održavanje i skalabilnima.

### Obrasci dizajna za poduzeća

- 🏭 **Tvornički obrazac**: Standardizirano stvaranje agenata uz ubrizgavanje ovisnosti
- 🔧 **Obrazac graditelja**: Deklarativno konfiguriranje i postavljanje agenata
- 🧵 **Obrasci sigurne uporabe s dretvama**: Istodobno upravljanje razgovorima
- 📋 **Obrazac repozitorija**: Organizirano upravljanje alatima i mogućnostima

## 🎯 Arhitektonske prednosti specifične za .NET

### Značajke za poduzeća

- **Snažno tipiziranje**: Provjera tijekom prevođenja i podrška za IntelliSense
- **Ubrizgavanje ovisnosti**: Integracija s ugrađenim spremnikom DI
- **Upravljanje konfiguracijom**: Obrasci IConfiguration i Options
- **Async/Await**: Izvorna podrška za asinkrono programiranje

### Obrasci spremni za produkciju

- **Integracija zapisivanja**: Podrška za ILogger i strukturirano zapisivanje
- **Provjere ispravnosti**: Ugrađeno praćenje i dijagnostika
- **Provjera valjanosti konfiguracije**: Snažno tipiziranje uz atribute za provjeru valjanosti podataka
- **Obrada pogrešaka**: Strukturirano upravljanje iznimkama

## 🔧 Tehnička arhitektura

### Temeljne komponente .NET-a

- **Microsoft.Extensions.AI**: Ujedinjene apstrakcije usluga umjetne inteligencije
- **Microsoft.Agents.AI**: Okvir za orkestraciju agenata za poduzeća
- **Microsoft Foundry (Responses API)**: Obrasci klijenata API-ja visokih performansi
- **Konfiguracijski sustav**: Integracija s appsettings.json i okruženjem

### Implementacija obrazaca dizajna

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Prikazani obrasci za poduzeća

### 1. **Kreacijski obrasci**

- **Tvornički obrazac agenata**: Centralizirano stvaranje agenata uz dosljednu konfiguraciju
- **Obrazac graditelja**: Fluent API za složeno konfiguriranje agenata
- **Obrazac jedinstvene instance**: Zajednički resursi i upravljanje konfiguracijom
- **Ubrizgavanje ovisnosti**: Labava povezanost i mogućnost testiranja

### 2. **Obrasci ponašanja**

- **Strategijski obrazac**: Izmjenjive strategije izvršavanja alata
- **Naredbeni obrazac**: Enkapsulirane operacije agenata s poništavanjem/ponovnim izvođenjem
- **Promatrački obrazac**: Upravljanje životnim ciklusom agenata vođeno događajima
- **Predložak-metoda**: Standardizirani tijekovi izvršavanja agenata

### 3. **Strukturni obrasci**

- **Adapterski obrazac**: Microsoft Foundry (Responses API) integracijski sloj
- **Dekoratorski obrazac**: Proširenje mogućnosti agenata
- **Fasadni obrazac**: Pojednostavljena sučelja za interakciju s agentima
- **Proxijevski obrazac**: Lijeno učitavanje i predmemoriranje radi boljih performansi

## 📚 Načela dizajna za .NET

### SOLID načela

- **Jedna odgovornost**: Svaka komponenta ima jednu jasnu svrhu
- **Otvoreno/zatvoreno**: Proširivo bez izmjena
- **Liskovljeva zamjena**: Implementacije alata temeljene na sučeljima
- **Razdvajanje sučelja**: Usmjerena, kohezivna sučelja
- **Inverzija ovisnosti**: Ovisite o apstrakcijama, a ne o konkretnim implementacijama

### Čista arhitektura

- **Domenska razina**: Temeljne apstrakcije agenata i alata
- **Aplikacijska razina**: Orkestracija agenata i tijekovi rada
- **Infrastrukturna razina**: Microsoft Foundry (Responses API) integracija i vanjske usluge
- **Prezentacijska razina**: Interakcija s korisnikom i oblikovanje odgovora

## 🔒 Razmatranja za poduzeća

### Sigurnost

- **Upravljanje vjerodajnicama**: Sigurno rukovanje API ključevima pomoću IConfiguration
- **Provjera valjanosti unosa**: Snažno tipiziranje i provjera valjanosti atributima za podatke
- **Čišćenje izlaznih podataka**: Sigurna obrada i filtriranje odgovora
- **Zapisivanje revizijskih događaja**: Sveobuhvatno praćenje operacija

### Performanse

- **Asinkroni obrasci**: Neblokirajuće I/O operacije
- **Udruživanje veza**: Učinkovito upravljanje HTTP klijentima
- **Predmemoriranje**: Predmemoriranje odgovora radi boljih performansi
- **Upravljanje resursima**: Pravilni obrasci oslobađanja resursa i čišćenja

### Skalabilnost

- **Sigurnost pri radu s dretvama**: Podrška za istodobno izvršavanje agenata
- **Udruživanje resursa**: Učinkovito iskorištavanje resursa
- **Upravljanje opterećenjem**: Ograničavanje brzine i upravljanje povratnim pritiskom
- **Praćenje**: Pokazatelji performansi i provjere ispravnosti

## 🚀 Uvođenje u produkciju

- **Upravljanje konfiguracijom**: Postavke specifične za okruženje
- **Strategija zapisivanja**: Strukturirano zapisivanje s ID-ovima korelacije
- **Obrada pogrešaka**: Globalna obrada iznimki uz odgovarajući oporavak
- **Praćenje**: Uvidi u aplikaciju i brojači performansi
- **Testiranje**: Obrasci jediničnih, integracijskih i testova opterećenja

Spremni ste izraditi inteligentne agente poslovne razine u .NET-u? Osmislimo robusno rješenje! 🏢✨

## 🚀 Početak rada

Agenti u ovom primjeru izvode se unutar procesa. Za zaključivanje modela pozivaju projektni Responses API; nisu registrirane verzije agenata u Foundryju. Verzije SDK paketa koje su ovdje fiksirane označavaju neke vrste Responses i alata kao eksperimentalne; primjeri izričito prihvaćaju te dijagnostičke poruke.

### Preduvjeti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviji
- Pretplata na [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry i implementacijom modela koja podržava Responses
- Azure CLI [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se pomoću `az login`

### Obavezne varijable okruženja

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Primjer koda

Da biste pokrenuli primjer koda,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Ili putem dotnet CLI-ja:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Pogledajte [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) za cjeloviti kod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->