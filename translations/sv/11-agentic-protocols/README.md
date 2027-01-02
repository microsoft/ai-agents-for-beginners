# Använda agentiska protokoll (MCP, A2A och NLWeb)

[![Agentiska protokoll](../../../translated_images/sv/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klicka på bilden ovan för att se en video av lektionen)_

I takt med att användningen av AI-agenter ökar, ökar också behovet av protokoll som säkerställer standardisering och säkerhet samt främjar öppen innovation. I den här lektionen går vi igenom tre protokoll som syftar till att möta detta behov: Model Context Protocol (MCP), Agent to Agent (A2A) och Natural Language Web (NLWeb).

## Introduktion

I den här lektionen går vi igenom:

• Hur **MCP** gör det möjligt för AI-agenter att komma åt externa verktyg och data för att utföra användaruppgifter.

• Hur **A2A** möjliggör kommunikation och samarbete mellan olika AI-agenter.

• Hur **NLWeb** tillför gränssnitt på naturligt språk till alla webbplatser, så att AI-agenter kan upptäcka och interagera med innehållet.

## Lärandemål

• **Identifiera** huvudsyftet med och fördelarna med MCP, A2A och NLWeb i samband med AI-agenter.

• **Förklara** hur varje protokoll underlättar kommunikation och interaktion mellan LLM:er, verktyg och andra agenter.

• **Känna igen** vilka olika roller protokollen har när komplexa agentiska system byggs.

## Model Context Protocol

Det **Model Context Protocol (MCP)** är en öppen standard som ger applikationer ett standardiserat sätt att tillhandahålla kontext och verktyg till LLM:er. Det möjliggör en ”universell adapter” till olika datakällor och verktyg som AI-agenter kan ansluta till på ett enhetligt sätt.

Vi ska titta på MCP:s komponenter, fördelarna jämfört med att använda API:er direkt och ett exempel på hur AI-agenter kan använda en MCP-server.

### MCP:s kärnkomponenter

MCP bygger på en **klient-serverarkitektur** och kärnkomponenterna är:

• **Värdar** är LLM-applikationer (till exempel en kodredigerare som VSCode) som initierar anslutningarna till en MCP-server.

• **Klienter** är komponenter i värdapplikationen som upprätthåller en-till-en-anslutningar till servrar.

• **Servrar** är enkla program som exponerar specifika funktioner.

Protokollet innehåller tre grundläggande primitiver som utgör funktionerna hos en MCP-server:

• **Verktyg**: Det här är enskilda åtgärder eller funktioner som en AI-agent kan anropa för att utföra en uppgift. En vädertjänst kan till exempel tillhandahålla verktyget ”get weather”, eller en e-handelsserver verktyget ”purchase product”. MCP-servrar annonserar varje verktygs namn, beskrivning och indata-/utdataschema i sin lista över funktioner.

• **Resurser**: Det här är skrivskyddade dataobjekt eller dokument som en MCP-server kan tillhandahålla och som klienter kan hämta vid behov. Exempel är filinnehåll, databasposter eller loggfiler. Resurser kan vara text (som kod eller JSON) eller binära data (som bilder eller PDF-filer).

• **Prompter**: Det här är fördefinierade mallar med föreslagna prompter som möjliggör mer komplexa arbetsflöden.

### Fördelar med MCP

MCP ger betydande fördelar för AI-agenter:

• **Dynamisk upptäckt av verktyg**: Agenter kan dynamiskt få en lista över tillgängliga verktyg från en server, tillsammans med beskrivningar av vad de gör. Detta skiljer sig från traditionella API:er, där integrationer ofta måste kodas statiskt, vilket innebär att varje API-ändring kräver koduppdateringar. MCP erbjuder ett ”integrera en gång”-upplägg som ger större anpassningsförmåga.

• **Interoperabilitet mellan LLM:er**: MCP fungerar med olika LLM:er och ger flexibilitet att byta kärnmodeller för att utvärdera vilken som presterar bäst.

• **Standardiserad säkerhet**: MCP innehåller en standardiserad autentiseringsmetod, vilket gör det enklare att skala upp när åtkomst till fler MCP-servrar läggs till. Det är enklare än att hantera olika nycklar och autentiseringstyper för flera traditionella API:er.

### MCP-exempel

![MCP-diagram](../../../translated_images/sv/mcp-diagram.e4ca1cbd551444a1.webp)

Tänk dig att en användare vill boka en flygresa med hjälp av en AI-assistent som drivs av MCP.

1. **Anslutning**: AI-assistenten (MCP-klienten) ansluter till en MCP-server som tillhandahålls av ett flygbolag.

2. **Upptäckt av verktyg**: Klienten frågar flygbolagets MCP-server: ”Vilka verktyg har ni tillgängliga?” Servern svarar med verktyg som ”search flights” och ”book flights”.

3. **Anrop av verktyg**: Sedan ber du AI-assistenten: ”Sök efter ett flyg från Portland till Honolulu.” AI-assistenten använder sin LLM för att avgöra att den behöver anropa verktyget ”search flights” och skickar relevanta parametrar (avreseort, destination) till MCP-servern.

4. **Utförande och svar**: MCP-servern fungerar som ett omslag och gör det faktiska anropet till flygbolagets interna boknings-API. Därefter tar den emot flyginformationen (till exempel JSON-data) och skickar tillbaka den till AI-assistenten.

5. **Fortsatt interaktion**: AI-assistenten visar flygalternativen. När du väljer ett flyg kan assistenten anropa verktyget ”book flight” på samma MCP-server och slutföra bokningen.

## Agent-till-agent-protokoll (A2A)

MCP fokuserar på att ansluta LLM:er till verktyg, medan **Agent-till-agent- (A2A) protokollet** tar detta ett steg längre genom att möjliggöra kommunikation och samarbete mellan olika AI-agenter. A2A kopplar samman AI-agenter mellan olika organisationer, miljöer och teknikplattformar för att utföra en gemensam uppgift.

Vi ska undersöka A2A:s komponenter och fördelar samt ett exempel på hur det kan användas i vår reseapplikation.

Den [anteckningsboken travel-agent](./code_samples/11-a2a-agent-framework.ipynb) förmedlar meddelanden mellan agenter i en enda Python-process. Den använder [standardkonfigurationen för kursen](../00-course-setup/README.md), inte en A2A-klient eller -server.

Om du i stället vill ansluta till en fjärrbaserad A2A-agent installerar du [de valfria A2A-kraven](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) i samma miljö. Kör följande från lagringsplatsens rot `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Detta installerar Microsofts förhandsversion av `agent-framework-a2a` adaptern och det kompatibla `a2a-sdk` protokollbiblioteket. Se [Anslut till en A2A-agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) för ett klientexempel.

### A2A:s kärnkomponenter

A2A fokuserar på att möjliggöra kommunikation mellan agenter och på att få dem att samarbeta för att slutföra en deluppgift åt användaren. Varje komponent i protokollet bidrar till detta:

#### Agentkort

Precis som en MCP-server delar en lista över verktyg innehåller ett agentkort:
- Agentens namn.
- En **beskrivning av de allmänna uppgifter** som den utför.
- En **lista över specifika färdigheter** med beskrivningar som hjälper andra agenter (eller till och med mänskliga användare) att förstå när och varför de skulle vilja anropa agenten.
- Agentens **aktuella slutpunkts-URL** och agenten
- Agentens **version** och **funktioner** såsom strömmande svar och push-meddelanden.

#### Agentköraren

Agentköraren ansvarar för att **skicka användarens chattkontext vidare till fjärragenten**, Fjärragenten behöver detta för att förstå uppgiften som ska utföras. På en A2A-server använder agenten sin egen stora språkmodell (LLM) för att tolka inkommande begäranden och utföra uppgifter med hjälp av sina egna interna verktyg.

#### Artefakt

När en fjärragent har slutfört den begärda uppgiften skapas resultatet som en artefakt. En artefakt **innehåller resultatet av agentens arbete**, en **beskrivning av vad som slutförts**, och den **textkontext** som skickas via protokollet. När artefakten har skickats stängs anslutningen till fjärragenten tills den behövs igen.

#### Händelsekö

Den här komponenten används för att **hantera uppdateringar och skicka meddelanden**. Det är särskilt viktigt i produktionsmiljöer för agentiska system, så att anslutningen mellan agenter inte stängs innan en uppgift har slutförts, särskilt när det kan ta lång tid.

### Fördelar med A2A

• **Förbättrat samarbete**: Det gör det möjligt för agenter från olika leverantörer och plattformar att interagera, dela kontext och samarbeta, vilket möjliggör smidig automatisering mellan system som traditionellt varit åtskilda.

• **Flexibilitet i modellval**: Varje A2A-agent kan själv välja vilken LLM den använder för att hantera sina begäranden, vilket möjliggör optimerade eller finjusterade modeller för varje agent, till skillnad från en enda LLM-anslutning i vissa MCP-scenarier.

• **Inbyggd autentisering**: Autentisering är direkt integrerad i A2A-protokollet och ger ett robust säkerhetsramverk för agenternas interaktioner.

### A2A-exempel

![A2A-diagram](../../../translated_images/sv/A2A-Diagram.8666928d648acc26.webp)

Låt oss utveckla vårt exempel på resebokning, men den här gången med A2A.

1. **Användarens begäran till flera agenter**: En användare interagerar med en A2A-klient för en ”reseagent”/agent, kanske genom att säga: ”Boka en hel resa till Honolulu nästa vecka, inklusive flyg, hotell och hyrbil.”

2. **Reseagentens samordning**: Reseagenten tar emot den här komplexa begäran. Den använder sin LLM för att resonera kring uppgiften och avgöra att den behöver interagera med andra specialiserade agenter.

3. **Kommunikation mellan agenter**: Reseagenten använder sedan A2A-protokollet för att ansluta till underordnade agenter, till exempel en ”flygbolagsagent”, en ”hotellagent” och en ”biluthyrningsagent” som har skapats av olika företag.

4. **Delegerat utförande av uppgifter**: Reseagenten skickar specifika uppgifter till dessa specialiserade agenter (till exempel ”Hitta flyg till Honolulu”, ”Boka ett hotell” och ”Hyr en bil”). Var och en av dessa specialiserade agenter, som kör sina egna LLM:er och använder sina egna verktyg (som själva kan vara MCP-servrar), utför sin specifika del av bokningen.

5. **Sammanställt svar**: När alla underordnade agenter har slutfört sina uppgifter sammanställer reseagenten resultaten (flyguppgifter, hotellbekräftelse och hyrbilsbokning) och skickar ett omfattande svar i chattstil tillbaka till användaren.

## Webb på naturligt språk (NLWeb)

Webbplatser har länge varit det främsta sättet för användare att komma åt information och data på internet.

Vi ska titta på NLWeb:s olika komponenter och fördelar samt ett exempel på hur NLWeb fungerar genom att utgå från vår reseapplikation.

### NLWeb:s komponenter

- **NLWeb-applikation (Kärntjänstens kod)**: Systemet som behandlar frågor på naturligt språk. Det kopplar samman plattformens olika delar för att skapa svar. Du kan se det som **motorn som driver funktionerna för naturligt språk** på en webbplats.

- **NLWeb-protokoll**: Detta är en **grundläggande uppsättning regler för interaktion på naturligt språk** med en webbplats. Det skickar tillbaka svar i JSON-format (ofta med Schema.org). Syftet är att skapa en enkel grund för ”AI-webben”, på samma sätt som HTML gjorde det möjligt att dela dokument online.

- **MCP-server (Model Context Protocol-slutpunkt)**: Varje NLWeb-installation fungerar också som en **MCP-server**. Det innebär att den kan **dela verktyg (som en ”ask”-metod) och data** med andra AI-system. I praktiken gör detta webbplatsens innehåll och funktioner tillgängliga för AI-agenter, så att webbplatsen kan bli en del av det större ”agentekosystemet”.

- **Inbäddningsmodeller**: Dessa modeller används för att **omvandla webbplatsinnehåll till numeriska representationer som kallas vektorer** (inbäddningar). Dessa vektorer fångar betydelse på ett sätt som datorer kan jämföra och söka efter. De lagras i en särskild databas, och användarna kan välja vilken inbäddningsmodell de vill använda.

- **Vektordatabas (Hämtningsmekanism)**: Den här databasen **lagrar webbplatsinnehållets inbäddningar**. När någon ställer en fråga söker NLWeb i vektordatabasen för att snabbt hitta den mest relevanta informationen. Den visar en snabb lista över möjliga svar, rangordnade efter likhet. NLWeb fungerar med olika vektorlösningar för lagring, till exempel Qdrant, Snowflake, Milvus, Azure AI Search och Elasticsearch.

### NLWeb i praktiken

![NLWeb](../../../translated_images/sv/nlweb-diagram.c1e2390b310e5fe4.webp)

Tänk åter på vår webbplats för resebokning, men den här gången drivs den av NLWeb.

1. **Inläsning av data**: Resewebbplatsens befintliga produktkataloger (till exempel flyglistor, hotellbeskrivningar och resepaket) formateras med Schema.org eller läses in via RSS-flöden. NLWeb:s verktyg läser in dessa strukturerade data, skapar inbäddningar och lagrar dem i en lokal eller fjärrbaserad vektordatabas.

2. **Fråga på naturligt språk (Människa)**: En användare besöker webbplatsen och skriver i ett chattgränssnitt i stället för att navigera i menyer: ”Hitta ett familjevänligt hotell i Honolulu med pool till nästa vecka.”

3. **NLWeb-bearbetning**: NLWeb-applikationen tar emot frågan. Den skickar frågan till en LLM för tolkning och söker samtidigt efter relevanta hotell i sin vektordatabas.

4. **Korrekta resultat**: LLM:en hjälper till att tolka sökresultaten från databasen, hitta de bästa matchningarna utifrån kriterierna ”familjevänligt”, ”pool” och ”Honolulu” och sedan formulera ett svar på naturligt språk. Viktigt nog hänvisar svaret till faktiska hotell i webbplatsens katalog och undviker därmed påhittad information.

5. **Interaktion med AI-agent**: Eftersom NLWeb fungerar som en MCP-server kan även en extern AI-reseagent ansluta till webbplatsens NLWeb-instans. AI-agenten kan då använda `ask` MCP-metoden för att söka direkt på webbplatsen: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-instansen behandlar frågan med hjälp av sin databas med restauranginformation (om den har lästs in), och returnerar ett strukturerat JSON-svar.

### Har du fler frågor om MCP/A2A/eller NLWeb?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.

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