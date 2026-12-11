# AI-agents in productie: observeerbaarheid en evaluatie

[![AI-agents in productie](../../../translated_images/nl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Nu AI-agents zich ontwikkelen van experimentele prototypes tot toepassingen in de praktijk, wordt het belangrijk om hun gedrag te begrijpen, hun prestaties te monitoren en hun uitvoer systematisch te evalueren.

## Leerdoelen

Na het voltooien van deze les weet je hoe je/kunt begrijpen:
- Kernbegrippen van observeerbaarheid en evaluatie van agents
- Technieken om de prestaties, kosten en effectiviteit van agents te verbeteren
- Wat en hoe je je AI-agents systematisch evalueert
- Hoe je de kosten beheerst wanneer je AI-agents naar productie uitrolt
- Hoe je agents instrumenteert die zijn gebouwd met Microsoft Agent Framework

Het doel is je de kennis te bieden waarmee je je 'blackbox'-agents kunt omvormen tot transparante, beheersbare en betrouwbare systemen.

_**Opmerking:** Het is belangrijk om veilige en betrouwbare AI-agents in te zetten. Bekijk ook de les [Betrouwbare AI-agents bouwen](../06-building-trustworthy-agents/README.md) .._

## Traces en spans

Hulpmiddelen voor observeerbaarheid, zoals [Langfuse](https://langfuse.com/) of [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) geven agentuitvoeringen doorgaans weer als traces en spans.

- **Een trace** staat voor een volledige agenttaak, van begin tot eind (zoals het afhandelen van een gebruikersvraag).
- **Spans** zijn afzonderlijke stappen binnen de trace (zoals een taalmodel aanroepen of gegevens ophalen).

![Tracediagram in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Zonder observeerbaarheid kan een AI-agent aanvoelen als een 'black box': de interne toestand en redenering zijn ondoorzichtig, waardoor problemen moeilijk te diagnosticeren zijn en de prestaties lastig te optimaliseren zijn. Met observeerbaarheid worden agents 'glazen dozen': ze bieden transparantie, wat essentieel is om vertrouwen op te bouwen en ervoor te zorgen dat ze werken zoals bedoeld. 

## Waarom observeerbaarheid belangrijk is in productieomgevingen

De overgang van AI-agents naar productieomgevingen brengt nieuwe uitdagingen en vereisten met zich mee. Observeerbaarheid is niet langer iets wat je er 'mooi bij hebt', maar een essentiële mogelijkheid:

*   **Fouten opsporen en de hoofdoorzaak analyseren**: Wanneer een agent faalt of onverwachte uitvoer produceert, bieden hulpmiddelen voor observeerbaarheid de traces die nodig zijn om de bron van de fout te vinden. Dit is vooral belangrijk bij complexe agents die meerdere LLM-aanroepen, interacties met tools en voorwaardelijke logica kunnen bevatten.
*   **Latentie en kosten beheren**: AI-agents zijn vaak afhankelijk van LLM's en andere externe API's waarvoor per token of per aanroep kosten in rekening worden gebracht. Observeerbaarheid maakt het mogelijk deze aanroepen nauwkeurig bij te houden en bewerkingen te identificeren die buitensporig traag of duur zijn. Zo kunnen teams prompts optimaliseren, efficiëntere modellen kiezen of workflows opnieuw ontwerpen om de operationele kosten te beheersen en een goede gebruikerservaring te waarborgen.
*   **Vertrouwen, veiligheid en naleving**: In veel toepassingen is het belangrijk ervoor te zorgen dat agents zich veilig en ethisch gedragen. Observeerbaarheid biedt een audittrail van agentacties en -beslissingen. Die kan worden gebruikt om problemen op te sporen en te beperken, zoals promptinjectie, het genereren van schadelijke inhoud of het verkeerd omgaan met persoonlijk identificeerbare informatie (PII). Je kunt bijvoorbeeld traces bekijken om te begrijpen waarom een agent een bepaald antwoord gaf of een specifieke tool gebruikte.
*   **Voortdurende verbetercycli**: Gegevens over observeerbaarheid vormen de basis voor een iteratief ontwikkelingsproces. Door te monitoren hoe agents in de praktijk presteren, kunnen teams verbeterpunten vaststellen, gegevens verzamelen voor het finetunen van modellen en de impact van wijzigingen valideren. Zo ontstaat een feedbacklus waarin inzichten uit online evaluaties in productie offline experimenten en verfijningen informeren, wat leidt tot steeds betere agentprestaties.

## Belangrijke meetwaarden om bij te houden

Om het gedrag van agents te monitoren en te begrijpen, moet je uiteenlopende meetwaarden en signalen bijhouden. Welke meetwaarden precies relevant zijn, hangt mogelijk af van het doel van de agent, maar sommige zijn altijd belangrijk.

Hier zijn enkele van de meestgebruikte meetwaarden die hulpmiddelen voor observeerbaarheid monitoren:

**Latentie:** Hoe snel reageert de agent? Lange wachttijden hebben een negatieve invloed op de gebruikerservaring. Meet de latentie van taken en afzonderlijke stappen door agentuitvoeringen te traceren. Een agent die bijvoorbeeld in totaal 20 seconden nodig heeft voor alle modelaanroepen, kan worden versneld door een sneller model te gebruiken of modelaanroepen parallel uit te voeren.

**Kosten:** Wat kost één agentuitvoering? AI-agents zijn afhankelijk van LLM-aanroepen waarvoor per token kosten in rekening worden gebracht, of van externe API's. Regelmatig toolgebruik of meerdere prompts kunnen de kosten snel opdrijven. Als een agent bijvoorbeeld vijf keer een LLM aanroept voor een marginale kwaliteitsverbetering, moet je beoordelen of die kosten gerechtvaardigd zijn, of dat je het aantal aanroepen kunt verminderen of een goedkoper model kunt gebruiken. Realtime monitoring kan ook helpen onverwachte pieken te herkennen (bijvoorbeeld bugs die buitensporig veel API-lussen veroorzaken).

**Fouten bij aanvragen:** Hoeveel aanvragen heeft de agent niet kunnen verwerken? Dit kunnen API-fouten of mislukte toolaanroepen zijn. Om je agent in productie hier beter tegen bestand te maken, kun je terugvalopties of nieuwe pogingen instellen. Als LLM-provider A bijvoorbeeld niet beschikbaar is, schakel je over op LLM-provider B als back-up.

**Feedback van gebruikers:** Rechtstreekse evaluaties door gebruikers leveren waardevolle inzichten op. Dit kunnen expliciete beoordelingen zijn (👍duimpje omhoog/👎omlaag, ⭐1-5 sterren) of tekstuele opmerkingen. Aanhoudend negatieve feedback moet je alert maken, want die wijst erop dat de agent niet naar verwachting werkt. 

**Impliciete feedback van gebruikers:** Gebruikersgedrag levert indirecte feedback op, ook zonder expliciete beoordelingen. Dit kan bestaan uit het direct anders formuleren van een vraag, herhaalde vragen of het klikken op een knop om het opnieuw te proberen. Als je bijvoorbeeld ziet dat gebruikers steeds dezelfde vraag stellen, wijst dat erop dat de agent niet naar verwachting werkt.

**Nauwkeurigheid:** Hoe vaak produceert de agent correcte of gewenste uitvoer? De definitie van nauwkeurigheid verschilt (bijvoorbeeld correctheid bij het oplossen van problemen, nauwkeurigheid bij het ophalen van informatie, gebruikerstevredenheid). De eerste stap is vaststellen hoe succes eruitziet voor je agent. Je kunt nauwkeurigheid bijhouden met geautomatiseerde controles, evaluatiescores of labels voor taakvoltooiing. Je kunt traces bijvoorbeeld markeren als 'geslaagd' of 'mislukt'. 

**Geautomatiseerde evaluatiemeetwaarden:** Je kunt ook geautomatiseerde evaluaties instellen. Je kunt bijvoorbeeld een LLM gebruiken om de uitvoer van de agent te beoordelen, bijvoorbeeld op behulpzaamheid en nauwkeurigheid. Er zijn ook verschillende open-sourcelibraries waarmee je uiteenlopende aspecten van de agent kunt beoordelen. Bijvoorbeeld [RAGAS](https://docs.ragas.io/) voor RAG-agents of [LLM Guard](https://github.com/protectai/llm-guard) om schadelijke taal of promptinjectie op te sporen. 

In de praktijk geeft een combinatie van deze meetwaarden het beste beeld van de gezondheid van een AI-agent. In het [voorbeeldnotebook](./code_samples/10-expense_claim-demo.ipynb)van dit hoofdstuk laten we zien hoe deze meetwaarden er in praktijkvoorbeelden uitzien. Maar eerst bekijken we hoe een typische evaluatieworkflow eruitziet.

## Je agent instrumenteren

Om tracingsgegevens te verzamelen, moet je je code instrumenteren. Het doel is de agentcode zo te instrumenteren dat deze traces en meetwaarden genereert die door een platform voor observeerbaarheid kunnen worden vastgelegd, verwerkt en gevisualiseerd.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) is uitgegroeid tot een industriestandaard voor observeerbaarheid van LLM's. Het biedt een reeks API's, SDK's en tools om telemetriegegevens te genereren, verzamelen en exporteren. 

Er zijn veel instrumentatiebibliotheken die bestaande agentframeworks omhullen en het eenvoudig maken om OpenTelemetry-spans naar een hulpmiddel voor observeerbaarheid te exporteren. Microsoft Agent Framework is standaard geïntegreerd met OpenTelemetry. Hieronder zie je een voorbeeld van het instrumenteren van een MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Het [voorbeeldnotebook](./code_samples/10-expense_claim-demo.ipynb) in dit hoofdstuk laat zien hoe je je MAF-agent instrumenteert.

**Handmatig spans aanmaken:** Instrumentatiebibliotheken bieden een goede basis, maar soms is meer gedetailleerde of aangepaste informatie nodig. Je kunt handmatig spans aanmaken om aangepaste toepassingslogica toe te voegen. Belangrijker nog: je kunt automatisch of handmatig aangemaakte spans uitbreiden met aangepaste kenmerken (ook wel tags of metagegevens genoemd). Deze kenmerken kunnen bedrijfsspecifieke gegevens, tussentijdse berekeningen of context bevatten die nuttig kan zijn voor foutopsporing of analyse, zoals `user_id`, `session_id`, of `model_version`.

Voorbeeld van het handmatig aanmaken van traces en spans met de [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent evalueren

Observeerbaarheid levert ons meetwaarden op, maar evaluatie is het proces waarbij we die gegevens analyseren (en tests uitvoeren) om te bepalen hoe goed een AI-agent presteert en hoe deze kan worden verbeterd. Met andere woorden: zodra je die traces en meetwaarden hebt, hoe gebruik je die dan om de agent te beoordelen en beslissingen te nemen? 

Regelmatige evaluatie is belangrijk omdat AI-agents vaak niet-deterministisch zijn en zich kunnen ontwikkelen (door updates of veranderend modelgedrag) — zonder evaluatie weet je niet of je 'slimme agent' zijn werk daadwerkelijk goed doet of achteruit is gegaan.

Er zijn twee categorieën evaluaties voor AI-agents: **online evaluatie** en **offline evaluatie**. Beide zijn waardevol en vullen elkaar aan. Meestal beginnen we met offline evaluatie, omdat dit de minimale vereiste stap is voordat je een agent uitrolt.

### Offline evaluatie

![Datasetitems in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Hierbij evalueer je de agent in een gecontroleerde omgeving, doorgaans met testdatasets en niet met live gebruikersvragen. Je gebruikt zorgvuldig samengestelde datasets waarvan je de verwachte uitvoer of het juiste gedrag kent, en voert je agent daarop uit. 

Als je bijvoorbeeld een agent hebt gebouwd die verhaalsommen oplost, kun je een [testdataset](https://huggingface.co/datasets/openai/gsm8k) hebben met 100 opgaven waarvan de antwoorden bekend zijn. Offline evaluatie vindt vaak plaats tijdens de ontwikkeling (en kan onderdeel zijn van CI/CD-pijplijnen) om verbeteringen te controleren of regressies te voorkomen. Het voordeel is dat deze evaluatie **herhaalbaar is en duidelijke nauwkeurigheidsmetingen oplevert, omdat je over de juiste antwoorden beschikt**. Je kunt ook gebruikersvragen simuleren en de reacties van de agent vergelijken met ideale antwoorden, of de hierboven beschreven geautomatiseerde meetwaarden gebruiken. 

De belangrijkste uitdaging bij offline evaluatie is ervoor zorgen dat je testdataset volledig en relevant blijft: de agent kan goed presteren op een vaste testset, maar in productie heel andere vragen tegenkomen. Werk testsets daarom bij met nieuwe randgevallen en voorbeelden die praktijksituaties weerspiegelen. Een combinatie van kleine 'smoketests' en grotere evaluatiesets is nuttig: kleine sets voor snelle controles en grotere sets voor bredere prestatiemetingen.

### Online evaluatie 

![Overzicht van meetwaarden voor observeerbaarheid](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Hierbij evalueer je de agent in een live omgeving in de praktijk, dus tijdens daadwerkelijk gebruik in productie. Bij online evaluatie monitor je de prestaties van de agent bij echte interacties met gebruikers en analyseer je voortdurend de resultaten. 

Je kunt bijvoorbeeld succespercentages, gebruikerstevredenheidsscores of andere meetwaarden voor live verkeer bijhouden. Het voordeel van online evaluatie is dat deze **zaken aan het licht brengt die je in een testomgeving misschien niet had voorzien** — je kunt modeldrift in de loop van de tijd waarnemen (als de effectiviteit van de agent afneemt doordat invoerpatronen veranderen) en onverwachte vragen of situaties opsporen die niet in je testgegevens voorkwamen. Zo krijg je een waarheidsgetrouw beeld van het gedrag van de agent in de praktijk. 

Bij online evaluatie verzamel je vaak impliciete en expliciete feedback van gebruikers, zoals besproken, en voer je mogelijk schaduwtests of A/B-tests (uit, waarbij een nieuwe versie van de agent parallel draait om die met de oude te vergelijken). De uitdaging is dat het lastig kan zijn om betrouwbare labels of scores voor live interacties te verkrijgen: je bent mogelijk afhankelijk van feedback van gebruikers of downstreammeetwaarden (zoals of de gebruiker op het resultaat heeft geklikt). 

### Beide combineren

Online en offline evaluaties sluiten elkaar niet uit; ze vullen elkaar juist goed aan. Inzichten uit online monitoring (bijvoorbeeld nieuwe soorten gebruikersvragen waarop de agent slecht presteert) kunnen worden gebruikt om offline testdatasets uit te breiden en te verbeteren. Omgekeerd kunnen agents die goed presteren in offline tests met meer vertrouwen worden uitgerold en online worden gemonitord. 

Veel teams hanteren zelfs een cyclus: 

_offline evalueren -> uitrollen -> online monitoren -> nieuwe foutgevallen verzamelen -> toevoegen aan de offline dataset -> agent verfijnen -> herhalen_.

## Veelvoorkomende problemen

Wanneer je AI-agents naar productie uitrolt, kun je verschillende uitdagingen tegenkomen. Hier zijn enkele veelvoorkomende problemen en mogelijke oplossingen:

| **Probleem**    | **Mogelijke oplossing**   |
| ------------- | ------------------ |
| AI-agent voert taken niet consistent uit | - Verfijn de prompt voor de AI-agent; wees duidelijk over de doelstellingen.<br>- Bepaal waar het opdelen van taken in subtaken en het uitvoeren ervan door meerdere agents kan helpen. |
| AI-agent blijft in lussen vastzitten  | - Zorg voor duidelijke beëindigingsvoorwaarden, zodat de agent weet wanneer het proces moet stoppen.<br>- Gebruik voor complexe taken die redeneren en plannen vereisen een groter model dat gespecialiseerd is in redeneertaken. |
| Toolaanroepen van de AI-agent werken niet goed   | - Test en valideer de uitvoer van de tool buiten het agentsysteem.<br>- Verfijn de gedefinieerde parameters, prompts en naamgeving van tools.  |
| Multi-agentsysteem presteert niet consistent | - Verfijn de prompts voor elke agent en zorg ervoor dat ze specifiek zijn en onderling van elkaar verschillen.<br>- Bouw een hiërarchisch systeem met een 'routeringsagent' of controlleragent om te bepalen welke agent geschikt is. |

Veel van deze problemen zijn effectiever op te sporen wanneer observeerbaarheid is ingericht. De traces en meetwaarden die we eerder bespraken, helpen precies vast te stellen waar in de agentworkflow problemen optreden, waardoor foutopsporing en optimalisatie veel efficiënter worden.

## Kosten beheren

Hier zijn enkele strategieën om de kosten van het uitrollen van AI-agents naar productie te beheersen:

**Kleinere modellen gebruiken:** Kleine taalmodellen (SLM's) kunnen goed presteren bij bepaalde agentische toepassingen en de kosten aanzienlijk verlagen. Zoals eerder vermeld, is het opzetten van een evaluatiesysteem om de prestaties te bepalen en te vergelijken met die van grotere modellen de beste manier om te begrijpen hoe goed een SLM presteert voor jouw toepassing. Overweeg SLM's te gebruiken voor eenvoudigere taken, zoals intentieclassificatie of parameterextractie, en grotere modellen in te zetten voor complexe redeneringen.

**Een routermodel gebruiken:** Een vergelijkbare strategie is om verschillende modellen van uiteenlopende groottes te gebruiken. Je kunt een LLM/SLM of serverlessfunctie gebruiken om aanvragen op basis van hun complexiteit naar de meest geschikte modellen te routeren. Dit helpt ook de kosten te verlagen en zorgt tegelijkertijd voor goede prestaties bij de juiste taken. Routeer bijvoorbeeld eenvoudige vragen naar kleinere, snellere modellen en gebruik dure, grote modellen alleen voor complexe redeneertaken.

**Antwoorden cachen:** Veelvoorkomende aanvragen en taken herkennen en de antwoorden geven voordat ze door je agentische systeem gaan, is een goede manier om het aantal vergelijkbare aanvragen te verminderen. Je kunt zelfs een stroom implementeren die met eenvoudigere AI-modellen bepaalt hoe sterk een aanvraag lijkt op aanvragen in je cache. Deze strategie kan de kosten voor veelgestelde vragen of veelvoorkomende workflows aanzienlijk verlagen.

## Laten we zien hoe dit in de praktijk werkt

Om het [evaluatienotebook van Foundry](./code_samples/10-python-agent-framework.ipynb)uit te voeren, voltooi je de [cursusconfiguratie](../00-course-setup/README.md#verify-your-setup). De evaluator gebruikt dezelfde modelimplementatie en vereist geen externe telemetrieservice.

In het [voorbeeldnotebook van deze sectie](./code_samples/10-expense_claim-demo.ipynb)zien we voorbeelden van hoe we observabiliteitstools kunnen gebruiken om onze agent te monitoren en te evalueren.


### Heb je nog meer vragen over AI-agenten in productie?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan inloopspreekuren en antwoord te krijgen op je vragen over AI-agenten.

## Klaar om te lanceren?

Je weet nu hoe je een agent kunt observeren met traces, spans en meetwaarden, en hoe je deze offline en online kunt evalueren. In latere lessen bouwen we hierop voort, waaronder les 16 over implementatie op schaal. Volg voor een aparte, end-to-endcursus waarin productiepraktijken samenkomen rond één agent:

**[AI-agenten bouwen: van nul tot productie](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** is opgezet om in volgorde te volgen, aan de hand van één voorbeeld: een **agent voor onboarding van ontwikkelaars**. De agent doorloopt de volledige levenscyclus:

- **Ontwerp**, en vervolgens **bouw** met Microsoft Agent Framework.
- **Evalueer** in Microsoft Foundry, waarbij je de offline en online evaluatieconcepten uit deze les toepast.
- **Implementeer** als gehoste agent en maak deze klaar voor productie: governance, geheugen, een gereedschapskist via MCP en A2A.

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