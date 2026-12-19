# 🤝 Sisteme de fluxuri de lucru multi-agent pentru întreprinderi (.NET)

## 📋 Obiective de învățare

Acest notebook demonstrează cum să construiți sisteme multi-agent sofisticate, de nivel enterprise, folosind Microsoft Agent Framework în .NET cu Microsoft Foundry (Responses API). Veți învăța să orchestrați mai mulți agenți specializați care lucrează împreună prin fluxuri de lucru structurate, valorificând funcționalitățile .NET pentru întreprinderi și creând soluții pregătite pentru producție.

**Capacități multi-agent pentru întreprinderi pe care le veți dezvolta:**
- 👥 **Colaborarea agenților**: Coordonarea agenților cu siguranță de tipuri și validare la compilare
- 🔄 **Orchestrarea fluxurilor de lucru**: Definirea declarativă a fluxurilor de lucru cu modelele asincrone din .NET
- 🎭 **Specializarea rolurilor**: Personalități și domenii de expertiză ale agenților cu tipuri puternice
- 🏢 **Integrare pentru întreprinderi**: Modele pregătite pentru producție, cu monitorizare și gestionarea erorilor

## ⚙️ Cerințe preliminare și configurare

Agenții din acest exemplu rulează în proces. Ei apelează Responses API al proiectului pentru inferența modelului; nu sunt versiuni de agenți înregistrate în Foundry. Unele tipuri Responses și de instrumente din pachetele SDK fixate sunt marcate ca experimentale; exemplele permit explicit aceste diagnostice.

**Mediul de dezvoltare:**
- SDK .NET 10 sau o versiune ulterioară
- Visual Studio cu suport pentru .NET 10 sau VS Code cu extensia C# extensie
- Proiect Microsoft Foundry cu o implementare de model compatibilă cu Responses; autentificați-vă folosind `az login`

**Pachete NuGet necesare:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configurarea mediului** (variabile shell sau un fișier neînregistrat `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Exemplu de cod

Codul complet funcțional pentru această lecție este disponibil în fișierul C însoțitor# fișier: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

Acest sistem de flux de lucru multi-agent creează un serviciu de recomandări de călătorie și hoteluri cu doi agenți specializați:

1. **Agentul de recepție**: Un agent de turism care oferă recomandări de activități și locuri
2. **Agentul concierge**: Analizează recomandările pentru a se asigura că oferă experiențe autentice, care nu sunt turistice

Agenții lucrează împreună într-un flux de lucru în care:
- Agentul de recepție primește solicitarea inițială de călătorie
- Agentul concierge analizează și îmbunătățește recomandarea
- Fluxul de lucru transmite răspunsurile în timp real

## Concepte-cheie

### Coordonarea agenților
Exemplul demonstrează coordonarea agenților cu siguranță de tipuri, folosind Microsoft Agent Framework și validarea la compilare.

### Orchestrarea fluxurilor de lucru
Folosește definirea declarativă a fluxurilor de lucru cu modelele asincrone din .NET pentru a conecta mai mulți agenți într-o conductă.

### Răspunsuri transmise în flux
Implementează transmiterea în timp real a răspunsurilor agenților folosind enumerabile asincrone și o arhitectură bazată pe evenimente.

### Integrare pentru întreprinderi
Prezintă modele pregătite pentru producție, inclusiv:
- Configurarea variabilelor de mediu
- Gestionarea sigură a acreditărilor
- Gestionarea erorilor
- Procesarea asincronă a evenimentelor

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->