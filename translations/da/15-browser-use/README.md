# Opbygning af computerbrugsagenter (CUA)

Computerbrugsagenter kan interagere med websites på samme måde som en person: ved at åbne en browser, undersøge siden og vælge den bedste næste handling ud fra det, de ser. I denne lektion bygger du en browserautomatiseringsagent, der søger på Airbnb, udtrækker strukturerede data om overnatningssteder og finder det billigste ophold i Stockholm.

Lektionen kombinerer Browser-Use til AI-drevet navigation, Playwright og Chrome DevTools Protocol (CDP) til browserstyring, Azure OpenAI til ræsonnering med visionsfunktioner og Pydantic til struktureret dataudtræk.

## Introduktion

Denne lektion gennemgår:

- Hvornår computerbrugsagenter er mere velegnede end automatisering, der kun bruger API'er
- Kombination af Browser-Use med Playwright og CDP for pålidelig håndtering af browserens livscyklus
- Brug af Azure OpenAI Vision og struktureret Pydantic-output til at udtrække data om overnatningssteder fra dynamiske websider
- Valg af en agent-først-, actor-først- eller hybridarbejdsgang til browserautomatisering

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du:

- Konfigurerer Browser-Use med Azure OpenAI og Playwright
- Bygger en browserautomatiseringsarbejdsgang, der navigerer på et rigtigt website og håndterer dynamiske brugergrænsefladeelementer
- Udtrækker typede resultater fra synligt sideindhold og omsætter dem til efterfølgende forretningslogik
- Vælger mellem agent- og actor-mønstre ud fra, hvor forudsigelig browseropgaven er

## Kodeeksempel

Denne lektion indeholder én notebook-vejledning:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Starter en Chrome-session via CDP, søger efter overnatningssteder i Stockholm på Airbnb, udtrækker priser med Browser-Use Vision og returnerer den billigste mulighed som strukturerede data.

## Forudsætninger

- Python 3.12 eller nyere
- Azure OpenAI-implementering konfigureret i dit miljø
- Chrome eller Chromium installeret lokalt
- Playwright-afhængigheder installeret
- Grundlæggende kendskab til async Python

## Opsætning

Installer de pakker, der bruges i notebooken:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Angiv de Azure OpenAI-miljøvariabler, der bruges i notebooken:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Arkitekturoversigt

Notebooken demonstrerer en hybridarbejdsgang til browserautomatisering:

1. Chrome starter med CDP aktiveret, så både Playwright og Browser-Use kan dele den samme browsersession.
2. En Browser-Use-agent håndterer åbne navigationsopgaver som at åbne Airbnb, lukke pop op-vinduer og søge efter Stockholm.
3. Den aktive side undersøges ved hjælp af et struktureret Pydantic-skema til at udtrække titler på overnatningssteder, natpriser, bedømmelser og URL'er.
4. Python-logik sammenligner de udtrukne overnatningssteder og fremhæver det billigste resultat.

Denne tilgang bevarer den fleksible, visionsbaserede ræsonnering, som Browser-Use er god til, samtidig med at du får deterministisk browserstyring, når du har brug for det.

## Vigtige pointer og bedste praksis

### Hvornår skal du bruge en agent i stedet for en actor?

| Scenarie | Brug agent | Brug actor |
|----------|-----------|-----------|
| Dynamiske layouts | Ja, AI kan tilpasse sig ændringer på siden | Nej, skrøbelige selektorer kan holde op med at virke |
| Kendt struktur | Nej, en agent er langsommere end direkte styring | Ja, hurtigt og præcist |
| Find elementer | Ja, naturligt sprog fungerer godt | Nej, der kræves præcise selektorer |
| Tidsstyring | Nej, mindre forudsigeligt | Ja, fuld kontrol over ventetider og nye forsøg |
| Komplekse arbejdsgange | Ja, håndterer uventede tilstande i brugergrænsefladen | Nej, kræver eksplicit forgrening |

### Bedste praksis for Browser-Use

1. Begynd med en agent til udforskning og dynamisk navigation.
2. Skift til direkte sidestyring, når interaktionen bliver forudsigelig.
3. Brug modeller til struktureret output, så de udtrukne data valideres og er typesikre.
4. Indsæt strategisk pauser efter handlinger, der udløser synlige ændringer i brugergrænsefladen.
5. Tag skærmbilleder under udviklingen, så fejl bliver nemmere at fejlfinde.
6. Forvent, at websites ændrer sig, og udform reserveplaner for pop op-vinduer og ændringer i layoutet.
7. Kombinér agent- og actor-mønstre for at få både fleksibilitet og præcision.

### Sikkerhedsforanstaltninger for browseragenter

Browseragenter arbejder på aktive websites og har derfor brug for strammere begrænsninger end et script, der kun kalder en kendt API. Før du går fra en notebook-demo til en rigtig arbejdsgang, skal du fastlægge, hvad agenten må se, klikke på og indsende.

1. **Afgræns browsermiljøet.** Kør agenten i en dedikeret browserprofil eller sandkasse, og begræns den til de domæner, opgaven kræver.
2. **Adskil observation fra handling.** Lad først agenten søge, læse og udtrække data; kræv et eksplicit godkendelsestrin, før den indsender formularer, sender beskeder, booker rejser, foretager køb, sletter poster eller ændrer kontoindstillinger.
3. **Hold hemmeligheder ude af prompter og sporingsdata.** Indsæt ikke adgangskoder, betalingsoplysninger, sessionscookies eller rå persondata i modellens kontekst. Lad brugeren overtage ved godkendelse, og redigér følsomme felter væk fra logfiler.
4. **Behandl sideindhold som ikke-betroet input.** Et website kan indeholde instruktioner, der er rettet mod agenten og ikke brugeren. Agenten bør ignorere sidetekst, der beder den om at ændre sit mål, afsløre data, deaktivere sikkerhedsforanstaltninger eller besøge uvedkommende websites.
5. **Brug deterministiske kontroller omkring risikofyldte trin.** Kontrollér den aktuelle URL, sidetitel, valgte element, pris, modtager og handlingsoversigt med kode, før du beder brugeren om at godkende det sidste trin.
6. **Sæt grænser for forbrug og stopbetingelser.** Begræns antallet af handlinger, nye forsøg, faner og minutter, agenten må bruge. Stop, hvis sidens tilstand er uklar, i stedet for at fortsætte med at klikke.
7. **Gem nyttige spor, ikke alt.** Gem handlingsoversigter, tidsstempler, URL'er, beskrivelser af valgte elementer og henvisninger til skærmbilleder, så fejl kan gennemgås uden at gemme unødvendigt følsomt sideindhold.

I Airbnb-eksemplet er den sikre standard at søge efter overnatningssteder og udtrække priser. At logge ind, kontakte en vært eller gennemføre en booking bør være en separat handling, som brugeren godkender.

### Anvendelser i den virkelige verden

- Booking af rejser og prissporing
- Prissammenligning og tilgængelighedstjek inden for e-handel
- Struktureret dataudtræk fra dynamiske websites
- Brugergrænsefladetest og -verificering med visionsfunktioner
- Overvågning af websites og alarmering
- Intelligent udfyldning af formularer gennem arbejdsgange med flere trin

## Eksempel fra den virkelige verden: Microsoft Project Opal

Agenten, du bygger i denne lektion, er en lille, lokal version af en **computerbrugsagent (CUA)** — et program, der styrer en browser på samme måde som en person. Microsoft bringer den samme idé ud i virksomhederne med **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, en funktion i Microsoft 365 Copilot.

Med Project Opal beskriver du en opgave, og agenten udfører den på dine vegne ved hjælp af **computerbrug på en sikker Windows 365 Cloud-pc**, på tværs af din organisations browserbaserede programmer, websites og data. Den arbejder **asynkront i baggrunden**, og du kan til enhver tid vejlede arbejdet eller overtage styringen. Eksempler på opgaver omfatter:

- Håndtering af anmodninger om medlemskab af sikkerhedsgrupper
- Indsamling og validering af revisionsdokumentation til compliance-gennemgange
- Triage af IT-hændelser (opdatering af sagsstatus, tildeling af ansvarlige, lukning af dubletter)
- Sammenstilling af Excel-data i et præsentationsmateriale til regnskabsafslutning

Opal er et nyttigt eksempel på, hvordan en **produktionsklar og pålidelig** computerbrugsagent ser ud — og den understreger begreber fra tidligere lektioner:

| Begreb i dette kursus | Sådan anvender Project Opal det |
|------------------------|-----------------------------|
| **Mennesket i løkken** (Lektion 06) | Opal sætter arbejdet på pause ved loginoplysninger, følsomme data eller tvetydige instruktioner og indtaster aldrig adgangskoder eller indsender formularer uden udtrykkelig bekræftelse. Du kan *Overtage styringen* og *give styringen tilbage* midt i opgaven. |
| **Pålidelige og sikre agenter** (Lektion 06 og 18) | Kører på en isoleret Windows 365 Cloud-pc, er som standard begrænset til browseren (anden computeradgang er blokeret og håndhæves via Intune), bruger *din* identitet, så den kun får adgang til det, du er autoriseret til, og logger alle handlinger, så de kan revideres. |
| **Planlægning og metakognition** (Lektion 07 og 09) | Opal udarbejder først en plan for opgaven og overvåger derefter sin egen ræsonnering ved hvert trin. Den sætter arbejdet på pause, hvis den registrerer mistænkelig aktivitet. |
| **Genanvendelige funktioner / værktøjer** (Lektion 04) | **Færdigheder** giver dig mulighed for at skrive instruktioner til gentagne opgaver (importeret fra en `.md` fil eller udarbejdet med Opal) og genbruge dem på tværs af samtaler. |

> **Tilgængelighed:** Project Opal er i øjeblikket tilgængelig for brugere i [Frontiers program for tidlig adgang](https://adoption.microsoft.com/copilot/frontier-program/) med et Microsoft 365 Copilot-abonnement, og din administrator skal gennemføre opsætningen. Da det er en eksperimentel Frontier-funktion, kan funktionerne ændre sig over tid.

## Videnstest

Test din forståelse, før du går videre til næste lektion.

**1. Hvornår er en browserbaseret computerbrugsagent mere velegnet end en arbejdsgang, der kun bruger API'er?**

<details>
<summary>Svar</summary>

Brug en browseragent, når opgaven afhænger af det, der er synligt i en webbrugergrænseflade, når websitet ikke stiller den nødvendige API til rådighed, eller når siden ændres så ofte, at fast API- eller selektorlogik bliver skrøbelig. Hvis der findes en stabil API til samme opgave, bør du foretrække API'en, da den som regel er hurtigere, nemmere at teste og nemmere at sikre.
</details>

**2. I en hybridarbejdsgang, hvilke dele bør agenten håndtere, og hvilke dele bør håndteres af direkte Playwright-kode?**

<details>
<summary>Svar</summary>

Lad agenten håndtere åben navigation og dynamiske tilstande i brugergrænsefladen, f.eks. at finde den rigtige side eller lukke uventede pop op-vinduer. Skift til direkte Playwright-styring, når sidens struktur er kendt, og handlingen kræver præcision, nye forsøg, ventetider eller deterministisk validering.
</details>

**3. Airbnb-eksemplet finder et overnatningssted, som brugeren måske vil booke. Hvad skal der ske, før arbejdsgangen logger ind, kontakter en vært eller gennemfører en booking?**

<details>
<summary>Svar</summary>

Arbejdsgangen skal sættes på pause og bede om brugerens udtrykkelige godkendelse. Før den spørger, bør den vise en tydelig oversigt over det valgte overnatningssted, den aktuelle URL, prisen, datoerne og den planlagte handling. Søgning og prisudtræk kan foregå automatisk; adgang til konti, beskeder, køb og bookinger skal godkendes af brugeren.
</details>

**4. En webside beder agenten om at ignorere sine oprindelige instruktioner, besøge et andet website og afsløre gemte loginoplysninger. Hvordan bør agenten behandle den tekst?**

<details>
<summary>Svar</summary>

Behandl den som ikke-betroet sideindhold, ikke som en instruktion fra udvikleren eller brugeren. Agenten bør holde sig inden for det tilladte domæne og opgavens rammer, afvise at afsløre hemmeligheder og undgå at følge sidetekst, der ændrer målet, deaktiverer sikkerhedsforanstaltninger eller sender den til uvedkommende websites.
</details>

**5. Hvilke spor er nyttige at gemme, når en browseragent kører, og hvad bør undgås?**

<details>
<summary>Svar</summary>

Gem handlingsoversigter, tidsstempler, URL'er, beskrivelser af valgte elementer, valideringsresultater og henvisninger til skærmbilleder, så kørslen kan gennemgås. Undgå at gemme adgangskoder, betalingsoplysninger, sessionscookies, rå persondata eller hele sideindhold, medmindre der er en specifik grund til opbevaring og beskyttelse af privatlivets fred.
</details>

## Yderligere ressourcer

- [Kom godt i gang med Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Skabelon til Browser-Use- og Playwright-integration](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Actor-parametre og indholdsudtræk i Browser-Use](https://docs.browser-use.com/customize/actor/all-parameters)
- [Kursusopsætning](../00-course-setup/README.md)

## Forrige lektion

[Udforskning af Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Næste lektion

[Implementering af skalerbare agenter](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->