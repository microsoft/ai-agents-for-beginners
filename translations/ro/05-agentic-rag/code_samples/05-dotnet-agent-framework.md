# 🔍 RAG pentru întreprinderi cu Microsoft Foundry (.NET)

## 📋 Obiective de învățare

Folosiți Microsoft Agent Framework și un agent Microsoft Foundry versionat pentru a răspunde la o întrebare despre asigurarea de călătorie, folosind `document.md` furnizat.

- Încărcați documentul și așteptați finalizarea indexării într-un depozit vectorial.
- Atribuiți agentului un instrument File Search cu acces limitat la acel depozit.
- Solicitați un răspuns cu citări. Încercați o întrebare fără legătură pentru a vedea dacă agentul respectă instrucțiunea de a refuza.
- Eliminați fișierul încărcat, depozitul și versiunea agentului după exercițiu.

## 🎯 Arhitectura RAG pentru întreprinderi

### Componente esențiale pentru întreprinderi
- **Microsoft Foundry**: Platformă AI gestionată pentru întreprinderi, cu securitate și conformitate
- **Agenți versionați**: O definiție declarativă a agentului Foundry asociază File Search cu depozitul vectorial al acestei rulări
- **Gestionarea depozitelor vectoriale**: Indexarea și regăsirea documentelor la nivel de întreprindere
- **Integrarea identității**: Autentificare Microsoft Entra ID și control al accesului bazat pe roluri

### Avantajele .NET pentru întreprinderi
- **Siguranța tipurilor**: Validare în timpul compilării pentru operațiunile RAG și structurile de date
- **Performanță asincronă**: Procesare a documentelor și operațiuni de căutare neblocante
- **Gestionarea memoriei**: Utilizare eficientă a resurselor pentru colecții mari de documente
- **Modele de integrare**: Integrare nativă cu serviciile Azure prin injectarea dependențelor

## 🏗️ Arhitectură tehnică

### Fluxul RAG pentru întreprinderi
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Componente esențiale .NET
- **Azure.AI.Projects**: Creează un agent versionat și obține clienți pentru fișiere, depozite vectoriale și Responses cu scopul limitat la proiect.
- **Azure.Identity**: Folosiți `AzureCliCredential` după `az login`.
- **Microsoft Agent Framework**: Adaptați clientul Responses asociat versiunii la un `AIAgent` și adresați întrebarea într-un `AgentSession`.

## 🔧 Funcții și avantaje pentru întreprinderi

Secțiunile despre securitate, scalare și implementare descriu aspecte de luat în considerare pentru extinderea acestui exemplu, nu controale implementate de demonstrație.

### Securitate și conformitate
- **Integrarea Microsoft Entra ID**: Gestionarea identităților și autentificarea la nivel de întreprindere
- **Acces bazat pe roluri**: Permisiuni granulare pentru accesul la documente și operațiuni
- **Protecția datelor**: Criptare în repaus și în tranzit pentru documentele sensibile
- **Jurnalizarea auditurilor**: Urmărire cuprinzătoare a activităților pentru cerințele de conformitate

### Performanță și scalabilitate
- **Gruparea conexiunilor**: Gestionare eficientă a conexiunilor la serviciile Azure
- **Procesare asincronă**: Operațiuni neblocante pentru scenarii cu debit ridicat
- **Strategii de memorare în cache**: Memorare inteligentă în cache a documentelor accesate frecvent
- **Echilibrarea încărcării**: Procesare distribuită pentru implementări la scară largă

### Gestionare și monitorizare
- **Verificări de integritate**: Monitorizare încorporată pentru componentele sistemului RAG
- **Indicatori de performanță**: Analize detaliate privind calitatea căutării și timpii de răspuns
- **Gestionarea erorilor**: Gestionare cuprinzătoare a excepțiilor, cu politici de reîncercare
- **Gestionarea configurației**: Setări specifice mediului, cu validare

## ⚙️ Cerințe preliminare și configurare

Rulați din `05-agentic-rag/code_samples` pentru ca `document.md` să fie rezolvat. Folosiți un nucleu C# (.NET Interactive) pentru notebook. Pachetele SDK fixate la versiuni anume marchează unele tipuri Responses și de instrumente ca experimentale; exemplele activează explicit opțiunile pentru aceste diagnostice.

**Mediu de dezvoltare:**
- .NET 10 SDK sau o versiune ulterioară
- Visual Studio cu suport pentru .NET 10 sau VS Code cu extensia C#
- Abonament Azure cu acces la Microsoft Foundry

**Pachete NuGet necesare:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Mediu și permisiuni:** Conectați-vă folosind `az login`. Identitatea dvs. are nevoie de rolul **Foundry User** în proiect pentru a crea versiunea agentului și a folosi File Search. Urmați [Configurarea cursului](../../00-course-setup/README.md) pentru a verifica accesul la proiect. Setați aceste variabile de shell sau introduceți-le într-un fișier `.env` care nu este urmărit:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Implementarea trebuie să accepte Responses și File Search. Aplicația încarcă doar `document.md` furnizat, așteaptă indexarea, apoi interoghează versiunea pe care a creat-o. Încearcă să șteargă versiunea, depozitul vectorial și fișierul încărcat în `finally`. Dacă o rulare este întreruptă, verificați dacă au rămas elemente în proiect.

## 📊 Modele RAG pentru întreprinderi

### Modele de gestionare a documentelor
- **Încărcare în masă**: Procesare eficientă a colecțiilor mari de documente
- **Actualizări incrementale**: Adăugare și modificare a documentelor în timp real
- **Controlul versiunilor**: Versionarea documentelor și urmărirea modificărilor
- **Gestionarea metadatelor**: Atribute și taxonomie bogate pentru documente

### Modele de căutare și regăsire
- **Căutare hibridă**: Combinarea căutării semantice și după cuvinte-cheie pentru rezultate optime
- **Căutare cu fațete**: Filtrare și clasificare multidimensională
- **Ajustarea relevanței**: Algoritmi de scor personalizați pentru cerințe specifice domeniului
- **Clasificarea rezultatelor**: Clasificare avansată cu integrarea logicii de afaceri

### Modele de securitate
- **Securitate la nivel de document**: Control granular al accesului pentru fiecare document
- **Clasificarea datelor**: Etichetarea și protecția automată a sensibilității
- **Jurnale de audit**: Jurnalizare cuprinzătoare a tuturor operațiunilor RAG
- **Protecția confidențialității**: Capacități de detectare și redactare a informațiilor de identificare personală

## 🔒 Funcții de securitate pentru întreprinderi

### Autentificare și autorizare
`AIProjectClient` folosește identitatea dvs. Azure CLI. Atribuirile de roluri în proiect, nu instrucțiunile din prompt, determină cine poate crea agenți sau citi fișierele încărcate.

### Protecția datelor
- **Criptare**: Criptare de la un capăt la altul pentru documente și indecșii de căutare
- **Controale de acces**: Integrare cu Microsoft Entra ID pentru permisiunile utilizatorilor și grupurilor
- **Localizarea datelor**: Controale privind locația geografică a datelor pentru conformitate
- **Copii de rezervă și recuperare**: Capacități automate de creare a copiilor de rezervă și de recuperare în caz de dezastru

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
- **Procesare în flux**: Gestionarea documentelor mari fără probleme de memorie
- **Gruparea resurselor**: Reutilizarea eficientă a resurselor costisitoare
- **Colectarea gunoiului**: Modele optimizate de alocare a memoriei
- **Gestionarea conexiunilor**: Gestionarea adecvată a ciclului de viață al conexiunilor la serviciile Azure

### Strategii de memorare în cache
- **Memorarea în cache a interogărilor**: Memorarea în cache a căutărilor executate frecvent
- **Memorarea în cache a documentelor**: Memorarea în cache în memorie a documentelor accesate frecvent
- **Memorarea în cache a indecșilor**: Memorare optimizată în cache a indecșilor vectoriali
- **Memorarea în cache a rezultatelor**: Memorarea inteligentă în cache a răspunsurilor generate

## 📊 Cazuri de utilizare RAG în întreprinderi

### Gestionarea cunoștințelor
- **Wiki corporativ**: Căutare inteligentă în bazele de cunoștințe ale companiei
- **Politici și proceduri**: Îndrumări automate privind conformitatea și procedurile
- **Materiale de instruire**: Asistență inteligentă pentru învățare și dezvoltare
- **Baze de date de cercetare**: Sisteme de analiză a lucrărilor academice și de cercetare

### Asistență pentru clienți
- **Bază de cunoștințe pentru asistență**: Răspunsuri automate pentru serviciul clienți
- **Documentație de produs**: Regăsirea inteligentă a informațiilor despre produse
- **Ghiduri de depanare**: Asistență contextuală pentru rezolvarea problemelor
- **Sisteme FAQ**: Generarea dinamică de întrebări frecvente din colecții de documente

### Conformitate cu reglementările
- **Analiza documentelor juridice**: Analiza inteligentă a contractelor și documentelor juridice
- **Monitorizarea conformității**: Verificarea automată a conformității cu reglementările
- **Evaluarea riscurilor**: Analiza și raportarea riscurilor pe baza documentelor
- **Asistență pentru audit**: Descoperirea inteligentă a documentelor pentru audituri

## 🚀 Implementarea în producție

### Monitorizare și observabilitate
- **Application Insights**: Telemetrie detaliată și monitorizarea performanței
- **Indicatori personalizați**: Urmărirea și alertarea pentru indicatorii KPI specifici activității
- **Urmărire distribuită**: Urmărirea cererilor de la un capăt la altul, între servicii
- **Tablouri de bord pentru integritatea sistemului**: Vizualizarea în timp real a stării și performanței sistemului

### Scalabilitate și fiabilitate
- **Scalare automată**: Scalare automată pe baza încărcării și a indicatorilor de performanță
- **Disponibilitate ridicată**: Implementare în mai multe regiuni, cu capacități de comutare în caz de defecțiune
- **Testarea încărcării**: Validarea performanței în condiții de încărcare la nivel de întreprindere
- **Recuperare în caz de dezastru**: Proceduri automate de creare a copiilor de rezervă și de recuperare

Sunteți gata să construiți sisteme RAG de nivel enterprise, capabile să gestioneze documente sensibile la scară largă? Haideți să proiectăm sisteme inteligente de gestionare a cunoștințelor pentru întreprinderi! 🏢📖✨

## Implementarea codului

[Ediția pentru notebook](./05-dotnet-agent-framework.ipynb) · [Aplicația bazată pe fișiere](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Pentru a rula exemplul:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Sau folosiți direct `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Codul demonstrează:

1. **Instalarea pachetelor**: Instalarea pachetelor NuGet necesare pentru Azure AI Agents
2. **Configurarea mediului**: Încărcarea punctului final Microsoft Foundry și a setărilor modelului
3. **Încărcarea documentului**: Încărcarea unui document pentru procesarea RAG
4. **Crearea depozitului vectorial**: Crearea unui depozit vectorial pentru căutarea semantică
5. **Configurarea agentului**: Configurarea unui agent AI cu funcții de căutare în fișiere
6. **Executarea interogărilor**: Rularea interogărilor asupra documentului încărcat

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->