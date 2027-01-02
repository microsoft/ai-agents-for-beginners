# AGENTS.md

## Pregled projekta

To skladišče vsebuje »AI Agents for Beginners« – obsežen izobraževalni tečaj, ki uči vse potrebno za izdelavo agentov umetne inteligence. Tečaj obsega 18 lekcij (s številkami od 00 do 18) ki obravnavajo osnove, vzorce načrtovanja, ogrodja, uvajanje v produkcijo, lokalne/agente v napravi in varnost agentov umetne inteligence.

**Ključne tehnologije:**
- Python 3.12 ali novejši
- Zvezki Jupyter za interaktivno učenje
- Ogrodja umetne inteligence: Microsoft Agent Framework (MAF)
- Platforma v oblaku: Microsoft Foundry in Microsoft Foundry Agent Service

**Arhitektura:**
- Struktura po lekcijah (Imeniki 00–18)
- Vsaka lekcija vsebuje: dokumentacijo README, vzorčno kodo (zvezke Jupyter)in slike
- Podpora za več jezikov prek sistema za samodejno prevajanje
- Zvezki Python v lekcijah večinoma uporabljajo Microsoft Agent Framework za primere v oblaku, z izjemami, specifičnimi za ponudnike in lokalna izvajalna okolja

## Ukazi za nastavitev

### Predpogoji
- Python 3.12 ali novejši
- Naročnina Azure (za Microsoft Foundry)
- Nameščen in preverjen Azure CLI (`az login`)

### Začetna nastavitev

1. **Klonirajte ali razvejite skladišče:**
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

4. **Nastavite spremenljivke okolja:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Zahtevane spremenljivke okolja

Za **Microsoft Foundry** (obvezno):
- `AZURE_AI_PROJECT_ENDPOINT` - Končna točka projekta Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Ime uvedbe modela (npr. gpt-5-mini)

Za **izbirno integracijo iskanja v lekciji 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) končna točka storitve
- `AZURE_SEARCH_API_KEY` - Ključ za poizvedbe za obstoječi indeks. Zvezek Python v lekciji 05 uporablja podatke v pomnilniku.

Preverjanje pristnosti: zaženite `az login` pred zagonom zvezkov (uporablja `AzureCliCredential`).

## Potek razvoja

### Zagon zvezkov Jupyter

Vsaka lekcija vsebuje več zvezkov Jupyter za različna ogrodja:

1. **Zaženite Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Pomaknite se do imenika lekcije** (npr. `01-intro-to-ai-agents/code_samples/`)

3. **Odprite zvezke in jih zaženite:**
   - `*-python-agent-framework.ipynb` - Z uporabo Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Z uporabo Microsoft Agent Framework (.NET)

### Delo z Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Zahteva naročnino Azure
- Uporablja `FoundryChatClient` za API Responses projekta; `as_agent()` ustvari agenta v procesu, ne pa vira na portalu.
- Primerno za produkcijo z vgrajeno opazljivostjo
- Vzorec datotek: `*-python-agent-framework.ipynb`

## Navodila za testiranje

To je izobraževalno skladišče z vzorčno kodo, ne produkcijska koda z avtomatiziranimi testi. Če želite preveriti nastavitev in spremembe:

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

3. **Preverite spremenljivke okolja:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Zagon posameznih zvezkov

Odprite zvezke v Jupyterju in zaporedno zaženite celice. Vsak zvezek je samostojen in vsebuje:
- Stavke za uvoz
- Nalaganje konfiguracije
- Primer izvedbe agentov
- Pričakovane izhode v celicah Markdown

### Preizkus delovanja uvedenih agentov

Pri lekcijah, v katerih je agent uveden kot gostovani agent Microsoft Foundry (01, 04, 05, 16)skladišče vsebuje kataloge preizkusov delovanja v `tests/` ki jih zažene potek dela `.github/workflows/smoke-test.yml` prek dejanja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) To je lahek preizkus po uvedbi, ki preveri (ali je agent dosegljiv in upošteva osnovna pričakovanja glede pozivov?), ki dopolnjuje cevovod za vrednotenje v lekcijah 10 in 16. Glejte [teste/README.md](./tests/README.md) za povezavo kataloga z lekcijami in agenti. Lekcija 17 se izvaja lokalno s Foundry Local in nima gostovane končne točke, zato jo preverite tako, da neposredno zaženete njen zvezek.

## Slog kode

### Pravila za Python

- **Različica Pythona**: 3.12+
- **Slog kode**: Upoštevajte standardne konvencije Python PEP 8
- **Zvezki**: Uporabljajte jasne celice Markdown za razlago konceptov
- **Uvozi**: Razvrstite jih v skupine: standardna knjižnica, knjižnice drugih ponudnikov in lokalni uvozi

### Pravila za zvezke Jupyter

- Pred celice s kodo vključite opisne celice Markdown
- V zvezke dodajte primere izhoda za ponazoritev
- Uporabljajte jasna imena spremenljivk, povezana s koncepti lekcije
- Ohranite zaporedno izvajanje zvezka (celica 1 → 2 → 3 ...)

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

To skladišče za dokumentacijo uporablja Markdown:
- Datoteke README.md v imeniku vsake lekcije
- Glavna datoteka README.md v korenu skladišča
- Sistem za samodejno prevajanje prek GitHub Actions

### CI/Cevovod CD

Nahaja se v `.github/workflows/`:

1. **co-op-translator.yml** - Samodejno prevajanje v več kot 50 jezikov
2. **welcome-issue.yml** - Pozdrav novim avtorjem prijav težav
3. **welcome-pr.yml** - Pozdrav novim sodelavcem, ki prispevajo zahtevke za združitev

### Uvajanje

To je izobraževalno skladišče – postopka uvajanja ni. Uporabniki lahko:
1. razvejijo ali klonirajo skladišče
2. zaženejo zvezke lokalno ali v GitHub Codespaces
3. se učijo s spreminjanjem in preizkušanjem primerov

## Smernice za zahtevke za združitev

### Pred oddajo

1. **Preizkusite spremembe:**
   - V celoti zaženite zvezke, na katere spremembe vplivajo
   - Preverite, ali se vse celice izvedejo brez napak
   - Preverite ustreznost izhodov

2. **Posodobitve dokumentacije:**
   - Če dodajate nove koncepte, posodobite README.md
   - Za zapleteno kodo dodajte komentarje v zvezke
   - Poskrbite, da celice Markdown pojasnjujejo namen

3. **Spremembe datotek:**
   - Ne pošiljajte `.env` datotek (uporabite `.env.example`)
   - Ne pošiljajte `venv/` ali `__pycache__/` imenikov
   - Ohranite izhode zvezkov, kadar ponazarjajo koncepte
   - Odstranite začasne datoteke in varnostne kopije zvezkov (`*-backup.ipynb`)

### Oblika naslova zahtevka za združitev

Uporabljajte opisne naslove:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Obvezna preverjanja

- Zvezke je treba izvesti brez napak
- Datoteke README morajo biti jasne in točne
- Upoštevajte obstoječe vzorce kode v skladišču
- Ohranite skladnost z drugimi lekcijami

## Dodatne opombe

### Pogoste težave

1. **Neujemanje različice Pythona:**
   - Prepričajte se, da uporabljate Python 3.12 ali novejši
   - Nekateri paketi morda ne delujejo s starejšimi različicami
   - Uporabite `python3 -m venv` za izrecno določitev različice Pythona

2. **Spremenljivke okolja:**
   - Vedno ustvarite `.env` iz `.env.example`
   - Ne pošiljajte `.env` datoteke (nahaja se v `.gitignore`)
   - Prijavite se z `az login` za preverjanje pristnosti Entra ID brez ključa

3. **Spori med paketi:**
   - Uporabite sveže navidezno okolje
   - Namestite iz `requirements.txt` namesto posameznih paketov
   - Nekateri zvezki morda zahtevajo dodatne pakete, navedene v celicah Markdown

4. **Storitve Azure:**
   - Storitve Azure AI zahtevajo aktivno naročnino
   - Nekatere funkcije so na voljo le v določenih regijah
   - Prepričajte se, da vaša uvedba modela Azure OpenAI podpira API Responses

### Učna pot

Priporočeno zaporedje lekcij:
1. **00-course-setup** - Začnite tukaj z nastavitvijo okolja
2. **01-intro-to-ai-agents** - Spoznajte osnove agentov umetne inteligence
3. **02-explore-agentic-frameworks** - Spoznajte različna ogrodja
4. **03-agentic-design-patterns** - Osnovni vzorci načrtovanja
5. Nadaljujte zaporedno skozi oštevilčene lekcije

### Izbira ogrodja

Ogrodje in izvajalno okolje izberite glede na svoje cilje:
- **Večina primerov za Python v oblaku**: Microsoft Agent Framework (MAF) z `FoundryChatClient`; `as_agent()` ustvari agenta v procesu.
- **Izjeme**: Nekateri primeri neposredno kličejo Azure OpenAI, lekcija 17 pa uporablja Foundry Local. Predpogoje preverite v datoteki README posamezne lekcije.
- **Pozivni agenti na strežniški strani** zahtevajo izrecen klic za ustvarjanje različice agenta. Gostovanje kode ogrodja je ločen korak uvajanja; glejte lekciji 02 in 16.

### Pomoč

- Pridružite se strežniku Discord skupnosti [Microsoft Foundry](https://aka.ms/ai-agents/discord)
- Za posebna navodila preglejte datoteke README posameznih lekcij
- Oglejte si glavno datoteko [README.md](./README.md) za pregled tečaja
- Glejte [Nastavitev tečaja](./00-course-setup/README.md) za podrobna navodila za nastavitev

### Prispevanje

To je odprt izobraževalni projekt. Prispevki so dobrodošli:
- Izboljšajte vzorčno kodo
- Popravite tipkarske ali druge napake
- Dodajte pojasnjevalne komentarje
- Predlagajte teme za nove lekcije
- Prevedite v dodatne jezike

Glejte [težave na GitHubu](https://github.com/microsoft/ai-agents-for-beginners/issues) za trenutne potrebe.

## Kontekst, značilen za projekt

### Podpora za več jezikov

To skladišče uporablja sistem za samodejno prevajanje:
- Podprtih je več kot 50 jezikov
- Prevodi v imenikih `/translations/<lang-code>/` so shranjeni v imenikih
- Potek dela GitHub Actions obravnava posodobitve prevodov
- Izvorne datoteke v korenu skladišča so v angleščini

### Struktura lekcije

Vsaka lekcija ima enotno strukturo:
1. Sličica videoposnetka s povezavo
2. Pisna vsebina lekcije (README.md)
3. Vzorčna koda v več ogrodjih
4. Učni cilji in predpogoji
5. Povezave do dodatnih učnih virov

### Poimenovanje vzorčne kode

Oblika: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lekcija 1, MAF Python
- `14-sequential.ipynb` - Lekcija 14, napredni vzorci MAF
- `16-python-agent-framework.ipynb` - Lekcija 16, produkcijski agent za podporo strankam
- `17-local-agent-foundry-local.ipynb` - Lekcija 17, lokalni agent s Foundry Local + Qwen

### Posebni imeniki

- `translated_images/` - Lokalizirane slike za prevode
- `images/` - Izvirne slike za angleško vsebino
- `.devcontainer/` - Konfiguracija razvojnega vsebnika VS Code
- `.github/` - Poteki dela in predloge GitHub Actions

### Odvisnosti

Ključni paketi iz `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework in integracije za tečaj
- `azure-ai-projects` - Projekti Microsoft Foundry in različice agentov
- `azure-identity` - Preverjanje pristnosti Azure (AzureCliCredential)
- `azure-search-documents` - Integracija Azure AI Search
- `mcp[cli]` - Podpora za Model Context Protocol

Izbirni oddaljeni odjemalci A2A uporabljajo `agent-framework-a2a` in `a2a-sdk`, ki sta določena ločeno v `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->