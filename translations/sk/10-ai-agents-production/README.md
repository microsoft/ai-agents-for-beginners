# AI agenti v produkcii: observabilita a hodnotenie

[![AI agenti v produkcii](../../../translated_images/sk/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Keď sa AI agenti presúvajú od experimentálnych prototypov k aplikáciám v reálnom svete, stáva sa dôležitou schopnosť porozumieť ich správaniu, monitorovať ich výkon a systematicky hodnotiť ich výstupy.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť/porozumieť:
- Základným konceptom observability a hodnotenia agentov
- Technikám na zlepšenie výkonu, nákladov a efektívnosti agentov
- Čomu a ako systematicky hodnotiť svojich AI agentov
- Ako kontrolovať náklady pri nasadzovaní AI agentov do produkcie
- Ako instrumentovať agentov vytvorených pomocou Microsoft Agent Framework

Cieľom je vybaviť vás znalosťami, ktoré vám umožnia premeniť agentov typu „čierna skrinka“ na transparentné, spravovateľné a spoľahlivé systémy.

_**Poznámka:** Je dôležité nasadzovať bezpečných a dôveryhodných AI agentov. Pozrite si aj lekciu [Vytváranie dôveryhodných AI agentov](../06-building-trustworthy-agents/README.md) .._

## Traces a spans

Nástroje observability, ako napríklad [Langfuse](https://langfuse.com/) alebo [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) zvyčajne zobrazujú spustenia agentov vo forme traces a spans.

- **Trace** predstavuje úplnú úlohu agenta od začiatku do konca (napríklad spracovanie používateľského dopytu).
- **Spany** sú jednotlivé kroky v rámci trace (napríklad volanie jazykového modelu alebo načítanie údajov).

![Strom trace v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez observability môže AI agent pôsobiť ako „čierna skrinka“ – jeho vnútorný stav a uvažovanie sú nepriehľadné, čo sťažuje diagnostiku problémov a optimalizáciu výkonu. Vďaka observability sa z agentov stávajú „sklenené skrinky“, ktoré ponúkajú transparentnosť nevyhnutnú na budovanie dôvery a zabezpečenie toho, že fungujú podľa očakávania. 

## Prečo je observabilita dôležitá v produkčnom prostredí

Prechod AI agentov do produkčného prostredia prináša nový súbor výziev a požiadaviek. Observabilita už nie je iba „príjemným bonusom“, ale kritickou schopnosťou:

*   **Ladenie a analýza základnej príčiny**: Keď agent zlyhá alebo vytvorí neočakávaný výstup, nástroje observability poskytujú traces potrebné na určenie zdroja chyby. Je to obzvlášť dôležité pri zložitých agentoch, ktoré môžu zahŕňať viacero volaní LLM, interakcie s nástrojmi a podmienenú logiku.
*   **Správa latencie a nákladov**: AI agenti sa často spoliehajú na LLM a ďalšie externé API, ktorých používanie sa účtuje za token alebo volanie. Observabilita umožňuje presne sledovať tieto volania a pomáha identifikovať operácie, ktoré sú nadmerne pomalé alebo nákladné. Tímy tak môžu optimalizovať prompty, vyberať efektívnejšie modely alebo upravovať pracovné postupy s cieľom riadiť prevádzkové náklady a zabezpečiť dobrú používateľskú skúsenosť.
*   **Dôvera, bezpečnosť a súlad s predpismi**: V mnohých aplikáciách je dôležité zabezpečiť, aby sa agenti správali bezpečne a eticky. Observabilita poskytuje auditnú stopu činností a rozhodnutí agenta. Možno ju použiť na odhaľovanie a zmierňovanie problémov, ako sú prompt injection, generovanie škodlivého obsahu alebo nesprávne zaobchádzanie s osobnými identifikačnými údajmi (PII). Môžete napríklad skontrolovať traces a zistiť, prečo agent poskytol konkrétnu odpoveď alebo použil konkrétny nástroj.
*   **Cykly neustáleho zlepšovania**: Údaje observability sú základom iteratívneho vývojového procesu. Sledovaním výkonu agentov v reálnom svete môžu tímy identifikovať oblasti, ktoré treba zlepšiť, zhromažďovať údaje na dolaďovanie modelov a overovať vplyv zmien. Vzniká tak spätná väzba, v ktorej poznatky z online hodnotenia v produkcii usmerňujú offline experimentovanie a zdokonaľovanie, čo vedie k postupnému zlepšovaniu výkonu agentov.

## Kľúčové metriky na sledovanie

Na monitorovanie správania agentov a porozumenie tomuto správaniu treba sledovať celý rad metrík a signálov. Konkrétne metriky sa môžu líšiť podľa účelu agenta, no niektoré sú dôležité univerzálne.

Tu sú niektoré z najbežnejších metrík, ktoré nástroje observability monitorujú:

**Latencia:** Ako rýchlo agent odpovedá? Dlhé čakanie negatívne ovplyvňuje používateľskú skúsenosť. Latenciu úloh aj jednotlivých krokov by ste mali merať pomocou trasovania spustení agentov. Napríklad agenta, ktorému všetky volania modelu trvajú 20 sekúnd, možno zrýchliť použitím rýchlejšieho modelu alebo paralelným spustením volaní modelu.

**Náklady:** Koľko stojí jedno spustenie agenta? AI agenti využívajú volania LLM, ktorých cena sa účtuje za token, alebo externé API. Časté používanie nástrojov či viacero promptov môžu rýchlo zvýšiť náklady. Ak napríklad agent päťkrát zavolá LLM, aby dosiahol len nepatrné zlepšenie kvality, treba posúdiť, či sa náklady oplatia, alebo či možno znížiť počet volaní či použiť lacnejší model. Monitorovanie v reálnom čase môže tiež pomôcť odhaliť neočakávané nárasty (napr. chyby spôsobujúce nadmerné cykly volaní API).

**Chyby požiadaviek:** Koľko požiadaviek agent nedokázal spracovať? Môže ísť o chyby API alebo neúspešné volania nástrojov. Aby bol agent v produkcii odolnejší voči týmto problémom, môžete nastaviť záložné riešenia alebo opakovanie pokusov. Napríklad ak poskytovateľ LLM A nefunguje, ako zálohu použijete poskytovateľa LLM B.

**Spätná väzba od používateľov:** Priame hodnotenie používateľmi prináša cenné poznatky. Môže zahŕňať výslovné hodnotenia (👍 palec hore/👎 palec dole, ⭐ 1 – 5 hviezdičiek) alebo textové komentáre. Dôsledne negatívna spätná väzba by vás mala upozorniť, pretože signalizuje, že agent nefunguje podľa očakávania. 

**Implicitná spätná väzba od používateľov:** Správanie používateľov poskytuje nepriamu spätnú väzbu aj bez výslovných hodnotení. Môže ísť o okamžité preformulovanie otázky, opakované dopyty alebo kliknutie na tlačidlo opakovania. Ak si napríklad všimnete, že používatelia opakovane kladú tú istú otázku, agent zrejme nefunguje podľa očakávania.

**Presnosť:** Ako často agent vytvára správne alebo žiaduce výstupy? Definície presnosti sa líšia (napr. správnosť riešenia problému, presnosť vyhľadávania informácií, spokojnosť používateľov). Prvým krokom je definovať, ako vyzerá úspech vášho agenta. Presnosť môžete sledovať pomocou automatických kontrol, skóre hodnotenia alebo označení dokončenia úlohy. Napríklad označením traces ako „úspešné“ alebo „neúspešné“. 

**Automatizované metriky hodnotenia:** Môžete tiež nastaviť automatizované hodnotenie. Napríklad môžete pomocou LLM ohodnotiť výstup agenta, napr. zistiť, či je užitočný a presný. Existuje aj viacero open source knižníc, ktoré pomáhajú hodnotiť rôzne aspekty agenta. Napr. [RAGAS](https://docs.ragas.io/) pre agentov RAG alebo [LLM Guard](https://github.com/protectai/llm-guard) na odhaľovanie škodlivého jazyka alebo prompt injection. 

V praxi poskytuje najlepšie pokrytie stavu AI agenta kombinácia týchto metrík. V tejto kapitole [ukážkovom zápisníku](./code_samples/10-expense_claim-demo.ipynb)vám ukážeme, ako tieto metriky vyzerajú na reálnych príkladoch, najprv sa však pozrieme na podobu typického pracovného postupu hodnotenia.

## Instrumentujte svojho agenta

Ak chcete zhromažďovať údaje o trasovaní, musíte instrumentovať svoj kód. Cieľom je instrumentovať kód agenta tak, aby vytváral traces a metriky, ktoré môže platforma observability zachytiť, spracovať a vizualizovať.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) sa stalo priemyselným štandardom pre observabilitu LLM. Poskytuje súbor API, SDK a nástrojov na vytváranie, zhromažďovanie a export telemetrických údajov. 

Existuje mnoho knižníc na instrumentáciu, ktoré obalujú existujúce agentové frameworky a uľahčujú exportovanie spanov OpenTelemetry do nástroja observability. Microsoft Agent Framework má natívnu integráciu s OpenTelemetry. Nižšie je uvedený príklad instrumentácie agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

V [ukážkovom zápisníku](./code_samples/10-expense_claim-demo.ipynb) v tejto kapitole sa predvedie, ako instrumentovať agenta MAF.

**Manuálne vytváranie spanov:** Knižnice na instrumentáciu poskytujú dobrý základ, no často treba aj podrobnejšie alebo prispôsobené informácie. Spany môžete vytvárať manuálne a pridať tak vlastnú logiku aplikácie. Ešte dôležitejšie je, že nimi možno obohatiť automaticky alebo manuálne vytvorené spany o vlastné atribúty (známe aj ako značky alebo metadáta). Tieto atribúty môžu zahŕňať údaje špecifické pre danú oblasť podnikania, priebežné výpočty alebo akýkoľvek kontext užitočný pri ladení či analýze, napríklad `user_id`, `session_id`, alebo `model_version`.

Príklad manuálneho vytvárania traces a spanov pomocou [sady Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Hodnotenie agentov

Observabilita nám poskytuje metriky, no hodnotenie je proces analýzy týchto údajov (a vykonávania testov) s cieľom určiť, ako dobre AI agent funguje a ako ho možno zlepšiť. Inými slovami, keď už máte tieto traces a metriky, ako ich využijete na posúdenie agenta a prijímanie rozhodnutí? 

Pravidelné hodnotenie je dôležité, pretože AI agenti sú často nedeterministickí a ich správanie sa môže meniť (v dôsledku aktualizácií alebo posunu správania modelu) – bez hodnotenia by ste nevedeli, či váš „inteligentný agent“ skutočne dobre plní svoju úlohu, alebo či sa jeho výkon zhoršil.

Hodnotenie AI agentov sa delí na dve kategórie: **online hodnotenie** a **offline hodnotenie**. Obe sú užitočné a navzájom sa dopĺňajú. Zvyčajne začíname offline hodnotením, pretože ide o nevyhnutné minimum pred nasadením každého agenta.

### Offline hodnotenie

![Položky množiny údajov v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Ide o hodnotenie agenta v kontrolovanom prostredí, zvyčajne pomocou testovacích množín údajov, nie živých používateľských dopytov. Používate pripravené množiny údajov, pri ktorých poznáte očakávaný výstup alebo správne správanie, a potom na nich spustíte svojho agenta. 

Ak ste napríklad vytvorili agenta na slovné matematické úlohy, môžete mať [testovaciu množinu údajov](https://huggingface.co/datasets/openai/gsm8k) so 100 úlohami so známymi odpoveďami. Offline hodnotenie sa často vykonáva počas vývoja (a môže byť súčasťou kanálov CI/CD) na kontrolu zlepšení alebo predchádzanie regresiám. Jeho výhodou je, že je **opakovateľné a umožňuje získať jasné metriky presnosti, keďže poznáte správne výsledky**. Môžete tiež simulovať používateľské dopyty a porovnávať odpovede agenta s ideálnymi odpoveďami alebo použiť automatizované metriky opísané vyššie. 

Hlavnou výzvou pri offline hodnotení je zabezpečiť, aby bola testovacia množina údajov komplexná a zostala relevantná – agent môže v pevnej testovacej množine dosahovať dobré výsledky, ale v produkcii sa stretnúť s úplne inými dopytmi. Testovacie množiny preto treba priebežne aktualizovať o nové okrajové prípady a príklady, ktoré odrážajú situácie v reálnom svete. Užitočná je kombinácia malých „rýchlych kontrolných“ testov a väčších množín na hodnotenie: malé množiny umožňujú rýchle kontroly a väčšie poskytujú širší obraz o výkone.

### Online hodnotenie 

![Prehľad metrík observability](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Ide o hodnotenie agenta v živom prostredí reálneho sveta, teda počas skutočného používania v produkcii. Online hodnotenie zahŕňa monitorovanie výkonu agenta pri skutočných interakciách s používateľmi a nepretržitú analýzu výsledkov. 

Môžete napríklad sledovať mieru úspešnosti, skóre spokojnosti používateľov alebo iné metriky pri živom prenose. Výhodou online hodnotenia je, že **zachytáva aj situácie, ktoré v laboratórnom prostredí nemusíte predvídať** – môžete pozorovať posun modelu v priebehu času (ak účinnosť agenta klesá pri zmenách vzorcov vstupov) a zachytiť neočakávané dopyty alebo situácie, ktoré sa nenachádzali v testovacích údajoch. Poskytuje skutočný obraz o tom, ako sa agent správa v praxi. 

Online hodnotenie často zahŕňa zhromažďovanie implicitnej a výslovnej spätnej väzby od používateľov, ako už bolo uvedené, a prípadné vykonávanie testov v režime shadow alebo testov A/B (pri ktorých sa nová verzia agenta spúšťa súbežne so starou, aby sa dali porovnať). Výzvou je, že pri živých interakciách môže byť ťažké získať spoľahlivé štítky alebo skóre – môžete sa spoliehať na spätnú väzbu od používateľov alebo následné metriky (napríklad či používateľ klikol na výsledok). 

### Kombinácia oboch prístupov

Online a offline hodnotenia sa navzájom nevylučujú; naopak, výborne sa dopĺňajú. Poznatky z online monitorovania (napr. nové typy používateľských dopytov, pri ktorých agent podáva slabý výkon) možno využiť na rozšírenie a zlepšenie offline testovacích množín údajov. Agenti, ktorí dosahujú dobré výsledky v offline testoch, sa zasa dajú s väčšou istotou nasadiť a monitorovať online. 

Mnohé tímy v skutočnosti používajú tento cyklus: 

_offline hodnotenie –> nasadenie –> online monitorovanie –> zhromažďovanie nových prípadov zlyhania –> pridanie do offline množiny údajov –> zdokonaľovanie agenta –> opakovanie_.

## Bežné problémy

Pri nasadzovaní AI agentov do produkcie môžete naraziť na rôzne výzvy. Tu sú niektoré bežné problémy a možné riešenia:

| **Problém**    | **Možné riešenie**   |
| ------------- | ------------------ |
| AI agent nevykonáva úlohy konzistentne | - Spresnite prompt zadaný AI agentovi a jasne uveďte ciele.<br>- Zistite, či pomôže rozdeliť úlohy na podúlohy a zveriť ich viacerým agentom. |
| AI agent sa dostáva do nekonečných cyklov  | - Zaistite jasné podmienky ukončenia, aby agent vedel, kedy má proces zastaviť.<br>- Pri zložitých úlohách vyžadujúcich uvažovanie a plánovanie použite väčší model špecializovaný na úlohy vyžadujúce uvažovanie. |
| Volania nástrojov AI agenta nefungujú dobre   | - Otestujte a overte výstup nástroja mimo systému agenta.<br>- Spresnite definované parametre, prompty a názvy nástrojov.  |
| Systém viacerých agentov nefunguje konzistentne | - Spresnite prompty zadané jednotlivým agentom, aby boli konkrétne a navzájom odlišné.<br>- Vytvorte hierarchický systém, v ktorom „smerovací“ agent alebo riadiaci agent určuje, ktorý agent je pre danú úlohu najvhodnejší. |

Mnohé z týchto problémov možno účinnejšie identifikovať, keď je zavedená observabilita. Traces a metriky, o ktorých sme hovorili vyššie, pomáhajú presne určiť, kde v pracovnom postupe agenta vznikajú problémy, a výrazne tak zefektívňujú ladenie a optimalizáciu.

## Riadenie nákladov

Tu je niekoľko stratégií na riadenie nákladov pri nasadzovaní AI agentov do produkcie:

**Používanie menších modelov:** Malé jazykové modely (SLM) môžu dosahovať dobré výsledky pri určitých agentických prípadoch použitia a výrazne znížiť náklady. Ako už bolo spomenuté, vytvorenie systému hodnotenia na určenie a porovnanie výkonu s väčšími modelmi je najlepší spôsob, ako zistiť, ako dobre bude SLM fungovať vo vašom prípade použitia. Zvážte použitie SLM na jednoduchšie úlohy, ako je klasifikácia zámerov alebo extrakcia parametrov, a väčšie modely si ponechajte na komplexné uvažovanie.

**Používanie smerovacieho modelu:** Podobnou stratégiou je používať rôzne modely a veľkosti modelov. Na smerovanie požiadaviek môžete použiť LLM/SLM alebo bezserverovú funkciu, ktorá ich podľa zložitosti nasmeruje na najvhodnejšie modely. Pomôže to tiež znížiť náklady a zároveň zabezpečiť výkon pri správnych úlohách. Napríklad smerujte jednoduché požiadavky na menšie a rýchlejšie modely a drahé veľké modely používajte iba na úlohy vyžadujúce komplexné uvažovanie.

**Ukladanie odpovedí do vyrovnávacej pamäte:** Identifikácia bežných požiadaviek a úloh a poskytovanie odpovedí ešte pred ich spracovaním v agentickom systéme je dobrý spôsob, ako znížiť objem podobných požiadaviek. Môžete dokonca implementovať postup na určenie podobnosti požiadavky s požiadavkami uloženými vo vyrovnávacej pamäti pomocou jednoduchších modelov AI. Táto stratégia môže výrazne znížiť náklady pri často kladených otázkach alebo bežných pracovných postupoch.

## Pozrime sa, ako to funguje v praxi

Ak chcete spustiť [evaluačný zápisník Foundry](./code_samples/10-python-agent-framework.ipynb), dokončite [nastavenie kurzu](../00-course-setup/README.md#verify-your-setup). Jeho evaluátor používa rovnaké nasadenie modelu a nevyžaduje externú telemetrickú službu.

V [ukážkovom zápisníku tejto časti](./code_samples/10-expense_claim-demo.ipynb)uvidíme príklady toho, ako môžeme pomocou nástrojov observability monitorovať a vyhodnocovať nášho agenta.


### Máte ďalšie otázky o AI agentoch v produkčnom prostredí?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , aby ste sa stretli s ďalšími študentmi, zúčastnili sa konzultačných hodín a získali odpovede na otázky o AI agentoch.

## Ste pripravení nasadiť?

Teraz už viete, ako pozorovať agenta pomocou stôp, spanov a metrík a ako ho vyhodnocovať offline aj online. Tieto myšlienky sa rozvíjajú v ďalších lekciách vrátane lekcie 16 o nasadzovaní vo veľkom rozsahu. Ak hľadáte samostatný kurz, ktorý spája postupy pre produkčné prostredie v rámci jedného agenta od začiatku do konca, pozrite si:

**[Vytváranie AI agentov od nuly až po produkčné prostredie](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je určený na absolvovanie v poradí a používa jeden príklad: **agenta na zaškoľovanie vývojárov**. Prevedie tohto agenta celým životným cyklom:

- **Návrh**, potom **zostavenie** pomocou Microsoft Agent Framework.
- **Vyhodnotenie** v Microsoft Foundry s uplatnením myšlienok offline a online vyhodnocovania z tejto lekcie.
- **Nasadenie** ako hosťovaného agenta a príprava na produkčné prostredie: správa, pamäť, sada nástrojov cez MCP a A2A.

Hoci tento kurz predstavuje koncepty pre produkčné prostredie v niekoľkých lekciách, Zero To Production ich spája do komplexnej cesty od začiatku do konca s jedným agentom.

## Predchádzajúca lekcia

[Metakognitívny návrhový vzor](../09-metacognition/README.md)

## Nasledujúca lekcia

[Agentické protokoly](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->