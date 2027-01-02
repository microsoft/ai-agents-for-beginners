[![Design med flere agenter](../../../translated_images/no/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klikk på bildet ovenfor for å se videoen til denne leksjonen)_

# Designmønstre med flere agenter

Så snart du begynner å arbeide med et prosjekt som involverer flere agenter, må du vurdere designmønsteret med flere agenter. Det er imidlertid ikke alltid umiddelbart klart når du bør gå over til flere agenter, eller hvilke fordeler det gir.

## Introduksjon

Den [notatboken om flere agenter](./code_samples/08-python-agent-framework.ipynb) bruker én Foundry-distribusjon for alle agentene. Fullfør [kursoppsettet](../00-course-setup/README.md#verify-your-setup); denne notatboken krever ingen Bing-tilkobling.

I denne leksjonen skal vi svare på følgende spørsmål:

- I hvilke scenarioer er flere agenter nyttige?
- Hvilke fordeler har det å bruke flere agenter fremfor én enkelt agent som utfører flere oppgaver?
- Hva er byggesteinene for å implementere designmønsteret med flere agenter?
- Hvordan får vi innsyn i hvordan de ulike agentene samhandler med hverandre?

## Læringsmål

Etter denne leksjonen skal du kunne:

- Identifisere scenarioer der flere agenter er nyttige
- Forstå fordelene ved å bruke flere agenter fremfor én enkelt agent.
- Forstå byggesteinene for å implementere designmønsteret med flere agenter.

Hva er det overordnede bildet?

*Flere agenter er et designmønster som lar flere agenter samarbeide for å nå et felles mål*.

Dette mønsteret brukes mye på ulike områder, blant annet innen robotikk, autonome systemer og distribuert databehandling.

## Scenarioer der flere agenter er nyttige

Hvilke scenarioer egner seg for bruk av flere agenter? Det finnes mange scenarioer der det er fordelaktig å bruke flere agenter, særlig i følgende tilfeller:

- **Store arbeidsmengder**: Store arbeidsmengder kan deles opp i mindre oppgaver og tildeles ulike agenter, slik at de kan behandles parallelt og fullføres raskere. Et eksempel er en omfattende databehandlingsoppgave.
- **Komplekse oppgaver**: Komplekse oppgaver kan, på samme måte som store arbeidsmengder, deles opp i mindre deloppgaver og tildeles ulike agenter, der hver agent spesialiserer seg på et bestemt aspekt av oppgaven. Et godt eksempel er autonome kjøretøy, der ulike agenter håndterer navigasjon, hinderdeteksjon og kommunikasjon med andre kjøretøy.
- **Ulik ekspertise**: Ulike agenter kan ha forskjellig ekspertise og dermed håndtere ulike aspekter av en oppgave mer effektivt enn én enkelt agent. Et godt eksempel er helsevesenet, der agenter kan håndtere diagnostikk, behandlingsplaner og pasientoppfølging.

## Fordeler ved å bruke flere agenter fremfor én enkelt agent

Et system med én agent kan fungere godt for enkle oppgaver, men for mer komplekse oppgaver kan bruk av flere agenter gi flere fordeler:

- **Spesialisering**: Hver agent kan spesialiseres på en bestemt oppgave. Hvis én enkelt agent ikke er spesialisert, får du en agent som kan gjøre alt, men som kan bli usikker på hva den skal gjøre når den står overfor en kompleks oppgave. Den kan for eksempel ende opp med å utføre en oppgave den ikke er best egnet til.
- **Skalerbarhet**: Det er enklere å skalere systemer ved å legge til flere agenter enn ved å overbelaste én enkelt agent.
- **Feiltoleranse**: Hvis én agent svikter, kan de andre fortsette å fungere, slik at systemet forblir pålitelig.

La oss ta et eksempel: Vi skal bestille en reise for en bruker. Et system med én agent må håndtere alle deler av bestillingsprosessen, fra å finne flyreiser til å bestille hoteller og leiebiler. For å få til dette med én enkelt agent må agenten ha verktøy for å håndtere alle disse oppgavene. Dette kan føre til et komplekst og monolittisk system som er vanskelig å vedlikeholde og skalere. Et system med flere agenter kan derimot ha ulike agenter som spesialiserer seg på å finne flyreiser, bestille hoteller og leiebiler. Dette gjør systemet mer modulært, enklere å vedlikeholde og mer skalerbart.

Sammenlign dette med et reisebyrå som drives som en familiebedrift, kontra et reisebyrå som drives som en franchise. Familiebedriften ville ha én enkelt agent som håndterte alle deler av bestillingsprosessen, mens franchisen ville ha ulike agenter som håndterte ulike deler av bestillingsprosessen.

## Byggesteiner for implementering av designmønsteret med flere agenter

Før du kan implementere designmønsteret med flere agenter, må du forstå byggesteinene mønsteret består av.

La oss gjøre dette mer konkret ved å se på eksemplet med å bestille en reise for en bruker igjen. I dette tilfellet omfatter byggesteinene følgende:

- **Kommunikasjon mellom agenter**: Agentene som finner flyreiser og bestiller hoteller og leiebiler, må kommunisere og dele informasjon om brukerens preferanser og begrensninger. Du må bestemme hvilke protokoller og metoder som skal brukes til denne kommunikasjonen. Konkret betyr dette at agenten som finner flyreiser, må kommunisere med agenten som bestiller hoteller, for å sikre at hotellet bestilles for de samme datoene som flyreisen. Det betyr at agentene må dele informasjon om brukerens reisedatoer, og at du derfor må bestemme *hvilke agenter som deler informasjon, og hvordan de deler den*.
- **Koordineringsmekanismer**: Agentene må koordinere handlingene sine for å sikre at brukerens preferanser og begrensninger blir ivaretatt. En brukerpreferanse kan være at brukeren ønsker et hotell nær flyplassen, mens en begrensning kan være at leiebiler bare er tilgjengelige på flyplassen. Det betyr at agenten som bestiller hoteller, må koordinere med agenten som bestiller leiebiler, slik at brukerens preferanser og begrensninger blir ivaretatt. Derfor må du bestemme *hvordan agentene koordinerer handlingene sine*.
- **Agentarkitektur**: Agentene må ha en intern struktur som gjør dem i stand til å ta beslutninger og lære av samhandlingen med brukeren. Det betyr at agenten som finner flyreiser, må ha en intern struktur for å avgjøre hvilke flyreiser den skal anbefale til brukeren. Derfor må du bestemme *hvordan agentene tar beslutninger og lærer av samhandlingen med brukeren*. Et eksempel på hvordan en agent lærer og forbedrer seg, er at agenten som finner flyreiser, kan bruke en maskinlæringsmodell til å anbefale flyreiser basert på brukerens tidligere preferanser.
- **Innsyn i samhandling mellom flere agenter**: Du må ha innsyn i hvordan de ulike agentene samhandler med hverandre. Det betyr at du trenger verktøy og teknikker for å spore agentenes aktiviteter og samhandling. Dette kan gjøres ved hjelp av verktøy for logging og overvåking, visualiseringsverktøy og ytelsesmålinger.
- **Mønstre for flere agenter**: Det finnes ulike mønstre for å implementere systemer med flere agenter, for eksempel sentraliserte, desentraliserte og hybride arkitekturer. Du må velge mønsteret som passer best for ditt bruksområde.
- **Menneske i løkken**: I de fleste tilfeller vil et menneske være med i løkken, og du må instruere agentene om når de skal be om menneskelig inngripen. Dette kan for eksempel være når en bruker ber om et bestemt hotell eller en bestemt flyreise som agentene ikke har anbefalt, eller ber om bekreftelse før en flyreise eller et hotell bestilles.

## Innsyn i samhandling mellom flere agenter

Det er viktig å ha innsyn i hvordan de ulike agentene samhandler med hverandre. Dette innsynet er avgjørende for feilsøking, optimalisering og for å sikre at systemet fungerer effektivt som helhet. For å få dette til trenger du verktøy og teknikker for å spore agentenes aktiviteter og samhandling. Dette kan gjøres ved hjelp av verktøy for logging og overvåking, visualiseringsverktøy og ytelsesmålinger.

Når en bruker for eksempel bestiller en reise, kan du ha et dashbord som viser statusen til hver agent, brukerens preferanser og begrensninger samt samhandlingen mellom agentene. Dashbordet kan vise brukerens reisedatoer, flyreisene flyagenten anbefaler, hotellene hotellagenten anbefaler og leiebilene leiebilagenten anbefaler. Dette gir deg en tydelig oversikt over hvordan agentene samhandler med hverandre, og om brukerens preferanser og begrensninger blir ivaretatt.

La oss se nærmere på hvert av disse aspektene.

- **Verktøy for logging og overvåking**: Du bør logge hver handling en agent utfører. En loggoppføring kan lagre informasjon om hvilken agent som utførte handlingen, hva handlingen var, når den ble utført, og hva resultatet ble. Denne informasjonen kan deretter brukes til feilsøking, optimalisering og mer.

- **Visualiseringsverktøy**: Visualiseringsverktøy kan hjelpe deg med å se samhandlingen mellom agentene på en mer intuitiv måte. Du kan for eksempel ha en graf som viser informasjonsflyten mellom agentene. Dette kan hjelpe deg med å identifisere flaskehalser, ineffektivitet og andre problemer i systemet.

- **Ytelsesmålinger**: Ytelsesmålinger kan hjelpe deg med å følge med på hvor effektivt systemet med flere agenter fungerer. Du kan for eksempel måle tiden det tar å fullføre en oppgave, antall oppgaver som fullføres per tidsenhet, og nøyaktigheten til anbefalingene agentene gir. Denne informasjonen kan hjelpe deg med å identifisere forbedringsområder og optimalisere systemet.

## Mønstre for flere agenter

La oss se nærmere på noen konkrete mønstre vi kan bruke til å lage apper med flere agenter. Her er noen interessante mønstre det er verdt å vurdere:

### Gruppesamtale

Dette mønsteret er nyttig når du vil lage en gruppechat der flere agenter kan kommunisere med hverandre. Typiske bruksområder for dette mønsteret er teamsamarbeid, kundestøtte og sosiale nettverk.

I dette mønsteret representerer hver agent en bruker i gruppechatten, og meldinger utveksles mellom agentene ved hjelp av en meldingsprotokoll. Agentene kan sende meldinger til gruppechatten, motta meldinger fra den og svare på meldinger fra andre agenter.

Dette mønsteret kan implementeres med en sentralisert arkitektur der alle meldinger sendes via en sentral server, eller en desentralisert arkitektur der meldingene utveksles direkte.

![Gruppesamtale](../../../translated_images/no/multi-agent-group-chat.ec10f4cde556babd.webp)

### Overlevering

Dette mønsteret er nyttig når du vil lage en app der flere agenter kan overlate oppgaver til hverandre.

Typiske bruksområder for dette mønsteret er kundestøtte, oppgavehåndtering og automatisering av arbeidsflyter.

I dette mønsteret representerer hver agent en oppgave eller et trinn i en arbeidsflyt, og agentene kan overlate oppgaver til andre agenter basert på forhåndsdefinerte regler.

![Overlevering](../../../translated_images/no/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Samarbeidsbasert filtrering

Dette mønsteret er nyttig når du vil lage en app der flere agenter kan samarbeide om å gi anbefalinger til brukere.

Grunnen til at du kanskje vil la flere agenter samarbeide, er at hver agent kan ha ulik ekspertise og bidra til anbefalingsprosessen på forskjellige måter.

La oss ta et eksempel der en bruker ønsker en anbefaling om hvilken aksje som er best å kjøpe på aksjemarkedet.

- **Bransjeekspert**:. Én agent kan være ekspert på en bestemt bransje.
- **Teknisk analyse**: En annen agent kan være ekspert på teknisk analyse.
- **Fundamental analyse**: og en annen agent kan være ekspert på fundamental analyse. Ved å samarbeide kan disse agentene gi brukeren en mer helhetlig anbefaling.

![Anbefaling](../../../translated_images/no/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: Refusjonsprosess

Tenk deg et scenario der en kunde prøver å få refundert et produkt. Flere agenter kan være involvert i prosessen, men la oss dele dem inn i agenter som er spesifikke for denne prosessen, og generelle agenter som kan brukes i andre prosesser.

**Agenter som er spesifikke for refusjonsprosessen**:

Her er noen agenter som kan være involvert i refusjonsprosessen:

- **Kundeagent**: Denne agenten representerer kunden og har ansvar for å starte refusjonsprosessen.
- **Selgeragent**: Denne agenten representerer selgeren og har ansvar for å behandle refusjonen.
- **Betalingsagent**: Denne agenten representerer betalingsprosessen og har ansvar for å refundere kundens betaling.
- **Løsningsagent**: Denne agenten representerer løsningsprosessen og har ansvar for å løse eventuelle problemer som oppstår under refusjonsprosessen.
- **Etterlevelsesagent**: Denne agenten representerer etterlevelsesprosessen og har ansvar for å sikre at refusjonsprosessen følger gjeldende regelverk og retningslinjer.

**Generelle agenter**:

Disse agentene kan brukes av andre deler av virksomheten din.

- **Fraktagent**: Denne agenten representerer fraktprosessen og har ansvar for å sende produktet tilbake til selgeren. Den kan brukes både i refusjonsprosessen og til generell frakt av et produkt, for eksempel etter et kjøp.
- **Tilbakemeldingsagent**: Denne agenten representerer tilbakemeldingsprosessen og har ansvar for å samle inn tilbakemeldinger fra kunden. Tilbakemeldinger kan samles inn når som helst, ikke bare under refusjonsprosessen.
- **Eskaleringsagent**: Denne agenten representerer eskaleringsprosessen og har ansvar for å eskalere problemer til et høyere nivå av kundestøtte. Du kan bruke denne typen agent i alle prosesser der et problem må eskaleres.
- **Varslingsagent**: Denne agenten representerer varslingsprosessen og har ansvar for å sende varsler til kunden på ulike stadier av refusjonsprosessen.
- **Analyseagent**: Denne agenten representerer analyseprosessen og har ansvar for å analysere data knyttet til refusjonsprosessen.
- **Revisjonsagent**: Denne agenten representerer revisjonsprosessen og har ansvar for å kontrollere refusjonsprosessen for å sikre at den gjennomføres riktig.
- **Rapporteringsagent**: Denne agenten representerer rapporteringsprosessen og har ansvar for å utarbeide rapporter om refusjonsprosessen.
- **Kunnskapsagent**: Denne agenten representerer kunnskapsprosessen og har ansvar for å vedlikeholde en kunnskapsbase med informasjon om refusjonsprosessen. Agenten kan ha kunnskap både om refusjoner og om andre deler av virksomheten din.
- **Sikkerhetsagent**: Denne agenten representerer sikkerhetsprosessen og har ansvar for å ivareta sikkerheten i refusjonsprosessen.
- **Kvalitetsagent**: Denne agenten representerer kvalitetsprosessen og har ansvar for å sikre kvaliteten på refusjonsprosessen.

Det er ganske mange agenter nevnt ovenfor, både for den spesifikke refusjonsprosessen og generelle agenter som kan brukes i andre deler av virksomheten din. Forhåpentligvis gir dette deg en idé om hvordan du kan avgjøre hvilke agenter du skal bruke i systemet ditt med flere agenter.

## Oppgave

Utform et multiagentsystem for en kundestøtteprosess. Identifiser agentene som inngår i prosessen, rollene og ansvarsområdene deres, og hvordan de samhandler med hverandre. Vurder både agenter som er spesifikke for kundestøtteprosessen, og generelle agenter som kan brukes i andre deler av virksomheten.

> Tenk deg om før du leser den følgende løsningen. Det kan hende du trenger flere agenter enn du tror.

> TIPS: Tenk på de ulike stadiene i kundestøtteprosessen, og vurder også hvilke agenter som trengs i et hvilket som helst system.

## Løsning

[Løsning](./solution/solution.md)

## Kunnskapstester

### Spørsmål 1

Hvilket scenario passer best for et multiagentsystem?

- [ ] A1: En støttebot svarer på vanlige spørsmål ved hjelp av én kunnskapsbase og et lite utvalg verktøy.
- [ ] A2: En refusjonsarbeidsflyt krever separate roller for svindel, betaling og samsvar, hver med sine egne verktøy, og resultatene må samordnes.
- [ ] A3: Den samme enkle klassifiseringsforespørselen kommer inn tusenvis av ganger i timen.

### Spørsmål 2

Når er én enkelt agent vanligvis det beste valget?

- [ ] A1: Oppgaven kan håndteres med ett sett instruksjoner og verktøy, uten overleveringer til spesialister.
- [ ] A2: Agenten har tilgang til mer enn ett verktøy.
- [ ] A3: Arbeidsflyten krever separate roller med ulike tillatelser og uavhengige revisjonsspor.

[Løsning på quizen](./solution/solution-quiz.md)

## Sammendrag

I denne leksjonen har vi sett på designmønsteret med flere agenter, blant annet i hvilke situasjoner flere agenter er nyttige, fordelene ved å bruke flere agenter i stedet for én enkelt agent, byggeklossene for å implementere designmønsteret med flere agenter, og hvordan du får innsyn i samspillet mellom agentene.

### Flere spørsmål om designmønsteret med flere agenter?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på spørretimer og få svar på spørsmålene dine om AI-agenter.

## Flere ressurser

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentasjon for Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Designmønstre for agentbaserte systemer</a>


## Forrige leksjon

[Planleggingsdesign](../07-planning-design/README.md)

## Neste leksjon

[Metakognisjon hos AI-agenter](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->