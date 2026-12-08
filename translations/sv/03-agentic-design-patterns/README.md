[![Så utformar du bra AI-agenter](../../../translated_images/sv/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_
# Designprinciper för AI-agenter

## Introduktion

Det finns många sätt att tänka kring hur man bygger agentbaserade AI-system. Eftersom tvetydighet är en egenskap och inte ett fel i designen av generativ AI, kan det ibland vara svårt för ingenjörer att veta var de ens ska börja. Vi har tagit fram en uppsättning människocentrerade UX-designprinciper för att hjälpa utvecklare bygga kundcentrerade agentsystem som löser företagens behov. Dessa designprinciper är inte en föreskrivande arkitektur, utan snarare en utgångspunkt för team som definierar och utformar agentupplevelser.

I allmänhet bör agenter:

- Utöka och skala upp människors förmågor (brainstorming, problemlösning, automatisering osv.)
- Fylla kunskapsluckor (hjälpa mig att snabbt sätta mig in i kunskapsområden, översättning osv.)
- Underlätta och stödja samarbete på de sätt som vi som individer föredrar att arbeta med andra
- Hjälpa oss att bli bättre versioner av oss själva (t.ex. livscoach/uppgiftsledare, hjälpa oss att lära oss färdigheter inom känsloreglering och medveten närvaro, bygga upp motståndskraft osv.)

## Det här tar lektionen upp

- Vad designprinciperna för AI-agenter är
- Vilka riktlinjer man bör följa när man tillämpar dessa designprinciper
- Exempel på hur designprinciperna kan användas

## Lärandemål

När du har slutfört den här lektionen kan du:

1. Förklara vad designprinciperna för AI-agenter är
2. Förklara riktlinjerna för hur designprinciperna för AI-agenter ska användas
3. Förstå hur man bygger en agent med hjälp av designprinciperna för AI-agenter

## Designprinciperna för AI-agenter

![Designprinciper för AI-agenter](../../../translated_images/sv/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (utrymme)

Detta är den miljö där agenten verkar. Dessa principer vägleder hur vi utformar agenter för interaktion i fysiska och digitala världar.

- **Koppla samman, inte isolera** – hjälp till att koppla samman människor med andra människor, evenemang och handlingsbar kunskap för att möjliggöra samarbete och kontakt.
- Agenter hjälper till att koppla samman evenemang, kunskap och människor.
- Agenter för människor närmare varandra. De är inte utformade för att ersätta eller förringa människor.
- **Lättillgänglig men ibland osynlig** – agenten verkar till stor del i bakgrunden och ger oss bara en diskret påminnelse när det är relevant och lämpligt.
  - Agenten är enkel att hitta och tillgänglig för behöriga användare på alla enheter och plattformar.
  - Agenten stöder multimodala indata och utdata (ljud, tal, text osv.).
  - Agenten kan sömlöst växla mellan förgrund och bakgrund samt mellan proaktiv och reaktiv drift, beroende på hur den uppfattar användarens behov.
  - Agenten kan verka osynligt, men dess bakgrundsprocesser och samarbete med andra agenter är transparenta för och styrbara av användaren.

### Agent (tid)

Detta handlar om hur agenten verkar över tid. Dessa principer vägleder hur vi utformar agenter som samverkar med det förflutna, nuet och framtiden.

- **Dåtid**: Reflektera över historiken, som omfattar både tillstånd och kontext.
  - Agenten ger mer relevanta resultat baserade på analys av mer omfattande historiska data, inte bara händelsen, personerna eller tillstånden.
  - Agenten kopplar samman tidigare händelser och reflekterar aktivt över minnen för att hantera aktuella situationer.
- **Nutid**: Ge diskreta påminnelser snarare än aviseringar.
  - Agenten använder ett helhetsperspektiv på interaktion med människor. När något händer nöjer sig agenten inte med en statisk avisering eller någon annan statisk formalitet. Agenten kan förenkla flöden eller dynamiskt skapa signaler som riktar användarens uppmärksamhet vid rätt tillfälle.
  - Agenten levererar information utifrån den omgivande kontexten, sociala och kulturella förändringar samt användarens avsikt.
  - Interaktionen med agenten kan ske gradvis och utvecklas i komplexitet för att stärka användarna på lång sikt.
- **Framtid**: Anpassa sig och utvecklas.
  - Agenten anpassar sig till olika enheter, plattformar och modaliteter.
  - Agenten anpassar sig till användarens beteende och tillgänglighetsbehov och kan anpassas fritt.
  - Agenten formas av och utvecklas genom kontinuerlig interaktion med användaren.

### Agent (kärna)

Detta är de viktigaste delarna i kärnan av en agents utformning.

- **Acceptera osäkerhet men skapa förtroende**.
  - En viss nivå av osäkerhet hos agenten är förväntad. Osäkerhet är en viktig del av agentutformningen.
  - Förtroende och transparens är grundläggande delar av agentutformningen.
  - Människor styr när agenten är på eller av, och agentens status är alltid tydligt synlig.

## Riktlinjer för att tillämpa dessa principer

När du använder de tidigare nämnda designprinciperna ska du följa dessa riktlinjer:

1. **Transparens**: Informera användaren om att AI används, hur den fungerar (inklusive tidigare åtgärder) och hur användaren kan ge feedback och ändra systemet.
2. **Kontroll**: Ge användaren möjlighet att anpassa systemet, ange preferenser och personanpassa det samt ha kontroll över systemet och dess egenskaper (inklusive möjligheten att glömma).
3. **Konsekvens**: Sträva efter konsekventa multimodala upplevelser på olika enheter och slutpunkter. Använd välbekanta UI/UX-element när det är möjligt (t.ex. en mikrofonikon för röstinteraktion) och minska kundens kognitiva belastning så mycket som möjligt (t.ex. genom att sträva efter kortfattade svar, visuella hjälpmedel och innehåll med mer information).

## Så utformar du en reseagent med hjälp av dessa principer och riktlinjer

Tänk dig att du utformar en reseagent. Så här kan du tänka kring hur du använder designprinciperna och riktlinjerna:

1. **Transparens** – Informera användaren om att reseagenten är en AI-driven agent. Ge några grundläggande instruktioner om hur man kommer igång (t.ex. ett ”Hej”-meddelande och exempel på uppmaningar). Dokumentera detta tydligt på produktsidan. Visa en lista över de uppmaningar som användaren har angett tidigare. Gör det tydligt hur användaren kan ge feedback (tummen upp och tummen ned, knappen Skicka feedback osv.). Ange tydligt om agenten har begränsningar för användning eller ämnen.
2. **Kontroll** – Se till att det är tydligt hur användaren kan ändra agenten efter att den har skapats, till exempel genom att ändra systemprompten. Ge användaren möjlighet att välja hur utförlig agenten ska vara, dess skrivstil och eventuella ämnen som agenten inte ska prata om. Låt användaren visa och ta bort eventuella tillhörande filer eller data, uppmaningar och tidigare konversationer.
3. **Konsekvens** – Se till att ikonerna för att dela en uppmaning, lägga till en fil eller ett foto och tagga någon eller något är standardiserade och lätta att känna igen. Använd gemikonen för att visa filuppladdning eller fildelning med agenten och en bildikon för att visa bilduppladdning.

## Exempelkod

Använd samma CLI-inloggning, Foundry-projekt och modelldistribution som i lektion 01 och 02. Om ett autentiseringsfel uppstår ska du kontrollera [rollen för klientorganisationen, prenumerationen och projektet](../00-course-setup/README.md#verify-your-setup) innan du byter konto.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Fler frågor om designmönster för AI-agenter?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.

## Ytterligare resurser

- <a href="https://openai.com" target="_blank">Metoder för styrning av agentbaserade AI-system | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projektet HAX Toolkit – Microsoft Research</a>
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