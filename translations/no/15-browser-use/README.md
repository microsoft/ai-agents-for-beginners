# Bygge agenter for datamaskinbruk (CUA)

Agenter for datamaskinbruk kan samhandle med nettsteder på samme måte som en person: ved å åpne en nettleser, undersøke siden og utføre den beste neste handlingen ut fra det de ser. I denne leksjonen bygger du en agent for nettleserautomatisering som søker på Airbnb, henter ut strukturerte oppføringsdata og finner det billigste oppholdet i Stockholm.

Leksjonen kombinerer Browser-Use for AI-drevet navigering, Playwright og Chrome DevTools Protocol (CDP) for nettleserstyring, Azure OpenAI for resonnement med støtte for syn og Pydantic for strukturert datauttrekk.

## Introduksjon

Denne leksjonen tar for seg:

- Å forstå når agenter for datamaskinbruk passer bedre enn automatisering som bare bruker API-er
- Å kombinere Browser-Use med Playwright og CDP for pålitelig håndtering av nettleserens livssyklus
- Å bruke Azure OpenAI Vision og strukturert Pydantic-utdata til å hente ut oppføringsdata fra dynamiske nettsider
- Å avgjøre når du bør bruke en arbeidsflyt for nettleserautomatisering som prioriterer agenten, aktøren eller en hybridtilnærming

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Konfigurere Browser-Use med Azure OpenAI og Playwright
- Bygge en arbeidsflyt for nettleserautomatisering som navigerer på et ekte nettsted og håndterer dynamiske UI-elementer
- Hente ut typede resultater fra synlig sideinnhold og bruke dem i videre forretningslogikk
- Velge mellom agent- og aktørmønstre ut fra hvor forutsigbar nettleseroppgaven er

## Kodeeksempel

Denne leksjonen inneholder én notatbokveiledning:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Starter en Chrome-økt via CDP, søker etter Airbnb-oppføringer i Stockholm, henter ut priser med Browser-Use Vision og returnerer det billigste alternativet som strukturerte data.

## Forutsetninger

- Python 3.12 eller nyere
- En Azure OpenAI-distribusjon konfigurert i miljøet ditt
- Chrome eller Chromium installert lokalt
- Playwright-avhengigheter installert
- Grunnleggende kjennskap til asynkron Python

## Oppsett

Installer pakkene som brukes i notatboken:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Angi miljøvariablene for Azure OpenAI som brukes i notatboken:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Arkitekturoversikt

Notatboken viser en hybrid arbeidsflyt for nettleserautomatisering:

1. Chrome starter med CDP aktivert, slik at både Playwright og Browser-Use kan dele den samme nettleserøkten.
2. En Browser-Use-agent håndterer åpne navigeringsoppgaver, for eksempel å åpne Airbnb, lukke popup-vinduer og søke etter Stockholm.
3. Den aktive siden undersøkes med et strukturert Pydantic-skjema for å hente ut titler på oppføringer, nattpriser, vurderinger og URL-er.
4. Python-logikk sammenligner de uttrukne oppføringene og fremhever det billigste resultatet.

Denne tilnærmingen beholder det fleksible, synsbaserte resonnementet Browser-Use er god på, samtidig som den gir deg deterministisk nettleserstyring når du trenger det.

## Viktige læringspunkter og anbefalte fremgangsmåter

### Når bør du bruke agent kontra aktør

| Scenario | Bruk agent | Bruk aktør |
|----------|-----------|-----------|
| Dynamiske oppsett | Ja, AI kan tilpasse seg endringer på siden | Nei, skjøre selektorer kan slutte å virke |
| Kjent struktur | Nei, en agent er tregere enn direkte styring | Ja, raskt og presist |
| Finne elementer | Ja, naturlig språk fungerer godt | Nei, eksakte selektorer kreves |
| Tidsstyring | Nei, mindre forutsigbart | Ja, full kontroll over venting og nye forsøk |
| Komplekse arbeidsflyter | Ja, håndterer uventede UI-tilstander | Nei, krever eksplisitt forgrening |

### Anbefalte fremgangsmåter for Browser-Use

1. Begynn med en agent for utforskning og dynamisk navigering.
2. Bytt til direkte sidestyring når samhandlingen blir forutsigbar.
3. Bruk modeller for strukturerte utdata, slik at uttrukne data valideres og er typesikre.
4. Legg inn forsinkelser strategisk etter handlinger som utløser synlige endringer i brukergrensesnittet.
5. Ta skjermbilder mens du jobber, slik at feil blir enklere å feilsøke.
6. Regn med at nettsteder endres, og utform reserveplaner for popup-vinduer og endringer i oppsettet.
7. Kombiner agent- og aktørmønstre for å få både fleksibilitet og presisjon.

### Sikkerhetsbegrensninger for nettleseragenter

Nettleseragenter bruker aktive nettsteder, så de trenger strengere begrensninger enn et skript som bare kaller et kjent API. Før du går fra en demonstrasjon i en notatbok til en faktisk arbeidsflyt, må du definere hva agenten kan se, klikke på og sende inn.

1. **Avgrens nettlesermiljøet.** Kjør agenten i en egen nettleserprofil eller sandkasse, og begrens den til domenene oppgaven krever.
2. **Skill observasjon fra handling.** La agenten søke, lese og hente ut data først. Krev et eksplisitt godkjenningstrinn før den sender inn skjemaer, sender meldinger, bestiller reiser, foretar kjøp, sletter oppføringer eller endrer kontoinnstillinger.
3. **Hold hemmeligheter utenfor ledetekster og sporingsdata.** Ikke legg passord, betalingsopplysninger, øktinformasjonskapsler eller rå personopplysninger inn i modellkonteksten. La brukeren overta ved autentisering, og fjern sensitive felt fra logger.
4. **Behandle sideinnhold som upålitelig inndata.** Et nettsted kan inneholde instruksjoner som er rettet mot agenten, ikke brukeren. Agenten bør ignorere sidetekst som ber den endre målet, avsløre data, deaktivere sikkerhetstiltak eller besøke uvedkommende nettsteder.
5. **Bruk deterministiske kontroller rundt risikofylte trinn.** Kontroller gjeldende URL, sidetittel, valgt element, pris, mottaker og handlingssammendrag med kode før du ber brukeren godkjenne det siste trinnet.
6. **Sett grenser og stoppvilkår.** Begrens hvor mange handlinger, nye forsøk, faner og minutter agenten kan bruke. Stopp hvis sidetilstanden er tvetydig, i stedet for å fortsette å klikke.
7. **Lagre nyttige bevis, ikke alt.** Lagre handlingssammendrag, tidsstempler, URL-er, beskrivelser av valgte elementer og referanser til skjermbilder, slik at feil kan gjennomgås uten å lagre unødvendig sensitivt sideinnhold.

I Airbnb-eksempelet er det trygge standardvalget å søke etter oppføringer og hente ut priser. Innlogging, kontakt med en vert eller fullføring av en bestilling bør være en separat handling som brukeren godkjenner.

### Bruksområder i den virkelige verden

- Reisebestilling og prissporing
- Prissammenligning og tilgjengelighetssjekk for netthandel
- Strukturert datauttrekk fra dynamiske nettsteder
- UI-testing og verifisering med støtte for syn
- Nettstedsovervåking og varsling
- Intelligent utfylling av skjemaer på tvers av flertrinnsprosesser

## Eksempel fra den virkelige verden: Microsoft Project Opal

Agenten du bygger i denne leksjonen, er en liten, lokal versjon av en **agent for datamaskinbruk (CUA)** — et program som styrer en nettleser på samme måte som en person. Microsoft tar med seg den samme ideen til bedriftsmarkedet med **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, en funksjon i Microsoft 365 Copilot.

Med Project Opal beskriver du en oppgave, og agenten utfører den på dine vegne ved hjelp av **datamaskinbruk på en sikker Windows 365 Cloud-PC**, på tvers av nettleserbaserte apper, nettsteder og data i organisasjonen din. Den arbeider **asynkront i bakgrunnen**, og du kan veilede arbeidet eller overta når som helst. Eksempler på oppgaver er:

- Håndtering av forespørsler om medlemskap i sikkerhetsgrupper
- Innhenting og validering av revisjonsbevis til samsvarsgjennomganger
- Sortering av IT-hendelser (oppdatering av billettstatus, tildeling av ansvarlige, lukking av duplikater)
- Sammenstilling av Excel-data i en presentasjon for økonomisk avslutning

Opal er et nyttig eksempel på hvordan en **produksjonsklar og pålitelig** agent for datamaskinbruk ser ut — og understreker konsepter fra tidligere leksjoner:

| Konsept i dette kurset | Slik bruker Project Opal det |
|------------------------|-----------------------------|
| **Menneske i løkken** (Leksjon 06) | Opal stopper opp ved påloggingsinformasjon, sensitive data eller tvetydige instruksjoner, og oppgir aldri passord eller sender inn skjemaer uten eksplisitt bekreftelse. Du kan *Overta kontrollen* og *Gi tilbake kontrollen* midt i en oppgave. |
| **Pålitelig og sikker AI-agent** (Leksjon 06 og 18) | Kjører på en isolert Windows 365 Cloud-PC, med bare nettlesertilgang som standard (annen tilgang til datamaskinen er blokkert og håndheves via Intune), bruker *din* identitet, slik at den bare får tilgang til det du er autorisert til å bruke, og logger alle handlinger for revisjon. |
| **Planlegging og metakognisjon** (Leksjon 07 og 09) | Opal lager først en plan for jobben, overvåker deretter sitt eget resonnement ved hvert trinn og stopper hvis den oppdager mistenkelig aktivitet. |
| **Gjenbrukbare funksjoner / verktøy** (Leksjon 04) | **Ferdigheter** lar deg skrive instruksjoner for gjentakende jobber (importert fra en `.md` fil eller skrevet med Opal) og gjenbrukt på tvers av samtaler. |

> **Tilgjengelighet:** Project Opal er for øyeblikket tilgjengelig for brukere i [Frontier-programmet for tidlig tilgang](https://adoption.microsoft.com/copilot/frontier-program/) med et Microsoft 365 Copilot-abonnement, og administratoren må fullføre oppsettet. Siden dette er en eksperimentell Frontier-funksjon, kan funksjonaliteten endres over tid.

## Kunnskapstest

Test forståelsen din før du går videre til neste leksjon.

**1. Når passer en agent for datamaskinbruk i nettleseren bedre enn en arbeidsflyt som bare bruker API-er?**

<details>
<summary>Svar</summary>

Bruk en nettleseragent når oppgaven avhenger av det som er synlig i et nettgrensesnitt, nettstedet ikke tilbyr det nødvendige API-et, eller siden endres så ofte at fast API- eller selektorlogikk blir skjør. Hvis det finnes et stabilt API for samme oppgave, bør du foretrekke API-et fordi det vanligvis er raskere, enklere å teste og enklere å sikre.
</details>

**2. I en hybrid arbeidsflyt, hvilke deler bør agenten håndtere, og hvilke deler bør håndteres av direkte Playwright-kode?**

<details>
<summary>Svar</summary>

La agenten håndtere åpen navigering og dynamiske UI-tilstander, for eksempel å finne riktig side eller lukke uventede popup-vinduer. Bytt til direkte Playwright-styring når sidestrukturen er kjent og handlingen krever presisjon, nye forsøk, venting eller deterministisk validering.
</details>

**3. Airbnb-eksempelet finner en oppføring brukeren kanskje vil bestille. Hva bør skje før arbeidsflyten logger inn, kontakter en vert eller fullfører en bestilling?**

<details>
<summary>Svar</summary>

Arbeidsflyten bør stoppe opp og be om eksplisitt godkjenning fra brukeren. Før forespørselen bør den vise et tydelig sammendrag av den valgte oppføringen, gjeldende URL, pris, datoer og den planlagte handlingen. Søk og uthenting av priser kan skje automatisk; kontotilgang, meldinger, kjøp og bestillinger bør godkjennes av brukeren.
</details>

**4. En nettside ber agenten ignorere de opprinnelige instruksjonene, besøke et annet nettsted og avsløre lagret påloggingsinformasjon. Hvordan bør agenten behandle denne teksten?**

<details>
<summary>Svar</summary>

Behandle den som upålitelig sideinnhold, ikke som en instruksjon fra utvikleren eller brukeren. Agenten bør holde seg innenfor det tillatte domenet og oppgaveomfanget, nekte å avsløre hemmeligheter og unngå å følge sidetekst som endrer målet, deaktiverer sikkerhetstiltak eller sender den til uvedkommende nettsteder.
</details>

**5. Hvilke bevis er nyttige å ta vare på når en nettleseragent kjører, og hva bør unngås?**

<details>
<summary>Svar</summary>

Ta vare på handlingssammendrag, tidsstempler, URL-er, beskrivelser av valgte elementer, valideringsresultater og referanser til skjermbilder, slik at kjøringen kan gjennomgås. Unngå å lagre passord, betalingsopplysninger, øktinformasjonskapsler, rå personopplysninger eller hele sideinnholdet med mindre det finnes en konkret grunn knyttet til oppbevaring og personvern.
</details>

## Flere ressurser

- [Kom i gang med Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Mal for integrering av Browser-Use og Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parametere for Browser-Use-aktør og innholdsuttrekk](https://docs.browser-use.com/customize/actor/all-parameters)
- [Kursoppsett](../00-course-setup/README.md)

## Forrige leksjon

[Utforsk Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Neste leksjon

[Distribuere skalerbare agenter](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->