[![Ontwerp met meerdere agents](../../../translated_images/nl/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Ontwerppatronen voor meerdere agents

Zodra je aan een project gaat werken waarbij meerdere agents betrokken zijn, moet je het ontwerppatroon voor meerdere agents overwegen. Het is echter misschien niet meteen duidelijk wanneer je moet overstappen op meerdere agents en wat de voordelen daarvan zijn.

## Inleiding

Het [notebook voor meerdere agents](./code_samples/08-python-agent-framework.ipynb) gebruikt één Foundry-implementatie voor alle agents. Voltooi de [cursusinstellingen](../00-course-setup/README.md#verify-your-setup); voor dit notebook is geen Bing-verbinding nodig.

In deze les willen we de volgende vragen beantwoorden:

- In welke scenario's zijn meerdere agents geschikt?
- Wat zijn de voordelen van meerdere agents ten opzichte van één enkele agent die meerdere taken uitvoert?
- Wat zijn de bouwstenen voor het implementeren van het ontwerppatroon voor meerdere agents?
- Hoe krijgen we inzicht in de interacties tussen de verschillende agents?

## Leerdoelen

Na deze les kun je:

- scenario's herkennen waarin meerdere agents geschikt zijn
- de voordelen van meerdere agents ten opzichte van één enkele agent herkennen.
- de bouwstenen voor het implementeren van het ontwerppatroon voor meerdere agents begrijpen.

Wat is het grotere geheel?

*Meerdere agents vormen een ontwerppatroon waarmee verschillende agents kunnen samenwerken om een gemeenschappelijk doel te bereiken*.

Dit patroon wordt op grote schaal toegepast in uiteenlopende vakgebieden, waaronder robotica, autonome systemen en gedistribueerde computersystemen.

## Scenario's waarin meerdere agents geschikt zijn

In welke scenario's is het gebruik van meerdere agents een goede keuze? Er zijn veel scenario's waarin het voordelig is om meerdere agents in te zetten, met name in de volgende gevallen:

- **Grote werklasten**: Grote werklasten kunnen worden opgedeeld in kleinere taken en aan verschillende agents worden toegewezen. Zo kunnen ze parallel worden verwerkt en sneller worden afgerond. Een voorbeeld hiervan is een grote taak voor gegevensverwerking.
- **Complexe taken**: Net als grote werklasten kunnen complexe taken worden opgesplitst in kleinere subtaken en aan verschillende agents worden toegewezen. Elke agent kan zich specialiseren in een bepaald aspect van de taak. Een goed voorbeeld hiervan zijn autonome voertuigen, waarbij verschillende agents de navigatie, obstakeldetectie en communicatie met andere voertuigen beheren.
- **Uiteenlopende expertise**: Verschillende agents kunnen uiteenlopende expertise hebben, waardoor ze verschillende aspecten van een taak doeltreffender kunnen afhandelen dan één enkele agent. Een goed voorbeeld hiervan is de gezondheidszorg, waar agents diagnostiek, behandelplannen en patiëntbewaking kunnen beheren.

## Voordelen van meerdere agents ten opzichte van één enkele agent

Een systeem met één agent kan goed werken voor eenvoudige taken, maar bij complexere taken biedt het gebruik van meerdere agents verschillende voordelen:

- **Specialisatie**: Elke agent kan worden gespecialiseerd in een specifieke taak. Doordat één enkele agent niet gespecialiseerd is, kan die alles, maar raakt hij mogelijk in de war over wat hij moet doen bij een complexe taak. Zo kan hij bijvoorbeeld uiteindelijk een taak uitvoeren waarvoor hij niet het meest geschikt is.
- **Schaalbaarheid**: Het is eenvoudiger om systemen op te schalen door meer agents toe te voegen dan door één enkele agent te overbelasten.
- **Fouttolerantie**: Als één agent uitvalt, kunnen de andere agents blijven functioneren, waardoor de betrouwbaarheid van het systeem gewaarborgd blijft.

Neem als voorbeeld het boeken van een reis voor een gebruiker. Een systeem met één agent zou alle aspecten van het boekingsproces moeten afhandelen, van het zoeken naar vluchten tot het boeken van hotels en huurauto's. Om dit met één agent voor elkaar te krijgen, zou die agent over hulpmiddelen moeten beschikken voor al deze taken. Dat kan leiden tot een complex, monolithisch systeem dat moeilijk te onderhouden en op te schalen is. Een systeem met meerdere agents kan daarentegen verschillende agents hebben die gespecialiseerd zijn in het zoeken naar vluchten, het boeken van hotels en het boeken van huurauto's. Zo wordt het systeem modularer, eenvoudiger te onderhouden en schaalbaar.

Vergelijk dit met een reisbureau dat wordt gerund als een familiebedrijf tegenover een reisbureau dat als franchise wordt gerund. Bij het familiebedrijf zou één agent alle aspecten van het reisboekingsproces afhandelen, terwijl de franchise verschillende agents zou hebben die elk een ander aspect van het reisboekingsproces afhandelen.

## Bouwstenen voor het implementeren van het ontwerppatroon voor meerdere agents

Voordat je het ontwerppatroon voor meerdere agents kunt implementeren, moet je de bouwstenen begrijpen waaruit dit patroon bestaat.

Laten we dit concreter maken door opnieuw het voorbeeld te bekijken van het boeken van een reis voor een gebruiker. In dit geval omvatten de bouwstenen:

- **Communicatie tussen agents**: Agents die vluchten zoeken, hotels boeken en huurauto's regelen, moeten communiceren en informatie delen over de voorkeuren en beperkingen van de gebruiker. Je moet bepalen welke protocollen en methoden voor deze communicatie worden gebruikt. Concreet betekent dit dat de agent die vluchten zoekt, moet communiceren met de agent die hotels boekt, om ervoor te zorgen dat het hotel voor dezelfde datums als de vlucht wordt geboekt. Dat betekent dat de agents informatie over de reisdatums van de gebruiker moeten delen. Je moet dus bepalen *welke agents informatie delen en hoe ze die delen*.
- **Coördinatiemechanismen**: Agents moeten hun acties coördineren om ervoor te zorgen dat aan de voorkeuren en beperkingen van de gebruiker wordt voldaan. Een voorkeur van de gebruiker kan zijn dat die een hotel dicht bij de luchthaven wil, terwijl een beperking kan zijn dat huurauto's alleen op de luchthaven beschikbaar zijn. Dit betekent dat de agent die hotels boekt, moet afstemmen met de agent die huurauto's boekt, zodat aan de voorkeuren en beperkingen van de gebruiker wordt voldaan. Dit betekent dat je moet bepalen *hoe de agents hun acties coördineren*.
- **Agentarchitectuur**: Agents moeten een interne structuur hebben waarmee ze beslissingen kunnen nemen en kunnen leren van hun interacties met de gebruiker. Dit betekent dat de agent die vluchten zoekt, een interne structuur moet hebben waarmee hij kan beslissen welke vluchten hij de gebruiker aanbeveelt. Dit betekent dat je moet bepalen *hoe de agents beslissingen nemen en leren van hun interacties met de gebruiker*. Een voorbeeld van hoe een agent leert en zich verbetert, is dat de agent die vluchten zoekt een machinelearningmodel kan gebruiken om vluchten aan de gebruiker aan te bevelen op basis van diens eerdere voorkeuren.
- **Inzicht in interacties tussen meerdere agents**: Je moet inzicht hebben in de manier waarop de verschillende agents met elkaar omgaan. Dat betekent dat je hulpmiddelen en technieken nodig hebt om de activiteiten en interacties van agents bij te houden. Dit kan bijvoorbeeld met logboek- en bewakingstools, visualisatietools en prestatiestatistieken.
- **Patronen voor meerdere agents**: Er zijn verschillende patronen voor het implementeren van systemen met meerdere agents, zoals gecentraliseerde, gedecentraliseerde en hybride architecturen. Je moet bepalen welk patroon het beste bij je gebruikssituatie past.
- **Mens in de lus**: In de meeste gevallen is er een mens in de lus en moet je de agents instrueren wanneer ze om menselijke tussenkomst moeten vragen. Dit kan bijvoorbeeld gebeuren wanneer een gebruiker vraagt om een specifiek hotel of een specifieke vlucht die de agents niet hebben aanbevolen, of om bevestiging vraagt voordat een vlucht of hotel wordt geboekt.

## Inzicht in interacties tussen meerdere agents

Het is belangrijk dat je inzicht hebt in de manier waarop de verschillende agents met elkaar omgaan. Dit inzicht is essentieel om fouten op te sporen, te optimaliseren en de algehele effectiviteit van het systeem te waarborgen. Hiervoor heb je hulpmiddelen en technieken nodig om de activiteiten en interacties van agents bij te houden. Dit kan bijvoorbeeld met logboek- en bewakingstools, visualisatietools en prestatiestatistieken.

Bij het boeken van een reis voor een gebruiker kun je bijvoorbeeld een dashboard hebben dat de status van elke agent, de voorkeuren en beperkingen van de gebruiker en de interacties tussen agents weergeeft. Op dit dashboard kunnen de reisdatums van de gebruiker worden getoond, evenals de vluchten die de vluchtagent heeft aanbevolen, de hotels die de hotelagent heeft aanbevolen en de huurauto's die de autoverhuuragent heeft aanbevolen. Zo krijg je duidelijk inzicht in de interacties tussen de agents en kun je zien of aan de voorkeuren en beperkingen van de gebruiker wordt voldaan.

Laten we elk van deze aspecten wat gedetailleerder bekijken.

- **Logboek- en bewakingstools**: Je wilt voor elke actie van een agent een logboek bijhouden. Een logboekvermelding kan informatie bevatten over de agent die de actie heeft uitgevoerd, de uitgevoerde actie, het tijdstip waarop de actie is uitgevoerd en het resultaat ervan. Deze informatie kan vervolgens worden gebruikt om fouten op te sporen, te optimaliseren en meer.

- **Visualisatietools**: Visualisatietools kunnen je helpen de interacties tussen agents op een intuïtievere manier te zien. Je kunt bijvoorbeeld een grafiek gebruiken die de informatiestroom tussen agents weergeeft. Zo kun je knelpunten, inefficiënties en andere problemen in het systeem opsporen.

- **Prestatiestatistieken**: Met prestatiestatistieken kun je de effectiviteit van het systeem met meerdere agents bijhouden. Je kunt bijvoorbeeld bijhouden hoe lang het duurt om een taak te voltooien, hoeveel taken per tijdseenheid worden voltooid en hoe nauwkeurig de aanbevelingen van de agents zijn. Met deze informatie kun je verbeterpunten opsporen en het systeem optimaliseren.

## Patronen voor meerdere agents

Laten we enkele concrete patronen bekijken die we kunnen gebruiken om apps met meerdere agents te maken. Hier zijn enkele interessante patronen om te overwegen:

### Groepschat

Dit patroon is nuttig wanneer je een groepschatapplicatie wilt maken waarin meerdere agents met elkaar kunnen communiceren. Typische toepassingen van dit patroon zijn teamsamenwerking, klantenondersteuning en sociale netwerken.

In dit patroon vertegenwoordigt elke agent een gebruiker in de groepschat en worden berichten tussen agents uitgewisseld met behulp van een berichtenprotocol. De agents kunnen berichten naar de groepschat sturen, berichten uit de groepschat ontvangen en reageren op berichten van andere agents.

Dit patroon kan worden geïmplementeerd met een gecentraliseerde architectuur, waarbij alle berichten via een centrale server worden gerouteerd, of met een gedecentraliseerde architectuur, waarbij berichten rechtstreeks worden uitgewisseld.

![Groepschat](../../../translated_images/nl/multi-agent-group-chat.ec10f4cde556babd.webp)

### Overdracht

Dit patroon is nuttig wanneer je een applicatie wilt maken waarin meerdere agents taken aan elkaar kunnen overdragen.

Typische toepassingen van dit patroon zijn klantenondersteuning, taakbeheer en workflowautomatisering.

In dit patroon vertegenwoordigt elke agent een taak of stap in een workflow, en kunnen agents op basis van vooraf gedefinieerde regels taken aan andere agents overdragen.

![Overdracht](../../../translated_images/nl/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Collaboratieve filtering

Dit patroon is nuttig wanneer je een applicatie wilt maken waarin meerdere agents samenwerken om gebruikers aanbevelingen te doen.

Je wilt meerdere agents laten samenwerken omdat elke agent over andere expertise kan beschikken en op een andere manier kan bijdragen aan het aanbevelingsproces.

Neem als voorbeeld een gebruiker die een aanbeveling wil voor het beste aandeel om op de aandelenmarkt te kopen.

- **Industrie-expert**:. Eén agent kan een expert zijn in een specifieke sector.
- **Technische analyse**: Een andere agent kan een expert zijn in technische analyse.
- **Fundamentele analyse**: en weer een andere agent kan een expert zijn in fundamentele analyse. Door samen te werken kunnen deze agents de gebruiker een uitgebreider advies geven.

![Aanbeveling](../../../translated_images/nl/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: terugbetalingsproces

Stel je een scenario voor waarin een klant een terugbetaling voor een product probeert te krijgen. Bij dit proces kunnen behoorlijk wat agents betrokken zijn, maar laten we ze verdelen in agents die specifiek voor dit proces zijn bedoeld en algemene agents die ook voor andere processen kunnen worden gebruikt.

**Agents die specifiek zijn voor het terugbetalingsproces**:

Hieronder staan enkele agents die bij het terugbetalingsproces betrokken kunnen zijn:

- **Klantagent**: Deze agent vertegenwoordigt de klant en is verantwoordelijk voor het starten van het terugbetalingsproces.
- **Verkoperagent**: Deze agent vertegenwoordigt de verkoper en is verantwoordelijk voor het verwerken van de terugbetaling.
- **Betalingsagent**: Deze agent vertegenwoordigt het betalingsproces en is verantwoordelijk voor het terugbetalen van het bedrag aan de klant.
- **Afhandelingsagent**: Deze agent vertegenwoordigt het afhandelingsproces en is verantwoordelijk voor het oplossen van eventuele problemen tijdens het terugbetalingsproces.
- **Nalevingsagent**: Deze agent vertegenwoordigt het nalevingsproces en is verantwoordelijk voor het waarborgen dat het terugbetalingsproces voldoet aan de regelgeving en het beleid.

**Algemene agents**:

Deze agents kunnen door andere onderdelen van je bedrijf worden gebruikt.

- **Verzendagent**: Deze agent vertegenwoordigt het verzendproces en is verantwoordelijk voor het terugsturen van het product naar de verkoper. Deze agent kan zowel voor het terugbetalingsproces als voor de algemene verzending van een product, bijvoorbeeld na een aankoop, worden gebruikt.
- **Feedbackagent**: Deze agent vertegenwoordigt het feedbackproces en is verantwoordelijk voor het verzamelen van feedback van de klant. Feedback kan op elk moment worden gegeven, niet alleen tijdens het terugbetalingsproces.
- **Escalatieagent**: Deze agent vertegenwoordigt het escalatieproces en is verantwoordelijk voor het doorzetten van problemen naar een hoger niveau van ondersteuning. Je kunt dit type agent gebruiken voor elk proces waarbij een probleem moet worden geëscaleerd.
- **Meldingsagent**: Deze agent vertegenwoordigt het meldingsproces en is verantwoordelijk voor het versturen van meldingen naar de klant in verschillende fasen van het terugbetalingsproces.
- **Analyseagent**: Deze agent vertegenwoordigt het analyseproces en is verantwoordelijk voor het analyseren van gegevens over het terugbetalingsproces.
- **Auditagent**: Deze agent vertegenwoordigt het auditproces en is verantwoordelijk voor het controleren van het terugbetalingsproces om ervoor te zorgen dat het correct wordt uitgevoerd.
- **Rapportageagent**: Deze agent vertegenwoordigt het rapportageproces en is verantwoordelijk voor het opstellen van rapporten over het terugbetalingsproces.
- **Kennisagent**: Deze agent vertegenwoordigt het kennisproces en is verantwoordelijk voor het bijhouden van een kennisbank met informatie over het terugbetalingsproces. Deze agent kan kennis hebben over zowel terugbetalingen als andere onderdelen van je bedrijf.
- **Beveiligingsagent**: Deze agent vertegenwoordigt het beveiligingsproces en is verantwoordelijk voor het waarborgen van de beveiliging van het terugbetalingsproces.
- **Kwaliteitsagent**: Deze agent vertegenwoordigt het kwaliteitsproces en is verantwoordelijk voor het waarborgen van de kwaliteit van het terugbetalingsproces.

Hierboven staan behoorlijk wat agents vermeld, zowel agents die specifiek voor het terugbetalingsproces zijn bedoeld als algemene agents die ook in andere onderdelen van je bedrijf kunnen worden gebruikt. Hopelijk geeft dit je een idee van hoe je kunt bepalen welke agents je in je systeem met meerdere agents kunt gebruiken.

## Opdracht

Ontwerp een multi-agentsysteem voor een klantenserviceproces. Bepaal welke agents bij het proces betrokken zijn, wat hun rollen en verantwoordelijkheden zijn en hoe ze met elkaar samenwerken. Houd rekening met zowel agents die specifiek zijn voor het klantenserviceproces als algemene agents die ook voor andere onderdelen van je bedrijf kunnen worden ingezet.

> Denk hier eerst goed over na voordat je de volgende oplossing leest; misschien heb je meer agents nodig dan je denkt.

> TIP: Denk na over de verschillende fasen van het klantenserviceproces en houd ook rekening met agents die nodig zijn voor elk systeem.

## Oplossing

[Oplossing](./solution/solution.md)

## Kennistoetsen

### Vraag 1

Voor welk scenario is een multi-agentsysteem het meest geschikt?

- [ ] A1: Een supportbot beantwoordt veelgestelde vragen met behulp van één kennisbank en een kleine set tools.
- [ ] A2: Voor een restitutieworkflow zijn afzonderlijke rollen nodig voor fraude, betalingen en compliance, elk met eigen tools, en hun resultaten moeten op elkaar worden afgestemd.
- [ ] A3: Dezelfde eenvoudige classificatieaanvraag komt duizenden keren per uur binnen.

### Vraag 2

Wanneer is één agent doorgaans de betere keuze?

- [ ] A1: De taak kan worden uitgevoerd met één set instructies en tools, zonder overdracht aan specialisten.
- [ ] A2: De agent heeft toegang tot meer dan één tool.
- [ ] A3: De workflow vereist afzonderlijke rollen met verschillende machtigingen en onafhankelijke audittrails.

[Antwoorden op de quiz](./solution/solution-quiz.md)

## Samenvatting

In deze les hebben we het multi-agentontwerppatroon behandeld, waaronder de scenario's waarin multi-agents toepasbaar zijn, de voordelen van multi-agents ten opzichte van één agent, de bouwstenen voor de implementatie van het multi-agentontwerppatroon en hoe je inzicht krijgt in de manier waarop de verschillende agents met elkaar samenwerken.

### Heb je nog vragen over het multi-agentontwerppatroon?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan vragenuurtjes en antwoorden te krijgen op je vragen over AI-agents.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentatie van Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentische ontwerppatronen</a>


## Vorige les

[Ontwerp van planning](../07-planning-design/README.md)

## Volgende les

[Metacognitie in AI-agents](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->