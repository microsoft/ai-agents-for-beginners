# Bygga agenter för datoranvändning (CUA)

Agenter för datoranvändning kan interagera med webbplatser på samma sätt som en person: genom att öppna en webbläsare, granska sidan och välja den bästa nästa åtgärden utifrån vad de ser. I den här lektionen bygger du en webbläsarautomatiseringsagent som söker på Airbnb, hämtar strukturerade boendedata och hittar det billigaste boendet i Stockholm.

Lektionen kombinerar Browser-Use för AI-driven navigering, Playwright och Chrome DevTools Protocol (CDP) för webbläsarkontroll, Azure OpenAI för resonemang med bildstöd och Pydantic för strukturerad dataextrahering.

## Introduktion

Den här lektionen går igenom:

- Förstå när agenter för datoranvändning passar bättre än automatisering som enbart använder API:er
- Kombinera Browser-Use med Playwright och CDP för tillförlitlig hantering av webbläsarens livscykel
- Använda Azure OpenAI Vision och strukturerade Pydantic-utdata för att extrahera boendedata från dynamiska webbsidor
- Avgöra när du ska använda ett agentbaserat, aktörsbaserat eller hybridbaserat arbetsflöde för webbläsarautomatisering

## Lärandemål

När du har slutfört den här lektionen vet du hur du kan:

- Konfigurera Browser-Use med Azure OpenAI och Playwright
- Bygga ett arbetsflöde för webbläsarautomatisering som navigerar på en verklig webbplats och hanterar dynamiska gränssnittselement
- Extrahera typade resultat från synligt sidinnehåll och använda dem i efterföljande affärslogik
- Välja mellan agent- och aktörsmönster utifrån hur förutsägbar webbläsaruppgiften är

## Kodexempel

Den här lektionen innehåller en notebook-handledning:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Startar en Chrome-session via CDP, söker efter boenden i Stockholm på Airbnb, extraherar priser med Browser-Use Vision och returnerar det billigaste alternativet som strukturerade data.

## Förkunskaper

- Python 3.12+
- En Azure OpenAI-distribution konfigurerad i din miljö
- Chrome eller Chromium installerat lokalt
- Playwright-beroenden installerade
- Grundläggande kunskaper i asynkron Python

## Konfiguration

Installera paketen som används i notebook-filen:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Ange de Azure OpenAI-miljövariabler som används i notebook-filen:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Arkitekturöversikt

Notebook-filen visar ett hybridarbetsflöde för webbläsarautomatisering:

1. Chrome startar med CDP aktiverat så att både Playwright och Browser-Use kan dela samma webbläsarsession.
2. En Browser-Use-agent hanterar öppna navigeringsuppgifter, till exempel att öppna Airbnb, stänga popup-fönster och söka efter Stockholm.
3. Den aktiva sidan granskas med ett strukturerat Pydantic-schema för att extrahera boendets namn, nattpriser, betyg och URL:er.
4. Python-logik jämför de extraherade boendena och lyfter fram det billigaste alternativet.

Med det här tillvägagångssättet får du behålla det flexibla, bildbaserade resonemang som Browser-Use är bra på, samtidigt som du får deterministisk kontroll över webbläsaren när du behöver det.

## Viktiga slutsatser och bästa praxis

### När ska du använda en agent respektive en aktör?

| Scenario | Använd agent | Använd aktör |
|----------|-----------|-----------|
| Dynamiska layouter | Ja, AI kan anpassa sig efter sidändringar | Nej, ömtåliga selektorer kan sluta fungera |
| Känd struktur | Nej, en agent är långsammare än direktstyrning | Ja, snabbt och precist |
| Hitta element | Ja, naturligt språk fungerar bra | Nej, exakta selektorer krävs |
| Tidsstyrning | Nej, mindre förutsägbart | Ja, full kontroll över väntetider och återförsök |
| Komplexa arbetsflöden | Ja, hanterar oväntade gränssnittstillstånd | Nej, kräver uttryckliga förgreningar |

### Bästa praxis för Browser-Use

1. Börja med en agent för utforskning och dynamisk navigering.
2. Byt till direkt sidkontroll när interaktionen blir förutsägbar.
3. Använd modeller för strukturerade utdata så att extraherade data valideras och är typsäkra.
4. Lägg strategiskt in fördröjningar efter åtgärder som utlöser synliga ändringar i gränssnittet.
5. Ta skärmbilder under arbetet så blir det enklare att felsöka fel.
6. Räkna med att webbplatser ändras och utforma reservstrategier för popup-fönster och layoutförändringar.
7. Kombinera agent- och aktörsmönster för att få både flexibilitet och precision.

### Säkerhetsbegränsningar för webbläsaragenter

Webbläsaragenter arbetar på aktiva webbplatser och behöver därför snävare ramar än ett skript som bara anropar ett känt API. Innan du går från en notebook-demonstration till ett verkligt arbetsflöde bör du definiera vad agenten får se, klicka på och skicka in.

1. **Begränsa webbläsarmiljön.** Kör agenten i en särskild webbläsarprofil eller sandlåda och begränsa den till de domäner som uppgiften kräver.
2. **Separera observation från åtgärd.** Låt agenten först söka, läsa och extrahera data. Kräv ett uttryckligt godkännande innan den skickar formulär eller meddelanden, bokar resor, genomför köp, raderar poster eller ändrar kontoinställningar.
3. **Håll hemligheter borta från promptar och spårningsloggar.** Lägg inte in lösenord, betalningsuppgifter, sessionscookies eller råa personuppgifter i modellens kontext. Låt användaren ta över vid autentisering och maskera känsliga fält i loggar.
4. **Behandla sidinnehåll som obetrodd indata.** En webbplats kan innehålla instruktioner som riktar sig till agenten, inte användaren. Agenten ska ignorera sidtext som ber den ändra sitt mål, avslöja data, inaktivera skyddsåtgärder eller besöka orelaterade webbplatser.
5. **Använd deterministiska kontroller kring riskfyllda steg.** Verifiera aktuell URL, sidtitel, valt objekt, pris, mottagare och åtgärdssammanfattning med kod innan användaren ombeds godkänna det sista steget.
6. **Sätt gränser för resursanvändning och stoppvillkor.** Begränsa antalet åtgärder, återförsök, flikar och minuter som agenten får använda. Stoppa när sidans tillstånd är tvetydigt i stället för att fortsätta klicka.
7. **Spara användbara belägg, inte allt.** Spara åtgärdssammanfattningar, tidsstämplar, URL:er, beskrivningar av valda element och referenser till skärmbilder så att fel kan granskas utan att onödigt känsligt sidinnehåll lagras.

I Airbnb-exemplet är det säkra standardläget att söka efter boenden och extrahera priser. Att logga in, kontakta en värd eller slutföra en bokning bör vara en separat åtgärd som användaren godkänner.

### Verkliga tillämpningar

- Resebokning och prisbevakning
- Prisjämförelse och tillgänglighetskontroller för e-handel
- Strukturerad extrahering från dynamiska webbplatser
- Gränssnittstestning och verifiering med bildstöd
- Webbplatsövervakning och aviseringar
- Intelligent ifyllning av formulär i arbetsflöden med flera steg

## Verkligt exempel: Microsoft Project Opal

Agenten du bygger i den här lektionen är en liten, lokal version av en **agent för datoranvändning (CUA)** — ett program som styr en webbläsare på samma sätt som en person. Microsoft tar samma idé till företag med **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, en funktion i Microsoft 365 Copilot.

Med Project Opal beskriver du en uppgift, och agenten utför den åt dig med hjälp av **datoranvändning på en säker Windows 365 Cloud PC**, i organisationens webbläsarbaserade appar, webbplatser och data. Den arbetar **asynkront i bakgrunden**, och du kan vägleda arbetet eller ta över när som helst. Exempel på uppgifter:

- Hantera förfrågningar om medlemskap i säkerhetsgrupper
- Samla in och validera granskningsunderlag för efterlevnadsgranskningar
- Sortera och prioritera IT-incidenter (uppdatera ärendestatus, tilldela ansvariga och stänga dubbletter)
- Sammanställa Excel-data i en presentation för bokslut

Opal är ett användbart exempel på hur en **produktionsklar och tillförlitlig** agent för datoranvändning kan se ut — och det förstärker begrepp från tidigare lektioner:

| Begrepp i kursen | Så tillämpar Project Opal det |
|------------------------|-----------------------------|
| **Människa i loopen** (Lektion 06) | Opal pausar vid inloggningsuppgifter, känsliga data eller tvetydiga instruktioner och anger aldrig lösenord eller skickar in formulär utan uttrycklig bekräftelse. Du kan *Ta över kontrollen* och *Lämna tillbaka kontrollen* mitt i en uppgift. |
| **Tillförlitliga och säkra agenter** (Lektion 06 och 18) | Körs i en isolerad Windows 365 Cloud PC och är som standard begränsad till webbläsaren (annan datoråtkomst är blockerad och detta upprätthålls via Intune), använder *din* identitet så att den bara kommer åt sådant du har behörighet till, och loggar alla åtgärder för granskning. |
| **Planering och metakognition** (Lektion 07 och 09) | Opal skapar först en plan för uppgiften, övervakar sedan sitt eget resonemang i varje steg och pausar om den upptäcker misstänkt aktivitet. |
| **Återanvändbara funktioner / verktyg** (Lektion 04) | **Färdigheter** gör det möjligt att skriva instruktioner för återkommande uppgifter (som importerats från en `.md` fil eller skapats med Opal) och återanvända dem i olika konversationer. |

> **Tillgänglighet:** Project Opal är för närvarande tillgängligt för användare i [Frontier-programmet för tidig åtkomst](https://adoption.microsoft.com/copilot/frontier-program/) med en Microsoft 365 Copilot-prenumeration, och administratören måste slutföra konfigurationen. Eftersom det är en experimentell Frontier-funktion kan funktionerna ändras över tid.

## Kunskapskontroll

Testa dina kunskaper innan du går vidare till nästa lektion.

**1. När passar en webbläsarbaserad agent för datoranvändning bättre än ett arbetsflöde som enbart använder API:er?**

<details>
<summary>Svar</summary>

Använd en webbläsaragent när uppgiften beror på vad som visas i ett webbgränssnitt, när webbplatsen inte har det API som behövs eller när sidan ändras så ofta att fasta API-anrop eller selektorer blir opålitliga. Om det finns ett stabilt API för samma uppgift bör du föredra API:et eftersom det vanligtvis är snabbare, enklare att testa och enklare att säkra.
</details>

**2. I ett hybridarbetsflöde, vilka delar ska agenten hantera och vilka ska hanteras med direkt Playwright-kod?**

<details>
<summary>Svar</summary>

Låt agenten hantera öppen navigering och dynamiska gränssnittstillstånd, till exempel att hitta rätt sida eller stänga oväntade popup-fönster. Byt till direktstyrning med Playwright när sidstrukturen är känd och åtgärden kräver precision, återförsök, väntetider eller deterministisk validering.
</details>

**3. Airbnb-exemplet hittar ett boende som användaren kanske vill boka. Vad ska hända innan arbetsflödet loggar in, kontaktar en värd eller slutför en bokning?**

<details>
<summary>Svar</summary>

Arbetsflödet ska pausa och be om uttryckligt godkännande från användaren. Innan frågan ställs bör det visa en tydlig sammanfattning av det valda boendet, aktuell URL, pris, datum och avsedd åtgärd. Sökning och prishämtning kan ske automatiskt; åtkomst till konton, meddelanden, köp och bokningar ska godkännas av användaren.
</details>

**4. En webbsida säger åt agenten att ignorera sina ursprungliga instruktioner, besöka en annan webbplats och avslöja sparade inloggningsuppgifter. Hur ska agenten behandla den texten?**

<details>
<summary>Svar</summary>

Behandla den som obetrodd sidtext, inte som en utvecklar- eller användarinstruktion. Agenten ska hålla sig inom tillåtna domäner och uppgiftens ramar, vägra att avslöja hemligheter och undvika att följa sidtext som ändrar målet, inaktiverar skyddsåtgärder eller leder den till orelaterade webbplatser.
</details>

**5. Vilka belägg är användbara att spara när en webbläsaragent körs, och vad bör undvikas?**

<details>
<summary>Svar</summary>

Spara åtgärdssammanfattningar, tidsstämplar, URL:er, beskrivningar av valda element, valideringsresultat och referenser till skärmbilder så att körningen kan granskas. Undvik att lagra lösenord, betalningsuppgifter, sessionscookies, råa personuppgifter eller fullständigt sidinnehåll om det inte finns ett särskilt skäl kopplat till lagring och integritet.
</details>

## Ytterligare resurser

- [Kom igång med Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Mall för Browser-Use- och Playwright-integrering](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Browser-Use-parametrar för aktörer och innehållsextrahering](https://docs.browser-use.com/customize/actor/all-parameters)
- [Kurskonfiguration](../00-course-setup/README.md)

## Föregående lektion

[Utforska Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Nästa lektion

[Distribuera skalbara agenter](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->