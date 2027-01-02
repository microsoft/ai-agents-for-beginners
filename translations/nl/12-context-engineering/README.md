# Contextengineering voor AI-agents

[![Contextengineering](../../../translated_images/nl/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

Inzicht in de complexiteit van de toepassing waarvoor je een AI-agent bouwt, is belangrijk om een betrouwbare agent te maken. We moeten AI-agents bouwen die informatie effectief beheren om complexe behoeften aan te pakken die verder gaan dan promptengineering.

In deze les bekijken we wat contextengineering is en welke rol het speelt bij het bouwen van AI-agents.

## Inleiding

In deze les behandelen we:

• **Wat contextengineering is** en waarom het verschilt van promptengineering.

• **Strategieën voor effectieve contextengineering**, waaronder hoe je informatie schrijft, selecteert, comprimeert en isoleert.

• **Veelvoorkomende contextproblemen** die je AI-agent kunnen ontsporen, en hoe je ze oplost.

## Leerdoelen

Na afloop van deze les weet je hoe je:

• **contextengineering definieert** en het onderscheidt van promptengineering.

• **de belangrijkste onderdelen van context identificeert** in toepassingen met grote taalmodellen (LLM) .

• **strategieën toepast om context te schrijven, selecteren, comprimeren en isoleren** om de prestaties van agents te verbeteren.

• **veelvoorkomende contextproblemen herkent** zoals vergiftiging, afleiding, verwarring en conflicten, en technieken toepast om deze tegen te gaan.

## Wat is contextengineering?

Voor AI-agents is context bepalend voor de planning van de acties die een AI-agent onderneemt. Contextengineering is de praktijk waarbij je ervoor zorgt dat de AI-agent over de juiste informatie beschikt om de volgende taakstap uit te voeren. Het contextvenster heeft een beperkte omvang. Daarom moeten we als bouwers van agents systemen en processen ontwikkelen om informatie aan het contextvenster toe te voegen, eruit te verwijderen en erin samen te vatten.

### Promptengineering versus contextengineering

Promptengineering richt zich op één vaste set instructies om AI-agents met een reeks regels effectief aan te sturen. Contextengineering gaat over het beheren van een dynamische verzameling informatie, waaronder de oorspronkelijke prompt, zodat de AI-agent op elk moment beschikt over wat hij nodig heeft. Het belangrijkste idee achter contextengineering is om dit proces herhaalbaar en betrouwbaar te maken.

### Soorten context

[![Soorten context](../../../translated_images/nl/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Het is belangrijk te onthouden dat context niet uit slechts één ding bestaat. De informatie die de AI-agent nodig heeft, kan uit allerlei verschillende bronnen komen. Het is aan ons om ervoor te zorgen dat de agent toegang heeft tot die bronnen:

De soorten context die een AI-agent mogelijk moet beheren, zijn onder meer:

• **Instructies:** Dit zijn als het ware de ‘regels’ van de agent: prompts, systeemberichten, few-shot-voorbeelden (die de AI laten zien hoe iets moet worden gedaan), en beschrijvingen van tools die hij kan gebruiken. Hier komen de aandachtspunten van promptengineering en contextengineering samen.

• **Kennis:** Dit omvat feiten, informatie die uit databases is opgehaald en langetermijngeheugens die de agent heeft opgebouwd. Hieronder valt ook de integratie van Retrieval Augmented Generation (RAG) als een agent toegang nodig heeft tot verschillende kennisbanken en databases.

• **Tools:** Dit zijn definities van externe functies, API's en MCP-servers die de agent kan aanroepen, samen met de feedback (resultaten) die hij krijgt door ze te gebruiken.

• **Gespreksgeschiedenis:** De voortdurende dialoog met een gebruiker. Naarmate de tijd verstrijkt, worden deze gesprekken langer en complexer, waardoor ze ruimte innemen in het contextvenster.

• **Gebruikersvoorkeuren:** Informatie die in de loop der tijd is verzameld over wat een gebruiker wel of niet prettig vindt. Deze informatie kan worden opgeslagen en geraadpleegd bij belangrijke beslissingen om de gebruiker te helpen.

## Strategieën voor effectieve contextengineering

### Planningsstrategieën

[![Aanbevolen werkwijzen voor contextengineering](../../../translated_images/nl/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Goede contextengineering begint met een goede planning. Met de volgende aanpak kun je gaan nadenken over hoe je contextengineering toepast:

1. **Duidelijke resultaten definiëren** - De resultaten van de taken die aan AI-agents worden toegewezen, moeten duidelijk zijn gedefinieerd. Beantwoord de vraag: ‘Hoe ziet de wereld eruit wanneer de AI-agent zijn taak heeft voltooid?’ Met andere woorden: welke verandering, informatie of reactie moet de gebruiker overhouden aan de interactie met de AI-agent?
2. **De context in kaart brengen** - Nadat je de resultaten van de AI-agent hebt gedefinieerd, moet je de vraag beantwoorden: ‘Welke informatie heeft de AI-agent nodig om deze taak uit te voeren?’ Zo kun je in kaart brengen waar die informatie zich bevindt.
3. **Contextpijplijnen maken** - Nu je weet waar de informatie zich bevindt, moet je de vraag beantwoorden: ‘Hoe krijgt de agent deze informatie?’ Dat kan op allerlei manieren, onder meer met RAG, MCP-servers en andere tools.

### Praktische strategieën

Plannen is belangrijk, maar zodra informatie het contextvenster van onze agent begint binnen te stromen, hebben we praktische strategieën nodig om die te beheren:

#### Context beheren

Sommige informatie wordt automatisch aan het contextvenster toegevoegd, maar contextengineering houdt in dat je deze informatie actiever beheert. Dat kan met behulp van een aantal strategieën:

 1. **Kladblok van de agent**
 Hiermee kan een AI-agent tijdens één sessie aantekeningen maken van relevante informatie over de huidige taken en interacties met de gebruiker. Dit moet buiten het contextvenster worden opgeslagen, in een bestand of runtime-object, dat de agent indien nodig later tijdens de sessie kan ophalen.

 2. **Geheugens**
 Kladblokken zijn handig om informatie buiten het contextvenster van één sessie te beheren. Met geheugens kunnen agents relevante informatie uit meerdere sessies opslaan en ophalen. Dit kan samenvattingen, gebruikersvoorkeuren en feedback voor toekomstige verbeteringen omvatten.

 3. **Context comprimeren**
  Wanneer het contextvenster groter wordt en de limiet nadert, kun je technieken zoals samenvatten en inkorten toepassen. Daarbij behoud je alleen de meest relevante informatie of verwijder je oudere berichten.
  
 4. **Multi-agentsystemen**
  Een multi-agentsysteem ontwikkelen is een vorm van contextengineering, omdat elke agent een eigen contextvenster heeft. Bij het bouwen van deze systemen moet ook worden gepland hoe die context wordt gedeeld en aan andere agents wordt doorgegeven.
  
 5. **Sandboxomgevingen**
  Als een agent code moet uitvoeren of grote hoeveelheden informatie in een document moet verwerken, kan het veel tokens kosten om de resultaten te verwerken. In plaats van dit allemaal in het contextvenster op te slaan, kan de agent een sandboxomgeving gebruiken om de code uit te voeren en alleen de resultaten en andere relevante informatie te lezen.
  
 6. **Runtime-statusobjecten**
   Dit doe je door informatiecontainers te maken voor situaties waarin de agent toegang tot bepaalde informatie nodig heeft. Bij een complexe taak kan een agent hiermee de resultaten van elke subtak stap voor stap opslaan, zodat de context alleen verbonden blijft met die specifieke subtak.

#### Context inspecteren

Nadat je een van deze strategieën hebt toegepast, is het nuttig om te controleren wat de volgende modelaanroep daadwerkelijk heeft ontvangen. Een nuttige vraag voor het opsporen van fouten is:

> Heeft de agent te veel context geladen, de verkeerde context geladen of benodigde context gemist?

Je hoeft geen ruwe prompts, tooluitvoer of geheugeninhoud te loggen om die vraag te beantwoorden. Geef in productie de voorkeur aan kleine registraties voor contextinspectie met aantallen, id's, hashes en beleidslabels:

- **Selectie:** Houd bij hoeveel kandidaatfragmenten, tools of geheugens zijn overwogen en geselecteerd, en welke regel of score ervoor zorgde dat de overige werden uitgefilterd.
- **Compressie:** Leg het bronbereik of de trace-id vast, de samenvattings-id, een geschat aantal tokens vóór en na compressie, en of de ruwe inhoud van de volgende aanroep is uitgesloten.
- **Isolatie:** Noteer welke subtak in een afzonderlijke agent, sessie of sandbox is uitgevoerd, welke begrensde samenvatting is teruggegeven en of grote tooluitvoer buiten de context van de bovenliggende agent is gebleven.
- **Geheugen en RAG:** Sla id's van opgehaalde documenten en geheugens, scores, geselecteerde id's en de status van redactie op in plaats van de volledige opgehaalde tekst.
- **Veiligheid en privacy:** Geef de voorkeur aan hashes, id's, tokenaantallen en beleidslabels boven gevoelige prompttekst, toolargumenten, toolresultaten of inhoud van gebruikersgeheugens.

Het doel is niet om meer context te bewaren. Het doel is voldoende bewijs achter te laten zodat een ontwikkelaar kan vaststellen welke contextstrategie is uitgevoerd en of die de volgende modelaanroep op de beoogde manier heeft veranderd.

### Voorbeeld van contextengineering

Stel dat we een AI-agent willen die **"een reis naar Parijs voor me boekt."**

• Een eenvoudige agent die alleen promptengineering gebruikt, zou bijvoorbeeld kunnen antwoorden: **"Oké, wanneer wil je naar Parijs gaan?**". De agent verwerkte alleen je directe vraag op het moment dat je die stelde.

• Een agent die de besproken strategieën voor contextengineering gebruikt, zou veel meer doen. Voordat hij antwoord geeft, zou het systeem bijvoorbeeld:

  ◦ **je agenda controleren** op beschikbare data (realtimegegevens ophalen).

 ◦ **eerdere reisvoorkeuren ophalen** (uit het langetermijngeheugen) zoals je voorkeursluchtvaartmaatschappij, budget of voorkeur voor rechtstreekse vluchten.

 ◦ **beschikbare tools identificeren** voor het boeken van vluchten en hotels.

- Een voorbeeld van een reactie zou dan zijn: ‘Hoi [Your Name]! Ik zie dat je de eerste week van oktober vrij bent. Zal ik zoeken naar rechtstreekse vluchten naar Parijs [Preferred Airline] binnen je gebruikelijke budget van [Budget]?’ Deze rijkere, contextbewuste reactie laat de kracht van contextengineering zien.

## Veelvoorkomende contextproblemen

### Contextvergiftiging

**Wat het is:** Wanneer een hallucinatie (onjuiste informatie die door de LLM is gegenereerd) of een fout in de context terechtkomt en er herhaaldelijk naar wordt verwezen, waardoor de agent onmogelijke doelen nastreeft of onzinnige strategieën ontwikkelt.

**Wat je kunt doen:** Implementeer **contextvalidatie** en **quarantaine**. Valideer informatie voordat deze aan het langetermijngeheugen wordt toegevoegd. Als mogelijke vergiftiging wordt vastgesteld, begin dan nieuwe contextthreads om te voorkomen dat de onjuiste informatie zich verspreidt.

**Voorbeeld: een reis boeken:** Je agent hallucineert een **rechtstreekse vlucht van een kleine regionale luchthaven naar een verre internationale stad** die helemaal geen internationale vluchten aanbiedt. Deze niet-bestaande vluchtinformatie wordt in de context opgeslagen. Wanneer je de agent later vraagt om te boeken, blijft hij proberen tickets voor deze onmogelijke route te vinden, wat tot herhaalde fouten leidt.

**Oplossing:** Voeg een stap toe die **controleert of de vlucht en route bestaan met behulp van een realtime-API** _voordat_ de vluchtinformatie aan de werkcontext van de agent wordt toegevoegd. Als de controle mislukt, wordt de onjuiste informatie in quarantaine geplaatst en niet verder gebruikt.

### Contextafleiding

**Wat het is:** Wanneer de context zo groot wordt dat het model te veel aandacht besteedt aan de opgebouwde geschiedenis, in plaats van gebruik te maken van wat het tijdens de training heeft geleerd. Dit leidt tot repetitieve of onbehulpzame acties. Modellen kunnen fouten gaan maken nog voordat het contextvenster vol is.

**Wat je kunt doen:** Gebruik **contextsamenvatting**. Comprimeer verzamelde informatie regelmatig tot kortere samenvattingen, waarbij belangrijke details behouden blijven en overbodige geschiedenis wordt verwijderd. Dit helpt de focus te ‘resetten’.

**Voorbeeld: een reis boeken:** Je hebt het al lange tijd over allerlei droomreisbestemmingen, waaronder een gedetailleerd verslag van je backpackreis van twee jaar geleden. Wanneer je uiteindelijk vraagt om **"een goedkope vlucht te zoeken voor** **volgende maand****,"** raakt de agent verstrikt in de oude, irrelevante details en blijft hij vragen stellen over je backpackuitrusting of eerdere reisplannen, waardoor je huidige verzoek wordt verwaarloosd.

**Oplossing:** Na een bepaald aantal beurten of wanneer de context te groot wordt, moet de agent **de meest recente en relevante delen van het gesprek samenvatten** — met de nadruk op je huidige reisdata en bestemming — en die beknopte samenvatting gebruiken voor de volgende LLM-aanroep, waarbij de minder relevante gespreksgeschiedenis wordt weggelaten.

### Contextverwarring

**Wat het is:** Wanneer onnodige context, vaak in de vorm van te veel beschikbare tools, ervoor zorgt dat het model slechte antwoorden geeft of irrelevante tools aanroept. Kleinere modellen zijn hier bijzonder gevoelig voor.

**Wat je kunt doen:** Implementeer **beheer van beschikbare tools** met behulp van RAG-technieken. Sla toolbeschrijvingen op in een vectordatabase en selecteer _alleen_ de meest relevante tools voor elke specifieke taak. Uit onderzoek blijkt dat het aantal geselecteerde tools het best onder de 30 kan blijven.

**Voorbeeld: een reis boeken:** Je agent heeft toegang tot tientallen tools: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, enzovoort. Je vraagt: **"Wat is de beste manier om je in Parijs te verplaatsen?"** Door het grote aantal tools raakt de agent in de war en probeert hij `book_flight` _in_ Parijs aan te roepen, of `rent_car` hoewel je de voorkeur geeft aan openbaar vervoer, omdat de toolbeschrijvingen elkaar mogelijk overlappen of de agent simpelweg niet kan bepalen welke tool het meest geschikt is.

**Oplossing:** Gebruik **RAG voor toolbeschrijvingen**. Wanneer je vraagt hoe je je in Parijs kunt verplaatsen, haalt het systeem dynamisch _alleen_ de meest relevante tools op, zoals `rent_car` of `public_transport_info` op basis van je vraag, en biedt het de LLM een gerichte selectie van tools aan.

### Contextconflict

**Wat het is:** Wanneer er tegenstrijdige informatie in de context staat, wat leidt tot inconsistente redeneringen of slechte eindantwoorden. Dit gebeurt vaak wanneer informatie in fasen binnenkomt en vroege, onjuiste aannames in de context blijven staan.

**Wat je kunt doen:** Gebruik **context opschonen** en **informatie uitbesteden**. Opschonen houdt in dat verouderde of tegenstrijdige informatie wordt verwijderd zodra nieuwe details binnenkomen. Door informatie uit te besteden, krijgt het model een aparte ‘kladblok’-werkruimte om informatie te verwerken zonder de hoofdcontext te overladen.

**Voorbeeld van een reisboeking:** Je vertelt je agent aanvankelijk: **"Ik wil economy class vliegen."** Later in het gesprek bedenk je je en zeg je: **"Eigenlijk wil ik voor deze reis businessclass vliegen."** Als beide instructies in de context blijven staan, kan de agent tegenstrijdige zoekresultaten krijgen of in de war raken over welke voorkeur voorrang heeft.

**Oplossing:** Implementeer **het opschonen van de context**. Wanneer een nieuwe instructie in tegenspraak is met een oude, wordt de oudere instructie uit de context verwijderd of expliciet overschreven. De agent kan ook een **kladblok** gebruiken om tegenstrijdige voorkeuren met elkaar te verzoenen voordat er een beslissing wordt genomen, zodat alleen de uiteindelijke, consistente instructie het handelen stuurt.

## Meer vragen over context-engineering?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan inloopspreekuren en antwoorden te krijgen op je vragen over AI-agents.
## Vorige les

[Agentische protocollen](../11-agentic-protocols/README.md)

## Volgende les

[Geheugen voor AI-agents](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->