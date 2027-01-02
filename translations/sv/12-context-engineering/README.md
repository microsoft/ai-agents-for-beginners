# Kontextteknik för AI-agenter

[![Kontextteknik](../../../translated_images/sv/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_

Det är viktigt att förstå hur komplex applikationen är som du bygger en AI-agent för, om du vill skapa en tillförlitlig agent. Vi behöver bygga AI-agenter som effektivt hanterar information för att tillgodose komplexa behov som går utöver promptteknik.

I den här lektionen går vi igenom vad kontextteknik är och vilken roll den spelar när man bygger AI-agenter.

## Introduktion

I den här lektionen går vi igenom:

• **Vad kontextteknik är** och varför den skiljer sig från promptteknik.

• **Strategier för effektiv kontextteknik**, inklusive hur man skriver, väljer, komprimerar och isolerar information.

• **Vanliga kontextfel** som kan få din AI-agent på avvägar och hur du åtgärdar dem.

## Lärandemål

När du har genomfört den här lektionen kommer du att förstå hur man:

• **Definierar kontextteknik** och skiljer den från promptteknik.

• **Identifierar kontextens viktigaste beståndsdelar** i applikationer med stora språkmodeller (LLM) .

• **Använder strategier för att skriva, välja, komprimera och isolera kontext** för att förbättra agentens prestanda.

• **Känner igen vanliga kontextfel** som förgiftning, distraktion, förvirring och konflikt, och använder metoder för att motverka dem.

## Vad är kontextteknik?

För AI-agenter är kontexten det som styr agentens planering och får den att utföra vissa åtgärder. Kontextteknik handlar om att se till att AI-agenten har rätt information för att genomföra nästa steg i uppgiften. Kontextfönstret har en begränsad storlek, så som agentutvecklare behöver vi bygga system och processer för att hantera hur information läggs till, tas bort och kondenseras i kontextfönstret.

### Promptteknik jämfört med kontextteknik

Promptteknik fokuserar på en enda uppsättning statiska instruktioner som effektivt vägleder AI-agenter med en uppsättning regler. Kontextteknik handlar om att hantera en dynamisk mängd information, inklusive den ursprungliga prompten, för att säkerställa att AI-agenten har det den behöver över tid. Grundtanken med kontextteknik är att göra processen repeterbar och tillförlitlig.

### Typer av kontext

[![Typer av kontext](../../../translated_images/sv/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Det är viktigt att komma ihåg att kontext inte bara är en sak. Informationen som AI-agenten behöver kan komma från många olika källor, och det är upp till oss att se till att agenten har tillgång till dem:

De typer av kontext som en AI-agent kan behöva hantera är bland annat:

• **Instruktioner:** Dessa fungerar ungefär som agentens ”regler” – promptar, systemmeddelanden, few-shot-exempel (som visar AI:n hur man gör något), och beskrivningar av verktyg som den kan använda. Här möts promptteknik och kontextteknik.

• **Kunskap:** Detta omfattar fakta, information som hämtats från databaser och långtidsminnen som agenten har samlat på sig. Hit hör även integrering av Retrieval Augmented Generation-system (RAG) om agenten behöver åtkomst till olika kunskapslager och databaser.

• **Verktyg:** Det här är definitioner av externa funktioner, API:er och MCP-servrar som agenten kan anropa, tillsammans med återkopplingen och (resultaten) från användningen av dem.

• **Samtalshistorik:** Den pågående dialogen med en användare. Med tiden blir samtalen längre och mer komplexa, vilket innebär att de tar upp utrymme i kontextfönstret.

• **Användarpreferenser:** Information om vad en användare gillar eller ogillar, som har lärts in över tid. Den kan lagras och användas vid viktiga beslut för att hjälpa användaren.

## Strategier för effektiv kontextteknik

### Planeringsstrategier

[![Bästa praxis för kontextteknik](../../../translated_images/sv/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

God kontextteknik börjar med god planering. Här är ett tillvägagångssätt som hjälper dig att börja fundera på hur du kan tillämpa kontextteknik:

1. **Definiera tydliga resultat** – Resultaten av de uppgifter som AI-agenter ska tilldelas bör vara tydligt definierade. Besvara frågan: ”Hur kommer världen att se ut när AI-agenten har slutfört uppgiften?” Med andra ord: Vilken förändring, information eller vilket svar ska användaren ha efter att ha interagerat med AI-agenten?
2. **Kartlägg kontexten** – När du har definierat AI-agentens resultat behöver du besvara frågan: ”Vilken information behöver AI-agenten för att slutföra uppgiften?” På så sätt kan du börja kartlägga var informationen finns.
3. **Skapa kontextflöden** – Nu när du vet var informationen finns behöver du besvara frågan: ”Hur ska agenten hämta informationen?” Det kan göras på flera olika sätt, bland annat med RAG, MCP-servrar och andra verktyg.

### Praktiska strategier

Planering är viktig, men när informationen väl börjar flöda in i agentens kontextfönster behöver vi praktiska strategier för att hantera den:

#### Hantera kontext

Viss information läggs till i kontextfönstret automatiskt, men kontextteknik handlar om att ta en mer aktiv roll i hanteringen av informationen. Det kan göras med några olika strategier:

 1. **Agentens anteckningsyta**
 Detta låter en AI-agent anteckna relevant information om de aktuella uppgifterna och användarinteraktionerna under en enskild session. Anteckningarna bör finnas utanför kontextfönstret, i en fil eller ett runtime-objekt som agenten kan hämta senare under sessionen vid behov.

 2. **Minnen**
 Anteckningsytor passar bra för att hantera information utanför kontextfönstret under en enskild session. Minnen gör det möjligt för agenter att lagra och hämta relevant information mellan flera sessioner. Det kan till exempel vara sammanfattningar, användarpreferenser och återkoppling för framtida förbättringar.

 3. **Komprimera kontext**
  När kontextfönstret växer och närmar sig sin gräns kan man använda metoder som sammanfattning och nedkortning. Det innebär att man antingen behåller bara den mest relevanta informationen eller tar bort äldre meddelanden.
  
 4. **Multiagentsystem**
  Att utveckla ett multiagentsystem är en form av kontextteknik, eftersom varje agent har ett eget kontextfönster. Hur kontexten delas och skickas vidare mellan olika agenter är ytterligare något att planera när man bygger sådana system.
  
 5. **Sandlådemiljöer**
  Om en agent behöver köra kod eller bearbeta stora mängder information i ett dokument kan det krävas många token för att bearbeta resultaten. I stället för att lagra allt detta i kontextfönstret kan agenten använda en sandlådemiljö som kan köra koden och bara läsa resultaten och annan relevant information.
  
 6. **Objekt för runtime-tillstånd**
   Detta görs genom att skapa behållare för information, för situationer då agenten behöver åtkomst till viss information. Vid komplexa uppgifter kan agenten lagra resultaten från varje deluppgift steg för steg, så att kontexten förblir kopplad enbart till den specifika deluppgiften.

#### Inspektera kontexten

När du har tillämpat någon av dessa strategier är det värt att kontrollera vad nästa modellanrop faktiskt tog emot. En användbar fråga vid felsökning är:

> Laddade agenten in för mycket kontext, fel kontext eller missade den kontext som behövdes?

Du behöver inte logga råa promptar, verktygsutdata eller minnesinnehåll för att besvara frågan. I produktionsmiljöer bör du i stället använda små poster för kontextinspektion med antal, id:n, hashvärden och policyetiketter:

- **Urval:** Håll reda på hur många möjliga textstycken, verktyg eller minnen som övervägdes, hur många som valdes ut och vilken regel eller poäng som gjorde att de andra filtrerades bort.
- **Komprimering:** Registrera källintervallet eller spårnings-id:t, sammanfattningens id, uppskattat antal token före och efter komprimeringen och om råinnehållet uteslöts från nästa anrop.
- **Isolering:** Anteckna vilken deluppgift som kördes i en separat agent, session eller sandlåda, vilken avgränsad sammanfattning som returnerades och om stora verktygsutdata hölls utanför den överordnade agentens kontext.
- **Minne och RAG:** Lagra id:n för hämtningsdokument och minnen, poäng, valda id:n och redigeringsstatus i stället för hela den hämtade texten.
- **Säkerhet och integritet:** Använd helst hashvärden, id:n, tokenintervall och policyetiketter i stället för känslig prompttext, verktygsargument, verktygsresultat eller innehållet i användarminnen.

Målet är inte att behålla mer kontext. Målet är att lämna tillräckliga belägg för att en utvecklare ska kunna se vilken kontextstrategi som användes och om den påverkade nästa modellanrop på avsett sätt.

### Exempel på kontextteknik

Låt oss säga att vi vill att en AI-agent ska **"Boka en resa åt mig till Paris."**

• En enkel agent som bara använder promptteknik kanske bara svarar: **"Okej, när vill du åka till Paris?**". Den bearbetade bara din direkta fråga när användaren ställde den.

• En agent som använder de kontexttekniska strategier vi har gått igenom skulle göra mycket mer. Innan den ens svarar skulle systemet kanske:

  ◦ **Kontrollera din kalender** för att hitta lediga datum (och hämta aktuell information).

 ◦ **Komma ihåg tidigare resepreferenser** (från långtidsminnet) som ditt föredragna flygbolag, din budget eller om du föredrar direktflyg.

 ◦ **Hitta tillgängliga verktyg** för att boka flyg och hotell.

- Sedan skulle ett exempel på svar kunna vara: ”Hej [Your Name]! Jag ser att du är ledig första veckan i oktober. Ska jag leta efter direktflyg till Paris [Preferred Airline] inom din vanliga budget på [Budget]?” Det här mer innehållsrika och kontextmedvetna svaret visar kraften i kontextteknik.

## Vanliga kontextfel

### Kontextförgiftning

**Vad det är:** När en hallucination (felaktig information som genererats av LLM:en) eller ett fel förs in i kontexten och hänvisas till upprepade gånger, vilket får agenten att eftersträva omöjliga mål eller utveckla nonsensartade strategier.

**Vad man kan göra:** Inför **validering av kontext** och **karantän**. Validera information innan den läggs till i långtidsminnet. Om en möjlig förgiftning upptäcks, starta nya kontexttrådar för att förhindra att den felaktiga informationen sprids.

**Exempel: resebokning:** Din agent hallucinerar fram ett **direktflyg från en liten lokal flygplats till en avlägsen internationell stad** som faktiskt inte erbjuder internationella flyg. Den här flygningen, som inte finns, sparas i kontexten. Senare, när du ber agenten att boka, fortsätter den att leta efter biljetter på den omöjliga rutten, vilket leder till upprepade fel.

**Lösning:** Inför ett steg som **kontrollerar att flyget och rutten finns med hjälp av ett API med realtidsdata** _innan_ flyguppgiften läggs till i agentens arbetskontext. Om valideringen misslyckas sätts den felaktiga informationen i ”karantän” och används inte mer.

### Kontextdistraktion

**Vad det är:** När kontexten blir så stor att modellen fokuserar för mycket på den samlade historiken i stället för att använda det den lärt sig under träningen, vilket leder till upprepade eller ohjälpsamma åtgärder. Modeller kan börja göra misstag redan innan kontextfönstret är fullt.

**Vad man kan göra:** Använd **sammanfattning av kontext**. Komprimera regelbundet den samlade informationen till kortare sammanfattningar. Behåll viktiga detaljer och ta bort överflödig historik. Det hjälper till att ”återställa” fokus.

**Exempel: resebokning:** Ni har länge diskuterat olika drömresmål, bland annat en detaljerad återberättelse av din ryggsäcksresa från två år sedan. När du till slut ber agenten att **"hitta ett billigt flyg åt mig för** **nästa månad****,"** fastnar agenten i de gamla, irrelevanta detaljerna och fortsätter att fråga om din packning eller tidigare resplaner, i stället för att ta hänsyn till din aktuella begäran.

**Lösning:** Efter ett visst antal turer eller när kontexten blir för stor bör agenten **sammanfatta de senaste och mest relevanta delarna av samtalet** – med fokus på dina aktuella resedatum och resmål – och använda den kondenserade sammanfattningen för nästa LLM-anrop, samtidigt som mindre relevant historisk chattinformation tas bort.

### Kontextförvirring

**Vad det är:** När onödig kontext, ofta i form av för många tillgängliga verktyg, får modellen att generera dåliga svar eller anropa irrelevanta verktyg. Mindre modeller är särskilt benägna att drabbas av detta.

**Vad man kan göra:** Inför **hantering av verktygsuppsättningen** med RAG-tekniker. Lagra verktygsbeskrivningar i en vektordatabas och välj ut _endast_ de mest relevanta verktygen för varje specifik uppgift. Forskning visar att antalet valda verktyg bör begränsas till färre än 30.

**Exempel: resebokning:** Din agent har tillgång till dussintals verktyg: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, osv. Du frågar: **"Vad är det bästa sättet att ta sig runt i Paris?"** På grund av det stora antalet verktyg blir agenten förvirrad och försöker anropa `book_flight` _inom_ Paris, eller `rent_car` trots att du föredrar kollektivtrafik, eftersom verktygsbeskrivningarna kan överlappa eller så kan agenten helt enkelt inte avgöra vilket verktyg som är bäst.

**Lösning:** Använd **RAG för verktygsbeskrivningar**. När du frågar om hur man tar sig runt i Paris hämtar systemet dynamiskt _endast_ de mest relevanta verktygen, till exempel `rent_car` eller `public_transport_info` utifrån din fråga, och presenterar en fokuserad verktygsuppsättning för LLM:en.

### Kontextkonflikt

**Vad det är:** När kontexten innehåller motstridig information, vilket leder till inkonsekventa resonemang eller dåliga slutliga svar. Detta händer ofta när information tillkommer i omgångar och tidiga, felaktiga antaganden finns kvar i kontexten.

**Vad man kan göra:** Använd **rensning av kontext** och **avlastning**. Rensning innebär att inaktuell eller motstridig information tas bort när nya uppgifter tillkommer. Avlastning ger modellen en separat ”anteckningsyta” där den kan bearbeta information utan att belasta huvudkontexten.

**Exempel på resebokning:** Inledningsvis säger du till din agent, **"Jag vill flyga i ekonomiklass."** Senare under samtalet ändrar du dig och säger, **"Förresten, på den här resan tar vi business class."** Om båda instruktionerna finns kvar i kontexten kan agenten få motstridiga sökresultat eller bli osäker på vilken preferens den ska prioritera.

**Lösning:** Implementera **kontextgallring**. När en ny instruktion motsäger en gammal tas den äldre instruktionen bort eller åsidosätts uttryckligen i kontexten. Alternativt kan agenten använda ett **anteckningsblock** för att reda ut motstridiga preferenser innan den fattar ett beslut, så att endast den slutliga, konsekventa instruktionen styr dess handlingar.

## Har du fler frågor om kontextutformning?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.
## Föregående lektion

[Agentiska protokoll](../11-agentic-protocols/README.md)

## Nästa lektion

[Minne för AI-agenter](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->