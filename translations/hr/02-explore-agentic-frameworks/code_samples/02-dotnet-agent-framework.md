# 🔍 Istraživanje Microsoft Agent Frameworka – osnovni agent (.NET)

## 📋 Ciljevi učenja

U ovom se primjeru istražuju temeljni koncepti okvira Microsoft Agent Framework kroz implementaciju osnovnog agenta u .NET-u. Naučit ćete osnovne agentske obrasce i razumjeti kako inteligentni agenti funkcioniraju u pozadini pomoću jezika C# i ekosustava .NET.

### Što ćete otkriti

- 🏗️ **Arhitektura agenta**: Razumijevanje osnovne strukture agenata umjetne inteligencije u .NET-u
- 🛠️ **Integracija alata**: Kako agenti upotrebljavaju vanjske funkcije za proširenje svojih mogućnosti  
- 💬 **Tijek razgovora**: Upravljanje višekružnim razgovorima i kontekstom pomoću upravljanja sesijama
- 🔧 **Obrasci konfiguracije**: Najbolje prakse za postavljanje i upravljanje agentima u .NET-u

## 🎯 Obrađeni ključni koncepti

### Načela agentskih okvira

- **Autonomija**: Kako agenti donose neovisne odluke pomoću .NET apstrakcija umjetne inteligencije
- **Reaktivnost**: Odgovaranje na promjene u okruženju i korisničke unose
- **Proaktivnost**: Preuzimanje inicijative na temelju ciljeva i konteksta
- **Društvena sposobnost**: Interakcija prirodnim jezikom putem sesija agenata

### Tehničke komponente

- **AIAgent**: Temeljna orkestracija agenata i upravljanje razgovorima (.NET)
- **Funkcije alata**: Proširivanje mogućnosti agenata pomoću C# metoda i atributa
- **Integracija s Microsoft Foundryjem**: Korištenje jezičnih modela putem API-ja Responses za Microsoft Foundry
- **Sigurna konfiguracija**: Upravljanje krajnjim točkama na temelju okruženja

## 🔧 Tehnološki skup

### Temeljne tehnologije

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (API Responses) integracija
- Obrasci klijenta Azure.AI.Projects
- Konfiguracija na temelju varijabli procesnog okruženja

### Mogućnosti agenata

- Razumijevanje i generiranje prirodnog jezika
- Pozivanje funkcija i upotreba alata s C# atributima
- Odgovori prilagođeni kontekstu putem sesija razgovora
- Proširiva arhitektura s obrascima ubrizgavanja ovisnosti

## 📚 Usporedba okvira

Ovaj primjer prikazuje pristup okvira Microsoft Agent Framework u usporedbi s drugim agentskim okvirima:

| Značajka | Microsoft Agent Framework | Drugi okviri |
|---------|-------------------------|------------------|
| **Integracija** | Izvorni ekosustav Microsofta | Raznolika kompatibilnost |
| **Jednostavnost** | Čist API intuitivan za upotrebu | Često složeno postavljanje |
| **Proširivost** | Jednostavna integracija alata | Ovisno o okviru |
| **Spremnost za poduzeća** | Izgrađeno za produkciju | Razlikuje se ovisno o okviru |

## 🚀 Početak rada

Agenti u ovom primjeru pokreću se unutar procesa. Za izvođenje zaključivanja modela pozivaju Responses API projekta; nisu registrirane verzije agenata u Foundryju. Fiksirane verzije SDK paketa označavaju neke vrste Responses i alata kao eksperimentalne; primjeri izričito pristaju na te dijagnostičke poruke.

### Preduvjeti

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviji
- Pretplata na [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry i implementacijom modela koja podržava Responses
- Alat [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se pomoću `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Ili pomoću dotnet CLI-ja:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Pogledajte [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) za cijeli kôd.

## 🎓 Ključne napomene

1. **Arhitektura agenta**: Microsoft Agent Framework pruža čist i tipski siguran pristup izradi agenata umjetne inteligencije u .NET-u
2. **Integracija alata**: Funkcije označene atributima `[Description]` postaju dostupni alati agentu
3. **Kontekst razgovora**: Upravljanje sesijama omogućuje višekružne razgovore uz potpuno razumijevanje konteksta
4. **Upravljanje konfiguracijom**: Varijable okruženja i sigurno rukovanje vjerodajnicama u skladu su s najboljim praksama za .NET
5. **API Responses za Microsoft Foundry**: Agent upotrebljava API Responses za Microsoft Foundry putem SDK-a Azure.AI.Projects

## 🔗 Dodatni resursi

- [Dokumentacija za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK-ovi za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->