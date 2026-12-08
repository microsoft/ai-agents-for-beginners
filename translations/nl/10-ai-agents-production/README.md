# AI-agenten in productie: observeerbaarheid en evaluatie

[![AI-agenten in productie](../../../translated_images/nl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Wanneer AI-agenten de stap maken van experimentele prototypes naar toepassingen in de praktijk, wordt het belangrijk om hun gedrag te begrijpen, hun prestaties te bewaken en hun uitvoer systematisch te evalueren.

## Leerdoelen

Na het voltooien van deze les weet/begrijp je:
- De kernconcepten van observeerbaarheid en evaluatie van agenten
- Technieken om de prestaties, kosten en effectiviteit van agenten te verbeteren
- Wat en hoe je je AI-agenten systematisch evalueert
- Hoe je de kosten beheerst wanneer je AI-agenten in productie implementeert
- Hoe je instrumentatie toevoegt aan agenten die zijn gebouwd met Microsoft Agent Framework

Het doel is je de kennis te geven om je 'black-box'-agenten om te vormen tot transparante, beheersbare en betrouwbare systemen.

_**Opmerking:** Het is belangrijk om veilige en betrouwbare AI-agenten te implementeren. Bekijk ook de les [Betrouwbare AI-agenten bouwen](../06-building-trustworthy-agents/README.md)._

## Traces en spans

Observability-tools zoals [Langfuse](https://langfuse.com/) of [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) geven agentruns meestal weer als traces en spans.

- Een **trace** staat voor een volledige agenttaak, van begin tot eind (zoals het afhandelen van een gebruikersvraag).
- **Spans** zijn afzonderlijke stappen binnen de trace (zoals een taalmodel aanroepen of gegevens ophalen).

![Tracediagram in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Zonder observeerbaarheid kan een AI-agent aanvoelen als een 'black box': de interne status en redenering zijn ondoorzichtig, waardoor problemen diagnosticeren of de prestaties optimaliseren moeilijk is. Met observeerbaarheid worden agenten 'glazen dozen', die de transparantie bieden die essentieel is om vertrouwen op te bouwen en ervoor te zorgen dat ze werken zoals bedoeld. 

## Waarom observeerbaarheid belangrijk is in productieomgevingen

De overgang van AI-agenten naar productieomgevingen brengt nieuwe uitdagingen en vereisten met zich mee. Observeerbaarheid is niet langer iets wat 'leuk is om te hebben', maar een essentiële mogelijkheid:

*   **Fouten opsporen en de hoofdoorzaak analyseren**: Wanneer een agent faalt of onverwachte uitvoer produceert, bieden observability-tools de traces die nodig zijn om de oorzaak van de fout vast te stellen. Dit is vooral belangrijk bij complexe agenten die meerdere LLM-aanroepen, interacties met tools en voorwaardelijke logica kunnen omvatten.
*   **Latentie- en kostenbeheer**: AI-agenten zijn vaak afhankelijk van LLM's en andere externe API's waarvoor per token of per aanroep kosten in rekening worden gebracht. Observeerbaarheid maakt het mogelijk deze aanroepen nauwkeurig bij te houden en bewerkingen te identificeren die buitensporig traag of duur zijn. Zo kunnen teams prompts optimaliseren, efficiëntere modellen kiezen of workflows opnieuw ontwerpen om de operationele kosten te beheersen en een goede gebruikerservaring te waarborgen.
*   **Vertrouwen, veiligheid en naleving**: In veel toepassingen is het belangrijk om ervoor te zorgen dat agenten zich veilig en ethisch gedragen. Observeerbaarheid biedt een controlespoor van agentacties en -beslissingen. Dit kan worden gebruikt om problemen zoals promptinjectie, het genereren van schadelijke inhoud of het verkeerd omgaan met persoonlijk identificeerbare informatie (PII) op te sporen en te beperken. Je kunt bijvoorbeeld traces bekijken om te begrijpen waarom een agent een bepaald antwoord gaf of een specifieke tool gebruikte.
*   **Voortdurende verbetercycli**: Gegevens over observeerbaarheid vormen de basis voor een iteratief ontwikkelproces. Door te volgen hoe agenten in de praktijk presteren, kunnen teams verbeterpunten identificeren, gegevens verzamelen om modellen te verfijnen en de impact van wijzigingen valideren. Zo ontstaat een feedbacklus waarin inzichten uit online-evaluatie in productie offline experimenten en verfijning sturen, wat leidt tot steeds betere agentprestaties.

## Belangrijke meetwaarden om bij te houden

Om het gedrag van agenten te bewaken en te begrijpen, moet je verschillende meetwaarden en signalen bijhouden. De specifieke meetwaarden kunnen verschillen naargelang het doel van de agent, maar sommige zijn universeel belangrijk.

Dit zijn enkele van de meest voorkomende meetwaarden die observability-tools bewaken:

**Latentie:** Hoe snel reageert de agent? Lange wachttijden hebben een negatief effect op de gebruikerservaring. Meet de latentie van taken en afzonderlijke stappen door agentruns te traceren. Een agent die bijvoorbeeld 20 seconden nodig heeft voor alle modelaanroepen, kan sneller worden gemaakt door een sneller model te gebruiken of modelaanroepen parallel uit te voeren.

**Kosten:** Wat kost één agentrun? AI-agenten zijn afhankelijk van LLM-aanroepen waarvoor per token kosten in rekening worden gebracht, of van externe API's. Frequent toolgebruik of meerdere prompts kunnen de kosten snel verhogen. Als een agent bijvoorbeeld vijf keer een LLM aanroept voor een marginale kwaliteitsverbetering, moet je beoordelen of de kosten gerechtvaardigd zijn, of dat je het aantal aanroepen kunt verminderen of een goedkoper model kunt gebruiken. Realtime bewaking kan ook onverwachte pieken opsporen (bijvoorbeeld bugs die buitensporige API-lussen veroorzaken).

**Aanvraagfouten:** Hoeveel aanvragen heeft de agent niet kunnen verwerken? Dit kunnen API-fouten of mislukte toolaanroepen zijn. Om je agent in productie hiertegen beter bestand te maken, kun je terugvalopties of nieuwe pogingen instellen. Als LLM-aanbieder A bijvoorbeeld niet beschikbaar is, schakel je over naar LLM-aanbieder B als back-up.

**Gebruikersfeedback:** Het verzamelen van rechtstreekse gebruikersbeoordelingen levert waardevolle inzichten op. Dit kan bestaan uit expliciete beoordelingen (👍duimpje omhoog/👎omlaag, ⭐1-5 sterren) of tekstuele opmerkingen. Aanhoudend negatieve feedback moet je waarschuwen, omdat dit erop wijst dat de agent niet naar verwachting werkt. 

**Impliciete gebruikersfeedback:** Gebruikersgedrag geeft indirecte feedback, zelfs zonder expliciete beoordelingen. Dit kan bestaan uit het direct anders formuleren van een vraag, herhaalde vragen of het klikken op een knop om het opnieuw te proberen. Als je bijvoorbeeld ziet dat gebruikers herhaaldelijk dezelfde vraag stellen, wijst dat erop dat de agent niet naar verwachting werkt.

**Nauwkeurigheid:** Hoe vaak produceert de agent correcte of gewenste uitvoer? De definitie van nauwkeurigheid verschilt (bijvoorbeeld correctheid bij het oplossen van problemen, nauwkeurigheid van informatie ophalen of gebruikerstevredenheid). De eerste stap is bepalen hoe succes er voor jouw agent uitziet. Je kunt de nauwkeurigheid bijhouden via geautomatiseerde controles, evaluatiescores of labels voor taakvoltooiing. Je kunt traces bijvoorbeeld markeren als 'geslaagd' of 'mislukt'. 

**Geautomatiseerde evaluatiemeetwaarden:** Je kunt ook geautomatiseerde evaluaties instellen. Je kunt bijvoorbeeld een LLM gebruiken om de uitvoer van de agent te beoordelen, bijvoorbeeld op behulpzaamheid en nauwkeurigheid. Er zijn ook verschillende opensourcebibliotheken die je helpen om verschillende aspecten van de agent te beoordelen. Bijvoorbeeld [RAGAS](https://docs.ragas.io/) voor RAG-agenten of [LLM Guard](https://github.com/protectai/llm-guard) om schadelijke taal of promptinjectie op te sporen. 

In de praktijk biedt een combinatie van deze meetwaarden het beste beeld van de staat van een AI-agent. In de [voorbeeldnotebook](./code_samples/10-expense_claim-demo.ipynb) in dit hoofdstuk laten we zien hoe deze meetwaarden er in concrete voorbeelden uitzien, maar eerst bekijken we hoe een typische evaluatieworkflow eruitziet.

## Instrumentatie toevoegen aan je agent

Om tracegegevens te verzamelen, moet je instrumentatie aan je code toevoegen. Het doel is de agentcode zo te instrumenteren dat deze traces en meetwaarden genereert die door een observability-platform kunnen worden vastgelegd, verwerkt en gevisualiseerd.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) is uitgegroeid tot een industriestandaard voor observability van LLM's. Het biedt een verzameling API's, SDK's en tools om telemetriegegevens te genereren, verzamelen en exporteren. 

Er zijn veel instrumentatiebibliotheken die bestaande agentframeworks omhullen en het eenvoudig maken om OpenTelemetry-spans naar een observability-tool te exporteren. Microsoft Agent Framework is standaard geïntegreerd met OpenTelemetry. Hieronder zie je een voorbeeld van instrumentatie van een MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

De [voorbeeldnotebook](./code_samples/10-expense_claim-demo.ipynb) in dit hoofdstuk laat zien hoe je instrumentatie aan je MAF-agent toevoegt.

**Spans handmatig aanmaken:** Hoewel instrumentatiebibliotheken een goede basis bieden, zijn er vaak situaties waarin gedetailleerdere of aangepaste informatie nodig is. Je kunt handmatig spans aanmaken om aangepaste applicatielogica toe te voegen. Belangrijker nog is dat je daarmee automatisch of handmatig aangemaakte spans kunt verrijken met aangepaste attributen (ook wel tags of metadata genoemd). Deze attributen kunnen bedrijfsspecifieke gegevens, tussentijdse berekeningen of context bevatten die nuttig kan zijn voor foutopsporing of analyse, zoals `user_id`, `session_id` of `model_version`.

Voorbeeld van het handmatig aanmaken van traces en spans met de [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent evalueren

Observeerbaarheid levert ons meetwaarden op, maar evaluatie is het proces waarbij we die gegevens analyseren (en tests uitvoeren) om te bepalen hoe goed een AI-agent presteert en hoe die kan worden verbeterd. Met andere woorden: hoe gebruik je die traces en meetwaarden om de agent te beoordelen en beslissingen te nemen? 

Regelmatige evaluatie is belangrijk omdat AI-agenten vaak niet-deterministisch zijn en zich kunnen ontwikkelen (door updates of veranderend modelgedrag). Zonder evaluatie weet je niet of je 'slimme agent' zijn werk daadwerkelijk goed doet of dat de prestaties achteruit zijn gegaan.

Er zijn twee categorieën evaluaties voor AI-agenten: **online-evaluatie** en **offline-evaluatie**. Beide zijn waardevol en vullen elkaar aan. Meestal beginnen we met offline-evaluatie, omdat dit de minimale noodzakelijke stap is voordat je een agent implementeert.

### Offline-evaluatie

![Datasetitems in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Hierbij evalueer je de agent in een gecontroleerde omgeving, doorgaans met testdatasets in plaats van livegebruikersvragen. Je gebruikt zorgvuldig samengestelde datasets waarin de verwachte uitvoer of het juiste gedrag bekend is, en voert je agent daarop uit. 

Als je bijvoorbeeld een agent hebt gebouwd die rekenkundige vraagstukken oplost, kun je een [testdataset](https://huggingface.co/datasets/openai/gsm8k) met 100 vraagstukken en bekende antwoorden hebben. Offline-evaluatie vindt vaak plaats tijdens de ontwikkeling (en kan deel uitmaken van CI/CD-pipelines) om verbeteringen te controleren of regressies te voorkomen. Het voordeel is dat deze evaluatie **herhaalbaar is en duidelijke nauwkeurigheidsmeetwaarden oplevert, omdat je over de juiste antwoorden beschikt**. Je kunt ook gebruikersvragen simuleren en de antwoorden van de agent vergelijken met ideale antwoorden, of geautomatiseerde meetwaarden gebruiken zoals hierboven beschreven. 

De grootste uitdaging bij offline-evaluatie is ervoor te zorgen dat je testdataset uitgebreid en relevant blijft: de agent presteert misschien goed op een vaste testset, maar kan in productie heel andere vragen tegenkomen. Houd testsets daarom actueel met nieuwe uitzonderingssituaties en voorbeelden die praktijkscenario's weerspiegelen​. Een combinatie van kleine 'smoketestgevallen' en grotere evaluatiesets is nuttig: kleine sets voor snelle controles en grotere sets voor bredere prestatiemeetwaarden​.

### Online-evaluatie 

![Overzicht van observability-meetwaarden](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Dit verwijst naar het evalueren van de agent in een liveomgeving, oftewel tijdens daadwerkelijk gebruik in productie. Bij online-evaluatie worden de prestaties van de agent tijdens echte gebruikersinteracties bewaakt en worden de resultaten voortdurend geanalyseerd. 

Je kunt bijvoorbeeld succespercentages, gebruikerstevredenheidsscores of andere meetwaarden voor liveverkeer bijhouden. Het voordeel van online-evaluatie is dat deze **zaken aan het licht brengt die je in een laboratoriumomgeving misschien niet zou verwachten**: je kunt modeldrift in de loop der tijd waarnemen (als de effectiviteit van de agent afneemt doordat invoerpatronen veranderen) en onverwachte vragen of situaties opmerken die niet in je testgegevens voorkwamen​. Zo krijg je een realistisch beeld van hoe de agent zich in de praktijk gedraagt. 

Bij online-evaluatie verzamel je vaak impliciete en expliciete gebruikersfeedback, zoals besproken, en voer je mogelijk schaduwtests of A/B-tests uit (waarbij een nieuwe versie van de agent parallel draait om deze met de oude te vergelijken). De uitdaging is dat het lastig kan zijn om betrouwbare labels of scores te krijgen voor live-interacties: je bent mogelijk aangewezen op gebruikersfeedback of downstreammeetwaarden (zoals of de gebruiker op het resultaat heeft geklikt). 

### De twee combineren

Online- en offline-evaluaties sluiten elkaar niet uit; ze vullen elkaar juist uitstekend aan. Inzichten uit onlinebewaking (bijvoorbeeld nieuwe typen gebruikersvragen waarbij de agent slecht presteert) kunnen worden gebruikt om offline-testdatasets uit te breiden en te verbeteren. Omgekeerd kunnen agenten die goed presteren in offlinetests met meer vertrouwen worden geïmplementeerd en online worden bewaakt. 

Veel teams hanteren zelfs een cyclus: 

_offline evalueren -> implementeren -> online bewaken -> nieuwe foutgevallen verzamelen -> toevoegen aan de offlinedataset -> agent verfijnen -> herhalen_.

## Veelvoorkomende problemen

Wanneer je AI-agenten in productie implementeert, kun je verschillende uitdagingen tegenkomen. Hier volgen enkele veelvoorkomende problemen en mogelijke oplossingen:

| **Probleem**    | **Mogelijke oplossing**   |
| ------------- | ------------------ |
| AI-agent voert taken niet consistent uit | - Verfijn de prompt voor de AI-agent; wees duidelijk over de doelstellingen.<br>- Ga na of het helpt om taken op te splitsen in deeltaken en deze door meerdere agenten te laten uitvoeren. |
| AI-agent komt in een voortdurende lus terecht  | - Zorg voor duidelijke beëindigingsvoorwaarden, zodat de agent weet wanneer het proces moet stoppen.<br>- Gebruik voor complexe taken die redeneren en plannen vereisen een groter model dat is gespecialiseerd in redeneertaken. |
| Toolaanroepen van de AI-agent werken niet goed   | - Test en valideer de uitvoer van de tool buiten het agentsysteem.<br>- Verfijn de gedefinieerde parameters, prompts en namen van tools.  |
| Multi-agentsysteem presteert niet consistent | - Verfijn de prompts voor elke agent om ervoor te zorgen dat ze specifiek zijn en van elkaar verschillen.<br>- Bouw een hiërarchisch systeem met een 'routeringsagent' of controlleragent die bepaalt welke agent de juiste is. |

Veel van deze problemen kunnen effectiever worden opgespoord wanneer observeerbaarheid is ingericht. De traces en meetwaarden die we eerder bespraken, helpen precies te bepalen waar in de agentworkflow problemen optreden, waardoor foutopsporing en optimalisatie veel efficiënter verlopen.

## Kosten beheren

Hier volgen enkele strategieën om de kosten van het implementeren van AI-agenten in productie te beheersen:

**Kleinere modellen gebruiken:** Small Language Models (SLM's) kunnen goed presteren bij bepaalde agenttoepassingen en de kosten aanzienlijk verlagen. Zoals eerder vermeld, is het bouwen van een evaluatiesysteem om de prestaties te bepalen en te vergelijken met die van grotere modellen de beste manier om te begrijpen hoe goed een SLM zal presteren voor jouw toepassing. Overweeg SLM's te gebruiken voor eenvoudigere taken, zoals intentieclassificatie of parameterextractie, en grotere modellen te reserveren voor complexe redeneringen.

**Een routeringsmodel gebruiken:** Een vergelijkbare strategie is het gebruik van verschillende modellen in verschillende formaten. Je kunt een LLM/SLM of een serverloze functie gebruiken om aanvragen op basis van hun complexiteit naar de best passende modellen te routeren. Dit helpt ook de kosten te verlagen en zorgt tegelijkertijd voor goede prestaties bij de juiste taken. Routeer bijvoorbeeld eenvoudige query's naar kleinere, snellere modellen en gebruik dure grote modellen alleen voor complexe redeneertaken.

**Antwoorden cachen:** Het identificeren van veelvoorkomende aanvragen en taken en het aanbieden van de antwoorden voordat ze door je agentsysteem gaan, is een goede manier om het aantal vergelijkbare aanvragen te verlagen. Je kunt zelfs een flow implementeren om met behulp van eenvoudigere AI-modellen te bepalen hoe sterk een aanvraag lijkt op aanvragen in je cache. Deze strategie kan de kosten voor veelgestelde vragen of veelvoorkomende workflows aanzienlijk verlagen.

## Laten we eens kijken hoe dit in de praktijk werkt

Voer de [evaluatienotebook van Foundry](./code_samples/10-python-agent-framework.ipynb) uit en voltooi daarvoor de [cursusconfiguratie](../00-course-setup/README.md#verify-your-setup). De evaluator gebruikt dezelfde modelimplementatie en vereist geen externe telemetrieservice.

In de [voorbeeldnotebook van deze sectie](./code_samples/10-expense_claim-demo.ipynb) bekijken we voorbeelden van hoe we observeerbaarheidstools kunnen gebruiken om onze agent te bewaken en te evalueren.


### Heb je meer vragen over AI-agents in productie?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agents.

## Vorige les

[Ontwerppatroon voor metacognitie](../09-metacognition/README.md)

## Volgende les

[Agentprotocollen](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->