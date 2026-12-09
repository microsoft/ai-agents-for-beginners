# 🔍 Istraživanje okvira Microsoft Agent Framework – osnovni agent (.NET)

## 📋 Ciljevi učenja

Ovaj primjer istražuje temeljne koncepte okvira Microsoft Agent Framework kroz implementaciju osnovnog agenta u .NET-u. Naučit ćete osnovne obrasce agentskog rada i razumjeti kako inteligentni agenti rade u pozadini koristeći C# i ekosustav .NET.

### Što ćete otkriti

- 🏗️ **Arhitektura agenta**: Razumijevanje osnovne strukture AI agenata u .NET-u
- 🛠️ **Integracija alata**: Kako agenti koriste vanjske funkcije za proširenje mogućnosti  
- 💬 **Tijek razgovora**: Upravljanje razgovorima u više izmjena i kontekstom pomoću upravljanja sesijama
- 🔧 **Obrasci konfiguracije**: Najbolje prakse za postavljanje i upravljanje agentima u .NET-u

## 🎯 Obrađeni ključni koncepti

### Načela agentskih okvira

- **Autonomija**: Kako agenti donose samostalne odluke pomoću apstrakcija za AI u .NET-u
- **Reaktivnost**: Reagiranje na promjene u okruženju i korisničke unose
- **Proaktivnost**: Preuzimanje inicijative na temelju ciljeva i konteksta
- **Društvena sposobnost**: Interakcija prirodnim jezikom putem agentskih sesija

### Tehničke komponente

- **AIAgent**: Osnovna orkestracija agenta i upravljanje razgovorima (.NET)
- **Funkcije alata**: Proširivanje mogućnosti agenta pomoću metoda i atributa C#
- **Integracija s Microsoft Foundryjem**: Korištenje jezičnih modela putem API-ja Microsoft Foundry Responses
- **Sigurna konfiguracija**: Upravljanje krajnjim točkama na temelju okruženja

## 🔧 Tehnološki skup

### Osnovne tehnologije

- Microsoft Agent Framework (.NET)
- Integracija s Microsoft Foundryjem (Responses API)
- Obrasci klijenta Azure.AI.Projects
- Konfiguracija na temelju okruženja iz okruženja procesa

### Mogućnosti agenta

- Razumijevanje i generiranje prirodnog jezika
- Pozivanje funkcija i korištenje alata pomoću atributa C#
- Odgovori svjesni konteksta uz sesije razgovora
- Proširiva arhitektura s obrascima ubrizgavanja ovisnosti

## 📚 Usporedba okvira

Ovaj primjer prikazuje pristup okvira Microsoft Agent Framework u usporedbi s drugim agentskim okvirima:

| Značajka | Microsoft Agent Framework | Ostali okviri |
|---------|-------------------------|------------------|
| **Integracija** | Izvorni ekosustav Microsofta | Različita kompatibilnost |
| **Jednostavnost** | Čist i intuitivan API | Često složeno postavljanje |
| **Proširivost** | Jednostavna integracija alata | Ovisi o okviru |
| **Spremnost za poduzeća** | Izgrađen za produkciju | Razlikuje se ovisno o okviru |

## 🚀 Početak rada

Agenti u ovom primjeru izvode se unutar procesa. Pozivaju Responses API projekta radi izvođenja zaključivanja modela; nisu registrirane verzije agenata u Foundryju. Prikvačeni SDK paketi označavaju neke vrste Responses i alata kao eksperimentalne; primjeri izričito dopuštaju ta dijagnostička upozorenja.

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

Za pokretanje primjera koda,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Ili pomoću sučelja dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Cjelovit kod potražite u datoteci [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Ključne napomene

1. **Arhitektura agenta**: Microsoft Agent Framework pruža čist, tipski siguran pristup izradi AI agenata u .NET-u
2. **Integracija alata**: Funkcije ukrašene atributima `[Description]` postaju dostupni alati za agenta
3. **Kontekst razgovora**: Upravljanje sesijama omogućuje razgovore u više izmjena uz potpunu svjesnost konteksta
4. **Upravljanje konfiguracijom**: Varijable okruženja i sigurno rukovanje vjerodajnicama slijede najbolje prakse za .NET
5. **Microsoft Foundry Responses API**: Agent koristi Microsoft Foundry Responses API putem SDK-a Azure.AI.Projects

## 🔗 Dodatni resursi

- [Dokumentacija za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK-ovi za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET aplikacije s jednom datotekom](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->