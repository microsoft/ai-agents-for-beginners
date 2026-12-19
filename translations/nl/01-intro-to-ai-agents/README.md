[![Inleiding tot AI-agenten](../../../translated_images/nl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik op de afbeelding hierboven om de video bij deze les te bekijken)_

# Inleiding tot AI-agenten en toepassingsmogelijkheden van agenten

Welkom bij de **AI-agenten voor beginners** cursus! Deze cursus biedt je de basiskennis — en werkende code — die je nodig hebt om vanaf nul AI-agenten te bouwen.

Kom hallo zeggen in de <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord-community</a> — er zijn veel cursisten en AI-bouwers die graag vragen beantwoorden.

Voordat we aan de slag gaan met bouwen, zorgen we dat we begrijpen wat een AI-agent *is* en wanneer het zinvol is er een te gebruiken.

---

## Inleiding

In deze les behandelen we:

- Wat AI-agenten zijn en welke verschillende typen er bestaan
- Voor welke soorten taken AI-agenten het meest geschikt zijn
- De belangrijkste bouwstenen die je gebruikt bij het ontwerpen van een agentische oplossing

## Leerdoelen

Aan het einde van deze les kun je:

- Uitleggen wat een AI-agent is en waarin deze verschilt van een gewone AI-oplossing
- Weten wanneer je een AI-agent moet inzetten (en wanneer niet)
- Een basisontwerp voor een agentische oplossing schetsen voor een praktijkprobleem

---

## AI-agenten en typen AI-agenten definiëren

### Wat zijn AI-agenten?

Je kunt het eenvoudig zo zien:

> **AI-agenten zijn systemen waarmee grote taalmodellen (LLM's) daadwerkelijk *dingen kunnen doen* — door ze hulpmiddelen en kennis te geven om in de wereld te handelen, in plaats van alleen op prompts te reageren.**

Laten we dit eens nader bekijken:

- **Systeem** — Een AI-agent is niet één enkel ding. Het is een verzameling onderdelen die samenwerken. Elke agent bestaat in de kern uit drie onderdelen:
  - **Omgeving** — De ruimte waarin de agent werkt. Voor een reisboekingsagent is dat het boekingsplatform zelf.
  - **Sensoren** — Hoe de agent de huidige toestand van zijn omgeving waarneemt. Onze reisagent kan bijvoorbeeld de beschikbaarheid van hotels of vluchtprijzen controleren.
  - **Actuatoren** — Hoe de agent acties uitvoert. De reisagent kan bijvoorbeeld een kamer boeken, een bevestiging versturen of een reservering annuleren.

![Wat zijn AI-agenten?](../../../translated_images/nl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Grote taalmodellen** — Agenten bestonden al voordat LLM's er waren, maar LLM's maken moderne agenten zo krachtig. Ze begrijpen natuurlijke taal, redeneren over context en zetten een vaag verzoek van een gebruiker om in een concreet actieplan.

- **Acties uitvoeren** — Zonder een agentsysteem genereert een LLM alleen tekst. Binnen een agentsysteem kan de LLM daadwerkelijk *uitvoeren* stappen — zoals zoeken in een database, een API aanroepen of een bericht versturen.

- **Toegang tot hulpmiddelen** — Welke hulpmiddelen de agent kan gebruiken, hangt af van (1) de omgeving waarin deze actief is en van (2) wat de ontwikkelaar beschikbaar heeft gesteld. Een reisagent kan misschien vluchten zoeken, maar geen klantgegevens bewerken — het hangt allemaal af van wat je ermee verbindt.

- **Geheugen + kennis** — Agenten kunnen kortetermijngeheugen hebben (het huidige gesprek) en langetermijngeheugen (een klantendatabase, eerdere interacties). De reisagent kan bijvoorbeeld 'onthouden' dat je de voorkeur geeft aan een stoel bij het raam.

---

### De verschillende typen AI-agenten

Niet alle agenten zijn op dezelfde manier gebouwd. Hieronder vind je een overzicht van de belangrijkste typen, met een reisboekingsagent als doorlopend voorbeeld:

| **Type agent** | **Wat de agent doet** | **Voorbeeld van een reisagent** |
|---|---|---|
| **Eenvoudige reflexagenten** | Volgen hardgecodeerde regels — geen geheugen en geen planning. | Zien een e-mail met een klacht → sturen deze door naar de klantenservice. Dat is alles. |
| **Modelgebaseerde reflexagenten** | Houden een intern model van de wereld bij en werken dit bij wanneer er iets verandert. | Houden historische vluchtprijzen bij en signaleren routes die plotseling duur zijn geworden. |
| **Doelgerichte agenten** | Hebben een doel voor ogen en bepalen stap voor stap hoe ze dat kunnen bereiken. | Boekt een volledige reis (vluchten, auto, hotel) vanaf je huidige locatie naar je bestemming. |
| **Op nut gebaseerde agenten** | Vindt niet zomaar *een* oplossing, maar zoekt naar de *beste* oplossing door afwegingen te maken. | Weegt kosten af tegen gemak om de reis te vinden die het beste aansluit bij je voorkeuren. |
| **Lerende agenten** | Worden na verloop van tijd beter door van feedback te leren. | Passen toekomstige boekingsaanbevelingen aan op basis van enquêteresultaten na de reis. |
| **Hiërarchische agenten** | Een agent op hoog niveau verdeelt het werk in subtaken en delegeert die aan agenten op lager niveau. | Een verzoek om een reis te annuleren wordt opgesplitst in: vlucht annuleren, hotel annuleren en huurauto annuleren — elke taak wordt door een subagent afgehandeld. |
| **Multi-agentsystemen (MAS)** | Meerdere onafhankelijke agenten die samenwerken (of met elkaar concurreren). | Samenwerking: afzonderlijke agenten regelen hotels, vluchten en entertainment. Concurrentie: meerdere agenten proberen hotelkamers tegen de beste prijs te boeken. |

Microsoft-platforms delen agenten ook in op basis van wie de orkestratie uitvoert — de logica die bepaalt welke stap als volgende plaatsvindt. Deze platformkeuzes staan los van de bovenstaande typen die op gedrag zijn gebaseerd: je reisassistent kan de orkestratie van Microsoft gebruiken of je eigen code. Vergelijk de opties in [De typen Microsoft-agenten in één oogopslag in les 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Wanneer gebruik je AI-agenten?

Alleen omdat je *kunt* betekent dat niet dat je altijd een AI-agent *moet*. gebruiken. Dit zijn situaties waarin agenten echt uitblinken:

![Wanneer gebruik je AI-agenten?](../../../translated_images/nl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Open problemen** — Wanneer de stappen om een probleem op te lossen niet vooraf kunnen worden geprogrammeerd. Je hebt de LLM nodig om dynamisch een aanpak te bepalen.
- **Processen met meerdere stappen** — Taken waarbij je tijdens meerdere beurten hulpmiddelen moet gebruiken, in plaats van slechts één zoekopdracht of generatie.
- **Verbetering in de loop van de tijd** — Wanneer je wilt dat het systeem slimmer wordt op basis van gebruikersfeedback of signalen uit de omgeving.

We gaan dieper in op wanneer (en wanneer *niet*) je AI-agenten gebruikt in de les **Betrouwbare AI-agenten bouwen** later in de cursus.

---

## De basis van agentische oplossingen

### Agentontwikkeling

Het eerste wat je doet wanneer je een agent bouwt, is bepalen *wat deze kan doen* — welke hulpmiddelen, acties en gedragingen erbij horen.

In deze cursus gebruiken we de **Microsoft Foundry Agent Service** als ons belangrijkste platform. Het ondersteunt:

- Modellen van aanbieders zoals OpenAI, Mistral en Meta (Llama)
- Gelicentieerde gegevens van aanbieders zoals Tripadvisor
- Gestandaardiseerde OpenAPI 3.0-definities van hulpmiddelen

### Agentische patronen

Je communiceert met LLM's via prompts. Bij agenten kun je niet altijd elke prompt handmatig opstellen — de agent moet in veel stappen acties uitvoeren. Daar komen **agentische patronen** van pas. Dit zijn herbruikbare strategieën om LLM's op een schaalbaardere en betrouwbaardere manier aan te sturen en te orkestreren.

Deze cursus is opgebouwd rond de meest gangbare en nuttige agentische patronen.

### Agentische frameworks

Agentische frameworks bieden ontwikkelaars kant-en-klare sjablonen, hulpmiddelen en infrastructuur voor het bouwen van agenten. Daarmee kun je gemakkelijker:

- Hulpmiddelen en mogelijkheden aansluiten
- Observeren wat de agent doet (en fouten opsporen wanneer er iets misgaat)
- Samenwerken met meerdere agenten

In deze cursus richten we ons op het **Microsoft Agent Framework (MAF)** voor het bouwen van agenten die klaar zijn voor productie.

---

## Codevoorbeelden

Voordat je het Python-notebook uitvoert, voltooi je de [cursusinstellingen en aanmeldingscontroles](../00-course-setup/README.md#verify-your-setup). Een persoonlijk Microsoft-account met toegang tot het Foundry-project is voldoende.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Vragen?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om contact te leggen met andere cursisten, deel te nemen aan spreekuren en antwoorden op je vragen over AI-agenten te krijgen van de community.


---

## Deze agent testen (Optioneel)

Zodra je hebt geleerd hoe je agenten implementeert in [les 16](../16-deploying-scalable-agents/README.md), kun je voor deze les een snelle gezondheidscontrole na de implementatie toevoegen `TravelAgent` met de kant-en-klare catalogus [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Zie [`tests/README.md`](../tests/README.md) hoe je deze uitvoert.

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