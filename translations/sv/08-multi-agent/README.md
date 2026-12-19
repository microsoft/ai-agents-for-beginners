[![Design med flera agenter](../../../translated_images/sv/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klicka på bilden ovan för att se en video av lektionen)_

# Designmönster med flera agenter

Så snart du börjar arbeta med ett projekt som omfattar flera agenter behöver du överväga designmönstret med flera agenter. Det kanske dock inte är självklart när du ska gå över till flera agenter eller vilka fördelarna är.

## Introduktion

Den [anteckningsboken om flera agenter](./code_samples/08-python-agent-framework.ipynb) använder en enda Foundry-distribution för alla agenter. Slutför [kurskonfigurationen](../00-course-setup/README.md#verify-your-setup); ingen Bing-anslutning behövs för den här anteckningsboken.

I den här lektionen ska vi besvara följande frågor:

- I vilka scenarier är det lämpligt att använda flera agenter?
- Vilka fördelar har flera agenter jämfört med en enda agent som utför flera uppgifter?
- Vilka är byggstenarna för att implementera designmönstret med flera agenter?
- Hur får vi insyn i hur de olika agenterna interagerar med varandra?

## Lärandemål

Efter den här lektionen ska du kunna:

- Identifiera scenarier där det är lämpligt att använda flera agenter
- Känna igen fördelarna med att använda flera agenter jämfört med en enda agent.
- Förstå byggstenarna för att implementera designmönstret med flera agenter.

Vad är det större perspektivet?

*Flera agenter är ett designmönster som gör det möjligt för flera agenter att samarbeta för att uppnå ett gemensamt mål*.

Det här mönstret används i stor utsträckning inom olika områden, bland annat robotik, autonoma system och distribuerad databehandling.

## Scenarier där flera agenter är lämpliga

Vilka scenarier lämpar sig då för att använda flera agenter? Det finns många scenarier där det är fördelaktigt att använda flera agenter, särskilt i följande fall:

- **Stora arbetsbelastningar**: Stora arbetsbelastningar kan delas upp i mindre uppgifter och tilldelas olika agenter, vilket möjliggör parallell bearbetning och snabbare slutförande. Ett exempel är en omfattande databehandlingsuppgift.
- **Komplexa uppgifter**: Komplexa uppgifter kan, precis som stora arbetsbelastningar, delas upp i mindre deluppgifter och tilldelas olika agenter, som var och en är specialiserad på en viss aspekt av uppgiften. Ett bra exempel är autonoma fordon, där olika agenter hanterar navigering, upptäckt av hinder och kommunikation med andra fordon.
- **Bred sakkunskap**: Olika agenter kan ha olika sakkunskaper, vilket gör att de kan hantera skilda aspekter av en uppgift mer effektivt än en enda agent. Ett bra exempel är sjukvården, där agenter kan hantera diagnostik, behandlingsplaner och patientövervakning.

## Fördelar med att använda flera agenter jämfört med en enda agent

Ett system med en enda agent kan fungera bra för enkla uppgifter, men för mer komplexa uppgifter kan flera agenter erbjuda flera fördelar:

- **Specialisering**: Varje agent kan specialiseras på en viss uppgift. Om en enda agent saknar specialisering får du en agent som kan göra allt, men som kan bli förvirrad över vad den ska göra när den ställs inför en komplex uppgift. Den kan till exempel sluta med att utföra en uppgift som den inte är bäst lämpad för.
- **Skalbarhet**: Det är enklare att skala upp system genom att lägga till fler agenter än genom att överbelasta en enda agent.
- **Feltålighet**: Om en agent slutar fungera kan de andra fortsätta arbeta, vilket säkerställer systemets tillförlitlighet.

Låt oss ta ett exempel: vi ska boka en resa åt en användare. Ett system med en enda agent skulle behöva hantera alla delar av bokningsprocessen, från att hitta flyg till att boka hotell och hyrbilar. För att åstadkomma detta med en enda agent skulle agenten behöva verktyg för alla dessa uppgifter. Det kan leda till ett komplext och monolitiskt system som är svårt att underhålla och skala upp. Ett system med flera agenter skulle däremot kunna ha olika agenter som specialiserar sig på att hitta flyg, boka hotell och boka hyrbilar. Det skulle göra systemet mer modulärt, enklare att underhålla och skalbart.

Jämför detta med en resebyrå som drivs som en liten familjeägd butik kontra en resebyrå som drivs som en franchisekedja. Den familjeägda butiken skulle ha en enda agent som hanterar alla delar av resebokningen, medan franchisekedjan skulle ha olika agenter som hanterar olika delar av resebokningen.

## Byggstenar för att implementera designmönstret med flera agenter

Innan du kan implementera designmönstret med flera agenter behöver du förstå de byggstenar som mönstret består av.

Låt oss konkretisera detta genom att återigen titta på exemplet med att boka en resa åt en användare. I det här fallet omfattar byggstenarna:

- **Agentkommunikation**: Agenter som hittar flyg, bokar hotell och hyrbilar behöver kommunicera och dela information om användarens önskemål och begränsningar. Du behöver bestämma vilka protokoll och metoder som ska användas för kommunikationen. Konkret innebär det att agenten som hittar flyg behöver kommunicera med agenten som bokar hotell för att säkerställa att hotellet bokas för samma datum som flyget. Det betyder att agenterna behöver dela information om användarens resdatum, så du behöver bestämma *vilka agenter som delar information och hur de delar den*.
- **Samordningsmekanismer**: Agenterna behöver samordna sina handlingar för att säkerställa att användarens önskemål och begränsningar uppfylls. Ett önskemål från användaren kan vara att hotellet ska ligga nära flygplatsen, medan en begränsning kan vara att hyrbilar bara finns tillgängliga på flygplatsen. Det innebär att agenten som bokar hotell behöver samordna sig med agenten som bokar hyrbilar för att säkerställa att användarens önskemål och begränsningar uppfylls. Det betyder att du behöver bestämma *hur agenterna samordnar sina handlingar*.
- **Agentarkitektur**: Agenterna behöver ha en intern struktur som gör att de kan fatta beslut och lära sig av sina interaktioner med användaren. Det innebär att agenten som hittar flyg behöver ha en intern struktur för att fatta beslut om vilka flyg den ska rekommendera till användaren. Det betyder att du behöver bestämma *hur agenterna fattar beslut och lär sig av sina interaktioner med användaren*. Ett exempel på hur en agent lär sig och blir bättre är att agenten som hittar flyg kan använda en maskininlärningsmodell för att rekommendera flyg utifrån användarens tidigare önskemål.
- **Insyn i interaktioner mellan flera agenter**: Du behöver kunna se hur de olika agenterna interagerar med varandra. Det innebär att du behöver verktyg och tekniker för att spåra agenternas aktiviteter och interaktioner. Det kan till exempel göras med loggnings- och övervakningsverktyg, visualiseringsverktyg och prestandamått.
- **Mönster för flera agenter**: Det finns olika mönster för att implementera system med flera agenter, till exempel centraliserade, decentraliserade och hybrida arkitekturer. Du behöver välja det mönster som passar ditt användningsfall bäst.
- **Människa i loopen**: I de flesta fall kommer en människa att ingå i loopen, och du behöver instruera agenterna om när de ska be om mänsklig hjälp. Det kan till exempel handla om att en användare efterfrågar ett visst hotell eller flyg som agenterna inte har rekommenderat, eller ber om en bekräftelse innan ett flyg eller hotell bokas.

## Insyn i interaktioner mellan flera agenter

Det är viktigt att du kan se hur de olika agenterna interagerar med varandra. Den här insynen är avgörande för felsökning, optimering och för att säkerställa att systemet fungerar effektivt som helhet. För att uppnå detta behöver du verktyg och tekniker för att spåra agenternas aktiviteter och interaktioner. Det kan till exempel göras med loggnings- och övervakningsverktyg, visualiseringsverktyg och prestandamått.

När du till exempel bokar en resa åt en användare kan du ha en instrumentpanel som visar statusen för varje agent, användarens önskemål och begränsningar samt interaktionerna mellan agenterna. Instrumentpanelen kan visa användarens resdatum, flygen som flygagenten rekommenderar, hotellen som hotellagenten rekommenderar och hyrbilarna som hyrbilsagenten rekommenderar. Det ger dig en tydlig bild av hur agenterna interagerar med varandra och om användarens önskemål och begränsningar uppfylls.

Låt oss titta närmare på var och en av dessa aspekter.

- **Loggnings- och övervakningsverktyg**: Du bör logga varje åtgärd som en agent utför. En loggpost kan innehålla information om vilken agent som utförde åtgärden, vilken åtgärd som utfördes, när den utfördes och vad resultatet blev. Informationen kan sedan användas för felsökning, optimering och annat.

- **Visualiseringsverktyg**: Visualiseringsverktyg kan hjälpa dig att se interaktionerna mellan agenter på ett mer intuitivt sätt. Du kan till exempel ha en graf som visar informationsflödet mellan agenter. Det kan hjälpa dig att identifiera flaskhalsar, ineffektivitet och andra problem i systemet.

- **Prestandamått**: Prestandamått kan hjälpa dig att följa hur effektivt systemet med flera agenter fungerar. Du kan till exempel mäta hur lång tid det tar att slutföra en uppgift, hur många uppgifter som slutförs per tidsenhet och hur träffsäkra agenternas rekommendationer är. Den här informationen kan hjälpa dig att identifiera områden som kan förbättras och optimera systemet.

## Mönster för flera agenter

Låt oss gå igenom några konkreta mönster som vi kan använda för att skapa appar med flera agenter. Här är några intressanta mönster att överväga:

### Gruppchatt

Det här mönstret är användbart när du vill skapa en gruppchatt där flera agenter kan kommunicera med varandra. Typiska användningsområden är teamsamarbete, kundsupport och sociala nätverk.

I det här mönstret representerar varje agent en användare i gruppchatten, och meddelanden utbyts mellan agenterna med hjälp av ett meddelandeprotokoll. Agenterna kan skicka meddelanden till gruppchatten, ta emot meddelanden från gruppchatten och svara på meddelanden från andra agenter.

Mönstret kan implementeras med en centraliserad arkitektur där alla meddelanden skickas via en central server, eller med en decentraliserad arkitektur där meddelanden utbyts direkt.

![Gruppchatt](../../../translated_images/sv/multi-agent-group-chat.ec10f4cde556babd.webp)

### Överlämning

Det här mönstret är användbart när du vill skapa en app där flera agenter kan överlämna uppgifter till varandra.

Typiska användningsområden för det här mönstret är kundsupport, uppgiftshantering och automatisering av arbetsflöden.

I det här mönstret representerar varje agent en uppgift eller ett steg i ett arbetsflöde, och agenterna kan överlämna uppgifter till andra agenter enligt fördefinierade regler.

![Överlämning](../../../translated_images/sv/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Samarbetsbaserad filtrering

Det här mönstret är användbart när du vill skapa en app där flera agenter kan samarbeta för att ge användarna rekommendationer.

Anledningen till att använda flera agenter för samarbete är att varje agent kan ha olika sakkunskaper och bidra till rekommendationsprocessen på olika sätt.

Låt oss ta ett exempel där en användare vill få en rekommendation om vilken aktie som är bäst att köpa på aktiemarknaden.

- **Branschexpert**:. En agent kan vara expert på en viss bransch.
- **Teknisk analys**: En annan agent kan vara expert på teknisk analys.
- **Fundamental analys**: och ytterligare en agent kan vara expert på fundamental analys. Genom att samarbeta kan agenterna ge användaren en mer heltäckande rekommendation.

![Rekommendation](../../../translated_images/sv/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: återbetalningsprocess

Tänk dig ett scenario där en kund försöker få återbetalning för en produkt. Flera agenter kan vara inblandade i processen, men låt oss dela upp dem i agenter som är specifika för processen och generella agenter som kan användas i andra processer.

**Agenter som är specifika för återbetalningsprocessen**:

Nedan följer några agenter som kan vara inblandade i återbetalningsprocessen:

- **Kundagent**: Den här agenten representerar kunden och ansvarar för att inleda återbetalningsprocessen.
- **Säljaragent**: Den här agenten representerar säljaren och ansvarar för att behandla återbetalningen.
- **Betalningsagent**: Den här agenten representerar betalningsprocessen och ansvarar för att återbetala kundens betalning.
- **Lösningsagent**: Den här agenten representerar lösningsprocessen och ansvarar för att lösa eventuella problem som uppstår under återbetalningsprocessen.
- **Efterlevnadsagent**: Den här agenten representerar efterlevnadsprocessen och ansvarar för att säkerställa att återbetalningsprocessen följer regler och policyer.

**Generella agenter**:

De här agenterna kan användas i andra delar av verksamheten.

- **Fraktagent**: Den här agenten representerar fraktprocessen och ansvarar för att skicka tillbaka produkten till säljaren. Agenten kan användas både för återbetalningsprocessen och för allmän frakt av en produkt, till exempel efter ett köp.
- **Feedbackagent**: Den här agenten representerar feedbackprocessen och ansvarar för att samla in feedback från kunden. Feedback kan samlas in när som helst, inte bara under återbetalningsprocessen.
- **Eskaleringsagent**: Den här agenten representerar eskaleringsprocessen och ansvarar för att eskalera problem till en högre supportnivå. Du kan använda den här typen av agent i alla processer där ett problem behöver eskaleras.
- **Aviseringsagent**: Den här agenten representerar aviseringsprocessen och ansvarar för att skicka aviseringar till kunden i olika skeden av återbetalningsprocessen.
- **Analysagent**: Den här agenten representerar analysprocessen och ansvarar för att analysera data som rör återbetalningsprocessen.
- **Revisionsagent**: Den här agenten representerar revisionsprocessen och ansvarar för att granska återbetalningsprocessen för att säkerställa att den genomförs korrekt.
- **Rapporteringsagent**: Den här agenten representerar rapporteringsprocessen och ansvarar för att skapa rapporter om återbetalningsprocessen.
- **Kunskapsagent**: Den här agenten representerar kunskapsprocessen och ansvarar för att underhålla en kunskapsbas med information om återbetalningsprocessen. Agenten kan ha kunskap både om återbetalningar och om andra delar av verksamheten.
- **Säkerhetsagent**: Den här agenten representerar säkerhetsprocessen och ansvarar för att säkerställa att återbetalningsprocessen är säker.
- **Kvalitetsagent**: Den här agenten representerar kvalitetsprocessen och ansvarar för att säkerställa kvaliteten i återbetalningsprocessen.

Det finns en hel del agenter i listan ovan, både sådana som är specifika för återbetalningsprocessen och generella agenter som kan användas i andra delar av verksamheten. Förhoppningsvis ger detta dig en uppfattning om hur du kan avgöra vilka agenter du ska använda i ditt system med flera agenter.

## Uppgift

Utforma ett system med flera agenter för en kundsupportprocess. Identifiera vilka agenter som ingår i processen, deras roller och ansvarsområden samt hur de samverkar. Tänk på både agenter som är specifika för kundsupportprocessen och generella agenter som kan användas i andra delar av verksamheten.

> Fundera lite innan du läser följande lösning – du kanske behöver fler agenter än du tror.

> TIPS: Tänk på de olika stegen i kundsupportprocessen och fundera också på vilka agenter som behövs för alla system.

## Lösning

[Lösning](./solution/solution.md)

## Kunskapsfrågor

### Fråga 1

Vilket scenario passar bäst för ett system med flera agenter?

- [ ] A1: En supportbot besvarar vanliga frågor med hjälp av en kunskapsbas och ett litet antal verktyg.
- [ ] A2: Ett arbetsflöde för återbetalningar kräver separata roller för bedrägeribekämpning, betalningar och regelefterlevnad, var och en med egna verktyg, och resultaten måste samordnas.
- [ ] A3: Samma enkla klassificeringsförfrågan kommer in tusentals gånger i timmen.

### Fråga 2

När är en enda agent vanligtvis det bättre valet?

- [ ] A1: Uppgiften kan hanteras med en uppsättning instruktioner och verktyg, utan överlämningar till specialister.
- [ ] A2: Agenten har tillgång till fler än ett verktyg.
- [ ] A3: Arbetsflödet kräver separata roller med olika behörigheter och oberoende granskningsspår.

[Lösning på kunskapsfrågorna](./solution/solution-quiz.md)

## Sammanfattning

I den här lektionen har vi gått igenom designmönstret med flera agenter, inklusive i vilka scenarier det passar att använda flera agenter, fördelarna med att använda flera agenter i stället för en enda agent, byggstenarna för att implementera designmönstret med flera agenter och hur du får insyn i hur agenterna samverkar.

### Har du fler frågor om designmönstret med flera agenter?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentation för Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentiska designmönster</a>


## Föregående lektion

[Planeringsdesign](../07-planning-design/README.md)

## Nästa lektion

[Metakognition hos AI-agenter](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->