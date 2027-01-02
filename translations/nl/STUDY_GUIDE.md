# AI-agents voor beginners - Studiegids

Gebruik deze gids als praktische aanvulling terwijl je de cursus doorloopt. Hij is
niet bedoeld als vervanging van de lessen. Hij helpt je bepalen waar je begint, waar je
in elke les op let en hoe je de ideeën samenbrengt in een kleine werkende agent-
demo.

Als dit je eerste bezoek is, begin dan eenvoudig:

1. Lees de [Cursusinstellingen](./00-course-setup/README.md).
2. Volg de lessen 01-06 op volgorde.
3. Houd tijdens het leren één klein dem idee in gedachten.
4. Vraag jezelf na elke les af: "Wat kan mijn agent nu doen wat hij eerder niet kon
   doen?"

## Een eenvoudige demo om in gedachten te houden

Een goede manier om agents te leren kennen, is één demo-idee door de hele cursus te volgen.

Voorbeeld van een demo: **een cursusassistent-agent**.

De gebruiker vraagt:

> "Ik wil leren hoe agents tools gebruiken. Zoek de juiste lessen, vat samen wat
> ik het beste eerst kan lezen en geef me een korte oefenopdracht."

Een gewone chatbot kan antwoorden op basis van wat hij al weet. Een agent kan meer:

1. **Cursusbestanden lezen of doorzoeken** om de juiste lessen te vinden.
2. **Tools gebruiken** om leslinks, voorbeelden of ondersteunend materiaal op te halen.
3. **Een leerpad plannen** in plaats van één lang antwoord te geven.
4. **Context gebruiken** uit het huidige gesprek om gericht te blijven op het
   doel van de lerende.
5. **Handige voorkeuren onthouden** als de toepassing geheugen ondersteunt.
6. **Traces, bronvermeldingen of logboeken tonen** zodat de gebruiker begrijpt wat er is gebeurd.
7. **Beveiligingsmaatregelen toepassen** voordat risicovolle acties worden uitgevoerd of gevoelige gegevens worden gebruikt.

Kom tijdens het bestuderen van elke les terug op deze demo en vraag jezelf af: welke nieuwe mogelijkheid
zou deze les toevoegen?

## Waar je naartoe werkt

Aan het einde van de cursus moet je agentsystemen kunnen uitleggen en bouwen
waarin deze onderdelen worden gecombineerd:

| Onderdeel | Betekenis in gewone taal | In de demo |
|------|------------------------|-------------|
| Model | De redeneermotor die het verzoek van de gebruiker interpreteert | Begrijpt dat de lerende lessen over toolgebruik zoekt |
| Tools | Functies, API's, bestanden, browsers of services die de agent kan gebruiken | Doorzoekt de repository of haalt lesinhoud op |
| Kennis | Documenten of gegevens die het antwoord onderbouwen | README-bestanden van de cursus en lesmateriaal |
| Context | Informatie die in de volgende modelaanroep wordt opgenomen | Het doel van de gebruiker en de resultaten van de tools |
| Geheugen | Informatie die wordt opgeslagen voor later gebruik | De lerende geeft de voorkeur aan praktische Python-voorbeelden |
| Planning | Een groter doel opdelen in kleinere stappen | Lessen vinden, ze samenvatten en oefeningen voorstellen |
| Orkestratie | Werk verdelen over tools, stappen of agents | Een planner roept een zoektool aan en daarna een samenvatter |
| Vertrouwen | Veiligheid, beveiliging, evaluatie en waarneembaarheid | Registreert toolaanroepen en vraagt toestemming vóór acties met grote impact |

## Modellen, providers en aanmelden

De meeste cloudvoorbeelden in Python gebruiken de **Microsoft Agent Framework (MAF)** met
`FoundryChatClient` en een modelimplementatie in een **Microsoft Foundry** project.
De agentcode en tools draaien in je toepassing of notebookkernel; een aanroep van
`as_agent()` maakt geen opgeslagen Foundry-agent aan. Een paar lessen roepen Azure
OpenAI rechtstreeks aan via de Responses API, terwijl les 17 lokaal draait met
Foundry Local. Volg de vereisten en de [Cursusinstellingen](./00-course-setup/README.md).

Meld je voor Foundry aan met `az login` in dezelfde omgeving als je Jupyter-
kernel. Een persoonlijk Microsoft-account met een Azure-abonnement wordt ondersteund;
je hebt geen werk- of schoolaccount en geen nieuwe tenant nodig. Het Foundry-project
moet zich in de geselecteerde tenant en het geselecteerde abonnement bevinden, en de aangemelde gebruiker heeft de
rol **Foundry User** nodig (voorheen **Azure AI User**) of gelijkwaardige machtigingen voor het gegevensvlak
voor het project. In Cursusinstellingen wordt uitgelegd hoe je de tenant selecteert, optionele
`AZURE_TENANT_ID`roltoewijzing instelt en de configuratie controleert.

De cursus legt de versies van de belangrijkste SDK-afhankelijkheden vast in [`requirements.txt`](../../requirements.txt).
Sommige lessen hebben afzonderlijke vereisten. De workflow van les 11
demonstreert bijvoorbeeld samenwerking binnen één proces en vereist de A2A-SDK niet; installeer
de afzonderlijk vastgelegde [optionele A2A-vereisten](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
alleen wanneer je verbinding maakt met een externe A2A-agent.

Kies een provider op basis van de les en je omgeving:

- **Microsoft Foundry** — het belangrijkste cloudpad voor notebooks met agentframeworks.
- **Azure OpenAI** — wordt rechtstreeks gebruikt door specifieke voorbeelden; de endpoint- en implementatie-
  instellingen staan los van de instellingen van het Foundry-project.
- **Foundry Local** — voert modellen lokaal op het apparaat uit via een OpenAI-compatibele API,
  zonder cloudproject. Zie [Cursusinstellingen](./00-course-setup/README.md).
- **MiniMax** — een optionele OpenAI-compatibele provider voor geselecteerde voorbeelden.

De cursusvoorbeelden gebruiken GitHub Models niet meer. Deze dienst is in juli 2026 beëindigd en
ondersteunt de Responses API niet. In historische release-opmerkingen kan de
migratie nog worden vermeld.

Om **Foundry-promptagents**, **gehoste agents**, en de optionele
**Microsoft Copilot-harness** runtime te vergelijken, begin je met het [overzicht van de agenttypen in les 02
van de cursus](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
De harness is een runtimekeuze voor een promptagent, geen afzonderlijk agenttype;
deze is nog in preview en wordt niet aanbevolen voor productieworkloads.

## Kies je leerpad

Je kunt de volledige cursus op volgorde volgen of meteen beginnen met een leerpad op basis van wat je wilt
bouwen.

| Als je doel is om... | Begin dan met | Bestudeer daarna |
|-----------------------|------------|------------|
| Te begrijpen wat agents zijn | 01, 02, 03 | 04, 05, 06 |
| Een agent te bouwen die tools gebruikt | 04 | 05, 07, 14 |
| Een RAG-agent te bouwen | 05 | 04, 06, 12 |
| Workflows met meerdere stappen te ontwerpen | 07 | 08, 09, 14 |
| Systemen met meerdere agents te begrijpen | 08 | 07, 09, 11 |
| Agents voor productie voor te bereiden | 06, 10 | 12, 13, 16, 18 |
| Agents op Foundry te implementeren en op te schalen | 10, 16 | 06, 13, 18 |
| Lokale / agents te bouwen die offline vooropstellen | 17 | 04, 05, 11 |
| Protocollen en browserautomatisering te verkennen | 11, 15 | 10, 18 |

Tip: ben je nieuw met agents, sla dan de lessen 01-06 niet over. Ze geven je de
terminologie die je voor de rest van de cursus nodig hebt.

## Gids per les

| Les | Wat je leert | Probeer dit na de les |
|--------|----------------|---------------------------|
| [01 - Introductie tot AI-agents](./01-intro-to-ai-agents/README.md) | Wat een agent onderscheidt van een eenvoudige chatbot. | Leg je demo-idee uit als een agent, niet alleen als een chatapp. |
| [02 - Agentframeworks](./02-explore-agentic-frameworks/README.md) | Hoe frameworks helpen bij modellen, tools, status en workflows, en wat de verschillen zijn tussen de agenttypen van Microsoft. | Kies of je demo een agent binnen één proces, een opgeslagen promptagent, de preview-harnessruntime of een gehoste agent nodig heeft. |
| [03 - Ontwerppatronen voor agents](./03-agentic-design-patterns/README.md) | Veelgebruikte patronen voor het ontwerpen van agentgedrag. | Schets de gebruikersreis voordat je code schrijft. |
| [04 - Tools gebruiken](./04-tool-use/README.md) | Hoe agents tools aanroepen om gegevens op te halen of acties uit te voeren. | Bepaal welke tool je demo-agent nodig heeft. |
| [05 - Agentische RAG](./05-agentic-rag/README.md) | Hoe ophalen agentantwoorden baseert op documenten of gegevens. | Bepaal welke kennisbron je demo moet doorzoeken. |
| [06 - Betrouwbare agents](./06-building-trustworthy-agents/README.md) | Hoe je beveiligingsmaatregelen, toezicht en veiliger gedrag toevoegt. | Voeg een regel toe voor wanneer de agent eerst de gebruiker moet raadplegen. |
| [07 - Planningsontwerp](./07-planning-design/README.md) | Hoe agents grotere doelen opdelen in kleinere stappen. | Schrijf een plan van drie stappen voor je demo-verzoek. |
| [08 - Ontwerp met meerdere agents](./08-multi-agent/README.md) | Hoe sequentiële afhankelijkheden en gelijktijdige fan-out-/en fan-in-workflows gespecialiseerde agents coördineren. | Bepaal of agents onafhankelijk kunnen werken of dat de ene de uitvoer van een andere moet ontvangen. |
| [09 - Metacognitie](./09-metacognition/README.md) | Hoe agents hun eigen uitvoer kunnen beoordelen en verbeteren. | Voeg een laatste zelfcontrole toe voordat de agent antwoordt. |
| [10 - AI-agents in productie](./10-ai-agents-production/README.md) | Wat er verandert wanneer een agent van demo naar productie gaat. | Noteer wat je zou bewaken: kwaliteit, kosten, latentie en fouten. |
| [11 - Agentprotocollen](./11-agentic-protocols/README.md) | Hoe MCP, A2A en NLWeb agents verbinden met tools, gegevens en andere agents. De MCP-voorbeelden gebruiken de huidige Python-SDK 2.x; de workflow van het notebook draait binnen één proces en externe A2A-afhankelijkheden zijn optioneel. | Bepaal waar een standaardprotocol de integratie kan vereenvoudigen en maak onderscheid tussen lokale samenwerking en externe A2A-communicatie. |
| [12 - Contextengineering](./12-context-engineering/README.md) | Hoe je context selecteert, inkort, isoleert en beheert. | Bepaal wat in de prompt hoort en wat erbuiten moet blijven. |
| [13 - Agentgeheugen](./13-agent-memory/README.md) | Hoe agents nuttige informatie tussen interacties door kunnen opslaan. | Kies één veilige voorkeur die je demo zou kunnen onthouden. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Frameworkspecifieke bouwstenen voor agents en workflows, plus het hosten van LangChain-/en LangGraph-agents op Microsoft Foundry. | Koppel de stappen van je demo aan frameworkconcepten. |
| [15 - Agents voor computergebruik](./15-browser-use/README.md) | Hoe agents kunnen werken met browsers of gebruikersinterfaces, met praktijkvoorbeelden zoals Microsoft Project Opal. | Kies één browserv taak waarvoor nog steeds bevestiging van de gebruiker nodig is. |
| [16 - Schaalbare agents implementeren](./16-deploying-scalable-agents/README.md) | Hoe je een agent op Microsoft Foundry van prototype naar een schaalbare, waarneembare productie-implementatie brengt (gehoste agents, modelroutering, caching, evaluatiepoorten, rooktests). | Noteer welke productieaspecten je demo nog nodig heeft: hosting, routering, kosten en evaluatie. |
| [17 - Lokale AI-agents maken](./17-creating-local-ai-agents/README.md) | Hoe je agents bouwt die lokaal werken en volledig op je machine draaien met Foundry Local en Qwen (lokale tools, lokale RAG, lokale MCP). | Bepaal welke onderdelen van je demo privé moeten blijven en lokaal moeten draaien. |
| [18 - AI-agents beveiligen](./18-securing-ai-agents/README.md) | Hoe je agentacties beter controleerbaar en manipulatiebestendig maakt. | Bepaal welke acties in je demo moeten worden gelogd of van een ontvangstbewijs voorzien. |

## Geïmplementeerde agents valideren met rooktests

Wanneer je een agent implementeert (les 16), is een **rooktest** de goedkoopste eerste
controle om te zien of de implementatie daadwerkelijk antwoord geeft. Deze repository bevat kant-en-klare
catalogi onder [tests/](./tests/README.md) voor de implementeerbare agents in de lessen
01, 04, 05 en 16, gekoppeld aan de
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Voer ze uit via het tabblad **Actions** nadat je de agent uit de les hebt geïmplementeerd.
Rooktests zijn een eerste controle — offline en online evaluatie in (de lessen 10 en 16)
vertelt je hoe *goed* de agent is.

## Belangrijke ideeën in begrijpelijke taal

### Tools

Een tool is iets wat de agent kan aanroepen om werk buiten het model uit te voeren. Een goede tool
heeft een duidelijke naam, een afgebakende taak, getypeerde invoer, voorspelbare uitvoer en een veilige manier
om fouten af te handelen.

Voor de demo van de cursusassistent kan een tool bijvoorbeeld:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG en kennis

Met RAG kan de agent antwoorden op basis van bronmateriaal in plaats van te gokken. In deze
cursus kan dat bronmateriaal bestaan uit README's van lessen, codevoorbeelden of externe
bronnen waarnaar in de lessen wordt gelinkt.

Gebruik RAG wanneer het antwoord moet worden onderbouwd met documenten, gegevens of actuele
projectbestanden.

### Planning

Planning is nuttig wanneer een verzoek uit meer dan één stap bestaat. Houd plannen kort en
zichtbaar genoeg zodat een ontwikkelaar of gebruiker ze kan controleren.

Voor de demo kan een plan er als volgt uitzien:

1. Zoek lessen over toolgebruik.
2. Vat de meest relevante lessen samen.
3. Beveel één oefenopdracht aan.

### Context

Context is wat het model op dit moment te zien krijgt. Met te weinig context kan de agent
belangrijke details missen. Te veel context kan de agent trager en duurder maken
of hem gemakkelijker in verwarring brengen.

Goede contextengineering betekent dat je de juiste informatie kiest voor de volgende model-
aanroep.

### Geheugen

Geheugen is informatie die voor later wordt opgeslagen. Sla niet alles op. Sla informatie
alleen op wanneer die nuttig en veilig is en gemakkelijk kan worden bijgewerkt of verwijderd.

Zo kan het nuttig zijn om te onthouden: "de lerende geeft de voorkeur aan Python-voorbeelden".
Gevoelige persoonsgegevens onthouden is meestal geen goed idee.

### Evaluatie en observeerbaarheid

Evaluatie stelt de vraag: heeft de agent het juiste gedaan?

Observeerbaarheid stelt de vraag: kunnen we zien hoe dat is gebeurd?

Houd voor productieagents bij welke modelaanroepen, toolaanroepen en opgehaalde context
er zijn, evenals de latentie, kosten, fouten en feedback van gebruikers.

### Vertrouwen en beveiliging

Betrouwbare agents hebben meer nodig dan een behulpzame prompt. Gebruik tools met minimale rechten,
menselijke goedkeuring voor acties met grote impact, waar nodig gegevensredactie en logs of
bewijzen van acties die moeten kunnen worden gecontroleerd.

## Een reviewroutine van 15 minuten

Volg deze routine na elke les:

1. **Vat de les samen in één zin.**
2. **Benoem de nieuwe mogelijkheid van de agent.** Bijvoorbeeld: toolgebruik, retrieval,
   planning, geheugen, observeerbaarheid of beveiliging.
3. **Voeg deze toe aan de demo van de cursusassistent.** Wat verandert er nu in de demo?
4. **Zoek het risico.** Wat kan er misgaan als deze mogelijkheid verkeerd wordt gebruikt?
5. **Schrijf één testvraag op.** Hoe zou je controleren of de agent zich goed gedraagt?

## Snelle zelftest

Probeer deze vragen te beantwoorden voordat je verdergaat:

1. Wat kan een agent zelf doen wat een gewone chatbot niet kan?
2. Welke tool heeft je agent als eerste nodig, en waarom?
3. Welke kennisbron moet het antwoord van de agent onderbouwen?
4. Welke context moet worden opgenomen in de volgende modelaanroep?
5. Wat moet de agent onthouden en wat moet hij niet opslaan?
6. Wanneer moet de agent om menselijke goedkeuring vragen?
7. Welke logs, traces of bewijsstukken zouden je later helpen de agent te debuggen of te controleren?

## Aanbevolen capstone-oefening

Bouw aan het einde van de cursus een kleine agent die een cursist helpt zijn weg te vinden in deze
repository.

Minimale versie:

- Accepteer een onderwerp van de gebruiker.
- Zoek de meest relevante lessen.
- Vat samen wat de gebruiker het beste eerst kan lezen.
- Stel één praktische oefentaak voor.
- Toon welke lesbestanden of links zijn gebruikt.

Uitgebreidere versie:

- Onthoud de voorkeurstaal van de cursist om in te programmeren.
- Maak een eenvoudig plan voordat je antwoord geeft.
- Voeg een zelfcontrole toe voordat je het definitieve antwoord geeft.
- Leg toolaanroepen en opgehaalde bronnen vast in een log.
- Vraag om bevestiging voordat je browsertaken of UI-automatisering uitvoert.

Zo kun je op kleine maar realistische schaal oefenen met tools, RAG, planning,
context, geheugen, observeerbaarheid en vertrouwen in één project.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->