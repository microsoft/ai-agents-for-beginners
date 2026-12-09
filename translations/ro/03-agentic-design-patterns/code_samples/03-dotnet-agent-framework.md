# 🎨 Modele de proiectare agentică cu Microsoft Foundry (Responses API) (.NET)

## 📋 Obiective de învățare

Acest exemplu demonstrează modele de proiectare la nivel de întreprindere pentru crearea agenților inteligenți folosind Microsoft Agent Framework în .NET, cu integrare Microsoft Foundry (Responses API). Veți învăța modele profesionale și abordări arhitecturale care fac agenții pregătiți pentru producție, ușor de întreținut și scalabili.

### Modele de proiectare pentru întreprinderi

- 🏭 **Model Fabrică**: Crearea standardizată a agenților cu injectarea dependențelor
- 🔧 **Model Constructor**: Configurarea și configurarea fluentă a agenților
- 🧵 **Modele sigure pentru fire de execuție**: Gestionarea concurentă a conversațiilor
- 📋 **Model Depozit**: Gestionarea organizată a instrumentelor și capabilităților

## 🎯 Beneficiile arhitecturale specifice .NET

### Funcționalități pentru întreprinderi

- **Tipizare strictă**: Validare la momentul compilării și suport IntelliSense
- **Injectarea dependențelor**: Integrare cu containerul DI încorporat
- **Gestionarea configurației**: Modelele IConfiguration și Options
- **Async/Await**: Suport de primă clasă pentru programarea asincronă

### Modele pregătite pentru producție

- **Integrarea jurnalizării**: Suport pentru ILogger și jurnalizare structurată
- **Verificări de integritate**: Monitorizare și diagnosticare încorporate
- **Validarea configurației**: Tipizare strictă cu adnotări de date
- **Gestionarea erorilor**: Gestionarea structurată a excepțiilor

## 🔧 Arhitectura tehnică

### Componente de bază .NET

- **Microsoft.Extensions.AI**: Abstracții unificate pentru serviciile AI
- **Microsoft.Agents.AI**: Cadru de orchestrare a agenților pentru întreprinderi
- **Microsoft Foundry (Responses API)**: Modele de client API de înaltă performanță
- **Sistemul de configurare**: Integrare cu appsettings.json și mediul

### Implementarea modelelor de proiectare

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Modele pentru întreprinderi demonstrate

### 1. **Modele de creare**

- **Fabrică de agenți**: Crearea centralizată a agenților cu o configurare consecventă
- **Model Constructor**: API fluent pentru configurarea complexă a agenților
- **Model Singleton**: Resurse partajate și gestionarea configurației
- **Injectarea dependențelor**: Cuplare redusă și testabilitate

### 2. **Modele comportamentale**

- **Model Strategie**: Strategii interschimbabile de executare a instrumentelor
- **Model Comandă**: Operațiuni ale agenților încapsulate, cu anulare/refacere
- **Model Observator**: Gestionarea ciclului de viață al agenților bazată pe evenimente
- **Metodă șablon**: Fluxuri de lucru standardizate pentru executarea agenților

### 3. **Modele structurale**

- **Model Adaptor**: Strat de integrare Microsoft Foundry (Responses API)
- **Model Decorator**: Îmbunătățirea capabilităților agenților
- **Model Fațadă**: Interfețe simplificate de interacțiune cu agenții
- **Model Proxy**: Încărcare leneșă și memorare în cache pentru performanță

## 📚 Principii de proiectare .NET

### Principiile SOLID

- **Responsabilitate unică**: Fiecare componentă are un scop clar
- **Deschis/închis**: Extensibil fără modificări
- **Substituția Liskov**: Implementări ale instrumentelor bazate pe interfețe
- **Segregarea interfețelor**: Interfețe axate și coerente
- **Inversarea dependențelor**: Depindeți de abstracții, nu de implementări concrete

### Arhitectură curată

- **Stratul de domeniu**: Abstracții de bază pentru agenți și instrumente
- **Stratul aplicației**: Orchestrarea agenților și fluxurile de lucru
- **Stratul de infrastructură**: Integrarea Microsoft Foundry (Responses API) și servicii externe
- **Stratul de prezentare**: Interacțiunea cu utilizatorul și formatarea răspunsurilor

## 🔒 Aspecte de luat în considerare pentru întreprinderi

### Securitate

- **Gestionarea acreditărilor**: Gestionarea securizată a cheilor API cu IConfiguration
- **Validarea intrărilor**: Tipizare strictă și validare cu adnotări de date
- **Igienizarea ieșirilor**: Procesarea și filtrarea securizată a răspunsurilor
- **Jurnalizare de audit**: Urmărire cuprinzătoare a operațiunilor

### Performanță

- **Modele asincrone**: Operațiuni I/O neblocante
- **Gruparea conexiunilor**: Gestionarea eficientă a clientului HTTP
- **Memorare în cache**: Memorarea în cache a răspunsurilor pentru performanță îmbunătățită
- **Gestionarea resurselor**: Tipare corecte de eliberare și curățare

### Scalabilitate

- **Siguranța firelor de execuție**: Suport pentru executarea concurentă a agenților
- **Gruparea resurselor**: Utilizarea eficientă a resurselor
- **Gestionarea încărcării**: Limitarea ratei și gestionarea contrapresiunii
- **Monitorizare**: Indicatori de performanță și verificări de integritate

## 🚀 Implementarea în producție

- **Gestionarea configurației**: Setări specifice mediului
- **Strategia de jurnalizare**: Jurnalizare structurată cu ID-uri de corelare
- **Gestionarea erorilor**: Gestionarea globală a excepțiilor cu recuperare adecvată
- **Monitorizare**: Application Insights și contoare de performanță
- **Testare**: Teste unitare, teste de integrare și modele de testare a încărcării

Sunteți gata să creați agenți inteligenți la nivel de întreprindere cu .NET? Haideți să proiectăm ceva robust! 🏢✨

## 🚀 Primii pași

Agenții din acest exemplu rulează în proces. Ei apelează API-ul Responses al proiectului pentru inferența modelului; nu sunt versiuni de agenți înregistrate în Foundry. Pachetele SDK fixate marchează unele tipuri Responses și de instrumente ca fiind experimentale; exemplele acceptă explicit aceste diagnostice.

### Cerințe preliminare

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) sau o versiune ulterioară
- Un [abonament Azure](https://azure.microsoft.com/free/) cu un proiect Microsoft Foundry și o implementare de model compatibilă cu Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — conectați-vă cu `az login`

### Variabile de mediu necesare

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

### Codul exemplului

Pentru a rula exemplul de cod,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Sau folosind dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Consultați [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) pentru codul complet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->