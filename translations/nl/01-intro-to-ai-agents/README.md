[![Introductie tot AI-agents](../../../translated_images/nl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik op de afbeelding hierboven om de video bij deze les te bekijken)_

# Inleiding tot AI-agents en toepassingen van agents

Welkom bij de cursus **AI-agents voor beginners**! Deze cursus biedt je de basiskennis — en werkende code — om vanaf nul te beginnen met het bouwen van AI-agents.

Kom hallo zeggen in de <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord-community</a> — die zit vol met cursisten en AI-bouwers die graag vragen beantwoorden.

Voordat we beginnen met bouwen, zorgen we eerst dat we echt begrijpen wat een AI-agent *is* en wanneer het zinvol is er een te gebruiken.

---

## Inleiding

Deze les behandelt:

- Wat AI-agents zijn en welke verschillende typen er bestaan
- Voor welke soorten taken AI-agents het meest geschikt zijn
- De belangrijkste bouwstenen die je gebruikt bij het ontwerpen van een agentische oplossing

## Leerdoelen

Aan het einde van deze les kun je:

- Uitleggen wat een AI-agent is en hoe die verschilt van een gewone AI-oplossing
- Weten wanneer je een AI-agent kunt inzetten (en wanneer niet)
- Een basisontwerp voor een agentische oplossing schetsen voor een probleem uit de praktijk

---

## AI-agents definiëren en typen AI-agents

### Wat zijn AI-agents?

Zo kun je het eenvoudig bekijken:

> **AI-agents zijn systemen waarmee Large Language Models (LLM's) daadwerkelijk *dingen kunnen doen* — door ze hulpmiddelen en kennis te geven waarmee ze de wereld kunnen beïnvloeden, in plaats van alleen op prompts te reageren.**

Laten we dat eens nader bekijken:

- **Systeem** — Een AI-agent is niet slechts één ding. Het is een verzameling onderdelen die samenwerken. In de kern heeft elke agent drie onderdelen:
  - **Omgeving** — De ruimte waarin de agent werkt. Voor een reisboekingsagent is dit het boekingsplatform zelf.
  - **Sensoren** — Hoe de agent de huidige toestand van zijn omgeving uitleest. Onze reisagent kan bijvoorbeeld de beschikbaarheid van hotels of vluchtprijzen controleren.
  - **Actuatoren** — Hoe de agent actie onderneemt. De reisagent kan een kamer boeken, een bevestiging versturen of een reservering annuleren.

![Wat zijn AI-agents?](../../../translated_images/nl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Agents bestonden al voordat LLM's er waren, maar LLM's maken moderne agents zo krachtig. Ze kunnen natuurlijke taal begrijpen, redeneren over de context en een vaag verzoek van een gebruiker omzetten in een concreet actieplan.

- **Acties uitvoeren** — Zonder een agentsysteem genereert een LLM alleen tekst. Binnen een agentsysteem kan de LLM daadwerkelijk stappen *uitvoeren* — een database doorzoeken, een API aanroepen, een bericht versturen.

- **Toegang tot hulpmiddelen** — Welke hulpmiddelen de agent kan gebruiken, hangt af van (1) de omgeving waarin die actief is en (2) wat de ontwikkelaar ervoor beschikbaar heeft gemaakt. Een reisagent kan misschien vluchten zoeken, maar geen klantgegevens bewerken — het hangt allemaal af van wat je aansluit.

- **Geheugen + kennis** — Agents kunnen een kortetermijngeheugen hebben (het huidige gesprek) en een langetermijngeheugen (een klantendatabase, eerdere interacties). De reisagent kan bijvoorbeeld "onthouden" dat je de voorkeur geeft aan een stoel bij het raam.

---

### De verschillende typen AI-agents

Niet alle agents zijn hetzelfde gebouwd. Hier volgt een overzicht van de belangrijkste typen, met een reisboekingsagent als doorlopend voorbeeld:

| **Agenttype** | **Wat de agent doet** | **Voorbeeld van een reisagent** |
|---|---|---|
| **Eenvoudige reflexagents** | Volgen hardgecodeerde regels — geen geheugen, geen planning. | Ziet een klachtenmail → stuurt deze door naar de klantenservice. Dat is alles. |
| **Modelgebaseerde reflexagents** | Houden een intern model van de wereld bij en werken dit bij als er dingen veranderen. | Houdt historische vluchtprijzen bij en markeert routes die plotseling duur zijn. |
| **Doelgerichte agents** | Hebben een doel voor ogen en bepalen stap voor stap hoe ze dat kunnen bereiken. | Boekt een volledige reis (vluchten, auto, hotel) vanaf je huidige locatie naar je bestemming. |
| **Op nut gebaseerde agents** | Vinden niet zomaar *een* oplossing — ze vinden de *beste* oplossing door afwegingen te maken. | Weegt kosten af tegen gemak om de reis te vinden die het beste aansluit bij je voorkeuren. |
| **Lerende agents** | Worden na verloop van tijd beter door van feedback te leren. | Past toekomstige boekingsaanbevelingen aan op basis van resultaten van enquêtes na de reis. |
| **Hiërarchische agents** | Een agent op hoog niveau verdeelt werk in subtaken en delegeert die aan agents op een lager niveau. | Een verzoek om een "reis te annuleren" wordt opgesplitst in: vlucht annuleren, hotel annuleren, huurauto annuleren — elk afgehandeld door een subagent. |
| **Multi-agentsystemen (MAS)** | Meerdere onafhankelijke agents die samenwerken (of met elkaar concurreren). | Samenwerkend: afzonderlijke agents regelen hotels, vluchten en entertainment. Concurrerend: meerdere agents concurreren om hotelkamers tegen de beste prijs te vullen. |

Microsoft-platforms delen agents ook in op basis van wie de orkestratie uitvoert — de logica die bepaalt welke stap hierna wordt uitgevoerd. Deze platformkeuzes staan los van de hierboven beschreven gedragstypen: je reisassistent kan de orkestratie van Microsoft gebruiken of je eigen code. Vergelijk de opties in [Microsoft-agenttypen in één oogopslag in les 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Wanneer gebruik je AI-agents?

Het feit dat je een AI-agent *kunt* gebruiken, betekent niet dat je dat altijd *moet* doen. Dit zijn de situaties waarin agents echt uitblinken:

![Wanneer gebruik je AI-agents?](../../../translated_images/nl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Open problemen** — Wanneer de stappen om een probleem op te lossen niet vooraf geprogrammeerd kunnen worden. Je hebt de LLM nodig om dynamisch de juiste aanpak te bepalen.
- **Processen met meerdere stappen** — Taken waarvoor je in verschillende beurten hulpmiddelen moet gebruiken, en niet alleen iets eenmalig moet opzoeken of genereren.
- **Verbetering in de loop van de tijd** — Wanneer je wilt dat het systeem slimmer wordt op basis van gebruikersfeedback of signalen uit de omgeving.

We gaan later in de cursus dieper in op wanneer je AI-agents wel (en *niet*) moet gebruiken, in de les **Betrouwbare AI-agents bouwen**.

---

## Basisprincipes van agentische oplossingen

### Agentontwikkeling

Het eerste wat je doet wanneer je een agent bouwt, is bepalen *wat die kan doen* — de hulpmiddelen, acties en gedragingen.

In deze cursus gebruiken we de **Microsoft Foundry Agent Service** als ons belangrijkste platform. Het ondersteunt:

- Modellen van aanbieders zoals OpenAI, Mistral en Meta (Llama)
- Gelicentieerde gegevens van aanbieders zoals Tripadvisor
- Gestandaardiseerde OpenAPI 3.0-hulpmiddeldefinities

### Agentische patronen

Je communiceert met LLM's via prompts. Bij agents kun je niet altijd elke prompt handmatig opstellen — de agent moet in meerdere stappen actie kunnen ondernemen. Daar komen **agentische patronen** van pas. Het zijn herbruikbare strategieën voor het aansturen van prompts en het orkestreren van LLM's op een beter schaalbare en betrouwbaardere manier.

Deze cursus is opgebouwd rond de meest voorkomende en nuttige agentische patronen.

### Agentische frameworks

Agentische frameworks bieden ontwikkelaars kant-en-klare sjablonen, hulpmiddelen en infrastructuur om agents te bouwen. Ze maken het eenvoudiger om:

- Hulpmiddelen en mogelijkheden aan te sluiten
- Te zien wat de agent doet (en fouten op te sporen als er iets misgaat)
- Samen te werken met meerdere agents

In deze cursus richten we ons op het **Microsoft Agent Framework (MAF)** om agents te bouwen die klaar zijn voor productie.

---

## Codevoorbeelden

Voordat je het Python-notebook uitvoert, voltooi je de [cursusinstellingen en aanmeldingscontroles](../00-course-setup/README.md#verify-your-setup). Een persoonlijk Microsoft-account met toegang tot het Foundry-project is voldoende.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Vragen?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om contact te leggen met andere cursisten, deel te nemen aan inloopspreekuren en je vragen over AI-agents door de community te laten beantwoorden.


---

## Deze agent testen (optioneel)

Zodra je in [les 16](../16-deploying-scalable-agents/README.md) hebt geleerd hoe je agents implementeert, kun je na de implementatie snel een gezondheidscontrole uitvoeren voor `TravelAgent` van deze les, met de kant-en-klare catalogus [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Zie [`tests/README.md`](../tests/README.md) voor uitleg over hoe je dit uitvoert.

---

## Vorige les

[Cursus instellen](../00-course-setup/README.md)

## Volgende les

[Agentische frameworks verkennen](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->