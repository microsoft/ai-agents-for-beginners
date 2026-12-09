# 🎨 Obrasci agentskog dizajna uz Microsoft Foundry (Responses API) (.NET)

## 📋 Ciljevi učenja

Ovaj primjer prikazuje obrasce dizajna za poslovnu upotrebu za izradu inteligentnih agenata pomoću okvira Microsoft Agent Framework u .NET-u, uz integraciju s Microsoft Foundryjem (Responses API). Naučit ćete profesionalne obrasce i arhitekturne pristupe koji agente čine spremnima za produkciju, održivima i skalabilnima.

### Obrasci dizajna za poslovnu upotrebu

- 🏭 **Tvornički obrazac**: Standardizirano stvaranje agenata uz ubrizgavanje ovisnosti
- 🔧 **Obrazac graditelja**: Fluent konfiguracija i postavljanje agenata
- 🧵 **Obrasci sigurni za niti**: Upravljanje istodobnim razgovorima
- 📋 **Obrazac repozitorija**: Organizirano upravljanje alatima i mogućnostima

## 🎯 Arhitekturne prednosti specifične za .NET

### Značajke za poslovnu upotrebu

- **Snažno tipiziranje**: Provjera valjanosti tijekom prevođenja i podrška za IntelliSense
- **Ubrizgavanje ovisnosti**: Integracija s ugrađenim spremnikom DI
- **Upravljanje konfiguracijom**: Obrasci IConfiguration i Options
- **Async/Await**: Prvoklasna podrška za asinkrono programiranje

### Obrasci spremni za produkciju

- **Integracija zapisivanja**: Podrška za ILogger i strukturirano zapisivanje
- **Provjere stanja**: Ugrađeno praćenje i dijagnostika
- **Provjera valjanosti konfiguracije**: Snažno tipiziranje s atributima podataka
- **Obrada pogrešaka**: Strukturirano upravljanje iznimkama

## 🔧 Tehnička arhitektura

### Temeljne komponente .NET-a

- **Microsoft.Extensions.AI**: Objedinjene apstrakcije usluga umjetne inteligencije
- **Microsoft.Agents.AI**: Okvir za orkestraciju agenata za poslovnu upotrebu
- **Microsoft Foundry (Responses API)**: Obrasci klijenta API-ja visokih performansi
- **Konfiguracijski sustav**: Integracija s appsettings.json i okruženjem

### Implementacija obrazaca dizajna

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Prikazani obrasci za poslovnu upotrebu

### 1. **Obrasci stvaranja**

- **Tvornica agenata**: Centralizirano stvaranje agenata s dosljednom konfiguracijom
- **Obrazac graditelja**: Fluent API za složenu konfiguraciju agenata
- **Obrazac singletona**: Dijeljeni resursi i upravljanje konfiguracijom
- **Ubrizgavanje ovisnosti**: Labava povezanost i mogućnost testiranja

### 2. **Ponašajni obrasci**

- **Obrazac strategije**: Zamjenjive strategije izvođenja alata
- **Obrazac naredbe**: Enkapsulirane operacije agenata s poništavanjem i ponovnim izvođenjem
- **Obrazac promatrača**: Upravljanje životnim ciklusom agenata vođeno događajima
- **Metoda predloška**: Standardizirani tijekovi rada za izvođenje agenata

### 3. **Strukturni obrasci**

- **Obrazac prilagodnika**: Integracijski sloj za Microsoft Foundry (Responses API)
- **Obrazac dekoratora**: Proširenje mogućnosti agenata
- **Obrazac fasade**: Pojednostavljena sučelja za interakciju s agentima
- **Obrazac posrednika**: Lijeno učitavanje i predmemoriranje za bolje performanse

## 📚 Načela dizajna za .NET

### Načela SOLID

- **Jedna odgovornost**: Svaka komponenta ima jednu jasnu svrhu
- **Otvorenost/zatvorenost**: Proširivo bez izmjena
- **Liskovljeva zamjena**: Implementacije alata utemeljene na sučeljima
- **Razdvajanje sučelja**: Usmjerena, kohezivna sučelja
- **Inverzija ovisnosti**: Ovisite o apstrakcijama, a ne konkretnim implementacijama

### Čista arhitektura

- **Domenski sloj**: Temeljne apstrakcije agenata i alata
- **Aplikacijski sloj**: Orkestracija agenata i tijekovi rada
- **Infrastrukturni sloj**: Integracija s Microsoft Foundryjem (Responses API) i vanjskim uslugama
- **Prezentacijski sloj**: Interakcija s korisnikom i oblikovanje odgovora

## 🔒 Razmatranja za poslovnu upotrebu

### Sigurnost

- **Upravljanje vjerodajnicama**: Sigurno rukovanje API ključevima pomoću IConfiguration
- **Provjera valjanosti ulaza**: Snažno tipiziranje i provjera valjanosti atributima podataka
- **Sanitizacija izlaza**: Sigurna obrada i filtriranje odgovora
- **Zapisivanje revizijskog traga**: Sveobuhvatno praćenje operacija

### Performanse

- **Asinkroni obrasci**: Neblokirajuće I/O operacije
- **Udruživanje veza**: Učinkovito upravljanje HTTP klijentima
- **Predmemoriranje**: Predmemoriranje odgovora za bolje performanse
- **Upravljanje resursima**: Ispravno oslobađanje i čišćenje resursa

### Skalabilnost

- **Sigurnost niti**: Podrška za istodobno izvođenje agenata
- **Udruživanje resursa**: Učinkovito iskorištavanje resursa
- **Upravljanje opterećenjem**: Ograničavanje brzine i upravljanje povratnim pritiskom
- **Nadzor**: Mjerne vrijednosti performansi i provjere stanja

## 🚀 Uvođenje u produkciju

- **Upravljanje konfiguracijom**: Postavke specifične za okruženje
- **Strategija zapisivanja**: Strukturirano zapisivanje s ID-ovima korelacije
- **Obrada pogrešaka**: Globalna obrada iznimaka uz odgovarajući oporavak
- **Nadzor**: Uvidi u aplikaciju i brojači performansi
- **Testiranje**: Jedinični testovi, integracijski testovi i obrasci testiranja opterećenja

Jeste li spremni izraditi inteligentne agente za poslovnu upotrebu u .NET-u? Osmislimo robusno rješenje! 🏢✨

## 🚀 Početak rada

Agenti u ovom primjeru izvode se unutar procesa. Pozivaju API projekta Responses za zaključivanje modela; nisu registrirane verzije agenata u Foundryju. U prikvačenim SDK paketima neke su vrste za Responses i alate označene kao eksperimentalne; primjeri izričito omogućuju te dijagnostičke poruke.

### Preduvjeti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviji
- [Pretplata na Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry i implementacijom modela koja podržava Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se pomoću `az login`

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

Ili pomoću dotnet CLI-ja:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Pogledajte [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) za cjeloviti kod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->