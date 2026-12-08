[![Design med flera agenter](../../../translated_images/sv/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klicka på bilden ovan för att se en video av lektionen)_

# Designmönster med flera agenter

Så snart du börjar arbeta med ett projekt som omfattar flera agenter behöver du ta hänsyn till designmönstret med flera agenter. Det kanske dock inte omedelbart är klart när du ska övergå till flera agenter och vilka fördelarna är.

## Introduktion

[Anteckningsboken om flera agenter](./code_samples/08-python-agent-framework.ipynb) använder en Foundry-distribution för alla agenter. Slutför [kurskonfigurationen](../00-course-setup/README.md#verify-your-setup); ingen Bing-anslutning behövs för den här anteckningsboken.

I den här lektionen ska vi försöka besvara följande frågor:

- I vilka scenarier är flera agenter användbara?
- Vilka är fördelarna med att använda flera agenter i stället för en enda agent som utför flera uppgifter?
- Vilka byggstenar ingår i implementeringen av designmönstret med flera agenter?
- Hur får vi insyn i hur de olika agenterna interagerar med varandra?

## Lärandemål

Efter den här lektionen bör du kunna:

- Identifiera scenarier där flera agenter är användbara
- Känna igen fördelarna med att använda flera agenter i stället för en enda agent.
- Förstå byggstenarna som ingår i implementeringen av designmönstret med flera agenter.

Vad är det större sammanhanget?

*Flera agenter är ett designmönster som gör det möjligt för flera agenter att samarbeta för att uppnå ett gemensamt mål*.

Det här mönstret används i stor utsträckning inom olika områden, däribland robotik, autonoma system och distribuerad databehandling.

## Scenarier där flera agenter är användbara

I vilka scenarier är det användbart att använda flera agenter? Det finns många scenarier där det är fördelaktigt att använda flera agenter, särskilt i följande fall:

- **Stora arbetsbelastningar**: Stora arbetsbelastningar kan delas upp i mindre uppgifter och tilldelas olika agenter, vilket möjliggör parallell bearbetning och snabbare slutförande. Ett exempel på detta är en stor databehandlingsuppgift.
- **Komplexa uppgifter**: Komplexa uppgifter kan, precis som stora arbetsbelastningar, delas upp i mindre deluppgifter och tilldelas olika agenter, där varje agent specialiserar sig på en viss aspekt av uppgiften. Ett bra exempel på detta är autonoma fordon där olika agenter hanterar navigering, hinderdetektering och kommunikation med andra fordon.
- **Olika expertområden**: Olika agenter kan ha olika expertområden, vilket gör att de kan hantera olika aspekter av en uppgift mer effektivt än en enda agent. Ett bra exempel på detta är hälso- och sjukvården, där agenter kan hantera diagnostik, behandlingsplaner och patientövervakning.

## Fördelar med att använda flera agenter i stället för en enda agent

Ett system med en enda agent kan fungera bra för enkla uppgifter, men för mer komplexa uppgifter kan användningen av flera agenter ge flera fördelar:

- **Specialisering**: Varje agent kan specialiseras för en specifik uppgift. Bristen på specialisering hos en enda agent innebär att du har en agent som kan göra allt, men som kan bli förvirrad över vad den ska göra när den ställs inför en komplex uppgift. Den kan till exempel utföra en uppgift som den inte är bäst lämpad för.
- **Skalbarhet**: Det är lättare att skala system genom att lägga till fler agenter än genom att överbelasta en enda agent.
- **Feltolerans**: Om en agent slutar fungera kan de andra fortsätta att fungera, vilket säkerställer systemets tillförlitlighet.

Ta ett exempel: vi ska boka en resa åt en användare. Ett system med en enda agent måste hantera alla aspekter av resebokningen, från att hitta flyg till att boka hotell och hyrbilar. För att klara detta med en enda agent måste agenten ha verktyg för att hantera alla dessa uppgifter. Det kan leda till ett komplext och monolitiskt system som är svårt att underhålla och skala. Ett system med flera agenter skulle däremot kunna ha olika agenter som är specialiserade på att hitta flyg, boka hotell och boka hyrbilar. Det skulle göra systemet mer modulärt, enklare att underhålla och skalbart.

Jämför detta med en resebyrå som drivs som en familjeägd butik, jämfört med en resebyrå som drivs som en franchisekedja. Den familjeägda butiken skulle ha en enda agent som hanterar alla aspekter av resebokningen, medan franchisekedjan skulle ha olika agenter som hanterar olika aspekter av resebokningen.

## Byggstenar för att implementera designmönstret med flera agenter

Innan du kan implementera designmönstret med flera agenter behöver du förstå vilka byggstenar som utgör mönstret.

Låt oss konkretisera detta genom att återigen titta på exemplet med att boka en resa åt en användare. I det här fallet omfattar byggstenarna:

- **Agentkommunikation**: Agenter som hittar flyg, bokar hotell och bokar hyrbilar behöver kommunicera och dela information om användarens önskemål och begränsningar. Du behöver bestämma vilka protokoll och metoder som ska användas för kommunikationen. Konkret innebär det att agenten som hittar flyg behöver kommunicera med agenten som bokar hotell för att säkerställa att hotellet bokas för samma datum som flyget. Det betyder att agenterna behöver dela information om användarens resedatum, vilket innebär att du behöver bestämma *vilka agenter som delar information och hur de delar information*.
- **Samordningsmekanismer**: Agenter behöver samordna sina handlingar för att säkerställa att användarens önskemål och begränsningar uppfylls. Användaren kan till exempel vilja ha ett hotell nära flygplatsen, medan en begränsning kan vara att hyrbilar bara finns tillgängliga på flygplatsen. Det innebär att agenten som bokar hotell behöver samordna med agenten som bokar hyrbilar för att säkerställa att användarens önskemål och begränsningar uppfylls. Det betyder att du behöver bestämma *hur agenterna samordnar sina handlingar*.
- **Agentarkitektur**: Agenter behöver ha en intern struktur för att fatta beslut och lära sig av sina interaktioner med användaren. Det innebär att agenten som hittar flyg behöver ha en intern struktur för att fatta beslut om vilka flyg den ska rekommendera till användaren. Det betyder att du behöver bestämma *hur agenterna fattar beslut och lär sig av sina interaktioner med användaren*. Ett exempel på hur en agent lär sig och förbättras är att agenten som hittar flyg kan använda en maskininlärningsmodell för att rekommendera flyg till användaren utifrån dennes tidigare önskemål.
- **Insyn i interaktioner mellan flera agenter**: Du behöver kunna se hur de olika agenterna interagerar med varandra. Det innebär att du behöver verktyg och tekniker för att spåra agenternas aktiviteter och interaktioner. Det kan handla om loggnings- och övervakningsverktyg, visualiseringsverktyg och prestandamått.
- **Mönster för flera agenter**: Det finns olika mönster för att implementera system med flera agenter, till exempel centraliserade, decentraliserade och hybrida arkitekturer. Du behöver bestämma vilket mönster som passar bäst för ditt användningsfall.
- **Människa i loopen**: I de flesta fall har du en människa i loopen och behöver instruera agenterna om när de ska be om mänsklig inblandning. Det kan handla om att en användare ber om ett visst hotell eller flyg som agenterna inte har rekommenderat, eller ber om en bekräftelse innan ett flyg eller hotell bokas.

## Insyn i interaktioner mellan flera agenter

Det är viktigt att du kan se hur de olika agenterna interagerar med varandra. Den här insynen är avgörande för felsökning, optimering och för att säkerställa systemets övergripande effektivitet. För att uppnå detta behöver du verktyg och tekniker för att spåra agenternas aktiviteter och interaktioner. Det kan handla om loggnings- och övervakningsverktyg, visualiseringsverktyg och prestandamått.

I exemplet med att boka en resa åt en användare skulle du till exempel kunna ha en instrumentpanel som visar varje agents status, användarens önskemål och begränsningar samt interaktionerna mellan agenterna. Instrumentpanelen skulle kunna visa användarens resedatum, flygen som flygagenten rekommenderar, hotellen som hotellagenten rekommenderar och hyrbilarna som hyrbilsagenten rekommenderar. Då får du en tydlig bild av hur agenterna interagerar med varandra och om användarens önskemål och begränsningar uppfylls.

Låt oss titta närmare på var och en av dessa aspekter.

- **Loggnings- och övervakningsverktyg**: Du bör logga varje åtgärd som en agent utför. En loggpost kan innehålla information om vilken agent som utförde åtgärden, vilken åtgärd som utfördes, när åtgärden utfördes och vad resultatet blev. Informationen kan sedan användas för felsökning, optimering med mera.

- **Visualiseringsverktyg**: Visualiseringsverktyg kan hjälpa dig att se interaktionerna mellan agenter på ett mer intuitivt sätt. Du kan till exempel ha en graf som visar informationsflödet mellan agenter. Det kan hjälpa dig att identifiera flaskhalsar, ineffektivitet och andra problem i systemet.

- **Prestandamått**: Prestandamått kan hjälpa dig att följa upp hur effektivt systemet med flera agenter fungerar. Du kan till exempel mäta tiden det tar att slutföra en uppgift, antalet uppgifter som slutförs per tidsenhet och hur träffsäkra rekommendationerna från agenterna är. Informationen kan hjälpa dig att hitta förbättringsområden och optimera systemet.

## Mönster för flera agenter

Låt oss gå igenom några konkreta mönster som vi kan använda för att skapa appar med flera agenter. Här är några intressanta mönster som är värda att överväga:

### Gruppchatt

Det här mönstret är användbart när du vill skapa en gruppchatt där flera agenter kan kommunicera med varandra. Vanliga användningsfall för det här mönstret är teamsamarbete, kundsupport och sociala nätverk.

I det här mönstret representerar varje agent en användare i gruppchatten och meddelanden utbyts mellan agenterna med hjälp av ett meddelandeprotokoll. Agenterna kan skicka meddelanden till gruppchatten, ta emot meddelanden från gruppchatten och svara på meddelanden från andra agenter.

Det här mönstret kan implementeras med en centraliserad arkitektur där alla meddelanden skickas via en central server, eller med en decentraliserad arkitektur där meddelanden utbyts direkt.

![Gruppchatt](../../../translated_images/sv/multi-agent-group-chat.ec10f4cde556babd.webp)

### Överlämning

Det här mönstret är användbart när du vill skapa en app där flera agenter kan lämna över uppgifter till varandra.

Vanliga användningsfall för det här mönstret är kundsupport, uppgiftshantering och automatisering av arbetsflöden.

I det här mönstret representerar varje agent en uppgift eller ett steg i ett arbetsflöde, och agenter kan lämna över uppgifter till andra agenter utifrån fördefinierade regler.

![Överlämning](../../../translated_images/sv/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Samarbetsfiltrering

Det här mönstret är användbart när du vill skapa en app där flera agenter kan samarbeta för att ge användarna rekommendationer.

Anledningen till att låta flera agenter samarbeta är att varje agent kan ha olika expertkunskaper och bidra till rekommendationsprocessen på olika sätt.

Ta ett exempel där en användare vill ha en rekommendation om vilken aktie som är bäst att köpa på aktiemarknaden.

- **Branschexpert**:. En agent kan vara expert inom en viss bransch.
- **Teknisk analys**: En annan agent kan vara expert på teknisk analys.
- **Fundamental analys**: och ytterligare en agent kan vara expert på fundamental analys. Genom att samarbeta kan agenterna ge användaren en mer heltäckande rekommendation.

![Rekommendation](../../../translated_images/sv/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: Återbetalningsprocess

Tänk dig ett scenario där en kund försöker få återbetalning för en produkt. Flera agenter kan vara involverade i processen, men låt oss dela upp dem i agenter som är specifika för den här processen och generella agenter som kan användas i andra processer.

**Agenter som är specifika för återbetalningsprocessen**:

Här följer några agenter som kan vara involverade i återbetalningsprocessen:

- **Kundagent**: Den här agenten representerar kunden och ansvarar för att inleda återbetalningsprocessen.
- **Säljaragent**: Den här agenten representerar säljaren och ansvarar för att behandla återbetalningen.
- **Betalningsagent**: Den här agenten representerar betalningsprocessen och ansvarar för att återbetala kundens betalning.
- **Lösningsagent**: Den här agenten representerar lösningsprocessen och ansvarar för att lösa eventuella problem som uppstår under återbetalningsprocessen.
- **Efterlevnadsagent**: Den här agenten representerar efterlevnadsprocessen och ansvarar för att säkerställa att återbetalningsprocessen följer regler och policyer.

**Generella agenter**:

Dessa agenter kan användas av andra delar av verksamheten.

- **Fraktagent**: Den här agenten representerar fraktprocessen och ansvarar för att skicka tillbaka produkten till säljaren. Agenten kan användas både för återbetalningsprocessen och för allmän frakt av en produkt, till exempel i samband med ett köp.
- **Återkopplingsagent**: Den här agenten representerar återkopplingsprocessen och ansvarar för att samla in återkoppling från kunden. Återkoppling kan samlas in när som helst, inte bara under återbetalningsprocessen.
- **Eskaleringsagent**: Den här agenten representerar eskaleringsprocessen och ansvarar för att eskalera problem till en högre supportnivå. Du kan använda den här typen av agent i alla processer där ett problem behöver eskaleras.
- **Aviseringsagent**: Den här agenten representerar aviseringsprocessen och ansvarar för att skicka aviseringar till kunden vid olika steg i återbetalningsprocessen.
- **Analysagent**: Den här agenten representerar analysprocessen och ansvarar för att analysera data som rör återbetalningsprocessen.
- **Granskningsagent**: Den här agenten representerar granskningsprocessen och ansvarar för att granska återbetalningsprocessen för att säkerställa att den genomförs korrekt.
- **Rapporteringsagent**: Den här agenten representerar rapporteringsprocessen och ansvarar för att skapa rapporter om återbetalningsprocessen.
- **Kunskapsagent**: Den här agenten representerar kunskapsprocessen och ansvarar för att underhålla en kunskapsbas med information om återbetalningsprocessen. Agenten kan ha kunskap om både återbetalningar och andra delar av verksamheten.
- **Säkerhetsagent**: Den här agenten representerar säkerhetsprocessen och ansvarar för att säkerställa återbetalningsprocessens säkerhet.
- **Kvalitetsagent**: Den här agenten representerar kvalitetsprocessen och ansvarar för att säkerställa kvaliteten på återbetalningsprocessen.

Tidigare listades ganska många agenter, både för den specifika återbetalningsprocessen och generella agenter som kan användas i andra delar av verksamheten. Förhoppningsvis ger detta dig en uppfattning om hur du kan avgöra vilka agenter du ska använda i ditt system med flera agenter.

## Uppgift

Utforma ett multiagentsystem för en kundsupportprocess. Identifiera vilka agenter som ingår i processen, deras roller och ansvarsområden samt hur de samverkar med varandra. Ta hänsyn till både agenter som är specifika för kundsupportprocessen och generella agenter som kan användas i andra delar av din verksamhet.

> Fundera lite innan du läser lösningen nedan. Du kan behöva fler agenter än du tror.

> TIPS: Tänk på de olika stegen i kundsupportprocessen och fundera också på vilka agenter som behövs i alla system.

## Lösning

[Lösning](./solution/solution.md)

## Kunskapskontroller

### Fråga 1

Vilket scenario passar bäst för ett multiagentsystem?

- [ ] A1: En supportbot besvarar vanliga frågor med hjälp av en kunskapsbas och en liten uppsättning verktyg.
- [ ] A2: Ett återbetalningsflöde kräver separata roller för bedrägeribekämpning, betalningar och regelefterlevnad, var och en med egna verktyg, och deras resultat måste samordnas.
- [ ] A3: Samma enkla klassificeringsförfrågan kommer in tusentals gånger i timmen.

### Fråga 2

När är en enskild agent vanligtvis det bättre valet?

- [ ] A1: Uppgiften kan hanteras med en uppsättning instruktioner och verktyg, utan överlämningar till specialister.
- [ ] A2: Agenten har tillgång till fler än ett verktyg.
- [ ] A3: Arbetsflödet kräver separata roller med olika behörigheter och oberoende granskningsspår.

[Lösning på quizet](./solution/solution-quiz.md)

## Sammanfattning

I den här lektionen har vi tittat på designmönstret för multiagentsystem, bland annat i vilka scenarier multiagentsystem är lämpliga, fördelarna med att använda flera agenter i stället för en enda agent, byggstenarna för att implementera designmönstret för multiagentsystem och hur man får insyn i hur flera agenter samverkar med varandra.

### Har du fler frågor om designmönstret för multiagentsystem?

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