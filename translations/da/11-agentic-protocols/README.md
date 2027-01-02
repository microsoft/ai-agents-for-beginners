# Brug af agentiske protokoller (MCP, A2A og NLWeb)

[![Agentiske protokoller](../../../translated_images/da/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

I takt med at brugen af AI-agenter vokser, vokser også behovet for protokoller, der sikrer standardisering og understøtter åben innovation. I denne lektion gennemgår vi 3 protokoller, der søger at imødekomme dette behov – Model Context Protocol (MCP), Agent to Agent (A2A) og Natural Language Web (NLWeb).

## Introduktion

I denne lektion gennemgår vi:

• Hvordan **MCP** giver AI-agenter adgang til eksterne værktøjer og data, så de kan løse brugeropgaver.

• Hvordan **A2A** muliggør kommunikation og samarbejde mellem forskellige AI-agenter.

• Hvordan **NLWeb** bringer grænseflader med naturligt sprog til ethvert websted, så AI-agenter kan finde og interagere med indholdet.

## Læringsmål

• **Identificere** kerneformålet med og fordelene ved MCP, A2A og NLWeb i forbindelse med AI-agenter.

• **Forklare** hvordan hver protokol faciliterer kommunikation og interaktion mellem LLM'er, værktøjer og andre agenter.

• **Genkende** de særskilte roller, som hver protokol spiller i opbygningen af komplekse agentiske systemer.

## Model Context Protocol

Det **Model Context Protocol (MCP)** er en åben standard, der giver applikationer en standardiseret måde at levere kontekst og værktøjer til LLM'er på. Det giver en "universel adapter" til forskellige datakilder og værktøjer, som AI-agenter kan oprette forbindelse til på en ensartet måde.

Lad os se på MCP's komponenter, fordelene sammenlignet med direkte brug af API'er samt et eksempel på, hvordan AI-agenter kan bruge en MCP-server.

### MCP's kernekomponenter

MCP fungerer efter en **klient-server-arkitektur** og består af følgende kernekomponenter:

• **Værter** er LLM-applikationer (for eksempel en kodeeditor som VSCode) der starter forbindelserne til en MCP-server.

• **Klienter** er komponenter i værtsapplikationen, der opretholder en-til-en-forbindelser med servere.

• **Servere** er letvægtsprogrammer, der stiller specifikke funktioner til rådighed.

Protokollen indeholder tre grundlæggende primitiver, som er funktionerne i en MCP-server:

• **Værktøjer**: Dette er enkeltstående handlinger eller funktioner, som en AI-agent kan kalde for at udføre en handling. En vejrtjeneste kan for eksempel stille et værktøj til "hent vejret" til rådighed, eller en e-handelsserver kan stille et værktøj til "køb produkt" til rådighed. MCP-servere annoncerer hvert værktøjs navn, beskrivelse og input-/outputskema i deres oversigt over funktioner.

• **Ressourcer**: Dette er skrivebeskyttede dataelementer eller dokumenter, som en MCP-server kan levere, og som klienter kan hente efter behov. Eksempler omfatter filindhold, databaseposter eller logfiler. Ressourcer kan være tekst (som kode eller JSON) eller binære data (som billeder eller PDF'er).

• **Prompter**: Dette er foruddefinerede skabeloner, der indeholder forslag til prompter og gør mere komplekse arbejdsgange mulige.

### Fordele ved MCP

MCP giver AI-agenter betydelige fordele:

• **Dynamisk opdagelse af værktøjer**: Agenter kan dynamisk modtage en liste over tilgængelige værktøjer fra en server sammen med beskrivelser af, hvad de gør. Dette står i kontrast til traditionelle API'er, hvor integrationer ofte skal kodes statisk, så enhver ændring af en API kræver kodeopdateringer. MCP tilbyder en tilgang, hvor man "integrerer én gang", hvilket giver større tilpasningsevne.

• **Interoperabilitet på tværs af LLM'er**: MCP fungerer på tværs af forskellige LLM'er og giver fleksibilitet til at skifte kernemodeller for at afprøve, om de præsterer bedre.

• **Standardiseret sikkerhed**: MCP indeholder en standardiseret godkendelsesmetode, der gør det lettere at skalere, når der tilføjes adgang til flere MCP-servere. Det er enklere end at administrere forskellige nøgler og godkendelsestyper til forskellige traditionelle API'er.

### MCP-eksempel

![MCP-diagram](../../../translated_images/da/mcp-diagram.e4ca1cbd551444a1.webp)

Forestil dig, at en bruger vil bestille en flyrejse ved hjælp af en AI-assistent, der drives af MCP.

1. **Forbindelse**: AI-assistenten (MCP-klienten) opretter forbindelse til en MCP-server, der stilles til rådighed af et flyselskab.

2. **Opdagelse af værktøjer**: Klienten spørger flyselskabets MCP-server: "Hvilke værktøjer har I til rådighed?" Serveren svarer med værktøjer som "søg efter flyrejser" og "bestil flyrejser".

3. **Kald af værktøj**: Derefter beder du AI-assistenten: "Find en flyrejse fra Portland til Honolulu." AI-assistenten bruger sin LLM til at finde ud af, at den skal kalde værktøjet "søg efter flyrejser", og sender de relevante parametre (afrejseby, destination) til MCP-serveren.

4. **Udførelse og svar**: MCP-serveren fungerer som en wrapper og foretager det faktiske kald til flyselskabets interne booking-API. Derefter modtager den flyoplysningerne (f.eks. JSON-data) og sender dem tilbage til AI-assistenten.

5. **Yderligere interaktion**: AI-assistenten viser flymulighederne. Når du har valgt en flyrejse, kan assistenten kalde værktøjet "bestil flyrejse" på den samme MCP-server og dermed gennemføre bestillingen.

## Agent-til-agent-protokol (A2A)

Mens MCP fokuserer på at forbinde LLM'er med værktøjer, tager **Agent-to-Agent (A2A) protokollen** det et skridt videre ved at muliggøre kommunikation og samarbejde mellem forskellige AI-agenter. A2A forbinder AI-agenter på tværs af forskellige organisationer, miljøer og teknologistakke, så de kan løse en fælles opgave.

Vi ser på A2A's komponenter og fordele samt et eksempel på, hvordan den kan bruges i vores rejseapplikation.

Den [travel-agent-notebook](./code_samples/11-a2a-agent-framework.ipynb) sender meddelelser mellem agenter i én Python-proces. Den bruger [standardopsætningen til kurset](../00-course-setup/README.md), ikke en A2A-klient eller -server.

Hvis du i stedet vil oprette forbindelse til en ekstern A2A-agent, skal du installere de [valgfri A2A-afhængigheder](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) i det samme miljø. Kør følgende fra roden af repository'et `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Dette installerer Microsofts forhåndsvisnings- `agent-framework-a2a` adapter og det kompatible `a2a-sdk` protokolbibliotek. Se [Opret forbindelse til en A2A-agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) for et eksempel på en klient.

### A2A's kernekomponenter

A2A fokuserer på at muliggøre kommunikation mellem agenter, så de kan samarbejde om at løse en delopgave for brugeren. Hver komponent i protokollen bidrager til dette:

#### Agentkort

Ligesom en MCP-server deler en liste over værktøjer, indeholder et agentkort:
- Agentens navn.
- En **beskrivelse af de generelle opgaver** den udfører.
- En **liste over specifikke færdigheder** med beskrivelser, der hjælper andre agenter (eller endda menneskelige brugere) med at forstå, hvornår og hvorfor de vil bruge agenten.
- Agentens **aktuelle endpoint-URL** samt agentens
- version **og** funktioner **såsom streaming af svar og pushmeddelelser.** af agenten.

#### Agentudfører

Agentudføreren har ansvaret for at **videregive konteksten fra brugerens chat til den eksterne agent**, Den eksterne agent har brug for dette for at forstå den opgave, der skal løses. På en A2A-server bruger en agent sin egen store sprogmodel (LLM) til at analysere indgående anmodninger og udføre opgaver ved hjælp af sine egne interne værktøjer.

#### Artefakt

Når en ekstern agent har udført den ønskede opgave, oprettes resultatet som et artefakt. Et artefakt **indeholder resultatet af agentens arbejde**, en **beskrivelse af det udførte**, og den **tekstlige kontekst** der sendes gennem protokollen. Når artefaktet er sendt, lukkes forbindelsen til den eksterne agent, indtil der igen er brug for den.

#### Hændelseskø

Denne komponent bruges til at **håndtere opdateringer og videresende meddelelser**. Den er særligt vigtig i produktionsmiljøer for agentiske systemer, så forbindelsen mellem agenter ikke lukkes, før en opgave er fuldført – især når det kan tage lang tid at fuldføre den.

### Fordele ved A2A

• **Styrket samarbejde**: Det gør det muligt for agenter fra forskellige leverandører og platforme at interagere, dele kontekst og samarbejde, hvilket muliggør problemfri automatisering på tværs af systemer, der traditionelt ikke har været forbundet.

• **Fleksibelt valg af model**: Hver A2A-agent kan selv vælge, hvilken LLM den bruger til at behandle sine anmodninger, så man kan vælge optimerede eller finjusterede modeller til hver agent. Det adskiller sig fra nogle MCP-scenarier, hvor der bruges én enkelt LLM-forbindelse.

• **Indbygget godkendelse**: Godkendelse er integreret direkte i A2A-protokollen, hvilket giver en robust sikkerhedsramme for interaktioner mellem agenter.

### A2A-eksempel

![A2A-diagram](../../../translated_images/da/A2A-Diagram.8666928d648acc26.webp)

Lad os udvide vores scenarie om rejsebestilling, men denne gang med A2A.

1. **Brugeranmodning til flere agenter**: En bruger interagerer med en A2A-klient af typen "Travel Agent"/– måske ved at sige: "Bestil en hel rejse til Honolulu i næste uge, inklusive fly, hotel og lejebil".

2. **Koordinering udført af Travel Agent**: Travel Agent modtager denne komplekse anmodning. Den bruger sin LLM til at ræsonnere over opgaven og afgøre, at den skal interagere med andre specialiserede agenter.

3. **Kommunikation mellem agenter**: Travel Agent bruger derefter A2A-protokollen til at oprette forbindelse til underordnede agenter, såsom en "Airline Agent", en "Hotel Agent" og en "Car Rental Agent", der er oprettet af forskellige virksomheder.

4. **Udførelse af uddelegerede opgaver**: Travel Agent sender specifikke opgaver til disse specialiserede agenter (f.eks. "Find fly til Honolulu", "Bestil et hotel", "Lej en bil"). Hver af disse specialiserede agenter kører sine egne LLM'er og bruger sine egne værktøjer (som selv kan være MCP-servere), og udfører sin specifikke del af bestillingen.

5. **Samlet svar**: Når alle de underordnede agenter har fuldført deres opgaver, samler Travel Agent resultaterne (flyoplysninger, hotelbekræftelse, biludlejning) og sender et samlet svar i chatformat tilbage til brugeren.

## Web med naturligt sprog (NLWeb)

Websteder har længe været den primære måde, hvorpå brugere får adgang til oplysninger og data på internettet.

Lad os se på de forskellige komponenter i NLWeb, fordelene ved NLWeb og et eksempel på, hvordan NLWeb fungerer, ved at se på vores rejseapplikation.

### NLWeb-komponenter

- **NLWeb-applikation (Kernetjenestens kode)**: Systemet, der behandler spørgsmål på naturligt sprog. Det forbinder platformens forskellige dele for at skabe svar. Du kan betragte det som **motoren, der driver funktionerne til naturligt sprog** på et websted.

- **NLWeb-protokol**: Dette er et **grundlæggende regelsæt for interaktion på naturligt sprog** med et websted. Den sender svar tilbage i JSON-format (ofte ved hjælp af Schema.org). Formålet er at skabe et enkelt grundlag for "AI-webbet", ligesom HTML gjorde det muligt at dele dokumenter online.

- **MCP-server (Model Context Protocol-endpoint)**: Hver NLWeb-opsætning fungerer også som en **MCP-server**. Det betyder, at den kan **dele værktøjer (som en "spørg"-metode) og data** med andre AI-systemer. I praksis gør det webstedets indhold og funktioner tilgængelige for AI-agenter, så webstedet kan blive en del af det bredere "agentøkosystem".

- **Indlejringsmodeller**: Disse modeller bruges til at **omdanne webstedets indhold til numeriske repræsentationer, der kaldes vektorer** (indlejringer). Vektorerne indfanger betydning på en måde, som computere kan sammenligne og søge i. De lagres i en særlig database, og brugerne kan vælge, hvilken indlejringsmodel de vil bruge.

- **Vektordatabase (Hentningsmekanisme)**: Denne database **lagrer indlejringer af webstedets indhold**. Når nogen stiller et spørgsmål, søger NLWeb hurtigt i vektordatabasen efter de mest relevante oplysninger. Den giver en hurtig liste over mulige svar, sorteret efter lighed. NLWeb fungerer med forskellige vektorlagerløsninger, såsom Qdrant, Snowflake, Milvus, Azure AI Search og Elasticsearch.

### NLWeb i praksis

![NLWeb](../../../translated_images/da/nlweb-diagram.c1e2390b310e5fe4.webp)

Forestil dig igen vores rejsebestillingswebsted, men denne gang drevet af NLWeb.

1. **Indlæsning af data**: Rejsewebstedets eksisterende produktkataloger (f.eks. flyoversigter, hotelbeskrivelser, rejsepakker) formateres ved hjælp af Schema.org eller indlæses via RSS-feeds. NLWeb's værktøjer indlæser disse strukturerede data, opretter indlejringer og lagrer dem i en lokal eller ekstern vektordatabase.

2. **Forespørgsel på naturligt sprog (Menneske)**: En bruger besøger webstedet og skriver i stedet for at navigere gennem menuer følgende i en chatgrænseflade: "Find et familievenligt hotel i Honolulu med swimmingpool til næste uge".

3. **NLWeb-behandling**: NLWeb-applikationen modtager denne forespørgsel. Den sender forespørgslen til en LLM for at forstå den og søger samtidig i sin vektordatabase efter relevante hoteloversigter.

4. **Præcise resultater**: LLM'en hjælper med at fortolke søgeresultaterne fra databasen, identificere de bedste match ud fra kriterierne "familievenlig", "swimmingpool" og "Honolulu" og derefter formulere et svar på naturligt sprog. Det er afgørende, at svaret henviser til faktiske hoteller fra webstedets katalog og undgår opdigtede oplysninger.

5. **Interaktion med AI-agent**: Da NLWeb fungerer som en MCP-server, kan en ekstern AI-rejseagent også oprette forbindelse til dette websteds NLWeb-instans. AI-agenten kan derefter bruge `ask` MCP-metoden til at forespørge direkte på webstedet: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-instansen behandler forespørgslen ved hjælp af sin database med restaurantoplysninger (hvis de er indlæst), og returnerer et struktureret JSON-svar.

### Har du flere spørgsmål om MCP/A2A/NLWeb?

Bliv en del af [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Ressourcer

- [MCP for begyndere](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP-værktøjer](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrer til MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repo](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Forrige lektion

[AI-agenter i produktion](../10-ai-agents-production/README.md)

## Næste lektion

[Kontekstteknik for AI-agenter](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->