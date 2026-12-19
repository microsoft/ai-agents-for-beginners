# 🔍 Explorarea Microsoft Agent Framework - Agent de bază (.NET)

## 📋 Obiective de învățare

Acest exemplu explorează conceptele fundamentale ale Microsoft Agent Framework prin implementarea unui agent de bază în .NET. Veți învăța tipare agentice esențiale și veți înțelege cum funcționează agenții inteligenți în culise, folosind C# # și ecosistemul .NET.

### Ce veți descoperi

- 🏗️ **Arhitectura agentului**: Înțelegerea structurii de bază a agenților AI în .NET
- 🛠️ **Integrarea instrumentelor**: Cum folosesc agenții funcții externe pentru a-și extinde capabilitățile  
- 💬 **Fluxul conversației**: Gestionarea conversațiilor cu mai multe schimburi și a contextului prin administrarea sesiunilor
- 🔧 **Tipare de configurare**: Cele mai bune practici pentru configurarea și gestionarea agenților în .NET

## 🎯 Concepte esențiale abordate

### Principiile cadrelor agentice

- **Autonomie**: Cum iau agenții decizii independente folosind abstracțiile AI din .NET
- **Reactivitate**: Răspunsul la schimbările din mediu și la solicitările utilizatorilor
- **Proactivitate**: Inițierea acțiunilor pe baza obiectivelor și a contextului
- **Capacitate socială**: Interacțiunea în limbaj natural prin sesiuni de agent

### Componente tehnice

- **AIAgent**: Orchestrarea de bază a agenților și gestionarea conversațiilor (.NET)
- **Funcții de instrument**: Extinderea capabilităților agentului cu C# metode și atribute
- **Integrarea Microsoft Foundry**: Utilizarea modelelor lingvistice prin API-ul Responses din Microsoft Foundry
- **Configurare securizată**: Gestionarea punctelor finale pe bază de variabile de mediu

## 🔧 Stiva tehnologică

### Tehnologii de bază

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (API-ul Responses) integrare
- Tipare de utilizare a clientului Azure.AI.Projects
- Configurare pe bază de mediu, folosind mediul procesului

### Capabilitățile agentului

- Înțelegerea și generarea limbajului natural
- Apelarea funcțiilor și utilizarea instrumentelor cu C# atribute
- Răspunsuri adaptate contextului, cu sesiuni de conversație
- Arhitectură extensibilă, cu tipare de injecție a dependențelor

## 📚 Compararea cadrelor de lucru

Acest exemplu demonstrează abordarea Microsoft Agent Framework în comparație cu alte cadre agentice:

| Caracteristică | Microsoft Agent Framework | Alte cadre de lucru |
|---------|-------------------------|------------------|
| **Integrare** | Ecosistem Microsoft nativ | Compatibilitate variată |
| **Simplitate** | API clar și intuitiv | Configurare adesea complexă |
| **Extensibilitate** | Integrare facilă a instrumentelor | Depinde de cadrul de lucru |
| **Pregătit pentru întreprinderi** | Creat pentru mediile de producție | Variază în funcție de cadrul de lucru |

## 🚀 Noțiuni introductive

Agenții din acest exemplu rulează în proces. Ei apelează API-ul Responses al proiectului pentru inferența modelului; nu sunt versiuni de agent înregistrate în Foundry. Pachetele SDK fixate marchează unele tipuri Responses și de instrumente ca experimentale; exemplele activează în mod explicit diagnosticările corespunzătoare.

### Cerințe preliminare

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) sau o versiune ulterioară
- Un abonament [Azure](https://azure.microsoft.com/free/) cu un proiect Microsoft Foundry și o implementare de model compatibilă cu Responses
- Interfața [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — conectați-vă cu `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Sau folosind CLI-ul dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Consultați [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) pentru codul complet.

## 🎓 Idei esențiale

1. **Arhitectura agentului**: Microsoft Agent Framework oferă o abordare clară și sigură din perspectiva tipurilor pentru crearea agenților AI în .NET
2. **Integrarea instrumentelor**: Funcțiile decorate cu `[Description]` atributele devin instrumente disponibile agentului
3. **Contextul conversației**: Gestionarea sesiunilor permite conversații cu mai multe schimburi și conștientizarea completă a contextului
4. **Gestionarea configurării**: Variabilele de mediu și gestionarea securizată a acreditărilor respectă cele mai bune practici .NET
5. **API-ul Responses din Microsoft Foundry**: Agentul folosește API-ul Responses din Microsoft Foundry prin SDK-ul Azure.AI.Projects

## 🔗 Resurse suplimentare

- [Documentația Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK-urile Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplicații .NET cu un singur fișier](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->