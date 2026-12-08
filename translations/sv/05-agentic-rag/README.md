[![Agentisk RAG](../../../translated_images/sv/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_

# Agentisk RAG

Den här lektionen ger en heltäckande översikt över agentisk generering med hämtad förstärkning (Agentic RAG), ett framväxande AI-paradigm där stora språkmodeller (LLM:er) självständigt planerar sina nästa steg samtidigt som de hämtar information från externa källor. Till skillnad från statiska mönster där information hämtas och sedan läses, innebär Agentic RAG iterativa anrop till LLM:en, varvade med verktygs- eller funktionsanrop och strukturerade utdata. Systemet utvärderar resultaten, förfinar frågor, anropar ytterligare verktyg vid behov och fortsätter denna cykel tills en tillfredsställande lösning har uppnåtts.

## Introduktion

För [Python-notebooken](./code_samples/05-python-agent-framework.ipynb) slutför du [konfigurationen av Foundry-notebooken](../00-course-setup/README.md#verify-your-setup). Dess kunskapsbas finns i minnet: ingen Azure AI Search-tjänst, inget index eller någon nyckel behövs.

Den här lektionen tar upp

- **Förstå Agentic RAG:**  Lär dig om det framväxande AI-paradigmet där stora språkmodeller (LLM:er) självständigt planerar sina nästa steg samtidigt som de hämtar information från externa datakällor.
- **Förstå den iterativa skapare-granskare-metoden:** Förstå loopen med iterativa anrop till LLM:en, varvade med verktygs- eller funktionsanrop och strukturerade utdata, utformad för att förbättra korrektheten och hantera felaktigt utformade frågor.
- **Utforska praktiska tillämpningar:** Identifiera scenarier där Agentic RAG utmärker sig, till exempel miljöer där korrekthet prioriteras, komplexa databasinteraktioner och omfattande arbetsflöden.

## Lärandemål

När du har slutfört den här lektionen vet du hur du/förstår du:

- **Förstå Agentic RAG:** Lär dig om det framväxande AI-paradigmet där stora språkmodeller (LLM:er) självständigt planerar sina nästa steg samtidigt som de hämtar information från externa datakällor.
- **Iterativ skapare-granskare-metod:** Förstå konceptet med en loop av iterativa anrop till LLM:en, varvade med verktygs- eller funktionsanrop och strukturerade utdata, utformad för att förbättra korrektheten och hantera felaktigt utformade frågor.
- **Äga resonemangsprocessen:** Förstå systemets förmåga att äga sin resonemangsprocess och fatta beslut om hur problem ska hanteras utan att förlita sig på fördefinierade vägar.
- **Arbetsflöde:** Förstå hur en agentisk modell självständigt beslutar sig för att hämta rapporter om marknadstrender, identifiera konkurrentdata, korrelera interna försäljningsmått, sammanställa resultat och utvärdera strategin.
- **Iterativa loopar, verktygsintegrering och minne:** Lär dig om systemets beroende av ett interaktionsmönster i loopform, som bevarar tillstånd och minne mellan stegen för att undvika repetitiva loopar och fatta välgrundade beslut.
- **Hantera fellägen och självkorrigering:** Utforska systemets robusta självkorrigeringsmekanismer, bland annat att upprepa och skicka frågor på nytt, använda diagnostikverktyg och ta hjälp av mänsklig tillsyn.
- **Gränser för autonomi:** Förstå begränsningarna hos Agentic RAG, med fokus på domänspecifik autonomi, beroende av infrastruktur och respekt för skyddsräcken.
- **Praktiska användningsfall och värde:** Identifiera scenarier där Agentic RAG utmärker sig, till exempel miljöer där korrekthet prioriteras, komplexa databasinteraktioner och omfattande arbetsflöden.
- **Styrning, transparens och förtroende:** Lär dig om vikten av styrning och transparens, inklusive förklarbara resonemang, bias-kontroll och mänsklig tillsyn.

## Vad är Agentic RAG?

Agentisk generering med hämtad förstärkning (Agentic RAG) är ett framväxande AI-paradigm där stora språkmodeller (LLM:er) självständigt planerar sina nästa steg samtidigt som de hämtar information från externa källor. Till skillnad från statiska mönster där information hämtas och sedan läses, innebär Agentic RAG iterativa anrop till LLM:en, varvade med verktygs- eller funktionsanrop och strukturerade utdata. Systemet utvärderar resultaten, förfinar frågor, anropar ytterligare verktyg vid behov och fortsätter denna cykel tills en tillfredsställande lösning har uppnåtts. Denna iterativa ”skapare-granskare”-metod förbättrar korrektheten, hanterar felaktigt utformade frågor och säkerställer resultat av hög kvalitet.

Systemet äger aktivt sin resonemangsprocess, skriver om frågor som misslyckas, väljer olika hämtningsmetoder och integrerar flera verktyg – till exempel vektorsökning i Azure AI Search, SQL-databaser eller anpassade API:er – innan svaret färdigställs. Den utmärkande egenskapen hos ett agentiskt system är dess förmåga att äga sin resonemangsprocess. Traditionella RAG-implementeringar förlitar sig på fördefinierade vägar, men ett agentiskt system fastställer självständigt stegens ordningsföljd utifrån kvaliteten på den information det hittar.

## Definition av agentisk generering med hämtad förstärkning (Agentic RAG)

Agentisk generering med hämtad förstärkning (Agentic RAG) är ett framväxande paradigm inom AI-utveckling där LLM:er inte bara hämtar information från externa datakällor utan också självständigt planerar sina nästa steg. Till skillnad från statiska mönster där information hämtas och sedan läses, eller noggrant skriptade promptsekvenser, innebär Agentic RAG en loop med iterativa anrop till LLM:en, varvade med verktygs- eller funktionsanrop och strukturerade utdata. Vid varje steg utvärderar systemet de resultat det har fått, beslutar om frågorna ska förfinas, anropar ytterligare verktyg vid behov och fortsätter denna cykel tills det uppnår en tillfredsställande lösning.

Denna iterativa ”skapare-granskare”-metod är utformad för att förbättra korrektheten, hantera felaktigt utformade frågor till strukturerade databaser (t.ex. NL2SQL) och säkerställa balanserade resultat av hög kvalitet. I stället för att enbart förlita sig på noggrant utformade promptkedjor äger systemet aktivt sin resonemangsprocess. Det kan skriva om frågor som misslyckas, välja olika hämtningsmetoder och integrera flera verktyg – till exempel vektorsökning i Azure AI Search, SQL-databaser eller anpassade API:er – innan svaret färdigställs. Detta eliminerar behovet av alltför komplexa orkestreringsramverk. I stället kan en relativt enkel loop med ”LLM-anrop → verktygsanvändning → LLM-anrop → …” ge sofistikerade och välgrundade utdata.

![Agentic RAG:s grundläggande loop](../../../translated_images/sv/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Äga resonemangsprocessen

Den utmärkande egenskapen som gör ett system ”agentiskt” är dess förmåga att äga sin resonemangsprocess. Traditionella RAG-implementeringar är ofta beroende av att människor i förväg definierar en väg för modellen: en tankekedja som beskriver vad som ska hämtas och när.
Men när ett system verkligen är agentiskt avgör det internt hur problemet ska hanteras. Det utför inte bara ett skript, utan fastställer självständigt stegens ordningsföljd utifrån kvaliteten på den information det hittar.
Om det till exempel får i uppgift att skapa en produktlanseringsstrategi förlitar det sig inte enbart på en prompt som beskriver hela arbetsflödet för research och beslutsfattande. I stället beslutar den agentiska modellen självständigt att:

1. Hämta aktuella rapporter om marknadstrender med Bing Web Grounding
2. Identifiera relevanta konkurrentdata med Azure AI Search.
3.	Korrelera historiska interna försäljningsmått med Azure SQL Database.
4. Sammanställa resultaten till en sammanhängande strategi som orkestreras via Azure OpenAI Service.
5.	Utvärdera strategin för att hitta luckor eller inkonsekvenser och vid behov starta ytterligare en hämtningsomgång.
Alla dessa steg – att förfina frågor, välja källor och fortsätta tills modellen är ”nöjd” med svaret – beslutas av modellen, inte av en människa som skriptat dem i förväg.

## Iterativa loopar, verktygsintegrering och minne

![Arkitektur för verktygsintegrering](../../../translated_images/sv/tool-integration.0f569710b5c17c10.webp)

Ett agentiskt system bygger på ett interaktionsmönster i loopform:

- **Första anropet:** Användarens mål (dvs. användarprompten) presenteras för LLM:en.
- **Verktygsanrop:** Om modellen identifierar saknad information eller tvetydiga instruktioner väljer den ett verktyg eller en hämtningsmetod – till exempel en fråga till en vektordatabas (t.ex. Azure AI Search Hybrid search över privata data) eller ett strukturerat SQL-anrop – för att samla in mer kontext.
- **Bedömning och förfining:** Efter att ha granskat de returnerade uppgifterna avgör modellen om informationen räcker. Om inte förfinar den frågan, provar ett annat verktyg eller anpassar sitt tillvägagångssätt.
- **Upprepa tills nöjd:** Denna cykel fortsätter tills modellen avgör att den har tillräcklig klarhet och tillräckligt med belägg för att ge ett välgrundat slutligt svar.
- **Minne och tillstånd:** Eftersom systemet bevarar tillstånd och minne mellan stegen kan det komma ihåg tidigare försök och deras resultat, undvika repetitiva loopar och fatta mer välgrundade beslut under arbetets gång.

Med tiden skapar detta en känsla av växande förståelse, vilket gör det möjligt för modellen att hantera komplexa uppgifter i flera steg utan att en människa hela tiden behöver ingripa eller omformulera prompten.

## Hantera fellägen och självkorrigering

Agentic RAG:s autonomi omfattar också robusta självkorrigeringsmekanismer. När systemet kör fast – till exempel genom att hämta irrelevanta dokument eller stöta på felaktigt utformade frågor – kan det:

- **Upprepa och skicka frågan på nytt:** I stället för att ge svar av lågt värde försöker modellen med nya sökstrategier, skriver om databasfrågor eller tittar på alternativa datamängder.
- **Använda diagnostikverktyg:** Systemet kan anropa ytterligare funktioner som utformats för att hjälpa det att felsöka sina resonemangssteg eller bekräfta att hämtade data är korrekta. Verktyg som Azure AI Tracing blir viktiga för att möjliggöra robust observerbarhet och övervakning.
- **Ta hjälp av mänsklig tillsyn:** I situationer med höga insatser eller upprepade misslyckanden kan modellen flagga osäkerhet och be om vägledning från en människa. När människan ger korrigerande återkoppling kan modellen ta med sig lärdomen framöver.

Detta iterativa och dynamiska tillvägagångssätt gör det möjligt för modellen att kontinuerligt förbättras och säkerställer att den inte bara är ett system som gör ett enda försök, utan ett system som lär sig av sina misstag under en session.

![Mekanism för självkorrigering](../../../translated_images/sv/self-correction.da87f3783b7f174b.webp)

## Gränser för autonomi

Trots sin autonomi inom en uppgift är Agentic RAG inte jämförbart med artificiell generell intelligens. Dess ”agentiska” förmågor är begränsade till de verktyg, datakällor och policyer som tillhandahålls av mänskliga utvecklare. Det kan inte hitta på egna verktyg eller gå utanför de domängränser som har fastställts. I stället utmärker det sig genom att dynamiskt orkestrera de tillgängliga resurserna.
Viktiga skillnader jämfört med mer avancerade AI-former är:

1. **Domänspecifik autonomi:** Agentic RAG-system fokuserar på att uppnå användardefinierade mål inom en känd domän och använder strategier som omskrivning av frågor eller verktygsval för att förbättra resultaten.
2. **Beroende av infrastruktur:** Systemets förmågor beror på de verktyg och data som utvecklarna har integrerat. Det kan inte överskrida dessa gränser utan mänskligt ingripande.
3. **Respekt för skyddsräcken:** Etiska riktlinjer, efterlevnadsregler och affärspolicyer är fortfarande mycket viktiga. Agentens frihet begränsas alltid av säkerhetsåtgärder och tillsynsmekanismer (förhoppningsvis?)

## Praktiska användningsfall och värde

Agentic RAG utmärker sig i scenarier som kräver iterativ förfining och precision:

1. **Miljöer där korrekthet prioriteras:** Vid efterlevnadskontroller, regulatorisk analys eller juridisk research kan den agentiska modellen upprepade gånger verifiera fakta, konsultera flera källor och skriva om frågor tills den tar fram ett grundligt granskat svar.
2. **Komplexa databasinteraktioner:** När systemet hanterar strukturerade data där frågor ofta kan misslyckas eller behöva justeras kan det självständigt förfina sina frågor med Azure SQL eller Microsoft Fabric OneLake och säkerställa att den slutliga hämtningen överensstämmer med användarens avsikt.
3. **Omfattande arbetsflöden:** Längre sessioner kan utvecklas när ny information kommer fram. Agentic RAG kan kontinuerligt införliva nya data och ändra strategier i takt med att systemet lär sig mer om problemområdet.

## Styrning, transparens och förtroende

I takt med att dessa system blir mer självständiga i sitt resonemang blir styrning och transparens avgörande:

- **Förklarbara resonemang:** Modellen kan tillhandahålla ett granskningsspår över vilka frågor den ställde, vilka källor den konsulterade och vilka resonemangssteg den tog för att nå sin slutsats. Verktyg som Azure AI Content Safety och Azure AI Tracing / GenAIOps kan bidra till att upprätthålla transparens och minska riskerna.
- **Bias-kontroll och balanserad hämtning:** Utvecklare kan finjustera hämtningsstrategier för att säkerställa att balanserade och representativa datakällor beaktas och regelbundet granska utdata för att upptäcka bias eller skeva mönster med hjälp av anpassade modeller för avancerade datavetenskapliga organisationer som använder Azure Machine Learning.
- **Mänsklig tillsyn och efterlevnad:** För känsliga uppgifter är mänsklig granskning fortfarande avgörande. Agentic RAG ersätter inte mänskligt omdöme vid beslut med höga insatser – det kompletterar det genom att leverera mer grundligt granskade alternativ.

Det är viktigt att ha verktyg som ger en tydlig dokumentation av åtgärder. Utan dem kan det vara mycket svårt att felsöka en process med flera steg. Se följande exempel på en agentkörning från Literal AI (företaget bakom Chainlit):

![Exempel på agentkörning](../../../translated_images/sv/AgentRunExample.471a94bc40cbdc0c.webp)

## Slutsats

Agentic RAG representerar en naturlig utveckling av hur AI-system hanterar komplexa och dataintensiva uppgifter. Genom att använda ett interaktionsmönster i loopform, självständigt välja verktyg och förfina frågor tills ett resultat av hög kvalitet uppnås, går systemet bortom statisk promptföljning och blir en mer anpassningsbar och kontextmedveten beslutsfattare. Även om förmågorna fortfarande begränsas av infrastrukturer och etiska riktlinjer som definieras av människor, möjliggör dessa agentiska funktioner rikare, mer dynamiska och i slutändan mer användbara AI-interaktioner för både företag och slutanvändare.

### Har du fler frågor om Agentic RAG?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i mottagningstider och få svar på dina frågor om AI-agenter.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementera generering med hämtad förstärkning (RAG) med Azure OpenAI Service: Lär dig använda dina egna data med Azure OpenAI Service. Den här Microsoft Learn-modulen innehåller en heltäckande guide om hur du implementerar RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Utvärdering och observerbarhet i Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Vad är Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: En komplett guide till agentbaserad generering med hämtad förstärkning – Nyheter från generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentisk RAG: ge din RAG en turbo med frågeomformulering och självfrågor! Hugging Face Open-Source AI Cookbook</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Lägga till agentiska lager i RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Kunskapsassistenternas framtid: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Så bygger du agentiska RAG-system</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Använda Microsoft Foundry Agent Service för att skala upp dina AI-agenter</a>

### Akademiska artiklar

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterativ förfining med självfeedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Språkagenter med verbal förstärkningsinlärning</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Stora språkmodeller kan självkorrigera med verktygsinteraktiv kritik</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentisk retrieval-augmented generation: En översikt över agentisk RAG</a>

## Smoke-testa den här agenten (valfritt)

När du har lärt dig att distribuera agenter i [lektion 16](../16-deploying-scalable-agents/README.md) kan du smoke-testa den här lektionens `TravelRAGAgent` — och kontrollera att dess svar förblir förankrade i kunskapsbasen — med [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) för information om hur du kör det.

## Föregående lektion

[Designmönstret verktygsanvändning](../04-tool-use/README.md)

## Nästa lektion

[Bygga pålitliga AI-agenter](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->