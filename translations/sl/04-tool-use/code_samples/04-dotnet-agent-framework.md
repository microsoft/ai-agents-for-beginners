# 🛠️ Napredna uporaba orodij z Microsoft Foundry (Responses API) (.NET)

## 📋 Cilji učenja

Ta zvezek prikazuje vzorce integracije orodij na ravni podjetij z uporabo ogrodja Microsoft Agent Framework v .NET z Microsoft Foundry (Responses API). Naučili se boste graditi napredne agente z več specializiranimi orodji ter izkoristiti močno tipizacijo jezika C# in poslovne funkcije okolja .NET.

### Napredne zmožnosti orodij, ki jih boste osvojili

- 🔧 **Arhitektura z več orodji**: Gradnja agentov z več specializiranimi zmožnostmi
- 🎯 **Izvajanje orodij z varnostjo tipov**: Izkoriščanje preverjanja med prevajanjem v jeziku C#
- 📊 **Vzorci orodij za podjetja**: Zasnova orodij, pripravljena za produkcijo, in obravnava napak
- 🔗 **Sestavljanje orodij**: Združevanje orodij za zapletene poslovne poteke dela

## 🎯 Prednosti arhitekture orodij v .NET

### Funkcije orodij za podjetja

- **Preverjanje med prevajanjem**: Močna tipizacija zagotavlja pravilnost parametrov orodij
- **Vstavljanje odvisnosti**: Integracija vsebnika IoC za upravljanje orodij
- **Vzorci Async/Await**: Neblokirajoče izvajanje orodij z ustreznim upravljanjem virov
- **Strukturirano beleženje**: Vgrajena integracija beleženja za spremljanje izvajanja orodij

### Vzorci, pripravljeni za produkcijo

- **Obravnava izjem**: Celovito upravljanje napak z izjema določenih tipov
- **Upravljanje virov**: Ustrezni vzorci sproščanja virov in upravljanje pomnilnika
- **Spremljanje zmogljivosti**: Vgrajene metrike in števci zmogljivosti
- **Upravljanje konfiguracije**: Varna tipizacija konfiguracije s preverjanjem

## 🔧 Tehnična arhitektura

### Osrednje komponente orodij v .NET

- **Microsoft.Extensions.AI**: Poenotena plast abstrakcije orodij
- **Microsoft.Agents.AI**: Orkestracija orodij na ravni podjetij
- **Microsoft Foundry (Responses API)**: Visokozmogljiv odjemalec API-ja z združevanjem povezav

### Cevovod izvajanja orodij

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

## 🛠️ Kategorije orodij in vzorci

### 1. **Orodja za obdelavo podatkov**

- **Preverjanje vhodnih podatkov**: Močna tipizacija z opombami o podatkih
- **Operacije pretvorbe**: Pretvarjanje in oblikovanje podatkov z varnostjo tipov
- **Poslovna logika**: Orodja za izračune in analize, prilagojena področju
- **Oblikovanje izhodnih podatkov**: Ustvarjanje strukturiranih odgovorov

### 2. **Orodja za integracijo** 

- **Povezovalniki API-jev**: Integracija storitev RESTful z HttpClient
- **Orodja za podatkovne zbirke**: Integracija Entity Framework za dostop do podatkov
- **Operacije z datotekami**: Varne operacije z datotečnim sistemom s preverjanjem
- **Zunanje storitve**: Vzorci integracije storitev drugih ponudnikov

### 3. **Pomožna orodja**

- **Obdelava besedila**: Pripomočki za obdelavo in oblikovanje nizov
- **Operacije z datumom in časom**: Izračuni datuma in časa, prilagojeni jezikovnim nastavitvam
- **Matematična orodja**: Natančni izračuni in statistične operacije
- **Orodja za preverjanje**: Preverjanje poslovnih pravil in podatkov

Ste pripravljeni graditi agente na ravni podjetij z zmogljivimi orodji, ki zagotavljajo varnost tipov, v .NET? Zasnujmo nekaj profesionalnih rešitev! 🏢⚡

## 🚀 Začetek

Agenti v tem vzorcu se izvajajo znotraj procesa. Za sklepanje modela pokličejo API projekta Responses; v Foundryju niso registrirane različice agentov. V pripetih paketih SDK so nekatere vrste Responses in orodij označene kot eksperimentalne; primeri se za te diagnostike izrecno odločijo.

### Pogoji

- [SDK za .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejši
- [Naročnina na Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry in uvedbo modela, združljivega z Responses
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

Za zagon primera kode,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Ali z uporabo ukazne vrstice dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Za celotno kodo glejte [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->