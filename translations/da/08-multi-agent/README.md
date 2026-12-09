[![Design af flere agenter](../../../translated_images/da/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Designmønstre med flere agenter

Så snart du begynder at arbejde på et projekt, der involverer flere agenter, skal du overveje designmønsteret med flere agenter. Det er dog måske ikke umiddelbart klart, hvornår du skal skifte til flere agenter, og hvad fordelene er.

## Introduktion

[Notesbogen med flere agenter](./code_samples/08-python-agent-framework.ipynb) bruger én Foundry-udrulning til alle agenter. Fuldfør [kursusopsætningen](../00-course-setup/README.md#verify-your-setup); der er ikke brug for en Bing-forbindelse til denne notesbog.

I denne lektion vil vi besvare følgende spørgsmål:

- Hvilke scenarier er flere agenter relevante for?
- Hvad er fordelene ved at bruge flere agenter frem for én enkelt agent, der udfører flere opgaver?
- Hvad er byggestenene i implementeringen af designmønsteret med flere agenter?
- Hvordan får vi indsigt i, hvordan de flere agenter interagerer med hinanden?

## Læringsmål

Efter denne lektion bør du kunne:

- Identificere scenarier, hvor flere agenter er relevante
- Genkende fordelene ved at bruge flere agenter frem for én enkelt agent.
- Forstå byggestenene i implementeringen af designmønsteret med flere agenter.

Hvad er det større perspektiv?

*Flere agenter er et designmønster, der gør det muligt for flere agenter at arbejde sammen om at nå et fælles mål*.

Dette mønster bruges bredt inden for forskellige områder, herunder robotteknologi, autonome systemer og distribueret databehandling.

## Scenarier, hvor flere agenter er relevante

Hvilke scenarier er så velegnede til at bruge flere agenter? Svaret er, at der er mange scenarier, hvor det er en fordel at bruge flere agenter, især i følgende tilfælde:

- **Store arbejdsbelastninger**: Store arbejdsbelastninger kan opdeles i mindre opgaver og tildeles forskellige agenter, hvilket giver mulighed for parallel behandling og hurtigere færdiggørelse. Et eksempel på dette er en stor databehandlingsopgave.
- **Komplekse opgaver**: Komplekse opgaver kan ligesom store arbejdsbelastninger opdeles i mindre delopgaver og tildeles forskellige agenter, som hver især specialiserer sig i et bestemt aspekt af opgaven. Et godt eksempel på dette er autonome køretøjer, hvor forskellige agenter håndterer navigation, registrering af forhindringer og kommunikation med andre køretøjer.
- **Forskellig ekspertise**: Forskellige agenter kan have forskellig ekspertise, så de kan håndtere forskellige aspekter af en opgave mere effektivt end én enkelt agent. Et godt eksempel på dette er sundhedsvæsenet, hvor agenter kan håndtere diagnostik, behandlingsplaner og patientovervågning.

## Fordele ved at bruge flere agenter frem for én enkelt agent

Et system med én enkelt agent kan fungere godt til simple opgaver, men til mere komplekse opgaver kan brugen af flere agenter give flere fordele:

- **Specialisering**: Hver agent kan specialiseres til en bestemt opgave. Manglende specialisering hos en enkelt agent betyder, at du har en agent, der kan alt, men som måske bliver forvirret over, hvad den skal gøre, når den står over for en kompleks opgave. Den kan for eksempel ende med at udføre en opgave, den ikke er bedst egnet til.
- **Skalerbarhed**: Det er nemmere at skalere systemer ved at tilføje flere agenter frem for at overbelaste en enkelt agent.
- **Fejltolerance**: Hvis én agent svigter, kan de andre fortsætte med at fungere, hvilket sikrer systemets pålidelighed.

Lad os tage et eksempel: Vi skal bestille en rejse for en bruger. Et system med én enkelt agent skulle håndtere alle aspekter af rejsebestillingen, fra at finde fly til at bestille hoteller og lejebiler. For at opnå dette med én enkelt agent skulle agenten have værktøjer til at håndtere alle disse opgaver. Det kunne føre til et komplekst og monolitisk system, som er svært at vedligeholde og skalere. Et system med flere agenter kunne derimod have forskellige agenter, der specialiserer sig i at finde fly, bestille hoteller og lejebiler. Det ville gøre systemet mere modulært, nemmere at vedligeholde og skalerbart.

Sammenlign dette med et rejsebureau, der drives som en lille familievirksomhed, og et rejsebureau, der drives som en franchise. Den lille familievirksomhed ville have én enkelt agent, der håndterer alle aspekter af rejsebestillingen, mens franchisen ville have forskellige agenter til at håndtere forskellige aspekter af rejsebestillingen.

## Byggesten i implementeringen af designmønsteret med flere agenter

Før du kan implementere designmønsteret med flere agenter, skal du forstå de byggesten, som mønsteret består af.

Lad os gøre det mere konkret ved igen at se på eksemplet med at bestille en rejse for en bruger. I dette tilfælde omfatter byggestenene:

- **Agentkommunikation**: Agenter, der finder fly, bestiller hoteller og lejebiler, skal kommunikere og dele oplysninger om brugerens præferencer og begrænsninger. Du skal beslutte, hvilke protokoller og metoder der skal bruges til denne kommunikation. Konkret betyder det, at agenten, der finder fly, skal kommunikere med agenten, der bestiller hoteller, for at sikre, at hotellet bestilles til de samme datoer som flyrejsen. Det betyder, at agenterne skal dele oplysninger om brugerens rejsedatoer, så du skal beslutte, *hvilke agenter der deler oplysninger, og hvordan de deler oplysninger*.
- **Koordineringsmekanismer**: Agenterne skal koordinere deres handlinger for at sikre, at brugerens præferencer og begrænsninger overholdes. En brugerpræference kunne være, at brugeren ønsker et hotel tæt på lufthavnen, mens en begrænsning kunne være, at lejebiler kun er tilgængelige i lufthavnen. Det betyder, at agenten, der bestiller hoteller, skal koordinere med agenten, der bestiller lejebiler, for at sikre, at brugerens præferencer og begrænsninger overholdes. Det betyder, at du skal beslutte, *hvordan agenterne koordinerer deres handlinger*.
- **Agentarkitektur**: Agenter skal have en intern struktur, der gør dem i stand til at træffe beslutninger og lære af deres interaktioner med brugeren. Det betyder, at agenten, der finder fly, skal have en intern struktur, så den kan træffe beslutninger om, hvilke flyrejser den skal anbefale til brugeren. Det betyder, at du skal beslutte, *hvordan agenterne træffer beslutninger og lærer af deres interaktioner med brugeren*. Eksempler på, hvordan en agent lærer og forbedrer sig, kunne være, at agenten, der finder fly, bruger en maskinlæringsmodel til at anbefale flyrejser til brugeren på baggrund af brugerens tidligere præferencer.
- **Indsigt i interaktioner mellem flere agenter**: Du skal have indsigt i, hvordan de flere agenter interagerer med hinanden. Det betyder, at du skal have værktøjer og teknikker til at spore agenternes aktiviteter og interaktioner. Det kan være i form af værktøjer til logføring og overvågning, visualiseringsværktøjer og præstationsmålinger.
- **Mønstre med flere agenter**: Der findes forskellige mønstre til implementering af systemer med flere agenter, såsom centraliserede, decentraliserede og hybride arkitekturer. Du skal beslutte, hvilket mønster der passer bedst til dit anvendelsestilfælde.
- **Mennesket i løkken**: I de fleste tilfælde vil der være et menneske i løkken, og du skal instruere agenterne i, hvornår de skal bede om menneskelig indgriben. Det kan være, når en bruger beder om et bestemt hotel eller en bestemt flyrejse, som agenterne ikke har anbefalet, eller beder om en bekræftelse, før de bestiller en flyrejse eller et hotel.

## Indsigt i interaktioner mellem flere agenter

Det er vigtigt, at du har indsigt i, hvordan de flere agenter interagerer med hinanden. Denne indsigt er afgørende for fejlfinding, optimering og for at sikre systemets overordnede effektivitet. For at opnå dette skal du have værktøjer og teknikker til at spore agenternes aktiviteter og interaktioner. Det kan være i form af værktøjer til logføring og overvågning, visualiseringsværktøjer og præstationsmålinger.

I eksemplet med at bestille en rejse for en bruger kunne du for eksempel have et dashboard, der viser status for hver agent, brugerens præferencer og begrænsninger samt interaktionerne mellem agenterne. Dette dashboard kunne vise brugerens rejsedatoer, de flyrejser, som flyagenten anbefaler, de hoteller, som hotelagenten anbefaler, og de lejebiler, som lejebilagenten anbefaler. Det ville give dig et klart overblik over, hvordan agenterne interagerer med hinanden, og om brugerens præferencer og begrænsninger overholdes.

Lad os se nærmere på hvert af disse aspekter.

- **Værktøjer til logføring og overvågning**: Du bør sørge for, at hver handling, en agent udfører, logføres. En logpost kunne gemme oplysninger om den agent, der udførte handlingen, den udførte handling, tidspunktet for handlingen og resultatet af handlingen. Disse oplysninger kan derefter bruges til fejlfinding, optimering med mere.

- **Visualiseringsværktøjer**: Visualiseringsværktøjer kan hjælpe dig med at se interaktionerne mellem agenter på en mere intuitiv måde. Du kunne for eksempel have en graf, der viser informationsstrømmen mellem agenter. Det kan hjælpe dig med at identificere flaskehalse, ineffektivitet og andre problemer i systemet.

- **Præstationsmålinger**: Præstationsmålinger kan hjælpe dig med at spore, hvor effektivt systemet med flere agenter fungerer. Du kunne for eksempel spore den tid, det tager at fuldføre en opgave, antallet af opgaver, der fuldføres pr. tidsenhed, og nøjagtigheden af anbefalingerne fra agenterne. Disse oplysninger kan hjælpe dig med at identificere områder, der kan forbedres, og optimere systemet.

## Mønstre med flere agenter

Lad os se nærmere på nogle konkrete mønstre, vi kan bruge til at oprette apps med flere agenter. Her er nogle interessante mønstre, der er værd at overveje:

### Gruppesamtale

Dette mønster er nyttigt, når du vil oprette en gruppesamtaleapplikation, hvor flere agenter kan kommunikere med hinanden. Typiske anvendelsestilfælde for dette mønster omfatter teamsamarbejde, kundesupport og sociale netværk.

I dette mønster repræsenterer hver agent en bruger i gruppesamtalen, og meddelelser udveksles mellem agenterne ved hjælp af en meddelelsesprotokol. Agenterne kan sende meddelelser til gruppesamtalen, modtage meddelelser fra gruppesamtalen og svare på meddelelser fra andre agenter.

Dette mønster kan implementeres ved hjælp af en centraliseret arkitektur, hvor alle meddelelser sendes gennem en central server, eller en decentraliseret arkitektur, hvor meddelelser udveksles direkte.

![Gruppesamtale](../../../translated_images/da/multi-agent-group-chat.ec10f4cde556babd.webp)

### Overdragelse

Dette mønster er nyttigt, når du vil oprette en applikation, hvor flere agenter kan overdrage opgaver til hinanden.

Typiske anvendelsestilfælde for dette mønster omfatter kundesupport, opgavestyring og workflowautomatisering.

I dette mønster repræsenterer hver agent en opgave eller et trin i et workflow, og agenterne kan overdrage opgaver til andre agenter ud fra foruddefinerede regler.

![Overdragelse](../../../translated_images/da/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Samarbejdsbaseret filtrering

Dette mønster er nyttigt, når du vil oprette en applikation, hvor flere agenter kan samarbejde om at komme med anbefalinger til brugere.

Grunden til, at du måske vil have flere agenter til at samarbejde, er, at hver agent kan have forskellig ekspertise og kan bidrage til anbefalingsprocessen på forskellige måder.

Lad os tage et eksempel, hvor en bruger ønsker en anbefaling om den bedste aktie at købe på aktiemarkedet.

- **Brancheekspert**:. Én agent kunne være ekspert inden for en bestemt branche.
- **Teknisk analyse**: En anden agent kunne være ekspert i teknisk analyse.
- **Fundamental analyse**: Og endnu en agent kunne være ekspert i fundamental analyse. Ved at samarbejde kan disse agenter give brugeren en mere omfattende anbefaling.

![Anbefaling](../../../translated_images/da/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenarie: Refunderingsproces

Overvej et scenarie, hvor en kunde forsøger at få refunderet et produkt. Der kan være en hel del agenter involveret i denne proces, men lad os opdele dem i agenter, der er specifikke for denne proces, og generelle agenter, der kan bruges i andre processer.

**Agenter, der er specifikke for refunderingsprocessen**:

Følgende agenter kunne være involveret i refunderingsprocessen:

- **Kundeagent**: Denne agent repræsenterer kunden og er ansvarlig for at igangsætte refunderingsprocessen.
- **Sælgeragent**: Denne agent repræsenterer sælgeren og er ansvarlig for at behandle refunderingen.
- **Betalingsagent**: Denne agent repræsenterer betalingsprocessen og er ansvarlig for at refundere kundens betaling.
- **Løsningsagent**: Denne agent repræsenterer løsningsprocessen og er ansvarlig for at løse eventuelle problemer, der opstår under refunderingsprocessen.
- **Overholdelsesagent**: Denne agent repræsenterer overholdelsesprocessen og er ansvarlig for at sikre, at refunderingsprocessen overholder regler og politikker.

**Generelle agenter**:

Disse agenter kan bruges af andre dele af din virksomhed.

- **Forsendelsesagent**: Denne agent repræsenterer forsendelsesprocessen og er ansvarlig for at sende produktet tilbage til sælgeren. Denne agent kan både bruges til refunderingsprocessen og til almindelig forsendelse af et produkt, der for eksempel er købt.
- **Feedbackagent**: Denne agent repræsenterer feedbackprocessen og er ansvarlig for at indsamle feedback fra kunden. Feedback kan indsamles når som helst og ikke kun under refunderingsprocessen.
- **Eskaleringsagent**: Denne agent repræsenterer eskaleringsprocessen og er ansvarlig for at eskalere problemer til et højere supportniveau. Du kan bruge denne type agent til enhver proces, hvor et problem skal eskaleres.
- **Notifikationsagent**: Denne agent repræsenterer notifikationsprocessen og er ansvarlig for at sende notifikationer til kunden på forskellige stadier af refunderingsprocessen.
- **Analyseagent**: Denne agent repræsenterer analyseprocessen og er ansvarlig for at analysere data relateret til refunderingsprocessen.
- **Revisionsagent**: Denne agent repræsenterer revisionsprocessen og er ansvarlig for at revidere refunderingsprocessen for at sikre, at den udføres korrekt.
- **Rapporteringsagent**: Denne agent repræsenterer rapporteringsprocessen og er ansvarlig for at udarbejde rapporter om refunderingsprocessen.
- **Vidensagent**: Denne agent repræsenterer vidensprocessen og er ansvarlig for at vedligeholde en vidensbase med oplysninger relateret til refunderingsprocessen. Denne agent kan have viden om både refunderinger og andre dele af din virksomhed.
- **Sikkerhedsagent**: Denne agent repræsenterer sikkerhedsprocessen og er ansvarlig for at sikre refunderingsprocessens sikkerhed.
- **Kvalitetsagent**: Denne agent repræsenterer kvalitetsprocessen og er ansvarlig for at sikre kvaliteten af refunderingsprocessen.

Der er en hel del agenter nævnt ovenfor, både til den specifikke refunderingsproces og til de generelle agenter, der kan bruges i andre dele af din virksomhed. Forhåbentlig giver dette dig en idé om, hvordan du kan beslutte, hvilke agenter du skal bruge i dit system med flere agenter.

## Opgave

Design et multiagentsystem til en kundesupportproces. Identificér de agenter, der indgår i processen, deres roller og ansvarsområder, og hvordan de interagerer med hinanden. Overvej både agenter, der er specifikke for kundesupportprocessen, og generelle agenter, der kan bruges i andre dele af din virksomhed.

> Tænk dig om, før du læser følgende løsning; du har muligvis brug for flere agenter, end du tror.

> TIP: Tænk på de forskellige faser i kundesupportprocessen, og overvej også, hvilke agenter der er nødvendige for ethvert system.

## Løsning

[Løsning](./solution/solution.md)

## Vidensquiz

### Spørgsmål 1

Hvilket scenarie egner sig bedst til et multiagentsystem?

- [ ] A1: En supportbot besvarer almindelige spørgsmål ved hjælp af én vidensbase og et lille sæt værktøjer.
- [ ] A2: En refusionsarbejdsgang kræver separate roller inden for svindel, betaling og compliance, hver med sine egne værktøjer, og deres resultater skal koordineres.
- [ ] A3: Den samme enkle klassificeringsanmodning modtages tusindvis af gange i timen.

### Spørgsmål 2

Hvornår er en enkelt agent normalt det bedste valg?

- [ ] A1: Opgaven kan håndteres med ét sæt instruktioner og værktøjer uden overdragelser til specialister.
- [ ] A2: Agenten har adgang til mere end ét værktøj.
- [ ] A3: Arbejdsgangen kræver separate roller med forskellige tilladelser og uafhængige revisionsspor.

[Løsning på quizzen](./solution/solution-quiz.md)

## Opsummering

I denne lektion har vi set på designmønstret med flere agenter, herunder de scenarier, hvor flere agenter er relevante, fordelene ved at bruge flere agenter frem for en enkelt agent, byggestenene til at implementere designmønstret med flere agenter, og hvordan man får indsigt i, hvordan de forskellige agenter interagerer med hinanden.

### Har du flere spørgsmål om designmønstret med flere agenter?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre deltagere, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentation til Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentiske designmønstre</a>


## Forrige lektion

[Planlægningsdesign](../07-planning-design/README.md)

## Næste lektion

[Metakognition i AI-agenter](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->