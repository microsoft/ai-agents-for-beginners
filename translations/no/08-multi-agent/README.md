[![Multiagentdesign](../../../translated_images/no/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_

# Designmønstre for multiagentsystemer

Så snart du begynner å jobbe med et prosjekt som involverer flere agenter, må du vurdere designmønsteret for multiagentsystemer. Det er imidlertid ikke alltid klart når du bør gå over til flere agenter, og hva fordelene er.

## Introduksjon

[Notatblokken for multiagentsystemer](./code_samples/08-python-agent-framework.ipynb) bruker én Foundry-distribusjon for alle agentene. Fullfør [kursoppsettet](../00-course-setup/README.md#verify-your-setup); det er ikke nødvendig med en Bing-tilkobling for denne notatblokken.

I denne leksjonen skal vi svare på følgende spørsmål:

- I hvilke situasjoner egner det seg å bruke flere agenter?
- Hva er fordelene med å bruke flere agenter fremfor én enkelt agent som utfører flere oppgaver?
- Hva er byggesteinene for å implementere designmønsteret for multiagentsystemer?
- Hvordan får vi innsikt i hvordan flere agenter samhandler med hverandre?

## Læringsmål

Etter denne leksjonen skal du kunne:

- Identifisere situasjoner der det egner seg å bruke flere agenter
- Forstå fordelene ved å bruke flere agenter fremfor én enkelt agent.
- Forstå byggesteinene for å implementere designmønsteret for multiagentsystemer.

Hva er det store bildet?

*Multiagentsystemer er et designmønster som lar flere agenter samarbeide for å oppnå et felles mål*.

Dette mønsteret brukes mye på ulike områder, blant annet innen robotikk, autonome systemer og distribuert databehandling.

## Situasjoner der det egner seg å bruke flere agenter

I hvilke situasjoner egner det seg å bruke flere agenter? Svaret er at det finnes mange situasjoner der det er en fordel å bruke flere agenter, særlig i følgende tilfeller:

- **Store arbeidsmengder**: Store arbeidsmengder kan deles opp i mindre oppgaver og fordeles mellom ulike agenter, slik at oppgavene kan behandles parallelt og fullføres raskere. Et eksempel er en omfattende databehandlingsoppgave.
- **Komplekse oppgaver**: Komplekse oppgaver kan, i likhet med store arbeidsmengder, deles opp i mindre deloppgaver og fordeles mellom ulike agenter som hver spesialiserer seg på en bestemt del av oppgaven. Et godt eksempel er autonome kjøretøy, der ulike agenter håndterer navigasjon, hindringsdeteksjon og kommunikasjon med andre kjøretøy.
- **Ulik ekspertise**: Ulike agenter kan ha ulik ekspertise, slik at de kan håndtere forskjellige deler av en oppgave mer effektivt enn én enkelt agent. Et godt eksempel er helsevesenet, der agenter kan håndtere diagnostikk, behandlingsplaner og pasientovervåking.

## Fordeler ved å bruke flere agenter fremfor én enkelt agent

Et system med én enkelt agent kan fungere godt for enkle oppgaver, men for mer komplekse oppgaver kan bruk av flere agenter gi flere fordeler:

- **Spesialisering**: Hver agent kan spesialiseres for en bestemt oppgave. Når én enkelt agent ikke er spesialisert, kan den gjøre alt, men bli forvirret om hva den skal gjøre når den står overfor en kompleks oppgave. Den kan for eksempel ende opp med å utføre en oppgave den ikke er best egnet til.
- **Skalerbarhet**: Det er enklere å skalere systemer ved å legge til flere agenter enn ved å overbelaste én enkelt agent.
- **Feiltoleranse**: Hvis én agent svikter, kan de andre fortsette å fungere, noe som sikrer at systemet er pålitelig.

La oss ta et eksempel: Vi skal bestille en reise for en bruker. Et system med én enkelt agent må håndtere alle deler av bestillingsprosessen, fra å finne flyreiser til å bestille hotell og leiebil. For å klare dette må agenten ha verktøy for å håndtere alle disse oppgavene. Dette kan føre til et komplekst og monolittisk system som er vanskelig å vedlikeholde og skalere. Et multiagentsystem kan derimot ha ulike agenter som spesialiserer seg på å finne flyreiser, bestille hotell og bestille leiebil. Da blir systemet mer modulært, enklere å vedlikeholde og skalerbart.

Sammenlign dette med et reisebyrå drevet som en familiebedrift, kontra et reisebyrå drevet som en franchise. Familiebedriften ville hatt én agent som håndterte alle deler av bestillingsprosessen, mens franchisen ville hatt ulike agenter som håndterte forskjellige deler av bestillingsprosessen.

## Byggesteiner for å implementere designmønsteret for multiagentsystemer

Før du kan implementere designmønsteret for multiagentsystemer, må du forstå byggesteinene mønsteret består av.

La oss gjøre dette mer konkret ved å se på eksempelet med å bestille en reise for en bruker igjen. I dette tilfellet omfatter byggesteinene:

- **Agentkommunikasjon**: Agentene som finner flyreiser, bestiller hotell og bestiller leiebil, må kommunisere og dele informasjon om brukerens preferanser og begrensninger. Du må bestemme hvilke protokoller og metoder som skal brukes til denne kommunikasjonen. Konkret betyr det at agenten som finner flyreiser, må kommunisere med agenten som bestiller hotell, for å sikre at hotellet bestilles for de samme datoene som flyreisen. Det betyr at agentene må dele informasjon om brukerens reisedatoer, og at du må bestemme *hvilke agenter som deler informasjon, og hvordan de deler den*.
- **Koordineringsmekanismer**: Agentene må koordinere handlingene sine for å sikre at brukerens preferanser og begrensninger blir ivaretatt. En brukerpreferanse kan være at brukeren ønsker et hotell nær flyplassen, mens en begrensning kan være at leiebiler bare er tilgjengelige på flyplassen. Dette betyr at agenten som bestiller hotell, må koordinere med agenten som bestiller leiebil, for å sikre at brukerens preferanser og begrensninger blir ivaretatt. Det betyr at du må bestemme *hvordan agentene koordinerer handlingene sine*.
- **Agentarkitektur**: Agentene må ha en intern struktur som gjør dem i stand til å ta beslutninger og lære av samhandlingene sine med brukeren. Det betyr at agenten som finner flyreiser, må ha en intern struktur som gjør den i stand til å avgjøre hvilke flyreiser den skal anbefale brukeren. Du må altså bestemme *hvordan agentene tar beslutninger og lærer av samhandlingene sine med brukeren*. Et eksempel på hvordan en agent lærer og forbedrer seg, er at agenten som finner flyreiser, kan bruke en maskinlæringsmodell til å anbefale flyreiser til brukeren basert på tidligere preferanser.
- **Innsikt i samhandlinger mellom agenter**: Du må ha innsikt i hvordan flere agenter samhandler med hverandre. Det betyr at du trenger verktøy og teknikker for å spore agentaktivitet og samhandlinger. Dette kan for eksempel være verktøy for logging og overvåking, visualiseringsverktøy og ytelsesmålinger.
- **Mønstre for multiagentsystemer**: Det finnes ulike mønstre for implementering av multiagentsystemer, for eksempel sentraliserte, desentraliserte og hybride arkitekturer. Du må velge mønsteret som passer best til bruksområdet ditt.
- **Menneske i sløyfen**: I de fleste tilfeller vil et menneske være med i sløyfen, og du må instruere agentene om når de skal be om menneskelig inngripen. Dette kan for eksempel være når en bruker ber om et bestemt hotell eller en bestemt flyreise som agentene ikke har anbefalt, eller ber om bekreftelse før en flyreise eller et hotell bestilles.

## Innsikt i samhandlinger mellom agenter

Det er viktig å ha innsikt i hvordan flere agenter samhandler med hverandre. Denne innsikten er avgjørende for feilsøking, optimalisering og for å sikre at systemet fungerer effektivt som helhet. For å få slik innsikt trenger du verktøy og teknikker for å spore agentaktivitet og samhandlinger. Dette kan for eksempel være verktøy for logging og overvåking, visualiseringsverktøy og ytelsesmålinger.

Når du for eksempel bestiller en reise for en bruker, kan du ha et instrumentbord som viser statusen til hver agent, brukerens preferanser og begrensninger, og samhandlingene mellom agentene. Instrumentbordet kan vise brukerens reisedatoer, flyreisene som flyagenten anbefaler, hotellene som hotellagenten anbefaler, og leiebilene som leiebilagenten anbefaler. Dette gir deg en tydelig oversikt over hvordan agentene samhandler med hverandre, og om brukerens preferanser og begrensninger blir ivaretatt.

La oss se nærmere på hver av disse delene.

- **Verktøy for logging og overvåking**: Du bør loggføre hver handling en agent utfører. En loggoppføring kan lagre informasjon om hvilken agent som utførte handlingen, hva handlingen var, når den ble utført, og resultatet av handlingen. Denne informasjonen kan deretter brukes til feilsøking, optimalisering og mer.

- **Visualiseringsverktøy**: Visualiseringsverktøy kan hjelpe deg med å se samhandlingene mellom agentene på en mer intuitiv måte. Du kan for eksempel ha en graf som viser informasjonsflyten mellom agentene. Dette kan hjelpe deg med å identifisere flaskehalser, ineffektivitet og andre problemer i systemet.

- **Ytelsesmålinger**: Ytelsesmålinger kan hjelpe deg med å følge med på hvor effektivt multiagentsystemet er. Du kan for eksempel måle tiden det tar å fullføre en oppgave, antall oppgaver som fullføres per tidsenhet, og nøyaktigheten til anbefalingene agentene gir. Denne informasjonen kan hjelpe deg med å finne forbedringsområder og optimalisere systemet.

## Mønstre for multiagentsystemer

La oss se nærmere på noen konkrete mønstre vi kan bruke til å lage apper med flere agenter. Her er noen interessante mønstre det er verdt å vurdere:

### Gruppesamtale

Dette mønsteret er nyttig når du vil lage en gruppesamtaleapp der flere agenter kan kommunisere med hverandre. Typiske bruksområder for dette mønsteret er teamsamarbeid, kundestøtte og sosiale nettverk.

I dette mønsteret representerer hver agent en bruker i gruppesamtalen, og meldinger utveksles mellom agentene ved hjelp av en meldingsprotokoll. Agentene kan sende meldinger til gruppesamtalen, motta meldinger fra gruppesamtalen og svare på meldinger fra andre agenter.

Dette mønsteret kan implementeres med en sentralisert arkitektur, der alle meldinger rutes gjennom en sentral server, eller en desentralisert arkitektur, der meldinger utveksles direkte.

![Gruppesamtale](../../../translated_images/no/multi-agent-group-chat.ec10f4cde556babd.webp)

### Overlevering

Dette mønsteret er nyttig når du vil lage en applikasjon der flere agenter kan overlevere oppgaver til hverandre.

Typiske bruksområder for dette mønsteret er kundestøtte, oppgavebehandling og automatisering av arbeidsflyt.

I dette mønsteret representerer hver agent en oppgave eller et trinn i en arbeidsflyt, og agentene kan overlevere oppgaver til andre agenter basert på forhåndsdefinerte regler.

![Overlevering](../../../translated_images/no/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Samarbeidsfiltrering

Dette mønsteret er nyttig når du vil lage en applikasjon der flere agenter kan samarbeide om å gi anbefalinger til brukere.

Grunnen til at du kan ønske at flere agenter samarbeider, er at hver agent kan ha ulik ekspertise og bidra til anbefalingsprosessen på forskjellige måter.

La oss ta et eksempel der en bruker ønsker en anbefaling om hvilken aksje det er best å kjøpe på aksjemarkedet.

- **Bransjeekspert**:. Én agent kan være ekspert på en bestemt bransje.
- **Teknisk analyse**: En annen agent kan være ekspert på teknisk analyse.
- **Fundamental analyse**: Og enda en agent kan være ekspert på fundamental analyse. Ved å samarbeide kan disse agentene gi brukeren en mer helhetlig anbefaling.

![Anbefaling](../../../translated_images/no/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: Refusjonsprosess

Tenk deg et scenario der en kunde prøver å få refundert et produkt. Det kan være ganske mange agenter involvert i denne prosessen, men la oss dele dem inn i agenter som er spesifikke for denne prosessen, og generelle agenter som kan brukes i andre prosesser.

**Agenter som er spesifikke for refusjonsprosessen**:

Her er noen agenter som kan være involvert i refusjonsprosessen:

- **Kundeagent**: Denne agenten representerer kunden og er ansvarlig for å starte refusjonsprosessen.
- **Selgeragent**: Denne agenten representerer selgeren og er ansvarlig for å behandle refusjonen.
- **Betalingsagent**: Denne agenten representerer betalingsprosessen og er ansvarlig for å refundere kundens betaling.
- **Løsningsagent**: Denne agenten representerer løsningsprosessen og er ansvarlig for å løse eventuelle problemer som oppstår under refusjonsprosessen.
- **Etterlevelsesagent**: Denne agenten representerer etterlevelsesprosessen og er ansvarlig for å sikre at refusjonsprosessen følger regelverk og retningslinjer.

**Generelle agenter**:

Disse agentene kan brukes av andre deler av virksomheten din.

- **Fraktagent**: Denne agenten representerer fraktprosessen og er ansvarlig for å sende produktet tilbake til selgeren. Denne agenten kan brukes både i refusjonsprosessen og til generell frakt av et produkt, for eksempel etter et kjøp.
- **Tilbakemeldingsagent**: Denne agenten representerer prosessen for tilbakemeldinger og er ansvarlig for å samle inn tilbakemeldinger fra kunden. Tilbakemeldinger kan innhentes når som helst, ikke bare under refusjonsprosessen.
- **Eskaleringsagent**: Denne agenten representerer eskaleringsprosessen og er ansvarlig for å eskalere problemer til et høyere nivå av kundestøtte. Du kan bruke denne typen agent i alle prosesser der du må eskalere et problem.
- **Varslingsagent**: Denne agenten representerer varslingsprosessen og er ansvarlig for å sende varsler til kunden på ulike stadier av refusjonsprosessen.
- **Analyseagent**: Denne agenten representerer analyseprosessen og er ansvarlig for å analysere data knyttet til refusjonsprosessen.
- **Revisjonsagent**: Denne agenten representerer revisjonsprosessen og er ansvarlig for å revidere refusjonsprosessen for å sikre at den gjennomføres på riktig måte.
- **Rapporteringsagent**: Denne agenten representerer rapporteringsprosessen og er ansvarlig for å generere rapporter om refusjonsprosessen.
- **Kunnskapsagent**: Denne agenten representerer kunnskapsprosessen og er ansvarlig for å vedlikeholde en kunnskapsbase med informasjon knyttet til refusjonsprosessen. Denne agenten kan ha kunnskap både om refusjoner og andre deler av virksomheten din.
- **Sikkerhetsagent**: Denne agenten representerer sikkerhetsprosessen og er ansvarlig for å ivareta sikkerheten i refusjonsprosessen.
- **Kvalitetsagent**: Denne agenten representerer kvalitetsprosessen og er ansvarlig for å sikre kvaliteten på refusjonsprosessen.

Det er ganske mange agenter på listen ovenfor, både for den spesifikke refusjonsprosessen og generelle agenter som kan brukes i andre deler av virksomheten din. Forhåpentligvis gir dette deg en idé om hvordan du kan velge hvilke agenter du skal bruke i multiagentsystemet ditt.

## Oppgave

Utform et multiagentsystem for en kundestøtteprosess. Identifiser agentene som er involvert i prosessen, rollene og ansvarsområdene deres, og hvordan de samhandler med hverandre. Tenk både på agenter som er spesifikke for kundestøtteprosessen, og generelle agenter som kan brukes i andre deler av virksomheten.

> Tenk deg om før du leser den følgende løsningen; du trenger kanskje flere agenter enn du tror.

> TIPS: Tenk på de ulike stadiene i kundestøtteprosessen, og vurder også hvilke agenter som trengs i ethvert system.

## Løsning

[Løsning](./solution/solution.md)

## Kunnskapstester

### Spørsmål 1

Hvilket scenario egner seg best for et multiagentsystem?

- [ ] A1: En kundestøttebot svarer på vanlige spørsmål ved hjelp av én kunnskapsbase og et lite sett med verktøy.
- [ ] A2: En refusjonsarbeidsflyt krever separate roller for svindel, betaling og samsvar, hver med sine egne verktøy, og resultatene deres må koordineres.
- [ ] A3: Den samme enkle klassifiseringsforespørselen kommer inn tusenvis av ganger i timen.

### Spørsmål 2

Når er én enkelt agent vanligvis det beste valget?

- [ ] A1: Oppgaven kan utføres med ett sett med instruksjoner og verktøy, uten å måtte overlate den til spesialister.
- [ ] A2: Agenten har tilgang til mer enn ett verktøy.
- [ ] A3: Arbeidsflyten krever separate roller med ulike tillatelser og uavhengige revisjonsspor.

[Løsningsquiz](./solution/solution-quiz.md)

## Oppsummering

I denne leksjonen har vi sett på designmønsteret med flere agenter, blant annet scenariene der det er aktuelt å bruke flere agenter, fordelene ved å bruke flere agenter fremfor én enkelt agent, byggeklossene for å implementere designmønsteret med flere agenter, og hvordan man kan få innsyn i samhandlingen mellom agentene.

### Har du flere spørsmål om designmønsteret med flere agenter?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Flere ressurser

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentasjon for Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentiske designmønstre</a>


## Forrige leksjon

[Planleggingsdesign](../07-planning-design/README.md)

## Neste leksjon

[Metakognisjon i AI-agenter](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->