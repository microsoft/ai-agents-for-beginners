# AGENTS.md

## Prehľad projektu

Tento repozitár obsahuje „AI Agents for Beginners“ – komplexný vzdelávací kurz, ktorý učí všetko potrebné na tvorbu AI agentov. Kurz pozostáva z 18 lekcií (číslovaných 00–18) ktoré pokrývajú základy, návrhové vzory, frameworky, nasadenie do produkcie, lokálnych/agentov v zariadení a bezpečnosť AI agentov.

**Kľúčové technológie:**
- Python 3.12+
- Jupyter Notebooks na interaktívne vzdelávanie
- AI frameworky: Microsoft Agent Framework (MAF)
- Cloudová platforma: Microsoft Foundry a Microsoft Foundry Agent Service

**Architektúra:**
- Štruktúra založená na lekciách (adresáre 00–18)
- Každá lekcia obsahuje: dokumentáciu README, ukážky kódu (notebooky Jupyter)a obrázky
- Podpora viacerých jazykov prostredníctvom automatizovaného prekladového systému
- Python notebooky v jednotlivých lekciách používajú v cloudových príkladoch predovšetkým Microsoft Agent Framework, s výnimkami pre konkrétnych poskytovateľov a lokálne behové prostredia

## Príkazy na nastavenie

### Predpoklady
- Python 3.12 alebo novší
- Predplatné Azure (pre Microsoft Foundry)
- Nainštalované Azure CLI s aktívnym prihlásením (`az login`)

### Počiatočné nastavenie

1. **Naklonujte repozitár alebo vytvorte jeho fork:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Vytvorte a aktivujte virtuálne prostredie Pythonu:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Nainštalujte závislosti:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Nastavte premenné prostredia:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Požadované premenné prostredia

Pre **Microsoft Foundry** (Povinné):
- `AZURE_AI_PROJECT_ENDPOINT` – koncový bod projektu Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` – názov nasadenia modelu (napr. gpt-5-mini)

Pre **voliteľnú integráciu vyhľadávania v lekcii 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` – koncový bod služby Foundry IQ (Azure AI Search) určený na pripojenie
- `AZURE_SEARCH_API_KEY` – dotazovací kľúč pre existujúci index. Python notebook v lekcii 05 používa údaje v pamäti.

Overenie: Spustite `az login` pred spustením notebookov (používa `AzureCliCredential`).

## Pracovný postup vývoja

### Spúšťanie notebookov Jupyter

Každá lekcia obsahuje viacero notebookov Jupyter pre rôzne frameworky:

1. **Spustite Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Prejdite do adresára lekcie** (napr. `01-intro-to-ai-agents/code_samples/`)

3. **Otvorte a spustite notebooky:**
   - `*-python-agent-framework.ipynb` – používa Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` – používa Microsoft Agent Framework (.NET)

### Práca s Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Vyžaduje predplatné Azure
- Používa `FoundryChatClient` pre projektové Responses API; `as_agent()` vytvára agenta v rámci procesu, nie prostriedok na portáli.
- Pripravené na produkciu so vstavanou pozorovateľnosťou
- Vzor názvu súboru: `*-python-agent-framework.ipynb`

## Pokyny na testovanie

Ide o vzdelávací repozitár s ukážkovým kódom, nie o produkčný kód s automatizovanými testami. Na overenie nastavenia a zmien:

### Manuálne testovanie

1. **Otestujte prostredie Pythonu:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Otestujte spustenie notebooku:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Overte premenné prostredia:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Spúšťanie jednotlivých notebookov

Otvorte notebooky v Jupyteri a postupne spúšťajte bunky. Každý notebook je samostatný a obsahuje:
- Príkazy na import
- Načítanie konfigurácie
- Ukážkové implementácie agentov
- Očakávané výstupy v bunkách Markdown

### Základné overovacie testy nasadených agentov

Pre lekcie, v ktorých je agent nasadený ako hostovaný agent Microsoft Foundry (01, 04, 05, 16), repozitár obsahuje katalógy základných overovacích testov v `tests/` ktoré spúšťa pracovný postup `.github/workflows/smoke-test.yml` prostredníctvom akcie [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Predstavujú nenáročnú kontrolu po nasadení (je agent dostupný a spĺňa základné očakávania týkajúce sa promptov?)a dopĺňajú vyhodnocovací pipeline v lekciách 10 a 16. Mapovanie katalógov na lekcie a agentov nájdete v [tests/README.md](./tests/README.md) . Lekcia 17 sa spúšťa lokálne pomocou Foundry Local a nemá hostovaný koncový bod, preto sa overuje priamym spustením jej notebooku.

## Štýl kódu

### Konvencie Pythonu

- **Verzia Pythonu**: 3.12+
- **Štýl kódu**: Dodržiavajte štandardné konvencie Python PEP 8
- **Notebooky**: Na vysvetlenie konceptov používajte zrozumiteľné bunky Markdown
- **Importy**: Zoskupujte importy podľa štandardnej knižnice, knižníc tretích strán a lokálnych importov

### Konvencie notebookov Jupyter

- Pred bunky s kódom vkladajte opisné bunky Markdown
- Do notebookov pridávajte ukážky výstupov na referenciu
- Používajte zrozumiteľné názvy premenných, ktoré zodpovedajú konceptom lekcie
- Zachovajte lineárne poradie spúšťania buniek notebooku (bunka 1 → 2 → 3...)

### Organizácia súborov

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Zostavenie a nasadenie

### Zostavenie dokumentácie

Tento repozitár používa na dokumentáciu Markdown:
- Súbory README.md v priečinku každej lekcie
- Hlavný README.md v koreňovom adresári repozitára
- Automatizovaný prekladový systém využívajúci GitHub Actions

### CI/CD pipeline

Nachádza sa v `.github/workflows/`:

1. **co-op-translator.yml** – automatický preklad do viac ako 50 jazykov
2. **welcome-issue.yml** – víta autorov nových hlásení
3. **welcome-pr.yml** – víta prispievateľov s novými pull requestmi

### Nasadenie

Ide o vzdelávací repozitár – nemá proces nasadenia. Používatelia:
1. Vytvoria fork alebo naklonujú repozitár
2. Spúšťajú notebooky lokálne alebo v GitHub Codespaces
3. Učia sa úpravami príkladov a experimentovaním s nimi

## Pokyny pre pull requesty

### Pred odoslaním

1. **Otestujte svoje zmeny:**
   - Úplne spustite dotknuté notebooky
   - Overte, že sa všetky bunky vykonajú bez chýb
   - Skontrolujte, či sú výstupy správne

2. **Aktualizácie dokumentácie:**
   - Pri pridávaní nových konceptov aktualizujte README.md
   - Ku komplexnému kódu v notebookoch pridajte komentáre
   - Zabezpečte, aby bunky Markdown vysvetľovali účel

3. **Zmeny súborov:**
   - Nevkladajte do commitov `.env` súbory (použite `.env.example`)
   - Nevkladajte do commitov adresáre `venv/` ani `__pycache__/` a ich obsah
   - Ponechajte výstupy notebookov, ak demonštrujú koncepty
   - Odstráňte dočasné súbory a záložné notebooky (`*-backup.ipynb`)

### Formát názvu PR

Používajte opisné názvy:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Požadované kontroly

- Notebooky by sa mali vykonať bez chýb
- Súbory README by mali byť zrozumiteľné a presné
- Dodržiavajte existujúce vzory kódu v repozitári
- Zachovajte konzistentnosť s ostatnými lekciami

## Ďalšie poznámky

### Časté úskalia

1. **Nesprávna verzia Pythonu:**
   - Používajte Python 3.12 alebo novší
   - Niektoré balíky nemusia fungovať so staršími verziami
   - Použite `python3 -m venv` na explicitné určenie verzie Pythonu

2. **Premenné prostredia:**
   - Vždy vytvorte `.env` zo súboru `.env.example`
   - Nevkladajte do commitov `.env` súbor (je uvedený v `.gitignore`)
   - Prihláste sa pomocou `az login` na overenie cez Entra ID bez použitia kľúča

3. **Konflikty balíkov:**
   - Použite nové virtuálne prostredie
   - Inštalujte z `requirements.txt` namiesto jednotlivých balíkov
   - Niektoré notebooky môžu vyžadovať ďalšie balíky uvedené v ich bunkách Markdown

4. **Služby Azure:**
   - Služby Azure AI vyžadujú aktívne predplatné
   - Niektoré funkcie sú špecifické pre daný región
   - Uistite sa, že vaše nasadenie modelu Azure OpenAI podporuje Responses API

### Vzdelávacia cesta

Odporúčaný postup lekciami:
1. **00-course-setup** – začnite tu nastavením prostredia
2. **01-intro-to-ai-agents** – pochopte základy AI agentov
3. **02-explore-agentic-frameworks** – oboznámte sa s rôznymi frameworkmi
4. **03-agentic-design-patterns** – základné návrhové vzory
5. Pokračujte postupne očíslovanými lekciami

### Výber frameworku

Vyberte framework a behové prostredie podľa svojich cieľov:
- **Väčšina cloudových príkladov v Pythone**: Microsoft Agent Framework (MAF) s využitím `FoundryChatClient`; `as_agent()` vytvára agenta v rámci procesu.
- **Výnimky**: Niektoré ukážky volajú Azure OpenAI priamo a lekcia 17 používa Foundry Local. Predpoklady nájdete v súbore README príslušnej lekcie.
- **Promptoví agenti na strane servera** vyžadujú explicitné volanie na vytvorenie verzie agenta. Hostovanie kódu frameworku je samostatný krok nasadenia; pozrite si lekcie 02 a 16.

### Získanie pomoci

- Pripojte sa ku komunite [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Konkrétne pokyny nájdete v súboroch README jednotlivých lekcií
- Prehľad kurzu nájdete v hlavnom súbore [README.md](./README.md) v koreňovom adresári
- Podrobné pokyny na nastavenie nájdete v časti [Nastavenie kurzu](./00-course-setup/README.md) určenej na úvodné nastavenie

### Prispievanie

Toto je otvorený vzdelávací projekt. Vítame príspevky, ktoré:
- Zlepšujú príklady kódu
- Opravujú preklepy alebo chyby
- Pridávajú vysvetľujúce komentáre
- Navrhujú nové témy lekcií
- Prekladajú obsah do ďalších jazykov

Aktuálne potreby nájdete v [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) pre tento projekt.

## Kontext špecifický pre projekt

### Podpora viacerých jazykov

Tento repozitár používa automatizovaný prekladový systém:
- Podporuje viac ako 50 jazykov
- Preklady sa nachádzajú v adresároch `/translations/<lang-code>/` určených na preklady
- Aktualizácie prekladov zabezpečuje pracovný postup GitHub Actions
- Zdrojové súbory sú v angličtine v koreňovom adresári repozitára

### Štruktúra lekcie

Každá lekcia má jednotnú štruktúru:
1. Náhľad videa s odkazom
2. Písomný obsah lekcie (README.md)
3. Ukážky kódu vo viacerých frameworkoch
4. Vzdelávacie ciele a predpoklady
5. Odkazy na ďalšie vzdelávacie zdroje

### Pomenovanie ukážok kódu

Formát: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` – lekcia 1, MAF Python
- `14-sequential.ipynb` – lekcia 14, pokročilé vzory MAF
- `16-python-agent-framework.ipynb` – lekcia 16, produkčný agent zákazníckej podpory
- `17-local-agent-foundry-local.ipynb` – lekcia 17, lokálny agent s Foundry Local + Qwen

### Špeciálne adresáre

- `translated_images/` – lokalizované obrázky pre preklady
- `images/` – pôvodné obrázky pre obsah v angličtine
- `.devcontainer/` – konfigurácia vývojového kontajnera VS Code
- `.github/` – pracovné postupy a šablóny GitHub Actions

### Závislosti

Kľúčové balíky z `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` – Microsoft Agent Framework a integrácie kurzu
- `azure-ai-projects` – projekty Microsoft Foundry a verzie agentov
- `azure-identity` – overenie v Azure (AzureCliCredential)
- `azure-search-documents` – integrácia Azure AI Search
- `mcp[cli]` – podpora Model Context Protocol

Voliteľní vzdialení klienti A2A používajú `agent-framework-a2a` a `a2a-sdk`, ktorých verzie sú samostatne pevne určené v `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->