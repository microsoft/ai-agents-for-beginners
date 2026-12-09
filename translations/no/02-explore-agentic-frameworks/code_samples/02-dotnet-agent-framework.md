# 🔍 Utforsk Microsoft Agent Framework – grunnleggende agent (.NET)

## 📋 Læringsmål

Dette eksempelet utforsker de grunnleggende konseptene i Microsoft Agent Framework gjennom en enkel agentimplementering i .NET. Du lærer grunnleggende agentiske mønstre og forstår hvordan intelligente agenter fungerer under panseret ved hjelp av C# og .NET-økosystemet.

### Dette vil du lære

- 🏗️ **Agentarkitektur**: Forstå den grunnleggende strukturen til AI-agenter i .NET
- 🛠️ **Verktøyintegrasjon**: Hvordan agenter bruker eksterne funksjoner for å utvide funksjonaliteten  
- 💬 **Samtaleflyt**: Håndtere samtaler med flere turer og kontekst med øktadministrasjon
- 🔧 **Konfigurasjonsmønstre**: Anbefalte fremgangsmåter for oppsett og administrasjon av agenter i .NET

## 🎯 Sentrale konsepter

### Prinsipper for agentiske rammeverk

- **Autonomi**: Hvordan agenter tar selvstendige avgjørelser ved hjelp av .NET AI-abstraksjoner
- **Reaktivitet**: Reagere på endringer i omgivelsene og bruker inndata
- **Proaktivitet**: Ta initiativ basert på mål og kontekst
- **Sosial evne**: Samhandle gjennom naturlig språk med agentøkter

### Tekniske komponenter

- **AIAgent**: Kjerneorkestrering av agenter og samtalehåndtering (.NET)
- **Verktøyfunksjoner**: Utvide agentens funksjonalitet med C#-metoder og attributter
- **Microsoft Foundry-integrasjon**: Utnytte språkmodeller gjennom Microsoft Foundry Responses API
- **Sikker konfigurasjon**: Endepunktadministrasjon basert på miljøvariabler

## 🔧 Teknologistakk

### Kjerneteknologier

- Microsoft Agent Framework (.NET)
- Integrasjon med Microsoft Foundry (Responses API)
- Klientmønstre for Azure.AI.Projects
- Miljøbasert konfigurasjon fra prosessmiljøet

### Agentfunksjoner

- Forståelse og generering av naturlig språk
- Funksjonskall og bruk av verktøy med C#-attributter
- Kontekstbevisste svar med samtaleøkter
- Utvidbar arkitektur med mønstre for avhengighetsinjeksjon

## 📚 Sammenligning av rammeverk

Dette eksempelet viser hvordan Microsoft Agent Framework fungerer sammenlignet med andre agentiske rammeverk:

| Funksjon | Microsoft Agent Framework | Andre rammeverk |
|---------|-------------------------|------------------|
| **Integrasjon** | Opprinnelig integrasjon med Microsoft-økosystemet | Varierende kompatibilitet |
| **Enkelhet** | Rent, intuitivt API | Ofte komplisert oppsett |
| **Utvidbarhet** | Enkel verktøyintegrasjon | Avhenger av rammeverket |
| **Klar for bedrifter** | Utviklet for produksjonsmiljøer | Varierer fra rammeverk til rammeverk |

## 🚀 Kom i gang

Agentene i dette eksempelet kjører i prosessen. De kaller prosjektets Responses API for modellinferens; de er ikke registrerte agentversjoner i Foundry. De låste SDK-pakkene markerer noen Responses- og verktøytyper som eksperimentelle; eksemplene aktiverer eksplisitt diagnostikk for disse.

### Forutsetninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere
- Et [Azure-abonnement](https://azure.microsoft.com/free/) med et Microsoft Foundry-prosjekt og en modelldistribusjon som støtter Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logg på med `az login`

### Nødvendige miljøvariabler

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

### Eksempelkode

Slik kjører du kodeeksempelet,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Eller ved hjelp av dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Se [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) for den fullstendige koden.

## 🎓 Viktige lærdommer

1. **Agentarkitektur**: Microsoft Agent Framework tilbyr en ryddig, typesikker tilnærming til å bygge AI-agenter i .NET
2. **Verktøyintegrasjon**: Funksjoner dekorert med `[Description]`-attributter blir tilgjengelige verktøy for agenten
3. **Samtalekontekst**: Øktadministrasjon muliggjør samtaler med flere turer og full kontekstforståelse
4. **Konfigurasjonsadministrasjon**: Miljøvariabler og sikker håndtering av legitimasjon følger anbefalte fremgangsmåter for .NET
5. **Microsoft Foundry Responses API**: Agenten bruker Microsoft Foundry Responses API gjennom Azure.AI.Projects SDK

## 🔗 Flere ressurser

- [Dokumentasjon for Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-er](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-apper med én fil](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->