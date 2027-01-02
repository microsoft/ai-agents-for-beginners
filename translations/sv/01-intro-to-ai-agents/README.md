[![Introduktion till AI-agenter](../../../translated_images/sv/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_

# Introduktion till AI-agenter och användningsområden för agenter

Välkommen till **AI-agenter för nybörjare** kursen! Den här kursen ger dig grundläggande kunskaper – och fungerande kod – så att du kan börja bygga AI-agenter från grunden.

Kom och säg hej i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> – där finns massor av kursdeltagare och AI-utvecklare som gärna svarar på frågor.

Innan vi börjar bygga ska vi se till att vi verkligen förstår vad en AI-agent *är* och när det är lämpligt att använda en.

---

## Introduktion

I den här lektionen går vi igenom:

- Vad AI-agenter är och vilka olika typer som finns
- Vilka typer av uppgifter AI-agenter lämpar sig bäst för
- De grundläggande byggstenar du använder när du utformar en agentlösning

## Lärandemål

När lektionen är slut ska du kunna:

- Förklara vad en AI-agent är och hur den skiljer sig från en vanlig AI-lösning
- Veta när du bör använda en AI-agent (och när du inte bör göra det)
- Skissa upp en grundläggande utformning av en agentlösning för ett verkligt problem

---

## Definition av AI-agenter och olika typer av AI-agenter

### Vad är AI-agenter?

Ett enkelt sätt att tänka på det är så här:

> **AI-agenter är system som gör det möjligt för stora språkmodeller (LLM:er) faktiskt *att göra saker* – genom att ge dem verktyg och kunskap så att de kan agera i världen, inte bara svara på instruktioner.**

Vi går igenom det lite närmare:

- **System** – En AI-agent är inte bara en enda sak. Den består av flera delar som samverkar. Varje agent har tre grundläggande delar:
  - **Miljö** – Utrymmet där agenten arbetar. För en resebokningsagent skulle det vara själva bokningsplattformen.
  - **Sensorer** – Så läser agenten av miljöns aktuella tillstånd. Vår reseagent kan till exempel kontrollera hotellens tillgänglighet eller flygpriser.
  - **Ställdon** – Så utför agenten åtgärder. Reseagenten kan till exempel boka ett rum, skicka en bekräftelse eller avboka en reservation.

![Vad är AI-agenter?](../../../translated_images/sv/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Stora språkmodeller** – Agenter fanns före LLM:er, men LLM:er är det som gör moderna agenter så kraftfulla. De kan förstå naturligt språk, resonera kring sammanhang och omvandla en vag användarförfrågan till en konkret handlingsplan.

- **Utföra åtgärder** – Utan ett agentsystem genererar en LLM bara text. I ett agentsystem kan LLM:en faktiskt *utföra* steg – söka i en databas, anropa ett API eller skicka ett meddelande.

- **Tillgång till verktyg** – Vilka verktyg agenten kan använda beror på (1) miljön den körs i och (2) vad utvecklaren har valt att ge den. En reseagent kanske kan söka efter flyg men inte redigera kunduppgifter – allt beror på vad du kopplar in.

- **Minne + kunskap** – Agenter kan ha korttidsminne (den aktuella konversationen) och långtidsminne (en kunddatabas, tidigare interaktioner). Reseagenten kanske ”kommer ihåg” att du föredrar fönsterplatser.

---

### Olika typer av AI-agenter

Alla agenter är inte byggda på samma sätt. Här är en genomgång av de viktigaste typerna, med en resebokningsagent som löpande exempel:

| **Agenttyp** | **Vad den gör** | **Exempel på reseagent** |
|---|---|---|
| **Enkla reflexagenter** | Följer hårdkodade regler – inget minne och ingen planering. | Ser ett klagomålsmejl → vidarebefordrar det till kundtjänst. Så enkelt är det. |
| **Modellbaserade reflexagenter** | Har en intern modell av världen och uppdaterar den när saker förändras. | Håller reda på historiska flygpriser och flaggar rutter som plötsligt blivit dyra. |
| **Målorienterade agenter** | Har ett mål i åtanke och räknar ut steg för steg hur det ska nås. | Bokar en hel resa (flyg, hyrbil, hotell) med utgångspunkt från din nuvarande plats för att ta dig till resmålet. |
| **Nyttoorienterade agenter** | Hittar inte bara *en* lösning – utan hittar den *bästa* genom att väga olika avvägningar mot varandra. | Väger kostnad mot bekvämlighet för att hitta den resa som passar dina önskemål bäst. |
| **Lärande agenter** | Blir bättre med tiden genom att lära sig av återkoppling. | Justerar framtida bokningsrekommendationer utifrån resultaten från enkäter efter resan. |
| **Hierarkiska agenter** | En agent på hög nivå delar upp arbetet i deluppgifter och delegerar dem till agenter på lägre nivå. | En begäran om att ”avboka resa” delas upp i att avboka flyg, hotell och hyrbil – varje del hanteras av en underagent. |
| **Multiagentsystem (MAS)** | Flera oberoende agenter som arbetar tillsammans (eller konkurrerar). | Samarbete: separata agenter hanterar hotell, flyg och underhållning. Konkurrens: flera agenter tävlar om att boka hotellrum till bästa pris. |

Microsofts plattformar klassificerar också agenter utifrån vem som kör orkestreringen – logiken som avgör vilket steg som ska utföras härnäst. Dessa plattformsval skiljer sig från de beteendebaserade typerna ovan: din reseassistent kan använda Microsofts orkestrering eller din egen kod. Jämför alternativen i [Översikt över Microsofts agenttyper i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## När ska man använda AI-agenter?

Bara för att du *kan* använda en AI-agent betyder det inte att du alltid *bör*. Här är situationer där agenter verkligen kommer till sin rätt:

![När ska man använda AI-agenter?](../../../translated_images/sv/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problem utan förutbestämd lösning** – När stegen för att lösa ett problem inte kan förprogrammeras. Du behöver att LLM:en dynamiskt tar reda på vilken väg den ska gå.
- **Processer i flera steg** – Uppgifter som kräver att verktyg används i flera turer, inte bara en enda sökning eller generering.
- **Förbättring över tid** – När du vill att systemet ska bli smartare utifrån användaråterkoppling eller signaler från omgivningen.

Vi går djupare in på när (och när *inte*) AI-agenter bör användas i lektionen **Bygga tillförlitliga AI-agenter** senare i kursen.

---

## Grunderna i agentlösningar

### Agentutveckling

Det första du gör när du bygger en agent är att definiera *vad den kan göra* – dess verktyg, åtgärder och beteenden.

I den här kursen använder vi **Microsoft Foundry Agent Service** som vår huvudplattform. Den stöder:

- Modeller från leverantörer som OpenAI, Mistral och Meta (Llama)
- Licensierade data från leverantörer som Tripadvisor
- Standardiserade OpenAPI 3.0-verktygsdefinitioner

### Agentiska mönster

Du kommunicerar med LLM:er genom promptar. Med agenter kan du inte alltid skriva varje prompt för hand – agenten behöver utföra åtgärder i många steg. Det är här **agentiska mönster** kommer in. De är återanvändbara strategier för att skapa promptar och orkestrera LLM:er på ett mer skalbart och tillförlitligt sätt.

Kursen är uppbyggd kring de vanligaste och mest användbara agentiska mönstren.

### Agentramverk

Agentramverk ger utvecklare färdiga mallar, verktyg och infrastruktur för att bygga agenter. De gör det enklare att:

- Koppla in verktyg och funktioner
- Observera vad agenten gör (och felsöka när något går fel)
- Samarbeta mellan flera agenter

I den här kursen fokuserar vi på **Microsoft Agent Framework (MAF)** för att bygga agenter som är redo för produktionsmiljöer.

---

## Exempelkod

Innan du kör Python-anteckningsboken ska du slutföra [kurskonfigurationen och inloggningskontrollerna](../00-course-setup/README.md#verify-your-setup). Ett personligt Microsoft-konto med åtkomst till Foundry-projektet räcker.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Frågor?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att få kontakt med andra kursdeltagare, delta i öppna frågestunder och få svar på dina frågor om AI-agenter från communityn.


---

## Snabbtest av den här agenten (Valfritt)

När du har lärt dig att distribuera agenter i [lektion 16](../16-deploying-scalable-agents/README.md)kan du lägga till en snabb hälsokontroll efter distributionen för den här lektionens `TravelAgent` med den färdiga katalogen [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) hur du kör den.

---

## Föregående lektion

[Kurskonfiguration](../00-course-setup/README.md)

## Nästa lektion

[Utforska agentramverk](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->