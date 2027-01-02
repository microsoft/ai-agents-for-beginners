[![Agentic RAG](../../../translated_images/sk/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknutím na obrázok vyššie si môžete pozrieť video k tejto lekcii)_

# Agentic RAG

Táto lekcia poskytuje komplexný prehľad o Agentic Retrieval-Augmented Generation (Agentic RAG), vznikajúcom paradigme umelej inteligencie, v ktorej veľké jazykové modely (LLM) autonómne plánujú ďalšie kroky a zároveň získavajú informácie z externých zdrojov. Na rozdiel od statických vzorov vyhľadávania a následného čítania zahŕňa Agentic RAG iteratívne volania LLM, striedané volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi. Systém vyhodnocuje výsledky, spresňuje dopyty, v prípade potreby vyvoláva ďalšie nástroje a v tomto cykle pokračuje, kým nedosiahne uspokojivé riešenie.

## Úvod

Pre [poznámkový blok Python](./code_samples/05-python-agent-framework.ipynb)dokončite [nastavenie poznámkového bloku Foundry](../00-course-setup/README.md#verify-your-setup). Jeho znalostná báza je v pamäti: nepotrebujete službu, index ani kľúč Azure AI Search.

V tejto lekcii sa budeme venovať

- **Porozumieť Agentic RAG:**  Oboznámiť sa s novým paradigmatom v oblasti umelej inteligencie, v ktorom veľké jazykové modely (LLM) autonómne plánujú ďalšie kroky a zároveň získavajú informácie z externých zdrojov údajov.
- **Pochopiť iteratívny štýl tvorcu a kontrolóra:** Pochopiť cyklus iteratívnych volaní LLM, striedaných volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi, ktorého cieľom je zvýšiť správnosť a pracovať s nesprávne formulovanými dopytmi.
- **Preskúmať praktické využitie:** Identifikovať situácie, v ktorých Agentic RAG vyniká, napríklad prostredia, kde je prvoradá správnosť, zložité interakcie s databázami a rozsiahle pracovné postupy.

## Ciele vzdelávania

Po dokončení tejto lekcie budete vedieť/porozumieť:

- **Porozumenie Agentic RAG:** Oboznámiť sa s novým paradigmatom v oblasti umelej inteligencie, v ktorom veľké jazykové modely (LLM) autonómne plánujú ďalšie kroky a zároveň získavajú informácie z externých zdrojov údajov.
- **Iteratívny štýl tvorcu a kontrolóra:** Pochopiť koncept cyklu iteratívnych volaní LLM, striedaných volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi, ktorého cieľom je zvýšiť správnosť a pracovať s nesprávne formulovanými dopytmi.
- **Prevzatie zodpovednosti za proces uvažovania:** Pochopiť schopnosť systému prevziať zodpovednosť za svoj proces uvažovania a rozhodovať o tom, ako pristupovať k problémom bez spoliehania sa na vopred určené postupy.
- **Pracovný postup:** Pochopiť, ako agentický model samostatne rozhoduje o vyhľadaní správ o trhových trendoch, identifikácii údajov o konkurentoch, porovnaní interných ukazovateľov predaja, syntéze zistení a vyhodnotení stratégie.
- **Iteratívne cykly, integrácia nástrojov a pamäť:** Zistiť, ako systém využíva opakujúci sa vzor interakcie a udržiava stav a pamäť naprieč krokmi, aby sa vyhol opakovaným cyklom a mohol prijímať informované rozhodnutia.
- **Riešenie zlyhaní a samooprava:** Preskúmať robustné mechanizmy samoopravy systému vrátane opakovania a nového zadávania dopytov, používania diagnostických nástrojov a prípadného zapojenia ľudského dohľadu.
- **Hranice autonómie:** Pochopiť obmedzenia Agentic RAG so zameraním na autonómiu v rámci konkrétnej domény, závislosť od infraštruktúry a dodržiavanie ochranných opatrení.
- **Praktické prípady použitia a prínosy:** Identifikovať situácie, v ktorých Agentic RAG vyniká, napríklad prostredia, kde je prvoradá správnosť, zložité interakcie s databázami a rozsiahle pracovné postupy.
- **Správa, transparentnosť a dôvera:** Oboznámiť sa s významom správy a transparentnosti vrátane vysvetliteľného uvažovania, kontroly skreslenia a ľudského dohľadu.

## Čo je Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) je vznikajúci trend v oblasti umelej inteligencie, v ktorom veľké jazykové modely (LLM) autonómne plánujú ďalšie kroky a zároveň získavajú informácie z externých zdrojov. Na rozdiel od statických vzorov vyhľadávania a následného čítania zahŕňa Agentic RAG iteratívne volania LLM, striedané volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi. Systém vyhodnocuje výsledky, spresňuje dopyty, v prípade potreby vyvoláva ďalšie nástroje a v tomto cykle pokračuje, kým nedosiahne uspokojivé riešenie. Tento iteratívny štýl „tvorcu a kontrolóra“ zvyšuje správnosť, pracuje s nesprávne formulovanými dopytmi a zabezpečuje kvalitné výsledky.

Systém aktívne preberá zodpovednosť za svoj proces uvažovania, prepisuje neúspešné dopyty, vyberá iné metódy vyhľadávania a integruje viacero nástrojov, napríklad vektorové vyhľadávanie v Azure AI Search, databázy SQL alebo vlastné rozhrania API, a až potom vytvorí konečnú odpoveď. Charakteristickou vlastnosťou agentického systému je schopnosť prevziať zodpovednosť za svoj proces uvažovania. Tradičné implementácie RAG sa spoliehajú na vopred určené postupy, zatiaľ čo agentický systém autonómne určuje poradie krokov podľa kvality nájdených informácií.

## Definícia Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) je vznikajúci trend vo vývoji umelej inteligencie, v ktorom LLM nielen získavajú informácie z externých zdrojov údajov, ale aj autonómne plánujú ďalšie kroky. Na rozdiel od statických vzorov vyhľadávania a následného čítania či starostlivo napísaných sekvencií promptov zahŕňa Agentic RAG cyklus iteratívnych volaní LLM, striedaných volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi. Pri každom kroku systém vyhodnocuje získané výsledky, rozhoduje, či spresniť dopyty, v prípade potreby vyvoláva ďalšie nástroje a v tomto cykle pokračuje, kým nedosiahne uspokojivé riešenie.

Tento iteratívny štýl fungovania „tvorcu a kontrolóra“ má zvýšiť správnosť, pracovať s nesprávne formulovanými dopytmi do štruktúrovaných databáz (napr. NL2SQL)a zabezpečiť vyvážené a kvalitné výsledky. Systém sa nespolieha výlučne na starostlivo navrhnuté reťazce promptov, ale aktívne preberá zodpovednosť za svoj proces uvažovania. Dokáže prepísať neúspešné dopyty, zvoliť iné metódy vyhľadávania a integrovať viacero nástrojov, napríklad vektorové vyhľadávanie v Azure AI Search, databázy SQL alebo vlastné rozhrania API, a až potom vytvoriť konečnú odpoveď. Vďaka tomu nie sú potrebné nadmerne zložité rámce na orchestráciu. Sofistikované a dobre podložené výstupy môže priniesť pomerne jednoduchý cyklus „volanie LLM → použitie nástroja → volanie LLM → …“.

![Základný cyklus Agentic RAG](../../../translated_images/sk/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Prevzatie zodpovednosti za proces uvažovania

Charakteristickou vlastnosťou, vďaka ktorej je systém „agentický“, je jeho schopnosť prevziať zodpovednosť za svoj proces uvažovania. Tradičné implementácie RAG často závisia od toho, či ľudia vopred určia postup pre model: reťazec uvažovania, ktorý opisuje, čo a kedy treba vyhľadať.
Skutočne agentický systém však sám rozhoduje, ako k problému pristúpi. Neriadi sa iba skriptom, ale autonómne určuje poradie krokov podľa kvality nájdených informácií.
Ak je napríklad požiadaný o vytvorenie stratégie uvedenia produktu na trh, nespolieha sa len na prompt, ktorý podrobne opisuje celý pracovný postup výskumu a rozhodovania. Agentický model namiesto toho samostatne rozhodne, že:

1. Pomocou Bing Web Grounding vyhľadá aktuálne správy o trhových trendoch
2. Pomocou Azure AI Search identifikuje relevantné údaje o konkurentoch.
3.	Pomocou Azure SQL Database porovná historické interné ukazovatele predaja.
4. Zistenia spojí do ucelenej stratégie, ktorej tvorbu koordinuje Azure OpenAI Service.
5.	Vyhodnotí stratégiu, či neobsahuje medzery alebo nezrovnalosti, a v prípade potreby spustí ďalšie kolo vyhľadávania.
O všetkých týchto krokoch – spresňovaní dopytov, výbere zdrojov a opakovaní, kým model nie je s odpoveďou „spokojný“ – rozhoduje model, nie vopred pripravený ľudský skript.

## Iteratívne cykly, integrácia nástrojov a pamäť

![Architektúra integrácie nástrojov](../../../translated_images/sk/tool-integration.0f569710b5c17c10.webp)

Agentický systém využíva opakujúci sa vzor interakcie:

- **Úvodné volanie:** Cieľ používateľa (t. j. prompt používateľa) sa predloží LLM.
- **Vyvolanie nástroja:** Ak model zistí, že mu chýbajú informácie alebo že pokyny sú nejednoznačné, vyberie nástroj alebo metódu vyhľadávania, napríklad dopyt do vektorovej databázy (napr. hybridné vyhľadávanie v Azure AI Search v súkromných údajoch) alebo štruktúrované volanie SQL, aby získal ďalší kontext.
- **Posúdenie a spresnenie:** Po preskúmaní vrátených údajov model rozhodne, či mu informácie postačujú. Ak nie, spresní dopyt, vyskúša iný nástroj alebo upraví svoj prístup.
- **Opakovanie až do dosiahnutia požadovaného výsledku:** Tento cyklus pokračuje, kým model neurčí, že má dostatok jasných informácií a dôkazov na vytvorenie konečnej, dobre odôvodnenej odpovede.
- **Pamäť a stav:** Keďže systém udržiava stav a pamäť naprieč jednotlivými krokmi, dokáže si vybaviť predchádzajúce pokusy a ich výsledky, vyhýbať sa opakovaniu cyklov a pri ďalšom postupe prijímať informovanejšie rozhodnutia.

Postupne tak vzniká dojem prehlbujúceho sa porozumenia, ktoré modelu umožňuje zvládať zložité viacstupňové úlohy bez toho, aby človek musel neustále zasahovať alebo meniť prompt.

## Riešenie zlyhaní a samooprava

Autonómia Agentic RAG zahŕňa aj robustné mechanizmy samoopravy. Keď systém narazí na slepú uličku – napríklad vyhľadá nerelevantné dokumenty alebo narazí na nesprávne formulované dopyty –, dokáže:

- **Opakovať postup a zadať nový dopyt:** Namiesto odpovede s nízkou hodnotou model skúša nové stratégie vyhľadávania, prepisuje databázové dopyty alebo hľadá v iných súboroch údajov.
- **Používať diagnostické nástroje:** Systém môže vyvolať ďalšie funkcie, ktoré mu pomôžu ladiť jednotlivé kroky uvažovania alebo overiť správnosť získaných údajov. Nástroje, ako je Azure AI Tracing, budú dôležité na zabezpečenie robustnej pozorovateľnosti a monitorovania.
- **Využiť ľudský dohľad:** V rizikových situáciách alebo pri opakovaných zlyhaniach môže model upozorniť na neistotu a požiadať človeka o usmernenie. Keď človek poskytne opravnú spätnú väzbu, model si z nej môže vziať ponaučenie do budúcnosti.

Tento iteratívny a dynamický prístup umožňuje modelu neustále sa zlepšovať, takže nejde len o systém, ktorý odpovie jediným pokusom, ale o systém, ktorý sa počas danej relácie učí zo svojich chýb.

![Mechanizmus samoopravy](../../../translated_images/sk/self-correction.da87f3783b7f174b.webp)

## Hranice autonómie

Napriek svojej autonómii pri plnení úlohy nie je Agentic RAG ekvivalentom všeobecnej umelej inteligencie. Jeho „agentické“ schopnosti sú obmedzené na nástroje, zdroje údajov a pravidlá, ktoré mu poskytli ľudskí vývojári. Nedokáže si vytvárať vlastné nástroje ani prekročiť určené hranice domény. Vyniká skôr dynamickou koordináciou dostupných zdrojov.
Medzi hlavné rozdiely oproti pokročilejším formám umelej inteligencie patria:

1. **Autonómia v rámci konkrétnej domény:** Systémy Agentic RAG sa zameriavajú na dosahovanie cieľov určených používateľom v známej doméne a na zlepšovanie výsledkov používajú stratégie, ako je prepisovanie dopytov alebo výber nástrojov.
2. **Závislosť od infraštruktúry:** Schopnosti systému závisia od nástrojov a údajov, ktoré doň integrovali vývojári. Bez ľudského zásahu nedokáže tieto hranice prekročiť.
3. **Dodržiavanie ochranných opatrení:** Etické zásady, pravidlá súladu s predpismi a obchodné pravidlá zostávajú veľmi dôležité. Slobodu agenta vždy obmedzujú bezpečnostné opatrenia a mechanizmy dohľadu (dúfajme?)

## Praktické prípady použitia a prínosy

Agentic RAG vyniká v situáciách, ktoré si vyžadujú iteratívne spresňovanie a presnosť:

1. **Prostredia, kde je prvoradá správnosť:** Pri kontrolách súladu s predpismi, regulačných analýzach alebo právnom výskume môže agentický model opakovane overovať fakty, konzultovať viacero zdrojov a prepisovať dopyty, kým nevytvorí dôkladne overenú odpoveď.
2. **Zložité interakcie s databázami:** Pri práci so štruktúrovanými údajmi, kde dopyty často zlyhávajú alebo si vyžadujú úpravu, môže systém autonómne spresňovať dopyty pomocou Azure SQL alebo Microsoft Fabric OneLake a zabezpečiť, aby konečný výsledok vyhľadávania zodpovedal zámeru používateľa.
3. **Rozsiahle pracovné postupy:** Počas dlhšie trvajúcich relácií sa môže postup vyvíjať s pribúdajúcimi informáciami. Agentic RAG dokáže priebežne začleňovať nové údaje a meniť stratégie podľa toho, ako získava ďalšie poznatky o danej problematike.

## Správa, transparentnosť a dôvera

S rastúcou autonómiou týchto systémov pri uvažovaní je správa a transparentnosť kľúčová:

- **Vysvetliteľné uvažovanie:** Model môže poskytnúť záznam dopytov, ktoré zadal, zdrojov, ktoré konzultoval, a krokov uvažovania, na základe ktorých dospel k záveru. Nástroje ako Azure AI Content Safety a Azure AI Tracing / a GenAIOps môžu pomôcť zachovať transparentnosť a zmierniť riziká.
- **Kontrola skreslenia a vyvážené vyhľadávanie:** Vývojári môžu upraviť stratégie vyhľadávania tak, aby sa zohľadňovali vyvážené a reprezentatívne zdroje údajov, a pravidelne kontrolovať výstupy s cieľom odhaliť skreslenie alebo nevyvážené vzorce. Organizácie, ktoré pokročilo pracujú s dátovou vedou, môžu na tento účel použiť vlastné modely v Azure Machine Learning.
- **Ľudský dohľad a súlad s predpismi:** Pri citlivých úlohách zostáva kontrola človekom nevyhnutná. Agentic RAG nenahrádza ľudský úsudok pri rozhodnutiach s vysokými dôsledkami – rozširuje jeho možnosti tým, že poskytuje dôkladnejšie overené možnosti.

Nevyhnutné sú nástroje, ktoré poskytujú jasný záznam o vykonaných krokoch. Bez nich môže byť ladenie viacstupňového procesu veľmi náročné. Pozrite si nasledujúci príklad spustenia agenta od spoločnosti Literal AI (spoločnosti, ktorá stojí za Chainlit) :

![Príklad spustenia agenta](../../../translated_images/sk/AgentRunExample.471a94bc40cbdc0c.webp)

## Záver

Agentic RAG predstavuje prirodzený vývoj v tom, ako systémy umelej inteligencie riešia zložité úlohy náročné na údaje. Vďaka opakujúcemu sa vzoru interakcie, autonómnemu výberu nástrojov a spresňovaniu dopytov až do dosiahnutia kvalitného výsledku sa systém posúva od statického nasledovania pokynov v prompte k adaptívnejšiemu rozhodovaniu, ktoré zohľadňuje kontext. Hoci jeho možnosti stále obmedzuje infraštruktúra a etické zásady určené ľuďmi, tieto agentické schopnosti umožňujú bohatšie, dynamickejšie a napokon užitočnejšie interakcie s umelou inteligenciou pre podniky aj koncových používateľov.

### Máte ďalšie otázky o Agentic RAG?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na svoje otázky o AI agentoch.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementácia generovania s rozšíreným vyhľadávaním (RAG) pomocou Azure OpenAI Service: Zistite, ako používať vlastné údaje so službou Azure OpenAI Service. Tento vzdelávací modul Microsoft Learn poskytuje komplexný návod na implementáciu RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vyhodnocovanie a pozorovateľnosť v Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Čo je Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Kompletný sprievodca generovaním s rozšíreným vyhľadávaním založeným na agentoch – novinky z oblasti generovania s rozšíreným vyhľadávaním</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentický RAG: výrazne vylepšite svoj RAG preformulovaním dopytov a vlastným dopytovaním! Kuchárka Hugging Face pre AI s otvoreným zdrojovým kódom</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Pridávanie agentických vrstiev do RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Budúcnosť asistentov na prácu so znalosťami: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Ako vytvárať agentické systémy RAG</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Používanie služby Microsoft Foundry Agent Service na škálovanie vašich agentov AI</a>

### Akademické články

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iteratívne zdokonaľovanie pomocou spätnej väzby od seba samého</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Jazykoví agenti s verbálnym posilňovacím učením</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Veľké jazykové modely sa dokážu samy opravovať pomocou kritiky interagujúcej s nástrojmi</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentické generovanie rozšírené o vyhľadávanie: Prehľad agentického RAG</a>

## Dymové testovanie tohto agenta (Voliteľné)

Keď sa naučíte nasadzovať agentov v [Lekcia 16](../16-deploying-scalable-agents/README.md), môžete vykonať dymový test pre `TravelRAGAgent` — a skontrolovať, či jeho odpovede zostávajú podložené v znalostnej báze — pomocou [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Pozrite si [`tests/README.md`](../tests/README.md) o tom, ako ho spustiť.

## Predchádzajúca lekcia

[Návrhový vzor používania nástrojov](../04-tool-use/README.md)

## Nasledujúca lekcia

[Budovanie dôveryhodných agentov AI](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->