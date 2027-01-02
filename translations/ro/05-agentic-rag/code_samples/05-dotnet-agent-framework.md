# 🔍 RAG pentru întreprinderi cu Microsoft Foundry (.NET)

## 📋 Obiective de învățare

Folosiți Microsoft Agent Framework și un agent Microsoft Foundry cu versiuni pentru a răspunde la o întrebare despre asigurarea de călătorie pe baza documentului furnizat `document.md`.

- Încărcați documentul și așteptați să se termine indexarea într-un depozit vectorial.
- Atribuiți agentului un instrument File Search limitat la acel depozit.
- Solicitați un răspuns cu citări. Încercați o întrebare fără legătură pentru a vedea dacă agentul respectă instrucțiunea de a refuza.
- Eliminați fișierul încărcat, depozitul și versiunea agentului după exercițiu.

## 🎯 Arhitectura RAG pentru întreprinderi

### Componente de bază pentru întreprinderi
- **Microsoft Foundry**: Platformă AI gestionată pentru întreprinderi, cu securitate și conformitate
- **Agenți cu versiuni**: O definiție declarativă a agentului Foundry leagă File Search de depozitul vectorial al acestei rulări
- **Gestionarea depozitelor vectoriale**: Indexarea și regăsirea documentelor la nivel de întreprindere
- **Integrarea identității**: Autentificare Microsoft Entra ID și control al accesului bazat pe roluri

### Beneficiile .NET pentru întreprinderi
- **Siguranța tipurilor**: Validarea operațiunilor RAG și a structurilor de date la compilare
- **Performanță asincronă**: Procesare a documentelor și operațiuni de căutare neblocante
- **Gestionarea memoriei**: Utilizarea eficientă a resurselor pentru colecții mari de documente
- **Modele de integrare**: Integrare nativă a serviciilor Azure cu injecția dependențelor

## 🏗️ Arhitectură tehnică

### Fluxul RAG pentru întreprinderi
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Componente de bază .NET
- **Azure.AI.Projects**: Creați un agent cu versiuni și obțineți clienți pentru fișiere, depozite vectoriale și Responses cu domeniu de aplicare la nivel de proiect.
- **Azure.Identity**: Folosiți `AzureCliCredential` după `az login`.
- **Microsoft Agent Framework**: Adaptați clientul Responses asociat versiunii la un `AIAgent` și adresați întrebarea într-un `AgentSession`.

## 🔧 Caracteristici și beneficii pentru întreprinderi

Secțiunile despre securitate, scalare și implementare descriu aspecte de care trebuie ținut cont la extinderea acestui exemplu, nu controale implementate de demonstrație.

### Securitate și conformitate
- **Integrarea Microsoft Entra ID**: Gestionarea identității și autentificarea la nivel de întreprindere
- **Acces bazat pe roluri**: Permisiuni detaliate pentru accesul la documente și operațiuni
- **Protecția datelor**: Criptare în repaus și în tranzit pentru documente sensibile
- **Jurnalizarea auditurilor**: Urmărire completă a activității pentru cerințele de conformitate

### Performanță și scalabilitate
- **Gruparea conexiunilor**: Gestionarea eficientă a conexiunilor la serviciile Azure
- **Procesare asincronă**: Operațiuni neblocante pentru scenarii cu debit ridicat
- **Strategii de memorare în cache**: Memorare inteligentă în cache a documentelor accesate frecvent
- **Echilibrarea încărcării**: Procesare distribuită pentru implementări de mari dimensiuni

### Gestionare și monitorizare
- **Verificări de stare**: Monitorizare integrată pentru componentele sistemului RAG
- **Indicatori de performanță**: Analize detaliate ale calității căutării și timpilor de răspuns
- **Gestionarea erorilor**: Gestionare completă a excepțiilor cu politici de reîncercare
- **Gestionarea configurației**: Setări specifice mediului, cu validare

## ⚙️ Cerințe preliminare și configurare

Rulați din `05-agentic-rag/code_samples` astfel încât `document.md` să se rezolve. Folosiți un nucleu C# (.NET Interactive) pentru notebook. Pachetele SDK cu versiuni fixate marchează unele tipuri Responses și de instrumente ca experimentale; exemplele activează explicit diagnosticele respective.

**Mediul de dezvoltare:**
- .NET 10 SDK sau o versiune ulterioară
- Visual Studio cu suport pentru .NET 10 sau VS Code cu extensia C# extensie
- Abonament Azure cu acces la Microsoft Foundry

**Pachete NuGet necesare:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Mediu și permisiuni:** Conectați-vă cu `az login`. Identitatea dvs. trebuie să aibă rolul **Foundry User** în proiect pentru a crea versiunea agentului și a folosi File Search. Urmați instrucțiunile din [Configurarea cursului](../../00-course-setup/README.md) pentru a verifica accesul la proiect. Setați aceste variabile shell sau introduceți-le într-un fișier `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Implementarea trebuie să accepte Responses și File Search. Aplicația încarcă doar fișierul furnizat `document.md`, așteaptă indexarea, apoi interoghează versiunea pe care a creat-o. Încearcă să șteargă versiunea respectivă, depozitul vectorial și fișierul încărcat în `finally`. Dacă rularea este întreruptă, verificați dacă au rămas resurse în proiect.

## 📊 Modele RAG pentru întreprinderi

### Modele de gestionare a documentelor
- **Încărcare în bloc**: Procesarea eficientă a colecțiilor mari de documente
- **Actualizări incrementale**: Adăugarea și modificarea documentelor în timp real
- **Controlul versiunilor**: Versionarea documentelor și urmărirea modificărilor
- **Gestionarea metadatelor**: Atribute și taxonomie bogate pentru documente

### Modele de căutare și regăsire
- **Căutare hibridă**: Combinarea căutării semantice cu cea după cuvinte-cheie pentru rezultate optime
- **Căutare cu fațete**: Filtrare și clasificare multidimensională
- **Ajustarea relevanței**: Algoritmi personalizați de scorare pentru cerințe specifice domeniului
- **Clasificarea rezultatelor**: Clasificare avansată cu integrarea logicii de business

### Modele de securitate
- **Securitate la nivel de document**: Control detaliat al accesului pentru fiecare document
- **Clasificarea datelor**: Etichetare automată a sensibilității și protecție
- **Jurnale de audit**: Jurnalizare completă a tuturor operațiunilor RAG
- **Protecția confidențialității**: Capacități de detectare și redactare a informațiilor de identificare personală (PII)

## 🔒 Caracteristici de securitate pentru întreprinderi

### Autentificare și autorizare
`AIProjectClient` folosește identitatea dvs. Azure CLI. Atribuirea rolurilor în proiect, nu instrucțiunile din prompt, determină cine poate crea agenți sau citi fișierele încărcate.

### Protecția datelor
- **Criptare**: Criptare integrală pentru documente și indici de căutare
- **Controale de acces**: Integrare cu Microsoft Entra ID pentru permisiuni de utilizator și grup
- **Rezidența datelor**: Controale privind localizarea geografică a datelor pentru conformitate
- **Copiere de rezervă și recuperare**: Capacități automate de copiere de rezervă și recuperare în caz de dezastru

## 📈 Optimizarea performanței

### Modele de procesare asincronă
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Gestionarea memoriei
- **Procesare în flux**: Gestionați documente mari fără probleme de memorie
- **Gruparea resurselor**: Reutilizarea eficientă a resurselor costisitoare
- **Colectarea memoriei neutilizate**: Modele optimizate de alocare a memoriei
- **Gestionarea conexiunilor**: Gestionarea corespunzătoare a ciclului de viață al conexiunilor la serviciile Azure

### Strategii de memorare în cache
- **Memorarea în cache a interogărilor**: Memorați în cache căutările executate frecvent
- **Memorarea în cache a documentelor**: Memorare în cache în memorie a documentelor accesate intens
- **Memorarea în cache a indicilor**: Memorare optimizată în cache a indicilor vectoriali
- **Memorarea în cache a rezultatelor**: Memorare inteligentă în cache a răspunsurilor generate

## 📊 Cazuri de utilizare în întreprinderi

### Gestionarea cunoștințelor
- **Wiki corporativ**: Căutare inteligentă în bazele de cunoștințe ale companiei
- **Politici și proceduri**: Îndrumări automatizate privind conformitatea și procedurile
- **Materiale de instruire**: Asistență inteligentă pentru învățare și dezvoltare
- **Baze de date de cercetare**: Sisteme de analiză a lucrărilor academice și de cercetare

### Asistență pentru clienți
- **Bază de cunoștințe pentru asistență**: Răspunsuri automatizate pentru serviciul clienți
- **Documentația produselor**: Regăsirea inteligentă a informațiilor despre produse
- **Ghiduri de depanare**: Asistență contextuală pentru rezolvarea problemelor
- **Sisteme de întrebări frecvente**: Generarea dinamică a întrebărilor frecvente din colecții de documente

### Conformitate cu reglementările
- **Analiza documentelor juridice**: Inteligență aplicată contractelor și documentelor juridice
- **Monitorizarea conformității**: Verificarea automatizată a conformității cu reglementările
- **Evaluarea riscurilor**: Analiza și raportarea riscurilor pe baza documentelor
- **Asistență pentru audit**: Descoperirea inteligentă a documentelor pentru audituri

## 🚀 Implementare în producție

### Monitorizare și observabilitate
- **Application Insights**: Telemetrie detaliată și monitorizarea performanței
- **Indicatori personalizați**: Urmărirea și alertarea indicatorilor KPI specifici activității
- **Urmărire distribuită**: Urmărirea solicitărilor de la un capăt la altul, între servicii
- **Tablouri de bord privind starea de funcționare**: Vizualizarea în timp real a stării și performanței sistemului

### Scalabilitate și fiabilitate
- **Scalare automată**: Scalare automată în funcție de încărcare și indicatorii de performanță
- **Disponibilitate ridicată**: Implementare în mai multe regiuni, cu capacități de comutare în caz de defecțiune
- **Testarea încărcării**: Validarea performanței în condiții de încărcare la nivel de întreprindere
- **Recuperare în caz de dezastru**: Proceduri automate de copiere de rezervă și recuperare

Sunteți gata să creați sisteme RAG pentru întreprinderi, capabile să gestioneze documente sensibile la scară largă? Să proiectăm sisteme inteligente de gestionare a cunoștințelor pentru întreprinderi! 🏢📖✨

## Implementarea codului

[Ediția pentru notebook](./05-dotnet-agent-framework.ipynb) · [Aplicația bazată pe fișiere](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Pentru a rula exemplul:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Sau folosiți `dotnet run` direct:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Codul demonstrează:

1. **Instalarea pachetelor**: Instalarea pachetelor NuGet necesare pentru Azure AI Agents
2. **Configurarea mediului**: Încărcarea setărilor pentru punctul final și modelul Microsoft Foundry
3. **Încărcarea documentului**: Încărcarea unui document pentru procesarea RAG
4. **Crearea depozitului vectorial**: Crearea unui depozit vectorial pentru căutare semantică
5. **Configurarea agentului**: Configurarea unui agent AI cu capacități de căutare în fișiere
6. **Executarea interogărilor**: Executarea interogărilor asupra documentului încărcat

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->