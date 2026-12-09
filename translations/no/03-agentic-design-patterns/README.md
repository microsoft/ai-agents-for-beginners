[![Slik designer du gode AI-agenter](../../../translated_images/no/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_
# Designprinsipper for AI-agenter

## Introduksjon

Det finnes mange måter å tenke på når man skal bygge AI-agentsystemer. Ettersom tvetydighet er en egenskap, ikke en feil, ved generativ AI-design, er det noen ganger vanskelig for ingeniører å finne ut hvor de skal begynne. Vi har laget et sett med menneskesentrerte UX-designprinsipper som gjør det mulig for utviklere å bygge kundesentrerte agentsystemer som løser forretningsbehovene deres. Disse designprinsippene er ikke en forskriftsmessig arkitektur, men snarere et utgangspunkt for team som definerer og utvikler agentopplevelser.

Generelt bør agenter:

- Utvide og skalere menneskelige evner (idémyldring, problemløsning, automatisering osv.)
- Fylle kunnskapshull (hjelpe meg med å bli oppdatert innen kunnskapsområder, oversettelse osv.)
- Legge til rette for og støtte samarbeid på de måtene vi som enkeltpersoner foretrekker å jobbe med andre på
- Gjøre oss til bedre utgaver av oss selv (f.eks. livsveileder/oppgavemester, hjelpe oss med å lære emosjonell regulering og oppmerksomt nærvær, bygge motstandskraft osv.)

## Denne leksjonen dekker

- Hva designprinsippene for agenter er
- Hvilke retningslinjer du bør følge når du implementerer disse designprinsippene
- Noen eksempler på bruk av designprinsippene

## Læringsmål

Etter at du har fullført denne leksjonen, kan du:

1. Forklare hva designprinsippene for agenter er
2. Forklare retningslinjene for bruk av designprinsippene for agenter
3. Forstå hvordan du bygger en agent ved hjelp av designprinsippene for agenter

## Designprinsippene for agenter

![Designprinsipper for agenter](../../../translated_images/no/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (rom)

Dette er miljøet agenten opererer i. Disse prinsippene gir føringer for hvordan vi designer agenter for bruk i fysiske og digitale verdener.

- **Koble sammen, ikke slå sammen** – hjelp med å koble mennesker til andre mennesker, hendelser og handlingsrettet kunnskap for å legge til rette for samarbeid og kontakt.
- Agenter bidrar til å koble sammen hendelser, kunnskap og mennesker.
- Agenter bringer mennesker nærmere hverandre. De er ikke utformet for å erstatte eller nedvurdere mennesker.
- **Lett tilgjengelig, men av og til usynlig** – agenten opererer stort sett i bakgrunnen og gir oss bare et lite hint når det er relevant og hensiktsmessig.
  - Agenten er enkel å finne og tilgjengelig for autoriserte brukere på alle enheter og plattformer.
  - Agenten støtter multimodale inndata og utdata (lyd, tale, tekst osv.).
  - Agenten kan sømløst veksle mellom forgrunn og bakgrunn, og mellom proaktiv og reaktiv modus, avhengig av hvordan den oppfatter brukerens behov.
  - Agenten kan operere usynlig, men prosessene i bakgrunnen og samarbeidet med andre agenter er transparente for brukeren og kan styres av brukeren.

### Agent (tid)

Dette handler om hvordan agenten opererer over tid. Disse prinsippene gir føringer for hvordan vi designer agenter som samhandler på tvers av fortid, nåtid og framtid.

- **Fortid**: Reflektere over historikken, som omfatter både tilstand og kontekst.
  - Agenten gir mer relevante resultater basert på analyse av rikere historiske data, ikke bare om hendelsen, personene eller tilstandene.
  - Agenten knytter sammen tidligere hendelser og reflekterer aktivt over minner for å engasjere seg i aktuelle situasjoner.
- **Nåtid**: Gi små hint fremfor bare varsler.
  - Agenten har en helhetlig tilnærming til samhandling med mennesker. Når noe skjer, gjør agenten mer enn å sende et statisk varsel eller bruke en annen statisk formalitet. Agenten kan forenkle arbeidsflyter eller generere signaler dynamisk for å rette brukerens oppmerksomhet mot det rette i riktig øyeblikk.
  - Agenten leverer informasjon basert på konteksten i omgivelsene og sosiale og kulturelle endringer, og tilpasset brukerens hensikt.
  - Samhandlingen med agenten kan være gradvis og utvikle seg eller bli mer kompleks over tid for å gi brukerne økt mestring på lang sikt.
- **Framtid**: Tilpasse og utvikle seg.
  - Agenten tilpasser seg ulike enheter, plattformer og modaliteter.
  - Agenten tilpasser seg brukerens atferd og tilgjengelighetsbehov, og kan tilpasses fritt.
  - Agenten formes av og utvikler seg gjennom kontinuerlig samhandling med brukeren.

### Agent (kjerne)

Dette er de viktigste elementene i kjernen av agentens design.

- **Godta usikkerhet, men skap tillit**.
  - En viss grad av usikkerhet hos agenten er forventet. Usikkerhet er et sentralt element i agentdesign.
  - Tillit og åpenhet er grunnleggende lag i agentdesign.
  - Mennesker har kontroll over når agenten er på eller av, og agentens status er alltid tydelig synlig.

## Retningslinjer for å implementere disse prinsippene

Når du bruker de foregående designprinsippene, følger du disse retningslinjene:

1. **Åpenhet**: Informer brukeren om at AI er involvert, hvordan det fungerer (inkludert tidligere handlinger), og hvordan brukeren kan gi tilbakemelding og endre systemet.
2. **Kontroll**: Gjør det mulig for brukeren å tilpasse systemet, angi preferanser og gjøre det personlig, samt ha kontroll over systemet og egenskapene det har (inkludert muligheten til å glemme).
3. **Konsistens**: Sikt mot konsistente, multimodale opplevelser på tvers av enheter og endepunkter. Bruk kjente UI/UX-elementer der det er mulig (f.eks. et mikrofonikon for taleinteraksjon), og reduser kundens kognitive belastning så mye som mulig (f.eks. ved å sikte mot konsise svar, visuelle hjelpemidler og innhold under «Les mer»).

## Slik designer du en reiseagent ved hjelp av disse prinsippene og retningslinjene

Tenk deg at du designer en reiseagent. Slik kan du tenke på bruken av designprinsippene og retningslinjene:

1. **Åpenhet** – Fortell brukeren at reiseagenten er en AI-drevet agent. Gi noen grunnleggende instruksjoner om hvordan man kommer i gang (f.eks. en «Hei»-melding eller eksempelmeldinger). Dokumenter dette tydelig på produktsiden. Vis listen over meldinger brukeren har sendt tidligere. Gjør det tydelig hvordan brukeren kan gi tilbakemelding (tommel opp og ned, en knapp for å sende tilbakemelding osv.). Forklar tydelig om agenten har begrensninger knyttet til bruk eller temaer.
2. **Kontroll** – Sørg for at det er tydelig hvordan brukeren kan endre agenten etter at den er opprettet, for eksempel ved hjelp av systemmeldingen. Gjør det mulig for brukeren å velge hvor utfyllende agenten skal være, skrivestilen og eventuelle begrensninger for hva agenten ikke skal snakke om. La brukeren vise og slette tilknyttede filer eller data, meldinger og tidligere samtaler.
3. **Konsistens** – Sørg for at ikonene for Del melding, legg til en fil eller et bilde og tagg noen eller noe, er standardiserte og gjenkjennelige. Bruk bindersikonet for å angi opplasting eller deling av filer med agenten, og et bildeikon for å angi opplasting av grafikk.

## Eksempelkode

Bruk samme CLI-pålogging, Foundry-prosjekt og modelldistribusjon som i leksjon 01 og 02. Hvis det oppstår en legitimasjonsfeil, bør du kontrollere [tenant-, abonnements- og prosjekttilgangen](../00-course-setup/README.md#verify-your-setup) før du bytter konto.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Flere spørsmål om designmønstre for AI-agenter?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Flere ressurser

- <a href="https://openai.com" target="_blank">Praksis for styring av agentiske AI-systemer | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Prosjektet HAX Toolkit – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Verktøykasse for ansvarlig AI</a>

## Forrige leksjon

[Utforskning av agentrammeverk](../02-explore-agentic-frameworks/README.md)

## Neste leksjon

[Designmønster for verktøybruk](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->