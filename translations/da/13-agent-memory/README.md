# Hukommelse for AI-agenter 
[![Agenthukommelse](../../../translated_images/da/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Når man taler om de unikke fordele ved at skabe AI-agenter, nævnes især to ting: evnen til at kalde værktøjer for at løse opgaver og evnen til at blive bedre over tid. Hukommelse er grundlaget for at skabe selvforbedrende agenter, der kan give vores brugere bedre oplevelser.

I denne lektion ser vi på, hvad hukommelse er for AI-agenter, og hvordan vi kan håndtere og bruge den til gavn for vores applikationer.

## Introduktion

Denne lektion dækker:

• **Forståelse af AI-agenters hukommelse**: Hvad hukommelse er, og hvorfor den er afgørende for agenter.

• **Implementering og lagring af hukommelse**: Praktiske metoder til at føje hukommelsesfunktioner til dine AI-agenter med fokus på korttidshukommelse og langtidshukommelse.

• **At gøre AI-agenter selvforbedrende**: Hvordan hukommelse gør det muligt for agenter at lære af tidligere interaktioner og blive bedre over tid.

## Tilgængelige implementeringer

Denne lektion indeholder to omfattende notebook-vejledninger:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementerer hukommelse ved hjælp af Mem0 og Azure AI Search med Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementerer struktureret hukommelse ved hjælp af Cognee, bygger automatisk en vidensgraf understøttet af embeddings, visualiserer grafen og muliggør intelligent informationssøgning

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du kan:

• **Skelne mellem forskellige typer AI-agenthukommelse**, herunder arbejdshukommelse, korttidshukommelse og langtidshukommelse samt specialiserede former som persona- og episodisk hukommelse.

• **Implementere og administrere korttids- og langtidshukommelse for AI-agenter** ved hjælp af Microsoft Agent Framework, med værktøjer som Mem0, Cognee og whiteboard-hukommelse samt integration med Azure AI Search.

• **Forstå principperne bag selvforbedrende AI-agenter** og hvordan robuste systemer til hukommelsesstyring bidrager til kontinuerlig læring og tilpasning.

## Forståelse af AI-agenters hukommelse

Grundlæggende set **henviser hukommelse for AI-agenter til de mekanismer, der gør det muligt for dem at fastholde og genkalde information**. Denne information kan være specifikke detaljer fra en samtale, brugerpræferencer, tidligere handlinger eller endda indlærte mønstre.

Uden hukommelse er AI-applikationer ofte tilstandsløse, hvilket betyder, at hver interaktion starter forfra. Det fører til en gentagende og frustrerende brugeroplevelse, hvor agenten "glemmer" tidligere kontekst eller præferencer.

### Hvorfor er hukommelse vigtig?

En agents intelligens hænger tæt sammen med dens evne til at genkalde og bruge tidligere information. Hukommelse gør agenter:

• **Reflekterende**: I stand til at lære af tidligere handlinger og resultater.

• **Interaktive**: I stand til at bevare konteksten gennem en igangværende samtale.

• **Proaktive og reaktive**: I stand til at forudse behov eller reagere hensigtsmæssigt på baggrund af historiske data.

• **Autonome**: I stand til at fungere mere selvstændigt ved at trække på lagret viden.

Målet med at implementere hukommelse er at gøre agenter mere **pålidelige og kompetente**.

### Typer af hukommelse

#### Arbejdshukommelse

Tænk på det som et stykke kladdepapir, en agent bruger under en enkelt igangværende opgave eller tankeproces. Det indeholder de umiddelbart nødvendige oplysninger til at beregne næste trin.

For AI-agenter indfanger arbejdshukommelsen ofte de mest relevante oplysninger fra en samtale, selvom hele chathistorikken er lang eller afkortet. Den fokuserer på at udtrække nøgleelementer som krav, forslag, beslutninger og handlinger.

**Eksempel på arbejdshukommelse**

I en rejsebookingsagent kan arbejdshukommelsen indfange brugerens aktuelle anmodning, f.eks. "Jeg vil gerne bestille en rejse til Paris". Dette specifikke krav gemmes i agentens aktuelle kontekst for at styre den igangværende interaktion.

#### Korttidshukommelse

Denne type hukommelse fastholder oplysninger, så længe en enkelt samtale eller session varer. Det er konteksten for den aktuelle chat, som gør det muligt for agenten at henvise til tidligere replikker i dialogen.

I [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK-eksemplerne svarer dette til `AgentSession`, oprettet med `agent.create_session()`. Sessionen er frameworkets indbyggede korttidshukommelse: Den holder samtalekonteksten tilgængelig, så længe den samme session genbruges, men konteksten gemmes ikke, når sessionen afsluttes, eller applikationen genstartes. Brug langtidshukommelse til fakta og præferencer, der skal bevares mellem sessioner, typisk via en database, et vektorindeks eller et andet persistent lager.

**Eksempel på korttidshukommelse**

Hvis en bruger spørger: "Hvor meget ville en flyrejse til Paris koste?" og derefter følger op med: "Hvad med overnatning der?", sørger korttidshukommelsen for, at agenten ved, at "der" henviser til "Paris" i den samme samtale.

#### Langtidshukommelse

Dette er oplysninger, der bevares på tværs af flere samtaler eller sessioner. Det gør det muligt for agenter at huske brugerpræferencer, tidligere interaktioner eller generel viden over længere tid. Det er vigtigt for personalisering.

**Eksempel på langtidshukommelse**

En langtidshukommelse kan gemme, at "Ben nyder at stå på ski og dyrke udendørsaktiviteter, kan lide kaffe med udsigt over bjergene og vil undgå avancerede skiløjper på grund af en tidligere skade". Disse oplysninger, som er lært fra tidligere interaktioner, påvirker anbefalingerne i fremtidige rejseplanlægningssessioner og gør dem meget personlige.

#### Personahukommelse

Denne specialiserede hukommelsestype hjælper en agent med at udvikle en ensartet "personlighed" eller "persona". Den gør det muligt for agenten at huske detaljer om sig selv eller sin tilsigtede rolle, så interaktionerne bliver mere flydende og fokuserede.

**Eksempel på personahukommelse**
Hvis rejseagenten er designet til at være en "ekspert i skiplanlægning", kan personahukommelsen styrke denne rolle og påvirke dens svar, så de afspejler en eksperts tone og viden.

#### Arbejdsgang/Episodisk hukommelse

Denne hukommelse gemmer rækkefølgen af de trin, en agent gennemgår under en kompleks opgave, herunder succeser og fejl. Det svarer til at huske specifikke "episoder" eller tidligere oplevelser for at lære af dem.

**Eksempel på episodisk hukommelse**

Hvis agenten forsøgte at bestille en bestemt flyrejse, men det mislykkedes, fordi der ikke var ledige pladser, kan episodisk hukommelse registrere denne fejl. Så kan agenten prøve andre flyrejser eller informere brugeren om problemet på et bedre grundlag ved et senere forsøg.

#### Entitetshukommelse

Dette indebærer at udtrække og huske specifikke entiteter (som personer, steder eller ting) og begivenheder fra samtaler. Det gør det muligt for agenten at opbygge en struktureret forståelse af de vigtigste elementer, der er blevet drøftet.

**Eksempel på entitetshukommelse**

Fra en samtale om en tidligere rejse kan agenten udtrække "Paris", "Eiffeltårnet" og "middag på restauranten Le Chat Noir" som entiteter. I en fremtidig interaktion kan agenten huske "Le Chat Noir" og tilbyde at foretage en ny reservation dér.

#### Struktureret RAG (Retrieval Augmented Generation)

RAG er en bredere teknik, men "struktureret RAG" fremhæves som en effektiv hukommelsesteknologi. Den udtrækker omfattende, strukturerede oplysninger fra forskellige kilder (samtaler, e-mails, billeder) og bruger dem til at forbedre præcisionen, genkaldelsen og hastigheden af svar. I modsætning til klassisk RAG, der udelukkende bygger på semantisk lighed, udnytter struktureret RAG informationens iboende struktur.

**Eksempel på struktureret RAG**

I stedet for blot at matche nøgleord kan struktureret RAG analysere flyoplysninger (destination, dato, tidspunkt, flyselskab) fra en e-mail og gemme dem på en struktureret måde. Det muliggør præcise forespørgsler som "Hvilket fly til Paris bestilte jeg på tirsdag?"

## Implementering og lagring af hukommelse

Implementering af hukommelse for AI-agenter indebærer en systematisk proces med **hukommelsesstyring**, som omfatter oprettelse, lagring, hentning, integration, opdatering og endda "glemsel" (eller sletning af) oplysninger. Hentning er et særligt vigtigt aspekt.

### Specialiserede hukommelsesværktøjer

#### Mem0

En måde at lagre og administrere agenthukommelse på er ved at bruge specialiserede værktøjer som Mem0. Mem0 fungerer som et persistent hukommelseslag, der gør det muligt for agenter at genkalde relevante interaktioner, lagre brugerpræferencer og faktuel kontekst samt lære af succeser og fejl over tid. Tanken er, at tilstandsløse agenter bliver til agenter med tilstand.

Det fungerer gennem en **hukommelsespipeline i to faser: udtræk og opdatering**. Først sendes beskeder, der føjes til en agents tråd, til Mem0-tjenesten, som bruger en stor sprogmodel (LLM) til at opsummere samtalehistorikken og udtrække nye minder. Derefter afgør en LLM-styret opdateringsfase, om disse minder skal tilføjes, ændres eller slettes, og gemmer dem i et hybridt datalager, der kan omfatte vektor-, graf- og nøgleværdidatabaser. Systemet understøtter også forskellige hukommelsestyper og kan anvende grafhukommelse til at håndtere relationer mellem entiteter.

#### Cognee

En anden effektiv tilgang er at bruge **Cognee**, en open source-semantisk hukommelse til AI-agenter, der omdanner strukturerede og ustrukturerede data til forespørgselsbare vidensgrafer understøttet af embeddings. Cognee tilbyder en **arkitektur med to lagre** der kombinerer vektorsøgning efter lighed med grafforbindelser, så agenter ikke blot kan forstå, hvilke oplysninger der ligner hinanden, men også hvordan begreber hænger sammen.

Den er særligt god til **hybrid søgning** der kombinerer vektorsøgning efter lighed, grafstruktur og LLM-ræsonnering – fra opslag i rå tekstsegmenter til grafbaseret besvarelse af spørgsmål. Systemet vedligeholder **en levende hukommelse** der udvikler sig og vokser, samtidig med at den fortsat kan forespørges som én sammenhængende graf. Den understøtter både kortvarig sessionskontekst og persistent langtidshukommelse.

Cognee-notebookvejledningen ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) demonstrerer, hvordan man opbygger dette samlede hukommelseslag, med praktiske eksempler på indlæsning af forskellige datakilder, visualisering af vidensgrafen og forespørgsler med forskellige søgestrategier, der er tilpasset bestemte agentbehov.

### Lagring af hukommelse med RAG

Ud over specialiserede hukommelsesværktøjer som Mem0 kan du bruge robuste søgetjenester som **Azure AI Search som backend til lagring og hentning af minder**, især til struktureret RAG.

Det gør det muligt at forankre agentens svar i dine egne data og dermed sikre mere relevante og præcise svar. Azure AI Search kan bruges til at lagre brugerspecifikke rejseminder, produktkataloger eller anden domænespecifik viden.

Azure AI Search understøtter funktioner som **struktureret RAG**, som er særligt velegnet til at udtrække og hente omfattende, strukturerede oplysninger fra store datasæt som samtalehistorikker, e-mails eller endda billeder. Det giver "overmenneskelig præcision og genkaldelse" sammenlignet med traditionelle metoder, der opdeler tekst i segmenter og laver embeddings.

## At gøre AI-agenter selvforbedrende

Et almindeligt mønster for selvforbedrende agenter er at indføre en **"vidensagent"**. Denne separate agent observerer hovedsamtalen mellem brugeren og den primære agent. Dens rolle er at:

1. **Identificere værdifulde oplysninger**: Afgøre, om noget i samtalen er værd at gemme som generel viden eller en specifik brugerpræference.

2. **Udtrække og opsummere**: Uddrage det væsentligste, der er lært, eller den vigtigste præference fra samtalen.

3. **Gemme i en vidensbase**: Gemme de udtrukne oplysninger permanent, ofte i en vektordatabase, så de kan hentes senere.

4. **Berige fremtidige forespørgsler**: Når brugeren starter en ny forespørgsel, henter vidensagenten relevante gemte oplysninger og føjer dem til brugerens prompt, så den primære agent får vigtig kontekst (på samme måde som RAG).

### Optimering af hukommelse

• **Håndtering af latenstid**: For at undgå at gøre brugerinteraktioner langsommere kan man først bruge en billigere og hurtigere model til hurtigt at vurdere, om oplysninger er værd at gemme eller hente, og kun derefter bruge den mere komplekse udtræks-/eller hentningsproces, når det er nødvendigt.

• **Vedligeholdelse af vidensbasen**: I en voksende vidensbase kan mindre brugte oplysninger flyttes til "koldlagring" for at styre omkostningerne.

## Har du flere spørgsmål om agenthukommelse?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.
## Forrige lektion

[Kontekstteknik for AI-agenter](../12-context-engineering/README.md)

## Næste lektion

[Udforskning af Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->