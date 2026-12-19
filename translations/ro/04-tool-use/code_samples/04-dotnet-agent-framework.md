# 🛠️ Utilizarea avansată a instrumentelor cu Microsoft Foundry (Responses API) (.NET)

## 📋 Obiective de învățare

Acest notebook demonstrează modele de integrare a instrumentelor la nivel enterprise, folosind Microsoft Agent Framework în .NET cu Microsoft Foundry (Responses API). Veți învăța să construiți agenți sofisticați cu mai multe instrumente specializate, valorificând caracteristicile limbajului C#pentru tipizare strictă și funcționalitățile enterprise ale .NET.

### Capacități avansate ale instrumentelor pe care le veți stăpâni

- 🔧 **Arhitectură cu mai multe instrumente**: Construirea de agenți cu mai multe capacități specializate
- 🎯 **Executarea instrumentelor cu siguranță de tip**: Valorificarea funcționalităților C#disponibile la compilare
- 📊 **Modele de utilizare a instrumentelor la nivel enterprise**: Proiectarea instrumentelor pregătite pentru producție și gestionarea erorilor
- 🔗 **Combinarea instrumentelor**: Combinarea instrumentelor pentru fluxuri de lucru complexe de business

## 🎯 Avantajele arhitecturii .NET pentru instrumente

### Funcționalități enterprise pentru instrumente

- **Validare la compilare**: Tipizarea strictă asigură corectitudinea parametrilor instrumentelor
- **Injecția dependențelor**: Integrarea containerului IoC pentru gestionarea instrumentelor
- **Modele asincrone/Await**: Executarea neblocantă a instrumentelor, cu gestionarea adecvată a resurselor
- **Jurnalizare structurată**: Integrare de jurnalizare încorporată pentru monitorizarea executării instrumentelor

### Modele pregătite pentru producție

- **Gestionarea excepțiilor**: Gestionarea cuprinzătoare a erorilor prin excepții tipizate
- **Gestionarea resurselor**: Modele adecvate de eliberare a resurselor și gestionarea memoriei
- **Monitorizarea performanței**: Metrici și contoare de performanță încorporate
- **Gestionarea configurației**: Configurație cu siguranță de tip și validare

## 🔧 Arhitectura tehnică

### Componente de bază .NET pentru instrumente

- **Microsoft.Extensions.AI**: Strat unificat de abstractizare a instrumentelor
- **Microsoft.Agents.AI**: Orchestrarea instrumentelor la nivel enterprise
- **Microsoft Foundry (Responses API)**: Client API de înaltă performanță, cu gruparea conexiunilor

### Fluxul de executare a instrumentelor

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

## 🛠️ Categorii și modele de instrumente

### 1. **Instrumente de procesare a datelor**

- **Validarea intrărilor**: Tipizare strictă cu adnotări de date
- **Operații de transformare**: Conversia și formatarea datelor cu siguranță de tip
- **Logică de business**: Instrumente de calcul și analiză specifice domeniului
- **Formatarea rezultatelor**: Generarea de răspunsuri structurate

### 2. **Instrumente de integrare** 

- **Conectori API**: Integrarea serviciilor RESTful cu HttpClient
- **Instrumente pentru baze de date**: Integrarea Entity Framework pentru accesul la date
- **Operații cu fișiere**: Operații sigure asupra sistemului de fișiere, cu validare
- **Servicii externe**: Modele de integrare a serviciilor terțe

### 3. **Instrumente utilitare**

- **Procesarea textului**: Utilitare pentru manipularea și formatarea șirurilor de caractere
- **Operații cu data/și ora**: Calcule pentru dată, ținând cont de cultură/și oră
- **Instrumente matematice**: Calcule de precizie și operații statistice
- **Instrumente de validare**: Validarea regulilor de business și verificarea datelor

Sunteți gata să construiți agenți la nivel enterprise, cu funcționalități puternice ale instrumentelor și siguranță de tip în .NET? Haideți să proiectăm soluții de nivel profesional! 🏢⚡

## 🚀 Primii pași

Agenții din acest exemplu rulează în proces. Aceștia apelează Responses API al proiectului pentru inferența modelului; nu sunt versiuni de agenți înregistrate în Foundry. Pachetele SDK fixate marchează unele tipuri Responses și de instrumente ca experimentale; exemplele permit explicit aceste diagnostice.

### Cerințe preliminare

- [SDK-ul .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) sau o versiune mai recentă
- Un abonament [Azure](https://azure.microsoft.com/free/) cu un proiect Microsoft Foundry și o implementare de model compatibilă cu Responses
- Azure CLI [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — autentificați-vă cu `az login`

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Sau folosind dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Consultați [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) pentru codul complet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->