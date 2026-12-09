# 🔍 Raziskovanje ogrodja Microsoft Agent Framework – osnovni agent (.NET)

## 📋 Cilji učenja

V tem primeru boste raziskali temeljne koncepte ogrodja Microsoft Agent Framework z osnovno implementacijo agenta v .NET. Spoznali boste temeljne agentske vzorce in razumeli, kako inteligentni agenti delujejo v ozadju z uporabo C# in ekosistema .NET.

### Kaj boste spoznali

- 🏗️ **Arhitektura agentov**: Razumevanje osnovne strukture agentov UI v .NET
- 🛠️ **Integracija orodij**: Kako agenti uporabljajo zunanje funkcije za razširitev zmogljivosti  
- 💬 **Potek pogovora**: Upravljanje večkrožnih pogovorov in konteksta z upravljanjem sej
- 🔧 **Vzorci konfiguracije**: Najboljše prakse za nastavitev in upravljanje agentov v .NET

## 🎯 Obravnavani ključni koncepti

### Načela agentskih ogrodij

- **Avtonomija**: Kako agenti sprejemajo samostojne odločitve z uporabo abstrakcij UI v .NET
- **Odzivnost**: Odzivanje na spremembe v okolju in uporabniške vnose
- **Proaktivnost**: Prevzemanje pobude na podlagi ciljev in konteksta
- **Družabnost**: Komuniciranje v naravnem jeziku prek sej agentov

### Tehnične komponente

- **AIAgent**: Osrednja orkestracija agentov in upravljanje pogovorov (.NET)
- **Funkcije orodij**: Razširjanje zmogljivosti agentov z metodami in atributi C#
- **Integracija z Microsoft Foundry**: Uporaba jezikovnih modelov prek API-ja Responses za Microsoft Foundry
- **Varna konfiguracija**: Upravljanje končnih točk na podlagi okolja

## 🔧 Tehnološki sklad

### Osnovne tehnologije

- Microsoft Agent Framework (.NET)
- Integracija z Microsoft Foundry (API Responses)
- Vzorci uporabe odjemalca Azure.AI.Projects
- Konfiguracija na podlagi okolja iz procesnega okolja

### Zmogljivosti agentov

- Razumevanje in generiranje naravnega jezika
- Klicanje funkcij in uporaba orodij z atributi C#
- Odzivi, prilagojeni kontekstu, s sejami pogovorov
- Razširljiva arhitektura z vzorci vbrizgavanja odvisnosti

## 📚 Primerjava ogrodij

Ta primer prikazuje pristop ogrodja Microsoft Agent Framework v primerjavi z drugimi agentskimi ogrodji:

| Funkcija | Microsoft Agent Framework | Druga ogrodja |
|---------|-------------------------|------------------|
| **Integracija** | Izvorni Microsoftov ekosistem | Različna združljivost |
| **Preprostost** | Čist, intuitiven API | Pogosto zapletena nastavitev |
| **Razširljivost** | Preprosta integracija orodij | Odvisno od ogrodja |
| **Pripravljenost za podjetja** | Zasnovano za produkcijsko okolje | Odvisno od ogrodja |

## 🚀 Začetek

Agenti v tem vzorcu se izvajajo v procesu. Za sklepanje modela kličejo projektni API Responses; v Foundryju niso registrirane različice agentov. Pripete različice paketov SDK nekatere vrste Responses in orodij označujejo kot eksperimentalne; primeri se na tovrstna opozorila izrecno naročijo.

### Predpogoji

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejši
- [Naročnina na Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry in uvedbo modela, ki podpira Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se z `az login`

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

Za zagon primera kode

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Ali z uporabo orodja dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Celotno kodo najdete v [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs).

## 🎓 Ključne ugotovitve

1. **Arhitektura agentov**: Microsoft Agent Framework omogoča čist in tipsko varen pristop k ustvarjanju agentov UI v .NET
2. **Integracija orodij**: Funkcije, označene z atributi `[Description]`, postanejo agentu na voljo kot orodja
3. **Kontekst pogovora**: Upravljanje sej omogoča večkrožne pogovore s popolnim upoštevanjem konteksta
4. **Upravljanje konfiguracije**: Spremenljivke okolja in varno ravnanje s poverilnicami sledijo najboljšim praksam za .NET
5. **API Responses za Microsoft Foundry**: Agent uporablja API Responses za Microsoft Foundry prek SDK-ja Azure.AI.Projects

## 🔗 Dodatni viri

- [Dokumentacija za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK-ji za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikacije .NET z eno datoteko](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->