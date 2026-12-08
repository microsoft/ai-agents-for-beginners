# Använda agentiska protokoll (MCP, A2A och NLWeb)

[![Agentiska protokoll](../../../translated_images/sv/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_

I takt med att användningen av AI-agenter ökar, ökar också behovet av protokoll som säkerställer standardisering och säkerhet samt stöder öppen innovation. I den här lektionen går vi igenom tre protokoll som syftar till att möta detta behov – Model Context Protocol (MCP), Agent to Agent (A2A) och Natural Language Web (NLWeb).

## Introduktion

I den här lektionen går vi igenom:

• Hur **MCP** gör det möjligt för AI-agenter att komma åt externa verktyg och data för att slutföra användaruppgifter.

•  Hur **A2A** möjliggör kommunikation och samarbete mellan olika AI-agenter.

• Hur **NLWeb** för in gränssnitt på naturligt språk på alla webbplatser och gör det möjligt för AI-agenter att upptäcka och interagera med innehållet.

## Lärandemål

• **Identifiera** MCP:s, A2A:s och NLWeb:s huvudsakliga syfte och fördelar i samband med AI-agenter.

• **Förklara** hur varje protokoll underlättar kommunikation och interaktion mellan LLM:er, verktyg och andra agenter.

• **Känna igen** de olika roller som varje protokoll har när komplexa agentiska system byggs.

## Model Context Protocol

**Model Context Protocol (MCP)** är en öppen standard som ger ett standardiserat sätt för applikationer att förse LLM:er med kontext och verktyg. Det möjliggör en ”universell adapter” till olika datakällor och verktyg som AI-agenter kan ansluta till på ett enhetligt sätt.

Vi ska titta på MCP:s komponenter, fördelarna jämfört med direkt användning av API:er och ett exempel på hur AI-agenter skulle kunna använda en MCP-server.

### MCP:s kärnkomponenter

MCP använder en **klient-server-arkitektur** och dess kärnkomponenter är:

• **Värdar** är LLM-applikationer (till exempel en kodredigerare som VSCode) som initierar anslutningarna till en MCP-server.

• **Klienter** är komponenter i värdapplikationen som upprätthåller en-till-en-anslutningar till servrar.

• **Servrar** är lättviktiga program som exponerar specifika funktioner.

Protokollet innehåller tre grundläggande primitiver som utgör en MCP-servers funktioner:

• **Verktyg**: Detta är enskilda åtgärder eller funktioner som en AI-agent kan anropa för att utföra en åtgärd. En vädertjänst kan till exempel exponera ett ”hämta väder”-verktyg, eller en e-handelsserver kan exponera ett ”köp produkt”-verktyg. MCP-servrar anger varje verktygs namn, beskrivning och in-/utdataschema i listan över deras funktioner.

• **Resurser**: Detta är skrivskyddade dataobjekt eller dokument som en MCP-server kan tillhandahålla och som klienter kan hämta vid behov. Exempel är filinnehåll, databasposter eller loggfiler. Resurser kan vara text (som kod eller JSON) eller binärdata (som bilder eller PDF-filer).

• **Promptar**: Detta är fördefinierade mallar med förslag på promptar som möjliggör mer komplexa arbetsflöden.

### Fördelar med MCP

MCP erbjuder betydande fördelar för AI-agenter:

• **Dynamisk upptäckt av verktyg**: Agenter kan dynamiskt ta emot en lista över tillgängliga verktyg från en server, tillsammans med beskrivningar av vad de gör. Detta skiljer sig från traditionella API:er, som ofta kräver statisk kodning för integreringar, vilket innebär att alla API-ändringar kräver koduppdateringar. MCP erbjuder ett tillvägagångssätt där man ”integrerar en gång”, vilket ger större anpassningsförmåga.

• **Interoperabilitet mellan LLM:er**: MCP fungerar med olika LLM:er, vilket gör det möjligt att byta grundmodell för att utvärdera vilken som ger bättre prestanda.

• **Standardiserad säkerhet**: MCP har en standardiserad autentiseringsmetod, vilket förbättrar skalbarheten när åtkomst till fler MCP-servrar läggs till. Detta är enklare än att hantera olika nycklar och autentiseringstyper för olika traditionella API:er.

### Exempel på MCP

![MCP-diagram](../../../translated_images/sv/mcp-diagram.e4ca1cbd551444a1.webp)

Föreställ dig att en användare vill boka ett flyg med hjälp av en AI-assistent som drivs av MCP.

1. **Anslutning**: AI-assistenten (MCP-klienten) ansluter till en MCP-server som tillhandahålls av ett flygbolag.

2. **Upptäckt av verktyg**: Klienten frågar flygbolagets MCP-server: ”Vilka verktyg har ni tillgängliga?” Servern svarar med verktyg som ”sök flyg” och ”boka flyg”.

3. **Anrop av verktyg**: Sedan ber du AI-assistenten: ”Sök efter ett flyg från Portland till Honolulu.” AI-assistenten använder sin LLM för att identifiera att den behöver anropa verktyget ”sök flyg” och skickar relevanta parametrar (avreseort, destination) till MCP-servern.

4. **Körning och svar**: MCP-servern fungerar som ett omslag och gör det faktiska anropet till flygbolagets interna boknings-API. Den tar sedan emot flyginformationen (till exempel JSON-data) och skickar tillbaka den till AI-assistenten.

5. **Fortsatt interaktion**: AI-assistenten presenterar flygalternativen. När du har valt ett flyg kan assistenten anropa verktyget ”boka flyg” på samma MCP-server och slutföra bokningen.

## Agent-to-Agent Protocol (A2A)

MCP fokuserar på att ansluta LLM:er till verktyg, medan **Agent-to-Agent-protokollet (A2A)** går ett steg längre genom att möjliggöra kommunikation och samarbete mellan olika AI-agenter. A2A ansluter AI-agenter från olika organisationer, miljöer och teknikstackar för att slutföra en gemensam uppgift.

Vi ska undersöka A2A:s komponenter och fördelar samt ett exempel på hur det kan användas i vår reseapplikation.

[Reseagentens notebook](./code_samples/11-a2a-agent-framework.ipynb) skickar meddelanden mellan agenter i en enda Python-process. Den använder [standardkonfigurationen för kursen](../00-course-setup/README.md), inte en A2A-klient eller -server.

Om du i stället vill ansluta till en fjärransluten A2A-agent installerar du [valfria A2A-krav](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) i samma miljö. Kör `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt` från repositoryts rotkatalog. Detta installerar Microsofts förhandsversion av adaptern `agent-framework-a2a` och det kompatibla protokollbiblioteket `a2a-sdk`. Se [Ansluta till en A2A-agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) för ett klientexempel.

### A2A:s kärnkomponenter

A2A fokuserar på att möjliggöra kommunikation mellan agenter och få dem att samarbeta för att slutföra en deluppgift åt användaren. Varje komponent i protokollet bidrar till detta:

#### Agentkort

På samma sätt som en MCP-server delar en lista över verktyg innehåller ett agentkort:
- Agentens namn.
- En **beskrivning av de allmänna uppgifter** som den utför.
- En **lista över specifika färdigheter** med beskrivningar som hjälper andra agenter (eller till och med mänskliga användare) att förstå när och varför de bör anropa agenten.
- Agentens **aktuella slutpunkts-URL**
- Agentens **version** och **funktioner**, till exempel strömmande svar och push-meddelanden.

#### Agent Executor

Agent Executor ansvarar för att **vidarebefordra kontexten från användarens chatt till fjärragenten**. Fjärragenten behöver den för att förstå uppgiften som ska slutföras. På en A2A-server använder en agent sin egen stora språkmodell (LLM) för att tolka inkommande förfrågningar och utföra uppgifter med hjälp av sina egna interna verktyg.

#### Artefakt

När en fjärragent har slutfört den begärda uppgiften skapas resultatet som en artefakt. En artefakt **innehåller resultatet av agentens arbete**, en **beskrivning av vad som har slutförts** och den **textkontext** som skickas genom protokollet. När artefakten har skickats stängs anslutningen till fjärragenten tills den behövs igen.

#### Händelsekö

Den här komponenten används för att **hantera uppdateringar och skicka meddelanden**. Den är särskilt viktig i produktionsmiljöer för agentiska system, så att anslutningen mellan agenter inte stängs innan en uppgift har slutförts, särskilt när det kan ta lång tid att slutföra uppgiften.

### Fördelar med A2A

• **Förbättrat samarbete**: Det gör det möjligt för agenter från olika leverantörer och plattformar att interagera, dela kontext och samarbeta, vilket underlättar smidig automatisering mellan system som traditionellt varit åtskilda.

• **Flexibilitet vid val av modell**: Varje A2A-agent kan själv välja vilken LLM den använder för att hantera sina förfrågningar, vilket gör det möjligt att använda optimerade eller finjusterade modeller per agent, till skillnad från en enda LLM-anslutning i vissa MCP-scenarier.

• **Inbyggd autentisering**: Autentisering är integrerad direkt i A2A-protokollet och tillhandahåller ett robust säkerhetsramverk för interaktioner mellan agenter.

### Exempel på A2A

![A2A-diagram](../../../translated_images/sv/A2A-Diagram.8666928d648acc26.webp)

Låt oss utveckla vårt scenario med resebokning, men den här gången använda A2A.

1. **Användarförfrågan till flera agenter**: En användare interagerar med en A2A-klient/agent som är en ”reseagent”, kanske genom att säga: ”Boka en hel resa till Honolulu nästa vecka, inklusive flyg, hotell och hyrbil”.

2. **Reseagenten samordnar**: Reseagenten tar emot den här komplexa förfrågan. Den använder sin LLM för att resonera kring uppgiften och avgöra att den behöver interagera med andra specialiserade agenter.

3. **Kommunikation mellan agenter**: Reseagenten använder sedan A2A-protokollet för att ansluta till underordnade agenter, till exempel en ”flygbolagsagent”, en ”hotellagent” och en ”biluthyrningsagent” som skapats av olika företag.

4. **Delegerat utförande av uppgifter**: Reseagenten skickar specifika uppgifter till dessa specialiserade agenter (till exempel ”Hitta flyg till Honolulu”, ”Boka ett hotell”, ”Hyr en bil”). Var och en av dessa specialiserade agenter kör sina egna LLM:er och använder sina egna verktyg (som själva kan vara MCP-servrar) för att utföra sin specifika del av bokningen.

5. **Sammanställt svar**: När alla underordnade agenter har slutfört sina uppgifter sammanställer reseagenten resultaten (flyginformation, hotellbekräftelse, hyrbilsbokning) och skickar ett omfattande svar i chattformat tillbaka till användaren.

## Natural Language Web (NLWeb)

Webbplatser har länge varit det främsta sättet för användare att komma åt information och data på internet.

Låt oss titta på NLWeb:s olika komponenter och fördelar samt ett exempel på hur NLWeb fungerar i vår reseapplikation.

### NLWeb:s komponenter

- **NLWeb-applikation (kärnkod för tjänsten)**: Systemet som bearbetar frågor på naturligt språk. Det kopplar samman plattformens olika delar för att skapa svar. Man kan se det som **motorn som driver webbplatsens funktioner för naturligt språk**.

- **NLWeb-protokoll**: Detta är en **grundläggande uppsättning regler för interaktion med en webbplats på naturligt språk**. Det skickar tillbaka svar i JSON-format (ofta med Schema.org). Syftet är att skapa en enkel grund för ”AI-webben”, på samma sätt som HTML gjorde det möjligt att dela dokument online.

- **MCP-server (slutpunkt för Model Context Protocol)**: Varje NLWeb-konfiguration fungerar också som en **MCP-server**. Det innebär att den kan **dela verktyg (som en ”fråga”-metod) och data** med andra AI-system. I praktiken gör detta webbplatsens innehåll och funktioner användbara för AI-agenter, så att webbplatsen kan bli en del av det större ”agentekosystemet”.

- **Inbäddningsmodeller**: Dessa modeller används för att **omvandla webbplatsinnehåll till numeriska representationer som kallas vektorer** (inbäddningar). Vektorerna fångar upp betydelse på ett sätt som gör det möjligt för datorer att jämföra och söka efter dem. De lagras i en särskild databas, och användarna kan välja vilken inbäddningsmodell de vill använda.

- **Vektordatabas (hämtningsmekanism)**: Den här databasen **lagrar inbäddningarna av webbplatsens innehåll**. När någon ställer en fråga söker NLWeb i vektordatabasen för att snabbt hitta den mest relevanta informationen. Den ger en snabb lista över möjliga svar, rangordnade efter likhet. NLWeb fungerar med olika vektorlagringssystem, till exempel Qdrant, Snowflake, Milvus, Azure AI Search och Elasticsearch.

### NLWeb som exempel

![NLWeb](../../../translated_images/sv/nlweb-diagram.c1e2390b310e5fe4.webp)

Tänk återigen på vår webbplats för resebokning, men den här gången drivs den av NLWeb.

1. **Datainhämtning**: Resewebbplatsens befintliga produktkataloger (till exempel flyglistor, hotellbeskrivningar och resepaket) formateras med Schema.org eller läses in via RSS-flöden. NLWeb:s verktyg läser in dessa strukturerade data, skapar inbäddningar och lagrar dem i en lokal eller fjärransluten vektordatabas.

2. **Fråga på naturligt språk (människa)**: En användare besöker webbplatsen och skriver i ett chattgränssnitt, i stället för att navigera i menyer: ”Hitta ett familjevänligt hotell i Honolulu med pool nästa vecka”.

3. **NLWeb-bearbetning**: NLWeb-applikationen tar emot frågan. Den skickar frågan till en LLM för tolkning och söker samtidigt i sin vektordatabas efter relevanta hotell.

4. **Korrekta resultat**: LLM:en hjälper till att tolka sökresultaten från databasen, identifiera de bästa träffarna utifrån kriterierna ”familjevänligt”, ”pool” och ”Honolulu” och sedan formulera ett svar på naturligt språk. Det viktigaste är att svaret hänvisar till verkliga hotell i webbplatsens katalog och undviker påhittad information.

5. **Interaktion med AI-agent**: Eftersom NLWeb fungerar som en MCP-server kan en extern AI-reseagent också ansluta till den här webbplatsens NLWeb-instans. AI-agenten kan då använda MCP-metoden `ask` för att skicka en fråga direkt till webbplatsen: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-instansen bearbetar frågan med hjälp av sin databas med restauranginformation (om den har lästs in) och returnerar ett strukturerat JSON-svar.

### Har du fler frågor om MCP/A2A/NLWeb?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra deltagare, delta i frågestunder och få svar på dina frågor om AI-agenter.

## Resurser

- [MCP för nybörjare](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP-verktyg](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrera till MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repo](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Föregående lektion

[AI-agenter i produktion](../10-ai-agents-production/README.md)

## Nästa lektion

[Kontextteknik för AI-agenter](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->