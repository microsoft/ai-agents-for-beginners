# 🤝 Sisteme enterprise de fluxuri de lucru cu mai mulți agenți (.NET)

## 📋 Obiective de învățare

Acest notebook demonstrează cum să construiești sisteme sofisticate cu mai mulți agenți, de nivel enterprise, folosind Microsoft Agent Framework în .NET cu Microsoft Foundry (Responses API). Vei învăța să orchestrezi mai mulți agenți specializați care lucrează împreună prin fluxuri de lucru structurate, folosind funcționalitățile enterprise ale .NET pentru soluții pregătite pentru producție.

**Capacități enterprise pentru mai mulți agenți pe care le vei construi:**
- 👥 **Colaborarea agenților**: Coordonarea agenților cu verificarea siguranței tipurilor la compilare
- 🔄 **Orchestrarea fluxurilor de lucru**: Definirea declarativă a fluxurilor de lucru cu modele asincrone din .NET
- 🎭 **Specializarea rolurilor**: Personalități și domenii de expertiză ale agenților definite cu tipuri stricte
- 🏢 **Integrare enterprise**: Modele pregătite pentru producție, cu monitorizare și tratarea erorilor

## ⚙️ Cerințe preliminare și configurare

Agenții din acest exemplu rulează în proces. Ei apelează API-ul Responses al proiectului pentru inferența modelului; nu sunt versiuni de agenți înregistrate în Foundry. Pachetele SDK fixate marchează unele tipuri Responses și de instrumente ca fiind experimentale; exemplele activează explicit diagnosticele aferente.

**Mediul de dezvoltare:**
- .NET 10 SDK sau o versiune ulterioară
- Visual Studio cu suport pentru .NET 10 sau VS Code cu extensia C#
- Proiect Microsoft Foundry cu o implementare de model compatibilă cu Responses; conectează-te cu `az login`

**Pachete NuGet necesare:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configurarea mediului** (variabile shell sau un fișier `.env` care nu este urmărit de sistemul de control al versiunilor):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Exemplu de cod

Codul complet funcțional pentru această lecție este disponibil în fișierul C# care o însoțește: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Pentru a rula exemplul:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Sau folosind .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Ce demonstrează acest exemplu

Acest sistem de fluxuri de lucru cu mai mulți agenți creează un serviciu de recomandări de călătorie pentru un hotel, cu doi agenți specializați:

1. **Agentul FrontDesk**: Un agent de turism care oferă recomandări de activități și locuri
2. **Agentul Concierge**: Analizează recomandările pentru a se asigura că oferă experiențe autentice, neturistice

Agenții lucrează împreună într-un flux de lucru în care:
- Agentul FrontDesk primește solicitarea inițială de călătorie
- Agentul Concierge analizează și rafinează recomandarea
- Fluxul de lucru transmite răspunsurile în timp real

## Concepte cheie

### Coordonarea agenților
Exemplul demonstrează coordonarea agenților cu verificarea siguranței tipurilor la compilare, folosind Microsoft Agent Framework.

### Orchestrarea fluxurilor de lucru
Folosește definirea declarativă a fluxurilor de lucru și modelele asincrone din .NET pentru a conecta mai mulți agenți într-un pipeline.

### Răspunsuri în flux continuu
Implementează transmiterea în flux continuu, în timp real, a răspunsurilor agenților, folosind enumerabile asincrone și o arhitectură bazată pe evenimente.

### Integrare enterprise
Prezintă modele pregătite pentru producție, inclusiv:
- Configurarea variabilelor de mediu
- Gestionarea securizată a acreditărilor
- Tratarea erorilor
- Procesarea asincronă a evenimentelor

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->