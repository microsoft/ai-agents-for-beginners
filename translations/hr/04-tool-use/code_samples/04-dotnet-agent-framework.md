# 🛠️ Napredna upotreba alata uz Microsoft Foundry (Responses API) (.NET)

## 📋 Ciljevi učenja

Ova bilježnica prikazuje obrasce integracije alata na razini poduzeća pomoću okvira Microsoft Agent Framework u .NET-u s uslugom Microsoft Foundry (Responses API). Naučit ćete izgraditi sofisticirane agente s više specijaliziranih alata, koristeći snažnu tipizaciju jezika C# i značajke .NET-a za poduzeća.

### Napredne mogućnosti alata koje ćete usvojiti

- 🔧 **Arhitektura s više alata**: Izgradnja agenata s više specijaliziranih mogućnosti
- 🎯 **Sigurno izvođenje alata uz provjeru tipova**: Korištenje provjere valjanosti tijekom prevođenja u jeziku C#
- 📊 **Obrasci alata za poduzeća**: Dizajn alata spreman za produkciju i obrada pogrešaka
- 🔗 **Sastavljanje alata**: Kombiniranje alata za složene poslovne tijekove rada

## 🎯 Prednosti arhitekture alata u .NET-u

### Značajke alata za poduzeća

- **Provjera valjanosti tijekom prevođenja**: Snažna tipizacija osigurava ispravnost parametara alata
- **Ubrizgavanje ovisnosti**: Integracija s IoC spremnikom za upravljanje alatima
- **Obrasci Async/Await**: Ne blokirajuće izvođenje alata uz pravilno upravljanje resursima
- **Strukturirano zapisivanje**: Ugrađena integracija zapisivanja za nadzor izvođenja alata

### Obrasci spremni za produkciju

- **Rukovanje iznimkama**: Sveobuhvatno upravljanje pogreškama pomoću tipiziranih iznimki
- **Upravljanje resursima**: Pravilni obrasci oslobađanja resursa i upravljanje memorijom
- **Nadzor performansi**: Ugrađene metrike i brojači performansi
- **Upravljanje konfiguracijom**: Sigurna tipizacija konfiguracije uz provjeru valjanosti

## 🔧 Tehnička arhitektura

### Osnovne komponente alata za .NET

- **Microsoft.Extensions.AI**: Objedinjeni sloj apstrakcije alata
- **Microsoft.Agents.AI**: Orkestracija alata na razini poduzeća
- **Microsoft Foundry (Responses API)**: Visokoučinkoviti API klijent s udruživanjem veza

### Cjevovod izvođenja alata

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

- **Provjera valjanosti ulaza**: Snažna tipizacija s anotacijama podataka
- **Operacije transformacije**: Sigurna tipizacija pretvorbe i oblikovanja podataka
- **Poslovna logika**: Alati za izračun i analizu specifični za domenu
- **Oblikovanje izlaza**: Generiranje strukturiranih odgovora

### 2. **Alati za integraciju** 

- **API poveznici**: Integracija s RESTful uslugama pomoću HttpClienta
- **Alati za baze podataka**: Integracija s Entity Frameworkom za pristup podacima
- **Operacije s datotekama**: Sigurne operacije datotečnog sustava uz provjeru valjanosti
- **Vanjske usluge**: Obrasci integracije usluga trećih strana

### 3. **Pomoćni alati**

- **Obrada teksta**: Pomoćni alati za manipulaciju nizovima znakova i oblikovanje
- **Operacije s datumom i vremenom**: Izračuni datuma i vremena prilagođeni kulturi
- **Matematički alati**: Precizni izračuni i statističke operacije
- **Alati za provjeru valjanosti**: Provjera valjanosti poslovnih pravila i verifikacija podataka

Jeste li spremni izgraditi agente na razini poduzeća sa snažnim mogućnostima alata sigurne tipizacije u .NET-u? Osmislimo neka profesionalna rješenja! 🏢⚡

## 🚀 Početak rada

Agenti u ovom primjeru izvode se unutar procesa. Za zaključivanje modela pozivaju Responses API projekta; nisu registrirane verzije agenata u Foundryju. Neki tipovi za Responses i alate u prikvačenim paketima SDK-a označeni su kao eksperimentalni; primjeri izričito pristaju na te dijagnostičke poruke.

### Preduvjeti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviji
- [Pretplata na Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry i implementacijom modela kompatibilnom s Responses API-jem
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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Ili pomoću dotnet CLI-ja:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Potpuni kod potražite u [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->