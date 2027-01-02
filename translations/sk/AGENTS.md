# AGENTS.md

## Prehľad projektu

Tento repozitár obsahuje „AI Agents for Beginners“ – komplexný vzdelávací kurz, ktorý učí všetko potrebné na vytváranie agentov AI. Kurz pozostáva z 18 lekcií (číslovaných od 00 do 18) venovaných základom, návrhovým vzorom, frameworkom, nasadzovaniu do produkcie, lokálnym/agentom na zariadení a zabezpečeniu agentov AI.

**Kľúčové technológie:**
- Python 3.12+
- Poznámkové bloky Jupyter na interaktívne učenie
- Frameworky AI: Microsoft Agent Framework (MAF)
- Cloudová platforma: Microsoft Foundry a Microsoft Foundry Agent Service

**Architektúra:**
- Štruktúra založená na lekciách (priečinky 00–18)
- Každá lekcia obsahuje: dokumentáciu README, ukážky kódu (poznámkové bloky Jupyter)a obrázky
- Podpora viacerých jazykov prostredníctvom automatizovaného prekladateľského systému
- Poznámkové bloky Python v jednotlivých lekciách, ktoré pri cloudových príkladoch používajú predovšetkým Microsoft Agent Framework, s výnimkami špecifickými pre poskytovateľov a lokálne runtime prostredia

## Príkazy na nastavenie

### Predpoklady
- Python 3.12 alebo novší
- Predplatné Azure (pre Microsoft Foundry)
- Nainštalované a autentifikované Azure CLI (`az login`)

### Úvodné nastavenie

1. **Naklonujte alebo rozvetvite repozitár:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Vytvorte a aktivujte virtuálne prostredie Python:**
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
- `AZURE_AI_PROJECT_ENDPOINT` – Koncový bod projektu Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` – Názov nasadenia modelu (napr. gpt-5-mini)

Pre **voliteľnú integráciu vyhľadávania v lekcii 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` – Foundry IQ (Azure AI Search) – Koncový bod služby
- `AZURE_SEARCH_API_KEY` – Kľúč dotazu pre existujúci index. Poznámkový blok Python v lekcii 05 používa údaje v pamäti.

Autentifikácia: Spustite `az login` pred spustením poznámkových blokov (používa `AzureCliCredential`).

## Pracovný postup vývoja

### Spúšťanie poznámkových blokov Jupyter

Každá lekcia obsahuje niekoľko poznámkových blokov Jupyter pre rôzne frameworky:

1. **Spustite Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Prejdite do priečinka lekcie** (napr. `01-intro-to-ai-agents/code_samples/`)

3. **Otvorte a spustite poznámkové bloky:**
   - `*-python-agent-framework.ipynb` – Používa Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` – Používa Microsoft Agent Framework (.NET)

### Práca s Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Vyžaduje predplatné Azure
- Používa `FoundryChatClient` pre Responses API projektu; `as_agent()` vytvára agenta v rámci procesu, nie prostriedok na portáli.
- Pripravené na produkčné nasadenie s integrovanou observabilitou
- Vzor názvov súborov: `*-python-agent-framework.ipynb`

## Pokyny na testovanie

Ide o vzdelávací repozitár s ukážkovým kódom, nie o produkčný kód s automatizovanými testami. Ak chcete overiť nastavenie a zmeny:

### Manuálne testovanie

1. **Otestujte prostredie Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Otestujte spustenie poznámkových blokov:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Overte premenné prostredia:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Spúšťanie jednotlivých poznámkových blokov

Otvorte poznámkové bloky v Jupyter a postupne spúšťajte bunky. Každý poznámkový blok je samostatný a obsahuje:
- Príkazy na import
- Načítanie konfigurácie
- Ukážkové implementácie agentov
- Očakávané výstupy v bunkách Markdown

### Základné testovanie nasadených agentov

V lekciách, v ktorých je agent nasadený ako hosťovaný agent Microsoft Foundry (01, 04, 05, 16), repozitár obsahuje katalógy základných testov v `tests/` , ktoré spúšťa pracovný postup `.github/workflows/smoke-test.yml` prostredníctvom akcie [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Ide o nenáročnú kontrolu po nasadení (– či je agent dostupný a dodržiava základné očakávania týkajúce sa promptov?), ktorá dopĺňa proces vyhodnocovania v lekciách 10 a 16. Pozrite si [tests/README.md](./tests/README.md) s mapovaním katalógu na lekciu a agenta. Lekcia 17 sa spúšťa lokálne pomocou Foundry Local a nemá hosťovaný koncový bod, preto sa overuje priamym spustením príslušného poznámkového bloku.

## Štýl kódu

### Konvencie jazyka Python

- **Verzia Pythonu**: 3.12+
- **Štýl kódu**: Dodržiavajte štandardné konvencie Python PEP 8
- **Poznámkové bloky**: Na vysvetlenie konceptov používajte zrozumiteľné bunky Markdown
- **Importy**: Zoskupujte importy zo štandardnej knižnice, od tretích strán a lokálne importy

### Konvencie pre poznámkové bloky Jupyter

- Pred bunky s kódom vkladajte opisné bunky Markdown
- Pre názornosť pridávajte do poznámkových blokov ukážky výstupov
- Používajte jasné názvy premenných zodpovedajúce konceptom lekcie
- Zachovajte lineárne poradie vykonávania poznámkového bloku (bunka 1 → 2 → 3...)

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

## Zostavovanie a nasadzovanie

### Tvorba dokumentácie

Tento repozitár používa na dokumentáciu Markdown:
- Súbory README.md v priečinku každej lekcie
- Hlavný súbor README.md v koreňovom priečinku repozitára
- Automatizovaný prekladateľský systém prostredníctvom GitHub Actions

### CI//CD pipeline

Nachádza sa v `.github/workflows/`:

1. **co-op-translator.yml** – Automatický preklad do viac ako 50 jazykov
2. **welcome-issue.yml** – Uvíta autorov nových problémov
3. **welcome-pr.yml** – Uvíta prispievateľov nových žiadostí o stiahnutie

### Nasadzovanie

Ide o vzdelávací repozitár – proces nasadzovania neexistuje. Používatelia môžu:
1. Rozvetviť alebo naklonovať repozitár
2. Spúšťať poznámkové bloky lokálne alebo v GitHub Codespaces
3. Učiť sa úpravami a experimentovaním s ukážkami

## Pokyny pre žiadosti o stiahnutie

### Pred odoslaním

1. **Otestujte svoje zmeny:**
   - Úplne spustite dotknuté poznámkové bloky
   - Overte, že sa všetky bunky spustia bez chýb
   - Skontrolujte, či sú výstupy vhodné

2. **Aktualizácie dokumentácie:**
   - Pri pridávaní nových konceptov aktualizujte README.md
   - Pri zložitom kóde pridajte do poznámkových blokov komentáre
   - Dbajte na to, aby bunky Markdown vysvetľovali účel

3. **Zmeny súborov:**
   - Nepridávajte do odovzdania súbory `.env` files (použite `.env.example`)
   - Nepridávajte do odovzdania `venv/` ani `__pycache__/` priečinky
   - Ponechajte výstupy poznámkových blokov, ak ilustrujú koncepty
   - Odstráňte dočasné súbory a záložné poznámkové bloky (`*-backup.ipynb`)

### Formát názvu PR

Používajte výstižné názvy:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Požadované kontroly

- Poznámkové bloky by sa mali spustiť bez chýb
- Súbory README by mali byť zrozumiteľné a presné
- Dodržiavajte existujúce vzory kódu v repozitári
- Zachovajte súlad s ostatnými lekciami

## Ďalšie poznámky

### Časté úskalia

1. **Nesúlad verzie Pythonu:**
   - Uistite sa, že používate Python 3.12+
   - Niektoré balíky nemusia fungovať so staršími verziami
   - Použite `python3 -m venv` na výslovné určenie verzie Pythonu

2. **Premenné prostredia:**
   - Vždy vytvorte `.env` z `.env.example`
   - Nepridávajte do odovzdania `.env` súbor (nachádza sa v `.gitignore`)
   - Prihláste sa pomocou `az login` na autentifikáciu Entra ID bez kľúča

3. **Konflikty balíkov:**
   - Použite nové virtuálne prostredie
   - Inštalujte z `requirements.txt` namiesto jednotlivých balíkov
   - Niektoré poznámkové bloky môžu vyžadovať ďalšie balíky uvedené v bunkách Markdown

4. **Služby Azure:**
   - Služby Azure AI vyžadujú aktívne predplatné
   - Niektoré funkcie sú špecifické pre jednotlivé oblasti
   - Uistite sa, že nasadený model Azure OpenAI podporuje Responses API

### Postup učenia

Odporúčaný postup lekciami:
1. **00-course-setup** – Začnite tu a nastavte prostredie
2. **01-intro-to-ai-agents** – Oboznámte sa so základmi agentov AI
3. **02-explore-agentic-frameworks** – Spoznajte rôzne frameworky
4. **03-agentic-design-patterns** – Základné návrhové vzory
5. Pokračujte postupne očíslovanými lekciami

### Výber frameworku

Vyberte framework a runtime podľa svojich cieľov:
- **Väčšina cloudových ukážok v jazyku Python**: Microsoft Agent Framework (MAF) s `FoundryChatClient`; `as_agent()` vytvára agenta v rámci procesu.
- **Výnimky**: Niektoré ukážky volajú Azure OpenAI priamo a lekcia 17 používa Foundry Local. Požiadavky nájdete v súbore README príslušnej lekcie.
- **Agenti s promptmi na strane servera** vyžadujú výslovné volanie na vytvorenie verzie agenta. Hosťovanie kódu frameworku je samostatný krok nasadenia; pozrite si lekcie 02 a 16.

### Získanie pomoci

- Pripojte sa k [komunite Microsoft Foundry na Discorde](https://aka.ms/ai-agents/discord)
- Konkrétne pokyny nájdete v súboroch README jednotlivých lekcií
- Pozrite si hlavný súbor [README.md](./README.md) s prehľadom kurzu
- Podrobné pokyny na nastavenie nájdete v časti [Nastavenie kurzu](./00-course-setup/README.md) s podrobnými pokynmi na nastavenie

### Prispievanie

Ide o otvorený vzdelávací projekt. Príspevky sú vítané:
- Vylepšujte ukážky kódu
- Opravujte preklepy a chyby
- Pridávajte vysvetľujúce komentáre
- Navrhujte témy nových lekcií
- Prekladajte do ďalších jazykov

Pozrite si [problémy na GitHube](https://github.com/microsoft/ai-agents-for-beginners/issues) a zistite, čo je aktuálne potrebné.

## Kontext špecifický pre projekt

### Podpora viacerých jazykov

Tento repozitár používa automatizovaný prekladateľský systém:
- Podpora viac ako 50 jazykov
- Preklady v priečinkoch `/translations/<lang-code>/` priečinkoch
- Pracovný postup GitHub Actions spravuje aktualizácie prekladov
- Zdrojové súbory v koreňovom priečinku repozitára sú v angličtine

### Štruktúra lekcie

Každá lekcia má jednotnú štruktúru:
1. Miniatúra videa s odkazom
2. Písomný obsah lekcie (README.md)
3. Ukážky kódu vo viacerých frameworkoch
4. Ciele učenia a predpoklady
5. Odkazy na ďalšie vzdelávacie zdroje

### Pomenovanie ukážok kódu

Formát: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` – Lekcia 1, MAF Python
- `14-sequential.ipynb` – Lekcia 14, pokročilé vzory MAF
- `16-python-agent-framework.ipynb` – Lekcia 16, produkčný agent zákazníckej podpory
- `17-local-agent-foundry-local.ipynb` – Lekcia 17, lokálny agent s Foundry Local + Qwen

### Špeciálne priečinky

- `translated_images/` – Lokalizované obrázky pre preklady
- `images/` – Pôvodné obrázky pre obsah v angličtine
- `.devcontainer/` – Konfigurácia vývojového kontajnera VS Code
- `.github/` – Pracovné postupy a šablóny GitHub Actions

### Závislosti

Kľúčové balíky z `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` – Microsoft Agent Framework a integrácie kurzu
- `azure-ai-projects` – Projekty Microsoft Foundry a verzie agentov
- `azure-identity` – Autentifikácia Azure (AzureCliCredential)
- `azure-search-documents` – Integrácia Azure AI Search
- `mcp[cli]` – Podpora Model Context Protocol

Voliteľní vzdialení klienti A2A používajú `agent-framework-a2a` a `a2a-sdk`, pripnuté samostatne v `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->