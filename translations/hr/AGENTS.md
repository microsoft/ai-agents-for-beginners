# AGENTS.md

## Pregled projekta

Ovo spremište sadrži „AI Agents for Beginners” — sveobuhvatan obrazovni tečaj koji podučava svemu što je potrebno za izradu AI agenata. Tečaj se sastoji od 18 lekcija (označenih brojevima 00–18) koje obuhvaćaju osnove, obrasce dizajna, okvire, uvođenje u produkciju, lokalne agente/na uređaju i sigurnost AI agenata.

**Ključne tehnologije:**
- Python 3.12+
- Jupyter bilježnice za interaktivno učenje
- AI okviri: Microsoft Agent Framework (MAF)
- Platforma u oblaku: Microsoft Foundry i Microsoft Foundry Agent Service

**Arhitektura:**
- Struktura temeljena na lekcijama (direktoriji 00–18)
- Svaka lekcija sadrži: dokumentaciju README, uzorke koda (Jupyter bilježnice)i slike
- Podrška za više jezika putem automatiziranog sustava prevođenja
- Python bilježnice u sklopu lekcija, koje se uglavnom koriste Microsoft Agent Frameworkom za primjere u oblaku, uz iznimke specifične za pružatelje usluga i lokalna okruženja izvođenja

## Naredbe za postavljanje

### Preduvjeti
- Python 3.12 ili noviji
- Pretplata na Azure (za Microsoft Foundry)
- Instaliran i autentificiran Azure CLI (`az login`)

### Početno postavljanje

1. **Klonirajte ili izradite račvanje spremišta:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Izradite i aktivirajte virtualno okruženje za Python:**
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
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) krajnju točku usluge
- `AZURE_SEARCH_API_KEY` - Ključ za upite za postojeći indeks. Python bilježnica u lekciji 05 koristi podatke u memoriji.

Autentifikacija: pokrenite `az login` prije pokretanja bilježnica (koristi `AzureCliCredential`).

## Tijek rada pri razvoju

### Pokretanje Jupyter bilježnica

Svaka lekcija sadrži više Jupyter bilježnica za različite okvire:

1. **Pokrenite Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Otvorite direktorij lekcije** (npr. `01-intro-to-ai-agents/code_samples/`)

3. **Otvorite i pokrenite bilježnice:**
   - `*-python-agent-framework.ipynb` - Korištenje Microsoft Agent Frameworka (za Python)
   - `*-dotnet-agent-framework.ipynb` - Korištenje Microsoft Agent Frameworka (.NET)

### Rad s Microsoft Agent Frameworkom

**Microsoft Agent Framework + Microsoft Foundry:**
- Potrebna je pretplata na Azure
- Koristi `FoundryChatClient` Responses API-ja projekta; `as_agent()` stvara agenta unutar procesa, a ne resurs na portalu.
- Spremno za produkciju, s ugrađenom mogućnošću praćenja
- Obrazac datoteka: `*-python-agent-framework.ipynb`

## Upute za testiranje

Ovo je obrazovno spremište s primjerima koda, a ne produkcijski kod s automatiziranim testovima. Da biste provjerili postavljanje i izmjene:

### Ručno testiranje

1. **Testirajte okruženje za Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testirajte izvođenje bilježnice:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Provjerite varijable okruženja:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Pokretanje pojedinačnih bilježnica

Otvorite bilježnice u Jupyteru i uzastopno izvršavajte ćelije. Svaka je bilježnica samostalna i sadrži:
- Naredbe za uvoz
- Učitavanje konfiguracije
- Primjere implementacije agenata
- Očekivane izlaze u ćelijama Markdown

### Osnovno testiranje implementiranih agenata

Za lekcije u kojima je agent implementiran kao agent smješten u Microsoft Foundryju (01, 04, 05, 16), spremište sadrži kataloge osnovnih testova u `tests/` koje pokreće tijek rada `.github/workflows/smoke-test.yml` putem radnje [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . To su jednostavne provjere nakon implementacije (je li agent dostupan i slijedi li osnovna očekivanja iz upita?), koje nadopunjuju postupak evaluacije u lekcijama 10 i 16. Pogledajte [testove/README.md](./tests/README.md) za povezivanje kataloga s lekcijama i agentima. Lekcija 17 pokreće se lokalno uz Foundry Local i nema krajnju točku smještenu u oblaku, pa se provjerava izravnim pokretanjem njezine bilježnice.

## Stil koda

### Python konvencije

- **Verzija Pythona**: 3.12+
- **Stil koda**: Slijedite standardne konvencije PEP 8 za Python
- **Bilježnice**: Koristite jasne ćelije Markdown za objašnjavanje koncepata
- **Uvozi**: Grupirajte uvoze iz standardne biblioteke, biblioteka trećih strana i lokalnih modula

### Konvencije za Jupyter bilježnice

- Ispred ćelija koda dodajte opisne ćelije Markdown
- U bilježnice dodajte primjere izlaza za referencu
- Koristite jasne nazive varijabli povezane s konceptima lekcije
- Održavajte linearan redoslijed izvođenja bilježnice (ćelija 1 → 2 → 3...)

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

## Izrada i implementacija

### Izrada dokumentacije

Ovo spremište koristi Markdown za dokumentaciju:
- datoteke README.md u direktoriju svake lekcije
- glavna datoteka README.md u korijenskom direktoriju spremišta
- automatizirani sustav prevođenja putem GitHub Actionsa

### CI/CI/CD cjevovod

Nalazi se u `.github/workflows/`:

1. **co-op-translator.yml** - Automatsko prevođenje na više od 50 jezika
2. **welcome-issue.yml** - Pozdravlja korisnike koji otvore novu prijavu
3. **welcome-pr.yml** - Pozdravlja suradnike koji otvore novi zahtjev za povlačenje

### Implementacija

Ovo je obrazovno spremište — nema postupka implementacije. Korisnici mogu:
1. račvati ili klonirati spremište
2. pokretati bilježnice lokalno ili u GitHub Codespacesu
3. učiti mijenjanjem primjera i eksperimentiranjem s njima

## Smjernice za zahtjeve za povlačenje

### Prije slanja

1. **Testirajte izmjene:**
   - U cijelosti pokrenite zahvaćene bilježnice
   - Provjerite izvršavaju li se sve ćelije bez pogrešaka
   - Provjerite jesu li izlazi primjereni

2. **Ažuriranja dokumentacije:**
   - Ažurirajte README.md ako dodajete nove koncepte
   - Dodajte komentare u bilježnice za složen kod
   - Pobrinite se da ćelije Markdown objašnjavaju svrhu

3. **Promjene datoteka:**
   - Izbjegavajte predavanje `.env` datoteka (koristite `.env.example`)
   - Nemojte predavati `venv/` ni `__pycache__/` direktorije
   - Zadržite izlaze bilježnice kada prikazuju koncepte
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

### Česte poteškoće

1. **Nepodudaranje verzije Pythona:**
   - Provjerite koristi li se Python 3.12+
   - Neki paketi možda neće raditi sa starijim verzijama
   - Koristite `python3 -m venv` za izričito određivanje verzije Pythona

2. **Varijable okruženja:**
   - Uvijek izradite `.env` na temelju `.env.example`
   - Nemojte predavati `.env` datoteku (nalazi se u `.gitignore`)
   - Prijavite se pomoću `az login` za autentifikaciju Entra ID bez ključa

3. **Sukobi paketa:**
   - Koristite novo virtualno okruženje
   - Instalirajte iz `requirements.txt` umjesto pojedinačnih paketa
   - Neke bilježnice mogu zahtijevati dodatne pakete navedene u ćelijama Markdown

4. **Usluge Azure:**
   - Za usluge Azure AI potrebna je aktivna pretplata
   - Neke značajke ovise o regiji
   - Provjerite podržava li implementacija modela Azure OpenAI API Responses

### Put učenja

Preporučeni slijed lekcija:
1. **00-course-setup** - Započnite ovdje s postavljanjem okruženja
2. **01-intro-to-ai-agents** - Upoznajte osnove AI agenata
3. **02-explore-agentic-frameworks** - Upoznajte različite okvire
4. **03-agentic-design-patterns** - Osnovni obrasci dizajna
5. Nastavite redom kroz lekcije označene brojevima

### Odabir okvira

Odaberite okvir i okruženje izvođenja prema svojim ciljevima:
- **Većina primjera za Python u oblaku**: Microsoft Agent Framework (MAF) s `FoundryChatClient`; `as_agent()` stvara agenta unutar procesa.
- **Iznimke**: Neki primjeri izravno pozivaju Azure OpenAI, a lekcija 17 koristi Foundry Local. U datoteci README lekcije provjerite preduvjete.
- **Agenti upita na strani poslužitelja** zahtijevaju izričit poziv za izradu verzije agenta. Smještanje koda okvira zaseban je korak implementacije; pogledajte lekcije 02 i 16.

### Pomoć

- Pridružite se poslužitelju [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Za konkretne upute pregledajte datoteke README lekcija
- Provjerite glavnu datoteku [README.md](./README.md) za pregled tečaja
- Pogledajte [Postavljanje tečaja](./00-course-setup/README.md) za detaljne upute za postavljanje

### Doprinosi

Ovo je otvoreni obrazovni projekt. Doprinosi su dobrodošli:
- Poboljšajte primjere koda
- Ispravite tipfelere ili pogreške
- Dodajte pojašnjavajuće komentare
- Predložite teme za nove lekcije
- Prevedite na dodatne jezike

Pogledajte [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) za trenutačne potrebe.

## Kontekst specifičan za projekt

### Podrška za više jezika

Ovo spremište koristi automatizirani sustav prevođenja:
- podržano je više od 50 jezika
- Prijevodi su u direktorijima `/translations/<lang-code>/` direktorijima
- Tijek rada GitHub Actionsa upravlja ažuriranjem prijevoda
- Izvorne datoteke na engleskom nalaze se u korijenskom direktoriju spremišta

### Struktura lekcije

Svaka lekcija slijedi dosljedan obrazac:
1. Sličica videozapisa s poveznicom
2. Pisani sadržaj lekcije (README.md)
3. Primjeri koda u više okvira
4. Ciljevi učenja i preduvjeti
5. Poveznice na dodatne materijale za učenje

### Nazivi uzoraka koda

Oblik: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lekcija 1, MAF Python
- `14-sequential.ipynb` - Lekcija 14, napredni obrasci MAF-a
- `16-python-agent-framework.ipynb` - Lekcija 16, agent za korisničku podršku u produkciji
- `17-local-agent-foundry-local.ipynb` - Lekcija 17, lokalni agent s Foundry Local + Qwen

### Posebni direktoriji

- `translated_images/` - Lokalizirane slike za prijevode
- `images/` - Izvorne slike za sadržaj na engleskom
- `.devcontainer/` - Konfiguracija razvojnog spremnika za VS Code
- `.github/` - Tijekovi rada i predlošci GitHub Actionsa

### Ovisnosti

Ključni paketi iz `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework i integracije tečaja
- `azure-ai-projects` - Projekti Microsoft Foundry i verzije agenata
- `azure-identity` - Autentifikacija Azure (AzureCliCredential)
- `azure-search-documents` - Integracija s Azure AI Searchom
- `mcp[cli]` - Podrška za Model Context Protocol

Neobavezni udaljeni A2A klijenti koriste `agent-framework-a2a` i `a2a-sdk`koji su zasebno fiksirani u `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->