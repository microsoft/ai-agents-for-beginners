[![Introduktion till AI-agenter](../../../translated_images/sv/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klicka på bilden ovan för att titta på videon till den här lektionen)_

# Introduktion till AI-agenter och användningsfall för agenter

Välkommen till kursen **AI-agenter för nybörjare**! Kursen ger dig grundläggande kunskaper — och fungerande kod — så att du kan börja bygga AI-agenter från grunden.

Kom och säg hej i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — den är full av nyfikna och AI-byggare som gärna svarar på frågor.

Innan vi börjar bygga ser vi till att vi faktiskt förstår vad en AI-agent *är* och när det är lämpligt att använda en.

---

## Introduktion

Den här lektionen handlar om:

- Vad AI-agenter är och vilka olika typer som finns
- Vilka typer av uppgifter AI-agenter passar bäst för
- De grundläggande byggstenar du använder när du utformar en agentisk lösning

## Lärandemål

När lektionen är slut ska du kunna:

- Förklara vad en AI-agent är och hur den skiljer sig från en vanlig AI-lösning
- Veta när du bör använda en AI-agent (och när du inte bör det)
- Skissa upp en grundläggande design för en agentisk lösning på ett verkligt problem

---

## Definition av AI-agenter och typer av AI-agenter

### Vad är AI-agenter?

Så här kan du tänka på det:

> **AI-agenter är system som låter stora språkmodeller (LLM:er) faktiskt *göra saker* — genom att ge dem verktyg och kunskap så att de kan agera i världen, inte bara svara på uppmaningar.**

Vi går igenom det lite närmare:

- **System** — En AI-agent är inte bara en enda sak. Den består av flera delar som samverkar. I grunden har varje agent tre komponenter:
  - **Miljö** — Utrymmet agenten arbetar i. För en resebokningsagent är det själva bokningsplattformen.
  - **Sensorer** — Hur agenten läser av miljöns aktuella tillstånd. Vår reseagent kan till exempel kontrollera hotellens tillgänglighet eller flygpriser.
  - **Aktuatorer** — Hur agenten utför åtgärder. Reseagenten kan boka ett rum, skicka en bekräftelse eller avboka en reservation.

![Vad är AI-agenter?](../../../translated_images/sv/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Stora språkmodeller** — Agenter fanns innan LLM:er, men det är LLM:er som gör moderna agenter så kraftfulla. De kan förstå naturligt språk, resonera kring sammanhang och omvandla en vag användarbegäran till en konkret handlingsplan.

- **Utföra åtgärder** — Utan ett agentsystem genererar en LLM bara text. I ett agentsystem kan LLM:en faktiskt *utföra* steg — söka i en databas, anropa ett API eller skicka ett meddelande.

- **Tillgång till verktyg** — Vilka verktyg agenten kan använda beror på (1) miljön den körs i och (2) vad utvecklaren har valt att ge den. En reseagent kanske kan söka efter flyg men inte redigera kunduppgifter — allt handlar om vad du kopplar in.

- **Minne + kunskap** — Agenter kan ha korttidsminne (den aktuella konversationen) och långtidsminne (en kunddatabas, tidigare interaktioner). Reseagenten kanske ”kommer ihåg” att du föredrar fönsterplatser.

---

### Olika typer av AI-agenter

Alla agenter är inte byggda på samma sätt. Här är en översikt över de vanligaste typerna, med en resebokningsagent som genomgående exempel:

| **Agenttyp** | **Vad den gör** | **Exempel på reseagent** |
|---|---|---|
| **Enkla reflexagenter** | Följer hårdkodade regler — inget minne, ingen planering. | Ser ett klagomålsmejl → vidarebefordrar det till kundtjänsten. Inget mer. |
| **Modellbaserade reflexagenter** | Har en intern modell av världen och uppdaterar den när saker förändras. | Håller koll på historiska flygpriser och flaggar rutter som plötsligt har blivit dyra. |
| **Målbaserade agenter** | Har ett mål i åtanke och tar reda på hur det kan nås steg för steg. | Bokar en hel resa (flyg, bil, hotell) från din nuvarande plats till din destination. |
| **Nyttobaserade agenter** | Hittar inte bara *en* lösning — utan den *bästa* genom att väga för- och nackdelar. | Balanserar kostnad mot bekvämlighet för att hitta resan som passar dina preferenser bäst. |
| **Lärande agenter** | Blir bättre med tiden genom att lära sig av återkoppling. | Anpassar framtida bokningsrekommendationer utifrån resultaten från enkäter efter resan. |
| **Hierarkiska agenter** | En agent på hög nivå delar upp arbetet i deluppgifter och delegerar dem till agenter på lägre nivå. | En begäran om att ”avboka resan” delas upp i: avboka flyg, avboka hotell, avboka hyrbil — varje uppgift hanteras av en underagent. |
| **Multiagentsystem (MAS)** | Flera självständiga agenter arbetar tillsammans (eller konkurrerar). | Samarbete: separata agenter hanterar hotell, flyg och nöjen. Konkurrens: flera agenter tävlar om att fylla hotellrum till bästa pris. |

Microsofts plattformar klassificerar också agenter efter vem som hanterar orkestreringen — logiken som avgör vilket steg som ska utföras härnäst. Dessa plattformsval skiljer sig från de beteendebaserade typerna ovan: din reseassistent kan använda Microsofts orkestrering eller din egen kod. Jämför alternativen i [Microsofts agenttyper i korthet i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## När ska man använda AI-agenter?

Bara för att du *kan* använda en AI-agent betyder det inte att du alltid *bör* göra det. Här är situationerna där agenter verkligen kommer till sin rätt:

![När ska man använda AI-agenter?](../../../translated_images/sv/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Öppna problem** — När stegen för att lösa ett problem inte kan förprogrammeras. Du behöver att LLM:en hittar vägen dynamiskt.
- **Processer i flera steg** — Uppgifter som kräver att verktyg används under flera turer, inte bara en enda sökning eller generering.
- **Förbättring över tid** — När du vill att systemet ska bli smartare baserat på användaråterkoppling eller signaler från omgivningen.

Vi går djupare in på när (och när *inte*) AI-agenter bör användas i lektionen **Bygg tillförlitliga AI-agenter** senare i kursen.

---

## Grunderna i agentiska lösningar

### Agentutveckling

Det första du gör när du bygger en agent är att definiera *vad den kan göra* — dess verktyg, åtgärder och beteenden.

I den här kursen använder vi **Microsoft Foundry Agent Service** som vår huvudplattform. Den stöder:

- Modeller från leverantörer som OpenAI, Mistral och Meta (Llama)
- Licensierade data från leverantörer som Tripadvisor
- Standardiserade verktygsdefinitioner för OpenAPI 3.0

### Agentiska mönster

Du kommunicerar med LLM:er genom uppmaningar. Med agenter kan du inte alltid skriva varje uppmaning för hand — agenten behöver kunna agera i flera steg. Det är där **agentiska mönster** kommer in. De är återanvändbara strategier för att skapa uppmaningar till och orkestrera LLM:er på ett mer skalbart och tillförlitligt sätt.

Kursen är uppbyggd kring de vanligaste och mest användbara agentiska mönstren.

### Agentiska ramverk

Agentiska ramverk ger utvecklare färdiga mallar, verktyg och infrastruktur för att bygga agenter. De gör det enklare att:

- Koppla in verktyg och funktioner
- Se vad agenten gör (och felsöka när något går fel)
- Samarbeta mellan flera agenter

I den här kursen fokuserar vi på **Microsoft Agent Framework (MAF)** för att bygga agenter som är redo för produktion.

---

## Kodexempel

Innan du kör Python-anteckningsboken slutför du [kurskonfigurationen och inloggningskontrollerna](../00-course-setup/README.md#verify-your-setup). Det räcker med ett personligt Microsoft-konto som har åtkomst till Foundry-projektet.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Har du frågor?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att få kontakt med andra kursdeltagare, delta i frågestunder och få svar på dina frågor om AI-agenter från communityn.


---

## Snabbtest av den här agenten (valfritt)

När du har lärt dig att distribuera agenter i [lektion 16](../16-deploying-scalable-agents/README.md) kan du lägga till en snabb hälsokontroll efter distributionen för den här lektionens `TravelAgent` med den färdiga katalogen [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) för hur du kör den.

---

## Föregående lektion

[Kurskonfiguration](../00-course-setup/README.md)

## Nästa lektion

[Utforska agentiska ramverk](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->