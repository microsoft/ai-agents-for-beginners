# AI-agenter i produktion: observerbarhet och utvärdering

[![AI-agenter i produktion](../../../translated_images/sv/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

När AI-agenter går från experimentella prototyper till verkliga tillämpningar blir det viktigt att kunna förstå deras beteende, övervaka deras prestanda och systematiskt utvärdera deras resultat.

## Lärandemål

När du har slutfört den här lektionen kommer du att kunna/förstå:
- Grundläggande begrepp inom observerbarhet och utvärdering av agenter
- Tekniker för att förbättra agenters prestanda, kostnader och effektivitet
- Vad och hur du systematiskt utvärderar dina AI-agenter
- Hur du kontrollerar kostnaderna när du driftsätter AI-agenter i produktion
- Hur du instrumenterar agenter som byggts med Microsoft Agent Framework

Målet är att ge dig kunskapen du behöver för att förvandla dina ”svarta lådor” till transparenta, hanterbara och tillförlitliga system.

_**Obs:** Det är viktigt att driftsätta AI-agenter som är säkra och pålitliga. Läs även lektionen [Bygga pålitliga AI-agenter](../06-building-trustworthy-agents/README.md) .._

## Spår och spann

Verktyg för observerbarhet, till exempel [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) representerar vanligtvis agentkörningar som spår och spann.

- **Spår** representerar en fullständig agentuppgift från början till slut (som att hantera en användarfråga).
- **Spann** är enskilda steg i spåret (som att anropa en språkmodell eller hämta data).

![Spårträd i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Utan observerbarhet kan en AI-agent kännas som en ”svart låda” – dess interna tillstånd och resonemang är ogenomskinliga, vilket gör det svårt att diagnostisera problem eller optimera prestandan. Med observerbarhet blir agenter ”glaslådor” som ger insyn, vilket är avgörande för att bygga förtroende och säkerställa att de fungerar som avsett. 

## Varför observerbarhet är viktigt i produktionsmiljöer

När AI-agenter flyttas till produktionsmiljöer uppstår nya utmaningar och krav. Observerbarhet är inte längre något som bara är trevligt att ha, utan en kritisk förmåga:

*   **Felsökning och rotorsaksanalys**: När en agent misslyckas eller ger ett oväntat resultat tillhandahåller verktyg för observerbarhet de spår som behövs för att hitta felets källa. Detta är särskilt viktigt för komplexa agenter som kan innefatta flera LLM-anrop, verktygsinteraktioner och villkorlig logik.
*   **Hantering av svarstid och kostnader**: AI-agenter förlitar sig ofta på LLM:er och andra externa API:er som debiteras per token eller anrop. Observerbarhet gör det möjligt att spåra dessa anrop exakt och hjälper till att identifiera åtgärder som är ovanligt långsamma eller dyra. Det gör det möjligt för team att optimera promptar, välja effektivare modeller eller utforma arbetsflöden på nytt för att hantera driftskostnader och säkerställa en bra användarupplevelse.
*   **Förtroende, säkerhet och regelefterlevnad**: I många tillämpningar är det viktigt att säkerställa att agenter beter sig säkert och etiskt. Observerbarhet ger ett granskningsspår över agentens åtgärder och beslut. Det kan användas för att upptäcka och begränsa problem som promptinjektion, generering av skadligt innehåll eller felaktig hantering av personligt identifierbar information (PII). Du kan till exempel granska spår för att förstå varför en agent gav ett visst svar eller använde ett specifikt verktyg.
*   **Kontinuerliga förbättringscykler**: Data om observerbarhet är grunden för en iterativ utvecklingsprocess. Genom att övervaka hur agenter presterar i verkligheten kan team identifiera förbättringsområden, samla in data för finjustering av modeller och validera effekten av ändringar. Detta skapar en återkopplingsslinga där insikter från produktionsmiljön via utvärdering online vägleder experiment och förfining offline, vilket gradvis förbättrar agentens prestanda.

## Viktiga mätvärden att följa

För att övervaka och förstå agenters beteende bör en rad mätvärden och signaler följas. De specifika mätvärdena kan variera beroende på agentens syfte, men några är viktiga i alla sammanhang.

Här är några av de vanligaste mätvärdena som verktyg för observerbarhet övervakar:

**Svarstid:** Hur snabbt svarar agenten? Långa väntetider påverkar användarupplevelsen negativt. Du bör mäta svarstiden för uppgifter och enskilda steg genom att spåra agentkörningar. En agent som till exempel tar 20 sekunder för alla modell-anrop kan snabbas upp genom att använda en snabbare modell eller köra modell-anrop parallellt.

**Kostnader:** Vad kostar en agentkörning? AI-agenter förlitar sig på LLM-anrop som debiteras per token eller på externa API:er. Frekvent användning av verktyg eller flera promptar kan snabbt öka kostnaderna. Om en agent till exempel anropar en LLM fem gånger för en marginell kvalitetsförbättring måste du bedöma om kostnaden är motiverad eller om du kan minska antalet anrop eller använda en billigare modell. Övervakning i realtid kan också hjälpa till att identifiera oväntade toppar (t.ex. buggar som orsakar överdrivet många API-anrop i loopar).

**Begärandefel:** Hur många begäranden misslyckades agenten med? Det kan handla om API-fel eller misslyckade verktygsanrop. För att göra agenten mer robust mot sådana fel i produktion kan du sedan konfigurera reservlösningar eller återförsök. Om till exempel LLM-leverantör A ligger nere växlar du till LLM-leverantör B som reserv.

**Användarfeedback:** Direkta användarutvärderingar ger värdefulla insikter. Det kan innefatta uttryckliga betyg (👍 tumme upp/👎 tumme ner, ⭐ 1–5 stjärnor) eller kommentarer i text. Konsekvent negativ feedback bör uppmärksamma dig, eftersom det är ett tecken på att agenten inte fungerar som förväntat. 

**Implicit användarfeedback:** Användarnas beteenden ger indirekt feedback även utan uttryckliga betyg. Det kan handla om att de omedelbart omformulerar en fråga, ställer samma fråga flera gånger eller klickar på en återförsöksknapp. Om du till exempel ser att användare ställer samma fråga upprepade gånger är det ett tecken på att agenten inte fungerar som förväntat.

**Träffsäkerhet:** Hur ofta ger agenten korrekta eller önskvärda resultat? Definitionerna av träffsäkerhet varierar (t.ex. korrekt problemlösning, träffsäker informationshämtning, användarnöjdhet). Det första steget är att definiera hur framgång ser ut för din agent. Du kan följa träffsäkerheten med automatiserade kontroller, utvärderingspoäng eller etiketter för slutförda uppgifter. Du kan till exempel märka spår som ”lyckades” eller ”misslyckades”. 

**Automatiserade utvärderingsmått:** Du kan också konfigurera automatiserade utvärderingar. Du kan till exempel använda en LLM för att poängsätta agentens resultat, exempelvis utifrån om det är hjälpsamt och korrekt eller inte. Det finns också flera bibliotek med öppen källkod som hjälper dig att poängsätta olika aspekter av agenten. Till exempel [RAGAS](https://docs.ragas.io/) för RAG-agenter eller [LLM Guard](https://github.com/protectai/llm-guard) för att upptäcka skadligt språk eller promptinjektion. 

I praktiken ger en kombination av dessa mätvärden den bästa helhetsbilden av en AI-agents tillstånd. I det här kapitlets [exempelanteckningsbok](./code_samples/10-expense_claim-demo.ipynb)visar vi hur dessa mätvärden ser ut i verkliga exempel, men först går vi igenom hur ett typiskt utvärderingsarbetsflöde ser ut.

## Instrumentera din agent

För att samla in spårningsdata behöver du instrumentera koden. Målet är att instrumentera agentkoden så att den skickar ut spår och mätvärden som kan fångas in, bearbetas och visualiseras av en plattform för observerbarhet.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) har blivit en branschstandard för LLM-observerbarhet. Den tillhandahåller API:er, SDK:er och verktyg för att generera, samla in och exportera telemetridata. 

Det finns många instrumenteringsbibliotek som omsluter befintliga agentramverk och gör det enkelt att exportera OpenTelemetry-spann till ett verktyg för observerbarhet. Microsoft Agent Framework har inbyggt stöd för OpenTelemetry. Nedan följer ett exempel på hur du instrumenterar en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Den [exempelanteckningsbok](./code_samples/10-expense_claim-demo.ipynb) i det här kapitlet visar hur du instrumenterar din MAF-agent.

**Skapa spann manuellt:** Instrumenteringsbibliotek ger en bra grund, men det finns ofta situationer där mer detaljerad eller anpassad information behövs. Du kan skapa spann manuellt för att lägga till anpassad programlogik. Ännu viktigare är att de kan berika spann som skapats automatiskt eller manuellt med anpassade attribut (även kallade taggar eller metadata). Dessa attribut kan innehålla verksamhetsspecifika data, mellanliggande beräkningar eller annan kontext som kan vara användbar vid felsökning eller analys, till exempel `user_id`, `session_id`, eller `model_version`.

Exempel på hur du skapar spår och spann manuellt med [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Utvärdering av agenter

Observerbarhet ger oss mätvärden, men utvärdering är processen att analysera dessa data (och genomföra tester) för att avgöra hur väl en AI-agent presterar och hur den kan förbättras. Med andra ord: när du väl har dessa spår och mätvärden, hur använder du dem för att bedöma agenten och fatta beslut? 

Regelbunden utvärdering är viktig eftersom AI-agenter ofta är icke-deterministiska och kan förändras (genom uppdateringar eller förändrat modellbeteende) – utan utvärdering vet du inte om din ”smarta agent” faktiskt gör sitt jobb bra eller om dess prestanda har försämrats.

Det finns två kategorier av utvärdering av AI-agenter: **utvärdering online** och **utvärdering offline**. Båda är värdefulla och kompletterar varandra. Vanligtvis börjar vi med utvärdering offline, eftersom det är det minsta som krävs innan någon agent driftsätts.

### Utvärdering offline

![Datasetobjekt i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Detta innebär att utvärdera agenten i en kontrollerad miljö, vanligtvis med testdataset och inte med användarfrågor i realtid. Du använder noggrant sammanställda dataset där du känner till det förväntade resultatet eller korrekta beteendet och kör sedan agenten på dessa. 

Om du till exempel har byggt en agent för matematiska problemlösningsuppgifter kan du ha ett [testdataset](https://huggingface.co/datasets/openai/gsm8k) med 100 problem och kända svar. Utvärdering offline utförs ofta under utvecklingen (och kan ingå i CI-/CD-pipelines) för att kontrollera förbättringar eller förebygga försämringar. Fördelen är att den är **repeterbar och ger tydliga mått på träffsäkerheten, eftersom du har facit**. Du kan också simulera användarfrågor och mäta agentens svar mot ideala svar eller använda automatiserade mått enligt beskrivningen ovan. 

Den största utmaningen med utvärdering offline är att se till att testdatasetet är heltäckande och fortsatt relevant – agenten kan prestera bra på ett fast testdataset men möta helt andra frågor i produktion. Därför bör du uppdatera testdataset med nya kantfall och exempel som speglar verkliga situationer. En blandning av små ”rökprov” och större utvärderingsdataset är användbar: små dataset för snabba kontroller och större dataset för bredare prestandamått.

### Utvärdering online 

![Översikt över mätvärden för observerbarhet](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Detta innebär att utvärdera agenten i en levande miljö, i verkliga situationer, det vill säga under faktisk användning i produktion. Utvärdering online innebär att övervaka agentens prestanda i verkliga användarinteraktioner och analysera resultaten kontinuerligt. 

Du kan till exempel följa framgångsgraden, användarnöjdheten eller andra mätvärden för trafik i realtid. Fördelen med utvärdering online är att den **fångar upp sådant som du kanske inte förutser i en testmiljö** – du kan observera hur modellen förändras över tid (om agentens effektivitet försämras när indatamönstren förändras) och upptäcka oväntade frågor eller situationer som inte fanns i testdata. Det ger en verklighetstrogen bild av hur agenten beter sig i praktiken. 

Utvärdering online innebär ofta att samla in implicit och uttrycklig användarfeedback, som vi nämnt, och eventuellt köra skuggtester eller/A/B-tester (där en ny version av agenten körs parallellt för att jämföras med den gamla). Utmaningen är att det kan vara svårt att få tillförlitliga etiketter eller poäng för interaktioner i realtid – du kanske måste förlita dig på användarfeedback eller nedströmsmått (som om användaren klickade på resultatet). 

### Kombinera de två

Utvärderingar online och offline utesluter inte varandra; de kompletterar varandra i hög grad. Insikter från övervakning online (t.ex. nya typer av användarfrågor som agenten hanterar dåligt) kan användas för att utöka och förbättra testdataset offline. Omvänt kan agenter som presterar bra i tester offline driftsättas med större tillförsikt och sedan övervakas online. 

Många team använder faktiskt en återkopplingsslinga: 

_utvärdera offline -> driftsätt -> övervaka online -> samla in nya fel -> lägg till i offline-datasetet -> förfina agenten -> upprepa_.

## Vanliga problem

När du driftsätter AI-agenter i produktion kan du stöta på olika utmaningar. Här är några vanliga problem och möjliga lösningar:

| **Problem**    | **Möjlig lösning**   |
| ------------- | ------------------ |
| AI-agenten utför inte uppgifter konsekvent | - Förfina prompten till AI-agenten och var tydlig med målen.<br>- Ta reda på om det kan hjälpa att dela upp uppgifterna i deluppgifter och låta flera agenter hantera dem. |
| AI-agenten hamnar i oändliga loopar  | - Se till att det finns tydliga villkor för avslut så att agenten vet när processen ska stoppas.<br>- För komplexa uppgifter som kräver resonemang och planering bör du använda en större modell som är specialiserad på resonemangsuppgifter. |
| AI-agentens verktygsanrop fungerar dåligt   | - Testa och validera verktygets resultat utanför agentsystemet.<br>- Förfina de definierade parametrarna, promptarna och verktygens namn.  |
| Multiagentssystemet presterar inte konsekvent | - Förfina promptarna till varje agent så att de är specifika och tydligt åtskilda från varandra.<br>- Bygg ett hierarkiskt system med en ”routningsagent” eller styragent som avgör vilken agent som är rätt för uppgiften. |

Många av dessa problem är lättare att upptäcka när observerbarhet finns på plats. Spåren och mätvärdena vi tog upp tidigare hjälper till att hitta exakt var i agentens arbetsflöde problemen uppstår, vilket gör felsökning och optimering mycket effektivare.

## Hantera kostnader

Här är några strategier för att hantera kostnaderna för att driftsätta AI-agenter i produktion:

**Använda mindre modeller:** Små språkmodeller (SLM:er) kan prestera väl i vissa agentbaserade användningsfall och sänker kostnaderna avsevärt. Som nämnts tidigare är det bästa sättet att förstå hur väl en SLM presterar för ditt användningsfall att bygga ett utvärderingssystem för att fastställa och jämföra prestandan med större modeller. Överväg att använda SLM:er för enklare uppgifter som avsiktsklassificering eller parameterextraktion, samtidigt som du reserverar större modeller för komplexa resonemang.

**Använda en routermodell:** En liknande strategi är att använda en mångfald av modeller och storlekar. Du kan använda en LLM/SLM eller en serverlös funktion för att dirigera förfrågningar utifrån komplexitet till de modeller som passar bäst. Det hjälper också till att sänka kostnaderna och samtidigt säkerställa prestanda för rätt uppgifter. Du kan till exempel dirigera enkla frågor till mindre och snabbare modeller och bara använda dyra, stora modeller för uppgifter som kräver komplexa resonemang.

**Cacha svar:** Att identifiera vanliga förfrågningar och uppgifter och tillhandahålla svaren innan de går igenom ditt agentbaserade system är ett bra sätt att minska mängden liknande förfrågningar. Du kan till och med implementera ett flöde som med hjälp av enklare AI-modeller identifierar hur lik en förfrågan är dina cachade förfrågningar. Den här strategin kan sänka kostnaderna avsevärt för vanliga frågor eller återkommande arbetsflöden.

## Låt oss se hur detta fungerar i praktiken

För att köra [utvärderingsanteckningsboken för Foundry](./code_samples/10-python-agent-framework.ipynb), slutför [kurskonfigurationen](../00-course-setup/README.md#verify-your-setup). Utvärderaren använder samma modelldistribution och kräver ingen extern telemetritjänst.

I [exempelanteckningsboken i det här avsnittet](./code_samples/10-expense_claim-demo.ipynb)kommer vi att se exempel på hur vi kan använda observerbarhetsverktyg för att övervaka och utvärdera vår agent.


### Har du fler frågor om AI-agenter i produktion?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra deltagare, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.

## Redo att leverera?

Nu vet du hur du observerar en agent med spårningar, spann och mätvärden samt hur du utvärderar den offline och online. Dessa idéer bygger vidare på varandra i senare lektioner, bland annat lektion 16 om driftsättning i stor skala. Om du vill gå en separat, heltäckande kurs som samlar produktionsmetoderna kring en enda agent kan du utforska:

**[Bygg AI-agenter från grunden till produktion](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** är utformad för att följas i ordning och använder ett enda exempel: en **agent för introduktion av utvecklare**. Den tar agenten genom hela livscykeln:

- **Utforma**, sedan **bygg** med Microsoft Agent Framework.
- **Utvärdera** i Microsoft Foundry och tillämpa lektionens idéer för offline- och onlineutvärdering.
- **Distribuera** den som en värdbaserad agent och gör den redo för produktion: styrning, minne, en verktygslåda via MCP och A2A.

Den här kursen introducerar produktionskoncept i flera lektioner, medan Zero To Production samlar dem i en heltäckande resa med en enda agent.

## Föregående lektion

[Designmönster för metakognition](../09-metacognition/README.md)

## Nästa lektion

[Agentprotokoll](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->