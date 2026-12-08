# AGENTS.md

## Pregled projekta

Ovo spremište sadrži „AI Agents for Beginners” — sveobuhvatan obrazovni tečaj koji podučava svemu što je potrebno za izradu AI agenata. Tečaj se sastoji od 18 lekcija (s brojevima od 00 do 18) koje obuhvaćaju osnove, obrasce dizajna, okvire, produkcijsko postavljanje, lokalne/agente na uređaju i sigurnost AI agenata.

**Ključne tehnologije:**
- Python 3.12+
- Jupyter bilježnice za interaktivno učenje
- AI okviri: Microsoft Agent Framework (MAF)
- Platforma u oblaku: Microsoft Foundry i Microsoft Foundry Agent Service

**Arhitektura:**
- Struktura temeljena na lekcijama (direktoriji 00–18)
- Svaka lekcija sadrži: dokumentaciju README, primjere koda (Jupyter bilježnice)i slike
- Podrška za više jezika putem automatiziranog sustava prevođenja
- Python bilježnice kroz lekcije, koje uglavnom koriste Microsoft Agent Framework za primjere u oblaku, uz iznimke specifične za pružatelja usluge i lokalno okruženje izvođenja

## Naredbe za postavljanje

### Preduvjeti
- Python 3.12 ili noviji
- Pretplata na Azure (za Microsoft Foundry)
- Instaliran i autentificiran Azure CLI (`az login`)

### Početno postavljanje

1. **Klonirajte ili račvani kopiju spremišta:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Izradite i aktivirajte Python virtualno okruženje:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instalirajte ovisnosti:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Postavite varijable okruženja:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Obavezne varijable okruženja

Za **Microsoft Foundry** (obavezno):
- `AZURE_AI_PROJECT_ENDPOINT` - krajnja točka projekta Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - naziv implementacije modela (npr. gpt-5-mini)

Za **neobaveznu integraciju pretraživanja u lekciji 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) krajnja točka usluge
- `AZURE_SEARCH_API_KEY` - Ključ upita za postojeći indeks. Python bilježnica u lekciji 05 koristi podatke u memoriji.

Autentifikacija: pokrenite `az login` prije pokretanja bilježnica (koristi `AzureCliCredential`).

## Tijek razvoja

### Pokretanje Jupyter bilježnica

Svaka lekcija sadrži više Jupyter bilježnica za različite okvire:

1. **Pokrenite Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Prijeđite u direktorij lekcije** (npr. `01-intro-to-ai-agents/code_samples/`)

3. **Otvorite i pokrenite bilježnice:**
   - `*-python-agent-framework.ipynb` - Korištenje Microsoft Agent Frameworka (Python)
   - `*-dotnet-agent-framework.ipynb` - Korištenje Microsoft Agent Frameworka (.NET)

### Rad s Microsoft Agent Frameworkom

**Microsoft Agent Framework + Microsoft Foundry:**
- Potrebna je pretplata na Azure
- Koristi `FoundryChatClient` Responses API-ja za projekt; `as_agent()` izrađuje agenta unutar procesa, a ne resurs portala.
- Spremno za produkciju, s ugrađenom mogućnošću praćenja
- Obrazac datoteke: `*-python-agent-framework.ipynb`

## Upute za testiranje

Ovo je obrazovno spremište s primjerima koda, a ne produkcijski kod s automatiziranim testovima. Da biste provjerili postavke i promjene:

### Ručno testiranje

1. **Testirajte Python okruženje:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testirajte izvođenje bilježnica:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Provjerite varijable okruženja:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Pokretanje pojedinačnih bilježnica

Otvorite bilježnice u Jupyteru i izvršavajte ćelije redom. Svaka je bilježnica samostalna i sadrži:
- Naredbe za uvoz
- Učitavanje konfiguracije
- Primjere implementacije agenata
- Očekivane izlaze u ćelijama Markdowna

### Testiranje postavljenih agenata

Za lekcije u kojima je agent postavljen kao agent koji se hostira na Microsoft Foundryju (01, 04, 05, 16), spremište sadrži kataloge testiranja dimom u `tests/` koje pokreće tijek rada `.github/workflows/smoke-test.yml` putem radnje [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . To su lagana provjera nakon postavljanja (je li agent dostupan i slijedi li osnovna očekivanja u vezi s upitima?), koja nadopunjuje tijek evaluacije u lekcijama 10 i 16. Pogledajte [tests/README.md](./tests/README.md) za mapiranje kataloga na lekcije i agente. Lekcija 17 izvodi se lokalno s Foundry Local i nema hostanu krajnju točku, pa se provjerava izravnim pokretanjem bilježnice.

## Stil koda

### Python konvencije

- **Verzija Pythona**: 3.12+
- **Stil koda**: Slijedite standardne Python konvencije PEP 8
- **Bilježnice**: Koristite jasne ćelije Markdowna za objašnjavanje koncepata
- **Uvozi**: Grupirajte uvoze iz standardne biblioteke, biblioteka trećih strana i lokalnih modula

### Konvencije za Jupyter bilježnice

- Prije ćelija koda dodajte opisne ćelije Markdowna
- U bilježnice dodajte primjere izlaza kao referencu
- Koristite jasne nazive varijabli koji odgovaraju konceptima lekcije
- Održavajte linearan redoslijed izvršavanja bilježnice (ćelija 1 → 2 → 3...)

### Organizacija datoteka

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Izrada i postavljanje

### Izrada dokumentacije

Ovo spremište koristi Markdown za dokumentaciju:
- Datoteke README.md u direktoriju svake lekcije
- Glavni README.md u korijenu spremišta
- Automatizirani sustav prevođenja putem GitHub Actions

### CI/CI/CD tijek

Nalazi se u `.github/workflows/`:

1. **co-op-translator.yml** - Automatsko prevođenje na više od 50 jezika
2. **welcome-issue.yml** - Pozdravlja autore novih prijava problema
3. **welcome-pr.yml** - Pozdravlja suradnike koji šalju nove zahtjeve za povlačenje

### Postavljanje

Ovo je obrazovno spremište — nema postupka postavljanja. Korisnici mogu:
1. Račvati ili klonirati spremište
2. Pokretati bilježnice lokalno ili u GitHub Codespacesu
3. Učiti mijenjanjem i isprobavanjem primjera

## Smjernice za zahtjeve za povlačenje

### Prije slanja

1. **Testirajte promjene:**
   - U potpunosti pokrenite zahvaćene bilježnice
   - Provjerite izvršavaju li se sve ćelije bez pogrešaka
   - Provjerite jesu li izlazi primjereni

2. **Ažuriranja dokumentacije:**
   - Ažurirajte README.md ako dodajete nove koncepte
   - Dodajte komentare u bilježnice za složen kod
   - Pobrinite se da ćelije Markdowna objašnjavaju svrhu

3. **Promjene datoteka:**
   - Izbjegavajte slanje `.env` datoteka (upotrijebite `.env.example`)
   - Nemojte slati `venv/` ni `__pycache__/` direktorije
   - Zadržite izlaze bilježnica kada prikazuju koncepte
   - Uklonite privremene datoteke i sigurnosne kopije bilježnica (`*-backup.ipynb`)

### Oblik naslova zahtjeva za povlačenje

Koristite opisne naslove:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Obavezne provjere

- Bilježnice bi se trebale izvršavati bez pogrešaka
- Datoteke README trebale bi biti jasne i točne
- Slijedite postojeće obrasce koda u spremištu
- Održavajte dosljednost s ostalim lekcijama

## Dodatne napomene

### Česte zamke

1. **Nepodudaranje verzije Pythona:**
   - Provjerite je li u upotrebi Python 3.12+
   - Neki paketi možda neće raditi sa starijim verzijama
   - Upotrijebite `python3 -m venv` za izričito određivanje verzije Pythona

2. **Varijable okruženja:**
   - Uvijek izradite `.env` iz `.env.example`
   - Nemojte slati `.env` datoteku (nalazi se u `.gitignore`)
   - Prijavite se pomoću `az login` za autentifikaciju Entra ID bez ključa

3. **Sukobi paketa:**
   - Upotrijebite novo virtualno okruženje
   - Instalirajte iz `requirements.txt` umjesto pojedinačnih paketa
   - Neke bilježnice mogu zahtijevati dodatne pakete navedene u ćelijama Markdowna

4. **Azure usluge:**
   - Za Azure AI usluge potrebna je aktivna pretplata
   - Neke su značajke dostupne samo u određenim regijama
   - Provjerite podržava li implementacija modela Azure OpenAI Responses API

### Put učenja

Preporučeni redoslijed prolaska kroz lekcije:
1. **00-course-setup** - Ovdje počnite s postavljanjem okruženja
2. **01-intro-to-ai-agents** - Upoznajte osnove AI agenata
3. **02-explore-agentic-frameworks** - Upoznajte različite okvire
4. **03-agentic-design-patterns** - Osnovni obrasci dizajna
5. Nastavite redom kroz lekcije označene brojevima

### Odabir okvira

Odaberite okvir i okruženje izvođenja prema svojim ciljevima:
- **Većina Python primjera u oblaku**: Microsoft Agent Framework (MAF) s `FoundryChatClient`; `as_agent()` izrađuje agenta unutar procesa.
- **Iznimke**: Neki primjeri izravno pozivaju Azure OpenAI, a lekcija 17 koristi Foundry Local. U README datoteci lekcije provjerite preduvjete.
- **Agenti s upitima na strani poslužitelja** zahtijevaju izričit poziv za izradu verzije agenta. Hostanje koda okvira zaseban je korak postavljanja; pogledajte lekcije 02 i 16.

### Pomoć

- Pridružite se poslužitelju [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Za konkretne upute pogledajte README datoteke lekcija
- U glavnom dokumentu [README.md](./README.md) potražite pregled tečaja
- Pogledajte [Postavljanje tečaja](./00-course-setup/README.md) za detaljne upute za postavljanje

### Doprinosi

Ovo je otvoreni obrazovni projekt. Dobrodošli su doprinosi:
- Poboljšajte primjere koda
- Ispravite tipfelere ili pogreške
- Dodajte pojašnjavajuće komentare
- Predložite teme za nove lekcije
- Prevedite na dodatne jezike

Pogledajte [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) za aktualne potrebe.

## Kontekst specifičan za projekt

### Podrška za više jezika

Ovo spremište koristi automatizirani sustav prevođenja:
- Podržano je više od 50 jezika
- Prijevodi se nalaze u direktorijima `/translations/<lang-code>/` direktorijima
- Tijek rada GitHub Actionsa obrađuje ažuriranja prijevoda
- Izvorne datoteke na engleskom nalaze se u korijenu spremišta

### Struktura lekcija

Svaka lekcija slijedi dosljedan obrazac:
1. Sličica videozapisa s poveznicom
2. Pisani sadržaj lekcije (README.md)
3. Primjeri koda u više okvira
4. Ciljevi učenja i preduvjeti
5. Poveznice na dodatne materijale za učenje

### Nazivi primjera koda

Oblik: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lekcija 1, MAF Python
- `14-sequential.ipynb` - Lekcija 14, napredni obrasci MAF-a
- `16-python-agent-framework.ipynb` - Lekcija 16, produkcijski agent za korisničku podršku
- `17-local-agent-foundry-local.ipynb` - Lekcija 17, lokalni agent s Foundry Local + Qwen

### Posebni direktoriji

- `translated_images/` - Lokalizirane slike za prijevode
- `images/` - Izvorne slike za sadržaj na engleskom
- `.devcontainer/` - Konfiguracija razvojnog spremnika za VS Code
- `.github/` - Tijekovi rada i predlošci GitHub Actionsa

### Ovisnosti

Ključni paketi iz `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework i integracije za tečaj
- `azure-ai-projects` - Projekti Microsoft Foundry i verzije agenata
- `azure-identity` - Azure autentifikacija (AzureCliCredential)
- `azure-search-documents` - Integracija s Azure AI Searchom
- `mcp[cli]` - Podrška za Model Context Protocol

Neobavezni udaljeni klijenti A2A koriste `agent-framework-a2a` i `a2a-sdk`, koji su zasebno fiksirani na određenu verziju u `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->