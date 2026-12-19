# Kontekstengineering for AI-agenter

[![Kontekstengineering](../../../translated_images/da/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

Det er vigtigt at forstå kompleksiteten af den applikation, du bygger en AI-agent til, hvis den skal være pålidelig. Vi skal bygge AI-agenter, der effektivt håndterer information for at imødekomme komplekse behov, som rækker ud over promptengineering.

I denne lektion ser vi på, hvad kontekstengineering er, og hvilken rolle det spiller i udviklingen af AI-agenter.

## Introduktion

Denne lektion gennemgår:

• **Hvad kontekstengineering er** og hvorfor det adskiller sig fra promptengineering.

• **Strategier for effektiv kontekstengineering**, herunder hvordan man skriver, udvælger, komprimerer og isolerer information.

• **Almindelige kontekstfejl** der kan få din AI-agent på afveje, og hvordan du retter dem.

## Læringsmål

Når du har gennemført denne lektion, vil du forstå, hvordan du kan:

• **Definere kontekstengineering** og skelne det fra promptengineering.

• **Identificere de vigtigste komponenter i konteksten** i store sprogmodeller (LLM) -applikationer.

• **Anvende strategier til at skrive, udvælge, komprimere og isolere kontekst** for at forbedre agentens ydeevne.

• **Genkende almindelige kontekstfejl** såsom forgiftning, distraktion, forvirring og konflikt samt anvende afhjælpende teknikker.

## Hvad er kontekstengineering?

For AI-agenter er konteksten det, der styrer agentens planlægning af bestemte handlinger. Kontekstengineering er praksissen med at sikre, at AI-agenten har de rigtige oplysninger til at gennemføre det næste trin i opgaven. Kontekstvinduet har en begrænset størrelse, så som agentudviklere skal vi bygge systemer og processer til at håndtere tilføjelse, fjernelse og kondensering af oplysninger i kontekstvinduet.

### Promptengineering kontra kontekstengineering

Promptengineering fokuserer på et enkelt sæt statiske instruktioner, der effektivt guider AI-agenter med et sæt regler. Kontekstengineering handler om at håndtere et dynamisk sæt oplysninger, herunder den indledende prompt, for at sikre, at AI-agenten har det, den har brug for, over tid. Hovedidéen med kontekstengineering er at gøre denne proces gentagelig og pålidelig.

### Typer af kontekst

[![Typer af kontekst](../../../translated_images/da/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Det er vigtigt at huske, at kontekst ikke bare er én ting. De oplysninger, AI-agenten har brug for, kan komme fra mange forskellige kilder, og det er vores ansvar at sikre, at agenten har adgang til disse kilder:

De typer kontekst, en AI-agent muligvis skal håndtere, omfatter:

• **Instruktioner:** Det er agentens "regler" – prompts, systemmeddelelser, few-shot-eksempler (der viser AI'en, hvordan den udfører noget), og beskrivelser af værktøjer, den kan bruge. Det er her, fokusset i promptengineering mødes med kontekstengineering.

• **Viden:** Dette omfatter fakta, oplysninger hentet fra databaser eller agentens langsigtede erindringer. Det omfatter integration af et Retrieval Augmented Generation- (RAG) system, hvis agenten skal have adgang til forskellige videnslagre og databaser.

• **Værktøjer:** Det er definitioner af eksterne funktioner, API'er og MCP-servere, som agenten kan kalde, sammen med den feedback (og de resultater) den får fra at bruge dem.

• **Samtalehistorik:** Den løbende dialog med en bruger. Efterhånden som tiden går, bliver disse samtaler længere og mere komplekse, hvilket betyder, at de optager plads i kontekstvinduet.

• **Brugerpræferencer:** Oplysninger, der med tiden indsamles om, hvad en bruger kan lide eller ikke kan lide. De kan gemmes og hentes frem, når der træffes vigtige beslutninger for at hjælpe brugeren.

## Strategier for effektiv kontekstengineering

### Planlægningsstrategier

[![Bedste praksis for kontekstengineering](../../../translated_images/da/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

God kontekstengineering begynder med god planlægning. Her er en tilgang, der kan hjælpe dig med at begynde at overveje, hvordan du anvender konceptet kontekstengineering:

1. **Definér tydelige resultater** - Resultaterne af de opgaver, AI-agenterne får tildelt, bør defineres tydeligt. Besvar spørgsmålet: "Hvordan ser verden ud, når AI-agenten er færdig med sin opgave?" Med andre ord: Hvilken ændring, information eller hvilket svar bør brugeren have efter at have interageret med AI-agenten?
2. **Kortlæg konteksten** - Når du har defineret AI-agentens resultater, skal du besvare spørgsmålet: "Hvilke oplysninger har AI-agenten brug for for at fuldføre opgaven?" På den måde kan du begynde at kortlægge, hvor oplysningerne findes.
3. **Opret kontekstforløb** - Nu hvor du ved, hvor oplysningerne findes, skal du besvare spørgsmålet: "Hvordan får agenten fat i disse oplysninger?" Det kan gøres på mange forskellige måder, blandt andet ved hjælp af RAG, MCP-servere og andre værktøjer.

### Praktiske strategier

Planlægning er vigtig, men når oplysningerne begynder at strømme ind i agentens kontekstvindue, skal vi have praktiske strategier til at håndtere dem:

#### Håndtering af kontekst

Nogle oplysninger føjes automatisk til kontekstvinduet, men kontekstengineering handler om at tage en mere aktiv rolle i håndteringen af disse oplysninger, hvilket kan gøres med nogle få strategier:

 1. **Agentens kladdeblok**
 Dette gør det muligt for en AI-agent at tage noter om relevante oplysninger vedrørende de aktuelle opgaver og brugerinteraktioner i løbet af en enkelt session. Noterne bør ligge uden for kontekstvinduet i en fil eller et runtime-objekt, som agenten kan hente senere i sessionen, hvis der er behov for det.

 2. **Erindringer**
 Kladdeblokke er gode til at håndtere oplysninger uden for kontekstvinduet i en enkelt session. Erindringer gør det muligt for agenter at gemme og hente relevante oplysninger på tværs af flere sessioner. Det kan omfatte opsummeringer, brugerpræferencer og feedback til fremtidige forbedringer.

 3. **Komprimering af kontekst**
  Når kontekstvinduet vokser og nærmer sig sin grænse, kan man bruge teknikker som opsummering og beskæring. Det omfatter enten kun at bevare de mest relevante oplysninger eller at fjerne ældre beskeder.
  
 4. **Multiagentsystemer**
  Udvikling af et multiagentsystem er en form for kontekstengineering, fordi hver agent har sit eget kontekstvindue. Hvordan denne kontekst deles og videregives til forskellige agenter, er endnu et forhold, der skal planlægges, når disse systemer bygges.
  
 5. **Sandkassemiljøer**
  Hvis en agent skal køre kode eller behandle store mængder oplysninger i et dokument, kan det kræve mange tokens at behandle resultaterne. I stedet for at gemme det hele i kontekstvinduet kan agenten bruge et sandkassemiljø, der kan køre koden, så agenten kun behøver at læse resultaterne og andre relevante oplysninger.
  
 6. **Runtime-tilstandsobjekter**
   Det gøres ved at oprette beholdere med oplysninger, så situationer, hvor agenten skal have adgang til bestemte oplysninger, kan håndteres. Ved en kompleks opgave giver det agenten mulighed for at gemme resultaterne af hvert deltrin løbende, så konteksten kun forbliver knyttet til det pågældende deltrin.

#### Inspektion af kontekst

Når du har anvendt en af disse strategier, er det værd at kontrollere, hvad det næste modelkald faktisk modtog. Et nyttigt fejlfindingsspørgsmål er:

> Indlæste agenten for meget kontekst, den forkerte kontekst, eller manglede den kontekst, den havde brug for?

Du behøver ikke logge rå prompts, værktøjsoutput eller indholdet af erindringer for at besvare det spørgsmål. I produktion bør du foretrække små kontekstinspektionsposter, der registrerer antal, id'er, hashes og politiketiketter:

- **Udvælgelse:** Registrér, hvor mange mulige tekststykker, værktøjer eller erindringer der blev overvejet, hvor mange der blev udvalgt, og hvilken regel eller score der medførte, at de øvrige blev sorteret fra.
- **Komprimering:** Registrér kildens interval eller sporings-id, opsummeringens id, et anslået tokenantal før og efter komprimering, samt om det rå indhold blev udeladt fra det næste kald.
- **Isolation:** Notér, hvilket deltrin der blev kørt i en separat agent, session eller sandkasse, hvilken afgrænset opsummering der blev returneret, og om et stort værktøjsoutput blev holdt uden for den overordnede agents kontekst.
- **Erindring og RAG:** Gem id'er for hentede dokumenter og erindringer, scorer, udvalgte id'er og status for redigering af følsomme oplysninger i stedet for hele den hentede tekst.
- **Sikkerhed og privatliv:** Foretræk hashes, id'er, tokenintervaller og politiketiketter frem for følsom prompttekst, værktøjsargumenter, værktøjsresultater eller indholdet af brugerens erindringer.

Målet er ikke at bevare mere kontekst. Det er at efterlade tilstrækkeligt med dokumentation til, at en udvikler kan se, hvilken kontekststrategi der blev anvendt, og om den ændrede det næste modelkald på den tilsigtede måde.

### Eksempel på kontekstengineering

Lad os sige, at vi vil have en AI-agent til at **"Booke en rejse til Paris for mig."**

• En simpel agent, der kun bruger promptengineering, ville måske blot svare: **"Okay, hvornår vil du gerne rejse til Paris?**". Den behandlede kun dit direkte spørgsmål på det tidspunkt, hvor brugeren stillede det.

• En agent, der anvender de gennemgåede strategier inden for kontekstengineering, ville gøre meget mere. Før den overhovedet svarer, kunne systemet:

  ◦ **Tjekke din kalender** for ledige datoer (hente data i realtid).

 ◦ **Huske tidligere rejsepræferencer** (fra langtidshukommelsen) såsom dit foretrukne flyselskab, budget eller om du foretrækker direkte fly.

 ◦ **Identificere tilgængelige værktøjer** til booking af fly og hoteller.

- Et eksempel på et svar kunne så være: "Hej [Your Name]! Jeg kan se, at du har fri den første uge i oktober. Skal jeg lede efter direkte fly til Paris [Preferred Airline] inden for dit sædvanlige budget på [Budget]?". Dette mere fyldestgørende svar, der tager højde for konteksten, viser styrken ved kontekstengineering.

## Almindelige kontekstfejl

### Kontekstforgiftning

**Hvad det er:** Når en hallucination (forkerte oplysninger genereret af LLM'en) eller en fejl kommer ind i konteksten og gentagne gange henvises til, hvilket får agenten til at forfølge umulige mål eller udvikle meningsløse strategier.

**Hvad du kan gøre:** Implementér **validering af kontekst** og **karantæne**. Validér oplysninger, før de føjes til langtidshukommelsen. Hvis der registreres mulig forgiftning, skal du starte nye konteksttråde for at forhindre, at de forkerte oplysninger spredes.

**Eksempel på rejsebooking:** Din agent hallucinerer en **direkte flyforbindelse fra en lille lokal lufthavn til en fjern international by** som faktisk ikke tilbyder internationale flyvninger. Oplysningen om denne ikke-eksisterende flyforbindelse gemmes i konteksten. Senere, når du beder agenten om at booke, bliver den ved med at forsøge at finde billetter til denne umulige rute, hvilket fører til gentagne fejl.

**Løsning:** Implementér et trin, der **validerer, at flyvningen og ruten findes, ved hjælp af en API med data i realtid** _før_ flyoplysningen føjes til agentens arbejdskontekst. Hvis valideringen mislykkes, sættes de fejlagtige oplysninger i "karantæne" og bruges ikke videre.

### Kontekstdistraktion

**Hvad det er:** Når konteksten bliver så stor, at modellen fokuserer for meget på den opsamlede historik i stedet for at bruge det, den har lært under træningen, hvilket fører til gentagne eller uhensigtsmæssige handlinger. Modeller kan begynde at begå fejl, selv før kontekstvinduet er fuldt.

**Hvad du kan gøre:** Brug **kontekstopsummering**. Komprimér jævnligt de opsamlede oplysninger til kortere opsummeringer, hvor vigtige detaljer bevares, mens overflødig historik fjernes. Det hjælper med at "nulstille" fokusset.

**Eksempel på rejsebooking:** I har længe talt om forskellige drømmerejsemål, herunder en detaljeret gennemgang af din rygsækrejse for to år siden. Da du endelig beder den om at **"finde en billig flybillet til** **næste måned****,"** bliver agenten hængende i de gamle, irrelevante detaljer og bliver ved med at spørge om dit udstyr til rygsækrejsen eller tidligere rejseplaner, mens den overser din aktuelle anmodning.

**Løsning:** Efter et bestemt antal samtalerunder, eller når konteksten bliver for stor, bør agenten **opsummere de nyeste og mest relevante dele af samtalen** – med fokus på dine aktuelle rejsedatoer og rejsemål – og bruge den kondenserede opsummering til det næste LLM-kald, mens den mindre relevante samtalehistorik kasseres.

### Kontekstforvirring

**Hvad det er:** Når unødvendig kontekst, ofte i form af for mange tilgængelige værktøjer, får modellen til at generere dårlige svar eller kalde irrelevante værktøjer. Mindre modeller er særligt tilbøjelige til dette.

**Hvad du kan gøre:** Implementér **styring af værktøjssæt** ved hjælp af RAG-teknikker. Gem værktøjsbeskrivelser i en vektordatabase, og udvælg _kun_ de mest relevante værktøjer til hver enkelt opgave. Undersøgelser viser, at antallet af valgte værktøjer bør begrænses til færre end 30.

**Eksempel på rejsebooking:** Din agent har adgang til adskillige værktøjer: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, osv. Du spørger: **"Hvad er den bedste måde at komme rundt i Paris på?"** På grund af det store antal værktøjer bliver agenten forvirret og forsøger at kalde `book_flight` _inden for_ Paris, eller `rent_car` selvom du foretrækker offentlig transport, fordi værktøjsbeskrivelserne måske overlapper, eller fordi agenten simpelthen ikke kan finde ud af, hvilket værktøj der er bedst.

**Løsning:** Brug **RAG på værktøjsbeskrivelser**. Når du spørger om, hvordan man kommer rundt i Paris, henter systemet dynamisk _kun_ de mest relevante værktøjer, såsom `rent_car` eller `public_transport_info` baseret på din forespørgsel, og præsenterer LLM'en for et fokuseret "værktøjssæt".

### Kontekstkonflikt

**Hvad det er:** Når der findes modstridende oplysninger i konteksten, hvilket fører til inkonsekvent ræsonnering eller dårlige endelige svar. Det sker ofte, når oplysninger ankommer trinvist, og tidlige, forkerte antagelser bliver i konteksten.

**Hvad du kan gøre:** Brug **beskæring af kontekst** og **aflastning**. Beskæring betyder, at forældede eller modstridende oplysninger fjernes, efterhånden som nye oplysninger kommer til. Aflastning giver modellen et separat "kladdeblok"-arbejdsområde til at behandle oplysninger uden at overfylde hovedkonteksten.

**Eksempel på rejsebestilling:** Du fortæller først din agent, **"Jeg vil flyve på økonomiklasse."** Senere i samtalen skifter du mening og siger, **"Faktisk vil jeg gerne flyve på business class på denne rejse."** Hvis begge instruktioner forbliver i konteksten, kan agenten få modstridende søgeresultater eller blive forvirret over, hvilken præference der skal prioriteres.

**Løsning:** Implementér **kontekstbeskæring**. Når en ny instruktion modsiger en gammel, fjernes den ældre instruktion fra konteksten eller tilsidesættes eksplicit. Alternativt kan agenten bruge et **arbejdsnotat** til at afstemme modstridende præferencer, før den træffer en beslutning, så kun den endelige, sammenhængende instruktion styrer dens handlinger.

## Har du flere spørgsmål om kontekstteknik?

Bliv medlem af [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre, der er ved at lære det, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.
## Forrige lektion

[Agentiske protokoller](../11-agentic-protocols/README.md)

## Næste lektion

[Hukommelse for AI-agenter](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->