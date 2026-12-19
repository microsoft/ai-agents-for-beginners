[![Agentisk RAG](../../../translated_images/sv/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_

# Agentisk RAG

Den här lektionen ger en omfattande översikt över agentisk Retrieval-Augmented Generation (Agentisk RAG), ett framväxande AI-paradigm där stora språkmodeller (LLM:er) självständigt planerar sina nästa steg samtidigt som de hämtar information från externa källor. Till skillnad från statiska mönster där hämtning följs av läsning innebär agentisk RAG iterativa anrop till LLM:en, varvat med verktygs- eller funktionsanrop och strukturerade utdata. Systemet utvärderar resultaten, förfinar frågor, anropar fler verktyg vid behov och fortsätter denna cykel tills en tillfredsställande lösning har uppnåtts.

## Introduktion

För [Python-anteckningsboken](./code_samples/05-python-agent-framework.ipynb), slutför [konfigurationen av Foundry-anteckningsboken](../00-course-setup/README.md#verify-your-setup). Kunskapsbasen finns i minnet: ingen Azure AI Search-tjänst, inget index och ingen nyckel behövs.

I den här lektionen går vi igenom

- **Förstå agentisk RAG:**  Lär dig om det framväxande AI-paradigmet där stora språkmodeller (LLM:er) självständigt planerar sina nästa steg samtidigt som de hämtar information från externa datakällor.
- **Förstå iterativt skapare–granskare-arbetssätt:** Förstå loopen med iterativa anrop till LLM:en, varvat med verktygs- eller funktionsanrop och strukturerade utdata, utformad för att förbättra korrektheten och hantera felaktigt formulerade frågor.
- **Utforska praktiska tillämpningar:** Identifiera situationer där agentisk RAG kommer till sin rätt, till exempel miljöer där korrekthet prioriteras, komplexa databasinteraktioner och långa arbetsflöden.

## Lärandemål

När du har slutfört den här lektionen kommer du att kunna/förstå:

- **Förstå agentisk RAG:** Lär dig om det framväxande AI-paradigmet där stora språkmodeller (LLM:er) självständigt planerar sina nästa steg samtidigt som de hämtar information från externa datakällor.
- **Iterativt skapare–granskare-arbetssätt:** Förstå konceptet med en loop av iterativa anrop till LLM:en, varvat med verktygs- eller funktionsanrop och strukturerade utdata, utformad för att förbättra korrektheten och hantera felaktigt formulerade frågor.
- **Ta ägarskap över resonemangsprocessen:** Förstå systemets förmåga att ta ägarskap över sin resonemangsprocess och fatta beslut om hur problem ska hanteras utan att förlita sig på fördefinierade vägar.
- **Arbetsflöde:** Förstå hur en agentisk modell självständigt beslutar sig för att hämta rapporter om marknadstrender, identifiera konkurrentdata, jämföra interna försäljningsmått, sammanställa resultat och utvärdera strategin.
- **Iterativa loopar, verktygsintegrering och minne:** Lär dig om systemets beroende av ett interaktionsmönster i loopform, där tillstånd och minne bevaras mellan stegen för att undvika upprepade loopar och fatta välgrundade beslut.
- **Hantera fellägen och självkorrigering:** Utforska systemets robusta självkorrigeringsmekanismer, däribland att iterera och skicka nya frågor, använda diagnostikverktyg och ta hjälp av mänsklig tillsyn.
- **Gränser för handlingsfrihet:** Förstå begränsningarna hos agentisk RAG, med fokus på domänspecifik autonomi, beroende av infrastruktur och efterlevnad av skyddsräcken.
- **Praktiska användningsfall och värde:** Identifiera situationer där agentisk RAG kommer till sin rätt, till exempel miljöer där korrekthet prioriteras, komplexa databasinteraktioner och långa arbetsflöden.
- **Styrning, transparens och tillit:** Lär dig om vikten av styrning och transparens, inklusive förklarbart resonemang, kontroll av bias och mänsklig tillsyn.

## Vad är agentisk RAG?

Agentisk Retrieval-Augmented Generation (Agentisk RAG) är ett framväxande AI-paradigm där stora språkmodeller (LLM:er) självständigt planerar sina nästa steg samtidigt som de hämtar information från externa källor. Till skillnad från statiska mönster där hämtning följs av läsning innebär agentisk RAG iterativa anrop till LLM:en, varvat med verktygs- eller funktionsanrop och strukturerade utdata. Systemet utvärderar resultaten, förfinar frågor, anropar fler verktyg vid behov och fortsätter denna cykel tills en tillfredsställande lösning har uppnåtts. Detta iterativa skapare–granskare-arbetssätt förbättrar korrektheten, hanterar felaktigt formulerade frågor och säkerställer resultat av hög kvalitet.

Systemet tar aktivt ägarskap över sin resonemangsprocess genom att formulera om misslyckade frågor, välja andra metoder för informationshämtning och integrera flera verktyg – till exempel vektorsökning i Azure AI Search, SQL-databaser eller anpassade API:er – innan det färdigställer sitt svar. Det som utmärker ett agentiskt system är dess förmåga att ta ägarskap över sin resonemangsprocess. Traditionella RAG-implementeringar förlitar sig på fördefinierade vägar, men ett agentiskt system avgör självständigt ordningsföljden för stegen utifrån kvaliteten på den information det hittar.

## Definiera agentisk Retrieval-Augmented Generation (Agentisk RAG)

Agentisk Retrieval-Augmented Generation (Agentisk RAG) är ett framväxande paradigm inom AI-utveckling där LLM:er inte bara hämtar information från externa datakällor utan också självständigt planerar sina nästa steg. Till skillnad från statiska mönster där hämtning följs av läsning eller noggrant skriptade promptsekvenser innebär agentisk RAG en loop med iterativa anrop till LLM:en, varvat med verktygs- eller funktionsanrop och strukturerade utdata. Vid varje steg utvärderar systemet resultaten det har fått, avgör om frågorna behöver förfinas, anropar fler verktyg vid behov och fortsätter denna cykel tills det uppnår en tillfredsställande lösning.

Det här iterativa skapare–granskare-arbetssättet är utformat för att förbättra korrektheten och hantera felaktigt formulerade frågor till strukturerade databaser (t.ex. NL2SQL), samt säkerställa balanserade resultat av hög kvalitet. I stället för att enbart förlita sig på noggrant utformade promptkedjor tar systemet aktivt ägarskap över sin resonemangsprocess. Det kan formulera om frågor som misslyckas, välja andra metoder för informationshämtning och integrera flera verktyg – till exempel vektorsökning i Azure AI Search, SQL-databaser eller anpassade API:er – innan det färdigställer sitt svar. Därmed behövs inga alltför komplexa orkestreringsramverk. I stället kan en relativt enkel loop med ”LLM-anrop → verktygsanvändning → LLM-anrop → …” ge sofistikerade och välgrundade resultat.

![Agentisk RAG:s kärnloop](../../../translated_images/sv/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Ta ägarskap över resonemangsprocessen

Det utmärkande draget som gör ett system ”agentiskt” är dess förmåga att ta ägarskap över sin resonemangsprocess. Traditionella RAG-implementeringar är ofta beroende av att människor i förväg definierar en väg för modellen: en tankekedja som anger vad som ska hämtas och när.
Men när ett system verkligen är agentiskt avgör det internt hur problemet ska hanteras. Det utför inte bara ett skript, utan bestämmer självständigt stegens ordningsföljd utifrån kvaliteten på informationen det hittar.
Om det till exempel får i uppgift att skapa en produktlanseringsstrategi förlitar det sig inte enbart på en prompt som beskriver hela arbetsflödet för research och beslutsfattande. I stället beslutar den agentiska modellen självständigt att:

1. Hämta aktuella rapporter om marknadstrender med Bing Web Grounding
2. Identifiera relevanta konkurrentdata med Azure AI Search.
3.	Jämföra historiska interna försäljningsmått med Azure SQL Database.
4. Sammanställa resultaten till en enhetlig strategi som orkestreras via Azure OpenAI Service.
5.	Utvärdera strategin för att upptäcka luckor eller motsägelser och vid behov påbörja en ny omgång informationshämtning.
Alla dessa steg – att förfina frågor, välja källor och iterera tills modellen är ”nöjd” med svaret – bestäms av modellen, inte av ett skript som en människa har skrivit i förväg.

## Iterativa loopar, verktygsintegrering och minne

![Arkitektur för verktygsintegrering](../../../translated_images/sv/tool-integration.0f569710b5c17c10.webp)

Ett agentiskt system bygger på ett interaktionsmönster i loopform:

- **Inledande anrop:** Användarens mål (dvs. användarprompten) presenteras för LLM:en.
- **Anrop av verktyg:** Om modellen upptäcker att information saknas eller att instruktionerna är tvetydiga väljer den ett verktyg eller en metod för informationshämtning – till exempel en fråga till en vektordatabas (t.ex. hybridsökning i Azure AI Search bland privata data) eller ett strukturerat SQL-anrop – för att samla in mer sammanhang.
- **Bedömning och förfining:** Efter att ha granskat de returnerade uppgifterna avgör modellen om informationen räcker. Om den inte gör det förfinar den frågan, provar ett annat verktyg eller ändrar sitt tillvägagångssätt.
- **Upprepa tills svaret är tillfredsställande:** Den här cykeln fortsätter tills modellen bedömer att den har tillräcklig tydlighet och evidens för att ge ett slutligt, välgrundat svar.
- **Minne och tillstånd:** Eftersom systemet bevarar tillstånd och minne mellan stegen kan det komma ihåg tidigare försök och deras resultat, undvika upprepade loopar och fatta mer välgrundade beslut under arbetets gång.

Med tiden skapar detta en känsla av växande förståelse, vilket gör att modellen kan hantera komplexa uppgifter i flera steg utan att en människa ständigt behöver ingripa eller omforma prompten.

## Hantera fellägen och självkorrigering

Agentisk RAG:s autonomi omfattar också robusta självkorrigeringsmekanismer. När systemet stöter på återvändsgränder – till exempel när det hämtar irrelevanta dokument eller stöter på felaktigt formulerade frågor – kan det:

- **Iterera och skicka en ny fråga:** I stället för att ge svar med lågt värde försöker modellen med nya sökstrategier, skriver om databasfrågor eller undersöker alternativa datauppsättningar.
- **Använda diagnostikverktyg:** Systemet kan anropa fler funktioner som hjälper det att felsöka sina resonemangssteg eller bekräfta att hämtade data är korrekta. Verktyg som Azure AI Tracing kommer att vara viktiga för robust observerbarhet och övervakning.
- **Ta hjälp av mänsklig tillsyn:** I situationer med höga insatser eller upprepade misslyckanden kan modellen flagga osäkerhet och be om vägledning från en människa. När människan ger korrigerande återkoppling kan modellen använda den lärdomen framöver.

Det här iterativa och dynamiska arbetssättet gör att modellen kan förbättras kontinuerligt. Det säkerställer att den inte bara är ett system som gör ett enda försök, utan ett system som lär sig av sina misstag under en session.

![Mekanism för självkorrigering](../../../translated_images/sv/self-correction.da87f3783b7f174b.webp)

## Gränser för handlingsfrihet

Trots sin autonomi inom en uppgift är agentisk RAG inte jämförbar med artificiell generell intelligens. Dess ”agentiska” förmågor begränsas av de verktyg, datakällor och policyer som mänskliga utvecklare tillhandahåller. Den kan inte uppfinna egna verktyg eller gå utanför de domängränser som har fastställts. I stället är den bra på att dynamiskt orkestrera de resurser som finns tillgängliga.
Viktiga skillnader jämfört med mer avancerade AI-former är bland annat:

1. **Domänspecifik autonomi:** Agentiska RAG-system fokuserar på att uppnå användardefinierade mål inom en känd domän och använder strategier som omskrivning av frågor eller val av verktyg för att förbättra resultaten.
2. **Beroende av infrastruktur:** Systemets förmågor är beroende av de verktyg och data som utvecklarna har integrerat. Det kan inte överskrida dessa gränser utan mänskligt ingripande.
3. **Följa skyddsräcken:** Etiska riktlinjer, regler för efterlevnad och affärspolicyer är fortsatt mycket viktiga. Agentens frihet begränsas alltid av säkerhetsåtgärder och tillsynsmekanismer (förhoppningsvis?)

## Praktiska användningsfall och värde

Agentisk RAG kommer till sin rätt i situationer som kräver iterativ förfining och precision:

1. **Miljöer där korrekthet prioriteras:** Vid efterlevnadskontroller, regulatorisk analys eller juridisk research kan den agentiska modellen upprepade gånger verifiera fakta, konsultera flera källor och skriva om frågor tills den ger ett grundligt granskat svar.
2. **Komplexa databasinteraktioner:** När systemet hanterar strukturerade data där frågor ofta kan misslyckas eller behöva justeras kan det självständigt förfina dem med Azure SQL eller Microsoft Fabric OneLake och säkerställa att den slutliga hämtningen motsvarar användarens avsikt.
3. **Långa arbetsflöden:** Längre sessioner kan utvecklas i takt med att ny information kommer fram. Agentisk RAG kan kontinuerligt införliva nya data och ändra strategier i takt med att den lär sig mer om problemområdet.

## Styrning, transparens och tillit

När dessa system blir mer autonoma i sitt resonemang blir styrning och transparens avgörande:

- **Förklarbart resonemang:** Modellen kan tillhandahålla en granskningslogg över de frågor den ställde, källorna den konsulterade och resonemangsstegen den tog för att nå sin slutsats. Verktyg som Azure AI Content Safety och Azure AI Tracing / GenAIOps kan bidra till att upprätthålla transparens och minska risker.
- **Kontroll av bias och balanserad informationshämtning:** Utvecklare kan finjustera strategierna för informationshämtning så att balanserade och representativa datakällor beaktas, och regelbundet granska utdata för att upptäcka bias eller skeva mönster med hjälp av anpassade modeller för avancerade datavetenskapliga organisationer som använder Azure Machine Learning.
- **Mänsklig tillsyn och efterlevnad:** Vid känsliga uppgifter är mänsklig granskning fortfarande nödvändig. Agentisk RAG ersätter inte mänskligt omdöme vid beslut med höga insatser – den kompletterar det genom att tillhandahålla mer grundligt granskade alternativ.

Det är viktigt att ha verktyg som ger en tydlig dokumentation av åtgärderna. Utan dem kan det vara mycket svårt att felsöka en process med flera steg. Se följande exempel från Literal AI (företaget bakom Chainlit) på en agentkörning:

![AgentRunExample](../../../translated_images/sv/AgentRunExample.471a94bc40cbdc0c.webp)

## Slutsats

Agentisk RAG är en naturlig vidareutveckling av hur AI-system hanterar komplexa, datatunga uppgifter. Genom att använda ett interaktionsmönster i loopform, självständigt välja verktyg och förfina frågor tills ett resultat av hög kvalitet uppnås går systemet bortom statisk promptföljning och blir en mer anpassningsbar och kontextmedveten beslutsfattare. Även om dess förmågor fortfarande begränsas av infrastrukturer och etiska riktlinjer som människor har definierat möjliggör dessa agentiska funktioner rikare, mer dynamiska och i slutänden mer användbara AI-interaktioner för både företag och slutanvändare.

### Har du fler frågor om agentisk RAG?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementera Retrieval Augmented Generation (RAG) med Azure OpenAI Service: Lär dig hur du använder dina egna data med Azure OpenAI Service. Den här Microsoft Learn-modulen ger en omfattande guide till hur du implementerar RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Utvärdering och observerbarhet i Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Vad är agentisk RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentisk RAG: En komplett guide till agentbaserad Retrieval Augmented Generation – nytt från Generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentisk RAG: få ut mer av din RAG med frågeomformulering och självfrågor! Hugging Face Cookbook för AI med öppen källkod</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Lägg till agentiska lager i RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Kunskapsassistenternas framtid: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Så bygger du agentiska RAG-system</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Skala upp dina AI-agenter med Microsoft Foundry Agent Service</a>

### Akademiska artiklar

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iterativ förfining med självåterkoppling</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: språkagenter med verbal förstärkningsinlärning</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: stora språkmodeller kan självkorrigera med verktygsinteraktiv kritik</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentisk retrieval-augmented generation: en översikt över agentisk RAG</a>

## Röktesta den här agenten (Valfritt)

När du har lärt dig att distribuera agenter i [Lektion 16](../16-deploying-scalable-agents/README.md), kan du röktesta den här lektionens `TravelRAGAgent` — och kontrollera att svaren förblir grundade i kunskapsbasen — med [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) för instruktioner om hur du kör det.

## Föregående lektion

[Designmönster för verktygsanvändning](../04-tool-use/README.md)

## Nästa lektion

[Bygga tillförlitliga AI-agenter](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->