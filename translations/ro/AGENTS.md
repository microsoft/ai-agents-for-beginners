# AGENTS.md

## Prezentarea generală a proiectului

Acest depozit conține „AI Agents for Beginners” — un curs educațional cuprinzător care predă tot ce este necesar pentru a crea agenți AI. Cursul cuprinde 18 lecții (numerotate 00-18) care acoperă fundamentele, modelele de proiectare, cadrele de lucru, implementarea în producție, agenții locali/pe dispozitiv și securitatea agenților AI.

**Tehnologii cheie:**
- Python 3.12+
- Jupyter Notebooks pentru învățare interactivă
- Cadre de lucru AI: Microsoft Agent Framework (MAF)
- Platformă cloud: Microsoft Foundry și Microsoft Foundry Agent Service

**Arhitectură:**
- Structură bazată pe lecții (directoarele 00-18)
- Fiecare lecție conține: documentație README, exemple de cod (notebook-uri Jupyter)și imagini
- Suport multilingv printr-un sistem automat de traducere
- Notebook-uri Python în cadrul lecțiilor, care folosesc în principal Microsoft Agent Framework pentru exemplele cloud, cu excepții specifice furnizorilor și mediilor de execuție locale

## Comenzi de configurare

### Cerințe preliminare
- Python 3.12 sau o versiune ulterioară
- Abonament Azure (pentru Microsoft Foundry)
- Azure CLI instalat și autentificat (`az login`)

### Configurare inițială

1. **Clonați sau creați un fork al depozitului:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Creați și activați un mediu virtual Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instalați dependențele:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurați variabilele de mediu:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variabile de mediu necesare

Pentru **Microsoft Foundry** (Obligatoriu):
- `AZURE_AI_PROJECT_ENDPOINT` - Endpointul proiectului Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Numele implementării modelului (de ex., gpt-5-mini)

Pentru **integrarea opțională de căutare din Lecția 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) endpointul serviciului
- `AZURE_SEARCH_API_KEY` - Cheia de interogare pentru un index existent. Notebook-ul Python din Lecția 05 folosește date în memorie.

Autentificare: Rulați `az login` înainte de a executa notebook-urile (folosește `AzureCliCredential`).

## Fluxul de lucru pentru dezvoltare

### Rularea notebook-urilor Jupyter

Fiecare lecție conține mai multe notebook-uri Jupyter pentru cadre de lucru diferite:

1. **Porniți Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Navigați la directorul unei lecții** (de ex., `01-intro-to-ai-agents/code_samples/`)

3. **Deschideți și rulați notebook-urile:**
   - `*-python-agent-framework.ipynb` - Folosind Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Folosind Microsoft Agent Framework (.NET)

### Lucrul cu Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Necesită un abonament Azure
- Folosește `FoundryChatClient` pentru API-ul Responses al proiectului; `as_agent()` creează un agent în proces, nu o resursă în portal.
- Pregătit pentru producție, cu observabilitate integrată
- Model de fișier: `*-python-agent-framework.ipynb`

## Instrucțiuni de testare

Acesta este un depozit educațional cu exemple de cod, nu cod de producție însoțit de teste automate. Pentru a verifica configurarea și modificările:

### Testare manuală

1. **Testați mediul Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testați executarea notebook-urilor:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verificați variabilele de mediu:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Rularea notebook-urilor individuale

Deschideți notebook-urile în Jupyter și executați celulele în ordine. Fiecare notebook este autonom și include:
- Instrucțiuni de import
- Încărcarea configurației
- Exemple de implementări ale agenților
- Rezultate așteptate în celulele Markdown

### Testarea sumară a agenților implementați

Pentru lecțiile în care un agent este implementat ca agent găzduit de Microsoft Foundry (01, 04, 05, 16), depozitul include cataloage de testare sumară în `tests/` care sunt rulate de fluxul de lucru `.github/workflows/smoke-test.yml` prin intermediul acțiunii [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Acestea reprezintă o verificare simplă după implementare (pentru a afla dacă agentul este accesibil și respectă așteptările de bază privind prompturile), completând conducta de evaluare din Lecțiile 10 și 16. Consultați [testele/README.md](./tests/README.md) pentru corespondența dintre catalog, lecție și agent. Lecția 17 se execută local cu Foundry Local și nu are un endpoint găzduit, așa că validarea se face rulând direct notebook-ul.

## Stilul codului

### Convenții Python

- **Versiune Python**: 3.12+
- **Stilul codului**: Respectați convențiile standard Python PEP 8
- **Notebook-uri**: Folosiți celule Markdown clare pentru a explica conceptele
- **Importuri**: Grupați importurile din biblioteca standard, terțe și locale

### Convenții pentru notebook-uri Jupyter

- Includeți celule Markdown descriptive înaintea celulelor de cod
- Adăugați exemple de rezultate în notebook-uri, ca referință
- Folosiți nume clare pentru variabile, corespunzătoare conceptelor lecției
- Păstrați ordinea de executare a notebook-ului liniară (celula 1 → 2 → 3...)

### Organizarea fișierelor

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Compilare și implementare

### Crearea documentației

Acest depozit folosește Markdown pentru documentație:
- Fișiere README.md în dosarul fiecărei lecții
- Fișierul README.md principal din rădăcina depozitului
- Sistem automat de traducere prin GitHub Actions

### CI/Conductă CD

Se găsește în `.github/workflows/`:

1. **co-op-translator.yml** - Traducere automată în peste 50 de limbi
2. **welcome-issue.yml** - Îi întâmpină pe cei care deschid probleme noi
3. **welcome-pr.yml** - Îi întâmpină pe colaboratorii care trimit cereri de integrare noi

### Implementare

Acesta este un depozit educațional — nu există un proces de implementare. Utilizatorii pot:
1. Să creeze un fork sau să cloneze depozitul
2. Să ruleze notebook-urile local sau în GitHub Codespaces
3. Să învețe modificând și experimentând cu exemplele

## Instrucțiuni pentru cererile de integrare

### Înainte de trimitere

1. **Testați modificările:**
   - Rulați complet notebook-urile afectate
   - Verificați dacă toate celulele se execută fără erori
   - Asigurați-vă că rezultatele sunt adecvate

2. **Actualizări ale documentației:**
   - Actualizați README.md dacă adăugați concepte noi
   - Adăugați comentarii în notebook-uri pentru codul complex
   - Asigurați-vă că celulele Markdown explică scopul

3. **Modificări ale fișierelor:**
   - Evitați să includeți în commit fișierele `.env` și folosiți (folosiți `.env.example`)
   - Nu includeți în commit `venv/` sau `__pycache__/` directoarele
   - Păstrați rezultatele notebook-urilor atunci când ilustrează concepte
   - Eliminați fișierele temporare și copiile de rezervă ale notebook-urilor (`*-backup.ipynb`)

### Formatul titlului cererii de integrare

Folosiți titluri descriptive:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Verificări obligatorii

- Notebook-urile trebuie să se execute fără erori
- Fișierele README trebuie să fie clare și corecte
- Respectați modelele de cod existente în depozit
- Păstrați consecvența cu celelalte lecții

## Note suplimentare

### Probleme frecvente

1. **Nepotrivirea versiunii Python:**
   - Asigurați-vă că folosiți Python 3.12+
   - Este posibil ca unele pachete să nu funcționeze cu versiuni mai vechi
   - Folosiți `python3 -m venv` pentru a specifica explicit versiunea Python

2. **Variabile de mediu:**
   - Creați întotdeauna `.env` din `.env.example`
   - Nu includeți în commit fișierul `.env` fișierul (se află în `.gitignore`)
   - Conectați-vă cu `az login` pentru autentificare Entra ID fără chei

3. **Conflicte între pachete:**
   - Folosiți un mediu virtual nou
   - Instalați din `requirements.txt` în loc să instalați pachetele individual
   - Unele notebook-uri pot necesita pachete suplimentare, menționate în celulele Markdown

4. **Servicii Azure:**
   - Serviciile Azure AI necesită un abonament activ
   - Unele caracteristici sunt specifice anumitor regiuni
   - Asigurați-vă că implementarea modelului Azure OpenAI acceptă API-ul Responses

### Parcurs de învățare

Ordinea recomandată pentru parcurgerea lecțiilor:
1. **00-course-setup** - Începeți aici pentru configurarea mediului
2. **01-intro-to-ai-agents** - Înțelegeți fundamentele agenților AI
3. **02-explore-agentic-frameworks** - Aflați despre diferite cadre de lucru
4. **03-agentic-design-patterns** - Modele de proiectare de bază
5. Continuați în ordine prin lecțiile numerotate

### Alegerea cadrului de lucru

Alegeți cadrul de lucru și mediul de execuție în funcție de obiectivele dvs.:
- **Majoritatea exemplelor Python pentru cloud**: Microsoft Agent Framework (MAF) cu `FoundryChatClient`; `as_agent()` creează un agent în proces.
- **Excepții**: Unele exemple apelează direct Azure OpenAI, iar Lecția 17 folosește Foundry Local. Consultați fișierul README al lecției pentru cerințele preliminare.
- **Agenții de prompturi pe server** necesită un apel explicit pentru crearea versiunii agentului. Găzduirea codului unui cadru de lucru este un pas separat de implementare; consultați Lecțiile 02 și 16.

### Ajutor

- Alăturați-vă [serverului Discord Microsoft Foundry Community](https://aka.ms/ai-agents/discord)
- Consultați fișierele README ale lecțiilor pentru recomandări specifice
- Consultați fișierul principal [README.md](./README.md) pentru o prezentare generală a cursului
- Consultați [Configurarea cursului](./00-course-setup/README.md) pentru instrucțiuni detaliate de configurare

### Contribuții

Acesta este un proiect educațional cu sursă deschisă. Contribuțiile sunt binevenite:
- Îmbunătățiți exemplele de cod
- Corectați greșelile de scriere sau erorile
- Adăugați comentarii explicative
- Propuneți subiecte noi pentru lecții
- Traduceți în alte limbi

Consultați [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) pentru a afla nevoile actuale.

## Context specific proiectului

### Suport multilingv

Acest depozit folosește un sistem automat de traducere:
- Peste 50 de limbi acceptate
- Traducerile se află în directoarele `/translations/<lang-code>/` directoare
- Fluxul de lucru GitHub Actions gestionează actualizările traducerilor
- Fișierele sursă în limba engleză se află în rădăcina depozitului

### Structura lecțiilor

Fiecare lecție urmează un model consecvent:
1. Miniatură video cu link
2. Conținutul scris al lecției (README.md)
3. Exemple de cod în mai multe cadre de lucru
4. Obiective de învățare și cerințe preliminare
5. Resurse suplimentare de învățare, accesibile prin linkuri

### Denumirea exemplelor de cod

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lecția 1, MAF Python
- `14-sequential.ipynb` - Lecția 14, modele avansate MAF
- `16-python-agent-framework.ipynb` - Lecția 16, agent de asistență pentru clienți, pregătit pentru producție
- `17-local-agent-foundry-local.ipynb` - Lecția 17, agent local cu Foundry Local + Qwen

### Directoare speciale

- `translated_images/` - Imagini localizate pentru traduceri
- `images/` - Imagini originale pentru conținutul în limba engleză
- `.devcontainer/` - Configurația containerului de dezvoltare VS Code
- `.github/` - Fluxuri de lucru și șabloane GitHub Actions

### Dependențe

Pachete cheie din `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework și integrările cursului
- `azure-ai-projects` - Proiecte Microsoft Foundry și versiuni de agenți
- `azure-identity` - Autentificare Azure (AzureCliCredential)
- `azure-search-documents` - Integrare Azure AI Search
- `mcp[cli]` - Compatibilitate cu Model Context Protocol

Clienții A2A la distanță opționali folosesc `agent-framework-a2a` și `a2a-sdk`, fixate separat în `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->