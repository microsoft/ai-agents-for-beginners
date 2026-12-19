# AI-agents in productie: observeerbaarheid en evaluatie

[![AI-agents in productie](../../../translated_images/nl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Nu AI-agents zich ontwikkelen van experimentele prototypes tot toepassingen in de praktijk, wordt het belangrijk om hun gedrag te begrijpen, hun prestaties te monitoren en hun uitvoer systematisch te evalueren.

## Leerdoelen

Na het voltooien van deze les weet je hoe je/kunt begrijpen:
- Kernbegrippen van observeerbaarheid en evaluatie van agents
- Technieken om de prestaties, kosten en effectiviteit van agents te verbeteren
- Wat en hoe je je AI-agents systematisch evalueert
- Hoe je de kosten beheerst wanneer je AI-agents in productie implementeert
- Hoe je agents instrumenteert die zijn gebouwd met Microsoft Agent Framework

Het doel is je de kennis te geven om je ‘black-box’-agents om te vormen tot transparante, beheersbare en betrouwbare systemen.

_**Opmerking:** Het is belangrijk om veilige en betrouwbare AI-agents in te zetten. Bekijk ook de les [Betrouwbare AI-agents bouwen](../06-building-trustworthy-agents/README.md) daarover._

## Traces en spans

Observeerbaarheidstools zoals [Langfuse](https://langfuse.com/) of [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) geven agentuitvoeringen doorgaans weer als traces en spans.

- **Trace** staat voor een volledige agenttaak, van begin tot eind (zoals het afhandelen van een gebruikersvraag).
- **Spans** zijn afzonderlijke stappen binnen de trace (zoals het aanroepen van een taalmodel of het ophalen van gegevens).

![Traceboom in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Zonder observeerbaarheid kan een AI-agent aanvoelen als een ‘black box’: de interne toestand en redenering zijn ondoorzichtig, waardoor problemen diagnosticeren of de prestaties optimaliseren lastig is. Met observeerbaarheid worden agents ‘glazen dozen’ die transparantie bieden. Dat is essentieel om vertrouwen op te bouwen en ervoor te zorgen dat ze werken zoals bedoeld. 

## Waarom observeerbaarheid belangrijk is in productieomgevingen

De overgang van AI-agents naar productieomgevingen brengt nieuwe uitdagingen en vereisten met zich mee. Observeerbaarheid is niet langer iets wat ‘leuk is om te hebben’, maar een essentiële mogelijkheid:

*   **Fouten opsporen en de grondoorzaak analyseren**: Wanneer een agent faalt of onverwachte uitvoer produceert, leveren observeerbaarheidstools de traces waarmee je de oorzaak van de fout kunt achterhalen. Dit is vooral belangrijk bij complexe agents die mogelijk meerdere LLM-aanroepen, interacties met tools en voorwaardelijke logica omvatten.
*   **Latentie en kosten beheren**: AI-agents zijn vaak afhankelijk van LLM's en andere externe API's waarvoor per token of per aanroep wordt betaald. Observeerbaarheid maakt het mogelijk deze aanroepen nauwkeurig bij te houden, zodat bewerkingen kunnen worden opgespoord die buitensporig traag of duur zijn. Teams kunnen zo prompts optimaliseren, efficiëntere modellen kiezen of workflows opnieuw ontwerpen om de operationele kosten te beheersen en een goede gebruikerservaring te waarborgen.
*   **Vertrouwen, veiligheid en naleving**: In veel toepassingen is het belangrijk ervoor te zorgen dat agents zich veilig en ethisch gedragen. Observeerbaarheid biedt een controlespoor van agentacties en -beslissingen. Dit kan worden gebruikt om problemen op te sporen en te beperken, zoals promptinjectie, het genereren van schadelijke inhoud of het onjuist verwerken van persoonsgegevens (PII). Je kunt bijvoorbeeld traces bekijken om te begrijpen waarom een agent een bepaald antwoord gaf of een specifieke tool gebruikte.
*   **Continue verbetercycli**: Gegevens over observeerbaarheid vormen de basis van een iteratief ontwikkelingsproces. Door te monitoren hoe agents in de praktijk presteren, kunnen teams verbeterpunten vaststellen, gegevens verzamelen om modellen verder af te stemmen en de impact van wijzigingen te valideren. Zo ontstaat een feedbackcyclus waarin inzichten uit online evaluatie in productie offline experimenten en verfijningen sturen, wat leidt tot steeds betere agentprestaties.

## Belangrijke meetwaarden om bij te houden

Om het gedrag van agents te monitoren en te begrijpen, moet je uiteenlopende meetwaarden en signalen bijhouden. De specifieke meetwaarden kunnen afhangen van het doel van de agent, maar sommige zijn altijd belangrijk.

Hier volgen enkele van de meest voorkomende meetwaarden die observeerbaarheidstools monitoren:

**Latentie:** Hoe snel reageert de agent? Lange wachttijden hebben een negatieve invloed op de gebruikerservaring. Meet de latentie van taken en afzonderlijke stappen door agentuitvoeringen te traceren. Een agent die bijvoorbeeld 20 seconden nodig heeft voor alle modelaanroepen, kan sneller worden gemaakt door een sneller model te gebruiken of modelaanroepen parallel uit te voeren.

**Kosten:** Wat zijn de kosten per agentuitvoering? Voor LLM-aanroepen en externe API's waarvan AI-agents afhankelijk zijn, wordt per token of aanroep betaald. Veelvuldig gebruik van tools of meerdere prompts kan de kosten snel opdrijven. Als een agent bijvoorbeeld vijf keer een LLM aanroept voor een marginale kwaliteitsverbetering, moet je nagaan of de kosten gerechtvaardigd zijn of dat je het aantal aanroepen kunt verminderen of een goedkoper model kunt gebruiken. Realtime monitoring kan ook onverwachte pieken helpen opsporen (bijvoorbeeld bugs die buitensporig veel API-aanroepen veroorzaken).

**Fouten bij aanvragen:** Hoeveel aanvragen heeft de agent niet kunnen verwerken? Dit kunnen API-fouten of mislukte toolaanroepen zijn. Om je agent in productie beter bestand te maken tegen zulke problemen, kun je terugvalopties of nieuwe pogingen instellen. Als LLM-provider A bijvoorbeeld uitvalt, schakel je over op LLM-provider B als back-up.

**Feedback van gebruikers:** Het verzamelen van rechtstreekse beoordelingen van gebruikers levert waardevolle inzichten op. Dit kan bestaan uit expliciete beoordelingen (👍duimpje omhoog/👎omlaag, ⭐1-5 sterren) of opmerkingen in tekstvorm. Consequent negatieve feedback moet je alert maken, want die wijst erop dat de agent niet naar verwachting werkt. 

**Impliciete feedback van gebruikers:** Gebruikersgedrag geeft indirecte feedback, ook zonder expliciete beoordelingen. Dit kan bestaan uit het direct anders formuleren van vragen, herhaalde vragen of het klikken op een knop om het opnieuw te proberen. Als je bijvoorbeeld ziet dat gebruikers herhaaldelijk dezelfde vraag stellen, wijst dat erop dat de agent niet naar verwachting werkt.

**Nauwkeurigheid:** Hoe vaak produceert de agent correcte of gewenste uitvoer? De definitie van nauwkeurigheid verschilt (bijvoorbeeld correctheid bij het oplossen van problemen, nauwkeurigheid bij het ophalen van informatie of gebruikerstevredenheid). De eerste stap is vaststellen hoe succes eruitziet voor je agent. Je kunt de nauwkeurigheid bijhouden met geautomatiseerde controles, evaluatiescores of labels voor taakvoltooiing. Je kunt traces bijvoorbeeld markeren als ‘geslaagd’ of ‘mislukt’. 

**Geautomatiseerde evaluatiemeetwaarden:** Je kunt ook geautomatiseerde evaluaties instellen. Je kunt bijvoorbeeld een LLM gebruiken om de uitvoer van de agent te beoordelen, bijvoorbeeld op behulpzaamheid en nauwkeurigheid. Er zijn ook diverse open-sourcebibliotheken die helpen verschillende aspecten van de agent te beoordelen. Bijvoorbeeld: [RAGAS](https://docs.ragas.io/) voor RAG-agents of [LLM Guard](https://github.com/protectai/llm-guard) om schadelijke taal of promptinjectie te detecteren. 

In de praktijk levert een combinatie van deze meetwaarden het beste totaalbeeld van de gezondheid van een AI-agent. In dit hoofdstuk [voorbeeldnotitieboek](./code_samples/10-expense_claim-demo.ipynb)laten we zien hoe deze meetwaarden eruitzien aan de hand van praktijkvoorbeelden. Maar eerst bekijken we hoe een typische evaluatieworkflow eruitziet.

## Instrumenteer je agent

Om tracinggegevens te verzamelen, moet je je code instrumenteren. Het doel is de agentcode zo te instrumenteren dat deze traces en meetwaarden genereert die door een observeerbaarheidsplatform kunnen worden vastgelegd, verwerkt en gevisualiseerd.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) is uitgegroeid tot een industriestandaard voor observeerbaarheid van LLM's. Het biedt een reeks API's, SDK's en tools voor het genereren, verzamelen en exporteren van telemetriegegevens. 

Er zijn veel instrumentatiebibliotheken die bestaande agentframeworks omwikkelen en het eenvoudig maken om OpenTelemetry-spans naar een observeerbaarheidstool te exporteren. Microsoft Agent Framework integreert standaard met OpenTelemetry. Hieronder zie je een voorbeeld van het instrumenteren van een MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Het [voorbeeldnotitieboek](./code_samples/10-expense_claim-demo.ipynb) in dit hoofdstuk laat zien hoe je je MAF-agent instrumenteert.

**Handmatig spans aanmaken:** Instrumentatiebibliotheken bieden een goede basis, maar soms is meer gedetailleerde of aangepaste informatie nodig. Je kunt handmatig spans aanmaken om aangepaste applicatielogica toe te voegen. Belangrijker nog: je kunt automatisch of handmatig aangemaakte spans uitbreiden met aangepaste attributen (ook wel tags of metadata genoemd). Deze attributen kunnen bedrijfsspecifieke gegevens, tussentijdse berekeningen of context bevatten die nuttig kan zijn voor foutopsporing of analyse, zoals `user_id`, `session_id`, of `model_version`.

Voorbeeld van het handmatig aanmaken van traces en spans met de [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentevaluatie

Observeerbaarheid levert ons meetwaarden op, maar evaluatie is het proces waarbij we die gegevens analyseren (en tests uitvoeren) om te bepalen hoe goed een AI-agent presteert en hoe die kan worden verbeterd. Met andere woorden: zodra je over die traces en meetwaarden beschikt, hoe gebruik je die dan om de agent te beoordelen en beslissingen te nemen? 

Regelmatige evaluatie is belangrijk omdat AI-agents vaak niet-deterministisch zijn en kunnen veranderen (door updates of veranderend modelgedrag) – zonder evaluatie weet je niet of je ‘slimme agent’ zijn werk eigenlijk goed doet of achteruit is gegaan.

Er zijn twee categorieën evaluaties voor AI-agents: **online evaluatie** en **offline evaluatie**. Beide zijn waardevol en vullen elkaar aan. Meestal beginnen we met offline evaluatie, omdat dit de minimale vereiste stap is voordat je een agent implementeert.

### Offline evaluatie

![Datasetitems in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Hierbij evalueer je de agent in een gecontroleerde omgeving, doorgaans met testdatasets en niet met live gebruikersvragen. Je gebruikt zorgvuldig samengestelde datasets waarvan je de verwachte uitvoer of het juiste gedrag kent, en voert je agent vervolgens daarop uit. 

Als je bijvoorbeeld een agent hebt gebouwd die rekenvraagstukken oplost, kun je een [testdataset](https://huggingface.co/datasets/openai/gsm8k) met 100 vraagstukken en bekende antwoorden hebben. Offline evaluatie vindt vaak plaats tijdens de ontwikkeling (en kan deel uitmaken van CI-/CD-pipelines) om verbeteringen te controleren of achteruitgang te voorkomen. Het voordeel is dat de evaluatie **herhaalbaar is en dat je duidelijke nauwkeurigheidsmetingen krijgt, omdat je over referentieantwoorden beschikt**. Je kunt ook gebruikersvragen simuleren en de antwoorden van de agent vergelijken met ideale antwoorden, of de hierboven beschreven geautomatiseerde meetwaarden gebruiken. 

De belangrijkste uitdaging van offline evaluatie is ervoor te zorgen dat je testdataset volledig en relevant blijft. De agent kan goed presteren op een vaste testset, maar in productie met heel andere vragen te maken krijgen. Houd testsets daarom actueel met nieuwe randgevallen en voorbeelden die praktijksituaties weerspiegelen. Een combinatie van kleine ‘smoketests’ en grotere evaluatiesets is nuttig: kleine sets voor snelle controles en grotere sets voor bredere prestatiemetingen.

### Online evaluatie 

![Overzicht van observeerbaarheidsmeetwaarden](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Hierbij evalueer je de agent in een liveomgeving, dus tijdens daadwerkelijk gebruik in productie. Bij online evaluatie monitor je de prestaties van de agent tijdens echte interacties met gebruikers en analyseer je de resultaten voortdurend. 

Je kunt bijvoorbeeld succespercentages, gebruikerstevredenheidsscores of andere meetwaarden van liveverkeer bijhouden. Het voordeel van online evaluatie is dat deze **zaken aan het licht brengt die je in een laboratoriumomgeving misschien niet zou verwachten** – je kunt modeldrift in de loop van de tijd waarnemen (als de effectiviteit van de agent afneemt doordat invoerpatronen veranderen) en onverwachte vragen of situaties ontdekken die niet in je testgegevens voorkwamen. Zo krijg je een realistisch beeld van hoe de agent zich in de praktijk gedraagt. 

Online evaluatie omvat vaak het verzamelen van impliciete en expliciete feedback van gebruikers, zoals besproken, en eventueel het uitvoeren van schaduwtests of A/B-tests (waarbij een nieuwe versie van de agent parallel draait om deze met de oude versie te vergelijken). De uitdaging is dat het lastig kan zijn om betrouwbare labels of scores voor live-interacties te verkrijgen. Mogelijk moet je vertrouwen op feedback van gebruikers of downstreammeetwaarden (zoals of de gebruiker op het resultaat heeft geklikt). 

### De twee combineren

Online en offline evaluaties sluiten elkaar niet uit; ze vullen elkaar juist goed aan. Inzichten uit online monitoring (bijvoorbeeld nieuwe typen gebruikersvragen waarop de agent slecht presteert) kunnen worden gebruikt om offline testdatasets uit te breiden en te verbeteren. Agents die goed presteren in offline tests kunnen daarentegen met meer vertrouwen worden geïmplementeerd en online gemonitord. 

Veel teams hanteren dan ook een cyclus: 

_offline evalueren -> implementeren -> online monitoren -> nieuwe gevallen van mislukking verzamelen -> toevoegen aan de offline dataset -> de agent verfijnen -> herhalen_.

## Veelvoorkomende problemen

Wanneer je AI-agents in productie implementeert, kun je verschillende uitdagingen tegenkomen. Hier volgen enkele veelvoorkomende problemen en mogelijke oplossingen:

| **Probleem**    | **Mogelijke oplossing**   |
| ------------- | ------------------ |
| AI-agent voert taken niet consequent uit | - Verfijn de prompt voor de AI-agent; formuleer de doelstellingen duidelijk.<br>- Bepaal waar het opdelen van taken in subtaken en het afhandelen daarvan door meerdere agents kan helpen. |
| AI-agent komt in een voortdurende lus terecht  | - Zorg voor duidelijke beëindigingsvoorwaarden, zodat de agent weet wanneer het proces moet stoppen.<br>- Gebruik voor complexe taken die redeneren en plannen vereisen een groter model dat is gespecialiseerd in redeneertaken. |
| Toolaanroepen van de AI-agent presteren niet goed   | - Test en valideer de uitvoer van de tool buiten het agentsysteem.<br>- Verfijn de gedefinieerde parameters, prompts en naamgeving van tools.  |
| Multi-agentsysteem presteert niet consequent | - Verfijn de prompts voor elke agent, zodat ze specifiek zijn en duidelijk van elkaar verschillen.<br>- Bouw een hiërarchisch systeem met een ‘routeringsagent’ of controlleragent die bepaalt welke agent geschikt is. |

Veel van deze problemen zijn beter op te sporen wanneer observeerbaarheid is ingericht. De traces en meetwaarden die we eerder hebben besproken, helpen precies vast te stellen waar in de agentworkflow problemen optreden. Daardoor worden foutopsporing en optimalisatie veel efficiënter.

## Kosten beheren

Hier volgen enkele strategieën om de kosten te beheersen van het implementeren van AI-agents in productie:

**Kleinere modellen gebruiken:** Kleine taalmodellen (SLMs) kunnen goed presteren bij bepaalde agentische toepassingen en de kosten aanzienlijk verlagen. Zoals eerder vermeld, is het opzetten van een evaluatiesysteem om de prestaties te bepalen en te vergelijken met die van grotere modellen de beste manier om te begrijpen hoe goed een SLM presteert voor jouw toepassing. Overweeg SLMs te gebruiken voor eenvoudigere taken, zoals intentieclassificatie of parameterextractie, en grotere modellen in te zetten voor complexe redeneringen.

**Een routermodel gebruiken:** Een vergelijkbare strategie is om verschillende modellen van verschillende groottes te gebruiken. Je kunt een LLM/SLM of serverlessfunctie gebruiken om aanvragen op basis van hun complexiteit door te sturen naar de modellen die daar het beste bij passen. Dit helpt ook om de kosten te verlagen en tegelijkertijd goede prestaties voor de juiste taken te waarborgen. Stuur bijvoorbeeld eenvoudige vragen door naar kleinere, snellere modellen en gebruik dure, grote modellen alleen voor complexe redeneertaken.

**Reacties cachen:** Veelvoorkomende aanvragen en taken herkennen en de antwoorden daarop aanbieden voordat ze je agentische systeem doorlopen, is een goede manier om het aantal vergelijkbare aanvragen te verminderen. Je kunt zelfs een proces implementeren om met eenvoudigere AI-modellen te bepalen hoe sterk een aanvraag lijkt op aanvragen in je cache. Deze strategie kan de kosten aanzienlijk verlagen voor veelgestelde vragen of veelvoorkomende workflows.

## Laten we eens kijken hoe dit in de praktijk werkt

Om het [Foundry-evaluatienotebook](./code_samples/10-python-agent-framework.ipynb), voltooi je de [cursusinstellingen](../00-course-setup/README.md#verify-your-setup). De evaluator gebruikt dezelfde modelimplementatie en vereist geen externe telemetrieservice.

In het [voorbeeldnotebook van deze sectie](./code_samples/10-expense_claim-demo.ipynb), bekijken we voorbeelden van hoe we observability-hulpmiddelen kunnen gebruiken om onze agent te monitoren en te evalueren.


### Heb je meer vragen over AI-agenten in productie?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan inloopspreekuren en antwoord te krijgen op je vragen over AI-agenten.

## Klaar om te lanceren?

Je weet nu hoe je een agent kunt observeren met traces, spans en metrieken, en hoe je deze offline en online kunt evalueren. In latere lessen bouwen we voort op deze ideeën, waaronder les 16 over implementatie op schaal. Wil je een aparte, complete cursus volgen waarin productiepraktijken voor één agent samenkomen? Bekijk dan:

**[AI-agenten bouwen: van nul tot productie](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** is bedoeld om in de aangegeven volgorde te volgen, aan de hand van één voorbeeld: een **Developer Onboarding-agent**. Deze cursus begeleidt die agent door de volledige levenscyclus:

- **Ontwerpen**, en vervolgens **bouwen** met Microsoft Agent Framework.
- **Evalueren** in Microsoft Foundry, waarbij je de ideeën over offline en online evaluatie uit deze les toepast.
- **Implementeren** als gehoste agent en klaarmaken voor productie: governance, geheugen, een toolbox via MCP en A2A.

Deze cursus introduceert productieconcepten in meerdere lessen; Zero To Production brengt ze samen in een end-to-endtraject met één agent.

## Vorige les

[Ontwerppatroon voor metacognitie](../09-metacognition/README.md)

## Volgende les

[Agentische protocollen](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->