# 🌍 Potovalni agent z umetno inteligenco z Microsoft Agent Framework (.NET)

## 📋 Pregled scenarija

Ta primer prikazuje, kako z ogrodjem Microsoft Agent Framework za .NET ustvariti inteligentnega agenta za načrtovanje potovanj. Agent lahko samodejno ustvari prilagojene načrte enodnevnih izletov na naključne destinacije po vsem svetu.

### Ključne zmogljivosti:

- 🎲 **Izbira naključne destinacije**: Z orodjem po meri izbere počitniške destinacije
- 🗺️ **Inteligentno načrtovanje potovanja**: Ustvari podrobne načrte potovanja za vsak dan
- 🔄 **Pretakanje v realnem času**: Podpira takojšnje odgovore in odgovore v toku
- 🛠️ **Integracija orodij po meri**: Prikazuje, kako razširiti zmogljivosti agenta

## 🔧 Tehnična arhitektura

### Osrednje tehnologije

- **Microsoft Agent Framework**: Najnovejša implementacija za razvoj agentov z umetno inteligenco v .NET
- **Microsoft Foundry (Responses API)**: Za sklepanje modela uporablja Microsoft Foundry Responses API
- **Azure Identity**: Varna prijava prek `AzureCliCredential` (`az login`)
- **Varna konfiguracija**: Upravljanje končnih točk na podlagi okoljskih spremenljivk

### Ključne komponente

1. **AIAgent**: Glavni orkestrator agenta, ki upravlja potek pogovora
2. **Orodja po meri**: `GetRandomDestination()` funkcija, ki je na voljo agentu
3. **Odjemalec Responses**: Vmesnik za pogovor, ki temelji na Microsoft Foundry Responses
4. **Podpora pretakanju**: Zmogljivosti ustvarjanja odgovorov v realnem času

### Vzorec integracije

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Začetek

Agenti v tem vzorcu se izvajajo v procesu. Za sklepanje modela kličejo projektni Responses API; v Foundryju niso registrirane različice agentov. Nekateri tipi Responses in orodij so v zaklenjenih paketih SDK označeni kot eksperimentalni; primeri te diagnostične možnosti izrecno omogočijo.

### Predpogoji

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejši
- Naročnina na [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry in uvedbo modela, ki podpira Responses
- Z [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se z `az login`

### Obvezne okoljske spremenljivke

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

### Vzorčna koda

Če želite zagnati primer kode,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Ali pa uporabite dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Glejte [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) za celotno kodo.

## 🎓 Ključne ugotovitve

1. **Arhitektura agenta**: Microsoft Agent Framework omogoča čist pristop z varnostjo tipov za ustvarjanje agentov z umetno inteligenco v .NET
2. **Integracija orodij**: Funkcije, označene z `[Description]` atributi, postanejo agentu na voljo kot orodja
3. **Upravljanje konfiguracije**: Okoljske spremenljivke in varno ravnanje s poverilnicami sledijo najboljšim praksam za .NET
4. **Microsoft Foundry Responses API**: Agent uporablja Microsoft Foundry Responses API prek SDK-ja Azure.AI.Projects

## 🔗 Dodatni viri

- [Dokumentacija za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Kompleti SDK za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Samostojne aplikacije .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->