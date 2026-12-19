# Minne för AI-agenter 
[![Agentminne](../../../translated_images/sv/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

När man diskuterar de unika fördelarna med att skapa AI-agenter brukar man främst ta upp två saker: förmågan att anropa verktyg för att slutföra uppgifter och förmågan att utvecklas över tid. Minne är grunden för att skapa självförbättrande agenter som kan ge våra användare bättre upplevelser.

I den här lektionen går vi igenom vad minne innebär för AI-agenter, hur vi kan hantera det och hur vi kan använda det till nytta för våra program.

## Introduktion

Den här lektionen tar upp följande:

• **Förstå minne för AI-agenter**: Vad minne är och varför det är avgörande för agenter.

• **Implementera och lagra minne**: Praktiska metoder för att lägga till minnesfunktioner i AI-agenter, med fokus på korttidsminne och långtidsminne.

• **Skapa självförbättrande AI-agenter**: Hur minne gör det möjligt för agenter att lära sig av tidigare interaktioner och utvecklas över tid.

## Tillgängliga implementationer

Den här lektionen innehåller två omfattande notebook-självstudier:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementerar minne med Mem0 och Azure AI Search tillsammans med Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementerar strukturerat minne med Cognee, skapar automatiskt en kunskapsgraf med stöd av embeddings, visualiserar grafen och möjliggör intelligent informationshämtning

## Lärandemål

När du har slutfört den här lektionen vet du hur du kan:

• **Skilja mellan olika typer av AI-agentminne**, däribland arbetsminne, korttidsminne och långtidsminne samt specialiserade former som personaminne och episodiskt minne.

• **Implementera och hantera korttidsminne och långtidsminne för AI-agenter** med Microsoft Agent Framework, med hjälp av verktyg som Mem0, Cognee och Whiteboard-minne samt integrering med Azure AI Search.

• **Förstå principerna bakom självförbättrande AI-agenter** och hur robusta minneshanteringssystem bidrar till kontinuerligt lärande och anpassning.

## Förstå minne för AI-agenter

I grunden **syftar minne för AI-agenter på de mekanismer som gör att de kan behålla och återkalla information**. Den här informationen kan vara specifika detaljer från ett samtal, användarpreferenser, tidigare åtgärder eller till och med inlärda mönster.

Utan minne är AI-program ofta tillståndslösa, vilket innebär att varje interaktion börjar från början. Det leder till en upprepande och frustrerande användarupplevelse där agenten ”glömmer” tidigare sammanhang eller preferenser.

### Varför är minne viktigt?

En agents intelligens är nära kopplad till dess förmåga att återkalla och använda tidigare information. Minne gör att agenter kan vara:

• **Reflekterande**: Lära sig av tidigare åtgärder och resultat.

• **Interaktiva**: Behålla sammanhanget genom en pågående konversation.

• **Proaktiva och reaktiva**: Förutse behov eller reagera på lämpligt sätt utifrån historiska data.

• **Autonoma**: Arbeta mer självständigt genom att använda lagrad kunskap.

Målet med att implementera minne är att göra agenter mer **pålitliga och kapabla**.

### Typer av minne

#### Arbetsminne

Tänk på det som ett kladdpapper som en agent använder under en enskild pågående uppgift eller tankeprocess. Det innehåller den omedelbara information som behövs för att beräkna nästa steg.

För AI-agenter fångar arbetsminnet ofta upp den mest relevanta informationen från en konversation, även om hela chatthistoriken är lång eller har trunkerats. Det fokuserar på att plocka ut viktiga delar som krav, förslag, beslut och åtgärder.

**Exempel på arbetsminne**

I en resebokningsagent kan arbetsminnet fånga upp användarens aktuella önskemål, till exempel ”Jag vill boka en resa till Paris”. Det här specifika önskemålet finns i agentens omedelbara kontext och styr den pågående interaktionen.

#### Korttidsminne

Den här typen av minne behåller information under en enskild konversation eller session. Det utgör den aktuella chattens kontext och gör att agenten kan hänvisa till tidigare turer i dialogen.

I [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK-exemplen motsvarar detta `AgentSession`, som skapas med `agent.create_session()`. Sessionen är ramverkets inbyggda korttidsminne: den håller konversationens kontext tillgänglig så länge samma session återanvänds, men kontexten sparas inte när sessionen avslutas eller programmet startas om. Använd långtidsminne för fakta och preferenser som behöver finnas kvar mellan sessioner, vanligtvis via en databas, ett vektorindex eller någon annan beständig lagring.

**Exempel på korttidsminne**

Om en användare frågar ”Hur mycket skulle en flygresa till Paris kosta?” och sedan följer upp med ”Hur är det med boende där?”, ser korttidsminnet till att agenten förstår att ”där” syftar på ”Paris” i samma konversation.

#### Långtidsminne

Det här är information som finns kvar över flera konversationer eller sessioner. Den gör det möjligt för agenter att komma ihåg användarpreferenser, tidigare interaktioner eller allmän kunskap under längre tid. Det är viktigt för personalisering.

**Exempel på långtidsminne**

Ett långtidsminne kan lagra att ”Ben tycker om skidåkning och utomhusaktiviteter, gillar kaffe med utsikt över bergen och vill undvika avancerade skidbackar på grund av en tidigare skada”. Den här informationen, som har lärts in genom tidigare interaktioner, påverkar rekommendationer i framtida reseplaneringssessioner och gör dem mycket personliga.

#### Personaminne

Den här specialiserade minnestypen hjälper en agent att utveckla en konsekvent ”personlighet” eller ”persona”. Den gör att agenten kan komma ihåg detaljer om sig själv eller sin avsedda roll, vilket ger mer följsamma och fokuserade interaktioner.

**Exempel på personaminne**
Om reseagenten är utformad för att vara en ”expert på skidresor” kan personaminne förstärka den rollen och påverka svaren så att de återspeglar en experts ton och kunskap.

#### Arbetsflöde/episodiskt minne

Det här minnet lagrar sekvensen av steg som en agent utför under en komplex uppgift, inklusive framgångar och misslyckanden. Det är som att komma ihåg specifika ”episoder” eller tidigare erfarenheter för att lära sig av dem.

**Exempel på episodiskt minne**

Om agenten försökte boka ett visst flyg men misslyckades eftersom det inte fanns tillgängligt, kan episodiskt minne registrera misslyckandet. Då kan agenten prova alternativa flyg eller ge användaren mer insiktsfull information om problemet vid ett senare försök.

#### Entitetsminne

Det innebär att extrahera och komma ihåg specifika entiteter (som personer, platser eller saker) och händelser från konversationer. Det gör att agenten kan skapa en strukturerad förståelse av viktiga delar som diskuteras.

**Exempel på entitetsminne**

Från en konversation om en tidigare resa kan agenten extrahera ”Paris”, ”Eiffeltornet” och ”middag på restaurangen Le Chat Noir” som entiteter. Vid en framtida interaktion kan agenten komma ihåg ”Le Chat Noir” och erbjuda sig att boka ett nytt bord där.

#### Strukturerad RAG (generering med förstärkt hämtning)

RAG är en bredare teknik, men ”strukturerad RAG” lyfts fram som en kraftfull minnesteknik. Den extraherar tät, strukturerad information från olika källor (konversationer, e-postmeddelanden, bilder) och använder den för att öka precisionen, återkallningen och hastigheten i svaren. Till skillnad från klassisk RAG, som enbart bygger på semantisk likhet, arbetar strukturerad RAG med informationens inneboende struktur.

**Exempel på strukturerad RAG**

I stället för att bara matcha nyckelord kan strukturerad RAG tolka flyguppgifter (resmål, datum, tid, flygbolag) från ett e-postmeddelande och lagra dem på ett strukturerat sätt. Det möjliggör precisa frågor som ”Vilket flyg bokade jag till Paris på tisdag?”

## Implementera och lagra minne

Att implementera minne för AI-agenter innebär en systematisk process för **minneshantering**, som omfattar att generera, lagra, hämta, integrera, uppdatera och till och med ”glömma” (eller ta bort) information. Informationshämtning är en särskilt viktig del.

### Specialiserade minnesverktyg

#### Mem0

Ett sätt att lagra och hantera agentminne är att använda specialiserade verktyg som Mem0. Mem0 fungerar som ett beständigt minneslager och gör att agenter kan återkalla relevanta interaktioner, lagra användarpreferenser och faktasammanhang samt lära sig av framgångar och misslyckanden över tid. Tanken är att tillståndslösa agenter blir tillståndsfulla.

Det fungerar genom en **minnesprocess i två faser: extrahering och uppdatering**. Först skickas meddelanden som läggs till i en agents tråd till Mem0-tjänsten, som använder en stor språkmodell (LLM) för att sammanfatta konversationshistoriken och extrahera nya minnen. Därefter avgör en LLM-driven uppdateringsfas om minnena ska läggas till, ändras eller tas bort. De lagras i ett hybridlager för data som kan innehålla vektor-, graf- och nyckel-värde-databaser. Systemet stöder också olika minnestyper och kan införliva grafminne för att hantera relationer mellan entiteter.

#### Cognee

Ett annat kraftfullt tillvägagångssätt är att använda **Cognee**, ett semantiskt minne med öppen källkod för AI-agenter som omvandlar strukturerade och ostrukturerade data till sökbara kunskapsgrafer med stöd av embeddings. Cognee tillhandahåller en **arkitektur med två lagringslösningar** som kombinerar sökning efter vektorsimilaritet med grafrelationer, så att agenter kan förstå inte bara vilken information som liknar annan information, utan också hur olika begrepp hänger ihop.

Det är särskilt bra på **hybridhämtning** som kombinerar vektorsimilaritet, grafstruktur och LLM-resonemang – från sökning efter råa textsegment till frågesvar med grafkontext. Systemet upprätthåller ett **levande minne** som utvecklas och växer samtidigt som det förblir sökbart som en sammanhängande graf och stöder både korttidskontext för sessioner och beständigt långtidsminne.

Notebook-självstudien för Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) visar hur man skapar det här enhetliga minneslagret, med praktiska exempel på hur man läser in olika datakällor, visualiserar kunskapsgrafen och gör sökningar med olika strategier anpassade efter agentens specifika behov.

### Lagra minne med RAG

Utöver specialiserade minnesverktyg som Mem0 kan du använda robusta söktjänster som **Azure AI Search som backend för att lagra och hämta minnen**, särskilt för strukturerad RAG.

Det gör att du kan förankra agentens svar i dina egna data och på så sätt få mer relevanta och korrekta svar. Azure AI Search kan användas för att lagra användarspecifika reseminnen, produktkataloger eller annan domänspecifik kunskap.

Azure AI Search stöder funktioner som **strukturerad RAG**, som är särskilt bra på att extrahera och hämta tät, strukturerad information från stora datamängder, till exempel konversationshistorik, e-postmeddelanden eller till och med bilder. Det ger ”övermänsklig precision och återkallning” jämfört med traditionell uppdelning av text i segment och embedding-metoder.

## Skapa självförbättrande AI-agenter

Ett vanligt mönster för självförbättrande agenter är att införa en **"kunskapsagent"**. Den här separata agenten observerar huvudsamtalet mellan användaren och den primära agenten. Dess uppgift är att:

1. **Identifiera värdefull information**: Avgöra om någon del av konversationen är värd att spara som allmän kunskap eller en specifik användarpreferens.

2. **Extrahera och sammanfatta**: Sammanfatta det viktigaste man har lärt sig eller den viktigaste preferensen från konversationen.

3. **Lagra i en kunskapsbas**: Spara den extraherade informationen, ofta i en vektordatabas, så att den kan hämtas senare.

4. **Berika framtida frågor**: När användaren skickar en ny fråga hämtar kunskapsagenten relevant lagrad information och lägger till den i användarens prompt, vilket ger den primära agenten viktig kontext (ungefär som med RAG).

### Optimera minnet

• **Hantera svarstid**: För att undvika att användarinteraktionerna blir långsammare kan man först använda en billigare och snabbare modell för att snabbt kontrollera om information är värd att lagra eller hämta, och bara anropa den mer komplexa extraherings-/eller hämtningen vid behov.

• **Underhålla kunskapsbasen**: När kunskapsbasen växer kan information som används mer sällan flyttas till ”kall lagring” för att hålla nere kostnaderna.

## Fler frågor om agentminne?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.
## Föregående lektion

[Kontextteknik för AI-agenter](../12-context-engineering/README.md)

## Nästa lektion

[Utforska Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->