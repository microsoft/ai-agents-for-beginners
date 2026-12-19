# AI-agenter för nybörjare – studieguide

Använd den här guiden som ett praktiskt stöd medan du går igenom kursen. Den är
inte tänkt att ersätta lektionerna. Den hjälper dig att bestämma var du ska börja, vad du ska
leta efter i varje lektion och hur du kan koppla ihop idéerna till en liten fungerande agent
demo.

Om det här är första gången du är här kan du börja enkelt:

1. Läs [Kursinställningar](./00-course-setup/README.md).
2. Gå igenom lektionerna 01–06 i ordning.
3. Ha en liten demoidé i åtanke medan du lär dig.
4. Fråga efter varje lektion: ”Vad kan min agent göra nu som den inte kunde göra
   tidigare?”

## En enkel demo att ha i åtanke

Ett bra sätt att lära sig om agenter är att följa en demoidé genom hela kursen.

Exempel på demo: **en agent som hjälper till med kursen**.

Användaren frågar:

> ”Jag vill lära mig hur agenter använder verktyg. Hitta de relevanta lektionerna, sammanfatta vad
> jag bör läsa först och ge mig en kort övningsuppgift.”

En vanlig chatbot kan svara utifrån det den redan vet. En agent kan göra mer:

1. **Läsa eller söka igenom kursfiler** för att hitta relevanta lektioner.
2. **Använda verktyg** för att hämta länkar till lektioner, exempel eller kompletterande material.
3. **Planera** en kort inlärningsväg i stället för att ge ett enda långt svar.
4. **Använda kontext** från den aktuella konversationen för att hålla fokus på elevens
   mål.
5. **Komma ihåg användbara preferenser** om programmet har stöd för minne.
6. **Visa spår, källhänvisningar eller loggar** så att användaren kan förstå vad som hände.
7. **Tillämpa skyddsräcken** innan riskfyllda åtgärder vidtas eller känsliga data används.

När du studerar varje lektion kan du återvända till den här demon och fråga: vilken ny förmåga
skulle den här lektionen tillföra?

## Det här är vad du bygger mot

När kursen är slut bör du kunna förklara och bygga agentsystem
som kombinerar följande delar:

| Del | Förklaring på vanligt språk | I demon |
|------|------------------------|-------------|
| Modell | Resoneringsmotorn som tolkar användarens begäran | Förstår att eleven vill hitta lektioner om verktygsanvändning |
| Verktyg | Funktioner, API:er, filer, webbläsare eller tjänster som agenten kan använda | Söker i kodförrådet eller hämtar lektionsinnehåll |
| Kunskap | Dokument eller data som används för att förankra svaret | Kursens README-filer och lektionsmaterial |
| Kontext | Information som ingår i nästa modellanrop | Användarens mål och verktygsresultaten |
| Minne | Information som sparas för senare användning | Eleven föredrar praktiska Python-exempel |
| Planering | Att dela upp ett större mål i mindre steg | Hitta lektioner, sammanfatta dem och föreslå en övning |
| Orkestrering | Att fördela arbete mellan verktyg, steg eller agenter | En planerare anropar ett sökverktyg och sedan en sammanfattare |
| Tillförlitlighet | Säkerhet, trygghet, utvärdering och observerbarhet | Loggar verktygsanrop och frågar innan åtgärder med stor påverkan utförs |

## Modeller, leverantörer och inloggning

De flesta Python-exempel i molnet använder **Microsoft Agent Framework (MAF)** tillsammans med
`FoundryChatClient` och en modelldistribution i ett **Microsoft Foundry** -projekt.
Agentkoden och verktygen körs i programmets eller anteckningsbokens kärna; ett anrop till
`as_agent()` skapar inte någon sparad Foundry-agent. Några lektioner anropar Azure
OpenAI direkt via Responses API, medan lektion 17 körs lokalt med
Foundry Local. Följ förutsättningarna för varje lektion och [Kursinställningar](./00-course-setup/README.md).

För Foundry loggar du in med `az login` i samma miljö som din Jupyter-
kärna. Ett personligt Microsoft-konto med en Azure-prenumeration stöds;
du behöver inte ett arbets- eller skolkonto eller en ny klientorganisation. Foundry-projektet
måste finnas i den valda klientorganisationen och prenumerationen, och den inloggade användaren behöver
rollen **Foundry User** rollen (tidigare **Azure AI User**) eller motsvarande dataåtkomstbehörigheter
för projektet. Kursinställningarna förklarar val av klientorganisation, valfri
`AZURE_TENANT_ID`, rolltilldelning och verifiering av konfigurationen.

Kursen låser versionerna för de centrala SDK-beroendena i [`requirements.txt`](../../requirements.txt).
Vissa lektioner har separata förutsättningar. Arbetsflödet i lektion 11
visar samarbete i processen och kräver inte A2A SDK; installera
de separat versionslåsta, [valfria A2A-kraven](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
endast när du ansluter till en fjärragent för A2A.

Välj leverantör utifrån lektionen och din miljö:

- **Microsoft Foundry** — den huvudsakliga molnvägen för agent-framework-anteckningsböcker.
- **Azure OpenAI** — används direkt i vissa exempel; dess slutpunkt och distributions-
  inställningar är separata från inställningarna för Foundry-projektet.
- **Foundry Local** — kör modeller på enheten via ett OpenAI-kompatibelt API,
  utan ett molnprojekt. Se [Kursinställningar](./00-course-setup/README.md).
- **MiniMax** — en valfri OpenAI-kompatibel leverantör för utvalda exempel.

Kursens exempel använder inte längre GitHub Models, som avvecklades i juli 2026 och
inte har stöd för Responses API. Äldre versionsanteckningar kan fortfarande nämna
migreringen.

Om du vill jämföra **Foundry-promptagenter,**, **hostade agenter**, och den valfria
**Microsoft Copilot-harnessens** körmiljö kan du börja med [översikten över agenttyper i lektion 02
avsnitt](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harnessen är ett val av körmiljö för en promptagent, inte en separat agenttyp;
den är fortfarande en förhandsversion och rekommenderas inte för produktionsarbetsbelastningar.

## Välj din inlärningsväg

Du kan gå igenom hela kursen i ordning eller hoppa till en väg utifrån vad du vill
bygga.

| Om ditt mål är att … | Börja med | Studera sedan |
|-----------------------|------------|------------|
| Förstå vad agenter är | 01, 02, 03 | 04, 05, 06 |
| Bygga en agent som använder verktyg | 04 | 05, 07, 14 |
| Bygga en RAG-baserad agent | 05 | 04, 06, 12 |
| Utforma arbetsflöden med flera steg | 07 | 08, 09, 14 |
| Förstå system med flera agenter | 08 | 07, 09, 11 |
| Förbereda agenter för produktion | 06, 10 | 12, 13, 16, 18 |
| Distribuera och skala agenter i Foundry | 10, 16 | 06, 13, 18 |
| Bygga lokala / offlinebaserade agenter | 17 | 04, 05, 11 |
| Utforska protokoll och automatisering av webbläsare | 11, 15 | 10, 18 |

Tips: om du är ny inom agenter bör du inte hoppa över lektionerna 01–06. De ger dig det
ordförråd du behöver för resten av kursen.

## Guide lektion för lektion

| Lektion | Vad du lär dig | Prova detta efter lektionen |
|--------|----------------|---------------------------|
| [01 – Introduktion till AI-agenter](./01-intro-to-ai-agents/README.md) | Vad som skiljer en agent från en enkel chatbot. | Beskriv din demoidé som en agent, inte bara som en chattapp. |
| [02 – Agentramverk](./02-explore-agentic-frameworks/README.md) | Hur ramverk hjälper till med modeller, verktyg, tillstånd och arbetsflöden samt skillnaderna mellan Microsofts agenttyper. | Välj om din demo behöver en agent i processen, en sparad promptagent, körmiljön för förhandsversionens harness eller en hostad agent. |
| [03 – Agentiska designmönster](./03-agentic-design-patterns/README.md) | Vanliga mönster för att utforma agentbeteende. | Skissa upp användarens resa innan du skriver kod. |
| [04 – Verktygsanvändning](./04-tool-use/README.md) | Hur agenter anropar verktyg för att hämta data eller utföra åtgärder. | Definiera ett verktyg som din demoagent skulle behöva. |
| [05 – Agentisk RAG](./05-agentic-rag/README.md) | Hur hämtning förankrar agentsvar i dokument eller data. | Bestäm vilken kunskapskälla din demo ska söka i. |
| [06 – Tillförlitliga agenter](./06-building-trustworthy-agents/README.md) | Hur man lägger till skyddsräcken, tillsyn och säkrare beteende. | Lägg till en regel för när agenten först ska fråga användaren. |
| [07 – Utformning av planering](./07-planning-design/README.md) | Hur agenter delar upp större mål i mindre steg. | Skriv en plan i tre steg för din demobegäran. |
| [08 – Utformning av system med flera agenter](./08-multi-agent/README.md) | Hur sekventiella beroenden och samtidiga utspridnings-/och insamlingsarbetsflöden samordnar specialiserade agenter. | Avgör om agenterna kan arbeta självständigt eller om en måste ta emot en annans utdata. |
| [09 – Metakognition](./09-metacognition/README.md) | Hur agenter kan granska och förbättra sina egna resultat. | Lägg till en avslutande självkontroll innan agenten svarar. |
| [10 – AI-agenter i produktion](./10-ai-agents-production/README.md) | Vad som förändras när en agent går från demo till produktion. | Lista vad du skulle övervaka: kvalitet, kostnad, svarstid och fel. |
| [11 – Agentprotokoll](./11-agentic-protocols/README.md) | Hur MCP, A2A och NLWeb kopplar agenter till verktyg, data och andra agenter. MCP-exemplen använder den aktuella Python SDK-versionen 2.x; anteckningsbokens arbetsflöde körs i processen och fjärrberoenden för A2A är valfria. | Identifiera var ett standardprotokoll kan förenkla integreringen och skilj lokalt samarbete från fjärrkommunikation via A2A. |
| [12 – Kontextteknik](./12-context-engineering/README.md) | Hur man väljer, begränsar, isolerar och hanterar kontext. | Bestäm vad som hör hemma i prompten och vad som bör utelämnas. |
| [13 – Agentminne](./13-agent-memory/README.md) | Hur agenter kan spara användbar information mellan interaktioner. | Välj en ofarlig preferens som din demo kan komma ihåg. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Ramverksspecifika byggstenar för agenter och arbetsflöden, samt värdhantering av LangChain-/och LangGraph-agenter i Microsoft Foundry. | Koppla stegen i din demo till ramverksbegreppen. |
| [15 – Agenter som använder datorn](./15-browser-use/README.md) | Hur agenter kan interagera med webbläsare eller användargränssnitt, inklusive verkliga exempel som Microsoft Project Opal. | Välj en webbläsaruppgift som fortfarande ska kräva användarbekräftelse. |
| [16 – Distribuera skalbara agenter](./16-deploying-scalable-agents/README.md) | Hur man tar en agent från prototyp till skalbar och observerbar produktionsdistribution på Microsoft Foundry (hostade agenter, modellroutning, cachning, utvärderingsgrindar, röktester). | Lista de produktionsaspekter som din demo fortfarande behöver hantera: värdhantering, routning, kostnad och utvärdering. |
| [17 – Skapa lokala AI-agenter](./17-creating-local-ai-agents/README.md) | Hur man bygger lokalt baserade agenter som körs helt på din dator med Foundry Local och Qwen (lokala verktyg, lokal RAG, lokal MCP). | Bestäm vilka delar av din demo som ska förbli privata och köras lokalt. |
| [18 – Skydda AI-agenter](./18-securing-ai-agents/README.md) | Hur man gör agentåtgärder mer granskningsbara och manipulationssäkra. | Bestäm vilka åtgärder i din demo som ska loggas eller förses med kvitto. |

## Validera distribuerade agenter med röktester

När du distribuerar en agent (lektion 16), är ett **röktest** det billigaste första
sättet att kontrollera att distributionen faktiskt svarar. Det här kodförrådet innehåller färdiga
kataloger under [tests/](./tests/README.md) för agenterna som kan distribueras i lektionerna
01, 04, 05 och 16, kopplade till
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
-åtgärden. Kör dem från fliken **Actions** när du har distribuerat agenten från lektionen.
Röktester är ett första kontrollsteg – offline- och onlineutvärdering i (lektionerna 10 och 16)
berättar hur *bra* agenten är.

## Viktiga idéer för nybörjare

### Verktyg

Ett verktyg är något som agenten kan anropa för att utföra arbete utanför modellen. Ett bra verktyg
har ett tydligt namn, en avgränsad uppgift, typade indata, förutsägbara utdata och ett säkert sätt
att hantera fel.

För demon med kursassistenten kan ett verktyg till exempel vara:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG och kunskap

RAG hjälper agenten att svara utifrån källmaterial i stället för att gissa. I den här
kursen kan källmaterialet vara lektionernas README-filer, kodexempel eller externa
resurser som länkas från lektionerna.

Använd RAG när svaret ska förankras i dokument, data eller aktuella
projektfiler.

### Planering

Planering är användbar när en begäran innehåller mer än ett steg. Håll planerna korta och
tillräckligt synliga för att en utvecklare eller användare ska kunna granska dem.

För demon kan en plan se ut så här:

1. Hitta lektioner som handlar om verktygsanvändning.
2. Sammanfatta de mest relevanta lektionerna.
3. Föreslå en övningsuppgift.

### Kontext

Kontext är det som modellen ser just nu. För lite kontext kan göra att agenten
missar viktiga detaljer. För mycket kontext kan göra agenten långsammare, dyrare
eller lättare att förvirra.

Bra kontextteknik innebär att välja rätt information inför nästa
modellanrop.

### Minne

Minne är information som sparas för senare. Spara inte allt. Spara information
endast när den är användbar, säker och enkel att uppdatera eller ta bort.

Att till exempel komma ihåg ”eleven föredrar Python-exempel” kan vara användbart.
Att komma ihåg känsliga personuppgifter är det vanligtvis inte.

### Utvärdering och observerbarhet

Utvärdering ställer frågan: gjorde agenten rätt?

Observerbarhet ställer frågan: kan vi se hur det gick till?

För produktionsagenter bör du hålla koll på modell- och verktygsanrop, hämtad kontext,
fördröjning, kostnader, fel och användarfeedback.

### Tillit och säkerhet

Pålitliga agenter behöver mer än en hjälpsam prompt. Använd verktyg med minsta möjliga behörighet,
mänskligt godkännande för åtgärder med stor påverkan, maskera data där det behövs och använd loggar eller
kvitton för åtgärder som måste kunna granskas.

## En granskningsrutin på 15 minuter

Följ den här rutinen efter varje lektion:

1. **Sammanfatta lektionen i en mening.**
2. **Nämn agentens nya förmåga.** Till exempel: verktygsanvändning, informationshämtning,
   planering, minne, observerbarhet eller säkerhet.
3. **Lägg till den i kursassistentens demo.** Vad ändras nu i demon?
4. **Hitta risken.** Vad kan gå fel om den här förmågan missbrukas?
5. **Skriv en testfråga.** Hur skulle du kontrollera att agenten beter sig väl?

## Snabb självutvärdering

Försök besvara de här frågorna innan du går vidare:

1. Vad kan en agent göra på egen hand som en vanlig chatbot inte kan?
2. Vilket verktyg behöver din agent först, och varför?
3. Vilken kunskapskälla bör ligga till grund för agentens svar?
4. Vilken kontext bör ingå i nästa modell anrop?
5. Vad bör agenten komma ihåg, och vad bör den undvika att lagra?
6. När bör agenten be om mänskligt godkännande?
7. Vilka loggar, spår eller kvitton skulle hjälpa dig att felsöka eller granska agenten senare?

## Föreslagen avslutande övning

Bygg i slutet av kursen en liten agent som hjälper en deltagare att hitta rätt i det här
kodförrådet.

Minsta version:

- Ta emot ett ämne från användaren.
- Hitta de mest relevanta lektionerna.
- Sammanfatta vad man bör läsa först.
- Föreslå en praktisk övningsuppgift.
- Visa vilka lektionsfiler eller länkar som användes.

Utökad version:

- Kom ihåg deltagarens föredragna programmeringsspråk.
- Gör upp en enkel plan innan du svarar.
- Lägg till ett självkontrollsteg före det slutliga svaret.
- Logga verktygsanrop och hämtade källor.
- Be om bekräftelse innan du öppnar webbläsaren eller utför uppgifter med UI-automatisering.

Det här ger dig ett litet men realistiskt sätt att öva på verktyg, RAG, planering,
kontext, minne, observerbarhet och tillit i ett och samma projekt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->