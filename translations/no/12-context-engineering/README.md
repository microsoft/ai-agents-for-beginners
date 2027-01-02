# Konteksteknikk for AI-agenter

[![Konteksteknikk](../../../translated_images/no/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Klikk på bildet ovenfor for å se videoen til denne leksjonen)_

Det er viktig å forstå hvor kompleks applikasjonen du bygger en AI-agent for, er, for å lage en pålitelig agent. Vi må bygge AI-agenter som håndterer informasjon effektivt, slik at de kan dekke komplekse behov som går utover prompt engineering.

I denne leksjonen ser vi på hva konteksteknikk er, og hvilken rolle det spiller i byggingen av AI-agenter.

## Introduksjon

Denne leksjonen tar for seg:

• **Hva konteksteknikk er** og hvorfor det er forskjellig fra prompt engineering.

• **Strategier for effektiv konteksteknikk**, blant annet hvordan du skriver, velger, komprimerer og isolerer informasjon.

• **Vanlige kontekstfeil** som kan føre AI-agenten din på avveie, og hvordan du løser dem.

## Læringsmål

Når du har fullført denne leksjonen, vil du forstå hvordan du kan:

• **Definere konteksteknikk** og skille den fra prompt engineering.

• **Identifisere de viktigste kontekstkomponentene** i applikasjoner med store språkmodeller (LLM) .

• **Bruke strategier for å skrive, velge, komprimere og isolere kontekst** for å forbedre agentens ytelse.

• **Gjenkjenne vanlige kontekstfeil** som forgiftning, distraksjon, forvirring og konflikt, og ta i bruk tiltak for å redusere dem.

## Hva er konteksteknikk?

For AI-agenter er konteksten det som styrer planleggingen av hvilke handlinger agenten skal utføre. Konteksteknikk er praksisen med å sørge for at AI-agenten har riktig informasjon for å fullføre neste trinn i oppgaven. Kontekstvinduet har begrenset størrelse, så som agentutviklere må vi bygge systemer og prosesser for å håndtere hvordan informasjon legges til, fjernes og komprimeres i kontekstvinduet.

### Prompt engineering kontra konteksteknikk

Prompt engineering fokuserer på ett sett med statiske instruksjoner som effektivt veileder AI-agenter med et sett regler. Konteksteknikk handler om å håndtere et dynamisk sett med informasjon, inkludert den første prompten, for å sikre at AI-agenten har det den trenger over tid. Hovedideen med konteksteknikk er å gjøre denne prosessen repeterbar og pålitelig.

### Typer kontekst

[![Typer kontekst](../../../translated_images/no/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Det er viktig å huske at kontekst ikke bare er én ting. Informasjonen AI-agenten trenger, kan komme fra en rekke ulike kilder, og det er opp til oss å sørge for at agenten har tilgang til disse kildene:

Typene kontekst en AI-agent kan trenge å håndtere, omfatter:

• **Instruksjoner:** Dette er som agentens «regler» – prompter, systemmeldinger, few-shot-eksempler (som viser AI-en hvordan den skal gjøre noe), og beskrivelser av verktøy den kan bruke. Her møtes fokuset i prompt engineering og konteksteknikk.

• **Kunnskap:** Dette omfatter fakta, informasjon hentet fra databaser eller langtidsminner agenten har samlet opp. Dette inkluderer integrering av et Retrieval Augmented Generation-system (RAG) hvis agenten trenger tilgang til ulike kunnskapslagre og databaser.

• **Verktøy:** Dette er definisjoner av eksterne funksjoner, API-er og MCP-servere som agenten kan kalle, sammen med tilbakemeldingene (resultatene) den får fra å bruke dem.

• **Samtalehistorikk:** Den pågående dialogen med en bruker. Etter hvert blir disse samtalene lengre og mer komplekse, noe som betyr at de tar opp plass i kontekstvinduet.

• **Brukerpreferanser:** Informasjon agenten har lært om hva en bruker liker eller misliker over tid. Denne informasjonen kan lagres og hentes fram når viktige beslutninger skal tas, for å hjelpe brukeren.

## Strategier for effektiv konteksteknikk

### Planleggingsstrategier

[![Beste praksis for konteksteknikk](../../../translated_images/no/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

God konteksteknikk begynner med god planlegging. Her er en framgangsmåte som hjelper deg med å begynne å tenke på hvordan du kan bruke konseptet konteksteknikk:

1. **Definer tydelige resultater** – Resultatene av oppgavene AI-agentene skal få, bør defineres tydelig. Svar på spørsmålet: «Hvordan vil verden se ut når AI-agenten er ferdig med oppgaven?» Med andre ord: Hvilken endring, informasjon eller respons bør brukeren sitte igjen med etter å ha samhandlet med AI-agenten?
2. **Kartlegg konteksten** – Når du har definert resultatene AI-agenten skal oppnå, må du svare på spørsmålet: «Hvilken informasjon trenger AI-agenten for å fullføre denne oppgaven?» Da kan du begynne å kartlegge hvor denne informasjonen finnes.
3. **Opprett kontekstpipeliner** – Nå som du vet hvor informasjonen finnes, må du svare på spørsmålet: «Hvordan skal agenten få tak i denne informasjonen?» Det finnes flere måter å gjøre dette på, blant annet RAG, bruk av MCP-servere og andre verktøy.

### Praktiske strategier

Planlegging er viktig, men når informasjonen først begynner å strømme inn i agentens kontekstvindu, trenger vi praktiske strategier for å håndtere den:

#### Håndtering av kontekst

Noe informasjon legges automatisk til i kontekstvinduet, men konteksteknikk handler om å ta en mer aktiv rolle i håndteringen av denne informasjonen. Det kan gjøres med noen få strategier:

 1. **Agentens kladdeblokk**
 Dette gjør det mulig for en AI-agent å notere relevant informasjon om oppgavene og brukerinteraksjonene i den gjeldende økten. Notatene bør ligge utenfor kontekstvinduet, i en fil eller et kjøretidsobjekt som agenten kan hente fram senere i økten ved behov.

 2. **Minner**
 Kladdeblokker er nyttige for å håndtere informasjon utenfor kontekstvinduet i én enkelt økt. Minner gjør det mulig for agenter å lagre og hente fram relevant informasjon på tvers av flere økter. Dette kan omfatte sammendrag, brukerpreferanser og tilbakemeldinger som kan brukes til forbedringer i framtiden.

 3. **Komprimering av kontekst**
  Når kontekstvinduet vokser og nærmer seg grensen, kan teknikker som oppsummering og trimming brukes. Det innebærer enten å beholde bare den mest relevante informasjonen eller å fjerne eldre meldinger.
  
 4. **Multiagentsystemer**
  Utvikling av et multiagentsystem er en form for konteksteknikk, fordi hver agent har sitt eget kontekstvindu. Hvordan konteksten deles og sendes videre til ulike agenter, er også noe som må planlegges når slike systemer bygges.
  
 5. **Sandkassemiljøer**
  Hvis en agent må kjøre kode eller behandle store mengder informasjon i et dokument, kan det kreve mange tokener å behandle resultatene. I stedet for å lagre alt dette i kontekstvinduet kan agenten bruke et sandkassemiljø som kjører koden, slik at den bare trenger å lese resultatene og annen relevant informasjon.
  
 6. **Tilstandsobjekter ved kjøretid**
   Dette gjøres ved å opprette informasjonsbeholdere for situasjoner der agenten trenger tilgang til bestemt informasjon. Ved en kompleks oppgave gjør dette det mulig for agenten å lagre resultatene fra hvert deloppgavetrinn etter hvert som det utføres, slik at konteksten forblir knyttet bare til den aktuelle deloppgaven.

#### Inspisering av kontekst

Når du har brukt en av disse strategiene, er det verdt å sjekke hva det neste modellkallet faktisk mottok. Et nyttig feilsøkingsspørsmål er:

> Lastet agenten inn for mye kontekst, feil kontekst eller gikk den glipp av kontekst den trengte?

Du trenger ikke å logge råprompter, verktøyutdata eller minneinnhold for å svare på det spørsmålet. I produksjon bør du heller bruke små kontekstinspeksjonsoppføringer som registrerer antall, ID-er, hasher og policyetiketter:

- **Utvalg:** Spor hvor mange kandidatbiter, verktøy eller minner som ble vurdert, hvor mange som ble valgt, og hvilken regel eller poengsum som førte til at de andre ble filtrert bort.
- **Komprimering:** Registrer kildeområdet eller sporings-ID-en, sammendrags-ID-en, et anslått tokenantall før og etter komprimering, og om råinnholdet ble utelatt fra neste kall.
- **Isolering:** Noter hvilken deloppgave som ble kjørt i en separat agent, økt eller sandkasse, hvilket avgrenset sammendrag som ble returnert, og om store verktøyutdata forble utenfor konteksten til overordnet agent.
- **Minne og RAG:** Lagre ID-er for hentede dokumenter og minner, poengsummer, valgte ID-er og status for avidentifisering i stedet for hele den hentede teksten.
- **Sikkerhet og personvern:** Foretrekk hasher, ID-er, tokenintervaller og policyetiketter framfor sensitiv prompttekst, verktøyargumenter, verktøyresultater eller innholdet i brukerminner.

Målet er ikke å beholde mer kontekst. Målet er å ha nok dokumentasjon til at en utvikler kan se hvilken kontekststrategi som ble brukt, og om den endret neste modellkall slik det var ønsket.

### Eksempel på konteksteknikk

La oss si at vi vil at en AI-agent skal **"Bestille en reise til Paris for meg."**

• En enkel agent som bare bruker prompt engineering, svarer kanskje bare: **"Ok, når vil du reise til Paris?**". Den behandlet bare det direkte spørsmålet ditt på tidspunktet da brukeren stilte det.

• En agent som bruker konteksteknikkstrategiene vi har gått gjennom, ville gjort mye mer. Før den i det hele tatt svarer, kan systemet for eksempel:

  ◦ **Sjekke kalenderen din** for å finne ledige datoer (hente sanntidsdata).

 ◦ **Huske tidligere reisepreferanser** (fra langtidsminnet) som foretrukket flyselskap, budsjett eller om du foretrekker direktefly.

 ◦ **Finne tilgjengelige verktøy** for bestilling av fly og hotell.

- Et eksempel på et svar kan da være: «Hei [Your Name]! Jeg ser at du har fri den første uken i oktober. Skal jeg se etter direktefly til Paris [Preferred Airline] innenfor det vanlige budsjettet ditt på [Budget]?» Dette rikere, kontekstbevisste svaret viser hvor kraftig konteksteknikk kan være.

## Vanlige kontekstfeil

### Kontekstforgiftning

**Hva det er:** Når en hallusinasjon (feilinformasjon generert av LLM-en) eller en feil kommer inn i konteksten og det stadig vises til den, slik at agenten forfølger umulige mål eller utvikler meningsløse strategier.

**Hva du kan gjøre:** Implementer **kontekstvalidering** og **karantene**. Valider informasjon før den legges til i langtidsminnet. Hvis mulig forgiftning oppdages, start nye konteksttråder for å hindre at feilinformasjonen sprer seg.

**Eksempel fra bestilling av reise:** Agenten hallusinerer fram en **direkteflyvning fra en liten lokal flyplass til en fjern internasjonal by** som ikke faktisk tilbyr internasjonale flyvninger. Denne ikke-eksisterende flyvningen lagres i konteksten. Senere, når du ber agenten om å bestille, fortsetter den å prøve å finne billetter på denne umulige ruten, noe som fører til gjentatte feil.

**Løsning:** Implementer et trinn som **validerer at flyvningen finnes, og kontrollerer rutene med et sanntids-API** _før_ flyopplysningen legges til i agentens arbeidskontekst. Hvis valideringen mislykkes, settes den feilaktige informasjonen i «karantene» og brukes ikke videre.

### Kontekstdistraksjon

**Hva det er:** Når konteksten blir så stor at modellen fokuserer for mye på den oppsamlede historikken i stedet for å bruke det den lærte under treningen, noe som fører til gjentakende eller lite nyttige handlinger. Modeller kan begynne å gjøre feil selv før kontekstvinduet er fullt.

**Hva du kan gjøre:** Bruk **kontekstoppsummering**. Komprimer den oppsamlede informasjonen jevnlig til kortere sammendrag. Behold viktige detaljer, og fjern overflødig historikk. Dette bidrar til å «tilbakestille» fokuset.

**Eksempel fra bestilling av reise:** Dere har lenge snakket om ulike drømmereisemål, blant annet en detaljert gjenfortelling av ryggsekkturen din for to år siden. Når du endelig ber agenten om å **"finne en billig flyreise for meg** **neste måned****,"** blir agenten hengende fast i de gamle, irrelevante detaljene og fortsetter å spørre om turutstyret eller tidligere reiseruter, mens den overser den aktuelle forespørselen din.

**Løsning:** Etter et visst antall samtalerunder, eller når konteksten blir for stor, bør agenten **oppsummere de nyeste og mest relevante delene av samtalen** – med fokus på reisedatoene og reisemålet du har oppgitt – og bruke dette komprimerte sammendraget i neste LLM-kall, samtidig som mindre relevant, eldre samtalehistorikk forkastes.

### Kontekstforvirring

**Hva det er:** Når unødvendig kontekst, ofte i form av for mange tilgjengelige verktøy, får modellen til å generere dårlige svar eller kalle irrelevante verktøy. Mindre modeller er spesielt utsatt for dette.

**Hva du kan gjøre:** Implementer **håndtering av verktøyutvalg** med RAG-teknikker. Lagre verktøybeskrivelser i en vektordatabase, og velg ut _bare_ de mest relevante verktøyene for hver enkelt oppgave. Forskning viser at antallet verktøy bør begrenses til færre enn 30.

**Eksempel fra bestilling av reise:** Agenten din har tilgang til dusinvis av verktøy: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, osv. Du spør: **"Hva er den beste måten å komme seg rundt i Paris på?"** På grunn av det store antallet verktøy blir agenten forvirret og prøver å kalle `book_flight` _innenfor_ Paris, eller `rent_car` selv om du foretrekker kollektivtransport, fordi verktøybeskrivelsene kan overlappe eller agenten rett og slett ikke klarer å velge det beste verktøyet.

**Løsning:** Bruk **RAG på verktøybeskrivelser**. Når du spør om hvordan du kommer deg rundt i Paris, henter systemet dynamisk fram _bare_ de mest relevante verktøyene, som `rent_car` eller `public_transport_info` basert på forespørselen din, og presenterer et målrettet «verktøyutvalg» for LLM-en.

### Kontektkonflikt

**Hva det er:** Når konteksten inneholder motstridende informasjon, noe som fører til inkonsekvent resonnering eller dårlige sluttsvar. Dette skjer ofte når informasjon kommer i flere omganger, og tidlige, feilaktige antakelser blir værende i konteksten.

**Hva du kan gjøre:** Bruk **kontekstbeskjæring** og **avlasting**. Beskjæring innebærer å fjerne utdatert eller motstridende informasjon etter hvert som nye detaljer kommer til. Avlasting gir modellen et eget «kladdeblokk»-arbeidsområde der den kan behandle informasjon uten å fylle opp hovedkonteksten.

**Eksempel på reisebestilling:** Du forteller først agenten, **"Jeg vil fly på økonomiklasse."** Senere i samtalen ombestemmer du deg og sier, **"Egentlig vil jeg reise på businessklasse denne gangen."** Hvis begge instruksjonene fortsatt finnes i konteksten, kan agenten få motstridende søkeresultater eller bli usikker på hvilken preferanse den skal prioritere.

**Løsning:** Implementer **kontekstbeskjæring**. Når en ny instruksjon motsier en gammel, fjernes den eldre instruksjonen eller overstyres eksplisitt i konteksten. Alternativt kan agenten bruke en **kladdeblokk** til å avstemme motstridende preferanser før den bestemmer seg, slik at bare den endelige, konsistente instruksjonen styrer handlingene.

## Har du flere spørsmål om kontekstutforming?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.
## Forrige leksjon

[Agentprotokoller](../11-agentic-protocols/README.md)

## Neste leksjon

[Minne for AI-agenter](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->