[![Så utformar du bra AI-agenter](../../../translated_images/sv/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_
# Principer för agentisk AI-design

## Introduktion

Det finns många sätt att tänka kring hur man bygger agentiska AI-system. Eftersom tvetydighet är en egenskap, inte ett fel, i generativ AI-design kan det ibland vara svårt för ingenjörer att veta var de ska börja. Vi har tagit fram en uppsättning människocentrerade UX-designprinciper som hjälper utvecklare att bygga kundcentrerade agentiska system som löser verksamhetens behov. De här designprinciperna är inte en föreskrivande arkitektur, utan snarare en utgångspunkt för team som definierar och utvecklar agentupplevelser.

I allmänhet bör agenter:

- Utöka och förstärka människors förmågor (till exempel brainstorming, problemlösning, automatisering och liknande.)
- Täppa till kunskapsluckor (hjälpa mig att snabbt sätta mig in i kunskapsområden, översättning och liknande.)
- Underlätta och stödja samarbete på de sätt som vi föredrar att arbeta med andra
- Hjälpa oss att bli bättre versioner av oss själva (till exempel livscoach/uppgiftsledare, som hjälper oss att lära oss känsloreglering och mindfulness, bygga motståndskraft och liknande.)

## Det här går lektionen igenom

- Vad är principerna för agentisk design?
- Vilka riktlinjer bör följas när dessa designprinciper tillämpas?
- Vilka exempel finns på hur designprinciperna kan användas?

## Lärandemål

När du har slutfört den här lektionen kommer du att kunna:

1. Förklara vad principerna för agentisk design är
2. Förklara riktlinjerna för hur principerna för agentisk design används
3. Förstå hur man bygger en agent med hjälp av principerna för agentisk design

## Principerna för agentisk design

![Principer för agentisk design](../../../translated_images/sv/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (Utrymme)

Det här är miljön där agenten arbetar. Dessa principer vägleder hur vi utformar agenter för användning i fysiska och digitala världar.

- **Koppla samman, inte slå ihop** – hjälper människor att få kontakt med andra människor, evenemang och användbar kunskap för att möjliggöra samarbete och kontakt.
- Agenter hjälper till att koppla samman evenemang, kunskap och människor.
- Agenter för människor närmare varandra. De är inte utformade för att ersätta eller förringa människor.
- **Lättillgänglig men ibland osynlig** – agenten arbetar till största delen i bakgrunden och ger oss bara en knuff när det är relevant och lämpligt.
  - Agenten är lätt att hitta och tillgänglig för behöriga användare på alla enheter och plattformar.
  - Agenten stöder multimodala indata och utdata (ljud, röst, text och liknande.).
  - Agenten kan sömlöst växla mellan förgrund och bakgrund, och mellan proaktivt och reaktivt beteende, utifrån hur den uppfattar användarens behov.
  - Agenten kan arbeta osynligt, samtidigt som dess processer i bakgrunden och samarbete med andra agenter är transparenta för användaren och kan styras av denne.

### Agent (Tid)

Det här beskriver hur agenten arbetar över tid. Dessa principer vägleder hur vi utformar agenter som samverkar med det förflutna, nuet och framtiden.

- **Dåtid**: Återblick på historik som omfattar både tillstånd och sammanhang.
  - Agenten ger mer relevanta resultat genom att analysera rikare historiska data, inte bara händelsen, personerna eller tillstånden.
  - Agenten skapar kopplingar till tidigare händelser och reflekterar aktivt över minnen för att hantera aktuella situationer.
- **Nutid**: Ge en knuff snarare än en avisering.
  - Agenten har ett helhetsperspektiv på samspel med människor. När något händer går agenten längre än en statisk avisering eller annan statisk formalitet. Agenten kan förenkla flöden eller dynamiskt skapa signaler som riktar användarens uppmärksamhet vid rätt tillfälle.
  - Agenten levererar information utifrån den omgivande kontexten och sociala och kulturella förändringar, anpassad efter användarens avsikt.
  - Agentinteraktionen kan ske gradvis och utvecklas/och bli mer komplex för att stärka användarna på lång sikt.
- **Framtid**: Anpassas och utvecklas.
  - Agenten anpassas till olika enheter, plattformar och modaliteter.
  - Agenten anpassas efter användarbeteende och tillgänglighetsbehov och kan anpassas fritt.
  - Agenten formas av och utvecklas genom kontinuerlig användarinteraktion.

### Agent (Kärna)

Det här är de viktigaste delarna i kärnan av en agents design.

- **Omfamna osäkerhet men skapa tillit**.
  - En viss grad av osäkerhet hos agenten är förväntad. Osäkerhet är en viktig del av agentdesign.
  - Tillit och transparens är grundläggande delar av agentdesign.
  - Människor styr när agenten är på/och av, och agentens status är alltid tydligt synlig.

## Riktlinjer för att tillämpa principerna

Följ de här riktlinjerna när du använder de föregående designprinciperna:

1. **Transparens**: Informera användaren om att AI används, hur den fungerar (inklusive tidigare åtgärder), och hur användaren kan ge feedback och ändra systemet.
2. **Kontroll**: Gör det möjligt för användaren att anpassa systemet, ange preferenser och personanpassa det samt ha kontroll över systemet och dess egenskaper (inklusive möjligheten att glömma).
3. **Konsekvens**: Sträva efter konsekventa multimodala upplevelser på olika enheter och slutpunkter. Använd välbekanta UI-/och UX-element där det är möjligt (till exempel en mikrofonikon för röstinteraktion) och minska kundens kognitiva belastning så mycket som möjligt (till exempel genom kortfattade svar, visuella hjälpmedel och innehåll av typen ”Läs mer”).

## Så utformar du en reseagent med hjälp av principerna och riktlinjerna

Tänk dig att du utformar en reseagent. Så här kan du tänka kring hur designprinciperna och riktlinjerna kan användas:

1. **Transparens** – Berätta för användaren att reseagenten är en AI-driven agent. Ge grundläggande instruktioner om hur man kommer igång (till exempel ett ”Hej”-meddelande och exempel på uppmaningar). Dokumentera detta tydligt på produktsidan. Visa en lista över uppmaningar som användaren har använt tidigare. Förklara tydligt hur användaren kan ge feedback (tummen upp och ned, knappen Skicka feedback och liknande). Förklara tydligt om agenten har användnings- eller ämnesbegränsningar.
2. **Kontroll** – Se till att det är tydligt hur användaren kan ändra agenten efter att den har skapats, till exempel med systemprompten. Låt användaren välja hur utförlig agenten ska vara, vilken skrivstil den ska använda och vilka förbehåll som gäller för ämnen den inte bör ta upp. Låt användaren visa och radera eventuella tillhörande filer eller data, uppmaningar och tidigare konversationer.
3. **Konsekvens** – Se till att ikonerna för att dela en uppmaning, lägga till en fil eller ett foto och tagga någon eller något är standardiserade och igenkännbara. Använd gem-ikonen för att visa filuppladdning/och delning med agenten, och en bildikon för att visa uppladdning av grafik.

## Exempelkod

Använd samma CLI-inloggning, Foundry-projekt och modelldistribution som i lektion 01 och 02. Om ett autentiseringsfel uppstår kontrollerar du [klientorganisation, prenumeration och projekttilldelning](../00-course-setup/README.md#verify-your-setup) innan du byter konto.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Har du fler frågor om designmönster för agentisk AI?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.

## Ytterligare resurser

- <a href="https://openai.com" target="_blank">Metoder för styrning av agentiska AI-system | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">HAX Toolkit Project – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Verktygslåda för ansvarsfull AI</a>

## Föregående lektion

[Utforska agentramverk](../02-explore-agentic-frameworks/README.md)

## Nästa lektion

[Designmönster för verktygsanvändning](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->