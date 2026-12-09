[![Agentic RAG](../../../translated_images/nl/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Agentic RAG

Deze les biedt een uitgebreid overzicht van Agentic Retrieval-Augmented Generation (Agentic RAG), een opkomend AI-paradigma waarbij grote taalmodellen (LLM's) zelfstandig hun volgende stappen plannen terwijl ze informatie uit externe bronnen ophalen. In tegenstelling tot statische patronen van eerst ophalen en dan lezen, omvat Agentic RAG iteratieve aanroepen van de LLM, afgewisseld met aanroepen van tools of functies en gestructureerde uitvoer. Het systeem evalueert resultaten, verfijnt zoekopdrachten, roept zo nodig aanvullende tools aan en herhaalt deze cyclus totdat een bevredigende oplossing is bereikt.

## Inleiding

Voltooi voor het [Python-notebook](./code_samples/05-python-agent-framework.ipynb) de [installatie van het Foundry-notebook](../00-course-setup/README.md#verify-your-setup). De kennisbank bevindt zich in het geheugen: er is geen Azure AI Search-service, index of sleutel nodig.

Deze les behandelt

- **Agentic RAG begrijpen:** Leer over het opkomende paradigma in AI waarbij grote taalmodellen (LLM's) zelfstandig hun volgende stappen plannen terwijl ze informatie uit externe gegevensbronnen ophalen.
- **De iteratieve maker-checker-aanpak begrijpen:** Begrijp de lus van iteratieve aanroepen van de LLM, afgewisseld met aanroepen van tools of functies en gestructureerde uitvoer, die is ontworpen om de juistheid te verbeteren en onjuist gevormde zoekopdrachten af te handelen.
- **Praktische toepassingen verkennen:** Identificeer scenario's waarin Agentic RAG uitblinkt, zoals omgevingen waarin juistheid vooropstaat, complexe database-interacties en uitgebreide workflows.

## Leerdoelen

Na het voltooien van deze les weet je hoe je/kun je:

- **Agentic RAG begrijpen:** Leer over het opkomende paradigma in AI waarbij grote taalmodellen (LLM's) zelfstandig hun volgende stappen plannen terwijl ze informatie uit externe gegevensbronnen ophalen.
- **Iteratieve maker-checker-aanpak:** Begrijp het concept van een lus met iteratieve aanroepen van de LLM, afgewisseld met aanroepen van tools of functies en gestructureerde uitvoer, die is ontworpen om de juistheid te verbeteren en onjuist gevormde zoekopdrachten af te handelen.
- **Het redeneerproces beheren:** Begrijp hoe het systeem zijn eigen redeneerproces beheert en beslissingen neemt over hoe het problemen aanpakt, zonder te vertrouwen op vooraf gedefinieerde routes.
- **Workflow:** Begrijp hoe een agentisch model zelfstandig besluit om rapporten over markttrends op te halen, gegevens over concurrenten te identificeren, interne verkoopcijfers te correleren, bevindingen samen te brengen en de strategie te evalueren.
- **Iteratieve lussen, toolintegratie en geheugen:** Leer hoe het systeem steunt op een interactiepatroon met lussen en gedurende alle stappen de status en het geheugen bijhoudt om herhalende lussen te voorkomen en weloverwogen beslissingen te nemen.
- **Faalmodi afhandelen en zelfcorrectie:** Verken de robuuste mechanismen voor zelfcorrectie van het systeem, waaronder herhalen en opnieuw zoeken, diagnostische tools gebruiken en terugvallen op menselijk toezicht.
- **Grenzen van autonomie:** Begrijp de beperkingen van Agentic RAG, met aandacht voor domeinspecifieke autonomie, afhankelijkheid van infrastructuur en het naleven van vangrails.
- **Praktische toepassingen en waarde:** Identificeer scenario's waarin Agentic RAG uitblinkt, zoals omgevingen waarin juistheid vooropstaat, complexe database-interacties en uitgebreide workflows.
- **Governance, transparantie en vertrouwen:** Leer over het belang van governance en transparantie, waaronder verklaarbaar redeneren, beheersing van vooroordelen en menselijk toezicht.

## Wat is Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) is een opkomend AI-paradigma waarbij grote taalmodellen (LLM's) zelfstandig hun volgende stappen plannen terwijl ze informatie uit externe bronnen ophalen. In tegenstelling tot statische patronen van eerst ophalen en dan lezen, omvat Agentic RAG iteratieve aanroepen van de LLM, afgewisseld met aanroepen van tools of functies en gestructureerde uitvoer. Het systeem evalueert resultaten, verfijnt zoekopdrachten, roept zo nodig aanvullende tools aan en herhaalt deze cyclus totdat een bevredigende oplossing is bereikt. Deze iteratieve 'maker-checker'-aanpak verbetert de juistheid, handelt onjuist gevormde zoekopdrachten af en zorgt voor resultaten van hoge kwaliteit.

Het systeem beheert actief zijn eigen redeneerproces, herschrijft mislukte zoekopdrachten, kiest andere ophaalmethoden en integreert meerdere tools, zoals vectorzoekopdrachten in Azure AI Search, SQL-databases of aangepaste API's, voordat het zijn antwoord afrondt. Het onderscheidende kenmerk van een agentisch systeem is het vermogen om het eigen redeneerproces te beheren. Traditionele RAG-implementaties vertrouwen op vooraf gedefinieerde routes, maar een agentisch systeem bepaalt zelfstandig de volgorde van stappen op basis van de kwaliteit van de gevonden informatie.

## Agentic Retrieval-Augmented Generation (Agentic RAG) definiëren

Agentic Retrieval-Augmented Generation (Agentic RAG) is een opkomend paradigma in AI-ontwikkeling waarbij LLM's niet alleen informatie uit externe gegevensbronnen ophalen, maar ook zelfstandig hun volgende stappen plannen. In tegenstelling tot statische patronen van eerst ophalen en dan lezen of zorgvuldig uitgeschreven promptreeksen, omvat Agentic RAG een lus met iteratieve aanroepen van de LLM, afgewisseld met aanroepen van tools of functies en gestructureerde uitvoer. Bij elke beurt evalueert het systeem de resultaten die het heeft verkregen, beslist het of de zoekopdrachten moeten worden verfijnd, roept het zo nodig aanvullende tools aan en herhaalt het deze cyclus totdat een bevredigende oplossing is bereikt.

Deze iteratieve 'maker-checker'-werkwijze is bedoeld om de juistheid te verbeteren, onjuist gevormde zoekopdrachten naar gestructureerde databases (bijv. NL2SQL) af te handelen en evenwichtige resultaten van hoge kwaliteit te garanderen. In plaats van uitsluitend te vertrouwen op zorgvuldig ontworpen promptketens, beheert het systeem actief zijn eigen redeneerproces. Het kan mislukte zoekopdrachten herschrijven, andere ophaalmethoden kiezen en meerdere tools integreren, zoals vectorzoekopdrachten in Azure AI Search, SQL-databases of aangepaste API's, voordat het zijn antwoord afrondt. Hierdoor zijn overmatig complexe orkestratiekaders niet nodig. In plaats daarvan kan een relatief eenvoudige lus van 'LLM-aanroep → toolgebruik → LLM-aanroep → …' geavanceerde, goed onderbouwde uitvoer opleveren.

![Kernlus van Agentic RAG](../../../translated_images/nl/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Het redeneerproces beheren

Het onderscheidende kenmerk dat een systeem 'agentisch' maakt, is het vermogen om zijn eigen redeneerproces te beheren. Traditionele RAG-implementaties zijn vaak afhankelijk van mensen die vooraf een route voor het model vastleggen: een redeneerketen die beschrijft wat er moet worden opgehaald en wanneer.
Maar wanneer een systeem echt agentisch is, beslist het intern hoe het het probleem aanpakt. Het voert niet zomaar een script uit; het bepaalt zelfstandig de volgorde van stappen op basis van de kwaliteit van de gevonden informatie.
Als het bijvoorbeeld wordt gevraagd om een productlanceringsstrategie te maken, vertrouwt het niet alleen op een prompt waarin de volledige onderzoeks- en besluitvormingsworkflow staat beschreven. In plaats daarvan besluit het agentische model zelfstandig om:

1. Actuele rapporten over markttrends op te halen met Bing Web Grounding
2. Relevante gegevens over concurrenten te identificeren met Azure AI Search.
3.	Interne historische verkoopcijfers te correleren met Azure SQL Database.
4. De bevindingen samen te brengen in een samenhangende strategie, georkestreerd via Azure OpenAI Service.
5.	De strategie op hiaten of inconsistenties te evalueren en zo nodig een nieuwe ophaalronde te starten.
Al deze stappen—zoekopdrachten verfijnen, bronnen kiezen en doorgaan totdat het model tevreden is met het antwoord—worden door het model bepaald en niet vooraf door een mens uitgeschreven.

## Iteratieve lussen, toolintegratie en geheugen

![Architectuur voor toolintegratie](../../../translated_images/nl/tool-integration.0f569710b5c17c10.webp)

Een agentisch systeem steunt op een interactiepatroon met lussen:

- **Eerste aanroep:** Het doel van de gebruiker (ook wel de gebruikersprompt) wordt aan de LLM voorgelegd.
- **Toolaanroep:** Als het model ontbrekende informatie of dubbelzinnige instructies vaststelt, kiest het een tool of ophaalmethode—zoals een query op een vectordatabase (bijv. Azure AI Search Hybrid Search op privégegevens) of een gestructureerde SQL-aanroep—om meer context te verzamelen.
- **Beoordeling en verfijning:** Nadat de geretourneerde gegevens zijn beoordeeld, beslist het model of de informatie volstaat. Zo niet, dan verfijnt het de query, probeert het een andere tool of past het zijn aanpak aan.
- **Herhalen totdat het model tevreden is:** Deze cyclus gaat door totdat het model vaststelt dat het voldoende duidelijkheid en bewijs heeft om een definitief, goed onderbouwd antwoord te geven.
- **Geheugen en status:** Doordat het systeem de status en het geheugen gedurende alle stappen bijhoudt, kan het eerdere pogingen en hun uitkomsten in herinnering brengen. Zo voorkomt het herhalende lussen en neemt het tijdens het proces beter onderbouwde beslissingen.

Na verloop van tijd ontstaat zo een gevoel van voortschrijdend begrip, waardoor het model complexe taken met meerdere stappen kan uitvoeren zonder dat een mens voortdurend hoeft in te grijpen of de prompt hoeft aan te passen.

## Faalmodi afhandelen en zelfcorrectie

De autonomie van Agentic RAG omvat ook robuuste mechanismen voor zelfcorrectie. Wanneer het systeem vastloopt—bijvoorbeeld doordat het irrelevante documenten ophaalt of onjuist gevormde zoekopdrachten tegenkomt—kan het:

- **Herhalen en opnieuw zoeken:** In plaats van antwoorden met weinig waarde te geven, probeert het model nieuwe zoekstrategieën, herschrijft het databasequery's of bekijkt het alternatieve gegevenssets.
- **Diagnostische tools gebruiken:** Het systeem kan aanvullende functies aanroepen die zijn ontworpen om het te helpen bij het opsporen van fouten in zijn redeneerstappen of bij het bevestigen van de juistheid van opgehaalde gegevens. Tools zoals Azure AI Tracing zijn belangrijk voor robuuste waarneembaarheid en monitoring.
- **Terugvallen op menselijk toezicht:** In scenario's met grote gevolgen of herhaalde fouten kan het model onzekerheid signaleren en om menselijke begeleiding vragen. Zodra de mens corrigerende feedback geeft, kan het model die les voortaan toepassen.

Dankzij deze iteratieve en dynamische aanpak kan het model zich voortdurend verbeteren. Zo is het niet slechts een systeem dat één keer een antwoord geeft, maar een systeem dat leert van zijn misstappen tijdens een sessie.

![Zelfcorrectiemechanisme](../../../translated_images/nl/self-correction.da87f3783b7f174b.webp)

## Grenzen van autonomie

Ondanks zijn autonomie binnen een taak is Agentic RAG niet te vergelijken met kunstmatige algemene intelligentie. De 'agentische' mogelijkheden zijn beperkt tot de tools, gegevensbronnen en beleidsregels die menselijke ontwikkelaars aanbieden. Het systeem kan geen eigen tools bedenken en kan de vastgestelde domeingrenzen niet overschrijden. Het blinkt juist uit in het dynamisch orkestreren van de beschikbare middelen.
Belangrijke verschillen met geavanceerdere vormen van AI zijn:

1. **Domeinspecifieke autonomie:** Agentic RAG-systemen richten zich op het behalen van door de gebruiker gedefinieerde doelen binnen een bekend domein. Ze gebruiken strategieën zoals het herschrijven van zoekopdrachten of het selecteren van tools om resultaten te verbeteren.
2. **Afhankelijk van infrastructuur:** De mogelijkheden van het systeem zijn afhankelijk van de tools en gegevens die ontwikkelaars integreren. Zonder menselijke tussenkomst kan het deze grenzen niet overschrijden.
3. **Vangrails respecteren:** Ethische richtlijnen, nalevingsregels en bedrijfsbeleid blijven zeer belangrijk. De vrijheid van de agent wordt altijd begrensd door veiligheidsmaatregelen en toezichtmechanismen (hopelijk?)

## Praktische toepassingen en waarde

Agentic RAG blinkt uit in scenario's die iteratieve verfijning en precisie vereisen:

1. **Omgevingen waarin juistheid vooropstaat:** Bij nalevingscontroles, regelgevingsanalyses of juridisch onderzoek kan het agentische model feiten herhaaldelijk verifiëren, meerdere bronnen raadplegen en zoekopdrachten herschrijven totdat het een grondig gecontroleerd antwoord oplevert.
2. **Complexe database-interacties:** Bij het werken met gestructureerde gegevens, waarbij query's vaak mislukken of moeten worden aangepast, kan het systeem de query's zelfstandig verfijnen met Azure SQL of Microsoft Fabric OneLake. Zo zorgt het ervoor dat de uiteindelijke gegevensophaling overeenkomt met de bedoeling van de gebruiker.
3. **Uitgebreide workflows:** Langdurige sessies kunnen zich ontwikkelen wanneer nieuwe informatie beschikbaar komt. Agentic RAG kan voortdurend nieuwe gegevens verwerken en strategieën aanpassen naarmate het meer leert over het probleemgebied.

## Governance, transparantie en vertrouwen

Naarmate deze systemen zelfstandiger worden in hun redeneerproces, zijn governance en transparantie cruciaal:

- **Verklaarbaar redeneren:** Het model kan een controlespoor bieden van de zoekopdrachten die het heeft uitgevoerd, de bronnen die het heeft geraadpleegd en de redeneerstappen die het heeft gezet om tot zijn conclusie te komen. Tools zoals Azure AI Content Safety en Azure AI Tracing / GenAIOps kunnen helpen de transparantie te behouden en risico's te beperken.
- **Beheersing van vooroordelen en evenwichtige gegevensophaling:** Ontwikkelaars kunnen ophaalstrategieën afstemmen zodat evenwichtige, representatieve gegevensbronnen worden meegenomen. Ze kunnen uitvoer ook regelmatig controleren op vooroordelen of vertekende patronen met behulp van aangepaste modellen voor geavanceerde datawetenschapsorganisaties die Azure Machine Learning gebruiken.
- **Menselijk toezicht en naleving:** Bij gevoelige taken blijft menselijke beoordeling essentieel. Agentic RAG vervangt het menselijke oordeel niet bij beslissingen met grote gevolgen, maar versterkt het door grondiger gecontroleerde opties aan te bieden.

Tools die een duidelijk overzicht van acties bieden, zijn essentieel. Zonder deze tools kan het heel moeilijk zijn om fouten in een proces met meerdere stappen op te sporen. Bekijk het volgende voorbeeld van Literal AI (het bedrijf achter Chainlit) van een agentuitvoering:

![Voorbeeld van een agentuitvoering](../../../translated_images/nl/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusie

Agentic RAG is een natuurlijke evolutie in de manier waarop AI-systemen complexe, data-intensieve taken uitvoeren. Door een interactiepatroon met lussen te hanteren, zelfstandig tools te selecteren en zoekopdrachten te verfijnen totdat een resultaat van hoge kwaliteit is bereikt, gaat het systeem verder dan het statisch volgen van prompts en wordt het een adaptievere, contextbewuste besluitvormer. Hoewel deze agentische mogelijkheden nog steeds begrensd zijn door door mensen gedefinieerde infrastructuur en ethische richtlijnen, maken ze rijkere, dynamischere en uiteindelijk nuttigere AI-interacties mogelijk voor zowel bedrijven als eindgebruikers.

### Meer vragen over Agentic RAG?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agents.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Retrieval Augmented Generation (RAG) implementeren met Azure OpenAI Service: Leer hoe je je eigen gegevens kunt gebruiken met Azure OpenAI Service. Deze Microsoft Learn-module biedt een uitgebreide handleiding voor de implementatie van RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluatie en waarneembaarheid in Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Wat is Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: een complete handleiding voor retrieval augmented generation op basis van agents – Nieuws uit de wereld van generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: geef je RAG een boost met queryherformulering en self-query! Hugging Face Open-Source AI Cookbook</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentische lagen toevoegen aan RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">De toekomst van kennisassistenten: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Agentische RAG-systemen bouwen</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Microsoft Foundry Agent Service gebruiken om je AI-agents op te schalen</a>

### Wetenschappelijke artikelen

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteratieve verfijning met zelffeedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: taalagents met verbaal versterkend leren</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: grote taalmodellen kunnen zichzelf corrigeren met tool-interactieve kritiek</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: een overzicht van agentische RAG</a>

## Deze agent testen met een rooktest (optioneel)

Nadat je in [Les 16](../16-deploying-scalable-agents/README.md) hebt geleerd hoe je agents implementeert, kun je een rooktest uitvoeren voor `TravelRAGAgent` van deze les — om te controleren of de antwoorden verankerd blijven in de kennisbank — met [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Zie [`tests/README.md`](../tests/README.md) voor instructies om dit uit te voeren.

## Vorige les

[Ontwerppatroon voor toolgebruik](../04-tool-use/README.md)

## Volgende les

[Betrouwbare AI-agents bouwen](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->