# AI-agenter i produktion: observerbarhet och utvärdering

[![AI-agenter i produktion](../../../translated_images/sv/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

När AI-agenter går från experimentella prototyper till verkliga tillämpningar blir det viktigt att kunna förstå deras beteende, övervaka deras prestanda och systematiskt utvärdera deras resultat.

## Lärandemål

När du har slutfört den här lektionen kommer du att kunna/förstå:
- Grundläggande begrepp inom agentobserverbarhet och utvärdering
- Tekniker för att förbättra agenters prestanda, kostnader och effektivitet
- Vad och hur du systematiskt ska utvärdera dina AI-agenter
- Hur du håller kostnaderna under kontroll när du driftsätter AI-agenter i produktion
- Hur du instrumenterar agenter som byggts med Microsoft Agent Framework

Målet är att ge dig kunskapen du behöver för att omvandla dina ”svarta lådor” till transparenta, hanterbara och tillförlitliga system.

_**Obs:** Det är viktigt att driftsätta AI-agenter som är säkra och pålitliga. Ta även en titt på lektionen [Bygga pålitliga AI-agenter](../06-building-trustworthy-agents/README.md) också._

## Spår och spann

Verktyg för observerbarhet som [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) visar vanligtvis agentkörningar som spår och spann.

- **Spår** representerar en fullständig agentuppgift från början till slut (som att hantera en användarfråga).
- **Spann** är enskilda steg i spåret (som att anropa en språkmodell eller hämta data).

![Spårträd i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Utan observerbarhet kan en AI-agent kännas som en ”svart låda” – dess interna tillstånd och resonemang är ogenomskinliga, vilket gör det svårt att diagnostisera problem eller optimera prestandan. Med observerbarhet blir agenter ”glaslådor” som ger insyn, vilket är avgörande för att bygga förtroende och säkerställa att de fungerar som avsett. 

## Varför observerbarhet är viktigt i produktionsmiljöer

När AI-agenter flyttas till produktionsmiljöer uppstår en ny uppsättning utmaningar och krav. Observerbarhet är inte längre något som bara är ”bra att ha”, utan en avgörande förmåga:

*   **Felsökning och rotorsaksanalys**: När en agent misslyckas eller ger ett oväntat resultat tillhandahåller verktyg för observerbarhet de spår som behövs för att hitta källan till felet. Detta är särskilt viktigt för komplexa agenter som kan innefatta flera LLM-anrop, verktygsinteraktioner och villkorslogik.
*   **Hantering av svarstid och kostnader**: AI-agenter förlitar sig ofta på LLM:er och andra externa API:er som debiteras per token eller anrop. Observerbarhet möjliggör exakt spårning av dessa anrop och hjälper till att identifiera åtgärder som är överdrivet långsamma eller dyra. Det gör det möjligt för team att optimera promptar, välja effektivare modeller eller utforma arbetsflöden på nytt för att hantera driftskostnader och säkerställa en bra användarupplevelse.
*   **Förtroende, säkerhet och regelefterlevnad**: I många tillämpningar är det viktigt att säkerställa att agenter beter sig säkert och etiskt. Observerbarhet ger en granskningslogg över agenternas åtgärder och beslut. Den kan användas för att upptäcka och begränsa problem som promptinjektion, generering av skadligt innehåll eller felaktig hantering av personligt identifierbar information (PII). Du kan till exempel granska spår för att förstå varför en agent gav ett visst svar eller använde ett specifikt verktyg.
*   **Kontinuerliga förbättringscykler**: Observerbarhetsdata utgör grunden för en iterativ utvecklingsprocess. Genom att övervaka hur agenter presterar i verkligheten kan team identifiera förbättringsområden, samla in data för finjustering av modeller och validera effekten av ändringar. Detta skapar en återkopplingsslinga där insikter från produktionsmiljön och utvärdering online vägleder experiment och förfining offline, vilket successivt förbättrar agenternas prestanda.

## Viktiga mätvärden att följa

För att övervaka och förstå agenters beteende bör man följa en rad olika mätvärden och signaler. De specifika mätvärdena kan variera beroende på agentens syfte, men vissa är viktiga i alla sammanhang.

Här är några av de vanligaste mätvärdena som verktyg för observerbarhet övervakar:

**Svarstid:** Hur snabbt svarar agenten? Långa väntetider påverkar användarupplevelsen negativt. Mät svarstiden för uppgifter och enskilda steg genom att spåra agentkörningar. En agent som till exempel behöver 20 sekunder för alla modellens anrop kan snabbas upp genom att använda en snabbare modell eller köra anropen parallellt.

**Kostnader:** Vad kostar varje agentkörning? AI-agenter förlitar sig på LLM-anrop som debiteras per token eller på externa API:er. Frekvent användning av verktyg eller flera promptar kan snabbt öka kostnaderna. Om en agent till exempel anropar en LLM fem gånger för en marginell kvalitetsförbättring måste du bedöma om kostnaden är motiverad eller om du kan minska antalet anrop eller använda en billigare modell. Övervakning i realtid kan också hjälpa till att upptäcka oväntade ökningar (t.ex. buggar som orsakar alltför många API-anrop i en loop).

**Begärandefel:** Hur många begäranden misslyckades agenten med? Det kan handla om API-fel eller misslyckade verktygsanrop. För att göra agenten mer robust mot sådana fel i produktion kan du konfigurera reservlösningar eller återförsök. Om till exempel LLM-leverantör A ligger nere kan du växla till LLM-leverantör B som reserv.

**Användarfeedback:** Direkta användarutvärderingar ger värdefulla insikter. Det kan till exempel vara uttryckliga betyg (👍 tumme upp/👎 tumme ner, ⭐ 1–5 stjärnor) eller skriftliga kommentarer. Konsekvent negativ feedback bör uppmärksamma dig, eftersom det är ett tecken på att agenten inte fungerar som förväntat. 

**Indirekt användarfeedback:** Användarnas beteenden ger indirekt feedback även utan uttryckliga betyg. Det kan till exempel handla om att de omedelbart formulerar om en fråga, upprepar frågor eller klickar på en knapp för att försöka igen. Om användarna till exempel upprepade gånger ställer samma fråga är det ett tecken på att agenten inte fungerar som förväntat.

**Noggrannhet:** Hur ofta ger agenten korrekta eller önskvärda resultat? Definitionerna av noggrannhet varierar (t.ex. korrekthet i problemlösning, träffsäkerhet vid informationshämtning, användarnöjdhet). Det första steget är att definiera hur framgång ser ut för din agent. Du kan följa noggrannheten med automatiserade kontroller, utvärderingspoäng eller etiketter för slutförda uppgifter. Du kan till exempel märka spår som ”lyckades” eller ”misslyckades”. 

**Automatiserade utvärderingsmått:** Du kan också konfigurera automatiserade utvärderingar. Du kan till exempel använda en LLM för att poängsätta agentens resultat, till exempel utifrån om det är användbart, korrekt eller inte. Det finns också flera bibliotek med öppen källkod som hjälper dig att poängsätta olika aspekter av agenten. Till exempel [RAGAS](https://docs.ragas.io/) för RAG-agenter eller [LLM Guard](https://github.com/protectai/llm-guard) för att upptäcka skadligt språk eller promptinjektion. 

I praktiken ger en kombination av dessa mätvärden den bästa överblicken över en AI-agents hälsa. I kapitlets [exempelanteckningsbok](./code_samples/10-expense_claim-demo.ipynb)visar vi hur de här mätvärdena ser ut i verkliga exempel, men först går vi igenom hur ett typiskt utvärderingsflöde ser ut.

## Instrumentera din agent

För att samla in spårningsdata behöver du instrumentera koden. Målet är att instrumentera agentkoden så att den genererar spår och mätvärden som kan samlas in, bearbetas och visualiseras av en plattform för observerbarhet.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) har blivit en branschstandard för LLM-observerbarhet. Den tillhandahåller en uppsättning API:er, SDK:er och verktyg för att generera, samla in och exportera telemetridata. 

Det finns många instrumenteringsbibliotek som omsluter befintliga agentramverk och gör det enkelt att exportera OpenTelemetry-spann till ett verktyg för observerbarhet. Microsoft Agent Framework har inbyggt stöd för OpenTelemetry. Nedan följer ett exempel på hur du instrumenterar en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Den här [exempelanteckningsboken](./code_samples/10-expense_claim-demo.ipynb) i det här kapitlet visar hur du instrumenterar din MAF-agent.

**Skapa spann manuellt:** Instrumenteringsbibliotek ger en bra grund, men det finns ofta situationer där mer detaljerad eller anpassad information behövs. Du kan skapa spann manuellt för att lägga till anpassad programlogik. Ännu viktigare är att du kan komplettera automatiskt eller manuellt skapade spann med anpassade attribut (även kallade taggar eller metadata). Attributen kan innehålla verksamhetsspecifika data, mellanliggande beräkningar eller annan kontext som kan vara användbar vid felsökning eller analys, till exempel `user_id`, `session_id`, eller `model_version`.

Exempel på hur du skapar spår och spann manuellt med [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Utvärdering av agenter

Observerbarhet ger oss mätvärden, men utvärdering är processen att analysera dessa data (och genomföra tester) för att avgöra hur väl en AI-agent presterar och hur den kan förbättras. Med andra ord: när du väl har spåren och mätvärdena, hur använder du dem för att bedöma agenten och fatta beslut? 

Regelbunden utvärdering är viktig eftersom AI-agenter ofta är icke-deterministiska och kan förändras (genom uppdateringar eller förändrat modellbeteende) – utan utvärdering vet du inte om din ”smarta agent” faktiskt gör sitt jobb bra eller om dess prestanda har försämrats.

Det finns två kategorier av utvärdering av AI-agenter: **utvärdering online** och **utvärdering offline**. Båda är värdefulla och kompletterar varandra. Vanligtvis börjar vi med utvärdering offline, eftersom det är det minsta nödvändiga steget innan en agent driftsätts.

### Utvärdering offline

![Datasetobjekt i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Det innebär att agenten utvärderas i en kontrollerad miljö, vanligtvis med testdataset och inte med användarfrågor i realtid. Du använder utvalda dataset där du känner till det förväntade resultatet eller det korrekta beteendet och kör sedan agenten på dem. 

Om du till exempel har byggt en agent som löser matematiska textproblem kan du ha ett [testdataset](https://huggingface.co/datasets/openai/gsm8k) med 100 problem med kända svar. Utvärdering offline görs ofta under utvecklingen (och kan ingå i/CI/CD-pipelines) för att kontrollera förbättringar eller skydda mot försämringar. Fördelen är att utvärderingen är **upprepningsbar och ger tydliga noggrannhetsmått eftersom du har facit**. Du kan också simulera användarfrågor och jämföra agentens svar med idealiska svar, eller använda automatiserade mätvärden enligt beskrivningen ovan. 

Den största utmaningen med utvärdering offline är att säkerställa att testdatasetet är heltäckande och fortsätter att vara relevant – agenten kan prestera väl på en fast testmängd men möta helt andra frågor i produktion. Därför bör du uppdatera testmängderna med nya gränsfall och exempel som speglar verkliga situationer. Det är användbart att kombinera små ”röktest”-fall med större utvärderingsmängder: små mängder för snabba kontroller och större mängder för bredare prestandamått.

### Utvärdering online 

![Översikt över mätvärden för observerbarhet](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Detta innebär att agenten utvärderas i en aktiv miljö i verkligheten, det vill säga under faktisk användning i produktion. Utvärdering online omfattar kontinuerlig övervakning av agentens prestanda vid verkliga användarinteraktioner och analys av resultaten. 

Du kan till exempel följa framgångsfrekvens, användarnöjdhet eller andra mätvärden för verklig trafik. Fördelen med utvärdering online är att den **fångar upp sådant du kanske inte förutsett i en testmiljö** – du kan observera hur modellen förändras över tid (om agentens effektivitet försämras när indatamönstren skiftar) och upptäcka oväntade frågor eller situationer som inte fanns med i testdata. Det ger en sann bild av hur agenten beter sig i verkligheten. 

Utvärdering online omfattar ofta insamling av indirekt och direkt användarfeedback, enligt beskrivningen, och eventuellt skuggtester eller A/B-tester (där en ny version av agenten körs parallellt för att jämföras med den gamla). Utmaningen är att det kan vara svårt att få tillförlitliga etiketter eller poäng för interaktioner i realtid – du kan behöva förlita dig på användarfeedback eller mätvärden från efterföljande steg (som om användaren klickade på resultatet). 

### Kombinera de två

Utvärderingar online och offline utesluter inte varandra; de kompletterar varandra i hög grad. Insikter från övervakning online (t.ex. nya typer av användarfrågor som agenten hanterar dåligt) kan användas för att utöka och förbättra testdataset för utvärdering offline. Omvänt kan agenter som presterar väl i tester offline driftsättas med större trygghet och övervakas online. 

Faktum är att många team använder en cykel: 

_utvärdera offline –> driftsätt –> övervaka online –> samla in nya fel –> lägg till i offline-datasetet –> förfina agenten –> upprepa_.

## Vanliga problem

När du driftsätter AI-agenter i produktion kan du stöta på olika utmaningar. Här är några vanliga problem och möjliga lösningar:

| **Problem**    | **Möjlig lösning**   |
| ------------- | ------------------ |
| AI-agenten utför inte uppgifter konsekvent | - Förfina prompten till AI-agenten och var tydlig med målen.<br>- Identifiera om det kan hjälpa att dela upp uppgifterna i deluppgifter och låta flera agenter hantera dem. |
| AI-agenten fastnar i oändliga loopar  | - Se till att det finns tydliga villkor för när agenten ska avsluta, så att den vet när processen ska stoppas.<br>- Använd en större modell som är specialiserad på resonemangsuppgifter för komplexa uppgifter som kräver resonemang och planering. |
| AI-agentens verktygsanrop fungerar dåligt   | - Testa och validera verktygets resultat utanför agentsystemet.<br>- Förfina verktygens definierade parametrar, promptar och namn.  |
| Multiagentsystemet presterar inte konsekvent | - Förfina promptarna till varje agent så att de är specifika och tydligt åtskilda från varandra.<br>- Bygg ett hierarkiskt system med en ”routningsagent” eller styrenhetsagent som avgör vilken agent som är rätt för uppgiften. |

Många av dessa problem kan upptäckas mer effektivt om observerbarhet finns på plats. Spåren och mätvärdena vi tog upp tidigare hjälper dig att hitta exakt var i agentens arbetsflöde problemen uppstår, vilket gör felsökning och optimering mycket effektivare.

## Hantera kostnader

Här är några strategier för att hantera kostnaderna för att driftsätta AI-agenter i produktion:

**Använda mindre modeller:** Små språkmodeller (SLM:er) kan prestera bra för vissa agentiska användningsområden och sänka kostnaderna avsevärt. Som nämnts tidigare är det bästa sättet att förstå hur väl en SLM fungerar för ditt användningsfall att skapa ett utvärderingssystem för att fastställa och jämföra prestandan med större modeller. Överväg att använda SLM:er för enklare uppgifter som avsiktsklassificering eller parameterextraktion, och spara de större modellerna för komplexa resonemang.

**Använda en routermodell:** En liknande strategi är att använda en mångfald av modeller i olika storlekar. Du kan använda en LLM/SLM eller serverlös funktion för att dirigera förfrågningar baserat på komplexitet till de modeller som passar bäst. Detta hjälper också till att minska kostnaderna och samtidigt säkerställa prestanda för rätt uppgifter. Du kan till exempel dirigera enkla frågor till mindre, snabbare modeller och bara använda dyra, stora modeller för komplexa resonemangsuppgifter.

**Cacha svar:** Att identifiera vanliga förfrågningar och uppgifter och tillhandahålla svaren innan de går igenom ditt agentiska system är ett bra sätt att minska mängden liknande förfrågningar. Du kan till och med implementera ett flöde som identifierar hur lik en förfrågan är dina cachade förfrågningar med hjälp av enklare AI-modeller. Den här strategin kan sänka kostnaderna avsevärt för vanliga frågor eller återkommande arbetsflöden.

## Låt oss se hur det fungerar i praktiken

Om du vill köra [Foundry-utvärderingsanteckningsboken](./code_samples/10-python-agent-framework.ipynb), slutför [kurskonfigurationen](../00-course-setup/README.md#verify-your-setup). Utvärderaren använder samma modelldistribution och kräver ingen extern telemetritjänst.

I [exempelanteckningsboken för det här avsnittet](./code_samples/10-expense_claim-demo.ipynb), ser vi exempel på hur vi kan använda observerbarhetsverktyg för att övervaka och utvärdera vår agent.


### Har du fler frågor om AI-agenter i produktion?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra deltagare, delta i frågestunder och få svar på dina frågor om AI-agenter.

## Redo att lansera?

Nu vet du hur du observerar en agent med spårningar, spann och mätvärden samt hur du utvärderar den offline och online. Dessa idéer bygger vidare på varandra i senare lektioner, bland annat lektion 16 om distribution i stor skala. Om du vill gå en separat, heltäckande kurs som sammanför produktionsmetoder kring en enda agent kan du utforska:

**[Bygg AI-agenter från grunden till produktion](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** är utformad för att följas i ordning, med ett enda exempel: en **agent för introduktion av utvecklare**. Den tar agenten genom hela livscykeln:

- **Design**, och sedan **bygge** med Microsoft Agent Framework.
- **Utvärdering** i Microsoft Foundry, där idéerna om offline- och onlineutvärdering från den här lektionen tillämpas.
- **Distribution** som en värdbaserad agent och förberedelse för produktion: styrning, minne, en verktygslåda via MCP och A2A.

Den här kursen introducerar produktionskoncept i flera lektioner, medan Zero To Production sammanför dem i en heltäckande resa från början till slut med en enda agent.

## Föregående lektion

[Metakognitivt designmönster](../09-metacognition/README.md)

## Nästa lektion

[Agentiska protokoll](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->