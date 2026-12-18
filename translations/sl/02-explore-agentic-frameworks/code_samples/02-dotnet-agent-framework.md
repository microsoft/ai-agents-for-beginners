# 🔍 Raziskovanje ogrodja Microsoft Agent Framework – osnovni agent (.NET)

## 📋 Učni cilji

V tem primeru so predstavljeni temeljni koncepti ogrodja Microsoft Agent Framework z osnovno implementacijo agenta v .NET. Spoznali boste osnovne vzorce agentskega delovanja in razumeli, kako inteligentni agenti delujejo v ozadju z uporabo C# in ekosistema .NET.

### Kaj boste spoznali

- 🏗️ **Arhitektura agenta**: Razumevanje osnovne strukture agentov umetne inteligence v .NET
- 🛠️ **Integracija orodij**: Kako agenti uporabljajo zunanje funkcije za razširitev svojih zmogljivosti  
- 💬 **Potek pogovora**: Upravljanje večizmeničnih pogovorov in konteksta z upravljanjem sej
- 🔧 **Vzorci konfiguracije**: Priporočene prakse za nastavitev in upravljanje agentov v .NET

## 🎯 Obravnavani ključni koncepti

### Načela agentskih ogrodij

- **Avtonomija**: Kako agenti sprejemajo samostojne odločitve z uporabo abstrakcij umetne inteligence .NET
- **Reaktivnost**: Odzivanje na spremembe v okolju in uporabniške vnose
- **Proaktivnost**: Prevzemanje pobude na podlagi ciljev in konteksta
- **Družabne zmožnosti**: Interakcija v naravnem jeziku prek sej agenta

### Tehnične komponente

- **AIAgent**: Osrednja orkestracija agenta in upravljanje pogovorov (.NET)
- **Funkcije orodij**: Razširjanje zmogljivosti agenta s C# metode in atributi
- **Integracija z Microsoft Foundry**: Uporaba jezikovnih modelov prek API-ja Microsoft Foundry Responses
- **Varna konfiguracija**: Upravljanje končnih točk na podlagi okolja

## 🔧 Tehnološki sklop

### Osrednje tehnologije

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integracija
- Vzorci uporabe odjemalca Azure.AI.Projects
- Konfiguracija na podlagi spremenljivk procesnega okolja

### Zmogljivosti agenta

- Razumevanje in ustvarjanje naravnega jezika
- Klicanje funkcij in uporaba orodij z atributi C# atributi
- Odzivi, prilagojeni kontekstu, s sejami pogovorov
- Razširljiva arhitektura z vzorci vbrizgavanja odvisnosti

## 📚 Primerjava ogrodij

Ta primer prikazuje pristop ogrodja Microsoft Agent Framework v primerjavi z drugimi ogrodji za agente:

| Funkcija | Microsoft Agent Framework | Druga ogrodja |
|---------|-------------------------|------------------|
| **Integracija** | Izvorno vključeno v Microsoftov ekosistem | Različna stopnja združljivosti |
| **Preprostost** | Čist in intuitiven API | Pogosto zapletena nastavitev |
| **Razširljivost** | Preprosta integracija orodij | Odvisno od ogrodja |
| **Pripravljenost za poslovno okolje** | Zasnovano za produkcijsko uporabo | Odvisno od ogrodja |

## 🚀 Začetek

Agenti v tem vzorcu se izvajajo znotraj procesa. Za sklepanje modela pokličejo API Responses projekta; v Foundryju niso registrirane različice agentov. Nekateri tipi Responses in orodij v pripetih paketih SDK so označeni kot eksperimentalni; primeri te diagnostične možnosti izrecno omogočijo.

### Predpogoji

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejši
- Naročnina za [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry in uvedbo modela, ki podpira Responses
- Orodje [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se z `az login`

### Zahtevane spremenljivke okolja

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Ali pa uporabite dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Oglejte si [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) za celotno kodo.

## 🎓 Ključne ugotovitve

1. **Arhitektura agenta**: Microsoft Agent Framework ponuja čist, tipsko varen pristop k izdelavi agentov umetne inteligence v .NET
2. **Integracija orodij**: Funkcije z atributom `[Description]` postanejo na voljo agentu kot orodja
3. **Kontekst pogovora**: Upravljanje sej omogoča večizmenične pogovore s celovitim upoštevanjem konteksta
4. **Upravljanje konfiguracije**: Spremenljivke okolja in varno upravljanje poverilnic sledijo najboljšim praksam za .NET
5. **API Microsoft Foundry Responses**: Agent uporablja API Microsoft Foundry Responses prek SDK-ja Azure.AI.Projects

## 🔗 Dodatni viri

- [Dokumentacija Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK-ji Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->