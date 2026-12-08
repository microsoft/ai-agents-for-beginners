[![Ontwerp met meerdere agents](../../../translated_images/nl/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Ontwerppatronen met meerdere agents

Zodra je aan een project gaat werken waarbij meerdere agents betrokken zijn, moet je rekening houden met het ontwerppatroon met meerdere agents. Het is echter misschien niet meteen duidelijk wanneer je moet overstappen op meerdere agents en wat de voordelen daarvan zijn.

## Inleiding

Het [notebook met meerdere agents](./code_samples/08-python-agent-framework.ipynb) gebruikt één Foundry-implementatie voor alle agents. Voltooi de [cursusinstelling](../00-course-setup/README.md#verify-your-setup); voor dit notebook is geen Bing-verbinding nodig.

In deze les willen we antwoord geven op de volgende vragen:

- In welke scenario's kunnen meerdere agents worden ingezet?
- Wat zijn de voordelen van het gebruik van meerdere agents ten opzichte van één enkele agent die meerdere taken uitvoert?
- Wat zijn de bouwstenen voor de implementatie van het ontwerppatroon met meerdere agents?
- Hoe krijgen we inzicht in de manier waarop de meerdere agents met elkaar communiceren?

## Leerdoelen

Na deze les moet je het volgende kunnen:

- Scenario's herkennen waarin meerdere agents kunnen worden ingezet
- De voordelen herkennen van het gebruik van meerdere agents ten opzichte van één enkele agent.
- De bouwstenen begrijpen voor de implementatie van het ontwerppatroon met meerdere agents.

Wat is het grotere plaatje?

*Meerdere agents vormen een ontwerppatroon waarmee verschillende agents kunnen samenwerken om een gemeenschappelijk doel te bereiken*.

Dit patroon wordt veel gebruikt in uiteenlopende vakgebieden, waaronder robotica, autonome systemen en gedistribueerde computing.

## Scenario's waarin meerdere agents kunnen worden ingezet

In welke scenario's zijn meerdere agents dan een goede keuze? Er zijn veel scenario's waarin het inzetten van meerdere agents voordelen biedt, met name in de volgende gevallen:

- **Grote workloads**: Grote workloads kunnen worden opgesplitst in kleinere taken en aan verschillende agents worden toegewezen, zodat ze parallel kunnen worden verwerkt en sneller worden voltooid. Een voorbeeld hiervan is een grote gegevensverwerkingstaak.
- **Complexe taken**: Complexe taken kunnen, net als grote workloads, worden opgesplitst in kleinere subtaken en aan verschillende agents worden toegewezen, die elk gespecialiseerd zijn in een specifiek aspect van de taak. Een goed voorbeeld hiervan zijn autonome voertuigen, waarbij verschillende agents navigatie, obstakeldetectie en communicatie met andere voertuigen beheren.
- **Uiteenlopende expertise**: Verschillende agents kunnen uiteenlopende expertise hebben, waardoor ze verschillende aspecten van een taak effectiever kunnen afhandelen dan één enkele agent. Een goed voorbeeld hiervan is de gezondheidszorg, waar agents diagnostiek, behandelplannen en patiëntmonitoring kunnen beheren.

## Voordelen van meerdere agents ten opzichte van één enkele agent

Eén agentsysteem kan goed werken voor eenvoudige taken, maar voor complexere taken biedt het gebruik van meerdere agents verschillende voordelen:

- **Specialisatie**: Elke agent kan worden gespecialiseerd voor een specifieke taak. Door een gebrek aan specialisatie in één enkele agent heb je een agent die alles kan doen, maar die in de war kan raken over wat hij moet doen wanneer hij met een complexe taak wordt geconfronteerd. Hij kan bijvoorbeeld uiteindelijk een taak uitvoeren waarvoor hij niet het meest geschikt is.
- **Schaalbaarheid**: Het is eenvoudiger om systemen op te schalen door meer agents toe te voegen dan door één agent te overbelasten.
- **Fouttolerantie**: Als één agent uitvalt, kunnen de andere blijven functioneren, zodat de betrouwbaarheid van het systeem gewaarborgd blijft.

Neem als voorbeeld het boeken van een reis voor een gebruiker. Eén agentsysteem zou alle aspecten van het boekingsproces moeten afhandelen, van het vinden van vluchten tot het boeken van hotels en huurauto's. Om dit met één agent te doen, zou die agent hulpmiddelen nodig hebben om al deze taken af te handelen. Dit kan leiden tot een complex en monolithisch systeem dat moeilijk te onderhouden en op te schalen is. Een systeem met meerdere agents zou daarentegen verschillende agents kunnen hebben die gespecialiseerd zijn in het vinden van vluchten, het boeken van hotels en het boeken van huurauto's. Dit zou het systeem modulairder, eenvoudiger te onderhouden en schaalbaar maken.

Vergelijk dit met een reisbureau dat wordt gerund als een familiebedrijf tegenover een reisbureau dat als franchise wordt gerund. In het familiebedrijf zou één agent alle aspecten van het boekingsproces afhandelen, terwijl de franchise verschillende agents zou hebben die verschillende aspecten van het boekingsproces afhandelen.

## Bouwstenen voor de implementatie van het ontwerppatroon met meerdere agents

Voordat je het ontwerppatroon met meerdere agents kunt implementeren, moet je de bouwstenen begrijpen waaruit het patroon bestaat.

Laten we dit concreter maken door opnieuw te kijken naar het voorbeeld van het boeken van een reis voor een gebruiker. In dit geval zijn de bouwstenen onder andere:

- **Communicatie tussen agents**: Agents voor het vinden van vluchten, het boeken van hotels en het boeken van huurauto's moeten communiceren en informatie delen over de voorkeuren en beperkingen van de gebruiker. Je moet de protocollen en methoden voor deze communicatie bepalen. Concreet betekent dit dat de agent die vluchten zoekt, moet communiceren met de agent die hotels boekt, zodat het hotel voor dezelfde datums als de vlucht wordt geboekt. Dat betekent dat de agents informatie over de reisdatums van de gebruiker moeten delen, dus moet je bepalen *welke agents informatie delen en hoe ze die informatie delen*.
- **Coördinatiemechanismen**: Agents moeten hun acties coördineren om ervoor te zorgen dat aan de voorkeuren en beperkingen van de gebruiker wordt voldaan. Een voorkeur van de gebruiker kan zijn dat die een hotel dicht bij de luchthaven wil, terwijl een beperking kan zijn dat huurauto's alleen op de luchthaven beschikbaar zijn. Dit betekent dat de agent die hotels boekt, moet coördineren met de agent die huurauto's boekt, zodat aan de voorkeuren en beperkingen van de gebruiker wordt voldaan. Dit betekent dat je moet bepalen *hoe de agents hun acties coördineren*.
- **Agentarchitectuur**: Agents moeten een interne structuur hebben waarmee ze beslissingen kunnen nemen en kunnen leren van hun interacties met de gebruiker. Dit betekent dat de agent die vluchten zoekt, een interne structuur moet hebben om te beslissen welke vluchten hij de gebruiker aanbeveelt. Dit betekent dat je moet bepalen *hoe de agents beslissingen nemen en leren van hun interacties met de gebruiker*. Een voorbeeld van hoe een agent leert en zichzelf verbetert, is dat de agent die vluchten zoekt een machinelearningmodel kan gebruiken om de gebruiker vluchten aan te bevelen op basis van diens voorkeuren in het verleden.
- **Inzicht in interacties tussen meerdere agents**: Je moet inzicht hebben in de manier waarop de meerdere agents met elkaar communiceren. Dit betekent dat je hulpmiddelen en technieken nodig hebt om agentactiviteiten en interacties bij te houden. Dit kan in de vorm van logboek- en monitoringhulpmiddelen, visualisatiehulpmiddelen en prestatiestatistieken.
- **Patronen met meerdere agents**: Er zijn verschillende patronen voor het implementeren van systemen met meerdere agents, zoals gecentraliseerde, gedecentraliseerde en hybride architecturen. Je moet bepalen welk patroon het beste bij jouw gebruikssituatie past.
- **Mens in de lus**: In de meeste gevallen is er een mens in de lus en moet je de agents instrueren wanneer ze om menselijke tussenkomst moeten vragen. Dit kan bijvoorbeeld het geval zijn wanneer een gebruiker om een specifiek hotel of een specifieke vlucht vraagt die de agents niet hebben aanbevolen, of om bevestiging vraagt voordat een vlucht of hotel wordt geboekt.

## Inzicht in interacties tussen meerdere agents

Het is belangrijk dat je inzicht hebt in de manier waarop de meerdere agents met elkaar communiceren. Dit inzicht is essentieel voor het opsporen en oplossen van fouten, het optimaliseren en het waarborgen van de effectiviteit van het systeem als geheel. Hiervoor heb je hulpmiddelen en technieken nodig om agentactiviteiten en interacties bij te houden. Dit kan in de vorm van logboek- en monitoringhulpmiddelen, visualisatiehulpmiddelen en prestatiestatistieken.

In het voorbeeld van het boeken van een reis voor een gebruiker kun je bijvoorbeeld een dashboard hebben met de status van elke agent, de voorkeuren en beperkingen van de gebruiker en de interacties tussen agents. Dit dashboard kan de reisdatums van de gebruiker tonen, de vluchten die door de vluchtagent zijn aanbevolen, de hotels die door de hotelagent zijn aanbevolen en de huurauto's die door de autoverhuuragent zijn aanbevolen. Zo krijg je een duidelijk beeld van de manier waarop de agents met elkaar communiceren en of aan de voorkeuren en beperkingen van de gebruiker wordt voldaan.

Laten we elk van deze aspecten nader bekijken.

- **Logboek- en monitoringhulpmiddelen**: Je wilt voor elke actie van een agent een logboek bijhouden. Een logboekvermelding kan informatie bevatten over de agent die de actie heeft uitgevoerd, de uitgevoerde actie, het tijdstip waarop de actie is uitgevoerd en het resultaat van de actie. Deze informatie kan vervolgens worden gebruikt voor het opsporen en oplossen van fouten, optimalisatie en meer.

- **Visualisatiehulpmiddelen**: Met visualisatiehulpmiddelen kun je de interacties tussen agents op een intuïtievere manier bekijken. Je kunt bijvoorbeeld een grafiek gebruiken die de informatiestroom tussen agents weergeeft. Hiermee kun je knelpunten, inefficiënties en andere problemen in het systeem opsporen.

- **Prestatiestatistieken**: Met prestatiestatistieken kun je de effectiviteit van het systeem met meerdere agents bijhouden. Je kunt bijvoorbeeld de tijd bijhouden die nodig is om een taak te voltooien, het aantal taken dat per tijdseenheid wordt voltooid en de nauwkeurigheid van de aanbevelingen van de agents. Deze informatie kan je helpen verbeterpunten te vinden en het systeem te optimaliseren.

## Patronen met meerdere agents

Laten we enkele concrete patronen bekijken die we kunnen gebruiken om apps met meerdere agents te maken. Hier zijn enkele interessante patronen die het overwegen waard zijn:

### Groepschat

Dit patroon is handig wanneer je een groepschatapplicatie wilt maken waarin meerdere agents met elkaar kunnen communiceren. Typische gebruikssituaties voor dit patroon zijn teamwerk, klantenondersteuning en sociale netwerken.

In dit patroon vertegenwoordigt elke agent een gebruiker in de groepschat en worden berichten tussen agents uitgewisseld met behulp van een berichtenprotocol. De agents kunnen berichten naar de groepschat sturen, berichten uit de groepschat ontvangen en reageren op berichten van andere agents.

Dit patroon kan worden geïmplementeerd met een gecentraliseerde architectuur, waarbij alle berichten via een centrale server worden geleid, of met een gedecentraliseerde architectuur, waarbij berichten rechtstreeks worden uitgewisseld.

![Groepschat](../../../translated_images/nl/multi-agent-group-chat.ec10f4cde556babd.webp)

### Overdracht

Dit patroon is handig wanneer je een applicatie wilt maken waarin meerdere agents taken aan elkaar kunnen overdragen.

Typische gebruikssituaties voor dit patroon zijn klantenondersteuning, taakbeheer en workflowautomatisering.

In dit patroon vertegenwoordigt elke agent een taak of een stap in een workflow en kunnen agents op basis van vooraf gedefinieerde regels taken aan andere agents overdragen.

![Overdracht](../../../translated_images/nl/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Collaborative filtering

Dit patroon is handig wanneer je een applicatie wilt maken waarin meerdere agents kunnen samenwerken om aanbevelingen aan gebruikers te doen.

De reden om meerdere agents te laten samenwerken is dat elke agent over andere expertise kan beschikken en op verschillende manieren kan bijdragen aan het aanbevelingsproces.

Neem als voorbeeld een gebruiker die een aanbeveling wil voor het beste aandeel om op de aandelenmarkt te kopen.

- **Industrie-expert**:. Eén agent kan een expert zijn in een specifieke bedrijfstak.
- **Technische analyse**: Een andere agent kan een expert zijn in technische analyse.
- **Fundamentele analyse**: en nog een andere agent kan een expert zijn in fundamentele analyse. Door samen te werken, kunnen deze agents de gebruiker een uitgebreidere aanbeveling geven.

![Aanbeveling](../../../translated_images/nl/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: Terugbetalingsproces

Denk aan een scenario waarin een klant een terugbetaling voor een product probeert te krijgen. Bij dit proces kunnen heel wat agents betrokken zijn, maar laten we het verdelen over agents die specifiek voor dit proces bedoeld zijn en algemene agents die ook in andere processen kunnen worden gebruikt.

**Agents die specifiek zijn voor het terugbetalingsproces**:

Hieronder volgen enkele agents die bij het terugbetalingsproces betrokken kunnen zijn:

- **Klantagent**: Deze agent vertegenwoordigt de klant en is verantwoordelijk voor het starten van het terugbetalingsproces.
- **Verkopersagent**: Deze agent vertegenwoordigt de verkoper en is verantwoordelijk voor het verwerken van de terugbetaling.
- **Betalingsagent**: Deze agent vertegenwoordigt het betalingsproces en is verantwoordelijk voor het terugbetalen van de betaling van de klant.
- **Oplossingsagent**: Deze agent vertegenwoordigt het oplossingsproces en is verantwoordelijk voor het oplossen van problemen die zich tijdens het terugbetalingsproces voordoen.
- **Nalevingsagent**: Deze agent vertegenwoordigt het nalevingsproces en is verantwoordelijk voor het waarborgen dat het terugbetalingsproces voldoet aan regelgeving en beleid.

**Algemene agents**:

Deze agents kunnen door andere onderdelen van je bedrijf worden gebruikt.

- **Verzendagent**: Deze agent vertegenwoordigt het verzendproces en is verantwoordelijk voor het terugsturen van het product naar de verkoper. Deze agent kan zowel voor het terugbetalingsproces als voor de algemene verzending van een product na bijvoorbeeld een aankoop worden gebruikt.
- **Feedbackagent**: Deze agent vertegenwoordigt het feedbackproces en is verantwoordelijk voor het verzamelen van feedback van de klant. Feedback kan op elk moment worden verzameld, niet alleen tijdens het terugbetalingsproces.
- **Escalatieagent**: Deze agent vertegenwoordigt het escalatieproces en is verantwoordelijk voor het opschalen van problemen naar een hoger ondersteuningsniveau. Je kunt dit type agent gebruiken voor elk proces waarbij je een probleem moet escaleren.
- **Meldingsagent**: Deze agent vertegenwoordigt het meldingsproces en is verantwoordelijk voor het sturen van meldingen naar de klant in verschillende fasen van het terugbetalingsproces.
- **Analyseagent**: Deze agent vertegenwoordigt het analyseproces en is verantwoordelijk voor het analyseren van gegevens over het terugbetalingsproces.
- **Auditagent**: Deze agent vertegenwoordigt het auditproces en is verantwoordelijk voor het controleren van het terugbetalingsproces om ervoor te zorgen dat dit correct wordt uitgevoerd.
- **Rapportageagent**: Deze agent vertegenwoordigt het rapportageproces en is verantwoordelijk voor het genereren van rapporten over het terugbetalingsproces.
- **Kennisagent**: Deze agent vertegenwoordigt het kennisproces en is verantwoordelijk voor het onderhouden van een kennisbank met informatie over het terugbetalingsproces. Deze agent kan zowel kennis hebben van terugbetalingen als van andere onderdelen van je bedrijf.
- **Beveiligingsagent**: Deze agent vertegenwoordigt het beveiligingsproces en is verantwoordelijk voor het waarborgen van de beveiliging van het terugbetalingsproces.
- **Kwaliteitsagent**: Deze agent vertegenwoordigt het kwaliteitsproces en is verantwoordelijk voor het waarborgen van de kwaliteit van het terugbetalingsproces.

Er zijn eerder behoorlijk wat agents genoemd, zowel voor het specifieke terugbetalingsproces als voor de algemene agents die in andere onderdelen van je bedrijf kunnen worden gebruikt. Hopelijk geeft dit je een idee van hoe je kunt bepalen welke agents je in je systeem met meerdere agents kunt gebruiken.

## Opdracht

Ontwerp een multi-agentsysteem voor een klantenserviceproces. Identificeer de agents die bij het proces betrokken zijn, hun rollen en verantwoordelijkheden, en hoe ze met elkaar samenwerken. Denk zowel aan agents die specifiek zijn voor het klantenserviceproces als aan algemene agents die in andere onderdelen van je bedrijf kunnen worden gebruikt.

> Denk goed na voordat je de volgende oplossing leest; misschien heb je meer agents nodig dan je denkt.

> TIP: Denk na over de verschillende fasen van het klantenserviceproces en houd ook rekening met agents die voor elk systeem nodig zijn.

## Oplossing

[Oplossing](./solution/solution.md)

## Kenniscontroles

### Vraag 1

Welk scenario is het meest geschikt voor een multi-agentsysteem?

- [ ] A1: Een supportbot beantwoordt veelgestelde vragen met behulp van één kennisbank en een kleine set tools.
- [ ] A2: Voor een restitutieworkflow zijn afzonderlijke rollen nodig voor fraude, betalingen en compliance, elk met eigen tools, en hun resultaten moeten op elkaar worden afgestemd.
- [ ] A3: Dezelfde eenvoudige classificatieaanvraag komt duizenden keren per uur binnen.

### Vraag 2

Wanneer is één agent meestal de betere keuze?

- [ ] A1: De taak kan worden uitgevoerd met één set instructies en tools, zonder overdrachten aan specialisten.
- [ ] A2: De agent heeft toegang tot meer dan één tool.
- [ ] A3: De workflow vereist afzonderlijke rollen met verschillende machtigingen en onafhankelijke audittrails.

[Quizoplossing](./solution/solution-quiz.md)

## Samenvatting

In deze les hebben we gekeken naar het ontwerp patroon met meerdere agents, waaronder de scenario's waarin meerdere agents geschikt zijn, de voordelen van het gebruik van meerdere agents ten opzichte van één agent, de bouwstenen voor de implementatie van het ontwerp patroon met meerdere agents en hoe je inzicht krijgt in de manier waarop de verschillende agents met elkaar samenwerken.

### Nog vragen over het ontwerppatroon met meerdere agents?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agents.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentatie van Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Ontwerppatronen voor agents</a>


## Vorige les

[Ontwerpplanning](../07-planning-design/README.md)

## Volgende les

[Metacognitie bij AI-agents](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->