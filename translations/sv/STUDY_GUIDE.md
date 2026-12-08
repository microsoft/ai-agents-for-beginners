# AI-agenter för nybörjare - Studieguide

Använd den här guiden som ett praktiskt stöd medan du går igenom kursen. Den är
inte avsedd att ersätta lektionerna. Den hjälper dig att bestämma var du ska börja, vad du ska
leta efter i varje lektion och hur du kopplar ihop idéerna till en liten fungerande agent-
demo.

Om det här är första gången du är här kan du börja enkelt:

1. Läs [Kurskonfiguration](./00-course-setup/README.md).
2. Gå igenom lektionerna 01–06 i ordning.
3. Ha en liten demoidé i åtanke medan du lär dig.
4. Fråga dig efter varje lektion: "Vad kan min agent göra nu som den inte kunde göra
   tidigare?"

## En enkel demo att ha i åtanke

Ett bra sätt att lära sig om agenter är att följa en demoidé genom kursen.

Exempeldemo: **en kursassistentagent**.

Användaren frågar:

> "Jag vill lära mig hur agenter använder verktyg. Hitta de rätta lektionerna, sammanfatta vad
> jag bör läsa först och ge mig en kort övningsuppgift."

En vanlig chattbot kan svara utifrån det den redan vet. En agent kan göra mer:

1. **Läsa eller söka i kursfiler** för att hitta de rätta lektionerna.
2. **Använda verktyg** för att hämta lektionslänkar, exempel eller stödmaterial.
3. **Planera** en kort inlärningsväg i stället för att ge ett enda långt svar.
4. **Använda kontext** från den aktuella konversationen för att hålla fokus på elevens
   mål.
5. **Komma ihåg användbara preferenser** om programmet stöder minne.
6. **Visa spår, källhänvisningar eller loggar** så att användaren kan förstå vad som hände.
7. **Tillämpa skyddsräcken** innan den utför riskfyllda åtgärder eller använder känsliga data.

När du studerar varje lektion kan du återvända till den här demon och fråga dig: vilken ny förmåga
skulle den här lektionen tillföra?

## Vad du arbetar mot att bygga

När kursen är slut bör du kunna förklara och bygga agentsystem
som kombinerar följande delar:

| Del | Betydelse med enkla ord | I demon |
|------|------------------------|-------------|
| Modell | Resonemangsmotorn som tolkar användarens begäran | Förstår att eleven vill ha lektioner om verktygsanvändning |
| Verktyg | Funktioner, API:er, filer, webbläsare eller tjänster som agenten kan använda | Söker i repot eller hämtar lektionsinnehåll |
| Kunskap | Dokument eller data som används för att förankra svaret | Kursens README-filer och lektionsmaterial |
| Kontext | Information som inkluderas i nästa modellanrop | Användarens mål och verktygsresultaten |
| Minne | Information som sparas för senare användning | Eleven föredrar praktiska Python-exempel |
| Planering | Att dela upp ett större mål i mindre steg | Hitta lektioner, sammanfatta dem, föreslå en övning |
| Orkestrering | Att fördela arbete mellan verktyg, steg eller agenter | En planerare anropar ett sökverktyg och sedan en sammanfattare |
| Tillit | Säkerhet, utvärdering och observerbarhet | Loggar verktygsanrop och frågar innan åtgärder med stor påverkan |

## Modeller, leverantörer och inloggning

De flesta molnbaserade Python-exempel använder **Microsoft Agent Framework (MAF)** med
`FoundryChatClient` och en modelldistribution i ett **Microsoft Foundry**-projekt.
Agentkoden och verktygen körs i ditt program eller din Jupyter-kärna; att anropa
`as_agent()` skapar inte en sparad Foundry-agent. Några lektioner anropar Azure
OpenAI direkt via Responses API, medan lektion 17 körs lokalt med
Foundry Local. Följ förutsättningarna för varje lektion och [Kurskonfigurationen](./00-course-setup/README.md).

För Foundry loggar du in med `az login` i samma miljö som din Jupyter-
kärna. Ett personligt Microsoft-konto med en Azure-prenumeration stöds;
du behöver inte ett arbets- eller skolkonto eller en ny klientorganisation. Foundry-projektet
måste finnas i den valda klientorganisationen och prenumerationen, och den inloggade användaren behöver rollen
**Foundry User** (tidigare **Azure AI User**) eller motsvarande dataåtkomstbehörigheter
för projektet. Kurskonfigurationen förklarar val av klientorganisation, valfri
`AZURE_TENANT_ID`, rolltilldelning och verifiering av konfigurationen.

Kursen låser sina centrala SDK-beroenden i [`requirements.txt`](../../requirements.txt).
Vissa lektioner har separata förutsättningar. Arbetsflödet i lektion 11
demonstrerar till exempel samarbete inom processen och kräver inte A2A SDK; installera
de separat låsta [valfria A2A-kraven](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
endast när du ansluter till en fjärransluten A2A-agent.

Välj leverantör utifrån lektionen och din miljö:

- **Microsoft Foundry** — den huvudsakliga molnlösningen för agentramverkets anteckningsböcker.
- **Azure OpenAI** — används direkt av vissa exempel; dess slutpunkt och distributions-
  inställningar är separata från Foundry-projektets inställningar.
- **Foundry Local** — kör modeller på enheten via ett OpenAI-kompatibelt API,
  utan ett molnprojekt. Se [Kurskonfiguration](./00-course-setup/README.md).
- **MiniMax** — en valfri OpenAI-kompatibel leverantör för utvalda exempel.

Kursens exempel använder inte längre GitHub Models, som lades ned i juli 2026 och
inte stöder Responses API. Äldre versionsanteckningar kan fortfarande nämna
migreringen.

Om du vill jämföra **Foundry-promptagenter**, **värdbaserade agenter** och den valfria
körmiljön **Microsoft Copilot harness** kan du börja med [översikten över agenttyper
i lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness är ett körmiljöval för en promptagent, inte en separat agenttyp;
den är fortfarande en förhandsversion och rekommenderas inte för produktionsarbetsbelastningar.

## Välj din inlärningsväg

Du kan gå hela kursen i ordning eller hoppa till en inlärningsväg utifrån vad du vill
bygga.

| Om ditt mål är att... | Börja med | Studera sedan |
|-----------------------|------------|------------|
| Förstå vad agenter är | 01, 02, 03 | 04, 05, 06 |
| Bygga en agent som använder verktyg | 04 | 05, 07, 14 |
| Bygga en RAG-baserad agent | 05 | 04, 06, 12 |
| Utforma arbetsflöden med flera steg | 07 | 08, 09, 14 |
| Förstå system med flera agenter | 08 | 07, 09, 11 |
| Förbereda agenter för produktion | 06, 10 | 12, 13, 16, 18 |
| Distribuera och skala agenter i Foundry | 10, 16 | 06, 13, 18 |
| Bygga lokala/offlinebaserade agenter | 17 | 04, 05, 11 |
| Utforska protokoll och webbläsarautomatisering | 11, 15 | 10, 18 |

Tips: om du är ny på agenter bör du inte hoppa över lektionerna 01–06. De ger dig
den vokabulär du behöver för resten av kursen.

## Guide lektion för lektion

| Lektion | Vad du lär dig | Prova detta efter lektionen |
|--------|----------------|---------------------------|
| [01 - Introduktion till AI-agenter](./01-intro-to-ai-agents/README.md) | Vad som skiljer en agent från en grundläggande chattbot. | Beskriv din demoidé som en agent, inte bara en chattapp. |
| [02 - Agentramverk](./02-explore-agentic-frameworks/README.md) | Hur ramverk hjälper till med modeller, verktyg, tillstånd och arbetsflöden samt skillnaderna mellan Microsofts agenttyper. | Välj om din demo behöver en agent som körs i processen, en sparad promptagent, förhandsversionens harness-körmiljö eller en värdbaserad agent. |
| [03 - Agentiska designmönster](./03-agentic-design-patterns/README.md) | Vanliga mönster för att utforma agentbeteende. | Skissa upp användarens resa innan du skriver kod. |
| [04 - Verktygsanvändning](./04-tool-use/README.md) | Hur agenter anropar verktyg för att hämta data eller utföra åtgärder. | Definiera ett verktyg som din demoagent skulle behöva. |
| [05 - Agentisk RAG](./05-agentic-rag/README.md) | Hur hämtning förankrar agenters svar i dokument eller data. | Bestäm vilken kunskapskälla din demo bör söka i. |
| [06 - Tillförlitliga agenter](./06-building-trustworthy-agents/README.md) | Hur man lägger till skyddsräcken, tillsyn och säkrare beteende. | Lägg till en regel för när agenten först bör fråga användaren. |
| [07 - Planeringsdesign](./07-planning-design/README.md) | Hur agenter delar upp större mål i mindre steg. | Skriv en plan i tre steg för din demobegäran. |
| [08 - Design med flera agenter](./08-multi-agent/README.md) | Hur sekventiella beroenden och samtidiga arbetsflöden med förgrening och sammanföring samordnar specialiserade agenter. | Bestäm om agenter kan arbeta självständigt eller om en måste ta emot en annans utdata. |
| [09 - Metakognition](./09-metacognition/README.md) | Hur agenter kan granska och förbättra sina egna utdata. | Lägg till en sista självkontroll innan agenten svarar. |
| [10 - AI-agenter i produktion](./10-ai-agents-production/README.md) | Vad som förändras när en agent går från demo till produktion. | Lista vad du skulle övervaka: kvalitet, kostnad, latens och fel. |
| [11 - Agentprotokoll](./11-agentic-protocols/README.md) | Hur MCP, A2A och NLWeb kopplar agenter till verktyg, data och andra agenter. MCP-exemplen använder den aktuella Python SDK 2.x; anteckningsbokens arbetsflöde körs i processen och fjärrberoenden för A2A är valfria. | Identifiera var ett standardprotokoll skulle kunna förenkla integrationen och skilj lokalt samarbete från fjärrkommunikation via A2A. |
| [12 - Kontextteknik](./12-context-engineering/README.md) | Hur man väljer, begränsar, isolerar och hanterar kontext. | Bestäm vad som hör hemma i prompten och vad som bör utelämnas. |
| [13 - Agentminne](./13-agent-memory/README.md) | Hur agenter kan spara användbar information mellan interaktioner. | Välj en säker preferens som din demo skulle kunna komma ihåg. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Ramverksspecifika byggstenar för agenter och arbetsflöden samt värdtjänster för LangChain-/LangGraph-agenter i Microsoft Foundry. | Koppla stegen i din demo till ramverkskoncept. |
| [15 - Datoranvändande agenter](./15-browser-use/README.md) | Hur agenter kan interagera med webbläsare eller gränssnitt, inklusive verkliga exempel som Microsoft Project Opal. | Välj en webbläsaruppgift som fortfarande bör kräva användarbekräftelse. |
| [16 - Distribuera skalbara agenter](./16-deploying-scalable-agents/README.md) | Hur man tar en agent från prototyp till en skalbar, observerbar produktionsdistribution i Microsoft Foundry (värdbaserade agenter, modellroutning, cachelagring, utvärderingsgrindar, röktester). | Lista de produktionsaspekter som din demo fortfarande behöver: värdtjänster, routning, kostnad och utvärdering. |
| [17 - Skapa lokala AI-agenter](./17-creating-local-ai-agents/README.md) | Hur man bygger lokala agenter som körs helt på din dator med Foundry Local och Qwen (lokala verktyg, lokal RAG, lokal MCP). | Bestäm vilka delar av din demo som bör förbli privata och köras lokalt. |
| [18 - Säkra AI-agenter](./18-securing-ai-agents/README.md) | Hur man gör agentåtgärder mer granskningsbara och manipulationssäkra. | Bestäm vilka åtgärder i din demo som bör loggas eller förses med kvitton. |

## Validera distribuerade agenter med röktester

När du distribuerar en agent (lektion 16) är ett **röktest** det billigaste första
testet för att kontrollera att distributionen faktiskt svarar. Det här repot innehåller färdiga
kataloger under [tests/](./tests/README.md) för de distribuerbara agenterna i lektionerna
01, 04, 05 och 16, kopplade till
GitHub-åtgärden [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test).
Kör dem från fliken **Actions** efter att du har distribuerat lektionens agent.
Röktester är en första kontroll — offline- och onlineutvärdering (lektionerna 10 och 16)
visar hur *bra* agenten är.

## Centrala idéer förklarade på ett nybörjarvänligt sätt

### Verktyg

Ett verktyg är något som agenten kan anropa för att utföra arbete utanför modellen. Ett bra verktyg
har ett tydligt namn, en avgränsad uppgift, typade indata, förutsägbara utdata och ett säkert sätt
att hantera fel.

För kursassistentdemon kan ett verktyg vara:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG och kunskap

RAG hjälper agenten att svara utifrån källmaterial i stället för att gissa. I den här
kursen kan källmaterialet vara lektions-README-filer, kodexempel eller externa
resurser som länkas från lektionerna.

Använd RAG när svaret bör vara förankrat i dokument, data eller aktuella
projektfiler.

### Planering

Planering är användbar när begäran innehåller mer än ett steg. Håll planerna korta och
tillräckligt tydliga för att en utvecklare eller användare ska kunna granska dem.

För demon kan en plan vara:

1. Hitta lektioner som handlar om verktygsanvändning.
2. Sammanfatta de mest relevanta lektionerna.
3. Föreslå en övningsuppgift.

### Kontext

Kontext är det som modellen ser just nu. För lite kontext kan göra att agenten
missar viktiga detaljer. För mycket kontext kan göra agenten långsammare, dyrare
eller lättare att förvirra.

God kontextteknik innebär att välja rätt information för nästa modell-
anrop.

### Minne

Minne är information som sparas för senare. Spara inte allt. Spara information
endast när den är användbar, säker och enkel att uppdatera eller ta bort.

Det kan till exempel vara användbart att komma ihåg att "eleven föredrar Python-exempel".
Att komma ihåg känsliga personuppgifter är vanligtvis inte det.

### Utvärdering och observerbarhet

Utvärdering frågar: gjorde agenten rätt sak?

Observerbarhet frågar: kan vi se hur det gick till?

Håll koll på modell-anrop, verktygsanrop, hämtad kontext,
fördröjning, kostnad, fel och användarfeedback för agenter i produktion.

### Tillit och säkerhet

Tillförlitliga agenter behöver mer än en hjälpsam prompt. Använd verktyg med minsta möjliga behörighet,
mänskligt godkännande för åtgärder med stor påverkan, avidentifiering av data vid behov och loggar eller
kvitton för åtgärder som måste granskas.

## En granskningsrutin på 15 minuter

Använd den här rutinen efter varje lektion:

1. **Sammanfatta lektionen i en mening.**
2. **Nämn den nya agentförmågan.** Till exempel: verktygsanvändning, informationshämtning,
   planering, minne, observerbarhet eller säkerhet.
3. **Lägg till den i kursens hjälpdemo.** Vad förändras i demon nu?
4. **Hitta risken.** Vad kan gå fel om förmågan missbrukas?
5. **Skriv en testfråga.** Hur skulle du kontrollera att agenten beter sig väl?

## Snabb självkontroll

Försök besvara de här frågorna innan du går vidare:

1. Vad kan en agent göra som en vanlig chatbot inte kan göra på egen hand?
2. Vilket verktyg behöver din agent först, och varför?
3. Vilken kunskapskälla bör ligga till grund för agentens svar?
4. Vilken kontext bör ingå i nästa modell-anrop?
5. Vad bör agenten komma ihåg, och vad bör den undvika att lagra?
6. När bör agenten be om mänskligt godkännande?
7. Vilka loggar, spår eller kvitton skulle hjälpa dig att felsöka eller granska agenten senare?

## Föreslagen avslutande övning

I slutet av kursen bygger du en liten agent som hjälper en studerande att navigera i det här
arkivet.

Minsta version:

- Ta emot ett ämne från användaren.
- Hitta de mest relevanta lektionerna.
- Sammanfatta vad som bör läsas först.
- Föreslå en praktisk övningsuppgift.
- Visa vilka lektionsfiler eller länkar som användes.

Utökad version:

- Kom ihåg den studerandes föredragna programmeringsspråk.
- Använd en enkel plan innan du svarar.
- Lägg till ett självkontrollsteg före det slutliga svaret.
- Logga verktygsanrop och hämtade källor.
- Be om bekräftelse innan du startar webbläsaren eller utför UI-automatiseringsuppgifter.

Det här ger dig ett litet men realistiskt sätt att öva på verktyg, RAG, planering,
kontext, minne, observerbarhet och tillit i ett enda projekt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->