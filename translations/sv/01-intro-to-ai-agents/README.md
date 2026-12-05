[![Introduktion till AI-agenter](../../../translated_images/sv/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klicka på bilden ovan för att se videon till denna lektion)_

# Introduktion till AI-agenter och användningsfall för agenter

Välkommen till kursen **AI Agents for Beginners**! Den här kursen ger dig grundläggande kunskaper — och riktig fungerande kod — för att börja bygga AI-agenter från grunden.

Kom och säg hej i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — den är full av elever och AI-byggare som gärna svarar på frågor.

Innan vi börjar bygga, låt oss försäkra oss om att vi faktiskt förstår vad en AI-agent *är* och när det är meningsfullt att använda en.

---

## Introduktion

Den här lektionen täcker:

- Vad AI-agenter är och de olika typer som finns
- Vilka slags uppgifter AI-agenter är bäst lämpade för
- De grundläggande byggstenarna du använder när du designar en agentlösning

## Lärandemål

I slutet av denna lektion ska du kunna:

- Förklara vad en AI-agent är och hur den skiljer sig från en vanlig AI-lösning
- Veta när du ska använda en AI-agent (och när du inte ska)
- Skissa på en grundläggande agentlösningsdesign för ett verkligt problem

---

## Definition av AI-agenter och typer av AI-agenter

### Vad är AI-agenter?

Här är ett enkelt sätt att tänka på det:

> **AI-agenter är system som låter stora språkmodeller (LLMs) faktiskt *göra saker* — genom att ge dem verktyg och kunskap att agera i världen, inte bara svara på uppmaningar.**

Låt oss förklara lite närmare:

- **System** — En AI-agent är inte bara en sak. Det är en samling delar som arbetar tillsammans. I grunden har varje agent tre delar:
  - **Miljö** — Det utrymme som agenten arbetar i. För en resebokningsagent vore detta själva bokningsplattformen.
  - **Sensorer** — Hur agenten läser det aktuella tillståndet i sin miljö. Vår reseagent kan till exempel kontrollera hotell tillgänglighet eller flygpriser.
  - **Aktuatorer** — Hur agenten agerar. Reseagenten kan boka ett rum, skicka en bekräftelse eller avboka en reservation.

![Vad är AI-agenter?](../../../translated_images/sv/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Stora språkmodeller** — Agenter fanns innan LLM:er, men LLM:er är det som gör moderna agenter så kraftfulla. De kan förstå naturligt språk, resonera kring sammanhang och omvandla en vag användarförfrågan till en konkret handlingsplan.

- **Utföra åtgärder** — Utan ett agentsystem genererar en LLM bara text. Inuti ett agentsystem kan LLM faktisk *utföra* steg — söka i en databas, anropa ett API, skicka ett meddelande.

- **Tillgång till verktyg** — Vilka verktyg agenten kan använda beror på (1) miljön den körs i och (2) vad utvecklaren valt att ge den. En reseagent kan kanske söka flyg men inte redigera kundregister — det handlar om vad du kopplar in.

- **Minne + kunskap** — Agenter kan ha korttidsminne (den aktuella konversationen) och långtidsminne (en kunddatabas, tidigare interaktioner). Reseagenten kan "komma ihåg" att du föredrar fönsterplatser.

---

### De olika typerna av AI-agenter

Inte alla agenter är byggda på samma sätt. Här är en uppdelning av huvudtyperna, med en resebokningsagent som löpande exempel:

| **Agenttyp** | **Vad den gör** | **Exempel med reseagent** |
|---|---|---|
| **Enkla reflexagenter** | Följer hårdkodade regler — inget minne, ingen planering. | Ser ett klagomails → vidarebefordrar till kundtjänst. Det är allt. |
| **Modellbaserade reflexagenter** | Har en intern modell av världen och uppdaterar den när saker förändras. | Spårar historiska flygpriser och flaggar rutter som plötsligt är dyra. |
| **Målinriktade agenter** | Har ett mål och räknar ut hur det nås steg för steg. | Bokar en hel resa (flyg, bil, hotell) från din nuvarande plats till destinationen. |
| **Nyttobaserade agenter** | Hittar inte bara *en* lösning — hittar den *bästa* genom att väga avvägningar. | Väger kostnad mot bekvämlighet för att hitta resan som passar dina preferenser bäst. |
| **Lärande agenter** | Blir bättre över tid genom att lära av feedback. | Justerar framtida bokningsförslag baserat på enkätresultat efter resan. |
| **Hierarkiska agenter** | En agent på hög nivå delar upp arbete i deluppgifter och delegerar till agenter på lägre nivå. | En "avboka resa"-förfrågan delas upp i: avboka flyg, avboka hotell, avboka hyrbil — var och en hanteras av en underagent. |
| **Multi-agent system (MAS)** | Flera oberoende agenter arbetar tillsammans (eller i konkurrens). | Samarbetsvilligt: separata agenter hanterar hotell, flyg och underhållning. Konkurrens: flera agenter tävlar om att fylla hotellrum till bästa pris. |

Microsofts plattformar klassificerar också agenter efter vem som kör orkestreringen — logiken som bestämmer nästa steg. Dessa plattformsval är separata från de beteendebaserade typerna ovan: din reseassistent kan använda Microsofts orkestrering eller din egen kod. Jämför alternativen i [Microsoft agenttyper i korthet i Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## När man ska använda AI-agenter

Bara för att du *kan* använda en AI-agent betyder det inte att du alltid *bör*. Här är situationerna där agenter verkligen briljerar:

![När ska man använda AI-agenter?](../../../translated_images/sv/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Öppna problem** — När stegen för att lösa ett problem inte kan förprogrammeras. Du behöver att LLM:en dynamiskt räknar ut vägen.
- **Flerstegsprocesser** — Uppgifter som kräver att man använder verktyg över flera steg, inte bara en enkel sökning eller generering.
- **Förbättring över tid** — När du vill att systemet ska bli smartare baserat på användarfeedback eller miljösignaler.

Vi går djupare in på när (och när *inte*) man ska använda AI-agenter i lektionen **Building Trustworthy AI Agents** senare i kursen.

---

## Grundläggande Agentlösningar

### Agentutveckling

Det första du gör när du bygger en agent är att definiera *vad den kan göra* — dess verktyg, handlingar och beteenden.

I den här kursen använder vi **Microsoft Foundry Agent Service** som vår huvudsakliga plattform. Den stöder:

- Modeller från leverantörer som OpenAI, Mistral och Meta (Llama)
- Licensierad data från leverantörer som Tripadvisor
- Standardiserade OpenAPI 3.0-verktygsdefinitioner

### Agentmönster

Du kommunicerar med LLM:er genom uppmaningar (prompts). Med agenter kan du inte alltid skapa varje prompt för hand — agenten behöver agera över många steg. Det är där **agentmönster** kommer in. De är återanvändbara strategier för att prompta och orkestrera LLM:er på ett mer skalbart, pålitligt sätt.

Den här kursen är uppbyggd kring de vanligaste och mest användbara agentmönstren.

### Agentramverk

Agentramverk ger utvecklare färdiga mallar, verktyg och infrastruktur för att bygga agenter. De gör det lättare att:

- Koppla ihop verktyg och funktioner
- Observera vad agenten gör (och felsöka när det går fel)
- Samarbeta över flera agenter

I den här kursen fokuserar vi på **Microsoft Agent Framework (MAF)** för att bygga produktionsklara agenter.

---

## Kodexempel

Redo att se det i praktiken? Här är kodexemplen för denna lektion:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Har du frågor?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att ansluta med andra elever, delta i kontorstider och få dina AI-agentfrågor besvarade av gemenskapen.


---

## Snabbtest av denna agent (frivilligt)

När du har lärt dig att distribuera agenter i [Lektion 16](../16-deploying-scalable-agents/README.md) kan du lägga till en snabb hälsokontroll efter distribution för lektionens `TravelAgent` med den färdiga katalogen [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) för hur du kör den.

---

## Föregående lektion

[Kursinställningar](../00-course-setup/README.md)

## Nästa lektion

[Utforska agentramverk](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->