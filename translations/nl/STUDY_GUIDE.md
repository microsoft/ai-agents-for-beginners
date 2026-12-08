# AI-agents voor beginners - Studiegids

Gebruik deze gids als praktische metgezel terwijl je de cursus doorloopt. Hij is
niet bedoeld als vervanging van de lessen. Hij helpt je bepalen waar je begint, waar je
in elke les op moet letten en hoe je de ideeën samenbrengt in een kleine werkende agent-
demo.

Als dit je eerste keer hier is, begin dan eenvoudig:

1. Lees de [Cursus instellen](./00-course-setup/README.md).
2. Volg de lessen 01-06 op volgorde.
3. Houd tijdens het leren één klein demo-idee in gedachten.
4. Vraag jezelf na elke les af: "Wat kan mijn agent nu wat hij eerder niet kon
   doen?"

## Een eenvoudige demo om in gedachten te houden

Een goede manier om agents te leren kennen, is één demo-idee door de hele cursus te volgen.

Voorbeeld van een demo: **een cursusassistent-agent**.

De gebruiker vraagt:

> "Ik wil leren hoe agents tools gebruiken. Zoek de juiste lessen, vat samen wat
> ik het beste eerst kan lezen en geef me een korte oefenopdracht."

Een gewone chatbot kan antwoorden op basis van wat hij al weet. Een agent kan meer:

1. **Cursusbestanden lezen of doorzoeken** om de juiste lessen te vinden.
2. **Tools gebruiken** om leslinks, voorbeelden of aanvullend materiaal op te halen.
3. **Plannen** en een kort leertraject opstellen in plaats van één lang antwoord te geven.
4. **Context gebruiken** uit het huidige gesprek om gefocust te blijven op het
   doel van de cursist.
5. **Nuttige voorkeuren onthouden** als de applicatie geheugen ondersteunt.
6. **Traces, bronvermeldingen of logboeken tonen** zodat de gebruiker begrijpt wat er is gebeurd.
7. **Beveiligingsmaatregelen toepassen** voordat risicovolle handelingen worden uitgevoerd of gevoelige gegevens worden gebruikt.

Kom tijdens het bestuderen van elke les terug naar deze demo en vraag jezelf af: welke nieuwe mogelijkheden
zou deze les toevoegen?

## Waar je naartoe werkt

Aan het einde van de cursus moet je agent-systemen kunnen uitleggen en bouwen
die deze onderdelen combineren:

| Onderdeel | Betekenis in gewone taal | In de demo |
|------|------------------------|-------------|
| Model | De redeneermotor die het verzoek van de gebruiker interpreteert | Begrijpt dat de cursist lessen over toolgebruik wil |
| Tools | Functies, API's, bestanden, browsers of services die de agent kan gebruiken | Doorzoekt de repo of haalt lesinhoud op |
| Kennis | Documenten of gegevens die worden gebruikt om het antwoord te onderbouwen | README-bestanden van de cursus en lesmateriaal |
| Context | Informatie die wordt opgenomen in de volgende modelaanroep | Het doel van de gebruiker en de resultaten van de tools |
| Geheugen | Informatie die wordt opgeslagen voor later gebruik | De cursist geeft de voorkeur aan praktische Python-voorbeelden |
| Planning | Een groter doel opdelen in kleinere stappen | Lessen vinden, ze samenvatten en oefening voorstellen |
| Orchestratie | Werk verdelen over tools, stappen of agents | Een planner roept een zoektool aan en daarna een samenvatter |
| Vertrouwen | Veiligheid, beveiliging, evaluatie en waarneembaarheid | Registreert toolaanroepen en vraagt toestemming voor handelingen met grote impact |

## Modellen, providers en aanmelden

De meeste Python-voorbeelden in de cloud gebruiken het **Microsoft Agent Framework (MAF)** met
`FoundryChatClient` en een modelimplementatie in een **Microsoft Foundry**-project.
De agentcode en tools worden uitgevoerd in je applicatie of notebookkernel; het aanroepen van
`as_agent()` maakt geen opgeslagen Foundry-agent aan. Enkele lessen roepen Azure
OpenAI rechtstreeks aan via de Responses API, terwijl les 17 lokaal wordt uitgevoerd met
Foundry Local. Volg de vereisten van elke les en [Cursus instellen](./00-course-setup/README.md).

Meld je voor Foundry aan met `az login` in dezelfde omgeving als je Jupyter-
kernel. Een persoonlijk Microsoft-account met een Azure-abonnement wordt ondersteund;
je hebt geen werk- of schoolaccount of nieuwe tenant nodig. Het Foundry-project
moet zich in de geselecteerde tenant en het geselecteerde abonnement bevinden, en de aangemelde gebruiker heeft
de rol **Foundry User** (voorheen **Azure AI User**) of gelijkwaardige machtigingen voor het gegevensvlak
op het project nodig. In Cursus instellen worden de selectie van een tenant, optionele
`AZURE_TENANT_ID`, roltoewijzing en verificatie van de installatie uitgelegd.

De cursus legt de kern-SDK-afhankelijkheden vast in [`requirements.txt`](../../requirements.txt).
Sommige lessen hebben afzonderlijke vereisten. De workflow van les 11
laat bijvoorbeeld samenwerking binnen hetzelfde proces zien en vereist de A2A SDK niet; installeer
de afzonderlijk vastgelegde [optionele A2A-vereisten](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
alleen wanneer je verbinding maakt met een externe A2A-agent.

Kies een provider op basis van de les en je omgeving:

- **Microsoft Foundry** — het primaire cloudpad voor notebooks van het agent-framework.
- **Azure OpenAI** — wordt rechtstreeks gebruikt door specifieke voorbeelden; de instellingen voor het eindpunt en de implementatie
  staan los van de instellingen van het Foundry-project.
- **Foundry Local** — voert modellen op het apparaat uit via een OpenAI-compatibele API,
  zonder cloudproject. Zie [Cursus instellen](./00-course-setup/README.md).
- **MiniMax** — een optionele OpenAI-compatibele provider voor geselecteerde voorbeelden.

De cursusvoorbeelden gebruiken GitHub Models niet meer; deze is in juli 2026 beëindigd en
ondersteunt de Responses API niet. In historische releaseopmerkingen kan de migratie
nog worden genoemd.

Om **Foundry-promptagents**, **gehoste agents** en de optionele runtime van de
**Microsoft Copilot-harness** te vergelijken, begin je met het [overzicht van agenttypen
in les 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
De harness is een runtimekeuze voor een promptagent, geen afzonderlijk agenttype;
het is nog een preview en wordt niet aanbevolen voor productieworkloads.

## Kies je leertraject

Je kunt de volledige cursus op volgorde volgen, of meteen naar een traject gaan op basis van wat je wilt
bouwen.

| Als je doel is om... | Begin met | Bestudeer daarna |
|-----------------------|------------|------------|
| Te begrijpen wat agents zijn | 01, 02, 03 | 04, 05, 06 |
| Een agent te bouwen die tools gebruikt | 04 | 05, 07, 14 |
| Een RAG-agent te bouwen | 05 | 04, 06, 12 |
| Workflows met meerdere stappen te ontwerpen | 07 | 08, 09, 14 |
| Systemen met meerdere agents te begrijpen | 08 | 07, 09, 11 |
| Agents voor te bereiden op productie | 06, 10 | 12, 13, 16, 18 |
| Agents op Foundry te implementeren en op te schalen | 10, 16 | 06, 13, 18 |
| Lokaal/offline-first-agents te bouwen | 17 | 04, 05, 11 |
| Protocollen en browserautomatisering te verkennen | 11, 15 | 10, 18 |

Tip: als je nog niet bekend bent met agents, sla lessen 01-06 dan niet over. Ze geven je de
woordenschat die je voor de rest van de cursus nodig hebt.

## Gids per les

| Les | Wat je leert | Probeer dit na de les |
|--------|----------------|---------------------------|
| [01 - Inleiding tot AI-agents](./01-intro-to-ai-agents/README.md) | Wat een agent anders maakt dan een eenvoudige chatbot. | Leg je demo-idee uit als agent, niet alleen als chatapp. |
| [02 - Agentframeworks](./02-explore-agentic-frameworks/README.md) | Hoe frameworks helpen met modellen, tools, status en workflows, en wat de verschillen zijn tussen Microsoft-agenttypen. | Kies of je demo een agent binnen hetzelfde proces, een opgeslagen promptagent, de preview-harnessruntime of een gehoste agent nodig heeft. |
| [03 - Agentische ontwerppatronen](./03-agentic-design-patterns/README.md) | Veelgebruikte patronen voor het ontwerpen van agentgedrag. | Schets het gebruikerstraject voordat je code schrijft. |
| [04 - Toolgebruik](./04-tool-use/README.md) | Hoe agents tools aanroepen om gegevens op te halen of acties uit te voeren. | Bepaal welke tool je demo-agent nodig heeft. |
| [05 - Agentische RAG](./05-agentic-rag/README.md) | Hoe retrieval agentantwoorden onderbouwt met documenten of gegevens. | Bepaal welke kennisbron je demo moet doorzoeken. |
| [06 - Betrouwbare agents](./06-building-trustworthy-agents/README.md) | Hoe je beveiligingsmaatregelen, toezicht en veiliger gedrag toevoegt. | Voeg een regel toe die bepaalt wanneer de agent het eerst aan de gebruiker moet vragen. |
| [07 - Ontwerp van planning](./07-planning-design/README.md) | Hoe agents grotere doelen opsplitsen in kleinere stappen. | Schrijf een plan van drie stappen voor je demoverzoek. |
| [08 - Ontwerp van systemen met meerdere agents](./08-multi-agent/README.md) | Hoe sequentiële afhankelijkheden en gelijktijdige fan-out-/fan-in-workflows gespecialiseerde agents coördineren. | Bepaal of agents onafhankelijk kunnen werken of dat de ene de uitvoer van de andere moet ontvangen. |
| [09 - Metacognitie](./09-metacognition/README.md) | Hoe agents hun eigen uitvoer kunnen beoordelen en verbeteren. | Voeg een laatste zelfcontrole toe voordat de agent antwoordt. |
| [10 - AI-agents in productie](./10-ai-agents-production/README.md) | Wat er verandert wanneer een agent van demo naar productie gaat. | Noteer wat je zou monitoren: kwaliteit, kosten, latentie en fouten. |
| [11 - Agentprotocollen](./11-agentic-protocols/README.md) | Hoe MCP, A2A en NLWeb agents verbinden met tools, gegevens en andere agents. De MCP-voorbeelden gebruiken de huidige Python SDK 2.x; de workflow van het notebook draait binnen hetzelfde proces en externe A2A-afhankelijkheden zijn optioneel. | Bepaal waar een standaardprotocol de integratie kan vereenvoudigen en maak onderscheid tussen lokale samenwerking en externe A2A-communicatie. |
| [12 - Contextengineering](./12-context-engineering/README.md) | Hoe je context selecteert, inkort, isoleert en beheert. | Bepaal wat in de prompt hoort en wat erbuiten moet blijven. |
| [13 - Agentgeheugen](./13-agent-memory/README.md) | Hoe agents nuttige informatie kunnen opslaan tussen interacties. | Kies één veilige voorkeur die je demo kan onthouden. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Frameworkspecifieke bouwstenen voor agents en workflows, plus het hosten van LangChain-/LangGraph-agents op Microsoft Foundry. | Koppel de stappen van je demo aan frameworkconcepten. |
| [15 - Agents voor computergebruik](./15-browser-use/README.md) | Hoe agents kunnen werken met browser- of UI-interfaces, inclusief voorbeelden uit de praktijk zoals Microsoft Project Opal. | Kies één browserv taak waarvoor nog steeds bevestiging van de gebruiker vereist moet zijn. |
| [16 - Schaalbare agents implementeren](./16-deploying-scalable-agents/README.md) | Hoe je een agent van prototype naar een schaalbare, waarneembare productie-implementatie op Microsoft Foundry brengt (gehoste agents, modelroutering, caching, evaluatiepoorten en rooktests). | Noteer wat je demo nog nodig heeft voor productie: hosting, routering, kosten en evaluatie. |
| [17 - Lokale AI-agents maken](./17-creating-local-ai-agents/README.md) | Hoe je local-first-agents bouwt die volledig op je eigen computer draaien met Foundry Local en Qwen (lokale tools, lokale RAG, lokale MCP). | Bepaal welke onderdelen van je demo privé moeten blijven en lokaal moeten draaien. |
| [18 - AI-agents beveiligen](./18-securing-ai-agents/README.md) | Hoe je agentacties beter controleerbaar en manipulatiebestendig maakt. | Bepaal welke acties in je demo moeten worden gelogd of van een ontvangstbewijs moeten worden voorzien. |

## Geïmplementeerde agents valideren met rooktests

Wanneer je een agent implementeert (les 16), is een **rooktest** de goedkoopste eerste
controle om na te gaan of de implementatie daadwerkelijk antwoord geeft. Deze repo bevat kant-en-klare
catalogi onder [tests/](./tests/README.md) voor de implementeerbare agents in lessen
01, 04, 05 en 16, gekoppeld aan de GitHub-
-actie [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test).
Voer ze uit via het tabblad **Acties** nadat je de agent van de les hebt geïmplementeerd.
Rooktests zijn een eerste controle — met offline en online evaluatie (lessen 10 en 16)
kom je erachter *hoe goed* de agent is.

## Belangrijke ideeën in begrijpelijke taal

### Tools

Een tool is iets wat de agent kan aanroepen om werk buiten het model uit te voeren. Een goede tool
heeft een duidelijke naam, een beperkte taak, getypeerde invoer, voorspelbare uitvoer en een veilige manier
om fouten af te handelen.

Voor de demo van de cursusassistent kan een tool bijvoorbeeld zijn:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG en kennis

RAG helpt de agent antwoorden te geven op basis van bronmateriaal in plaats van te gokken. In deze
cursus kan dat bronmateriaal bestaan uit README's van lessen, codevoorbeelden of externe
bronnen waarnaar de lessen verwijzen.

Gebruik RAG wanneer het antwoord moet zijn onderbouwd met documenten, gegevens of actuele
projectbestanden.

### Planning

Planning is nuttig wanneer een verzoek uit meerdere stappen bestaat. Houd plannen kort en
zichtbaar genoeg zodat een ontwikkelaar of gebruiker ze kan controleren.

Voor de demo kan een plan bijvoorbeeld zijn:

1. Zoek lessen die verband houden met toolgebruik.
2. Vat de meest relevante lessen samen.
3. Beveel één oefenopdracht aan.

### Context

Context is wat het model op dit moment ziet. Te weinig context kan ervoor zorgen dat de agent
belangrijke details mist. Te veel context kan de agent trager en duurder maken
of gemakkelijker in verwarring brengen.

Goede contextengineering houdt in dat je de juiste informatie kiest voor de volgende model-
aanroep.

### Geheugen

Geheugen is informatie die wordt opgeslagen voor later. Sla niet alles op. Sla informatie
alleen op wanneer die nuttig en veilig is en gemakkelijk kan worden bijgewerkt of verwijderd.

Het kan bijvoorbeeld nuttig zijn om te onthouden: "de cursist geeft de voorkeur aan Python-voorbeelden".
Gevoelige persoonsgegevens onthouden is dat meestal niet.

### Evaluatie en observeerbaarheid

Evaluatie vraagt: heeft de agent het juiste gedaan?

Observeerbaarheid vraagt: kunnen we zien hoe het is gebeurd?

Houd voor productie-agents bij welke modelaanroepen en toolaanroepen er zijn gedaan, welke context is opgehaald,
hoe lang dit duurde, wat het kostte, welke fouten optraden en welke feedback gebruikers gaven.

### Vertrouwen en beveiliging

Betrouwbare agents hebben meer nodig dan een behulpzame prompt. Gebruik tools met zo min mogelijk bevoegdheden,
menselijke goedkeuring voor acties met grote impact, anonimisering van gegevens waar nodig en logs of
ontvangstbewijzen voor acties die moeten worden gecontroleerd.

## Een reviewroutine van 15 minuten

Gebruik deze routine na elke les:

1. **Vat de les samen in één zin.**
2. **Benoem de nieuwe mogelijkheid van de agent.** Bijvoorbeeld: tools gebruiken, informatie ophalen,
   plannen, geheugen, observeerbaarheid of beveiliging.
3. **Voeg deze toe aan de demo van de cursusassistent.** Wat verandert er nu in de demo?
4. **Zoek het risico.** Wat kan er misgaan als deze mogelijkheid verkeerd wordt gebruikt?
5. **Schrijf één testvraag.** Hoe zou je controleren of de agent zich goed gedraagt?

## Snelle zelfcontrole

Probeer deze vragen te beantwoorden voordat je verdergaat:

1. Wat kan een agent zelf doen wat een gewone chatbot niet kan?
2. Welke tool heeft je agent als eerste nodig en waarom?
3. Welke kennisbron moet het antwoord van de agent onderbouwen?
4. Welke context moet in de volgende modelaanroep worden opgenomen?
5. Wat moet de agent onthouden en wat moet deze niet opslaan?
6. Wanneer moet de agent om menselijke goedkeuring vragen?
7. Welke logs, traces of ontvangstbewijzen zouden je later helpen de agent te debuggen of te controleren?

## Voorgestelde capstone-oefening

Bouw aan het einde van de cursus een kleine agent die een cursist helpt bij het verkennen van deze
repository.

Minimale versie:

- Accepteer een onderwerp van de gebruiker.
- Zoek de meest relevante lessen.
- Vat samen wat de gebruiker het eerst moet lezen.
- Stel één praktische oefentaak voor.
- Toon welke lesbestanden of links zijn gebruikt.

Uitgebreide versie:

- Onthoud de voorkeurstaal van de cursist om in te programmeren.
- Maak een eenvoudig plan voordat je antwoord geeft.
- Voeg vóór het uiteindelijke antwoord een zelfcontrole toe.
- Registreer toolaanroepen en opgehaalde bronnen.
- Vraag om bevestiging voordat je browsertaken of UI-automatisering uitvoert.

Dit biedt je een kleine maar realistische manier om tools, RAG, planning,
context, geheugen, observeerbaarheid en vertrouwen in één project te oefenen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->