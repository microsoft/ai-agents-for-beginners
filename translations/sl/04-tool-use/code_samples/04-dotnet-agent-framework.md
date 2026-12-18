# 🛠️ Napredna uporaba orodij z Microsoft Foundry (Responses API) (.NET)

## 📋 Učni cilji

Ta zvezek prikazuje vzorce integracije orodij na ravni podjetij z uporabo ogrodja Microsoft Agent Framework v .NET in Microsoft Foundry (Responses API). Naučili se boste graditi napredne agente z več specializiranimi orodji ter izkoriščati#strog sistem tipov jezika C# in poslovne funkcije .NET.

### Napredne zmožnosti orodij, ki jih boste osvojili

- 🔧 **Arhitektura z več orodji**: Izdelava agentov z več specializiranimi zmožnostmi
- 🎯 **Tipsko varno izvajanje orodij**: Izkoriščanje#preverjanja med prevajanjem v jeziku C#
- 📊 **Vzorci uporabe orodij v podjetjih**: Zasnova orodij in obravnava napak, pripravljeni za produkcijo
- 🔗 **Sestavljanje orodij**: Kombiniranje orodij za zapletene poslovne poteke dela

## 🎯 Prednosti arhitekture orodij .NET

### Funkcije za podjetja

- **Preverjanje med prevajanjem**: Strogo tipiziranje zagotavlja pravilnost parametrov orodij
- **Vstavljanje odvisnosti**: Integracija vsebnika IoC za upravljanje orodij
- **Asinhroni/vzorci Await**: Neblokirno izvajanje orodij z ustreznim upravljanjem virov
- **Strukturirano beleženje**: Vgrajena integracija beleženja za spremljanje izvajanja orodij

### Vzorci, pripravljeni za produkcijo

- **Obravnava izjem**: Celovito upravljanje napak s tipsko določenimi izjemami
- **Upravljanje virov**: Ustrezni vzorci sproščanja virov in upravljanje pomnilnika
- **Spremljanje zmogljivosti**: Vgrajene metrike in števci zmogljivosti
- **Upravljanje konfiguracije**: Tipsko varna konfiguracija s preverjanjem veljavnosti

## 🔧 Tehnična arhitektura

### Osrednje komponente orodij .NET

- **Microsoft.Extensions.AI**: Poenotena abstrakcijska plast za orodja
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

- **Preverjanje vhodnih podatkov**: Strogo tipiziranje z opombami podatkov
- **Operacije pretvorbe**: Tipsko varna pretvorba in oblikovanje podatkov
- **Poslovna logika**: Orodja za izračunavanje in analizo, prilagojena domeni
- **Oblikovanje izhodnih podatkov**: Ustvarjanje strukturiranih odgovorov

### 2. **Orodja za integracijo** 

- **Povezovalniki API-jev**: Integracija RESTful storitev z uporabo HttpClient
- **Orodja za podatkovne zbirke**: Integracija Entity Framework za dostop do podatkov
- **Datotečne operacije**: Varne operacije datotečnega sistema s preverjanjem veljavnosti
- **Zunanje storitve**: Vzorci integracije storitev tretjih oseb

### 3. **Pomožna orodja**

- **Obdelava besedila**: Pripomočki za obdelavo in oblikovanje nizov
- **Datum/in časovne operacije**: Izračuni datuma in/časa, prilagojeni kulturi
- **Matematična orodja**: Natančni izračuni in statistične operacije
- **Orodja za preverjanje**: Preverjanje poslovnih pravil in podatkov

Ste pripravljeni v .NET graditi agente za podjetja z zmogljivimi, tipsko varnimi orodji? Zasnujmo profesionalne rešitve! 🏢⚡

## 🚀 Začnite

Agenti v tem vzorcu se izvajajo v procesu. Za sklepanje modela kličejo projektni Responses API; v Foundryju niso registrirane različice agentov. Pripete različice paketov SDK označujejo nekatere vrste Responses in orodij kot eksperimentalne; primeri izrecno omogočijo te diagnostične možnosti.

### Predpogoji

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejši
- Naročnina [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry in uvedbo modela, ki podpira Responses
- Vmesnik [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se z ukazom `az login`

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Ali pa uporabite dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Oglejte si [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) za celotno kodo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->