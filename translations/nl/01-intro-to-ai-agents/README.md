[![Introductie tot AI Agents](../../../translated_images/nl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

# Introductie tot AI Agents en Gebruiksscenario's van Agents

Welkom bij de cursus **AI Agents voor Beginners**! Deze cursus geeft je de basiskennis — en werkende voorbeeldcode — om vanaf nul AI Agents te bouwen.

Kom zeggen hallo in de <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — deze staat vol met leerlingen en AI-bouwers die graag vragen beantwoorden.

Voordat we aan het bouwen slaan, zorgen we ervoor dat we echt begrijpen wat een AI Agent *is* en wanneer het zinvol is er een te gebruiken.

---

## Introductie

Deze les behandelt:

- Wat AI Agents zijn, en de verschillende typen die bestaan
- Voor welke taken AI Agents het beste geschikt zijn
- De kerncomponenten die je gebruikt bij het ontwerpen van een Agentic oplossing

## Leerdoelen

Aan het einde van deze les moet je in staat zijn om:

- Uit te leggen wat een AI Agent is en hoe het verschilt van een reguliere AI-oplossing
- Te weten wanneer je een AI Agent moet inzetten (en wanneer niet)
- Een basaal ontwerp voor een Agentic oplossing te schetsen voor een praktisch probleem

---

## Definiëren van AI Agents en Typen AI Agents

### Wat zijn AI Agents?

Hier is een eenvoudige manier om erover na te denken:

> **AI Agents zijn systemen die Large Language Models (LLM's) daadwerkelijk *dingen laten doen* — door ze tools en kennis te geven om actief op de wereld te handelen, niet alleen te reageren op prompts.**

Laten we dat wat nader bekijken:

- **Systeem** — Een AI Agent is niet slechts één ding. Het is een verzameling onderdelen die samenwerken. Elke agent heeft in de kern drie onderdelen:
  - **Omgeving** — De ruimte waarin de agent werkt. Voor een reisboekingsagent is dit het boekingsplatform zelf.
  - **Sensoren** — Hoe de agent de huidige toestand van zijn omgeving leest. Onze reisagent kan hotelbeschikbaarheid of vliegtarieven controleren.
  - **Actuatoren** — Hoe de agent actie onderneemt. De reisagent kan een kamer boeken, een bevestiging sturen of een reservering annuleren.

![Wat Zijn AI Agents?](../../../translated_images/nl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Agents bestonden al vóór LLM's, maar LLM's maken moderne agents zo krachtig. Ze begrijpen natuurlijke taal, kunnen redeneren over context en kunnen een vage gebruikersvraag omzetten naar een concreet actieplan.

- **Acties Uitvoeren** — Zonder een agentsysteem genereert een LLM alleen tekst. Binnen een agentsysteem kan de LLM daadwerkelijk *stappen uitvoeren* — een database doorzoeken, een API aanroepen, een bericht sturen.

- **Toegang tot Tools** — Welke tools de agent kan gebruiken hangt af van (1) de omgeving waarin hij draait en (2) wat de ontwikkelaar hem heeft gegeven. Een reisagent kan wellicht vluchten zoeken maar geen klantgegevens aanpassen — het gaat erom wat je aansluit.

- **Geheugen + Kennis** — Agents kunnen korte termijn geheugen (het huidige gesprek) en lange termijn geheugen (een klantenbestand, eerdere interacties) hebben. De reisagent kan "onthouden" dat je voorkeur hebt voor een stoel bij het raam.

---

### De Verschillende Typen AI Agents

Niet alle agents zijn hetzelfde gebouwd. Hier is een overzicht van de belangrijkste types, met een reisboekingsagent als voorbeeld:

| **Agent Type** | **Wat Het Doet** | **Voorbeeld Reisagent** |
|---|---|---|
| **Eenvoudige Reflexagents** | Volgt voorgeprogrammeerde regels — geen geheugen, geen planning. | Ziet een klachtenmail → stuurt die door naar klantenservice. Dat is alles. |
| **Modelgebaseerde Reflexagents** | Houdt een intern model van de wereld bij en werkt dat bij als dingen veranderen. | Volgt historische vliegtarieven en markeert routes die plotseling duur zijn. |
| **Doelgerichte Agents** | Heeft een doel voor ogen en bedenkt stapsgewijs hoe dit te bereiken. | Boekt een volledige reis (vluchten, auto, hotel) van je huidige locatie naar je bestemming. |
| **Op Nut Gebaseerde Agents** | Vindt niet zomaar *een* oplossing — zoekt de *beste* door afwegingen te maken. | Balanceert kosten versus gemak om de beste reis voor jouw voorkeuren te vinden. |
| **Leeragents** | Wordt beter in de loop van tijd door van feedback te leren. | Past toekomstige boekingsaanbevelingen aan op basis van enquêteresultaten na de reis. |
| **Hiërarchische Agents** | Een agent op hoog niveau verdeelt werk in subtaken en delegeert die naar lagere agents. | Een verzoek om een reis te annuleren wordt opgesplitst in: vlucht annuleren, hotel annuleren, autohuur annuleren — elk afgehandeld door een sub-agent. |
| **Multi-Agent Systemen (MAS)** | Meerdere onafhankelijke agents werken samen (of concurreren). | Samenwerkend: aparte agents regelen hotels, vluchten en entertainment. Concurrerend: meerdere agents strijden om hotelkamers voor de beste prijs te vullen. |

Microsoft platformen classificeren agents ook op basis van wie de orkestratie bestuurt — de logica die bepaalt welke stap als volgende gebeurt. Deze platformkeuzes zijn los van de gedragsgebaseerde types hierboven: jouw reisassistent kan gebruikmaken van Microsofts orkestratie of van je eigen code. Vergelijk de opties in [Microsoft agent types in een oogopslag in Les 02](../02-explore-agentic-frameworks/README.md#microsoft-agenttypes-in-één-oogopslag).

---

## Wanneer AI Agents te Gebruiken

Alleen omdat je *een* AI Agent kunt gebruiken betekent niet dat je dat altijd *moet* doen. Hier zijn de situaties waarin agents echt uitblinken:

![Wanneer AI Agents gebruiken?](../../../translated_images/nl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Open-eindige Problemen** — Wanneer de stappen om een probleem op te lossen niet vooraf geprogrammeerd kunnen worden. Je hebt de LLM nodig om het pad dynamisch te bepalen.
- **Multistap Processen** — Taken die het gebruik van tools over meerdere beurten vereisen, niet slechts een enkele zoekopdracht of generatie.
- **Verbetering in de Loop van Tijd** — Wanneer je wilt dat het systeem slimmer wordt op basis van gebruikersfeedback of signalen uit de omgeving.

We gaan dieper in op wanneer (en wanneer *niet*) AI Agents te gebruiken in de les **Vertrouwde AI Agents Bouwen** later in de cursus.

---

## Basisprincipes van Agentic Oplossingen

### Agentontwikkeling

Het eerste wat je doet bij het bouwen van een agent is definiëren *wat hij kan doen* — zijn tools, acties en gedrag.

In deze cursus gebruiken we de **Microsoft Foundry Agent Service** als ons hoofdplatform. Het ondersteunt:

- Modellen van providers als OpenAI, Mistral, en Meta (Llama)
- Gelicentieerde data van providers zoals Tripadvisor
- Gestandaardiseerde OpenAPI 3.0 tooldefinities

### Agentic Patronen

Je communiceert met LLM's via prompts. Bij agents kun je niet altijd elke prompt handmatig maken — de agent moet acties over meerdere stappen ondernemen. Daar komen **Agentic Patronen** in beeld. Dat zijn herbruikbare strategieën voor het aansturen en orkestreren van LLM's op een schaalbare en betrouwbare manier.

Deze cursus is opgebouwd rond de meest gangbare en bruikbare agentic patronen.

### Agentic Frameworks

Agentic Frameworks bieden ontwikkelaars kant-en-klare sjablonen, tools en infrastructuur voor het bouwen van agents. Ze maken het makkelijker om:

- Tools en functionaliteiten aan te sluiten
- Te observeren wat de agent doet (en te debuggen als er iets misgaat)
- Samen te werken tussen meerdere agents

In deze cursus richten we ons op het **Microsoft Agent Framework (MAF)** voor het bouwen van productieklare agents.

---

## Codesamples

Klaar om het in actie te zien? Hier zijn de codesamples voor deze les:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Vragen?

Sluit je aan bij de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om contact te leggen met andere leerlingen, deel te nemen aan kantooruren en je vragen over AI Agents door de community te laten beantwoorden.


---

## Agent Testen (optioneel)

Zodra je leert agents te implementeren in [Les 16](../16-deploying-scalable-agents/README.md), kun je voor de `TravelAgent` van deze les een snelle post-deploy health check toevoegen met de kant-en-klare catalogus [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Zie [`tests/README.md`](../tests/README.md) voor instructies om deze uit te voeren.

---

## Vorige Les

[Cursus Setup](../00-course-setup/README.md)

## Volgende Les

[Agentic Frameworks Verkennen](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->