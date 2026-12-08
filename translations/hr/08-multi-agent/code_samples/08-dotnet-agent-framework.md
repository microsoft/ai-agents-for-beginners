# 🤝 Sustavi poslovnih tijekova rada s više agenata (.NET)

## 📋 Ciljevi učenja

Ova bilježnica pokazuje kako izraditi sofisticirane sustave s više agenata poslovne razine pomoću okvira Microsoft Agent Framework u .NET-u i usluge Microsoft Foundry (Responses API). Naučit ćete orkestrirati više specijaliziranih agenata koji surađuju kroz strukturirane tijekove rada, koristeći .NET-ove poslovne značajke za rješenja spremna za produkciju.

**Mogućnosti sustava s više agenata za poslovnu upotrebu koje ćete izraditi:**
- 👥 **Suradnja agenata**: Koordinacija agenata s provjerom tipova i validacijom tijekom kompilacije
- 🔄 **Orkestracija tijekova rada**: Deklarativna definicija tijeka rada s asinkronim obrascima .NET-a
- 🎭 **Specijalizacija uloga**: Osobnosti agenata i područja stručnosti s jakom tipizacijom
- 🏢 **Poslovna integracija**: Obrasci spremni za produkciju s nadzorom i obradom pogrešaka

## ⚙️ Preduvjeti i postavljanje

Agenti u ovom primjeru izvode se unutar procesa. Za zaključivanje modela pozivaju API projekta Responses; nisu registrirane verzije agenata u usluzi Foundry. Prikvačeni paketi SDK-a označavaju neke vrste Responses i alata kao eksperimentalne; u primjerima se za tu dijagnostiku izričito daje privola.

**Razvojno okruženje:**
- .NET 10 SDK ili noviji
- Visual Studio s podrškom za .NET 10 ili VS Code s proširenjem C#
- Projekt Microsoft Foundry s implementacijom modela koja podržava Responses; prijavite se pomoću `az login`

**Potrebni NuGet paketi:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracija okruženja** (varijable ljuske ili datoteka `.env` koja nije pod nadzorom verzija):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Primjer koda

Cjelovit funkcionalni kod za ovu lekciju dostupan je u priloženoj datoteci C#: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Za pokretanje primjera:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Ili pomoću .NET CLI-ja:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Što ovaj primjer prikazuje

Ovaj sustav tijeka rada s više agenata pruža uslugu preporuka za putovanja i hotele s dva specijalizirana agenta:

1. **Agent FrontDesk**: Putnički agent koji preporučuje aktivnosti i lokacije
2. **Agent Concierge**: Pregledava preporuke kako bi osigurao autentična iskustva koja nisu turističke zamke

Agenti surađuju u tijeku rada u kojem:
- Agent FrontDesk prima početni zahtjev za putovanje
- Agent Concierge pregledava i dorađuje preporuku
- Tijek rada prenosi odgovore u stvarnom vremenu

## Ključni koncepti

### Koordinacija agenata
Primjer prikazuje koordinaciju agenata s provjerom tipova pomoću okvira Microsoft Agent Framework uz validaciju tijekom kompilacije.

### Orkestracija tijekova rada
Koristi deklarativnu definiciju tijeka rada s asinkronim obrascima .NET-a za povezivanje više agenata u cjevovod.

### Odgovori u strujanju
Implementira strujanje odgovora agenata u stvarnom vremenu pomoću asinkronih enumerabilnih kolekcija i arhitekture vođene događajima.

### Poslovna integracija
Prikazuje obrasce spremne za produkciju, uključujući:
- Konfiguraciju varijabli okruženja
- Sigurno upravljanje vjerodajnicama
- Obradu pogrešaka
- Asinkronu obradu događaja

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->