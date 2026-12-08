# 🛠️ Utilizarea avansată a instrumentelor cu Microsoft Foundry (Responses API) (.NET)

## 📋 Obiective de învățare

Acest notebook demonstrează tipare de integrare a instrumentelor la nivel de întreprindere, folosind Microsoft Agent Framework în .NET cu Microsoft Foundry (Responses API). Vei învăța să creezi agenți sofisticați cu mai multe instrumente specializate, valorificând tipizarea puternică din C# și funcționalitățile pentru întreprinderi din .NET.

### Capacități avansate ale instrumentelor pe care le vei stăpâni

- 🔧 **Arhitectură cu mai multe instrumente**: Crearea agenților cu mai multe capacități specializate
- 🎯 **Executarea instrumentelor cu siguranță de tipuri**: Valorificarea validării la compilare din C#
- 📊 **Tipare de instrumente pentru întreprinderi**: Proiectarea instrumentelor pregătite pentru producție și gestionarea erorilor
- 🔗 **Compunerea instrumentelor**: Combinarea instrumentelor pentru fluxuri de lucru complexe de business

## 🎯 Avantajele arhitecturii instrumentelor în .NET

### Funcționalități ale instrumentelor pentru întreprinderi

- **Validare la compilare**: Tipizarea puternică asigură corectitudinea parametrilor instrumentelor
- **Injecția dependențelor**: Integrarea containerului IoC pentru gestionarea instrumentelor
- **Tipare Async/Await**: Executarea neblocantă a instrumentelor, cu gestionarea adecvată a resurselor
- **Jurnalizare structurată**: Integrare încorporată a jurnalizării pentru monitorizarea execuției instrumentelor

### Tipare pregătite pentru producție

- **Gestionarea excepțiilor**: Gestionarea cuprinzătoare a erorilor cu excepții tipizate
- **Gestionarea resurselor**: Tipare adecvate de eliberare a resurselor și gestionarea memoriei
- **Monitorizarea performanței**: Metrici și contoare de performanță încorporate
- **Gestionarea configurației**: Configurație sigură din punct de vedere al tipurilor, cu validare

## 🔧 Arhitectura tehnică

### Componentele de bază ale instrumentelor .NET

- **Microsoft.Extensions.AI**: Strat unificat de abstractizare a instrumentelor
- **Microsoft.Agents.AI**: Orchestrare a instrumentelor la nivel de întreprindere
- **Microsoft Foundry (Responses API)**: Client API de înaltă performanță, cu grupare de conexiuni

### Fluxul de execuție a instrumentelor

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

## 🛠️ Categorii și tipare de instrumente

### 1. **Instrumente de procesare a datelor**

- **Validarea intrărilor**: Tipizare puternică folosind adnotări de date
- **Operații de transformare**: Conversia și formatarea datelor cu siguranță de tipuri
- **Logică de business**: Instrumente de calcul și analiză specifice domeniului
- **Formatarea ieșirilor**: Generarea de răspunsuri structurate

### 2. **Instrumente de integrare** 

- **Conectori API**: Integrarea serviciilor RESTful cu HttpClient
- **Instrumente pentru baze de date**: Integrarea Entity Framework pentru accesul la date
- **Operații cu fișiere**: Operații securizate asupra sistemului de fișiere, cu validare
- **Servicii externe**: Tipare de integrare a serviciilor terțe

### 3. **Instrumente utilitare**

- **Procesarea textului**: Utilitare pentru manipularea și formatarea șirurilor de caractere
- **Operații cu date și ore**: Calcule de dată și oră adaptate culturii
- **Instrumente matematice**: Calcule de precizie și operații statistice
- **Instrumente de validare**: Validarea regulilor de business și verificarea datelor

Ești gata să creezi agenți la nivel de întreprindere, cu capacități puternice de utilizare a instrumentelor și siguranță de tipuri în .NET? Hai să proiectăm câteva soluții de nivel profesional! 🏢⚡

## 🚀 Noțiuni introductive

Agenții din acest exemplu rulează în proces. Aceștia apelează API-ul Responses al proiectului pentru inferența modelului; nu sunt versiuni de agent înregistrate în Foundry. Pachetele SDK fixate marchează unele tipuri Responses și de instrumente ca fiind experimentale; exemplele optează explicit pentru activarea acestor diagnostice.

### Cerințe preliminare

- [SDK-ul .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) sau o versiune ulterioară
- Un [abonament Azure](https://azure.microsoft.com/free/) cu un proiect Microsoft Foundry și o implementare de model compatibilă cu Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — autentifică-te cu `az login`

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

### Cod exemplu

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

Consultă [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) pentru codul complet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->