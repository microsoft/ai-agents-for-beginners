# AGENTS.md

## Přehled projektu

Toto úložiště obsahuje kurz „AI Agents for Beginners“ – komplexní vzdělávací kurz, který učí vše potřebné k vytváření agentů AI. Kurz se skládá z 18 lekcí (číslovaných 00–18) pokrývajících základy, návrhové vzory, frameworky, nasazení do produkčního prostředí, místní/agenty běžící na zařízení a zabezpečení agentů AI.

**Klíčové technologie:**
- Python 3.12+
- Jupyter Notebooky pro interaktivní výuku
- Frameworky AI: Microsoft Agent Framework (MAF)
- Cloudová platforma: Microsoft Foundry a Microsoft Foundry Agent Service

**Architektura:**
- Struktura založená na lekcích (adresáře 00–18)
- Každá lekce obsahuje: dokumentaci README, ukázky kódu (Jupyter notebooky)a obrázky
- Podpora více jazyků prostřednictvím automatizovaného překladového systému
- Python notebooky napříč lekcemi, které pro cloudové příklady používají především Microsoft Agent Framework, s výjimkou specifických poskytovatelů a místních běhových prostředí

## Příkazy pro nastavení

### Předpoklady
- Python 3.12 nebo novější
- Předplatné Azure (pro Microsoft Foundry)
- Nainstalované a ověřené Azure CLI (`az login`)

### Počáteční nastavení

1. **Naklonujte nebo vytvořte fork úložiště:**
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

Pro **Microsoft Foundry** (Povinné):
- `AZURE_AI_PROJECT_ENDPOINT` koncový bod projektu Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` název nasazení modelu (např. gpt-5-mini)

Pro **volitelnou integraci vyhledávání v lekci 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) koncový bod služby
- `AZURE_SEARCH_API_KEY` Klíč dotazu pro existující index. Python notebook lekce 05 používá data v paměti.

Ověřování: spusťte `az login` před spuštěním notebooků (používá `AzureCliCredential`).

## Pracovní postup vývoje

### Spouštění Jupyter notebooků

Každá lekce obsahuje několik Jupyter notebooků pro různé frameworky:

1. **Spusťte Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Přejděte do adresáře lekce** (např. `01-intro-to-ai-agents/code_samples/`)

3. **Otevřete notebooky a spusťte je:**
   - `*-python-agent-framework.ipynb` - Používá Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Používá Microsoft Agent Framework (.NET)

### Práce s Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Vyžaduje předplatné Azure
- Používá `FoundryChatClient` pro Responses API projektu; `as_agent()` vytváří agenta v rámci procesu, nikoli prostředek na portálu.
- Připraveno pro produkční prostředí, s integrovanou observabilitou
- Vzor názvů souborů: `*-python-agent-framework.ipynb`

## Pokyny k testování

Jde o vzdělávací úložiště s ukázkovým kódem, nikoli o produkční kód s automatizovanými testy. Ověření nastavení a změn:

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

Otevřete notebooky v Jupyteru a spouštějte buňky postupně. Každý notebook je samostatný a obsahuje:
- Příkazy import
- Načítání konfigurace
- Ukázkové implementace agentů
- Očekávané výstupy v buňkách Markdown

### Základní testování nasazených agentů

U lekcí, v nichž je agent nasazen jako hostovaný agent Microsoft Foundry (01, 04, 05, 16)obsahuje úložiště katalogy základních testů v `tests/` které spouští pracovní postup `.github/workflows/smoke-test.yml` prostřednictvím akce [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) Jedná se o jednoduchou kontrolu po nasazení (je agent dostupný a dodržuje základní očekávání promptu?)která doplňuje vyhodnocovací proces v lekcích 10 a 16. Viz [adresář tests/README.md](./tests/README.md) s mapováním katalogů na lekce a agenty. Lekce 17 se spouští místně pomocí Foundry Local a nemá hostovaný koncový bod, proto se ověřuje přímým spuštěním notebooku.

## Styl kódu

### Konvence Pythonu

- **Verze Pythonu**: 3.12+
- **Styl kódu**: Dodržujte standardní konvence Pythonu PEP 8
- **Notebooky**: Používejte přehledné buňky Markdown k vysvětlení konceptů
- **Importy**: Seskupujte importy ze standardní knihovny, knihoven třetích stran a místní importy

### Konvence pro Jupyter notebooky

- Před buňky s kódem vkládejte popisné buňky Markdown
- Do notebooků přidávejte ukázkové výstupy pro referenci
- Používejte srozumitelné názvy proměnných odpovídající konceptům lekce
- Zachovejte lineární pořadí spouštění notebooku (buňka 1 → 2 → 3...)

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

### Tvorba dokumentace

Toto úložiště používá pro dokumentaci Markdown:
- Soubory README.md v adresáři každé lekce
- Hlavní soubor README.md v kořenovém adresáři úložiště
- Automatizovaný překladový systém prostřednictvím GitHub Actions

### CI//CD kanál

Nachází se v souboru `.github/workflows/`:

1. **co-op-translator.yml** - Automatický překlad do více než 50 jazyků
2. **welcome-issue.yml** - Vítá autory nových problémů
3. **welcome-pr.yml** - Vítá přispěvatele nových žádostí o stažení

### Nasazení

Jde o vzdělávací úložiště – proces nasazení není k dispozici. Uživatelé mohou:
1. Vytvořit fork nebo naklonovat úložiště
2. Spouštět notebooky místně nebo v GitHub Codespaces
3. Učit se úpravami a experimentováním s ukázkami

## Pokyny k žádostem o stažení

### Před odesláním

1. **Otestujte své změny:**
   - Spusťte celé dotčené notebooky
   - Ověřte, že se všechny buňky spouštějí bez chyb
   - Zkontrolujte, zda jsou výstupy vhodné

2. **Aktualizace dokumentace:**
   - Při přidávání nových konceptů aktualizujte README.md
   - Ke složitému kódu v notebooku přidávejte komentáře
   - Zajistěte, aby buňky Markdown vysvětlovaly účel

3. **Změny souborů:**
   - Nezařazujte do odevzdání soubory `.env` soubory (použijte `.env.example`)
   - Nezařazujte do odevzdání `venv/` ani `__pycache__/` adresáře
   - Ponechte výstupy notebooků, pokud ilustrují koncepty
   - Odstraňte dočasné soubory a záložní notebooky (`*-backup.ipynb`)

### Formát názvu PR

Používejte výstižné názvy:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Požadované kontroly

- Notebooky by se měly spustit bez chyb
- Soubory README by měly být srozumitelné a přesné
- Dodržujte zavedené vzory kódu v úložišti
- Zachovejte konzistenci s ostatními lekcemi

## Další poznámky

### Časté problémy

1. **Nesprávná verze Pythonu:**
   - Ujistěte se, že používáte Python 3.12+
   - Některé balíčky nemusí fungovat se staršími verzemi
   - Použijte `python3 -m venv` k výslovnému určení verze Pythonu

2. **Proměnné prostředí:**
   - Vždy vytvořte soubor `.env` z `.env.example`
   - Nezařazujte do odevzdání `.env` souboru (nachází se v `.gitignore`)
   - Přihlaste se pomocí `az login` pro ověřování Entra ID bez klíče

3. **Konflikty balíčků:**
   - Použijte nové virtuální prostředí
   - Instalujte z `requirements.txt` místo instalace jednotlivých balíčků
   - Některé notebooky mohou vyžadovat další balíčky uvedené v jejich buňkách Markdown

4. **Služby Azure:**
   - Služby Azure AI vyžadují aktivní předplatné
   - Některé funkce jsou specifické pro konkrétní oblast
   - Zajistěte, aby vaše nasazení modelu Azure OpenAI podporovalo Responses API

### Studijní cesta

Doporučený postup lekcemi:
1. **00-course-setup** - Začněte zde nastavením prostředí
2. **01-intro-to-ai-agents** - Seznamte se se základy agentů AI
3. **02-explore-agentic-frameworks** - Poznejte různé frameworky
4. **03-agentic-design-patterns** - Základní návrhové vzory
5. Pokračujte postupně lekcemi podle jejich číselného označení

### Výběr frameworku

Vyberte framework a běhové prostředí podle svých cílů:
- **Většina cloudových příkladů v Pythonu**: Microsoft Agent Framework (MAF) s `FoundryChatClient`; `as_agent()` vytváří agenta v rámci procesu.
- **Výjimky**: Některé ukázky volají Azure OpenAI přímo a lekce 17 používá Foundry Local. Informace o požadavcích najdete v souboru README příslušné lekce.
- **Agenti s prompty na straně serveru** vyžadují explicitní volání pro vytvoření verze agenta. Hostování kódu frameworku je samostatný krok nasazení; viz lekce 02 a 16.

### Kde hledat pomoc

- Připojte se na [Discord komunity Microsoft Foundry](https://aka.ms/ai-agents/discord)
- Konkrétní pokyny najdete v souborech README jednotlivých lekcí
- Podívejte se do hlavního souboru [README.md](./README.md) s přehledem kurzu
- Podrobné pokyny k nastavení najdete v části [Nastavení kurzu](./00-course-setup/README.md) s podrobnými pokyny k nastavení

### Přispívání

Jde o otevřený vzdělávací projekt. Příspěvky jsou vítány:
- Vylepšujte ukázky kódu
- Opravujte překlepy a chyby
- Přidávejte vysvětlující komentáře
- Navrhujte témata nových lekcí
- Překládejte do dalších jazyků

Viz [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) kde najdete aktuální potřeby.

## Kontext specifický pro projekt

### Podpora více jazyků

Toto úložiště používá automatizovaný překladový systém:
- Podpora více než 50 jazyků
- Překlady v adresářích `/translations/<lang-code>/` adresáře
- Pracovní postup GitHub Actions zpracovává aktualizace překladů
- Zdrojové soubory jsou v kořenovém adresáři úložiště v angličtině

### Struktura lekce

Každá lekce má jednotnou strukturu:
1. Miniatura videa s odkazem
2. Psaný obsah lekce (README.md)
3. Ukázky kódu ve více frameworcích
4. Cíle výuky a předpoklady
5. Odkazy na další výukové zdroje

### Pojmenování ukázek kódu

Formát: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lekce 1, MAF Python
- `14-sequential.ipynb` - Lekce 14, pokročilé vzory MAF
- `16-python-agent-framework.ipynb` - Lekce 16, agent zákaznické podpory pro produkční prostředí
- `17-local-agent-foundry-local.ipynb` - Lekce 17, místní agent s Foundry Local + Qwen

### Speciální adresáře

- `translated_images/` - Lokalizované obrázky pro překlady
- `images/` - Původní obrázky pro anglický obsah
- `.devcontainer/` - Konfigurace vývojového kontejneru VS Code
- `.github/` - Pracovní postupy a šablony GitHub Actions

### Závislosti

Klíčové balíčky z `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework a integrace kurzu
- `azure-ai-projects` - Projekty Microsoft Foundry a verze agentů
- `azure-identity` - Ověřování Azure (AzureCliCredential)
- `azure-search-documents` - Integrace Azure AI Search
- `mcp[cli]` - Podpora Model Context Protocol

Volitelní vzdálení klienti A2A používají `agent-framework-a2a` a `a2a-sdk`, připnuté samostatně v `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->