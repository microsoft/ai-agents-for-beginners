# 🛠️ Napredna uporaba alata uz Microsoft Foundry (Responses API) (.NET)

## 📋 Ciljevi učenja

Ova bilježnica prikazuje obrasce integracije alata na razini poduzeća pomoću okvira Microsoft Agent Framework u sustavu .NET s platformom Microsoft Foundry (Responses API). Naučit ćete izraditi napredne agente s više specijaliziranih alata, koristeći C#snažno tipiziranje i poslovne značajke sustava .NET.

### Napredne mogućnosti alata koje ćete usvojiti

- 🔧 **Arhitektura s više alata**: Izrada agenata s više specijaliziranih mogućnosti
- 🎯 **Sigurno izvršavanje alata s obzirom na tipove**: Korištenje jezika C#provjera valjanosti tijekom kompilacije
- 📊 **Obrasci alata za poduzeća**: Dizajn alata spreman za produkciju i rukovanje pogreškama
- 🔗 **Sastavljanje alata**: Kombiniranje alata za složene poslovne tijekove rada

## 🎯 Prednosti arhitekture alata za .NET

### Značajke alata za poduzeća

- **Provjera valjanosti tijekom kompilacije**: Snažno tipiziranje osigurava ispravnost parametara alata
- **Ubrizgavanje ovisnosti**: Integracija spremnika IoC za upravljanje alatima
- **Asinkroni/obrasci Await**: Neblokirajuće izvršavanje alata uz pravilno upravljanje resursima
- **Strukturirano zapisivanje**: Ugrađena integracija zapisivanja za nadzor izvršavanja alata

### Obrasci spremni za produkciju

- **Rukovanje iznimkama**: Sveobuhvatno upravljanje pogreškama pomoću tipiziranih iznimaka
- **Upravljanje resursima**: Ispravni obrasci oslobađanja resursa i upravljanje memorijom
- **Nadzor performansi**: Ugrađena mjerna metrika i brojači performansi
- **Upravljanje konfiguracijom**: Sigurna konfiguracija s obzirom na tipove, uz provjeru valjanosti

## 🔧 Tehnička arhitektura

### Osnovne komponente alata za .NET

- **Microsoft.Extensions.AI**: Objedinjeni sloj apstrakcije alata
- **Microsoft.Agents.AI**: Orkestracija alata na razini poduzeća
- **Microsoft Foundry (Responses API)**: API klijent visokih performansi s udruživanjem veza

### Cjevovod izvršavanja alata

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Kategorije i obrasci alata

### 1. **Alati za obradu podataka**

- **Provjera valjanosti unosa**: Snažno tipiziranje s anotacijama podataka
- **Operacije transformacije**: Sigurna pretvorba i oblikovanje podataka s obzirom na tipove
- **Poslovna logika**: Alati za izračune i analize specifične za domenu
- **Oblikovanje izlaza**: Generiranje strukturiranih odgovora

### 2. **Alati za integraciju** 

- **Poveznici za API-je**: Integracija s RESTful servisima pomoću HttpClienta
- **Alati za baze podataka**: Integracija Entity Frameworka za pristup podacima
- **Operacije s datotekama**: Sigurne operacije datotečnog sustava uz provjeru valjanosti
- **Vanjske usluge**: Obrasci integracije usluga trećih strana

### 3. **Pomoćni alati**

- **Obrada teksta**: Pomoćne funkcije za obradu i oblikovanje nizova znakova
- **Operacije s datumom/i vremenom**: izračuni datuma prilagođeni kulturi/i vremena
- **Matematički alati**: Precizni izračuni i statističke operacije
- **Alati za provjeru valjanosti**: Provjera valjanosti poslovnih pravila i verifikacija podataka

Jeste li spremni izraditi agente za poduzeća s moćnim mogućnostima alata koji su sigurno tipizirani u sustavu .NET? Osmislimo profesionalna rješenja! 🏢⚡

## 🚀 Početak rada

Agenti u ovom primjeru izvode se unutar procesa. Za zaključivanje modela pozivaju Responses API projekta; nisu registrirane verzije agenata u platformi Foundry. Prikvačeni SDK paketi označavaju neke vrste Responses i alata kao eksperimentalne; u primjerima su dijagnostičke poruke za te vrste izričito omogućene.

### Preduvjeti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviji
- Pretplata na [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry i implementacijom modela koja podržava Responses API
- Sučelje [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se pomoću naredbe `az login`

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Ili pomoću dotnet CLI-ja:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Pogledajte [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) za potpuni kod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->