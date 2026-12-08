# AI-agenter i produktion: observerbarhet och utvärdering

[![AI-agenter i produktion](../../../translated_images/sv/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

När AI-agenter går från experimentella prototyper till verkliga tillämpningar blir det viktigt att kunna förstå deras beteende, övervaka deras prestanda och systematiskt utvärdera deras resultat.

## Lärandemål

När du har slutfört den här lektionen kommer du att känna till/förstå:
- Grundläggande begrepp inom observerbarhet och utvärdering av agenter
- Tekniker för att förbättra agenters prestanda, kostnader och effektivitet
- Vad och hur du systematiskt ska utvärdera dina AI-agenter
- Hur du kontrollerar kostnaderna när du driftsätter AI-agenter i produktion
- Hur du instrumenterar agenter som byggts med Microsoft Agent Framework

Målet är att ge dig kunskapen som krävs för att omvandla dina agenter av typen "svart låda" till transparenta, hanterbara och tillförlitliga system.

_**Obs!** Det är viktigt att driftsätta AI-agenter som är säkra och pålitliga. Ta också en titt på lektionen [Bygga pålitliga AI-agenter](../06-building-trustworthy-agents/README.md)._

## Spår och spann

Verktyg för observerbarhet som [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) representerar vanligtvis agentkörningar som spår och spann.

- **Spår** representerar en fullständig agentuppgift från början till slut (till exempel hantering av en användarfråga).
- **Spann** är enskilda steg i spåret (till exempel att anropa en språkmodell eller hämta data).

![Spårträd i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Utan observerbarhet kan en AI-agent kännas som en "svart låda" – dess interna tillstånd och resonemang är ogenomskinliga, vilket gör det svårt att diagnostisera problem eller optimera prestandan. Med observerbarhet blir agenter "glaslådor" som erbjuder den transparens som är avgörande för att skapa förtroende och säkerställa att de fungerar som avsett. 

## Varför observerbarhet är viktigt i produktionsmiljöer

Att överföra AI-agenter till produktionsmiljöer medför nya utmaningar och krav. Observerbarhet är inte längre något som bara är "bra att ha", utan en kritisk förmåga:

*   **Felsökning och rotorsaksanalys**: När en agent misslyckas eller ger ett oväntat resultat tillhandahåller verktyg för observerbarhet de spår som behövs för att hitta källan till felet. Det är särskilt viktigt för komplexa agenter som kan innefatta flera LLM-anrop, verktygsinteraktioner och villkorad logik.
*   **Hantering av svarstid och kostnader**: AI-agenter förlitar sig ofta på LLM:er och andra externa API:er som debiteras per token eller anrop. Observerbarhet möjliggör noggrann spårning av dessa anrop och hjälper till att identifiera åtgärder som är orimligt långsamma eller dyra. På så sätt kan team optimera prompter, välja effektivare modeller eller omforma arbetsflöden för att hantera driftskostnader och säkerställa en bra användarupplevelse.
*   **Förtroende, säkerhet och regelefterlevnad**: I många tillämpningar är det viktigt att säkerställa att agenter beter sig säkert och etiskt. Observerbarhet ger en granskningslogg över agentens åtgärder och beslut. Den kan användas för att upptäcka och begränsa problem som promptinjektion, generering av skadligt innehåll eller felaktig hantering av personligt identifierbar information (PII). Du kan till exempel granska spår för att förstå varför en agent gav ett visst svar eller använde ett specifikt verktyg.
*   **Kontinuerliga förbättringscykler**: Data om observerbarhet utgör grunden för en iterativ utvecklingsprocess. Genom att övervaka hur agenter presterar i verkligheten kan team identifiera förbättringsområden, samla in data för finjustering av modeller och validera effekten av ändringar. Detta skapar en återkopplingsslinga där insikter från produktionsmiljön genom utvärdering online används för experiment och förfining offline, vilket leder till successivt bättre agentprestanda.

## Viktiga mätvärden att följa

För att övervaka och förstå agenters beteende bör en rad mätvärden och signaler följas. De specifika mätvärdena kan variera beroende på agentens syfte, men vissa är viktiga i alla sammanhang.

Här är några av de vanligaste mätvärdena som verktyg för observerbarhet övervakar:

**Svarstid:** Hur snabbt svarar agenten? Långa väntetider påverkar användarupplevelsen negativt. Du bör mäta svarstiden för uppgifter och enskilda steg genom att spåra agentkörningar. En agent som till exempel lägger 20 sekunder på alla modell-anrop kan göras snabbare genom att använda en snabbare modell eller köra modell-anrop parallellt.

**Kostnader:** Vad kostar varje agentkörning? AI-agenter förlitar sig på LLM-anrop som debiteras per token eller på externa API:er. Frekvent användning av verktyg eller flera prompter kan snabbt öka kostnaderna. Om en agent till exempel anropar en LLM fem gånger för en marginell kvalitetsförbättring måste du bedöma om kostnaden är motiverad, eller om du kan minska antalet anrop eller använda en billigare modell. Övervakning i realtid kan också hjälpa till att identifiera oväntade kostnadstoppar (t.ex. buggar som orsakar överdrivna API-loopar).

**Begärandefel:** Hur många begäranden misslyckades agenten med? Det kan handla om API-fel eller misslyckade verktygsanrop. För att göra agenten mer robust mot sådana fel i produktion kan du konfigurera reservlösningar eller återförsök. Om till exempel LLM-leverantör A inte fungerar kan du växla till LLM-leverantör B som reserv.

**Användarfeedback:** Genom att införa direkta användarutvärderingar får du värdefulla insikter. Det kan handla om uttryckliga betyg (👍tummen upp/👎tummen ner, ⭐1–5 stjärnor) eller skriftliga kommentarer. Konsekvent negativ feedback bör uppmärksamma dig, eftersom det är ett tecken på att agenten inte fungerar som förväntat. 

**Implicit användarfeedback:** Användarnas beteenden ger indirekt feedback även utan uttryckliga betyg. Det kan handla om att de omedelbart formulerar om en fråga, upprepar frågor eller klickar på en återförsöksknapp. Om du till exempel ser att användare upprepade gånger ställer samma fråga är det ett tecken på att agenten inte fungerar som förväntat.

**Noggrannhet:** Hur ofta ger agenten korrekta eller önskvärda resultat? Definitioner av noggrannhet varierar (t.ex. korrekt problemlösning, noggrannhet vid informationshämtning eller användarnöjdhet). Det första steget är att definiera hur framgång ser ut för din agent. Du kan följa noggrannheten med automatiserade kontroller, utvärderingspoäng eller etiketter för slutförda uppgifter. Du kan till exempel märka spår som "lyckades" eller "misslyckades". 

**Automatiserade utvärderingsmått:** Du kan också konfigurera automatiserade utvärderingar. Du kan till exempel använda en LLM för att poängsätta agentens resultat och bedöma om det är hjälpsamt, korrekt eller inte. Det finns också flera bibliotek med öppen källkod som hjälper dig att poängsätta olika aspekter av agenten. Exempelvis [RAGAS](https://docs.ragas.io/) för RAG-agenter eller [LLM Guard](https://github.com/protectai/llm-guard) för att upptäcka skadligt språk eller promptinjektion. 

I praktiken ger en kombination av dessa mätvärden den bästa helhetsbilden av en AI-agents tillstånd. I [exempelanteckningsboken](./code_samples/10-expense_claim-demo.ipynb) i det här kapitlet visar vi hur dessa mätvärden ser ut i verkliga exempel, men först går vi igenom hur ett typiskt utvärderingsflöde ser ut.

## Instrumentera din agent

För att samla in spårningsdata behöver du instrumentera koden. Målet är att instrumentera agentkoden så att den genererar spår och mätvärden som kan samlas in, bearbetas och visualiseras av en plattform för observerbarhet.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) har blivit en branschstandard för observerbarhet av LLM:er. Den tillhandahåller en uppsättning API:er, SDK:er och verktyg för att generera, samla in och exportera telemetridata. 

Det finns många instrumenteringsbibliotek som omsluter befintliga agentramverk och gör det enkelt att exportera OpenTelemetry-spann till ett verktyg för observerbarhet. Microsoft Agent Framework integreras inbyggt med OpenTelemetry. Nedan följer ett exempel på instrumentering av en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Exempelanteckningsboken](./code_samples/10-expense_claim-demo.ipynb) i det här kapitlet visar hur du instrumenterar din MAF-agent.

**Manuell skapning av spann:** Instrumenteringsbibliotek ger en bra grund, men det finns ofta fall där mer detaljerad eller anpassad information behövs. Du kan skapa spann manuellt för att lägga till anpassad programlogik. Ännu viktigare är att de kan berika automatiskt eller manuellt skapade spann med anpassade attribut (även kallade taggar eller metadata). Dessa attribut kan innehålla verksamhetsspecifika data, mellanliggande beräkningar eller sammanhang som kan vara användbara vid felsökning eller analys, till exempel `user_id`, `session_id` eller `model_version`.

Exempel på hur du skapar spår och spann manuellt med [Langfuses Python-SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentutvärdering

Observerbarhet ger oss mätvärden, men utvärdering är processen där vi analyserar dessa data (och utför tester) för att avgöra hur väl en AI-agent presterar och hur den kan förbättras. Med andra ord: när du väl har dessa spår och mätvärden, hur använder du dem för att bedöma agenten och fatta beslut? 

Regelbunden utvärdering är viktig eftersom AI-agenter ofta är icke-deterministiska och kan utvecklas (genom uppdateringar eller förändringar i modellens beteende) – utan utvärdering vet du inte om din "smarta agent" faktiskt utför sitt jobb väl eller om dess prestanda har försämrats.

Det finns två kategorier av utvärdering för AI-agenter: **utvärdering online** och **utvärdering offline**. Båda är värdefulla och kompletterar varandra. Vi börjar vanligtvis med utvärdering offline, eftersom detta är det minsta nödvändiga steget innan en agent driftsätts.

### Utvärdering offline

![Datamängdsobjekt i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Det här innebär att agenten utvärderas i en kontrollerad miljö, vanligtvis med hjälp av testdatamängder i stället för frågor från faktiska användare. Du använder utvalda datamängder där du känner till det förväntade resultatet eller korrekta beteendet och kör sedan agenten mot dem. 

Om du till exempel har byggt en agent för matematiska textuppgifter kan du ha en [testdatamängd](https://huggingface.co/datasets/openai/gsm8k) med 100 problem som har kända svar. Utvärdering offline görs ofta under utvecklingen (och kan ingå i CI/CD-pipelines) för att kontrollera förbättringar eller skydda mot försämringar. Fördelen är att den är **repeterbar och att du kan få tydliga noggrannhetsmått eftersom du har facit**. Du kan också simulera användarfrågor och mäta agentens svar mot ideala svar eller använda automatiserade mått enligt beskrivningen ovan. 

Den största utmaningen med utvärdering offline är att se till att testdatamängden är heltäckande och förblir relevant – agenten kan prestera bra på en fast testmängd men möta helt andra frågor i produktion. Därför bör du hålla testmängderna uppdaterade med nya specialfall och exempel som speglar verkliga scenarier​. Det är användbart att blanda små "röktest"-fall med större utvärderingsmängder: små mängder för snabba kontroller och större för bredare prestandamått​.

### Utvärdering online 

![Översikt över mätvärden för observerbarhet](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Det här innebär att agenten utvärderas i en aktiv miljö i verkligheten, det vill säga under faktisk användning i produktion. Utvärdering online innebär att agentens prestanda vid verkliga användarinteraktioner övervakas och att resultaten analyseras löpande. 

Du kan till exempel följa framgångsgrader, användarnöjdhetspoäng eller andra mätvärden för faktisk trafik. Fördelen med utvärdering online är att den **fångar upp sådant som du kanske inte kan förutse i en labbmiljö** – du kan observera modellförskjutning över tid (om agentens effektivitet försämras när indatamönstren ändras) och upptäcka oväntade frågor eller situationer som inte fanns i testdata​. Den ger en sann bild av hur agenten beter sig i verkligheten. 

Utvärdering online innefattar ofta insamling av implicit och uttrycklig användarfeedback, enligt beskrivningen ovan, och eventuellt körning av skuggtester eller A/B-tester (där en ny version av agenten körs parallellt för att jämföras med den gamla). Utmaningen är att det kan vara svårt att få tillförlitliga etiketter eller poäng för interaktioner i realtid – du kan behöva förlita dig på användarfeedback eller mätvärden från efterföljande steg (t.ex. om användaren klickade på resultatet). 

### Kombinera de två

Utvärderingar online och offline utesluter inte varandra; de kompletterar varandra i hög grad. Insikter från övervakning online (t.ex. nya typer av användarfrågor som agenten hanterar dåligt) kan användas för att utöka och förbättra testdatamängder offline. Omvänt kan agenter som presterar bra i tester offline driftsättas med större tillförsikt och övervakas online. 

Många team använder faktiskt en återkommande cykel: 

_utvärdera offline -> driftsätt -> övervaka online -> samla in nya felutfall -> lägg till dem i datamängden offline -> förfina agenten -> upprepa_.

## Vanliga problem

När du driftsätter AI-agenter i produktion kan du stöta på olika utmaningar. Här är några vanliga problem och möjliga lösningar:

| **Problem**    | **Möjlig lösning**   |
| ------------- | ------------------ |
| AI-agenten utför inte uppgifter konsekvent | - Förfina prompten som ges till AI-agenten; var tydlig med målen.<br>- Identifiera var det kan vara till hjälp att dela upp uppgifterna i deluppgifter och låta flera agenter hantera dem. |
| AI-agenten fastnar i oändliga loopar  | - Se till att det finns tydliga villkor för avslut så att agenten vet när processen ska stoppas.<br>- Använd en större modell som är specialiserad på resonemangsuppgifter för komplexa uppgifter som kräver resonemang och planering. |
| AI-agentens verktygsanrop fungerar dåligt   | - Testa och validera verktygets resultat utanför agentsystemet.<br>- Förfina de definierade parametrarna, promptarna och verktygens namn.  |
| Multiagentsystemet presterar inte konsekvent | - Förfina promptarna till varje agent för att säkerställa att de är specifika och skiljer sig från varandra.<br>- Bygg ett hierarkiskt system med en "dirigeringsagent" eller styrande agent som avgör vilken agent som är rätt. |

Många av dessa problem kan identifieras mer effektivt när observerbarhet finns på plats. Spåren och mätvärdena vi diskuterade tidigare hjälper till att hitta exakt var i agentens arbetsflöde problemen uppstår, vilket gör felsökning och optimering mycket effektivare.

## Hantera kostnader

Här är några strategier för att hantera kostnaderna för att driftsätta AI-agenter i produktion:

**Använda mindre modeller:** Små språkmodeller (SLM:er) kan prestera bra för vissa agentbaserade användningsfall och sänker kostnaderna avsevärt. Som nämnts tidigare är det bästa sättet att förstå hur väl en SLM presterar för ditt användningsfall att bygga ett utvärderingssystem för att fastställa och jämföra prestandan med större modeller. Överväg att använda SLM:er för enklare uppgifter som avsiktsklassificering eller parameterextraktion, samtidigt som du reserverar större modeller för komplexa resonemang.

**Använda en routermodell:** En liknande strategi är att använda en mängd olika modeller i olika storlekar. Du kan använda en LLM/SLM eller en serverlös funktion för att dirigera förfrågningar till de modeller som passar bäst utifrån komplexiteten. Det hjälper också till att sänka kostnaderna samtidigt som prestandan säkerställs för rätt uppgifter. Dirigera till exempel enkla frågor till mindre och snabbare modeller, och använd endast dyra, stora modeller för komplexa resonemangsuppgifter.

**Cacha svar:** Att identifiera vanliga förfrågningar och uppgifter och tillhandahålla svaren innan de passerar genom ditt agentbaserade system är ett bra sätt att minska mängden liknande förfrågningar. Du kan till och med implementera ett flöde som identifierar hur lik en förfrågan är dina cachade förfrågningar med hjälp av enklare AI-modeller. Den här strategin kan sänka kostnaderna avsevärt för vanliga frågor eller återkommande arbetsflöden.

## Låt oss se hur det fungerar i praktiken

För att köra [Foundry-utvärderingsanteckningsboken](./code_samples/10-python-agent-framework.ipynb) slutför du [kurskonfigurationen](../00-course-setup/README.md#verify-your-setup). Utvärderaren använder samma modelldistribution och kräver ingen extern telemetritjänst.

I [exempelanteckningsboken för det här avsnittet](./code_samples/10-expense_claim-demo.ipynb) ser vi exempel på hur vi kan använda observerbarhetsverktyg för att övervaka och utvärdera vår agent.


### Har du fler frågor om AI-agenter i produktion?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra deltagare, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.

## Föregående lektion

[Metakognitionsdesignmönster](../09-metacognition/README.md)

## Nästa lektion

[Agentprotokoll](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->