[![Multiagentdesign](../../../translated_images/da/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik på billedet ovenfor for at se en video af denne lektion)_

# Designmønstre for multiagentsystemer

Så snart du begynder at arbejde på et projekt, der involverer flere agenter, skal du overveje designmønsteret for multiagentsystemer. Det er dog måske ikke umiddelbart klart, hvornår du skal skifte til flere agenter, og hvilke fordele det giver.

## Introduktion

Den [notesbog om multiagentsystemer](./code_samples/08-python-agent-framework.ipynb) bruger én Foundry-implementering til alle agenter. Gennemfør [kursusopsætningen](../00-course-setup/README.md#verify-your-setup); denne notesbog kræver ingen Bing-forbindelse.

I denne lektion forsøger vi at besvare følgende spørgsmål:

- Hvilke scenarier egner sig til flere agenter?
- Hvilke fordele er der ved at bruge flere agenter frem for én enkelt agent til at udføre flere opgaver?
- Hvilke byggesten indgår i implementeringen af designmønsteret for multiagentsystemer?
- Hvordan får vi indsigt i, hvordan de forskellige agenter interagerer med hinanden?

## Læringsmål

Efter denne lektion bør du kunne:

- Identificere scenarier, der egner sig til flere agenter
- Genkende fordelene ved at bruge flere agenter frem for én enkelt agent.
- Forstå byggestenene i implementeringen af designmønsteret for multiagentsystemer.

Hvad er det større perspektiv?

*Flere agenter er et designmønster, der gør det muligt for flere agenter at arbejde sammen om at nå et fælles mål*.

Dette mønster bruges i vid udstrækning inden for forskellige områder, herunder robotteknologi, autonome systemer og distribueret databehandling.

## Scenarier, der egner sig til flere agenter

Hvilke scenarier egner sig så til brug af flere agenter? Der er mange scenarier, hvor det er en fordel at anvende flere agenter, især i følgende tilfælde:

- **Store arbejdsbelastninger**: Store arbejdsbelastninger kan opdeles i mindre opgaver og tildeles forskellige agenter, hvilket muliggør parallel behandling og hurtigere færdiggørelse. Et eksempel er en omfattende databehandlingsopgave.
- **Komplekse opgaver**: Komplekse opgaver kan ligesom store arbejdsbelastninger opdeles i mindre underopgaver og tildeles forskellige agenter, som hver især har specialiseret sig i et bestemt aspekt af opgaven. Et godt eksempel er autonome køretøjer, hvor forskellige agenter håndterer navigation, registrering af forhindringer og kommunikation med andre køretøjer.
- **Forskelligartet ekspertise**: Forskellige agenter kan have forskelligartet ekspertise, så de kan håndtere forskellige aspekter af en opgave mere effektivt end én enkelt agent. Et godt eksempel er sundhedsvæsenet, hvor agenter kan håndtere diagnosticering, behandlingsplaner og patientovervågning.

## Fordele ved flere agenter frem for én enkelt agent

Et system med én enkelt agent kan fungere godt til simple opgaver, men til mere komplekse opgaver kan brugen af flere agenter give flere fordele:

- **Specialisering**: Hver agent kan specialiseres til en bestemt opgave. Når én enkelt agent ikke er specialiseret, kan den godt udføre alt, men blive forvirret over, hvad den skal gøre, når den står over for en kompleks opgave. Den kan for eksempel ende med at udføre en opgave, den ikke er bedst egnet til.
- **Skalerbarhed**: Det er lettere at skalere systemer ved at tilføje flere agenter end ved at overbelaste én enkelt agent.
- **Fejltolerance**: Hvis én agent svigter, kan de andre fortsætte med at fungere, hvilket sikrer systemets pålidelighed.

Lad os tage et eksempel: Vi skal booke en rejse for en bruger. Et system med én enkelt agent skulle håndtere alle aspekter af rejsebookingen, lige fra at finde fly til at booke hoteller og lejebiler. For at klare alt dette skulle agenten have værktøjer til at håndtere alle opgaverne. Det kunne føre til et komplekst og monolitisk system, der er svært at vedligeholde og skalere. Et system med flere agenter kunne derimod have forskellige agenter, som var specialiseret i at finde fly, booke hoteller og leje biler. Det ville gøre systemet mere modulært, lettere at vedligeholde og skalerbart.

Sammenlign det med et rejsebureau, der drives som en lille familievirksomhed, over for et rejsebureau, der drives som en franchise. I familievirksomheden ville én enkelt agent håndtere alle aspekter af rejsebookingen, mens franchisen ville have forskellige agenter til at håndtere forskellige aspekter af rejsebookingen.

## Byggestenene i implementeringen af designmønsteret for multiagentsystemer

Før du kan implementere designmønsteret for multiagentsystemer, skal du forstå de byggesten, mønsteret består af.

Lad os gøre det mere konkret ved igen at se på eksemplet med at booke en rejse for en bruger. I dette tilfælde omfatter byggestenene:

- **Agentkommunikation**: Agenterne, der finder fly, booker hoteller og lejer biler, skal kommunikere og dele oplysninger om brugerens præferencer og begrænsninger. Du skal beslutte, hvilke protokoller og metoder der skal bruges til denne kommunikation. Konkret betyder det, at agenten, der finder fly, skal kommunikere med agenten, der booker hoteller, for at sikre, at hotellet bookes til de samme datoer som flyrejsen. Det betyder, at agenterne skal dele oplysninger om brugerens rejsedatoer, og at du derfor skal beslutte *hvilke agenter der deler oplysninger, og hvordan de deler dem*.
- **Koordineringsmekanismer**: Agenterne skal koordinere deres handlinger for at sikre, at brugerens præferencer og begrænsninger overholdes. En brugerpræference kan være, at brugeren ønsker et hotel tæt på lufthavnen, mens en begrænsning kan være, at lejebiler kun er tilgængelige i lufthavnen. Det betyder, at agenten, der booker hoteller, skal koordinere med agenten, der lejer biler, for at sikre, at brugerens præferencer og begrænsninger overholdes. Det betyder, at du skal beslutte *hvordan agenterne koordinerer deres handlinger*.
- **Agentarkitektur**: Agenterne skal have en intern struktur, der gør dem i stand til at træffe beslutninger og lære af deres interaktioner med brugeren. Det betyder, at agenten, der finder fly, skal have en intern struktur til at beslutte, hvilke fly den skal anbefale til brugeren. Det betyder, at du skal beslutte *hvordan agenterne træffer beslutninger og lærer af deres interaktioner med brugeren*. Et eksempel på, hvordan en agent lærer og bliver bedre, kunne være, at agenten, der finder fly, bruger en maskinlæringsmodel til at anbefale fly til brugeren ud fra brugerens tidligere præferencer.
- **Indblik i interaktioner mellem flere agenter**: Du skal kunne se, hvordan de forskellige agenter interagerer med hinanden. Det kræver værktøjer og teknikker til at spore agenternes aktiviteter og interaktioner. Det kan for eksempel være værktøjer til logning og overvågning, visualiseringsværktøjer og præstationsmålinger.
- **Mønstre for multiagentsystemer**: Der findes forskellige mønstre til implementering af systemer med flere agenter, f.eks. centraliserede, decentraliserede og hybride arkitekturer. Du skal vælge det mønster, der passer bedst til dit anvendelsestilfælde.
- **Menneske i løkken**: I de fleste tilfælde vil der være et menneske i løkken, og du skal instruere agenterne i, hvornår de skal bede om menneskelig indgriben. Det kan for eksempel være, hvis en bruger beder om et bestemt hotel eller en bestemt flyrejse, som agenterne ikke har anbefalet, eller beder om en bekræftelse, før en flyrejse eller et hotel bookes.

## Indblik i interaktioner mellem flere agenter

Det er vigtigt, at du kan se, hvordan de forskellige agenter interagerer med hinanden. Dette indblik er afgørende for fejlfinding og optimering samt for at sikre, at systemet fungerer effektivt som helhed. Det kræver værktøjer og teknikker til at spore agenternes aktiviteter og interaktioner. Det kan for eksempel være værktøjer til logning og overvågning, visualiseringsværktøjer og præstationsmålinger.

Når en bruger f.eks. skal have booket en rejse, kan du have et dashboard, der viser hver agents status, brugerens præferencer og begrænsninger samt interaktionerne mellem agenterne. Dashboardet kan vise brugerens rejsedatoer, de flyrejser, flyagenten anbefaler, de hoteller, hotelagenten anbefaler, og de lejebiler, biludlejningsagenten anbefaler. Det giver et klart overblik over, hvordan agenterne interagerer med hinanden, og om brugerens præferencer og begrænsninger bliver overholdt.

Lad os se nærmere på hvert af disse aspekter.

- **Værktøjer til logning og overvågning**: Du bør logge hver handling, som en agent udfører. En logpost kan indeholde oplysninger om, hvilken agent der udførte handlingen, hvilken handling der blev udført, hvornår den blev udført, og hvad resultatet var. Disse oplysninger kan derefter bruges til fejlfinding, optimering m.m.

- **Visualiseringsværktøjer**: Visualiseringsværktøjer kan hjælpe dig med at se interaktionerne mellem agenterne på en mere intuitiv måde. Du kan f.eks. have en graf, der viser informationsstrømmen mellem agenterne. Det kan hjælpe dig med at identificere flaskehalse, ineffektivitet og andre problemer i systemet.

- **Præstationsmålinger**: Præstationsmålinger kan hjælpe dig med at holde øje med, hvor effektivt systemet med flere agenter fungerer. Du kan f.eks. måle den tid, det tager at fuldføre en opgave, antallet af opgaver, der fuldføres pr. tidsenhed, og nøjagtigheden af agenternes anbefalinger. Disse oplysninger kan hjælpe dig med at finde områder, der kan forbedres, og optimere systemet.

## Mønstre for multiagentsystemer

Lad os se nærmere på nogle konkrete mønstre, vi kan bruge til at skabe apps med flere agenter. Her er nogle interessante mønstre, der er værd at overveje:

### Gruppechat

Dette mønster er nyttigt, når du vil oprette en gruppechatapplikation, hvor flere agenter kan kommunikere med hinanden. Typiske anvendelsestilfælde omfatter teamsamarbejde, kundesupport og sociale netværk.

I dette mønster repræsenterer hver agent en bruger i gruppechatten, og beskeder udveksles mellem agenterne ved hjælp af en beskedprotokol. Agenterne kan sende beskeder til gruppechatten, modtage beskeder fra gruppechatten og svare på beskeder fra andre agenter.

Dette mønster kan implementeres med en centraliseret arkitektur, hvor alle beskeder sendes via en central server, eller med en decentraliseret arkitektur, hvor beskeder udveksles direkte.

![Gruppechat](../../../translated_images/da/multi-agent-group-chat.ec10f4cde556babd.webp)

### Overdragelse

Dette mønster er nyttigt, når du vil oprette en applikation, hvor flere agenter kan overdrage opgaver til hinanden.

Typiske anvendelsestilfælde for dette mønster omfatter kundesupport, opgavestyring og automatisering af arbejdsgange.

I dette mønster repræsenterer hver agent en opgave eller et trin i en arbejdsgang, og agenterne kan overdrage opgaver til andre agenter ud fra foruddefinerede regler.

![Overdragelse](../../../translated_images/da/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kollaborativ filtrering

Dette mønster er nyttigt, når du vil oprette en applikation, hvor flere agenter kan samarbejde om at give brugerne anbefalinger.

Det kan være en fordel at lade flere agenter samarbejde, fordi hver agent kan have forskellig ekspertise og bidrage til anbefalingsprocessen på forskellige måder.

Lad os tage et eksempel, hvor en bruger ønsker en anbefaling af den bedste aktie at købe på aktiemarkedet.

- **Brancheekspert**:. Én agent kunne være ekspert inden for en bestemt branche.
- **Teknisk analyse**: En anden agent kunne være ekspert i teknisk analyse.
- **Fundamental analyse**: og endnu en agent kunne være ekspert i fundamental analyse. Ved at samarbejde kan agenterne give brugeren en mere omfattende anbefaling.

![Anbefaling](../../../translated_images/da/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenarie: Refusionsproces

Forestil dig et scenarie, hvor en kunde forsøger at få refunderet et produkt. Der kan være en hel del agenter involveret i processen, men lad os inddele dem i agenter, der er specifikke for denne proces, og generelle agenter, der kan bruges i andre processer.

**Agenter, der er specifikke for refusionsprocessen**:

Her er nogle agenter, der kan være involveret i refusionsprocessen:

- **Kundeagent**: Denne agent repræsenterer kunden og er ansvarlig for at starte refusionsprocessen.
- **Sælgeragent**: Denne agent repræsenterer sælgeren og er ansvarlig for at behandle refusionen.
- **Betalingsagent**: Denne agent repræsenterer betalingsprocessen og er ansvarlig for at refundere kundens betaling.
- **Løsningsagent**: Denne agent repræsenterer løsningsprocessen og er ansvarlig for at løse eventuelle problemer, der opstår under refusionsprocessen.
- **Overholdelsesagent**: Denne agent repræsenterer overholdelsesprocessen og er ansvarlig for at sikre, at refusionsprocessen overholder regler og politikker.

**Generelle agenter**:

Disse agenter kan bruges af andre dele af din virksomhed.

- **Forsendelsesagent**: Denne agent repræsenterer forsendelsesprocessen og er ansvarlig for at sende produktet tilbage til sælgeren. Denne agent kan bruges både i refusionsprocessen og til almindelig forsendelse af et produkt, f.eks. i forbindelse med et køb.
- **Feedbackagent**: Denne agent repræsenterer feedbackprocessen og er ansvarlig for at indsamle feedback fra kunden. Feedback kan indsamles når som helst, ikke kun under refusionsprocessen.
- **Eskaleringsagent**: Denne agent repræsenterer eskaleringsprocessen og er ansvarlig for at eskalere problemer til et højere supportniveau. Du kan bruge denne type agent i enhver proces, hvor et problem skal eskaleres.
- **Notifikationsagent**: Denne agent repræsenterer notifikationsprocessen og er ansvarlig for at sende meddelelser til kunden på forskellige stadier af refusionsprocessen.
- **Analyseagent**: Denne agent repræsenterer analyseprocessen og er ansvarlig for at analysere data relateret til refusionsprocessen.
- **Revisionsagent**: Denne agent repræsenterer revisionsprocessen og er ansvarlig for at revidere refusionsprocessen for at sikre, at den udføres korrekt.
- **Rapporteringsagent**: Denne agent repræsenterer rapporteringsprocessen og er ansvarlig for at udarbejde rapporter om refusionsprocessen.
- **Vidensagent**: Denne agent repræsenterer vidensprocessen og er ansvarlig for at vedligeholde en vidensbase med oplysninger relateret til refusionsprocessen. Denne agent kan have viden om både refusioner og andre dele af din virksomhed.
- **Sikkerhedsagent**: Denne agent repræsenterer sikkerhedsprocessen og er ansvarlig for at sikre refusionsprocessens sikkerhed.
- **Kvalitetsagent**: Denne agent repræsenterer kvalitetsprocessen og er ansvarlig for at sikre kvaliteten af refusionsprocessen.

Tidligere har vi nævnt en hel del agenter, både dem, der er specifikke for refusionsprocessen, og de generelle agenter, der kan bruges i andre dele af din virksomhed. Forhåbentlig giver det dig en idé om, hvordan du kan beslutte, hvilke agenter du skal bruge i dit multiagentsystem.

## Opgave

Design et multiagentsystem til en kundesupportproces. Identificér de agenter, der indgår i processen, deres roller og ansvarsområder, og hvordan de interagerer med hinanden. Overvej både agenter, der er specifikke for kundesupportprocessen, og generelle agenter, der kan bruges andre steder i din virksomhed.

> Tænk dig om, før du læser den følgende løsning. Du har måske brug for flere agenter, end du tror.

> TIP: Tænk over de forskellige faser i kundesupportprocessen, og overvej også, hvilke agenter der er nødvendige for ethvert system.

## Løsning

[Løsning](./solution/solution.md)

## Videnstest

### Spørgsmål 1

Hvilket scenarie egner sig bedst til et multiagentsystem?

- [ ] A1: En supportbot besvarer almindelige spørgsmål ved hjælp af én vidensbase og et lille udvalg af værktøjer.
- [ ] A2: En refusionsproces kræver separate roller for svindel, betaling og compliance, hver med sine egne værktøjer, og resultaterne skal koordineres.
- [ ] A3: Den samme enkle klassificeringsanmodning modtages tusindvis af gange i timen.

### Spørgsmål 2

Hvornår er en enkelt agent normalt det bedste valg?

- [ ] A1: Opgaven kan håndteres med ét sæt instruktioner og værktøjer uden overdragelser til specialister.
- [ ] A2: Agenten har adgang til mere end ét værktøj.
- [ ] A3: Arbejdsgangen kræver separate roller med forskellige tilladelser og uafhængige revisionsspor.

[Quizløsning](./solution/solution-quiz.md)

## Opsummering

I denne lektion har vi set på designmønstret med flere agenter, herunder de scenarier, hvor flere agenter er relevante, fordelene ved at bruge flere agenter frem for én enkelt agent, byggestenene i implementeringen af designmønstret med flere agenter, og hvordan du får indsigt i, hvordan de forskellige agenter interagerer med hinanden.

### Har du flere spørgsmål om designmønstret med flere agenter?

Slut dig til [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre, der lærer om emnet, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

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