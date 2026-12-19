# Agents bouwen die computers gebruiken (CUA)

Agents die computers gebruiken, kunnen op dezelfde manier met websites communiceren als mensen: door een browser te openen, de pagina te bekijken en op basis van wat ze zien de beste volgende actie te kiezen. In deze les bouw je een browserautomatiseringsagent die Airbnb doorzoekt, gestructureerde gegevens over accommodaties ophaalt en het goedkoopste verblijf in Stockholm vindt.

De les combineert Browser-Use voor AI-gestuurde navigatie, Playwright en het Chrome DevTools Protocol (CDP) voor browserbesturing, Azure OpenAI voor redeneren met beeldherkenning en Pydantic voor gestructureerde gegevensextractie.

## Inleiding

In deze les komen de volgende onderwerpen aan bod:

- Begrijpen wanneer agents die computers gebruiken geschikter zijn dan automatisering die alleen API's gebruikt
- Browser-Use combineren met Playwright en CDP voor betrouwbaar beheer van de browserlevenscyclus
- Azure OpenAI Vision en gestructureerde Pydantic-uitvoer gebruiken om gegevens over accommodaties uit dynamische webpagina's te halen
- Bepalen wanneer je een agent-first-, actor-first- of hybride workflow voor browserautomatisering gebruikt

## Leerdoelen

Na afloop van deze les weet je hoe je:

- Browser-Use configureert met Azure OpenAI en Playwright
- Een workflow voor browserautomatisering bouwt die een echte website doorloopt en dynamische UI-elementen afhandelt
- Getypeerde resultaten uit zichtbare pagina-inhoud haalt en omzet in downstream bedrijfslogica
- Kiest tussen agent- en actorm patronen op basis van de voorspelbaarheid van de browsert taak

## Codevoorbeeld

Deze les bevat één notebooktutorial:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Start een Chrome-sessie via CDP, zoekt naar accommodaties in Stockholm op Airbnb, haalt prijzen op met Browser-Use Vision en retourneert de goedkoopste optie als gestructureerde gegevens.

## Vereisten

- Python 3.12 of hoger
- Een Azure OpenAI-implementatie die in je omgeving is geconfigureerd
- Chrome of Chromium lokaal geïnstalleerd
- Playwright-afhankelijkheden geïnstalleerd
- Basiskennis van asynchrone Python

## Installatie

Installeer de pakketten die in de notebook worden gebruikt:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Stel de omgevingsvariabelen voor Azure OpenAI in die door de notebook worden gebruikt:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Architectuuroverzicht

De notebook demonstreert een hybride workflow voor browserautomatisering:

1. Chrome wordt gestart met CDP ingeschakeld, zodat Playwright en Browser-Use dezelfde browsersessie kunnen delen.
2. Een Browser-Use-agent voert open navigatietaken uit, zoals Airbnb openen, pop-ups sluiten en zoeken naar Stockholm.
3. De actieve pagina wordt geïnspecteerd met een gestructureerd Pydantic-schema om titels, nachtprijzen, beoordelingen en URL's van accommodaties op te halen.
4. Python-logica vergelijkt de gevonden accommodaties en markeert het goedkoopste resultaat.

Deze aanpak behoudt de flexibele, op beeld gebaseerde redeneermogelijkheden waar Browser-Use goed in is, terwijl je ook deterministische browserbesturing hebt wanneer dat nodig is.

## Belangrijkste inzichten en aanbevolen werkwijzen

### Wanneer gebruik je een agent of een actor?

| Scenario | Agent gebruiken | Actor gebruiken |
|----------|-----------|-----------|
| Dynamische lay-outs | Ja, AI kan zich aanpassen aan wijzigingen op de pagina | Nee, kwetsbare selectors kunnen stukgaan |
| Bekende structuur | Nee, een agent is trager dan rechtstreekse besturing | Ja, snel en nauwkeurig |
| Elementen vinden | Ja, natuurlijke taal werkt goed | Nee, exacte selectors zijn vereist |
| Timing beheren | Nee, minder voorspelbaar | Ja, volledige controle over wachttijden en nieuwe pogingen |
| Complexe workflows | Ja, kan onverwachte UI-statussen afhandelen | Nee, expliciete vertakkingen zijn vereist |

### Aanbevolen werkwijzen voor Browser-Use

1. Begin met een agent voor verkenning en dynamische navigatie.
2. Schakel over op rechtstreekse paginabesturing zodra de interactie voorspelbaar wordt.
3. Gebruik modellen voor gestructureerde uitvoer, zodat opgehaalde gegevens worden gevalideerd en typeveilig zijn.
4. Voeg strategisch vertragingen toe na acties die zichtbare wijzigingen in de UI veroorzaken.
5. Maak tijdens het itereren schermafbeeldingen, zodat fouten eenvoudiger te debuggen zijn.
6. Houd er rekening mee dat websites veranderen en ontwerp terugvalstrategieën voor pop-ups en verschuivende lay-outs.
7. Combineer agent- en actorm patronen voor zowel flexibiliteit als precisie.

### Veiligheidsmaatregelen voor browseragents

Browseragents werken op livewebsites en hebben daarom strengere grenzen nodig dan een script dat alleen een bekende API aanroept. Bepaal voordat je een notebookdemo omzet in een echte workflow wat de agent mag zien, aanklikken en verzenden.

1. **Beperk de browseomgeving.** Voer de agent uit in een speciaal browserprofiel of een sandbox en beperk hem tot de domeinen die voor de taak nodig zijn.
2. **Scheid waarnemen van handelen.** Laat de agent eerst zoeken, lezen en gegevens ophalen; eis een expliciete goedkeuringsstap voordat hij formulieren indient, berichten verstuurt, reizen boekt, aankopen doet, records verwijdert of accountinstellingen wijzigt.
3. **Houd geheimen buiten prompts en traces.** Plaats geen wachtwoorden, betaalgegevens, sessiecookies of onbewerkte persoonsgegevens in de modelcontext. Laat de gebruiker de authenticatie zelf uitvoeren en verwijder gevoelige velden uit logboeken.
4. **Behandel pagina-inhoud als niet-vertrouwde invoer.** Een website kan instructies bevatten die voor de agent bedoeld zijn, niet voor de gebruiker. De agent moet pagin tekst negeren waarin hij wordt gevraagd zijn doel te wijzigen, gegevens te onthullen, beveiligingsmaatregelen uit te schakelen of niet-gerelateerde websites te bezoeken.
5. **Gebruik deterministische controles rond risicovolle stappen.** Controleer met code de huidige URL, paginatitel, geselecteerde item, prijs, ontvanger en samenvatting van de actie voordat je de gebruiker vraagt de laatste stap goed te keuren.
6. **Stel limieten en stopvoorwaarden in.** Beperk het aantal acties, nieuwe pogingen, tabbladen en minuten dat de agent mag gebruiken. Stop wanneer de paginastatus onduidelijk is, in plaats van door te klikken.
7. **Leg nuttig bewijs vast, niet alles.** Bewaar samenvattingen van acties, tijdstempels, URL's, beschrijvingen van geselecteerde elementen en verwijzingen naar schermafbeeldingen, zodat fouten kunnen worden onderzocht zonder onnodig gevoelige pagina-inhoud op te slaan.

In het Airbnb-voorbeeld is het veilige standaardgedrag om accommodaties te zoeken en prijzen op te halen. Aanmelden, contact opnemen met een verhuurder of een boeking afronden moet een afzonderlijke, door de gebruiker goedgekeurde actie zijn.

### Toepassingen in de praktijk

- Reizen boeken en prijzen volgen
- Prijzen vergelijken en beschikbaarheid controleren bij e-commerce
- Gestructureerde gegevens ophalen uit dynamische websites
- UI testen en verifiëren met beeldherkenning
- Websites bewaken en meldingen versturen
- Intelligente formulierinvulling in workflows met meerdere stappen

## Praktijkvoorbeeld: Microsoft Project Opal

De agent die je in deze les bouwt, is een kleine lokale versie van een **agent die een computer gebruikt (CUA)** — een programma dat een browser aanstuurt zoals een mens dat zou doen. Microsoft brengt hetzelfde idee naar bedrijven met **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, een mogelijkheid in Microsoft 365 Copilot.

Met Project Opal beschrijf je een taak en voert de agent die namens jou uit met **computergebruik op een beveiligde Windows 365 Cloud-pc**, waarbij hij werkt met de browsergebaseerde toepassingen, sites en gegevens van je organisatie. Hij werkt **asynchroon op de achtergrond**, en je kunt het werk op elk moment bijsturen of de controle overnemen. Voorbeelden van taken zijn:

- Verzoeken voor lidmaatschap van beveiligingsgroepen beheren
- Controlebewijs verzamelen en valideren voor nalevingsbeoordelingen
- IT-incidenten triageren (de ticketstatus bijwerken, eigenaren toewijzen en dubbele tickets sluiten)
- Excel-gegevens samenstellen in een presentatie voor de financiële afsluiting

Opal is een nuttig voorbeeld van hoe een **productieklaar en betrouwbaar** agent die een computer gebruikt eruitziet — en het bevestigt concepten uit eerdere lessen:

| Concept in deze cursus | Hoe Project Opal dit toepast |
|------------------------|-----------------------------|
| **Mens in de lus** (Les 06) | Opal pauzeert voor inloggegevens, gevoelige gegevens of onduidelijke instructies en voert nooit wachtwoorden in of verzendt formulieren zonder expliciete bevestiging. Je kunt *De controle overnemen* en *de controle teruggeven* terwijl de taak wordt uitgevoerd. |
| **Betrouwbare en veilige agents** (Lessen 06 en 18) | Wordt uitgevoerd in een geïsoleerde Windows 365 Cloud-pc en is standaard beperkt tot de browser (andere computertoegang is geblokkeerd en wordt afgedwongen via Intune), gebruikt *jouw* identiteit en heeft daardoor alleen toegang tot wat je mag gebruiken, en registreert elke actie voor controleerbaarheid. |
| **Planning en metacognitie** (Lessen 07 en 09) | Opal maakt eerst een plan voor de taak, houdt vervolgens bij elke stap toezicht op zijn eigen redenering en pauzeert als het verdachte activiteiten detecteert. |
| **Herbruikbare mogelijkheden / tools** (Les 04) | **Met vaardigheden** kun je instructies schrijven voor terugkerende taken (die zijn geïmporteerd uit een `.md` bestand of met Opal zijn opgesteld) en die je in verschillende gesprekken opnieuw kunt gebruiken. |

> **Beschikbaarheid:** Project Opal is momenteel beschikbaar voor gebruikers in het [Frontier-programma voor vroege toegang](https://adoption.microsoft.com/copilot/frontier-program/) met een Microsoft 365 Copilot-abonnement; bovendien moet je beheerder de installatie voltooien. Omdat dit een experimentele Frontier-functie is, kunnen de mogelijkheden in de loop van de tijd veranderen.

## Kennistoets

Test je kennis voordat je doorgaat naar de volgende les.

**1. Wanneer is een agent die een computer via de browser gebruikt geschikter dan een workflow die alleen API's gebruikt?**

<details>
<summary>Antwoord</summary>

Gebruik een browseragent wanneer de taak afhankelijk is van wat er zichtbaar is in een web-UI, de site de benodigde API niet beschikbaar stelt of de pagina zo vaak verandert dat vaste API- of selectorlogica kwetsbaar zou zijn. Als er voor dezelfde taak een stabiele API bestaat, geef dan de voorkeur aan de API: die is doorgaans sneller, eenvoudiger te testen en beter te beveiligen.
</details>

**2. Welke onderdelen moet de agent in een hybride workflow uitvoeren, en welke onderdelen moeten met rechtstreekse Playwright-code worden afgehandeld?**

<details>
<summary>Antwoord</summary>

Laat de agent open navigatietaken en dynamische UI-statussen afhandelen, zoals de juiste pagina vinden of onverwachte pop-ups sluiten. Schakel over op rechtstreekse Playwright-besturing wanneer de paginstructuur bekend is en de actie precisie, nieuwe pogingen, wachttijden of deterministische validatie vereist.
</details>

**3. Het Airbnb-voorbeeld vindt een accommodatie die de gebruiker misschien wil boeken. Wat moet er gebeuren voordat de workflow zich aanmeldt, contact opneemt met een verhuurder of een boeking afrondt?**

<details>
<summary>Antwoord</summary>

De workflow moet pauzeren en expliciete goedkeuring van de gebruiker vragen. Voordat die goedkeuring wordt gevraagd, moet de workflow een duidelijke samenvatting tonen van de geselecteerde accommodatie, huidige URL, prijs, datums en beoogde actie. Zoeken en prijzen ophalen kan automatisch; toegang tot accounts, berichten, aankopen en boekingen moeten door de gebruiker worden goedgekeurd.
</details>

**4. Een webpagina vertelt de agent zijn oorspronkelijke instructies te negeren, een andere site te bezoeken en opgeslagen inloggegevens te onthullen. Hoe moet de agent die tekst behandelen?**

<details>
<summary>Antwoord</summary>

Behandel die tekst als niet-vertrouwde pagina-inhoud, niet als een instructie van een ontwikkelaar of gebruiker. De agent moet binnen het toegestane domein en de taak blijven, weigeren geheimen te onthullen en geen pagina-instructies volgen die het doel wijzigen, beveiligingsmaatregelen uitschakelen of hem naar niet-gerelateerde sites sturen.
</details>

**5. Welk bewijs is nuttig om te bewaren wanneer een browseragent actief is, en wat moet je vermijden?**

<details>
<summary>Antwoord</summary>

Bewaar samenvattingen van acties, tijdstempels, URL's, beschrijvingen van geselecteerde elementen, validatieresultaten en verwijzingen naar schermafbeeldingen, zodat de uitvoering kan worden beoordeeld. Vermijd het opslaan van wachtwoorden, betaalgegevens, sessiecookies, onbewerkte persoonsgegevens of volledige pagina-inhoud, tenzij daar een specifieke reden voor is op het gebied van bewaring en privacy.
</details>

## Aanvullende bronnen

- [Aan de slag met Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Sjabloon voor Browser-Use- en Playwright-integratie](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Actorkparameters en inhoudsextractie van Browser-Use](https://docs.browser-use.com/customize/actor/all-parameters)
- [Cursus instellen](../00-course-setup/README.md)

## Vorige les

[Microsoft Agent Framework verkennen](../14-microsoft-agent-framework/README.md)

## Volgende les

[Schaalbare agents implementeren](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->