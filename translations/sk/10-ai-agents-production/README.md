# AI agenti v produkcii: observabilita a vyhodnocovanie

[![AI agenti v produkcii](../../../translated_images/sk/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Keď sa AI agenti menia z experimentálnych prototypov na aplikácie používané v reálnom svete, je dôležité vedieť porozumieť ich správaniu, monitorovať ich výkon a systematicky vyhodnocovať ich výstupy.

## Ciele učenia

Po absolvovaní tejto lekcie budete vedieť/porozumieť:
- Základným konceptom observability a vyhodnocovania agentov
- Technikám na zlepšenie výkonu, nákladovosti a efektivity agentov
- Čomu a ako systematicky vyhodnocovať svojich AI agentov
- Ako kontrolovať náklady pri nasadzovaní AI agentov do produkcie
- Ako inštrumentovať agentov vytvorených pomocou Microsoft Agent Framework

Cieľom je poskytnúť vám vedomosti, vďaka ktorým premeníte svojich agentov „čiernej skrinky“ na transparentné, spravovateľné a spoľahlivé systémy.

_**Poznámka:** Je dôležité nasadzovať bezpečných a dôveryhodných AI agentov. Pozrite si aj lekciu [Vytváranie dôveryhodných AI agentov](../06-building-trustworthy-agents/README.md) .._

## Trasovania a spany

Nástroje observability, ako sú [Langfuse](https://langfuse.com/) alebo [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) zvyčajne predstavujú behy agentov ako trasovania a spany.

- **Trasovanie** predstavuje kompletnú úlohu agenta od začiatku do konca (napríklad spracovanie používateľského dopytu).
- **Spany** sú jednotlivé kroky v rámci trasovania (napríklad volanie jazykového modelu alebo načítanie údajov).

![Strom trasovania v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez observability môže AI agent pôsobiť ako „čierna skrinka“ – jeho vnútorný stav a uvažovanie sú nepriehľadné, čo sťažuje diagnostiku problémov a optimalizáciu výkonu. Vďaka observability sa z agentov stávajú „sklenené skrinky“, ktoré poskytujú transparentnosť nevyhnutnú na budovanie dôvery a zaistenie toho, že fungujú podľa očakávaní. 

## Prečo je observabilita dôležitá v produkčnom prostredí

Prechod AI agentov do produkčného prostredia prináša nové výzvy a požiadavky. Observabilita už nie je len „príjemným bonusom“, ale kritickou schopnosťou:

*   **Ladenie a analýza základných príčin**: Keď agent zlyhá alebo vytvorí neočakávaný výstup, nástroje observability poskytujú trasovania, ktoré pomáhajú určiť zdroj chyby. Je to obzvlášť dôležité pri komplexných agentoch, ktoré môžu zahŕňať viacero volaní LLM, interakcie s nástrojmi a podmienenú logiku.
*   **Správa latencie a nákladov**: AI agenti sa často spoliehajú na LLM a iné externé API, za ktoré sa platí podľa počtu tokenov alebo volaní. Observabilita umožňuje tieto volania presne sledovať a pomáha identifikovať operácie, ktoré sú príliš pomalé alebo nákladné. Tímy tak môžu optimalizovať prompty, vyberať efektívnejšie modely alebo prepracovať pracovné postupy, aby riadili prevádzkové náklady a zaistili dobrú používateľskú skúsenosť.
*   **Dôvera, bezpečnosť a súlad s predpismi**: V mnohých aplikáciách je dôležité zaistiť, aby sa agenti správali bezpečne a eticky. Observabilita poskytuje auditnú stopu činností a rozhodnutí agenta. Možno ju použiť na odhalenie a zmiernenie problémov, ako sú injekcie promptov, vytváranie škodlivého obsahu alebo nesprávne zaobchádzanie s osobnými údajmi (PII). Trasovania môžete napríklad skontrolovať a zistiť, prečo agent poskytol určitú odpoveď alebo použil konkrétny nástroj.
*   **Slučky neustáleho zlepšovania**: Údaje z observability sú základom iteratívneho vývojového procesu. Monitorovaním výkonu agentov v reálnom svete môžu tímy identifikovať oblasti na zlepšenie, zhromažďovať údaje na dolaďovanie modelov a overovať vplyv zmien. Vzniká tak spätná väzba, v ktorej poznatky z produkcie získané online vyhodnocovaním usmerňujú offline experimentovanie a zdokonaľovanie, čo vedie k postupnému zlepšovaniu výkonu agenta.

## Kľúčové metriky na sledovanie

Na monitorovanie správania agentov a porozumenie tomuto správaniu by sa mali sledovať rôzne metriky a signály. Konkrétne metriky sa môžu líšiť podľa účelu agenta, no niektoré sú dôležité vždy.

Tu sú niektoré z najbežnejších metrík, ktoré monitorujú nástroje observability:

**Latencia:** Ako rýchlo agent odpovedá? Dlhé čakanie negatívne ovplyvňuje používateľskú skúsenosť. Merajte latenciu úloh aj jednotlivých krokov sledovaním behov agenta. Agenta, ktorému všetky volania modelu trvajú 20 sekúnd, možno napríklad zrýchliť použitím rýchlejšieho modelu alebo paralelným spustením volaní modelu.

**Náklady:** Koľko stojí jeden beh agenta? AI agenti sa spoliehajú na volania LLM, za ktoré sa platí podľa počtu tokenov, alebo na externé API. Časté používanie nástrojov či viacero promptov môžu náklady rýchlo zvýšiť. Ak napríklad agent zavolá LLM päťkrát, aby dosiahol len nepatrné zlepšenie kvality, musíte posúdiť, či sa náklady oplatia, alebo či môžete znížiť počet volaní či použiť lacnejší model. Monitorovanie v reálnom čase môže tiež pomôcť odhaliť neočakávané nárasty (napríklad chyby spôsobujúce nadmerný počet cyklov volaní API).

**Chyby požiadaviek:** Pri koľkých požiadavkách agent zlyhal? Môže ísť o chyby API alebo neúspešné volania nástrojov. Aby bol váš agent v produkcii voči týmto problémom odolnejší, môžete nastaviť záložné riešenia alebo opakovanie pokusov. Ak napríklad poskytovateľ LLM A nefunguje, môžete ako zálohu prepnúť na poskytovateľa LLM B.

**Spätná väzba od používateľov:** Priame hodnotenia používateľov poskytujú cenné poznatky. Môže ísť o výslovné hodnotenia (👍 palec nahor/👎 palec nadol, ⭐ hodnotenie 1 až 5 hviezdičkami) alebo textové komentáre. Sústavná negatívna spätná väzba by vás mala upozorniť, pretože naznačuje, že agent nefunguje podľa očakávaní. 

**Nepriama spätná väzba od používateľov:** Správanie používateľov poskytuje nepriamu spätnú väzbu aj bez výslovného hodnotenia. Môže ísť o okamžité preformulovanie otázky, opakované dopyty alebo kliknutie na tlačidlo opätovného pokusu. Ak napríklad vidíte, že používatelia opakovane kladú tú istú otázku, je to znak, že agent nefunguje podľa očakávaní.

**Presnosť:** Ako často agent vytvára správne alebo žiaduce výstupy? Definície presnosti sa líšia (napríklad správnosť riešenia problémov, presnosť vyhľadávania informácií, spokojnosť používateľov). Najprv treba definovať, ako vyzerá úspech vášho agenta. Presnosť môžete sledovať prostredníctvom automatických kontrol, skóre vyhodnotenia alebo označení dokončenia úlohy. Trasovania môžete napríklad označiť ako „úspešné“ alebo „neúspešné“. 

**Automatizované metriky vyhodnocovania:** Môžete tiež nastaviť automatizované vyhodnocovanie. Napríklad môžete pomocou LLM ohodnotiť výstup agenta, napríklad zistiť, či je užitočný a presný. Existuje aj viacero open source knižníc, ktoré pomáhajú hodnotiť rôzne aspekty agenta. Napríklad [RAGAS](https://docs.ragas.io/) pre agentov RAG alebo [LLM Guard](https://github.com/protectai/llm-guard) na odhaľovanie škodlivého jazyka alebo injekcie promptov. 

V praxi poskytuje najlepšie pokrytie stavu AI agenta kombinácia týchto metrík. V tejto kapitole [ukážkovom notebooku](./code_samples/10-expense_claim-demo.ipynb)si ukážeme, ako tieto metriky vyzerajú na skutočných príkladoch, no najprv sa pozrieme na typický pracovný postup vyhodnocovania.

## Inštrumentujte svojho agenta

Ak chcete zhromažďovať údaje o trasovaní, musíte svoj kód inštrumentovať. Cieľom je inštrumentovať kód agenta tak, aby vytváral trasovania a metriky, ktoré môže platforma observability zachytávať, spracúvať a vizualizovať.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) sa stalo priemyselným štandardom pre observabilitu LLM. Poskytuje súbor rozhraní API, súprav SDK a nástrojov na generovanie, zhromažďovanie a exportovanie telemetrických údajov. 

Existuje mnoho knižníc na inštrumentáciu, ktoré obalia existujúce frameworky agentov a uľahčujú exportovanie spanov OpenTelemetry do nástrojov observability. Microsoft Agent Framework má integráciu s OpenTelemetry priamo zabudovanú. Nižšie je príklad inštrumentácie agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Tento [ukážkový notebook](./code_samples/10-expense_claim-demo.ipynb) v tejto kapitole ukáže, ako inštrumentovať agenta MAF.

**Manuálne vytváranie spanov:** Knižnice na inštrumentáciu poskytujú dobrý základ, no často sa vyskytnú prípady, keď sú potrebné podrobnejšie alebo vlastné informácie. Spany môžete vytvárať manuálne a pridať tak vlastnú aplikačnú logiku. Ešte dôležitejšie je, že automaticky alebo manuálne vytvorené spany môžete obohatiť o vlastné atribúty (známe aj ako značky alebo metadáta). Tieto atribúty môžu zahŕňať údaje špecifické pre podnikanie, priebežné výpočty alebo akýkoľvek kontext užitočný pri ladení či analýze, napríklad `user_id`, `session_id`, alebo `model_version`.

Príklad manuálneho vytvárania trasovaní a spanov pomocou [Python SDK Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Vyhodnocovanie agentov

Observabilita nám poskytuje metriky, no vyhodnocovanie je proces analýzy týchto údajov (a vykonávania testov) s cieľom určiť, ako dobre AI agent funguje a ako ho možno zlepšiť. Inými slovami, keď máte k dispozícii trasovania a metriky, ako ich použijete na posúdenie agenta a prijímanie rozhodnutí? 

Pravidelné vyhodnocovanie je dôležité, pretože AI agenti sú často nedeterministickí a môžu sa meniť (v dôsledku aktualizácií alebo posunu v správaní modelu) – bez vyhodnocovania by ste nevedeli, či váš „inteligentný agent“ naozaj dobre plní svoju úlohu, alebo či sa jeho výkon zhoršil.

Vyhodnocovanie AI agentov sa delí na dve kategórie: **online vyhodnocovanie** a **offline vyhodnocovanie**. Oba prístupy sú hodnotné a navzájom sa dopĺňajú. Zvyčajne začíname offline vyhodnocovaním, pretože ide o nevyhnutné minimum pred nasadením každého agenta.

### Offline vyhodnocovanie

![Položky množiny údajov v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Pri tomto prístupe sa agent vyhodnocuje v kontrolovanom prostredí, zvyčajne pomocou testovacích množín údajov, nie skutočných používateľských dopytov. Používajú sa zostavené množiny údajov, pri ktorých poznáte očakávaný výstup alebo správne správanie, a potom na nich spustíte svojho agenta. 

Ak ste napríklad vytvorili agenta na riešenie slovných matematických úloh, môžete mať [testovaciu množinu údajov](https://huggingface.co/datasets/openai/gsm8k) so 100 úlohami so známymi odpoveďami. Offline vyhodnocovanie sa často vykonáva počas vývoja (a môže byť súčasťou kanálov CI/CD) na kontrolu zlepšení alebo predchádzanie regresiám. Výhodou je, že je **opakovateľné a poskytuje jasné metriky presnosti, pretože poznáte správne odpovede**. Môžete tiež simulovať používateľské dopyty a porovnávať odpovede agenta s ideálnymi odpoveďami alebo použiť automatizované metriky opísané vyššie. 

Hlavnou výzvou offline vyhodnocovania je zaistiť, aby bola testovacia množina komplexná a zostala relevantná – agent môže v pevne stanovenej testovacej množine dosahovať dobré výsledky, no v produkcii sa stretnúť s úplne inými dopytmi. Preto by ste mali testovacie množiny priebežne aktualizovať o nové hraničné prípady a príklady zodpovedajúce situáciám v reálnom svete. Užitočná je kombinácia malých súborov „základných testov“ a väčších vyhodnocovacích množín: malé súbory na rýchle kontroly a väčšie na širšie meranie výkonu.

### Online vyhodnocovanie 

![Prehľad metrík observability](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Ide o vyhodnocovanie agenta v živom prostredí reálneho sveta, teda počas skutočného používania v produkcii. Online vyhodnocovanie zahŕňa monitorovanie výkonu agenta pri skutočných interakciách s používateľmi a priebežnú analýzu výsledkov. 

Môžete napríklad sledovať mieru úspešnosti, skóre spokojnosti používateľov alebo iné metriky v živej prevádzke. Výhodou online vyhodnocovania je, že **zachytí veci, ktoré nemusíte v laboratórnom prostredí predvídať** – môžete pozorovať posun modelu v priebehu času (ak sa účinnosť agenta znižuje v dôsledku zmien vzorcov vstupov) a zachytiť neočakávané dopyty alebo situácie, ktoré sa vo vašich testovacích údajoch nevyskytli. Poskytuje skutočný obraz o tom, ako sa agent správa v reálnom svete. 

Online vyhodnocovanie často zahŕňa zhromažďovanie nepriamej aj priamej spätnej väzby od používateľov, ako už bolo uvedené, a prípadne aj spúšťanie testov v tieni alebo testov/A/B (pri ktorých nová verzia agenta beží súbežne so starou verziou, aby bolo možné ich porovnať). Výzvou je, že získanie spoľahlivých označení alebo skóre pre živé interakcie môže byť zložité – môžete sa spoliehať na spätnú väzbu od používateľov alebo následné metriky (napríklad či používateľ klikol na výsledok). 

### Kombinácia oboch prístupov

Online a offline vyhodnocovanie sa navzájom nevylučujú; naopak, výborne sa dopĺňajú. Poznatky z online monitorovania (napríklad nové typy používateľských dopytov, pri ktorých agent dosahuje slabé výsledky) možno použiť na rozšírenie a zlepšenie offline testovacích množín údajov. Agenti, ktorí dosahujú dobré výsledky v offline testoch, sa zas dajú s väčšou istotou nasadiť a monitorovať online. 

Mnohé tímy v skutočnosti používajú tento cyklus: 

_offline vyhodnotenie -> nasadenie -> online monitorovanie -> zhromaždenie nových prípadov zlyhania -> pridanie do offline množiny údajov -> zdokonalenie agenta -> opakovanie_.

## Bežné problémy

Pri nasadzovaní AI agentov do produkcie sa môžete stretnúť s rôznymi výzvami. Tu sú niektoré bežné problémy a ich možné riešenia:

| **Problém**    | **Možné riešenie**   |
| ------------- | ------------------ |
| AI agent nevykonáva úlohy konzistentne | - Spresnite prompt zadaný AI agentovi a jasne definujte ciele.<br>- Zistite, či pomôže rozdelenie úloh na podúlohy a ich spracovanie viacerými agentmi. |
| AI agent uviazne v nekonečných cykloch  | - Zaistite, aby boli podmienky ukončenia jasne definované a agent vedel, kedy má proces zastaviť.<br>- Pri komplexných úlohách vyžadujúcich uvažovanie a plánovanie použite väčší model špecializovaný na úlohy vyžadujúce uvažovanie. |
| Volania nástrojov AI agenta nefungujú dobre   | - Otestujte a overte výstup nástroja mimo systému agenta.<br>- Spresnite definované parametre, prompty a názvy nástrojov.  |
| Systém viacerých agentov nefunguje konzistentne | - Spresnite prompty zadané jednotlivým agentom tak, aby boli konkrétne a navzájom odlišné.<br>- Vytvorte hierarchický systém s agentom na „smerovanie“ alebo riadiacim agentom, ktorý určí, ktorý agent je vhodný. |

Mnohé z týchto problémov možno účinnejšie identifikovať pomocou observability. Trasovania a metriky, o ktorých sme hovorili, pomáhajú presne určiť, v ktorej časti pracovného postupu agenta vznikajú problémy, a výrazne tak zefektívňujú ladenie a optimalizáciu.

## Riadenie nákladov

Tu je niekoľko stratégií na riadenie nákladov pri nasadzovaní AI agentov do produkcie:

**Používanie menších modelov:** Malé jazykové modely (SLM) sa môžu osvedčiť pri určitých prípadoch použitia agentov a výrazne znížiť náklady. Ako už bolo spomenuté, najlepším spôsobom, ako zistiť, ako dobre bude SLM fungovať vo vašom prípade použitia, je vytvoriť systém hodnotenia, ktorý umožní porovnať jeho výkon s väčšími modelmi. Zvážte použitie SLM na jednoduchšie úlohy, ako je klasifikácia zámerov alebo extrakcia parametrov, a väčšie modely si nechajte na zložité uvažovanie.

**Používanie smerovacieho modelu:** Podobnou stratégiou je používať rôzne modely a veľkosti. Na smerovanie požiadaviek môžete použiť LLM/SLM alebo bezserverovú funkciu, ktorá ich podľa zložitosti priradí najvhodnejším modelom. Pomôže to tiež znížiť náklady a zároveň zabezpečiť výkon pri správnych úlohách. Jednoduché otázky môžete napríklad smerovať na menšie a rýchlejšie modely a drahé veľké modely používať iba pri úlohách vyžadujúcich zložité uvažovanie.

**Ukladanie odpovedí do vyrovnávacej pamäte:** Dobrým spôsobom, ako znížiť počet podobných požiadaviek, je identifikovať bežné požiadavky a úlohy a poskytnúť na ne odpovede ešte predtým, ako prejdú vaším agentickým systémom. Môžete dokonca vytvoriť postup, ktorý pomocou jednoduchších modelov AI určí, nakoľko sa požiadavka podobá na požiadavky uložené vo vyrovnávacej pamäti. Táto stratégia môže výrazne znížiť náklady pri často kladených otázkach alebo bežných pracovných postupoch.

## Pozrime sa, ako to funguje v praxi

Ak chcete spustiť [notebook na hodnotenie Foundry](./code_samples/10-python-agent-framework.ipynb), dokončite [nastavenie kurzu](../00-course-setup/README.md#verify-your-setup). Jeho hodnotiaci nástroj používa rovnaké nasadenie modelu a nevyžaduje externú telemetrickú službu.

V [ukážkovom notebooku tejto časti](./code_samples/10-expense_claim-demo.ipynb)uvidíme príklady toho, ako môžeme pomocou nástrojov pozorovateľnosti monitorovať a vyhodnocovať nášho agenta.


### Máte ďalšie otázky o AI agentoch v produkčnom prostredí?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o AI agentoch.

## Pripravení nasadiť?

Teraz už viete, ako pozorovať agenta pomocou trás, spanov a metrík a ako ho vyhodnocovať offline aj online. Tieto poznatky sa ďalej rozvíjajú v nasledujúcich lekciách vrátane Lekcie 16 o nasadzovaní vo veľkom rozsahu. Ak hľadáte samostatný kurz, ktorý na jednom agentovi spája postupy pre produkčné prostredie od začiatku do konca, pozrite si:

**[Budovanie AI agentov od nuly až po produkciu](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je navrhnutý tak, aby ste ním prechádzali postupne a používali pritom jeden príklad: agenta **na zaškoľovanie vývojárov**. Prevedie tohto agenta celým životným cyklom:

- **Navrhnite**, a potom **vytvorte** pomocou Microsoft Agent Framework.
- **Vyhodnoťte** v Microsoft Foundry s použitím poznatkov o offline a online hodnotení z tejto lekcie.
- **Nasaďte** ho ako hosťovaného agenta a pripravte ho na produkčné prostredie: správa a riadenie, pamäť, sada nástrojov cez MCP a A2A.

Tento kurz predstavuje koncepty produkčného prostredia v rámci viacerých lekcií, zatiaľ čo kurz Zero To Production ich spája do komplexnej cesty od začiatku do konca s jedným agentom.

## Predchádzajúca lekcia

[Návrhový vzor metakognície](../09-metacognition/README.md)

## Nasledujúca lekcia

[Agentické protokoly](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->