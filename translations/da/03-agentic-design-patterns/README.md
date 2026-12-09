[![Sådan designer du gode AI-agenter](../../../translated_images/da/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_
# Designprincipper for AI-agenter

## Introduktion

Der er mange måder at tænke på, når man skal bygge AI-agentbaserede systemer. Tvetydighed er et kendetegn ved design af generativ AI og ikke en fejl, og derfor kan det nogle gange være svært for ingeniører at finde ud af, hvor de overhovedet skal starte. Vi har udarbejdet et sæt menneskecentrerede UX-designprincipper, der gør det muligt for udviklere at bygge kundeorienterede agentbaserede systemer, som løser deres forretningsbehov. Disse designprincipper er ikke en forskriftsmæssig arkitektur, men snarere et udgangspunkt for teams, der definerer og udvikler agentoplevelser.

Generelt bør agenter:

- Udvide og skalere menneskers evner (brainstorming, problemløsning, automatisering osv.)
- Udfylde videnshuller (hjælpe mig med at komme ajour inden for vidensområder, oversættelse osv.)
- Fremme og understøtte samarbejde på de måder, vi som enkeltpersoner foretrækker at arbejde sammen med andre på
- Gøre os til bedre udgaver af os selv (f.eks. livscoach/opgavemester, hjælpe os med at lære færdigheder inden for følelsesregulering og mindfulness, opbygge modstandsdygtighed osv.)

## Denne lektion dækker

- Hvad designprincipperne for agentbaserede systemer er
- Nogle retningslinjer for implementering af disse designprincipper
- Nogle eksempler på brug af designprincipperne

## Læringsmål

Når du har gennemført denne lektion, vil du kunne:

1. Forklare, hvad designprincipperne for agentbaserede systemer er
2. Forklare retningslinjerne for brug af designprincipperne for agentbaserede systemer
3. Forstå, hvordan man bygger en agent ved hjælp af designprincipperne for agentbaserede systemer

## Designprincipperne for agentbaserede systemer

![Designprincipper for agentbaserede systemer](../../../translated_images/da/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (rum)

Dette er det miljø, agenten arbejder i. Disse principper giver retningslinjer for, hvordan vi designer agenter til at fungere i fysiske og digitale verdener.

- **Forbind, ikke adskil** – hjælp med at forbinde mennesker med andre mennesker, begivenheder og handlingsorienteret viden for at muliggøre samarbejde og forbindelser.
- Agenter hjælper med at forbinde begivenheder, viden og mennesker.
- Agenter bringer mennesker tættere sammen. De er ikke designet til at erstatte eller nedgøre mennesker.
- **Let tilgængelig, men indimellem usynlig** – agenten arbejder for det meste i baggrunden og giver os kun et lille vink, når det er relevant og passende.
  - Agenten er let at finde og tilgængelig for autoriserede brugere på alle enheder og platforme.
  - Agenten understøtter multimodale input og output (lyd, stemme, tekst osv.).
  - Agenten kan skifte problemfrit mellem forgrund og baggrund samt mellem proaktiv og reaktiv funktion, afhængigt af dens registrering af brugerens behov.
  - Agenten kan arbejde i en usynlig form, men dens baggrundsproces og samarbejde med andre agenter er gennemsigtige for brugeren og kan styres af brugeren.

### Agent (tid)

Dette beskriver, hvordan agenten fungerer over tid. Disse principper giver retningslinjer for, hvordan vi designer agenter, der interagerer på tværs af fortid, nutid og fremtid.

- **Fortid**: Reflektere over historikken, der omfatter både tilstand og kontekst.
  - Agenten leverer mere relevante resultater baseret på analyse af rigere historiske data, der omfatter mere end blot begivenheden, personerne eller tilstandene.
  - Agenten skaber forbindelser mellem tidligere begivenheder og reflekterer aktivt over hukommelsen for at engagere sig i aktuelle situationer.
- **Nu**: Give et lille vink i stedet for blot at underrette.
  - Agenten anvender en omfattende tilgang til interaktion med mennesker. Når en begivenhed indtræffer, går agenten videre end en statisk underretning eller anden statisk formalisme. Agenten kan forenkle arbejdsgange eller dynamisk generere signaler, der retter brugerens opmærksomhed mod det rette tidspunkt.
  - Agenten leverer information baseret på den kontekstuelle omgivelse, sociale og kulturelle ændringer og brugerens hensigt.
  - Agentens interaktion kan ske gradvist og udvikle sig/vokse i kompleksitet for at styrke brugerne på lang sigt.
- **Fremtid**: Tilpasse sig og udvikle sig.
  - Agenten tilpasser sig forskellige enheder, platforme og modaliteter.
  - Agenten tilpasser sig brugerens adfærd og tilgængelighedsbehov og kan frit tilpasses.
  - Agenten formes af og udvikler sig gennem løbende brugerinteraktion.

### Agent (kerne)

Dette er de vigtigste elementer i en agents designkerne.

- **Omfavn usikkerhed, men skab tillid**.
  - Det forventes, at agenten er usikker på et vist niveau. Usikkerhed er et centralt element i agentdesign.
  - Tillid og gennemsigtighed er grundlæggende lag i agentdesign.
  - Mennesker bestemmer, hvornår agenten er slået til/fra, og agentens status er tydeligt synlig til enhver tid.

## Retningslinjerne for implementering af disse principper

Når du bruger de foregående designprincipper, skal du følge disse retningslinjer:

1. **Gennemsigtighed**: Oplys brugeren om, at AI indgår, hvordan den fungerer (herunder tidligere handlinger), og hvordan man giver feedback og ændrer systemet.
2. **Kontrol**: Gør det muligt for brugeren at tilpasse og angive præferencer, personalisere og have kontrol over systemet og dets egenskaber (herunder muligheden for at glemme).
3. **Konsistens**: Tilstræb konsistente multimodale oplevelser på tværs af enheder og slutpunkter. Brug velkendte UI/UX-elementer, hvor det er muligt (f.eks. et mikrofonikon til stemmeinteraktion), og reducer kundens kognitive belastning så meget som muligt (f.eks. ved at tilstræbe korte svar, visuelle hjælpemidler og indhold under »Læs mere«).

## Sådan designer du en rejseagent ved hjælp af disse principper og retningslinjer

Forestil dig, at du designer en rejseagent. Her er, hvordan du kan overveje at bruge designprincipperne og retningslinjerne:

1. **Gennemsigtighed** – Fortæl brugeren, at rejseagenten er en AI-understøttet agent. Giv nogle grundlæggende instruktioner til, hvordan man kommer i gang (f.eks. en »Hej«-besked og eksempler på prompts). Beskriv dette tydeligt på produktsiden. Vis listen over prompts, som brugeren tidligere har stillet. Gør det tydeligt, hvordan man giver feedback (tommel op og ned, knappen Send feedback osv.). Beskriv tydeligt, om agenten har begrænsninger for brug eller emner.
2. **Kontrol** – Sørg for, at det er tydeligt, hvordan brugeren kan ændre agenten, efter at den er oprettet, f.eks. ved hjælp af System Prompt. Gør det muligt for brugeren at vælge, hvor detaljeret agenten skal være, dens skrivestil og eventuelle forbehold for, hvad agenten ikke bør tale om. Giv brugeren mulighed for at se og slette tilknyttede filer eller data, prompts og tidligere samtaler.
3. **Konsistens** – Sørg for, at ikonerne for Del prompt, tilføj en fil eller et foto og tag en person eller noget er standardiserede og genkendelige. Brug papirclipsikonet til at angive filoverførsel/-deling med agenten og et billedikon til at angive upload af grafik.

## Eksempelkode

Brug det samme CLI-login, Foundry-projekt og modelinstallation som i lektion 01 og 02. Hvis der opstår en legitimationsfejl, skal du kontrollere [lejer-, abonnements- og projekttilladelsen](../00-course-setup/README.md#verify-your-setup), før du skifter konto.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Har du flere spørgsmål om designmønstre for AI-agenter?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i åbne spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Yderligere ressourcer

- <a href="https://openai.com" target="_blank">Praksis for styring af agentbaserede AI-systemer | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">HAX Toolkit Project – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Værktøjskasse til ansvarlig AI</a>

## Forrige lektion

[Udforskning af agentbaserede frameworks](../02-explore-agentic-frameworks/README.md)

## Næste lektion

[Designmønster for brug af værktøjer](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->