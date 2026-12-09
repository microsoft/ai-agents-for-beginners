# Brug af agentiske protokoller (MCP, A2A og NLWeb)

[![Agentiske protokoller](../../../translated_images/da/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

Efterhånden som brugen af AI-agenter vokser, stiger behovet for protokoller, der sikrer standardisering og sikkerhed samt understøtter åben innovation. I denne lektion gennemgår vi 3 protokoller, der har til formål at imødekomme dette behov – Model Context Protocol (MCP), Agent to Agent (A2A) og Natural Language Web (NLWeb).

## Introduktion

I denne lektion gennemgår vi:

• Hvordan **MCP** giver AI-agenter adgang til eksterne værktøjer og data, så de kan udføre brugeropgaver.

•  Hvordan **A2A** muliggør kommunikation og samarbejde mellem forskellige AI-agenter.

• Hvordan **NLWeb** bringer grænseflader med naturligt sprog til alle websteder, så AI-agenter kan finde og interagere med indholdet.

## Læringsmål

• **Identificere** MCP's, A2A's og NLWebs grundlæggende formål og fordele i forbindelse med AI-agenter.

• **Forklare**, hvordan hver protokol fremmer kommunikation og interaktion mellem LLM'er, værktøjer og andre agenter.

• **Genkende** de forskellige roller, hver protokol spiller i opbygningen af komplekse agentiske systemer.

## Model Context Protocol

**Model Context Protocol (MCP)** er en åben standard, der giver applikationer en standardiseret måde at levere kontekst og værktøjer til LLM'er på. Dette muliggør en "universel adapter" til forskellige datakilder og værktøjer, som AI-agenter kan oprette forbindelse til på en ensartet måde.

Lad os se på MCP's komponenter, fordelene sammenlignet med direkte brug af API'er og et eksempel på, hvordan AI-agenter kan bruge en MCP-server.

### MCP's kernekomponenter

MCP fungerer efter en **klient-server-arkitektur**, og kernekomponenterne er:

• **Værter** er LLM-applikationer (for eksempel et kodeeditorprogram som VSCode), der starter forbindelserne til en MCP-server.

• **Klienter** er komponenter i værtsapplikationen, der opretholder en-til-en-forbindelser med servere.

• **Servere** er letvægtsprogrammer, der stiller specifikke funktioner til rådighed.

Protokollen indeholder tre grundlæggende primitiver, som er en MCP-servers funktioner:

• **Værktøjer**: Dette er enkeltstående handlinger eller funktioner, som en AI-agent kan kalde for at udføre en handling. En vejrtjeneste kan for eksempel stille et værktøj til rådighed til at "hente vejret", eller en e-handelsserver kan stille et værktøj til rådighed til at "købe produkt". MCP-servere annoncerer hvert værktøjs navn, beskrivelse og input-/outputskema i deres funktionsoversigt.

• **Ressourcer**: Dette er skrivebeskyttede dataelementer eller dokumenter, som en MCP-server kan levere, og som klienter kan hente efter behov. Eksempler omfatter filindhold, databaseposter eller logfiler. Ressourcer kan være tekst (som kode eller JSON) eller binære data (som billeder eller PDF-filer).

• **Prompts**: Dette er foruddefinerede skabeloner, der giver forslag til prompts og muliggør mere komplekse arbejdsgange.

### Fordele ved MCP

MCP giver betydelige fordele for AI-agenter:

• **Dynamisk værktøjsopdagelse**: Agenter kan dynamisk modtage en liste over tilgængelige værktøjer fra en server sammen med beskrivelser af, hvad de gør. Dette står i kontrast til traditionelle API'er, som ofte kræver statisk kodning af integrationer, hvilket betyder, at enhver API-ændring nødvendiggør kodeopdateringer. MCP tilbyder en tilgang, hvor man "integrerer én gang", hvilket giver større tilpasningsevne.

• **Interoperabilitet på tværs af LLM'er**: MCP fungerer på tværs af forskellige LLM'er og giver fleksibilitet til at skifte kernemodeller for at vurdere, om de yder bedre.

• **Standardiseret sikkerhed**: MCP omfatter en standardgodkendelsesmetode, der gør det lettere at skalere, når der tilføjes adgang til flere MCP-servere. Dette er enklere end at administrere forskellige nøgler og godkendelsestyper til forskellige traditionelle API'er.

### MCP-eksempel

![MCP-diagram](../../../translated_images/da/mcp-diagram.e4ca1cbd551444a1.webp)

Forestil dig, at en bruger vil bestille en flyrejse ved hjælp af en AI-assistent, der er drevet af MCP.

1. **Oprettelse af forbindelse**: AI-assistenten (MCP-klienten) opretter forbindelse til en MCP-server, som et flyselskab stiller til rådighed.

2. **Værktøjsopdagelse**: Klienten spørger flyselskabets MCP-server: "Hvilke værktøjer har I til rådighed?" Serveren svarer med værktøjer som "søg efter flyrejser" og "bestil flyrejser".

3. **Kald af værktøj**: Derefter beder du AI-assistenten: "Søg efter en flyrejse fra Portland til Honolulu." AI-assistenten bruger sin LLM til at identificere, at den skal kalde værktøjet "søg efter flyrejser", og sender de relevante parametre (afrejsested, destination) til MCP-serveren.

4. **Udførelse og svar**: MCP-serveren fungerer som et omslag og foretager det egentlige kald til flyselskabets interne booking-API. Derefter modtager den flyoplysningerne (f.eks. JSON-data) og sender dem tilbage til AI-assistenten.

5. **Yderligere interaktion**: AI-assistenten viser flymulighederne. Når du har valgt en flyrejse, kan assistenten kalde værktøjet "bestil flyrejse" på den samme MCP-server og gennemføre bestillingen.

## Agent-to-Agent Protocol (A2A)

Mens MCP fokuserer på at forbinde LLM'er med værktøjer, går **Agent-to-Agent-protokollen (A2A)** et skridt videre ved at muliggøre kommunikation og samarbejde mellem forskellige AI-agenter. A2A forbinder AI-agenter på tværs af forskellige organisationer, miljøer og teknologistakke, så de kan udføre en fælles opgave.

Vi gennemgår A2A's komponenter og fordele samt et eksempel på, hvordan den kan anvendes i vores rejseapplikation.

[Rejseagentens notesbog](./code_samples/11-a2a-agent-framework.ipynb) sender meddelelser mellem agenter i én Python-proces. Den bruger [standardopsætningen for kurset](../00-course-setup/README.md), ikke en A2A-klient eller -server.

Hvis du i stedet vil oprette forbindelse til en ekstern A2A-agent, skal du installere de [valgfrie A2A-afhængigheder](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) i det samme miljø. Kør `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt` fra rodmappen i repository'et. Dette installerer Microsofts forhåndsversion af `agent-framework-a2a`-adapteren og det kompatible `a2a-sdk`-protokolbibliotek. Se [Opret forbindelse til en A2A-agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) for at få et eksempel på en klient.

### A2A's kernekomponenter

A2A fokuserer på at muliggøre kommunikation mellem agenter og få dem til at samarbejde om at udføre en delopgave for en bruger. Hver komponent i protokollen bidrager til dette:

#### Agentkort

Ligesom en MCP-server deler en liste over værktøjer, indeholder et agentkort:
- Agentens navn.
- En **beskrivelse af de generelle opgaver**, den udfører.
- En **liste over specifikke færdigheder** med beskrivelser, der hjælper andre agenter (eller endda menneskelige brugere) med at forstå, hvornår og hvorfor de skal kalde den pågældende agent.
- Agentens **aktuelle endpoint-URL**
- Agentens **version** og **funktioner**, såsom streaming af svar og push-meddelelser.

#### Agent Executor

Agent Executor er ansvarlig for at **videregive konteksten fra brugerens chat til den eksterne agent**. Den eksterne agent har brug for denne kontekst for at forstå den opgave, der skal udføres. På en A2A-server bruger en agent sin egen Large Language Model (LLM) til at fortolke indgående anmodninger og udføre opgaver ved hjælp af sine egne interne værktøjer.

#### Artefakt

Når en ekstern agent har udført den anmodede opgave, oprettes dens arbejdsresultat som et artefakt. Et artefakt **indeholder resultatet af agentens arbejde**, en **beskrivelse af det udførte** og den **tekstlige kontekst**, der sendes gennem protokollen. Når artefaktet er sendt, lukkes forbindelsen til den eksterne agent, indtil der igen bliver brug for den.

#### Hændelseskø

Denne komponent bruges til **at håndtere opdateringer og videregive meddelelser**. Den er især vigtig i produktionsmiljøer for agentiske systemer, så forbindelsen mellem agenterne ikke lukkes, før en opgave er udført, især når det kan tage længere tid at fuldføre en opgave.

### Fordele ved A2A

• **Forbedret samarbejde**: Protokollen gør det muligt for agenter fra forskellige leverandører og platforme at interagere, dele kontekst og samarbejde, hvilket fremmer problemfri automatisering på tværs af systemer, der traditionelt ikke har været forbundet.

• **Fleksibilitet i valg af model**: Hver A2A-agent kan selv vælge, hvilken LLM den bruger til at håndtere sine anmodninger, hvilket gør det muligt at optimere eller finjustere modeller for den enkelte agent, i modsætning til én enkelt LLM-forbindelse i nogle MCP-scenarier.

• **Indbygget godkendelse**: Godkendelse er integreret direkte i A2A-protokollen og giver et robust sikkerhedsrammeværk for interaktioner mellem agenter.

### A2A-eksempel

![A2A-diagram](../../../translated_images/da/A2A-Diagram.8666928d648acc26.webp)

Lad os udvide vores scenarie med rejsebestilling, men denne gang bruge A2A.

1. **Brugeranmodning til flere agenter**: En bruger interagerer med en A2A-klient/-agent, der fungerer som "rejseagent", for eksempel ved at sige: "Bestil en hel rejse til Honolulu i næste uge med fly, hotel og lejebil".

2. **Koordinering via rejseagenten**: Rejseagenten modtager denne komplekse anmodning. Den bruger sin LLM til at ræsonnere om opgaven og afgøre, at den skal interagere med andre specialiserede agenter.

3. **Kommunikation mellem agenter**: Rejseagenten bruger derefter A2A-protokollen til at oprette forbindelse til underordnede agenter, f.eks. en "flyselskabsagent", en "hotelagent" og en "biludlejningsagent", som er oprettet af forskellige virksomheder.

4. **Delegeret opgaveudførelse**: Rejseagenten sender specifikke opgaver til disse specialiserede agenter (f.eks. "Find fly til Honolulu", "Bestil et hotel", "Lej en bil"). Hver af disse specialiserede agenter kører deres egne LLM'er og bruger deres egne værktøjer (som selv kan være MCP-servere) til at udføre deres specifikke del af bestillingen.

5. **Samlet svar**: Når alle underordnede agenter har udført deres opgaver, samler rejseagenten resultaterne (flyoplysninger, hotelbekræftelse og biludlejningsbestilling) og sender et omfattende svar i chatformat tilbage til brugeren.

## Natural Language Web (NLWeb)

Websteder har længe været den primære måde, hvorpå brugere får adgang til information og data på internettet.

Lad os se på de forskellige NLWeb-komponenter, fordelene ved NLWeb og et eksempel på, hvordan vores NLWeb fungerer, ved at se på vores rejseapplikation.

### NLWeb-komponenter

- **NLWeb-applikation (central tjenestekode)**: Systemet, der behandler spørgsmål på naturligt sprog. Det forbinder platformens forskellige dele for at skabe svar. Du kan betragte det som **motoren, der driver et websteds funktioner til naturligt sprog**.

- **NLWeb-protokol**: Dette er et **grundlæggende sæt regler for interaktion med et websted på naturligt sprog**. Den sender svar tilbage i JSON-format (ofte med Schema.org). Formålet er at skabe et enkelt fundament for "AI-webbet", ligesom HTML gjorde det muligt at dele dokumenter online.

- **MCP-server (Model Context Protocol-endpoint)**: Hver NLWeb-opsætning fungerer også som en **MCP-server**. Det betyder, at den kan **dele værktøjer (såsom en "ask"-metode) og data** med andre AI-systemer. I praksis gør dette webstedets indhold og funktioner tilgængelige for AI-agenter, så webstedet kan blive en del af det bredere "agentøkosystem".

- **Indlejringsmodeller**: Disse modeller bruges til at **konvertere webstedsindhold til numeriske repræsentationer kaldet vektorer** (indlejringer). Disse vektorer indfanger betydning på en måde, som computere kan sammenligne og søge i. De gemmes i en særlig database, og brugerne kan vælge, hvilken indlejringsmodel de vil bruge.

- **Vektordatabase (hentningsmekanisme)**: Denne database **gemmer indlejringerne af webstedets indhold**. Når nogen stiller et spørgsmål, tjekker NLWeb vektordatabasen for hurtigt at finde de mest relevante oplysninger. Den giver en hurtig liste over mulige svar, sorteret efter lighed. NLWeb fungerer med forskellige systemer til vektorlagring, såsom Qdrant, Snowflake, Milvus, Azure AI Search og Elasticsearch.

### NLWeb med et eksempel

![NLWeb](../../../translated_images/da/nlweb-diagram.c1e2390b310e5fe4.webp)

Forestil dig igen vores websted til rejsebestilling, men denne gang er det drevet af NLWeb.

1. **Dataindlæsning**: Rejsewebstedets eksisterende produktkataloger (f.eks. flyoversigter, hotelbeskrivelser og turpakker) formateres med Schema.org eller indlæses via RSS-feeds. NLWebs værktøjer indlæser disse strukturerede data, opretter indlejringer og gemmer dem i en lokal eller ekstern vektordatabase.

2. **Forespørgsel på naturligt sprog (menneske)**: En bruger besøger webstedet og skriver i stedet for at navigere gennem menuer følgende i en chatgrænseflade: "Find et familievenligt hotel i Honolulu med pool til næste uge".

3. **NLWeb-behandling**: NLWeb-applikationen modtager denne forespørgsel. Den sender forespørgslen til en LLM til fortolkning og søger samtidig i sin vektordatabase efter relevante hoteloversigter.

4. **Præcise resultater**: LLM'en hjælper med at fortolke søgeresultaterne fra databasen, identificere de bedste match ud fra kriterierne "familievenligt", "pool" og "Honolulu" og derefter formulere et svar på naturligt sprog. Vigtigst af alt henviser svaret til faktiske hoteller fra webstedets katalog, så opdigtede oplysninger undgås.

5. **Interaktion med AI-agent**: Da NLWeb fungerer som en MCP-server, kan en ekstern AI-rejseagent også oprette forbindelse til dette websteds NLWeb-instans. AI-agenten kan derefter bruge MCP-metoden `ask` til at forespørge direkte på webstedet: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-instansen behandler forespørgslen ved hjælp af sin database med restaurantoplysninger (hvis den er indlæst) og returnerer et struktureret JSON-svar.

### Har du flere spørgsmål om MCP/A2A/NLWeb?

Bliv medlem af [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i åbne spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Ressourcer

- [MCP for begyndere](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP-værktøjer](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrér til MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repo](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Forrige lektion

[AI-agenter i produktion](../10-ai-agents-production/README.md)

## Næste lektion

[Kontekstengineering for AI-agenter](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->