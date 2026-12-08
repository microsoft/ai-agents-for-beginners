# AGENTS.md

## Pregled projekta

Ta repozitorij vsebuje »AI Agents for Beginners« – celovit izobraževalni tečaj o vsem, kar je potrebno za izdelavo agentov UI. Tečaj obsega 18 lekcij (oštevilčenih od 00 do 18) ki pokrivajo osnove, načrtovalske vzorce, ogrodja, uvajanje v produkcijo, lokalne/agente v napravah in varnost agentov UI.

**Ključne tehnologije:**
- Python 3.12+
- Zvezki Jupyter za interaktivno učenje
- Ogrodja UI: Microsoft Agent Framework (MAF)
- Oblačna platforma: Microsoft Foundry in Microsoft Foundry Agent Service

**Arhitektura:**
- Struktura po lekcijah (imeniki 00–18)
- Vsaka lekcija vsebuje: dokumentacijo README, primere kode (zvezke Jupyter)in slike
- Večjezična podpora prek avtomatiziranega sistema prevajanja
- Zvezki Python v lekcijah, ki za primere v oblaku večinoma uporabljajo Microsoft Agent Framework, z izjemami za posamezne ponudnike in lokalna izvajalna okolja

## Ukazi za nastavitev

### Predpogoji
- Python 3.12 ali novejši
- Naročnina na Azure (za Microsoft Foundry)
- Nameščen Azure CLI z opravljeno avtentikacijo (`az login`)

### Začetna nastavitev

1. **Klonirajte repozitorij ali ustvarite njegovo razcepko:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Ustvarite in aktivirajte navidezno okolje Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Namestite odvisnosti:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Nastavite okoljske spremenljivke:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Zahtevane okoljske spremenljivke

Za **Microsoft Foundry** (obvezno):
- `AZURE_AI_PROJECT_ENDPOINT` - končna točka projekta Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - ime uvedenega modela (npr. gpt-5-mini)

Za **izbirno integracijo iskanja v lekciji 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - končna točka storitve Foundry IQ (Azure AI Search) za dostop do storitve
- `AZURE_SEARCH_API_KEY` - ključ za poizvedovanje po obstoječem indeksu. Zvezek Python v lekciji 05 uporablja podatke v pomnilniku.

Avtentikacija: zaženite `az login` pred zagonom zvezkov (uporablja `AzureCliCredential`).

## Potek razvoja

### Zagon zvezkov Jupyter

Vsaka lekcija vsebuje več zvezkov Jupyter za različna ogrodja:

1. **Zaženite Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Pomaknite se v imenik lekcije** (npr. `01-intro-to-ai-agents/code_samples/`)

3. **Odprite in zaženite zvezke:**
   - `*-python-agent-framework.ipynb` - uporablja Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - uporablja Microsoft Agent Framework (.NET)

### Delo z Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Zahteva naročnino na Azure
- Uporablja `FoundryChatClient` za projektni API Responses; `as_agent()` ustvari agenta znotraj procesa, ne vira na portalu.
- Pripravljeno za produkcijo z vgrajeno opazljivostjo
- Vzorec imen datotek: `*-python-agent-framework.ipynb`

## Navodila za testiranje

To je izobraževalni repozitorij s primeri kode, ne produkcijska koda z avtomatiziranimi testi. Nastavitev in spremembe preverite tako:

### Ročno testiranje

1. **Preizkusite okolje Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Preizkusite izvajanje zvezkov:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Preverite okoljske spremenljivke:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Zagon posameznih zvezkov

Odprite zvezke v Jupyterju in zaporedoma izvedite celice. Vsak zvezek je samostojen in vsebuje:
- Stavke za uvoz
- Nalaganje konfiguracije
- Primere implementacij agentov
- Pričakovane izhode v celicah Markdown

### Osnovno preverjanje uvedenih agentov

Za lekcije, v katerih je agent uveden kot gostovani agent Microsoft Foundry (01, 04, 05, 16), repozitorij vsebuje kataloge osnovnih testov v `tests/` ki jih izvaja potek dela `.github/workflows/smoke-test.yml` prek dejanja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Ti testi so lahkotno preverjanje po uvedbi (ali je agent dosegljiv in ali sledi osnovnim pričakovanjem glede pozivov?)in dopolnjujejo cevovod za evalvacijo v lekcijah 10 in 16. Glejte [tests/README.md](./tests/README.md) za preslikavo med katalogi, lekcijami in agenti. Lekcija 17 se izvaja lokalno s Foundry Local in nima gostovane končne točke, zato jo preverimo z neposrednim zagonom zvezka.

## Slog kode

### Pravila za Python

- **Različica Pythona**: 3.12+
- **Slog kode**: Upoštevajte standardna pravila Python PEP 8
- **Zvezki**: Uporabljajte jasne celice Markdown za razlago konceptov
- **Uvozi**: Uvoze združite po skupinah: standardna knjižnica, knjižnice tretjih oseb, lokalni uvozi

### Pravila za zvezke Jupyter

- Pred celice s kodo vključite opisne celice Markdown
- Za referenco v zvezke dodajte primere izhodov
- Uporabljajte jasna imena spremenljivk, ki ustrezajo konceptom lekcije
- Ohranite linearni vrstni red izvajanja zvezka (celica 1 → 2 → 3...)

### Organizacija datotek

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Gradnja in uvajanje

### Gradnja dokumentacije

Ta repozitorij za dokumentacijo uporablja Markdown:
- Datoteke README.md v mapi vsake lekcije
- Glavni README.md v korenskem imeniku repozitorija
- Avtomatiziran sistem prevajanja prek GitHub Actions

### CI/cevovod CD

Na voljo v `.github/workflows/`:

1. **co-op-translator.yml** - samodejno prevajanje v več kot 50 jezikov
2. **welcome-issue.yml** - pozdravi nove prijavitelje težav
3. **welcome-pr.yml** - pozdravi nove sodelavce s predlogi za združitev

### Uvajanje

To je izobraževalni repozitorij – postopka uvajanja ni. Uporabniki:
1. Ustvarijo razcepko repozitorija ali ga klonirajo
2. Zvezke izvajajo lokalno ali v GitHub Codespaces
3. Se učijo s spreminjanjem primerov in eksperimentiranjem z njimi

## Smernice za predloge za združitev

### Pred oddajo

1. **Preizkusite spremembe:**
   - V celoti zaženite zvezke, na katere vplivajo spremembe
   - Preverite, ali se vse celice izvedejo brez napak
   - Preverite, ali so izhodi ustrezni

2. **Posodobitve dokumentacije:**
   - Ob dodajanju novih konceptov posodobite README.md
   - V zvezke dodajte komentarje za zapleteno kodo
   - Poskrbite, da celice Markdown pojasnjujejo namen

3. **Spremembe datotek:**
   - Ne vključujte datotek `.env` v objave (uporabite `.env.example`)
   - Ne vključujte imenikov `venv/` ali `__pycache__/` v objave
   - Ohranite izhode zvezkov, kadar prikazujejo koncepte
   - Odstranite začasne datoteke in varnostne kopije zvezkov (`*-backup.ipynb`)

### Oblika naslova predloga za združitev

Uporabljajte opisne naslove:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Zahtevana preverjanja

- Zvezki se morajo izvesti brez napak
- Datoteke README morajo biti jasne in točne
- Upoštevajte obstoječe vzorce kode v repozitoriju
- Ohranite skladnost z drugimi lekcijami

## Dodatne opombe

### Pogoste pasti

1. **Neustrezna različica Pythona:**
   - Prepričajte se, da uporabljate Python 3.12+
   - Nekateri paketi morda ne delujejo s starejšimi različicami
   - Uporabite `python3 -m venv` za izrecno določitev različice Pythona

2. **Okoljske spremenljivke:**
   - Vedno ustvarite `.env` iz `.env.example`
   - Ne vključujte `.env` v objave (navedena je v `.gitignore`)
   - Prijavite se z `az login` za avtentikacijo Entra ID brez ključa

3. **Spori med paketi:**
   - Uporabite novo navidezno okolje
   - Namestite pakete iz `requirements.txt` namesto posamično
   - Nekateri zvezki morda zahtevajo dodatne pakete, navedene v njihovih celicah Markdown

4. **Storitve Azure:**
   - Storitve Azure AI zahtevajo aktivno naročnino
   - Nekatere funkcije so na voljo le v določenih regijah
   - Prepričajte se, da vaš uvedeni model Azure OpenAI podpira API Responses

### Učna pot

Priporočeni vrstni red lekcij:
1. **00-course-setup** - začnite tukaj z nastavitvijo okolja
2. **01-intro-to-ai-agents** - spoznajte osnove agentov UI
3. **02-explore-agentic-frameworks** - spoznajte različna ogrodja
4. **03-agentic-design-patterns** - osnovni načrtovalski vzorci
5. Nadaljujte po oštevilčenih lekcijah v zaporedju

### Izbira ogrodja

Ogrodje in izvajalno okolje izberite glede na svoje cilje:
- **Večina primerov Python v oblaku**: Microsoft Agent Framework (MAF) z `FoundryChatClient`; `as_agent()` ustvari agenta znotraj procesa.
- **Izjeme**: Nekateri primeri neposredno kličejo Azure OpenAI, lekcija 17 pa uporablja Foundry Local. Predpogoje preverite v datoteki README posamezne lekcije.
- **Agenti s pozivi na strežniški strani** zahtevajo izrecen klic za ustvarjanje različice agenta. Gostovanje kode ogrodja je ločen korak uvajanja; glejte lekciji 02 in 16.

### Pomoč

- Pridružite se skupnosti [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Za posebna navodila preglejte datoteke README posameznih lekcij
- Za pregled tečaja preverite glavno datoteko [README.md](./README.md) v repozitoriju
- Za podrobna navodila glejte [Nastavitev tečaja](./00-course-setup/README.md) in sledite postopku nastavitve

### Prispevanje

To je odprt izobraževalni projekt. Prispevki so dobrodošli:
- Izboljšajte primere kode
- Popravite tipkarske ali druge napake
- Dodajte pojasnjevalne komentarje
- Predlagajte nove teme za lekcije
- Prevajajte v dodatne jezike

Za trenutne potrebe glejte [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) v repozitoriju.

## Posebnosti projekta

### Večjezična podpora

Ta repozitorij uporablja avtomatiziran sistem prevajanja:
- Podprtih je več kot 50 jezikov
- Prevodi so v imenikih `/translations/<lang-code>/` v repozitoriju
- Potek dela GitHub Actions skrbi za posodobitve prevodov
- Izvorne datoteke so v angleščini v korenskem imeniku repozitorija

### Struktura lekcij

Vsaka lekcija sledi enotnemu vzorcu:
1. Sličica videoposnetka s povezavo
2. Pisna vsebina lekcije (README.md)
3. Primeri kode v več ogrodjih
4. Učni cilji in predpogoji
5. Povezave do dodatnih učnih virov

### Poimenovanje primerov kode

Oblika: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - lekcija 1, MAF Python
- `14-sequential.ipynb` - lekcija 14, napredni vzorci MAF
- `16-python-agent-framework.ipynb` - lekcija 16, produkcijski agent za podporo strankam
- `17-local-agent-foundry-local.ipynb` - lekcija 17, lokalni agent s Foundry Local + Qwen

### Posebni imeniki

- `translated_images/` - lokalizirane slike za prevode
- `images/` - izvirne slike za angleško vsebino
- `.devcontainer/` - konfiguracija razvojnega vsebnika VS Code
- `.github/` - poteki dela in predloge GitHub Actions

### Odvisnosti

Ključni paketi iz `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework in integracije tečaja
- `azure-ai-projects` - projekti Microsoft Foundry in različice agentov
- `azure-identity` - avtentikacija Azure (AzureCliCredential)
- `azure-search-documents` - integracija Azure AI Search
- `mcp[cli]` - podpora za Model Context Protocol

Izbirni oddaljeni odjemalci A2A uporabljajo `agent-framework-a2a` in `a2a-sdk`, katerih različici sta ločeno določeni v `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->