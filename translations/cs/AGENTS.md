# AGENTS.md

## Přehled projektu

Tento repozitář obsahuje „AI Agents for Beginners“ – komplexní výukový kurz pokrývající vše potřebné k vytváření AI agentů. Kurz sestává z 18 lekcí (číslovaných 00–18) pokrývajících základy, návrhové vzory, frameworky, produkční nasazení, lokální/agenty provozované na zařízení a zabezpečení AI agentů.

**Klíčové technologie:**
- Python 3.12+
- Jupyter Notebooks pro interaktivní výuku
- AI frameworky: Microsoft Agent Framework (MAF)
- Cloudová platforma: Microsoft Foundry a Microsoft Foundry Agent Service

**Architektura:**
- Struktura založená na lekcích (adresáře 00–18)
- Každá lekce obsahuje: dokumentaci README, ukázky kódu (Jupyter notebooky)a obrázky
- Podpora více jazyků prostřednictvím automatizovaného překladového systému
- Python notebooky napříč lekcemi používají pro cloudové příklady převážně Microsoft Agent Framework, s výjimkami pro konkrétní poskytovatele a lokální běhová prostředí

## Příkazy pro nastavení

### Předpoklady
- Python 3.12 nebo vyšší
- Předplatné Azure (pro Microsoft Foundry)
- Nainstalované Azure CLI s přihlášením (`az login`)

### Počáteční nastavení

1. **Naklonujte nebo forkněte repozitář:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Vytvořte a aktivujte virtuální prostředí Pythonu:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Nainstalujte závislosti:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Nastavte proměnné prostředí:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Požadované proměnné prostředí

Pro **Microsoft Foundry** (povinné):
- `AZURE_AI_PROJECT_ENDPOINT` – koncový bod projektu Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` – název nasazení modelu (např. gpt-5-mini)

Pro **volitelnou integraci vyhledávání v lekci 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` – koncový bod služby Foundry IQ (Azure AI Search) pro danou službu
- `AZURE_SEARCH_API_KEY` – dotazovací klíč pro existující index. Python notebook v lekci 05 používá data v paměti.

Ověření: Spusťte `az login` před spuštěním notebooků (používá `AzureCliCredential`).

## Vývojový postup

### Spouštění Jupyter notebooků

Každá lekce obsahuje několik Jupyter notebooků pro různé frameworky:

1. **Spusťte Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Přejděte do adresáře lekce** (např. `01-intro-to-ai-agents/code_samples/`)

3. **Otevřete a spusťte notebooky:**
   - `*-python-agent-framework.ipynb` – využívá Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` – využívá Microsoft Agent Framework (.NET)

### Práce s Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Vyžaduje předplatné Azure
- Používá `FoundryChatClient` pro projektové Responses API; `as_agent()` vytváří agenta běžícího v procesu, nikoli prostředek v portálu.
- Připraveno pro produkční použití s vestavěnou observabilitou
- Vzor názvů souborů: `*-python-agent-framework.ipynb`

## Pokyny k testování

Jde o výukový repozitář s ukázkovým kódem, nikoli o produkční kód s automatizovanými testy. Pro ověření nastavení a změn:

### Ruční testování

1. **Otestujte prostředí Pythonu:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Otestujte spuštění notebooku:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Ověřte proměnné prostředí:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Spouštění jednotlivých notebooků

Otevřete notebooky v Jupyteru a postupně spouštějte buňky. Každý notebook je samostatný a obsahuje:
- Příkazy importu
- Načtení konfigurace
- Ukázkové implementace agentů
- Očekávané výstupy v buňkách Markdown

### Základní testování nasazených agentů

Pro lekce, ve kterých je agent nasazen jako hostovaný agent Microsoft Foundry (01, 04, 05, 16), obsahuje repozitář katalogy základních testů v adresáři `tests/` které spouští workflow `.github/workflows/smoke-test.yml` prostřednictvím akce [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Jde o jednoduchou kontrolu po nasazení (je agent dostupný a reaguje podle základních očekávání na prompty?), která doplňuje evaluační pipeline v lekcích 10 a 16. Mapování najdete v [tests/README.md](./tests/README.md) . Lekce 17 běží lokálně s Foundry Local a nemá hostovaný koncový bod, proto se ověřuje přímým spuštěním jejího notebooku.

## Styl kódu

### Konvence pro Python

- **Verze Pythonu**: 3.12+
- **Styl kódu**: Dodržujte standardní konvence Pythonu PEP 8
- **Notebooky**: Vysvětlujte koncepty pomocí přehledných buněk Markdown
- **Importy**: Seskupujte importy podle standardní knihovny, knihoven třetích stran a lokálních importů

### Konvence pro Jupyter notebooky

- Před buňky s kódem zařazujte popisné buňky Markdown
- Přidávejte do notebooků příklady výstupů pro referenci
- Používejte srozumitelné názvy proměnných odpovídající konceptům lekce
- Zachovejte lineární pořadí spouštění buněk notebooku (buňka 1 → 2 → 3...)

### Organizace souborů

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Sestavení a nasazení

### Sestavení dokumentace

Tento repozitář používá pro dokumentaci Markdown:
- Soubory README.md v každé složce lekce
- Hlavní README.md v kořenovém adresáři repozitáře
- Automatizovaný překladový systém prostřednictvím GitHub Actions

### CI/CD pipeline

Nachází se v `.github/workflows/`:

1. **co-op-translator.yml** – automatický překlad do více než 50 jazyků
2. **welcome-issue.yml** – vítá nové zakladatele issues
3. **welcome-pr.yml** – vítá nové přispěvatele vytvářející pull requesty

### Nasazení

Jde o výukový repozitář – žádný proces nasazení neexistuje. Uživatelé:
1. Forknou nebo naklonují repozitář
2. Spouštějí notebooky lokálně nebo v GitHub Codespaces
3. Učí se úpravami příkladů a experimentováním s nimi

## Pokyny pro pull requesty

### Před odesláním

1. **Otestujte své změny:**
   - Spusťte dotčené notebooky celé
   - Ověřte, že se všechny buňky spustí bez chyb
   - Zkontrolujte, zda jsou výstupy správné

2. **Aktualizace dokumentace:**
   - Při přidávání nových konceptů aktualizujte README.md
   - Ke složitému kódu v noteboocích přidejte komentáře
   - Zajistěte, aby buňky Markdown vysvětlovaly účel

3. **Změny souborů:**
   - Necommitujte soubory `.env` tohoto typu (použijte `.env.example`)
   - Necommitujte adresáře `venv/` ani `__pycache__/` tohoto typu
   - Ponechte výstupy notebooků, pokud demonstrují probírané koncepty
   - Odstraňte dočasné soubory a záložní notebooky (`*-backup.ipynb`)

### Formát názvu PR

Používejte výstižné názvy:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Požadované kontroly

- Notebooky by se měly spouštět bez chyb
- Soubory README by měly být srozumitelné a přesné
- Dodržujte existující vzory kódu v repozitáři
- Zachovejte konzistenci s ostatními lekcemi

## Další poznámky

### Častá úskalí

1. **Nesprávná verze Pythonu:**
   - Ujistěte se, že používáte Python 3.12+
   - Některé balíčky nemusí se staršími verzemi fungovat
   - Použijte `python3 -m venv` k explicitnímu určení verze Pythonu

2. **Proměnné prostředí:**
   - Vždy vytvořte `.env` ze souboru `.env.example`
   - Necommitujte `.env` soubor (je uveden v `.gitignore`)
   - Přihlaste se pomocí `az login` pro ověřování Entra ID bez klíče

3. **Konflikty balíčků:**
   - Použijte nové virtuální prostředí
   - Instalujte z `requirements.txt` namísto jednotlivých balíčků
   - Některé notebooky mohou vyžadovat další balíčky uvedené v jejich buňkách Markdown

4. **Služby Azure:**
   - Služby Azure AI vyžadují aktivní předplatné
   - Některé funkce jsou dostupné pouze v určitých oblastech
   - Ujistěte se, že nasazení vašeho modelu Azure OpenAI podporuje Responses API

### Výuková cesta

Doporučený postup lekcemi:
1. **00-course-setup** – začněte zde nastavením prostředí
2. **01-intro-to-ai-agents** – osvojte si základy AI agentů
3. **02-explore-agentic-frameworks** – seznamte se s různými frameworky
4. **03-agentic-design-patterns** – základní návrhové vzory
5. Pokračujte očíslovanými lekcemi postupně

### Výběr frameworku

Vyberte framework a běhové prostředí podle svých cílů:
- **Většina cloudových příkladů v Pythonu**: Microsoft Agent Framework (MAF) s `FoundryChatClient`; `as_agent()` vytváří agenta běžícího v procesu.
- **Výjimky**: Některé ukázky volají Azure OpenAI přímo a lekce 17 používá Foundry Local. Předpoklady najdete v README příslušné lekce.
- **Serveroví promptoví agenti** vyžadují explicitní volání pro vytvoření verze agenta. Hostování kódu frameworku je samostatný krok nasazení; viz lekce 02 a 16.

### Jak získat pomoc

- Připojte se ke komunitě [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Konkrétní pokyny najdete v souborech README jednotlivých lekcí
- Přehled kurzu najdete v hlavním souboru [README.md](./README.md) v kořenovém adresáři
- Podrobné pokyny k nastavení najdete v [Course Setup](./00-course-setup/README.md) pro tento kurz

### Přispívání

Jde o otevřený výukový projekt. Příspěvky jsou vítány:
- Vylepšujte příklady kódu
- Opravujte překlepy a chyby
- Přidávejte vysvětlující komentáře
- Navrhujte nová témata lekcí
- Překládejte do dalších jazyků

Aktuální potřeby najdete v [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) tohoto projektu.

## Kontext specifický pro projekt

### Podpora více jazyků

Tento repozitář používá automatizovaný překladový systém:
- Podporuje více než 50 jazyků
- Překlady jsou v adresářích `/translations/<lang-code>/` určených pro překlady
- Aktualizace překladů zajišťuje workflow GitHub Actions
- Zdrojové soubory jsou v angličtině v kořenovém adresáři repozitáře

### Struktura lekcí

Každá lekce má jednotnou strukturu:
1. Náhled videa s odkazem
2. Psaný obsah lekce (README.md)
3. Ukázky kódu v několika frameworcích
4. Výukové cíle a předpoklady
5. Odkazy na další výukové zdroje

### Pojmenování ukázek kódu

Formát: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` – lekce 1, MAF Python
- `14-sequential.ipynb` – lekce 14, pokročilé vzory MAF
- `16-python-agent-framework.ipynb` – lekce 16, produkční agent zákaznické podpory
- `17-local-agent-foundry-local.ipynb` – lekce 17, lokální agent s Foundry Local + Qwen

### Speciální adresáře

- `translated_images/` – lokalizované obrázky pro překlady
- `images/` – původní obrázky pro anglický obsah
- `.devcontainer/` – konfigurace vývojového kontejneru VS Code
- `.github/` – workflow a šablony GitHub Actions

### Závislosti

Klíčové balíčky z `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` – Microsoft Agent Framework a integrace kurzu
- `azure-ai-projects` – projekty Microsoft Foundry a verze agentů
- `azure-identity` – ověřování Azure (AzureCliCredential)
- `azure-search-documents` – integrace Azure AI Search
- `mcp[cli]` – podpora Model Context Protocol

Volitelní vzdálení klienti A2A používají `agent-framework-a2a` a `a2a-sdk`, jejichž verze jsou samostatně pevně určeny v `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->