[![Hoe ontwerp je goede AI-agents](../../../translated_images/nl/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_
# Ontwerpprincipes voor AI-agents

## Inleiding

Er zijn veel manieren om na te denken over het bouwen van AI-agentsystemen. Omdat ambiguïteit een eigenschap is en geen fout in het ontwerp van generatieve AI, is het voor engineers soms lastig om te bepalen waar ze überhaupt moeten beginnen. We hebben een reeks mensgerichte UX-ontwerpprincipes opgesteld om ontwikkelaars in staat te stellen klantgerichte agentsystemen te bouwen die in de zakelijke behoeften voorzien. Deze ontwerpprincipes zijn geen voorschrijvende architectuur, maar eerder een startpunt voor teams die agentervaringen definiëren en uitwerken.

Over het algemeen moeten agents:

- menselijke capaciteiten verbreden en vergroten (brainstormen, problemen oplossen, automatiseren, enz.)
- kennislacunes opvullen (mij op de hoogte brengen van kennisgebieden, vertalen, enz.)
- samenwerking faciliteren en ondersteunen op de manieren waarop we als individu het liefst met anderen samenwerken
- ons betere versies van onszelf maken (bijv. als levenscoach/taakmeester, ons helpen vaardigheden op het gebied van emotieregulatie en mindfulness te leren, veerkracht op te bouwen, enz.)

## Deze les behandelt

- Wat zijn de ontwerpprincipes voor agents
- Welke richtlijnen kun je volgen bij de implementatie van deze ontwerpprincipes
- Wat zijn enkele voorbeelden van het gebruik van de ontwerpprincipes

## Leerdoelen

Na het afronden van deze les kun je:

1. uitleggen wat de ontwerpprincipes voor agents zijn
2. de richtlijnen voor het gebruik van de ontwerpprincipes voor agents uitleggen
3. begrijpen hoe je een agent bouwt met behulp van de ontwerpprincipes voor agents

## De ontwerpprincipes voor agents

![Ontwerpprincipes voor agents](../../../translated_images/nl/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (ruimte)

Dit is de omgeving waarin de agent werkt. Deze principes geven richting aan de manier waarop we agents ontwerpen om te functioneren in fysieke en digitale werelden.

- **Verbinden, niet isoleren** – help mensen in contact te brengen met andere mensen, gebeurtenissen en bruikbare kennis om samenwerking en verbinding mogelijk te maken.
- Agents helpen gebeurtenissen, kennis en mensen met elkaar te verbinden.
- Agents brengen mensen dichter bij elkaar. Ze zijn niet ontworpen om mensen te vervangen of te kleineren.
- **Gemakkelijk toegankelijk, maar soms onzichtbaar** – de agent werkt grotendeels op de achtergrond en geeft ons alleen een seintje wanneer dat relevant en gepast is.
  - De agent is gemakkelijk te vinden en toegankelijk voor bevoegde gebruikers op elk apparaat of platform.
  - De agent ondersteunt multimodale invoer en uitvoer (geluid, spraak, tekst, enz.).
  - De agent kan naadloos schakelen tussen de voorgrond en de achtergrond, en tussen proactief en reactief, afhankelijk van hoe de behoeften van de gebruiker worden waargenomen.
  - De agent kan onzichtbaar werken, maar het procesverloop op de achtergrond en de samenwerking met andere agents zijn transparant voor de gebruiker en kunnen door de gebruiker worden aangestuurd.

### Agent (tijd)

Dit is de manier waarop de agent in de loop van de tijd werkt. Deze principes geven richting aan de manier waarop we agents ontwerpen die met het verleden, het heden en de toekomst omgaan.

- **Verleden**: terugblikken op de geschiedenis, met zowel de toestand als de context.
  - De agent geeft relevantere resultaten op basis van analyses van uitgebreidere historische gegevens, die verder gaan dan alleen de gebeurtenis, de mensen of de toestanden.
  - De agent legt verbanden tussen gebeurtenissen uit het verleden en kijkt actief terug op herinneringen om op huidige situaties in te spelen.
- **Nu**: meer aansporen dan informeren.
  - De agent hanteert een uitgebreide aanpak voor interactie met mensen. Wanneer er iets gebeurt, gaat de agent verder dan een statische melding of andere statische formaliteit. De agent kan processen vereenvoudigen of dynamisch aanwijzingen genereren om de aandacht van de gebruiker op het juiste moment te richten.
  - De agent verstrekt informatie op basis van de contextuele omgeving en sociale en culturele veranderingen, afgestemd op de intentie van de gebruiker.
  - Interactie met de agent kan geleidelijk verlopen en in complexiteit toenemen om gebruikers op de lange termijn meer mogelijkheden te bieden.
- **Toekomst**: aanpassen en ontwikkelen.
  - De agent past zich aan verschillende apparaten, platforms en modaliteiten aan.
  - De agent past zich aan gebruikersgedrag en toegankelijkheidsbehoeften aan en kan vrij worden aangepast.
  - De agent wordt gevormd door en ontwikkelt zich via voortdurende interactie met de gebruiker.

### Agent (kern)

Dit zijn de belangrijkste elementen van de kern van het ontwerp van een agent.

- **Omarm onzekerheid, maar bouw vertrouwen op**.
  - Een zekere mate van onzekerheid bij de agent is te verwachten. Onzekerheid is een belangrijk onderdeel van het ontwerp van agents.
  - Vertrouwen en transparantie vormen de basis van het ontwerp van agents.
  - Mensen bepalen wanneer de agent aan of uit staat en de status van de agent is altijd duidelijk zichtbaar.

## Richtlijnen voor de implementatie van deze principes

Gebruik de volgende richtlijnen bij het toepassen van de voorgaande ontwerpprincipes:

1. **Transparantie**: informeer de gebruiker dat er AI wordt gebruikt, hoe die werkt (inclusief eerdere acties) en hoe de gebruiker feedback kan geven en het systeem kan aanpassen.
2. **Controle**: geef de gebruiker de mogelijkheid om het systeem en de eigenschappen ervan aan te passen, voorkeuren op te geven en het systeem te personaliseren en er controle over te houden (inclusief de mogelijkheid om gegevens te laten vergeten).
3. **Consistentie**: streef naar consistente multimodale ervaringen op verschillende apparaten en eindpunten. Gebruik waar mogelijk vertrouwde UI/UX-elementen (bijv. een microfoonpictogram voor spraakinteractie) en beperk de cognitieve belasting voor de klant zo veel mogelijk (bijv. streef naar beknopte antwoorden, visuele hulpmiddelen en inhoud onder ‘Meer informatie’).

## Een reisagent ontwerpen met behulp van deze principes en richtlijnen

Stel je voor dat je een reisagent ontwerpt. Zo kun je nadenken over het toepassen van de ontwerpprincipes en richtlijnen:

1. **Transparantie** – laat de gebruiker weten dat de reisagent een agent is die AI gebruikt. Geef enkele basisinstructies om aan de slag te gaan (bijv. een ‘Hallo’-bericht, voorbeeldprompts). Leg dit duidelijk vast op de productpagina. Toon de lijst met prompts die de gebruiker eerder heeft gesteld. Maak duidelijk hoe de gebruiker feedback kan geven (duimpje omhoog en omlaag, knop Feedback verzenden, enz.). Geef duidelijk aan of er gebruiks- of onderwerpbeperkingen gelden voor de agent.
2. **Controle** – zorg ervoor dat duidelijk is hoe de gebruiker de agent kan aanpassen nadat deze is aangemaakt, bijvoorbeeld met de systeemprompt. Geef de gebruiker de mogelijkheid om in te stellen hoe uitgebreid de antwoorden van de agent zijn, wat de schrijfstijl is en welke onderwerpen de agent niet mag bespreken. Geef de gebruiker toegang tot alle gekoppelde bestanden of gegevens, prompts en eerdere gesprekken, met de mogelijkheid deze te verwijderen.
3. **Consistentie** – zorg ervoor dat de pictogrammen voor Prompt delen, een bestand of foto toevoegen en iemand of iets taggen standaard en herkenbaar zijn. Gebruik het paperclippictogram om aan te geven dat je bestanden uploadt/deelt met de agent en een afbeeldingspictogram om aan te geven dat je afbeeldingen uploadt.

## Voorbeeldcode

Gebruik dezelfde CLI-aanmelding, het Foundry-project en de modelimplementatie als in les 01 en 02. Controleer bij een aanmeldingsfout de [tenant-, abonnements- en projectrol](../00-course-setup/README.md#verify-your-setup) voordat je van account wisselt.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Heb je nog vragen over ontwerppatronen voor AI-agents?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan inloopspreekuren en antwoord te krijgen op je vragen over AI-agents.

## Aanvullende bronnen

- <a href="https://openai.com" target="_blank">Praktijken voor het besturen van agentische AI-systemen | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Het HAX Toolkit-project - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Toolkit voor verantwoorde AI</a>

## Vorige les

[Agentframeworks verkennen](../02-explore-agentic-frameworks/README.md)

## Volgende les

[Ontwerppatroon voor toolgebruik](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->