[![Slik utformer du gode AI-agenter](../../../translated_images/no/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_
# Prinsipper for agentisk design

## Introduksjon

Det finnes mange måter å tenke på når man skal bygge agentiske AI-systemer. Siden tvetydighet er en egenskap, ikke en feil, ved generativ AI-design, kan det noen ganger være vanskelig for ingeniører å vite hvor de skal begynne. Vi har laget et sett med menneskesentrerte UX-designprinsipper som gjør det mulig for utviklere å bygge kundesentrerte agentiske systemer som løser virksomhetens behov. Disse designprinsippene er ikke en foreskrivende arkitektur, men heller et utgangspunkt for team som definerer og utvikler agentopplevelser.

Generelt bør agenter:

- utvide og styrke menneskelige evner (idémyldring, problemløsning, automatisering osv.)
- tette kunnskapshull (hjelpe meg med å komme à jour med kunnskapsområder, oversettelse osv.)
- legge til rette for og støtte samarbeid på måtene vi som enkeltpersoner foretrekker å jobbe sammen med andre på
- gjøre oss til bedre utgaver av oss selv (f.eks. livsveileder/oppgavemester som hjelper oss med å lære ferdigheter innen følelsesregulering og oppmerksomt nærvær, bygge motstandskraft osv.)

## Denne leksjonen dekker

- Hva er prinsippene for agentisk design?
- Hvilke retningslinjer bør følges når disse designprinsippene implementeres?
- Hva er noen eksempler på bruk av designprinsippene?

## Læringsmål

Når du har fullført denne leksjonen, skal du kunne:

1. forklare hva prinsippene for agentisk design er
2. forklare retningslinjene for bruk av prinsippene for agentisk design
3. forstå hvordan man bygger en agent ved hjelp av prinsippene for agentisk design

## Prinsippene for agentisk design

![Prinsipper for agentisk design](../../../translated_images/no/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (Rom)

Dette er miljøet agenten opererer i. Disse prinsippene danner grunnlaget for hvordan vi utformer agenter som samhandler i fysiske og digitale verdener.

- **Koble sammen, ikke erstatte** – bidra til å koble mennesker sammen med andre mennesker, arrangementer og handlingsrettet kunnskap for å muliggjøre samarbeid og kontakt.
- Agenter bidrar til å koble sammen arrangementer, kunnskap og mennesker.
- Agenter bringer mennesker nærmere hverandre. De er ikke utformet for å erstatte eller nedvurdere mennesker.
- **Lett tilgjengelig, men av og til usynlig** – agenten opererer i stor grad i bakgrunnen og gir oss bare et lite hint når det er relevant og passende.
  - Agenten er enkel å finne og tilgjengelig for autoriserte brukere på alle enheter og plattformer.
  - Agenten støtter multimodale inndata og utdata (lyd, tale, tekst osv.).
  - Agenten kan sømløst veksle mellom forgrunn og bakgrunn, og mellom proaktiv og reaktiv, avhengig av hvordan den oppfatter brukerens behov.
  - Agenten kan operere usynlig, men brukeren kan se og kontrollere bakgrunnsprosessene og samhandlingen med andre agenter.

### Agent (Tid)

Dette beskriver hvordan agenten opererer over tid. Disse prinsippene danner grunnlaget for hvordan vi utformer agenter som samhandler på tvers av fortid, nåtid og framtid.

- **Fortid**: Reflektere over historikk som omfatter både tilstand og kontekst.
  - Agenten gir mer relevante resultater basert på analyse av rikere historiske data, utover bare hendelsen, personene eller tilstandene.
  - Agenten skaper forbindelser mellom tidligere hendelser og reflekterer aktivt over minner for å engasjere seg i nåværende situasjoner.
- **Nåtid**: Gi hint snarere enn varsler.
  - Agenten har en helhetlig tilnærming til samhandling med mennesker. Når noe skjer, går agenten lenger enn en statisk varsling eller annen statisk formalitet. Agenten kan forenkle arbeidsflyter eller generere signaler dynamisk for å rette brukerens oppmerksomhet mot det rette på riktig tidspunkt.
  - Agenten leverer informasjon basert på konteksten i omgivelsene og sosiale og kulturelle endringer, tilpasset brukerens intensjon.
  - Samhandlingen med agenten kan være gradvis og utvikle seg over tid/og bli mer kompleks for å styrke brukerne på lang sikt.
- **Framtid**: Tilpasse seg og utvikle seg.
  - Agenten tilpasser seg ulike enheter, plattformer og modaliteter.
  - Agenten tilpasser seg brukeratferd og tilgjengelighetsbehov, og kan fritt tilpasses.
  - Agenten formes av og utvikler seg gjennom kontinuerlig brukersamhandling.

### Agent (Kjerne)

Dette er de viktigste elementene i kjernen av agentens design.

- **Aksepter usikkerhet, men skap tillit**.
  - En viss grad av usikkerhet hos agenten er forventet. Usikkerhet er et sentralt element i agentdesign.
  - Tillit og åpenhet er grunnleggende lag i agentdesign.
  - Mennesker bestemmer når agenten er på/og av, og agentens status er alltid tydelig synlig.

## Retningslinjer for implementering av disse prinsippene

Når du bruker de foregående designprinsippene, bør du følge disse retningslinjene:

1. **Åpenhet**: Informer brukeren om at AI er involvert, hvordan den fungerer (inkludert tidligere handlinger)og hvordan man gir tilbakemelding og endrer systemet.
2. **Kontroll**: La brukeren tilpasse systemet, angi preferanser og personalisere det, og gi brukeren kontroll over systemet og dets egenskaper (inkludert muligheten til å glemme).
3. **Konsistens**: Sikt mot konsistente multimodale opplevelser på tvers av enheter og endepunkter. Bruk kjente UI-/og UX-elementer der det er mulig (f.eks. et mikrofonikon for taleinteraksjon) og reduser kundens kognitive belastning så mye som mulig (f.eks. ved å tilstrebe korte svar, visuelle hjelpemidler og innhold under «Les mer»).

## Slik utformer du en reiseagent ved hjelp av disse prinsippene og retningslinjene

Tenk deg at du utformer en reiseagent. Slik kan du vurdere å bruke designprinsippene og retningslinjene:

1. **Åpenhet** – Fortell brukeren at reiseagenten er en AI-drevet agent. Gi noen grunnleggende instruksjoner om hvordan man kommer i gang (f.eks. en «Hei»-melding og eksempelspørsmål). Beskriv dette tydelig på produktsiden. Vis listen over spørsmål brukeren har stilt tidligere. Gjør det tydelig hvordan man gir tilbakemelding (tommel opp og ned, en knapp for å sende tilbakemelding osv.). Forklar tydelig om agenten har begrensninger for bruk eller temaer.
2. **Kontroll** – Sørg for at det er tydelig hvordan brukeren kan endre agenten etter at den er opprettet, for eksempel med systemprompten. La brukeren velge hvor utfyllende agenten skal være, skrivestil og eventuelle forbehold om hva agenten ikke skal snakke om. La brukeren se og slette tilknyttede filer eller data, spørsmål og tidligere samtaler.
3. **Konsistens** – Sørg for at ikonene for å dele en prompt, legge til en fil eller et bilde og tagge noen eller noe er standardiserte og gjenkjennelige. Bruk bindersikonet for å angi filopplasting/og deling med agenten, og et bildeikon for å angi opplasting av grafikk.

## Eksempelkode

Bruk samme CLI-pålogging, Foundry-prosjekt og modelldistribuering som i leksjon 01 og 02. Hvis det oppstår en legitimasjonsfeil, kontroller [tenant, abonnement og prosjekttilgang](../00-course-setup/README.md#verify-your-setup) før du bytter konto.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Har du flere spørsmål om designmønstre for agentisk AI?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på spørretimer og få svar på spørsmål om AI-agentene dine.

## Flere ressurser

- <a href="https://openai.com" target="_blank">Praksis for styring av agentiske AI-systemer | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">HAX Toolkit Project – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Verktøykasse for ansvarlig AI</a>

## Forrige leksjon

[Utforsk agentiske rammeverk](../02-explore-agentic-frameworks/README.md)

## Neste leksjon

[Designmønster for verktøybruk](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->