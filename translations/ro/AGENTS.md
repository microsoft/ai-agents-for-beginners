# AGENTS.md

## Prezentarea generală a proiectului

Acest depozit conține „AI Agents for Beginners” — un curs educațional cuprinzător care învață tot ce este necesar pentru a crea agenți AI. Cursul constă în 18 lecții (numerotate de la 00 la 18) care acoperă noțiunile fundamentale, modelele de proiectare, cadrele de lucru, implementarea în producție, agenții/locali, pe dispozitiv, și securitatea agenților AI.

**Tehnologii-cheie:**
- Python 3.12+
- Notebookuri Jupyter pentru învățare interactivă
- Cadre de lucru AI: Microsoft Agent Framework (MAF)
- Platformă cloud: Microsoft Foundry și Microsoft Foundry Agent Service

**Arhitectură:**
- Structură bazată pe lecții (directoare 00-18)
- Fiecare lecție conține: documentație README, exemple de cod (notebookuri Jupyter), și imagini
- Suport multilingv printr-un sistem automatizat de traducere
- Notebookuri Python pentru lecții, care folosesc în principal Microsoft Agent Framework pentru exemple cloud, cu excepții specifice furnizorilor și mediilor de execuție locale

## Comenzi de configurare

### Cerințe preliminare
- Python 3.12 sau o versiune ulterioară
- Abonament Azure (pentru Microsoft Foundry)
- Azure CLI instalat și autentificat (`az login`)

### Configurare inițială

1. **Clonează sau creează un fork al depozitului:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Creează și activează un mediu virtual Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instalează dependențele:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurează variabilele de mediu:**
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
- `AZURE_SEARCH_API_KEY` - Cheia de interogare pentru un index existent. Notebookul Python din Lecția 05 folosește date în memorie.

Autentificare: rulează `az login` înainte de a rula notebookurile (folosește `AzureCliCredential`).

## Fluxul de lucru pentru dezvoltare

### Rularea notebookurilor Jupyter

Fiecare lecție conține mai multe notebookuri Jupyter pentru cadre de lucru diferite:

1. **Pornește Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Navighează la directorul unei lecții** (de ex., `01-intro-to-ai-agents/code_samples/`)

3. **Deschide și rulează notebookurile:**
   - `*-python-agent-framework.ipynb` - Folosind Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Folosind Microsoft Agent Framework (.NET)

### Lucrul cu Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Necesită un abonament Azure
- Folosește `FoundryChatClient` pentru API-ul Responses al proiectului; `as_agent()` creează un agent în proces, nu o resursă în portal.
- Pregătit pentru producție, cu observabilitate integrată
- Model de fișier: `*-python-agent-framework.ipynb`

## Instrucțiuni de testare

Acesta este un depozit educațional cu exemple de cod, nu un proiect de producție cu teste automatizate. Pentru a verifica configurarea și modificările:

### Testare manuală

1. **Testează mediul Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testează rularea notebookurilor:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verifică variabilele de mediu:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Rularea notebookurilor individuale

Deschide notebookurile în Jupyter și execută celulele în ordine. Fiecare notebook este autonom și include:
- Instrucțiuni de import
- Încărcarea configurației
- Implementări exemplificative de agenți
- Rezultate așteptate în celulele Markdown

### Testarea rapidă a agenților implementați

Pentru lecțiile în care un agent este implementat ca agent găzduit în Microsoft Foundry (01, 04, 05, 16), depozitul include cataloage de teste rapide în `tests/` care sunt rulate de fluxul de lucru `.github/workflows/smoke-test.yml` prin intermediul [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) Acestea reprezintă o verificare ușoară după implementare (agentul poate fi accesat și respectă cerințele de bază din prompt?), în completarea fluxului de evaluare din Lecțiile 10 și 16. Consultă [tests/README.md](./tests/README.md) pentru corespondența dintre catalog, lecție și agent. Lecția 17 rulează local cu Foundry Local și nu are un endpoint găzduit, așadar este validată prin rularea directă a notebookului.

## Stilul codului

### Convenții Python

- **Versiune Python**: 3.12+
- **Stilul codului**: Respectă convențiile standard Python PEP 8
- **Notebookuri**: Folosește celule Markdown clare pentru a explica conceptele
- **Importuri**: Grupează importurile din biblioteca standard, de la terți și locale

### Convenții pentru notebookurile Jupyter

- Include celule Markdown descriptive înaintea celulelor de cod
- Adaugă exemple de ieșire în notebookuri pentru referință
- Folosește nume clare pentru variabile, care corespund conceptelor din lecție
- Păstrează ordinea de execuție a notebookului liniară (celula 1 → 2 → 3...)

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
- Fișiere README.md în fiecare director de lecție
- Fișierul README.md principal din rădăcina depozitului
- Sistem automatizat de traducere prin GitHub Actions

### CI/conductă CD

Se găsește în `.github/workflows/`:

1. **co-op-translator.yml** - Traducere automată în peste 50 de limbi
2. **welcome-issue.yml** - Îi întâmpină pe cei care creează probleme noi
3. **welcome-pr.yml** - Îi întâmpină pe cei care contribuie cu cereri de extragere noi

### Implementare

Acesta este un depozit educațional — nu există un proces de implementare. Utilizatorii pot:
1. Crea un fork sau clona depozitul
2. Rula notebookurile local sau în GitHub Codespaces
3. Învăța modificând și experimentând cu exemplele

## Recomandări pentru cererile de extragere

### Înainte de trimitere

1. **Testează modificările:**
   - Rulează complet notebookurile afectate
   - Verifică dacă toate celulele se execută fără erori
   - Asigură-te că rezultatele sunt adecvate

2. **Actualizări ale documentației:**
   - Actualizează README.md dacă adaugi concepte noi
   - Adaugă comentarii în notebookuri pentru codul complex
   - Asigură-te că celulele Markdown explică scopul

3. **Modificări de fișiere:**
   - Evită să incluzi în commit fișiere `.env` de tip (folosește `.env.example`)
   - Nu include în commit `venv/` sau `__pycache__/` directoare
   - Păstrează rezultatele notebookurilor atunci când ilustrează concepte
   - Elimină fișierele temporare și copiile de rezervă ale notebookurilor (`*-backup.ipynb`)

### Formatul titlului cererii de extragere

Folosește titluri descriptive:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Verificări obligatorii

- Notebookurile trebuie să se execute fără erori
- Fișierele README trebuie să fie clare și corecte
- Respectă modelele de cod existente în depozit
- Păstrează consecvența cu celelalte lecții

## Note suplimentare

### Probleme frecvente

1. **Nepotrivirea versiunii Python:**
   - Asigură-te că folosești Python 3.12+
   - Este posibil ca unele pachete să nu funcționeze cu versiuni mai vechi
   - Folosește `python3 -m venv` pentru a specifica explicit versiunea Python

2. **Variabile de mediu:**
   - Creează întotdeauna `.env` din `.env.example`
   - Nu include în commit `.env` fișierul (se află în `.gitignore`)
   - Conectează-te cu `az login` pentru autentificarea Entra ID fără cheie

3. **Conflicte între pachete:**
   - Folosește un mediu virtual nou
   - Instalează din `requirements.txt` în loc să instalezi pachetele individual
   - Este posibil ca unele notebookuri să necesite pachete suplimentare, menționate în celulele Markdown

4. **Servicii Azure:**
   - Serviciile Azure AI necesită un abonament activ
   - Unele caracteristici sunt specifice anumitor regiuni
   - Asigură-te că implementarea modelului Azure OpenAI acceptă API-ul Responses

### Parcurs de învățare

Ordinea recomandată pentru parcurgerea lecțiilor:
1. **00-course-setup** - Începe aici pentru configurarea mediului
2. **01-intro-to-ai-agents** - Înțelege noțiunile fundamentale ale agenților AI
3. **02-explore-agentic-frameworks** - Află despre diferite cadre de lucru
4. **03-agentic-design-patterns** - Modele de proiectare de bază
5. Continuă în ordine cu lecțiile numerotate

### Alegerea cadrului de lucru

Alege cadrul de lucru și mediul de execuție în funcție de obiectivele tale:
- **Majoritatea exemplelor cloud în Python**: Microsoft Agent Framework (MAF) cu `FoundryChatClient`; `as_agent()` creează un agent în proces.
- **Excepții**: Unele exemple apelează direct Azure OpenAI, iar Lecția 17 folosește Foundry Local. Consultă fișierul README al lecției pentru cerințele preliminare.
- **Agenții cu prompturi pe server** necesită un apel explicit pentru crearea versiunii agentului. Găzduirea codului cadrului de lucru este un pas separat de implementare; consultă Lecțiile 02 și 16.

### Obținerea ajutorului

- Alătură-te comunității [Microsoft Foundry de pe Discord](https://aka.ms/ai-agents/discord)
- Consultă fișierele README ale lecțiilor pentru indicații specifice
- Consultă fișierul principal [README.md](./README.md) pentru prezentarea generală a cursului
- Consultă [Configurarea cursului](./00-course-setup/README.md) pentru instrucțiuni detaliate de configurare

### Contribuții

Acesta este un proiect educațional cu sursă deschisă. Contribuțiile sunt binevenite:
- Îmbunătățește exemplele de cod
- Corectează greșeli de scriere sau erori
- Adaugă comentarii explicative
- Sugerează subiecte noi pentru lecții
- Tradu în limbi suplimentare

Consultă [Problemele GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) pentru a afla nevoile curente.

## Context specific proiectului

### Suport multilingv

Acest depozit folosește un sistem automatizat de traducere:
- Sunt acceptate peste 50 de limbi
- Traduceri în directoarele `/translations/<lang-code>/` corespunzătoare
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
- `16-python-agent-framework.ipynb` - Lecția 16, agent de asistență pentru clienți în producție
- `17-local-agent-foundry-local.ipynb` - Lecția 17, agent local cu Foundry Local + Qwen

### Directoare speciale

- `translated_images/` - Imagini localizate pentru traduceri
- `images/` - Imagini originale pentru conținutul în engleză
- `.devcontainer/` - Configurația containerului de dezvoltare VS Code
- `.github/` - Fluxuri de lucru și șabloane GitHub Actions

### Dependențe

Pachete-cheie din `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework și integrările cursului
- `azure-ai-projects` - Proiecte Microsoft Foundry și versiuni de agenți
- `azure-identity` - Autentificare Azure (AzureCliCredential)
- `azure-search-documents` - Integrare Azure AI Search
- `mcp[cli]` - Suport pentru Model Context Protocol

Clienții A2A la distanță opționali folosesc `agent-framework-a2a` și `a2a-sdk`, fixate separat în `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->