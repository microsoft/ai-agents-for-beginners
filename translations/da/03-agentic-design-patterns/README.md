[![Sådan designer du gode AI-agenter](../../../translated_images/da/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_
# Principper for agentisk AI-design

## Introduktion

Der er mange måder at tænke på, når man skal bygge agentiske AI-systemer. Da tvetydighed er et kendetegn og ikke en fejl ved generativ AI, kan det nogle gange være svært for ingeniører at finde ud af, hvor de overhovedet skal begynde. Vi har udarbejdet et sæt menneskecentrerede UX-designprincipper, der skal hjælpe udviklere med at bygge kundecentrerede agentbaserede systemer, som løser deres forretningsbehov. Disse designprincipper er ikke en foreskrivende arkitektur, men snarere et udgangspunkt for teams, der definerer og udvikler agentoplevelser.

Generelt bør agenter:

- Udvide og styrke menneskers evner (brainstorming, problemløsning, automatisering osv.)
- Udfylde videnshuller (hjælpe mig med hurtigt at sætte mig ind i fagområder, oversættelse osv.)
- Fremme og understøtte samarbejde på de måder, vi som enkeltpersoner foretrækker at arbejde sammen med andre på
- Gøre os til bedre udgaver af os selv (f.eks. livscoach/opgavemester, der hjælper os med at lære følelsesregulering og mindfulness, opbygge modstandskraft osv.)

## Denne lektion gennemgår

- Hvad de agentiske designprincipper er
- Nogle retningslinjer for, hvordan disse designprincipper kan implementeres
- Eksempler på brug af designprincipperne

## Læringsmål

Når du har gennemført denne lektion, kan du:

1. Forklare, hvad de agentiske designprincipper er
2. Forklare retningslinjerne for brug af de agentiske designprincipper
3. Forstå, hvordan man bygger en agent ved hjælp af de agentiske designprincipper

## De agentiske designprincipper

![Agentiske designprincipper](../../../translated_images/da/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agentens (rum)

Dette er det miljø, agenten opererer i. Disse principper danner grundlag for, hvordan vi designer agenter til at fungere i fysiske og digitale verdener.

- **Forbinde, ikke erstatte** – hjælp med at forbinde mennesker med andre mennesker, begivenheder og brugbar viden for at muliggøre samarbejde og kontakt.
- Agenter hjælper med at forbinde begivenheder, viden og mennesker.
- Agenter bringer mennesker tættere sammen. De er ikke designet til at erstatte eller nedgøre mennesker.
- **Let tilgængelig, men af og til usynlig** – agenten arbejder for det meste i baggrunden og giver os kun et lille vink, når det er relevant og passende.
  - Agenten er let at finde og tilgå for autoriserede brugere på enhver enhed eller platform.
  - Agenten understøtter multimodale input og output (lyd, tale, tekst osv.).
  - Agenten kan uden problemer skifte mellem forgrund og baggrund samt mellem proaktiv og reaktiv tilstand, afhængigt af hvordan den registrerer brugerens behov.
  - Agenten kan fungere usynligt, men dens baggrundsprocesser og samarbejde med andre agenter er gennemsigtige for brugeren og kan styres af brugeren.

### Agentens (tid)

Dette beskriver, hvordan agenten fungerer over tid. Disse principper danner grundlag for, hvordan vi designer agenter, der interagerer med fortiden, nutiden og fremtiden.

- **Fortid**: Reflektere over historikken, der omfatter både tilstand og kontekst.
  - Agenten giver mere relevante resultater baseret på analyse af fyldigere historiske data, der rækker ud over kun begivenheden, personerne eller tilstandene.
  - Agenten skaber forbindelser mellem tidligere begivenheder og reflekterer aktivt over sin hukommelse for at håndtere aktuelle situationer.
- **Nutid**: At give små vink frem for blot at sende notifikationer.
  - Agenten er baseret på en helhedsorienteret tilgang til interaktion med mennesker. Når der sker noget, går agenten videre end en statisk notifikation eller anden fast formalitet. Agenten kan forenkle forløb eller dynamisk generere signaler, der leder brugerens opmærksomhed hen på det rette tidspunkt.
  - Agenten leverer information baseret på den kontekstuelle situation og sociale og kulturelle ændringer og tilpasset brugerens hensigt.
  - Agentinteraktionen kan være gradvis og udvikle sig/og blive mere kompleks for at styrke brugerne på lang sigt.
- **Fremtid**: Tilpasse sig og udvikle sig.
  - Agenten tilpasser sig forskellige enheder, platforme og modaliteter.
  - Agenten tilpasser sig brugeradfærd og tilgængelighedsbehov og kan frit tilpasses.
  - Agenten formes af og udvikler sig gennem løbende brugerinteraktion.

### Agentens (kerne)

Dette er de vigtigste elementer i agentens designkerne.

- **Accepter usikkerhed, men skab tillid**.
  - Det forventes, at agenten til en vis grad er usikker. Usikkerhed er et centralt element i agentdesign.
  - Tillid og gennemsigtighed er grundlæggende lag i agentdesign.
  - Mennesker har kontrol over, hvornår agenten er slået/til eller fra, og agentens status er altid tydeligt synlig.

## Retningslinjer for implementering af disse principper

Når du anvender de foregående designprincipper, skal du følge disse retningslinjer:

1. **Gennemsigtighed**: Oplys brugeren om, at der indgår AI, hvordan den fungerer (herunder tidligere handlinger), og hvordan brugeren kan give feedback og ændre systemet.
2. **Kontrol**: Gør det muligt for brugeren at tilpasse systemet, angive præferencer og personalisere det samt have kontrol over systemet og dets egenskaber (herunder muligheden for at glemme).
3. **Konsistens**: Stræb efter ensartede, multimodale oplevelser på tværs af enheder og slutpunkter. Brug velkendte UI-/UX-elementer, hvor det er muligt (f.eks. et mikrofonikon til stemmeinteraktion) og reducer kundens kognitive belastning så meget som muligt (f.eks. ved at tilstræbe korte svar, visuelle hjælpemidler og indhold under »Læs mere«).

## Sådan designer du en rejseagent ved hjælp af disse principper og retningslinjer

Forestil dig, at du designer en rejseagent. Her er, hvordan du kan gribe brugen af designprincipperne og retningslinjerne an:

1. **Gennemsigtighed** – Fortæl brugeren, at rejseagenten er en AI-baseret agent. Giv nogle grundlæggende instruktioner til, hvordan man kommer i gang (f.eks. en »Hej«-besked og eksempelprompter). Dokumentér dette tydeligt på produktsiden. Vis listen over de prompter, brugeren tidligere har stillet. Gør det tydeligt, hvordan man giver feedback (tommel op og ned, knappen Send feedback osv.). Gør det tydeligt, om agenten har begrænsninger for brug eller emner.
2. **Kontrol** – Sørg for, at det er tydeligt, hvordan brugeren kan ændre agenten, når den er oprettet, f.eks. ved hjælp af systemprompten. Gør det muligt for brugeren at vælge, hvor udførlig agenten skal være, dens skrivestil og eventuelle forbehold for, hvad agenten ikke bør tale om. Giv brugeren mulighed for at se og slette tilknyttede filer eller data, prompter og tidligere samtaler.
3. **Konsistens** – Sørg for, at ikonerne for Del prompt, tilføj en fil eller et foto og tag en person eller noget er standardiserede og genkendelige. Brug papirclipsikonet til at angive filupload/deling med agenten og et billedikon til at angive upload af grafik.

## Eksempelkode

Brug samme CLI-login, Foundry-projekt og modeludrulning som i lektion 01 og 02. Hvis der opstår en fejl med legitimationsoplysninger, skal du kontrollere [tenant, abonnement og projektrettighed](../00-course-setup/README.md#verify-your-setup) før du skifter konto.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Har du flere spørgsmål om designmønstre for agentisk AI?

Bliv medlem af [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Yderligere ressourcer

- <a href="https://openai.com" target="_blank">Praksis for styring af agentiske AI-systemer | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">HAX Toolkit-projektet – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Værktøjskasse til ansvarlig AI</a>

## Forrige lektion

[Udforskning af agentbaserede frameworks](../02-explore-agentic-frameworks/README.md)

## Næste lektion

[Designmønsteret værktøjsbrug](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->