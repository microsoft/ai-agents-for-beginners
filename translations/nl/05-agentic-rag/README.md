[![Agentic RAG](../../../translated_images/nl/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Agentic RAG

Deze les biedt een uitgebreid overzicht van (Agentic RAG), een opkomend AI-paradigma waarin grote taalmodellen (LLM's) autonoom hun volgende stappen plannen terwijl ze informatie uit externe bronnen ophalen. In tegenstelling tot statische patronen waarbij informatie eerst wordt opgehaald en daarna gelezen, bestaat Agentic RAG uit iteratieve aanroepen van de LLM, afgewisseld met tool- of functieaanroepen en gestructureerde uitvoer. Het systeem beoordeelt de resultaten, verfijnt zoekopdrachten, roept zo nodig aanvullende tools aan en herhaalt deze cyclus totdat een bevredigende oplossing is bereikt.

## Inleiding

Voltooi voor het [Python-notebook](./code_samples/05-python-agent-framework.ipynb)de [Foundry-notebookinstellingen](../00-course-setup/README.md#verify-your-setup). De kennisbank bevindt zich in het geheugen: een Azure AI Search-service, index of sleutel is niet nodig.

In deze les komen de volgende onderwerpen aan bod

- **Agentic RAG begrijpen:**  Leer meer over het opkomende AI-paradigma waarin grote taalmodellen (LLM's) autonoom hun volgende stappen plannen terwijl ze informatie uit externe gegevensbronnen ophalen.
- **De iteratieve aanpak volgens het maker-checker-principe begrijpen:** Begrijp de cyclus van iteratieve aanroepen van de LLM, afgewisseld met tool- of functieaanroepen en gestructureerde uitvoer, die is bedoeld om de juistheid te verbeteren en verkeerd geformuleerde query's af te handelen.
- **Praktische toepassingen verkennen:** Herken situaties waarin Agentic RAG uitblinkt, zoals omgevingen waarin juistheid vooropstaat, complexe interacties met databases en uitgebreide workflows.

## Leerdoelen

Na afloop van deze les weet je hoe je/kunt begrijpen:

- **Agentic RAG begrijpen:** Leer meer over het opkomende AI-paradigma waarin grote taalmodellen (LLM's) autonoom hun volgende stappen plannen terwijl ze informatie uit externe gegevensbronnen ophalen.
- **Iteratieve aanpak volgens het maker-checker-principe:** Begrijp het concept van een cyclus met iteratieve aanroepen van de LLM, afgewisseld met tool- of functieaanroepen en gestructureerde uitvoer, die is bedoeld om de juistheid te verbeteren en verkeerd geformuleerde query's af te handelen.
- **Het redeneerproces zelf beheren:** Begrijp hoe het systeem zijn redeneerproces zelf kan beheren en beslissingen neemt over de aanpak van problemen, zonder afhankelijk te zijn van vooraf gedefinieerde routes.
- **Workflow:** Begrijp hoe een agentisch model zelfstandig besluit om rapporten over markttrends op te halen, gegevens over concurrenten te identificeren, interne verkoopcijfers met elkaar in verband te brengen, bevindingen samen te vatten en de strategie te evalueren.
- **Iteratieve cycli, toolintegratie en geheugen:** Leer hoe het systeem afhankelijk is van een interactiepatroon in cycli, waarbij de status en het geheugen tussen stappen behouden blijven om herhalingen te voorkomen en goed geïnformeerde beslissingen te nemen.
- **Omgaan met foutscenario's en zelfcorrectie:** Verken de robuuste mechanismen voor zelfcorrectie van het systeem, waaronder itereren en opnieuw zoeken, diagnostische tools gebruiken en terugvallen op menselijk toezicht.
- **Grenzen van autonomie:** Begrijp de beperkingen van Agentic RAG, met aandacht voor domeinspecifieke autonomie, afhankelijkheid van infrastructuur en naleving van beperkingen.
- **Praktische toepassingen en meerwaarde:** Herken situaties waarin Agentic RAG uitblinkt, zoals omgevingen waarin juistheid vooropstaat, complexe interacties met databases en uitgebreide workflows.
- **Governance, transparantie en vertrouwen:** Leer waarom governance en transparantie belangrijk zijn, waaronder uitlegbaar redeneren, beheersing van vooroordelen en menselijk toezicht.

## Wat is Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) is een opkomend AI-paradigma waarin grote taalmodellen (LLM's) autonoom hun volgende stappen plannen terwijl ze informatie uit externe bronnen ophalen. In tegenstelling tot statische patronen waarbij informatie eerst wordt opgehaald en daarna gelezen, bestaat Agentic RAG uit iteratieve aanroepen van de LLM, afgewisseld met tool- of functieaanroepen en gestructureerde uitvoer. Het systeem beoordeelt de resultaten, verfijnt zoekopdrachten, roept zo nodig aanvullende tools aan en herhaalt deze cyclus totdat een bevredigende oplossing is bereikt. Deze iteratieve aanpak volgens het 'maker-checker'-principe verbetert de juistheid, handelt verkeerd geformuleerde query's af en zorgt voor resultaten van hoge kwaliteit.

Het systeem beheert zijn redeneerproces actief: het herschrijft mislukte query's, kiest andere ophaalmethoden en combineert meerdere tools, zoals vectorgestuurd zoeken in Azure AI Search, SQL-databases of aangepaste API's, voordat het een antwoord afrondt. Het onderscheidende kenmerk van een agentisch systeem is dat het zijn redeneerproces zelf kan beheren. Traditionele RAG-implementaties vertrouwen op vooraf gedefinieerde routes, maar een agentisch systeem bepaalt zelfstandig de volgorde van de stappen op basis van de kwaliteit van de gevonden informatie.

## Agentic Retrieval-Augmented Generation definiëren (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) is een opkomend paradigma in de AI-ontwikkeling waarin LLM's niet alleen informatie uit externe gegevensbronnen ophalen, maar ook autonoom hun volgende stappen plannen. In tegenstelling tot statische patronen waarbij informatie eerst wordt opgehaald en daarna gelezen, of zorgvuldig uitgeschreven promptreeksen, bestaat Agentic RAG uit een cyclus van iteratieve aanroepen van de LLM, afgewisseld met tool- of functieaanroepen en gestructureerde uitvoer. Bij elke stap beoordeelt het systeem de verkregen resultaten, beslist het of de zoekopdrachten moeten worden verfijnd, roept het zo nodig aanvullende tools aan en herhaalt het deze cyclus totdat een bevredigende oplossing is bereikt.

Deze iteratieve aanpak volgens het 'maker-checker'-principe is bedoeld om de juistheid te verbeteren en verkeerd geformuleerde query's voor gestructureerde databases af te handelen (bijv. NL2SQL), en evenwichtige resultaten van hoge kwaliteit te waarborgen. In plaats van uitsluitend te vertrouwen op zorgvuldig ontworpen promptketens, beheert het systeem zijn redeneerproces actief. Het kan mislukte query's herschrijven, andere ophaalmethoden kiezen en meerdere tools combineren, zoals vectorgestuurd zoeken in Azure AI Search, SQL-databases of aangepaste API's, voordat het een antwoord afrondt. Daardoor zijn al te complexe orkestratiekaders niet nodig. In plaats daarvan kan een relatief eenvoudige cyclus van 'LLM-aanroep → toolgebruik → LLM-aanroep → …' geavanceerde en goed onderbouwde uitvoer opleveren.

![Kerncyclus van Agentic RAG](../../../translated_images/nl/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Het redeneerproces zelf beheren

Het onderscheidende kenmerk dat een systeem 'agentisch' maakt, is dat het zijn redeneerproces zelf kan beheren. Traditionele RAG-implementaties zijn vaak afhankelijk van een pad dat mensen vooraf voor het model definiëren: een chain-of-thought die aangeeft wat en wanneer moet worden opgehaald.
Maar een echt agentisch systeem bepaalt intern zelf hoe het probleem moet worden aangepakt. Het voert niet alleen een script uit, maar bepaalt zelfstandig de volgorde van de stappen op basis van de kwaliteit van de informatie die het vindt.
Als het bijvoorbeeld wordt gevraagd een productlanceringsstrategie op te stellen, vertrouwt het niet uitsluitend op een prompt die de volledige onderzoeks- en besluitvormingsworkflow voorschrijft. In plaats daarvan besluit het agentische model zelfstandig om:

1. Met Bing Web Grounding actuele rapporten over markttrends op te halen
2. Met Azure AI Search relevante gegevens over concurrenten te identificeren.
3.	Met Azure SQL Database historische interne verkoopcijfers met elkaar in verband te brengen.
4. De bevindingen samen te voegen tot een samenhangende strategie, georkestreerd via Azure OpenAI Service.
5.	De strategie op hiaten en tegenstrijdigheden te beoordelen en zo nodig een nieuwe ophaalronde te starten.
Al deze stappen — zoekopdrachten verfijnen, bronnen kiezen en itereren totdat het model tevreden is met het antwoord — worden door het model bepaald en niet vooraf door een mens geprogrammeerd.

## Iteratieve cycli, toolintegratie en geheugen

![Architectuur voor toolintegratie](../../../translated_images/nl/tool-integration.0f569710b5c17c10.webp)

Een agentisch systeem is gebaseerd op een interactiepatroon in cycli:

- **Eerste aanroep:** Het doel van de gebruiker (oftewel de gebruikersprompt) wordt aan de LLM voorgelegd.
- **Tool aanroepen:** Als het model ontbrekende informatie of dubbelzinnige instructies vaststelt, selecteert het een tool of ophaalmethode, zoals een query op een vectordatabase (bijv. Hybrid Search in Azure AI Search op privégegevens) of een gestructureerde SQL-aanroep, om meer context te verzamelen.
- **Beoordeling en verfijning:** Na bestudering van de opgehaalde gegevens beslist het model of de informatie toereikend is. Zo niet, dan verfijnt het de query, probeert het een andere tool of past het zijn aanpak aan.
- **Herhalen totdat het model tevreden is:** Deze cyclus gaat door totdat het model vaststelt dat het voldoende duidelijkheid en bewijs heeft om een definitief, goed onderbouwd antwoord te geven.
- **Geheugen en status:** Doordat het systeem tussen de stappen door status en geheugen behoudt, kan het eerdere pogingen en de resultaten daarvan onthouden. Zo voorkomt het herhalingen en neemt het gaandeweg beter geïnformeerde beslissingen.

Na verloop van tijd ontstaat hierdoor een gevoel van voortschrijdend inzicht, waardoor het model complexe taken met meerdere stappen kan uitvoeren zonder dat een mens voortdurend hoeft in te grijpen of de prompt hoeft aan te passen.

## Omgaan met foutscenario's en zelfcorrectie

De autonomie van Agentic RAG omvat ook robuuste mechanismen voor zelfcorrectie. Wanneer het systeem vastloopt, bijvoorbeeld doordat het irrelevante documenten ophaalt of verkeerd geformuleerde query's tegenkomt, kan het:

- **Itereren en opnieuw zoeken:** In plaats van antwoorden met weinig waarde te geven, probeert het model nieuwe zoekstrategieën, herschrijft het databasequery's of bekijkt het alternatieve gegevenssets.
- **Diagnostische tools gebruiken:** Het systeem kan aanvullende functies aanroepen die zijn ontworpen om de redeneerstappen te helpen debuggen of de juistheid van opgehaalde gegevens te bevestigen. Tools zoals Azure AI Tracing zijn belangrijk voor robuuste observeerbaarheid en bewaking.
- **Terugvallen op menselijk toezicht:** In situaties met grote gevolgen of herhaaldelijke fouten kan het model onzekerheid signaleren en om menselijke begeleiding vragen. Zodra een mens corrigerende feedback geeft, kan het model die les meenemen in toekomstige antwoorden.

Dankzij deze iteratieve en dynamische aanpak kan het model zich voortdurend verbeteren. Zo is het niet slechts een systeem dat één keer antwoord geeft, maar een systeem dat tijdens een sessie leert van misstappen.

![Zelfcorrectiemechanisme](../../../translated_images/nl/self-correction.da87f3783b7f174b.webp)

## Grenzen van autonomie

Ondanks zijn autonomie binnen een taak is Agentic RAG niet te vergelijken met kunstmatige algemene intelligentie. De 'agentische' mogelijkheden zijn beperkt tot de tools, gegevensbronnen en beleidsregels die menselijke ontwikkelaars aanbieden. Het kan geen eigen tools bedenken of buiten de vastgestelde domeingrenzen treden. Het blinkt juist uit in het dynamisch orkestreren van de beschikbare middelen.
Belangrijke verschillen met geavanceerdere vormen van AI zijn onder meer:

1. **Domeinspecifieke autonomie:** Agentic RAG-systemen zijn gericht op het bereiken van door gebruikers bepaalde doelen binnen een bekend domein. Ze gebruiken strategieën zoals query's herschrijven of tools selecteren om de resultaten te verbeteren.
2. **Afhankelijk van infrastructuur:** De mogelijkheden van het systeem zijn afhankelijk van de tools en gegevens die ontwikkelaars integreren. Zonder menselijke tussenkomst kan het deze grenzen niet overschrijden.
3. **Beperkingen respecteren:** Ethische richtlijnen, nalevingsregels en bedrijfsbeleid blijven zeer belangrijk. De vrijheid van de agent wordt altijd beperkt door veiligheidsmaatregelen en toezichtmechanismen (hopelijk?)

## Praktische toepassingen en meerwaarde

Agentic RAG blinkt uit in situaties waarin iteratieve verfijning en precisie nodig zijn:

1. **Omgevingen waarin juistheid vooropstaat:** Bij nalevingscontroles, regelgevinganalyses of juridisch onderzoek kan het agentische model feiten herhaaldelijk verifiëren, meerdere bronnen raadplegen en query's herschrijven totdat het een grondig gecontroleerd antwoord oplevert.
2. **Complexe interacties met databases:** Bij gestructureerde gegevens, waarbij query's vaak mislukken of moeten worden aangepast, kan het systeem zijn query's autonoom verfijnen met Azure SQL of Microsoft Fabric OneLake. Zo sluit de uiteindelijke zoekopdracht aan op de bedoeling van de gebruiker.
3. **Uitgebreide workflows:** Langdurige sessies kunnen zich ontwikkelen wanneer nieuwe informatie beschikbaar komt. Agentic RAG kan voortdurend nieuwe gegevens opnemen en strategieën aanpassen naarmate het meer leert over het probleemgebied.

## Governance, transparantie en vertrouwen

Naarmate deze systemen autonomer gaan redeneren, zijn governance en transparantie cruciaal:

- **Uitlegbaar redeneren:** Het model kan een controlespoor geven van de query's die het heeft uitgevoerd, de bronnen die het heeft geraadpleegd en de redeneerstappen die tot de conclusie hebben geleid. Tools zoals Azure AI Content Safety en Azure AI Tracing / kunnen met GenAIOps helpen de transparantie te behouden en risico's te beperken.
- **Vooroordelen beheersen en evenwichtig ophalen:** Ontwikkelaars kunnen ophaalstrategieën afstemmen om ervoor te zorgen dat evenwichtige, representatieve gegevensbronnen worden meegenomen. Ook kunnen ze uitvoer regelmatig controleren op vooroordelen of scheve patronen, met behulp van aangepaste modellen voor geavanceerde data science-organisaties die Azure Machine Learning gebruiken.
- **Menselijk toezicht en naleving:** Bij gevoelige taken blijft menselijke beoordeling essentieel. Agentic RAG vervangt het menselijke oordeel bij beslissingen met grote gevolgen niet, maar ondersteunt het door grondiger gecontroleerde opties aan te bieden.

Tools die een duidelijk overzicht van acties bieden, zijn essentieel. Zonder zulke tools kan het debuggen van een proces met meerdere stappen erg moeilijk zijn. Bekijk het volgende voorbeeld van Literal AI (het bedrijf achter Chainlit) voor een agent-run:

![Voorbeeld van een agent-run](../../../translated_images/nl/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusie

Agentic RAG is een natuurlijke ontwikkeling in de manier waarop AI-systemen complexe taken met veel gegevens verwerken. Door een interactiepatroon in cycli te gebruiken, autonoom tools te selecteren en query's te verfijnen totdat een resultaat van hoge kwaliteit is bereikt, gaat het systeem verder dan het statisch volgen van prompts en wordt het een adaptievere, contextbewuste beslisser. Hoewel deze agentische mogelijkheden nog steeds begrensd zijn door door mensen gedefinieerde infrastructuur en ethische richtlijnen, maken ze rijkere, dynamischere en uiteindelijk nuttigere AI-interacties mogelijk voor zowel bedrijven als eindgebruikers.

### Meer vragen over Agentic RAG?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agents.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Retrieval Augmented Generation implementeren (RAG) met Azure OpenAI Service: leer hoe je je eigen gegevens gebruikt met Azure OpenAI Service. Deze Microsoft Learn-module biedt een uitgebreide handleiding voor het implementeren van RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluatie en observeerbaarheid in Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Wat is Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: een complete gids voor op agents gebaseerde Retrieval Augmented Generation – nieuws over generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentische RAG: geef je RAG een boost met queryherformulering en zelfquerying! Hugging Face Open-Source AI-kookboek</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentische lagen toevoegen aan RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">De toekomst van kennisassistenten: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Agentische RAG-systemen bouwen</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Microsoft Foundry Agent Service gebruiken om je AI-agents op te schalen</a>

### Academische artikelen

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteratieve verfijning met zelfevaluatie</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: taalagents met verbale reinforcement learning</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: grote taalmodellen kunnen zichzelf corrigeren met toolinteractieve kritiek</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentische Retrieval-Augmented Generation: een overzicht van agentische RAG</a>

## Deze agent testen met een rooktest (Optioneel)

Nadat je hebt geleerd hoe je agents kunt implementeren in [Les 16](../16-deploying-scalable-agents/README.md), kun je een rooktest uitvoeren op de agent van deze les `TravelRAGAgent` — om te controleren of de antwoorden onderbouwd blijven door de kennisbank — met [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Zie [`tests/README.md`](../tests/README.md) hoe je dit uitvoert.

## Vorige les

[Ontwerppatroon voor toolgebruik](../04-tool-use/README.md)

## Volgende les

[Betrouwbare AI-agents bouwen](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->