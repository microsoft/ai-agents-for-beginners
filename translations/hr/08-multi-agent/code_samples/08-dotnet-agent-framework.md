# 🤝 Sustavi poslovnih radnih tijekova s više agenata (.NET)

## 📋 Ciljevi učenja

Ova bilježnica pokazuje kako izraditi sofisticirane poslovne sustave s više agenata pomoću okvira Microsoft Agent Framework u .NET-u i Microsoft Foundryja (Responses API). Naučit ćete orkestrirati više specijaliziranih agenata koji surađuju kroz strukturirane radne tijekove te iskoristiti poslovne značajke .NET-a za rješenja spremna za produkciju.

**Poslovne mogućnosti sustava s više agenata koje ćete izraditi:**
- 👥 **Suradnja agenata**: Koordinacija agenata s provjerom tipova i validacijom tijekom kompilacije
- 🔄 **Orkestracija radnih tijekova**: Deklarativno definiranje radnih tijekova pomoću asinkronih obrazaca .NET-a
- 🎭 **Specijalizacija uloga**: Osobnosti agenata i područja stručnosti s jasno definiranim tipovima
- 🏢 **Poslovna integracija**: Obrasci spremni za produkciju s nadzorom i obradom pogrešaka

## ⚙️ Preduvjeti i postavljanje

Agenti u ovom primjeru izvode se unutar procesa. Za zaključivanje modela pozivaju projektni Responses API; nisu registrirane verzije agenata u Foundryju. Učvršćene verzije paketa SDK-a označavaju neke vrste Responses API-ja i alata kao eksperimentalne; primjeri izričito omogućuju dijagnostiku za te vrste.

**Razvojno okruženje:**
- .NET 10 SDK ili noviji
- Visual Studio s podrškom za .NET 10 ili VS Code s proširenjem C# proširenje
- Projekt Microsoft Foundry s implementiranim modelom koji podržava Responses API; prijavite se pomoću `az login`

**Obavezni NuGet paketi:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfiguracija okruženja** (varijable ljuske ili nespremljena u sustav kontrole verzija `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Primjer koda

Cijeli funkcionalni kod za ovu lekciju dostupan je u priloženoj datoteci C# datoteka: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

Ovaj sustav radnih tijekova s više agenata stvara uslugu za preporuke putovanja i hotela s dva specijalizirana agenta:

1. **Agent FrontDesk**: Putnički agent koji daje preporuke za aktivnosti i lokacije
2. **Agent Concierge**: Pregledava preporuke kako bi osigurao autentična iskustva koja nisu tipično turistička

Agenti surađuju u radnom tijeku u kojem:
- Agent FrontDesk prima početni zahtjev za putovanje
- Agent Concierge pregledava i dorađuje preporuku
- Radni tijek prenosi odgovore u stvarnom vremenu

## Ključni koncepti

### Koordinacija agenata
Primjer prikazuje koordinaciju agenata s provjerom tipova pomoću okvira Microsoft Agent Framework i validacijom tijekom kompilacije.

### Orkestracija radnih tijekova
Koristi deklarativno definiranje radnih tijekova i asinkrone obrasce .NET-a za povezivanje više agenata u cjevovod.

### Strujanje odgovora
Omogućuje strujanje odgovora agenata u stvarnom vremenu pomoću asinkronih enumeracija i arhitekture vođene događajima.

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