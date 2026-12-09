# 🎨 Vzorci agentskega načrtovanja z Microsoft Foundry (Responses API) (.NET)

## 📋 Učni cilji

Ta primer prikazuje vzorce načrtovanja za poslovno rabo pri gradnji inteligentnih agentov z ogrodjem Microsoft Agent Framework v .NET in integracijo Microsoft Foundry (Responses API). Spoznali boste profesionalne vzorce in arhitekturne pristope, zaradi katerih so agenti pripravljeni za produkcijo, enostavni za vzdrževanje in razširljivi.

### Vzorci načrtovanja za poslovno rabo

- 🏭 **Tovarniški vzorec**: Standardizirano ustvarjanje agentov z vstavljanjem odvisnosti
- 🔧 **Graditeljski vzorec**: Prilagodljiva konfiguracija in nastavitev agentov
- 🧵 **Vzorci, varni za uporabo z več nitmi**: Sočasno upravljanje pogovorov
- 📋 **Vzorec repozitorija**: Organizirano upravljanje orodij in zmožnosti

## 🎯 Arhitekturne prednosti, specifične za .NET

### Funkcije za poslovno rabo

- **Stroga tipizacija**: Preverjanje med prevajanjem in podpora za IntelliSense
- **Vstavljanje odvisnosti**: Integracija z vgrajenim vsebnikom DI
- **Upravljanje konfiguracije**: Vzorci IConfiguration in Options
- **Async/Await**: Prvorazredna podpora za asinhrono programiranje

### Vzorci, pripravljeni za produkcijo

- **Integracija beleženja**: Podpora za ILogger in strukturirano beleženje
- **Preverjanja stanja**: Vgrajeno spremljanje in diagnostika
- **Preverjanje konfiguracije**: Stroga tipizacija z atributi za preverjanje podatkov
- **Obravnava napak**: Strukturirano upravljanje izjem

## 🔧 Tehnična arhitektura

### Osrednje komponente .NET

- **Microsoft.Extensions.AI**: Enotne abstrakcije storitev umetne inteligence
- **Microsoft.Agents.AI**: Ogrodje za orkestracijo agentov za poslovno rabo
- **Microsoft Foundry (Responses API)**: Vzorci odjemalca API-ja z visoko zmogljivostjo
- **Konfiguracijski sistem**: Integracija z appsettings.json in okoljem

### Implementacija vzorcev načrtovanja

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Prikazani vzorci za poslovno rabo

### 1. **Vzorci za ustvarjanje**

- **Tovarna agentov**: Centralizirano ustvarjanje agentov z dosledno konfiguracijo
- **Graditeljski vzorec**: Prilagodljiv API za zapleteno konfiguracijo agentov
- **Enojni vzorec**: Skupni viri in upravljanje konfiguracije
- **Vstavljanje odvisnosti**: Šibka sklopljenost in možnost testiranja

### 2. **Vedenjski vzorci**

- **Vzorčni vzorec**: Zamenljive strategije izvajanja orodij
- **Ukazni vzorec**: Inkapsulirane operacije agentov z razveljavitvijo in uveljavitvijo
- **Opazovalni vzorec**: Upravljanje življenjskega cikla agentov na podlagi dogodkov
- **Metoda predloge**: Standardizirani poteki izvajanja agentov

### 3. **Strukturni vzorci**

- **Prilagojevalni vzorec**: Integracijska plast za Microsoft Foundry (Responses API)
- **Dekoracijski vzorec**: Izboljšanje zmožnosti agentov
- **Fasadni vzorec**: Poenostavljeni vmesniki za interakcijo z agenti
- **Posredniški vzorec**: Leno nalaganje in predpomnjenje za boljšo zmogljivost

## 📚 Načela načrtovanja za .NET

### Načela SOLID

- **Enotna odgovornost**: Vsaka komponenta ima en jasen namen
- **Odprto/zaprto**: Razširljivost brez spreminjanja
- **Liskova zamenljivost**: Implementacije orodij na podlagi vmesnikov
- **Ločevanje vmesnikov**: Osredotočeni in povezani vmesniki
- **Obrat odvisnosti**: Odvisnost od abstrakcij, ne od konkretnih implementacij

### Čista arhitektura

- **Domenska plast**: Osrednje abstrakcije agentov in orodij
- **Aplikacijska plast**: Orkestracija agentov in poteki dela
- **Infrastrukturna plast**: Integracija z Microsoft Foundry (Responses API) in zunanjimi storitvami
- **Predstavitvena plast**: Interakcija z uporabniki in oblikovanje odgovorov

## 🔒 Premisleki za poslovno rabo

### Varnost

- **Upravljanje poverilnic**: Varno ravnanje s ključi API z uporabo IConfiguration
- **Preverjanje vhodnih podatkov**: Stroga tipizacija in preverjanje z atributi za podatke
- **Čiščenje izhodnih podatkov**: Varna obdelava in filtriranje odgovorov
- **Revizijsko beleženje**: Celovito sledenje operacijam

### Zmogljivost

- **Asinhroni vzorci**: Neblokirajoče V/I-operacije
- **Združevanje povezav**: Učinkovito upravljanje odjemalcev HTTP
- **Predpomnjenje**: Predpomnjenje odgovorov za večjo zmogljivost
- **Upravljanje virov**: Ustrezno sproščanje in čiščenje virov

### Razširljivost

- **Varna uporaba z več nitmi**: Podpora za sočasno izvajanje agentov
- **Združevanje virov**: Učinkovita uporaba virov
- **Upravljanje obremenitve**: Omejevanje hitrosti in obravnavanje povratnega pritiska
- **Spremljanje**: Meritve zmogljivosti in preverjanja stanja

## 🚀 Produkcijska uvedba

- **Upravljanje konfiguracije**: Nastavitve za posamezna okolja
- **Strategija beleženja**: Strukturirano beleženje z ID-ji korelacije
- **Obravnava napak**: Globalno obravnavanje izjem z ustrezno obnovitvijo
- **Spremljanje**: Application Insights in števci zmogljivosti
- **Testiranje**: Vzorci za enotske in integracijske teste ter obremenitveno testiranje

Ste pripravljeni zgraditi inteligentne agente za poslovno rabo z .NET? Zasnujmo nekaj robustnega! 🏢✨

## 🚀 Začetek

Agenti v tem vzorcu se izvajajo znotraj procesa. Za sklepanje modela kličejo Responses API projekta; v Foundryju niso registrirane različice agentov. Pripete različice paketov SDK nekatere vrste Responses in orodij označujejo kot eksperimentalne; primeri te diagnostike izrecno dovoljujejo.

### Predpogoji

- [SDK za .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejši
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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Ali z uporabo CLI-ja dotnet:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Za celotno kodo glejte [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->