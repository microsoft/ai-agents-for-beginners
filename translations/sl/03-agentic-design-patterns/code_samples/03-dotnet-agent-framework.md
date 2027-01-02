# 🎨 Vzorci načrtovanja agentnih sistemov z Microsoft Foundry (Responses API) (.NET)

## 📋 Cilji učenja

Ta primer prikazuje vzorce načrtovanja za poslovna okolja, namenjene gradnji inteligentnih agentov z uporabo Microsoft Agent Framework v .NET in (Responses API) Microsoft Foundry. Spoznali boste profesionalne vzorce in arhitekturne pristope, zaradi katerih so agenti pripravljeni za produkcijo, enostavni za vzdrževanje in razširljivi.

### Vzorci načrtovanja za poslovna okolja

- 🏭 **Tovarniški vzorec**: Standardizirano ustvarjanje agentov z vbrizgavanjem odvisnosti
- 🔧 **Graditelj**: Konfiguracija in nastavitev agentov s tekočim vmesnikom API
- 🧵 **Vzorci, varni za niti**: Sočasno upravljanje pogovorov
- 📋 **Vzorčni repozitorij**: Urejeno upravljanje orodij in zmogljivosti

## 🎯 Arhitekturne prednosti .NET

### Funkcije za poslovna okolja

- **Statično preverjanje tipov**: Preverjanje med prevajanjem in podpora za IntelliSense
- **Vbrizgavanje odvisnosti**: Vgrajena integracija vsebnika DI
- **Upravljanje konfiguracije**: Vzorca IConfiguration in Options
- **Asinhrono/čakanje**: Prvovrstna podpora za asinhrono programiranje

### Vzorci, pripravljeni za produkcijo

- **Integracija beleženja**: Podpora za ILogger in strukturirano beleženje
- **Preverjanja stanja**: Vgrajeno spremljanje in diagnostika
- **Preverjanje konfiguracije**: Statično preverjanje tipov z opombami podatkov
- **Obravnavanje napak**: Strukturirano upravljanje izjem

## 🔧 Tehnična arhitektura

### Osrednje komponente .NET

- **Microsoft.Extensions.AI**: Poenotene abstrakcije storitev AI
- **Microsoft.Agents.AI**: Ogrodje za orkestracijo agentov za poslovna okolja
- **Microsoft Foundry (Responses API)**: Vzorci odjemalcev API z visoko zmogljivostjo
- **Konfiguracijski sistem**: Integracija z appsettings.json in okoljem

### Implementacija vzorcev načrtovanja

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Prikazani vzorci za poslovna okolja

### 1. **Ustvarjalni vzorci**

- **Tovarna agentov**: Centralizirano ustvarjanje agentov z dosledno konfiguracijo
- **Vzorec graditelja**: Tekoči API za kompleksno konfiguracijo agentov
- **Singleton vzorec**: Upravljanje skupnih virov in konfiguracije
- **Vbrizgavanje odvisnosti**: Ohlapna povezanost in možnost testiranja

### 2. **Vedenjski vzorci**

- **Strategijski vzorec**: Zamenljive strategije izvajanja orodij
- **Ukazni vzorec**: Zaprte operacije agentov z možnostjo razveljavitve/ponovne uveljavitve
- **Opazovalni vzorec**: Upravljanje življenjskega cikla agentov na podlagi dogodkov
- **Vzorčna metoda**: Standardizirani poteki izvajanja agentov

### 3. **Strukturni vzorci**

- **Vmesniški vzorec**: Microsoft Foundry (Responses API) integracijska plast
- **Dekoratorski vzorec**: Razširjanje zmogljivosti agentov
- **Fasadni vzorec**: Poenostavljeni vmesniki za interakcijo z agenti
- **Posredniški vzorec**: Leno nalaganje in predpomnjenje za večjo zmogljivost

## 📚 Načela načrtovanja .NET

### Načela SOLID

- **Enotna odgovornost**: Vsaka komponenta ima en jasen namen
- **Odprto/zaprto**: Razširljivo brez spreminjanja
- **Liskova zamenljivost**: Implementacije orodij na podlagi vmesnikov
- **Ločevanje vmesnikov**: Osredotočeni in povezani vmesniki
- **Obrat odvisnosti**: Odvisnost od abstrakcij, ne konkretnih implementacij

### Čista arhitektura

- **Domenska plast**: Osrednje abstrakcije agentov in orodij
- **Aplikacijska plast**: Orkestracija agentov in poteki dela
- **Infrastrukturna plast**: Microsoft Foundry (Responses API) integracija in zunanje storitve
- **Predstavitvena plast**: Interakcija z uporabnikom in oblikovanje odgovorov

## 🔒 Premisleki za poslovna okolja

### Varnost

- **Upravljanje poverilnic**: Varno ravnanje s ključi API z uporabo IConfiguration
- **Preverjanje vhodnih podatkov**: Statično preverjanje tipov in preverjanje z opombami podatkov
- **Sanitizacija izhodnih podatkov**: Varna obdelava in filtriranje odgovorov
- **Revizijsko beleženje**: Celovito spremljanje operacij

### Zmogljivost

- **Asinhroni vzorci**: Neblokirajoče vhodno/izhodne/operacije
- **Združevanje povezav**: Učinkovito upravljanje odjemalca HTTP
- **Predpomnjenje**: Predpomnjenje odgovorov za večjo zmogljivost
- **Upravljanje virov**: Pravilni vzorci sproščanja in čiščenja virov

### Razširljivost

- **Varnost za niti**: Podpora za sočasno izvajanje agentov
- **Združevanje virov**: Učinkovita uporaba virov
- **Upravljanje obremenitve**: Omejevanje hitrosti in upravljanje povratnega pritiska
- **Spremljanje**: Meritve zmogljivosti in preverjanja stanja

## 🚀 Produkcijska uvedba

- **Upravljanje konfiguracije**: Nastavitve za posamezna okolja
- **Strategija beleženja**: Strukturirano beleženje z ID-ji korelacije
- **Obravnavanje napak**: Globalno obravnavanje izjem z ustreznim okrevanjem
- **Spremljanje**: Application Insights in števci zmogljivosti
- **Testiranje**: Vzorci za enotne teste, integracijske teste in testiranje obremenitve

Ste pripravljeni z .NET graditi inteligentne agente za poslovna okolja? Zasnujmo robustno rešitev! 🏢✨

## 🚀 Začetek

Agenti v tem vzorcu se izvajajo v procesu. Za sklepanje modela kličejo projektni Responses API; v Foundry niso registrirane različice agentov. Nekateri tipi Responses in orodij so v zaklenjenih paketih SDK označeni kot eksperimentalni; primeri te diagnostike izrecno omogočijo.

### Predpogoji

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ali novejši
- Naročnina na [Azure](https://azure.microsoft.com/free/) s projektom Microsoft Foundry in uvedbo modela, ki podpira Responses API
- Vmesnik [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prijavite se z ukazom `az login`

### Zahtevane okoljske spremenljivke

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

Ali pa uporabite dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Oglejte si [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) za celotno kodo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->