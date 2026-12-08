[![Agentic RAG](../../../translated_images/sk/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknutím na obrázok vyššie zobrazíte video k tejto lekcii)_

# Agentic RAG

Táto lekcia poskytuje komplexný prehľad o Agentic Retrieval-Augmented Generation (Agentic RAG), novom paradigme umelej inteligencie, v ktorej veľké jazykové modely (LLM) autonómne plánujú svoje ďalšie kroky a zároveň získavajú informácie z externých zdrojov. Na rozdiel od statických postupov vyhľadávania a následného čítania zahŕňa Agentic RAG iteratívne volania LLM, prekladané volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi. Systém vyhodnocuje výsledky, spresňuje dotazy, v prípade potreby vyvoláva ďalšie nástroje a v tomto cykle pokračuje, kým nedosiahne uspokojivé riešenie.

## Úvod

V prípade [Python notebooku](./code_samples/05-python-agent-framework.ipynb) dokončite [nastavenie Foundry notebooku](../00-course-setup/README.md#verify-your-setup). Jeho znalostná báza sa nachádza v pamäti: nie je potrebná služba Azure AI Search, index ani kľúč.

Táto lekcia sa bude venovať

- **Pochopenie Agentic RAG:**  Zoznámite sa s novou paradigmou umelej inteligencie, v ktorej veľké jazykové modely (LLM) autonómne plánujú svoje ďalšie kroky a zároveň získavajú informácie z externých zdrojov údajov.
- **Pochopenie iteratívneho prístupu tvorca–kontrolór:** Osvojíte si cyklus iteratívnych volaní LLM, prekladaných volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi, ktorý je navrhnutý na zlepšenie správnosti a spracovanie nesprávne vytvorených dotazov.
- **Preskúmanie praktických aplikácií:** Spoznáte scenáre, v ktorých Agentic RAG vyniká, napríklad prostredia, kde je prvoradá správnosť, zložité interakcie s databázami a rozsiahle pracovné postupy.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť/rozumieť:

- **Pochopenie Agentic RAG:** Zoznámite sa s novou paradigmou umelej inteligencie, v ktorej veľké jazykové modely (LLM) autonómne plánujú svoje ďalšie kroky a zároveň získavajú informácie z externých zdrojov údajov.
- **Iteratívny prístup tvorca–kontrolór:** Pochopíte koncept cyklu iteratívnych volaní LLM, prekladaných volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi, ktorý je navrhnutý na zlepšenie správnosti a spracovanie nesprávne vytvorených dotazov.
- **Vlastný proces uvažovania:** Pochopíte schopnosť systému riadiť vlastný proces uvažovania a rozhodovať o tom, ako pristupovať k problémom bez spoliehania sa na vopred definované postupy.
- **Pracovný postup:** Pochopíte, ako agentický model samostatne rozhoduje o vyhľadaní správ o trendoch na trhu, identifikovaní údajov o konkurencii, porovnaní interných predajných ukazovateľov, syntéze zistení a vyhodnotení stratégie.
- **Iteratívne cykly, integrácia nástrojov a pamäť:** Zoznámite sa so závislosťou systému od cyklického vzorca interakcie a s tým, ako si medzi jednotlivými krokmi uchováva stav a pamäť, aby sa vyhol opakovaným cyklom a mohol prijímať informované rozhodnutia.
- **Riešenie zlyhaní a samooprava:** Preskúmate spoľahlivé mechanizmy samoopravy systému vrátane opakovania a opätovného zadávania dotazov, používania diagnostických nástrojov a využitia ľudského dohľadu ako záložného riešenia.
- **Hranice autonómie:** Pochopíte obmedzenia Agentic RAG so zameraním na autonómiu špecifickú pre danú doménu, závislosť od infraštruktúry a dodržiavanie ochranných opatrení.
- **Praktické prípady použitia a prínosy:** Spoznáte scenáre, v ktorých Agentic RAG vyniká, napríklad prostredia, kde je prvoradá správnosť, zložité interakcie s databázami a rozsiahle pracovné postupy.
- **Riadenie, transparentnosť a dôvera:** Zoznámite sa s dôležitosťou riadenia a transparentnosti vrátane vysvetliteľného uvažovania, kontroly zaujatosti a ľudského dohľadu.

## Čo je Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) je novou paradigmou umelej inteligencie, v ktorej veľké jazykové modely (LLM) autonómne plánujú svoje ďalšie kroky a zároveň získavajú informácie z externých zdrojov. Na rozdiel od statických postupov vyhľadávania a následného čítania zahŕňa Agentic RAG iteratívne volania LLM, prekladané volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi. Systém vyhodnocuje výsledky, spresňuje dotazy, v prípade potreby vyvoláva ďalšie nástroje a v tomto cykle pokračuje, kým nedosiahne uspokojivé riešenie. Tento iteratívny prístup „tvorca–kontrolór“ zlepšuje správnosť, spracúva nesprávne vytvorené dotazy a zabezpečuje vysokú kvalitu výsledkov.

Systém aktívne riadi vlastný proces uvažovania, prepisuje neúspešné dotazy, vyberá rôzne metódy vyhľadávania a integruje viacero nástrojov — napríklad vektorové vyhľadávanie v Azure AI Search, databázy SQL alebo vlastné rozhrania API — ešte pred dokončením odpovede. Odlišujúcou vlastnosťou agentického systému je jeho schopnosť riadiť vlastný proces uvažovania. Tradičné implementácie RAG sa spoliehajú na vopred definované postupy, no agentický systém autonómne určuje poradie krokov na základe kvality nájdených informácií.

## Definícia Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) je novou paradigmou vývoja umelej inteligencie, v ktorej LLM nielen získavajú informácie z externých zdrojov údajov, ale aj autonómne plánujú svoje ďalšie kroky. Na rozdiel od statických postupov vyhľadávania a následného čítania alebo starostlivo naplánovaných sekvencií promptov zahŕňa Agentic RAG cyklus iteratívnych volaní LLM, prekladaných volaniami nástrojov alebo funkcií a štruktúrovanými výstupmi. Pri každom kroku systém vyhodnocuje získané výsledky, rozhoduje, či má spresniť dotazy, v prípade potreby vyvoláva ďalšie nástroje a v tomto cykle pokračuje, kým nedosiahne uspokojivé riešenie.

Tento iteratívny spôsob práce „tvorca–kontrolór“ je navrhnutý na zlepšenie správnosti, spracovanie nesprávne vytvorených dotazov do štruktúrovaných databáz (napr. NL2SQL) a zabezpečenie vyvážených, kvalitných výsledkov. Systém sa nespolieha výlučne na starostlivo navrhnuté reťazce promptov, ale aktívne riadi vlastný proces uvažovania. Dokáže prepísať neúspešné dotazy, vybrať rôzne metódy vyhľadávania a integrovať viacero nástrojov — napríklad vektorové vyhľadávanie v Azure AI Search, databázy SQL alebo vlastné rozhrania API — ešte pred dokončením odpovede. Tým sa odstraňuje potreba príliš zložitých orchestracečných rámcov. Namiesto toho môže sofistikované a dobre podložené výstupy priniesť pomerne jednoduchý cyklus „volanie LLM → použitie nástroja → volanie LLM → …“.

![Základný cyklus Agentic RAG](../../../translated_images/sk/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Vlastný proces uvažovania

Odlišujúcou vlastnosťou, vďaka ktorej je systém „agentický“, je jeho schopnosť riadiť vlastný proces uvažovania. Tradičné implementácie RAG často závisia od toho, či ľudia vopred definujú cestu pre model: reťazec uvažovania, ktorý určuje, čo a kedy má vyhľadať.
Keď je však systém skutočne agentický, sám vnútorne rozhoduje o tom, ako k problému pristupovať. Nepostupuje len podľa skriptu, ale autonómne určuje poradie krokov na základe kvality nájdených informácií.
Ak je napríklad požiadaný o vytvorenie stratégie uvedenia produktu na trh, nespolieha sa iba na prompt, ktorý podrobne opisuje celý pracovný postup výskumu a rozhodovania. Agentický model namiesto toho samostatne rozhodne, že:

1. Získa aktuálne správy o trendoch na trhu pomocou Bing Web Grounding
2. Identifikuje relevantné údaje o konkurencii pomocou Azure AI Search.
3.	Porovná historické interné predajné ukazovatele pomocou Azure SQL Database.
4. Syntetizuje zistenia do ucelenej stratégie orchestrácie prostredníctvom Azure OpenAI Service.
5.	Vyhodnotí stratégiu, či neobsahuje medzery alebo nezrovnalosti, a v prípade potreby spustí ďalšie kolo vyhľadávania.
O všetkých týchto krokoch — spresňovaní dotazov, výbere zdrojov a opakovaní, kým model nebude s odpoveďou „spokojný“ — rozhoduje model, nie človek vopred pripraveným skriptom.

## Iteratívne cykly, integrácia nástrojov a pamäť

![Architektúra integrácie nástrojov](../../../translated_images/sk/tool-integration.0f569710b5c17c10.webp)

Agentický systém sa spolieha na cyklický vzorec interakcie:

- **Počiatočné volanie:** Cieľ používateľa (t. j. prompt používateľa) sa predloží LLM.
- **Vyvolanie nástroja:** Ak model zistí chýbajúce informácie alebo nejednoznačné pokyny, vyberie nástroj alebo metódu vyhľadávania — napríklad dotaz do vektorovej databázy (napr. hybridné vyhľadávanie Azure AI Search v súkromných údajoch) alebo štruktúrované volanie SQL — na získanie ďalšieho kontextu.
- **Posúdenie a spresnenie:** Po preskúmaní vrátených údajov model rozhodne, či sú informácie dostačujúce. Ak nie sú, spresní dotaz, vyskúša iný nástroj alebo upraví svoj prístup.
- **Opakovanie, kým nie je model spokojný:** Tento cyklus pokračuje, kým model neurčí, že má dostatok jasných informácií a dôkazov na poskytnutie konečnej, dobre odôvodnenej odpovede.
- **Pamäť a stav:** Keďže systém si medzi jednotlivými krokmi uchováva stav a pamäť, dokáže si vybaviť predchádzajúce pokusy a ich výsledky, vyhnúť sa opakovaným cyklom a počas postupu prijímať informovanejšie rozhodnutia.

Postupne tak vzniká dojem rozvíjajúceho sa porozumenia, vďaka ktorému dokáže model zvládať zložité úlohy s viacerými krokmi bez potreby neustáleho zásahu človeka alebo úprav promptu.

## Riešenie zlyhaní a samooprava

Súčasťou autonómie Agentic RAG sú aj spoľahlivé mechanizmy samoopravy. Keď sa systém dostane do slepej uličky — napríklad získa irelevantné dokumenty alebo narazí na nesprávne vytvorené dotazy — dokáže:

- **Opakovať a znova zadávať dotazy:** Namiesto poskytovania odpovedí s nízkou hodnotou model skúša nové stratégie vyhľadávania, prepisuje databázové dotazy alebo skúma alternatívne súbory údajov.
- **Používať diagnostické nástroje:** Systém môže vyvolať ďalšie funkcie, ktoré mu pomôžu ladiť jednotlivé kroky uvažovania alebo potvrdiť správnosť získaných údajov. Nástroje, ako je Azure AI Tracing, budú dôležité na zabezpečenie spoľahlivej pozorovateľnosti a monitorovania.
- **Využiť ľudský dohľad ako záložné riešenie:** V závažných situáciách alebo pri opakovaných zlyhaniach môže model upozorniť na neistotu a požiadať o usmernenie človeka. Keď človek poskytne opravnú spätnú väzbu, model si z nej môže vziať ponaučenie do budúcnosti.

Tento iteratívny a dynamický prístup umožňuje modelu neustále sa zlepšovať, takže nejde len o systém fungujúci na jeden pokus, ale o systém, ktorý sa počas danej relácie učí zo svojich chýb.

![Mechanizmus samoopravy](../../../translated_images/sk/self-correction.da87f3783b7f174b.webp)

## Hranice autonómie

Napriek autonómii v rámci úlohy sa Agentic RAG nepodobá na všeobecnú umelú inteligenciu. Jeho „agentické“ schopnosti sú obmedzené nástrojmi, zdrojmi údajov a zásadami, ktoré mu poskytli ľudskí vývojári. Nedokáže si vymýšľať vlastné nástroje ani prekročiť hranice stanovenej domény. Vyniká skôr dynamickou orchestráciou dostupných zdrojov.
Medzi hlavné rozdiely v porovnaní s pokročilejšími formami umelej inteligencie patria:

1. **Autonómia špecifická pre danú doménu:** Systémy Agentic RAG sa zameriavajú na dosahovanie cieľov definovaných používateľom v rámci známej domény a na zlepšovanie výsledkov využívajú stratégie, ako je prepisovanie dotazov alebo výber nástrojov.
2. **Závislosť od infraštruktúry:** Možnosti systému závisia od nástrojov a údajov, ktoré integrovali vývojári. Bez zásahu človeka tieto hranice nedokáže prekročiť.
3. **Dodržiavanie ochranných opatrení:** Etické zásady, pravidlá súladu s predpismi a obchodné politiky zostávajú veľmi dôležité. Slobodu agenta vždy obmedzujú bezpečnostné opatrenia a mechanizmy dohľadu (dúfajme?).

## Praktické prípady použitia a prínosy

Agentic RAG vyniká v scenároch, ktoré si vyžadujú iteratívne spresňovanie a presnosť:

1. **Prostredia, kde je prvoradá správnosť:** Pri kontrolách súladu, regulačných analýzach alebo právnom výskume môže agentický model opakovane overovať fakty, konzultovať viaceré zdroje a prepisovať dotazy, kým nevytvorí dôkladne preverenú odpoveď.
2. **Zložité interakcie s databázami:** Pri práci so štruktúrovanými údajmi, v ktorých dotazy často zlyhávajú alebo si vyžadujú úpravu, môže systém autonómne spresňovať dotazy pomocou Azure SQL alebo Microsoft Fabric OneLake a zabezpečiť, aby konečné vyhľadanie zodpovedalo zámeru používateľa.
3. **Rozsiahle pracovné postupy:** Dlhšie trvajúce relácie sa môžu vyvíjať podľa toho, ako sa objavujú nové informácie. Agentic RAG môže neustále zohľadňovať nové údaje a upravovať stratégie podľa toho, ako sa o danej problematike dozvedá viac.

## Riadenie, transparentnosť a dôvera

S rastúcou autonómiou týchto systémov pri uvažovaní sú riadenie a transparentnosť kľúčové:

- **Vysvetliteľné uvažovanie:** Model môže poskytnúť záznam dotazov, ktoré zadal, zdrojov, ktoré preskúmal, a krokov uvažovania, ktoré viedli k jeho záveru. Nástroje, ako sú Azure AI Content Safety a Azure AI Tracing / GenAIOps, môžu pomôcť zachovať transparentnosť a zmierniť riziká.
- **Kontrola zaujatosti a vyvážené vyhľadávanie:** Vývojári môžu upravovať stratégie vyhľadávania tak, aby sa zohľadňovali vyvážené a reprezentatívne zdroje údajov, a pravidelne kontrolovať výstupy s cieľom odhaliť zaujatosť alebo skreslené vzorce pomocou vlastných modelov určených pre organizácie s pokročilými tímami dátovej vedy využívajúcimi Azure Machine Learning.
- **Ľudský dohľad a súlad s predpismi:** Pri citlivých úlohách zostáva ľudská kontrola nevyhnutná. Agentic RAG nenahrádza ľudský úsudok pri rozhodnutiach s vysokými dôsledkami — rozširuje ho tým, že poskytuje dôkladnejšie preverené možnosti.

Je nevyhnutné mať nástroje, ktoré poskytujú jasný záznam o vykonaných činnostiach. Bez nich môže byť ladenie procesu s viacerými krokmi veľmi náročné. Pozrite si nasledujúci príklad spustenia agenta od Literal AI (spoločnosti stojacej za Chainlit):

![Príklad spustenia agenta](../../../translated_images/sk/AgentRunExample.471a94bc40cbdc0c.webp)

## Záver

Agentic RAG predstavuje prirodzený vývoj v spôsobe, akým systémy umelej inteligencie zvládajú zložité úlohy náročné na údaje. Vďaka cyklickému vzorcu interakcie, autonómnemu výberu nástrojov a spresňovaniu dotazov až do dosiahnutia kvalitného výsledku sa systém posúva od statického nasledovania promptov k adaptívnejšiemu rozhodovaniu, ktoré zohľadňuje kontext. Hoci sú tieto agentické schopnosti naďalej obmedzené infraštruktúrou a etickými zásadami stanovenými ľuďmi, umožňujú bohatšie, dynamickejšie a v konečnom dôsledku užitočnejšie interakcie s umelou inteligenciou pre podniky aj koncových používateľov.

### Máte ďalšie otázky o Agentic RAG?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o svojich AI agentoch.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementácia generovania s rozšíreným vyhľadávaním (RAG) pomocou Azure OpenAI Service: Zistite, ako používať vlastné údaje so službou Azure OpenAI Service. Tento modul Microsoft Learn poskytuje komplexný návod na implementáciu RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Hodnotenie a pozorovateľnosť v Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Čo je Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Kompletný sprievodca generovaním s rozšíreným vyhľadávaním založeným na agentoch – Novinky o generovaní RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentický RAG: vylepšite svoj RAG preformulovaním dopytov a self-query! Open-source AI kuchárka Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Pridávanie agentických vrstiev do RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Budúcnosť znalostných asistentov: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Ako vytvárať agentické systémy RAG</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Používanie služby Microsoft Foundry Agent Service na škálovanie vašich AI agentov</a>

### Akademické články

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iteratívne zdokonaľovanie so spätnou väzbou od seba samého</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Jazykoví agenti s verbálnym posilňovacím učením</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Veľké jazykové modely sa dokážu samy opravovať pomocou interaktívnej kritiky s nástrojmi</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentické generovanie rozšírené o vyhľadávanie: Prehľad agentického RAG</a>

## Testovanie tohto agenta (voliteľné)

Keď sa naučíte nasadzovať agentov v [Lekcii 16](../16-deploying-scalable-agents/README.md), môžete vykonať rýchly test `TravelRAGAgent` z tejto lekcie — overiť, či jeho odpovede zostávajú podložené znalostnou bázou — pomocou [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Informácie o spustení nájdete v časti [`tests/README.md`](../tests/README.md).

## Predchádzajúca lekcia

[Návrhový vzor používania nástrojov](../04-tool-use/README.md)

## Nasledujúca lekcia

[Budovanie dôveryhodných AI agentov](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->