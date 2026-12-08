# AI agenti v produkcii: observovateľnosť a vyhodnocovanie

[![AI agenti v produkcii](../../../translated_images/sk/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Keď sa AI agenti presúvajú od experimentálnych prototypov k aplikáciám v reálnom svete, je dôležité vedieť porozumieť ich správaniu, monitorovať ich výkon a systematicky vyhodnocovať ich výstupy.

## Ciele výučby

Po absolvovaní tejto lekcie budete vedieť a rozumieť:
- základným konceptom observovateľnosti a vyhodnocovania agentov
- technikám zlepšovania výkonu, nákladovosti a efektívnosti agentov
- čo a ako systematicky vyhodnocovať vo svojich AI agentoch
- ako kontrolovať náklady pri nasadzovaní AI agentov do produkcie
- ako instrumentovať agentov vytvorených pomocou Microsoft Agent Framework

Cieľom je poskytnúť vám znalosti potrebné na premenu vašich agentov typu „čierna skrinka“ na transparentné, spravovateľné a spoľahlivé systémy.

_**Poznámka:** Je dôležité nasadzovať bezpečných a dôveryhodných AI agentov. Pozrite si aj lekciu [Vytváranie dôveryhodných AI agentov](../06-building-trustworthy-agents/README.md)._

## Trasovania a rozsahy

Nástroje observovateľnosti, ako sú [Langfuse](https://langfuse.com/) alebo [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), zvyčajne predstavujú behy agentov ako trasovania a rozsahy.

- **Trasovanie** predstavuje kompletnú úlohu agenta od začiatku do konca (napríklad spracovanie používateľského dopytu).
- **Rozsahy** sú jednotlivé kroky v rámci trasovania (napríklad volanie jazykového modelu alebo načítanie údajov).

![Strom trasovania v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez observovateľnosti môže AI agent pôsobiť ako „čierna skrinka“ – jeho vnútorný stav a uvažovanie sú nepriehľadné, čo sťažuje diagnostiku problémov alebo optimalizáciu výkonu. Vďaka observovateľnosti sa z agentov stávajú „sklenené skrinky“, ktoré poskytujú transparentnosť nevyhnutnú na budovanie dôvery a zabezpečenie toho, aby fungovali podľa očakávaní. 

## Prečo je observovateľnosť v produkčných prostrediach dôležitá

Prechod AI agentov do produkčných prostredí prináša nový súbor výziev a požiadaviek. Observovateľnosť už nie je len „príjemným bonusom“, ale kritickou schopnosťou:

*   **Ladenie a analýza hlavnej príčiny**: Keď agent zlyhá alebo vytvorí neočakávaný výstup, nástroje observovateľnosti poskytujú trasovania potrebné na určenie zdroja chyby. Je to obzvlášť dôležité pri komplexných agentoch, ktoré môžu zahŕňať viacero volaní LLM, interakcie s nástrojmi a podmienenú logiku.
*   **Správa latencie a nákladov**: AI agenti sa často spoliehajú na LLM a iné externé rozhrania API, ktoré sa účtujú za token alebo volanie. Observovateľnosť umožňuje presne sledovať tieto volania a pomáha identifikovať operácie, ktoré sú príliš pomalé alebo nákladné. Tímy tak môžu optimalizovať výzvy, vyberať efektívnejšie modely alebo prepracovať pracovné postupy, aby riadili prevádzkové náklady a zabezpečili dobrú používateľskú skúsenosť.
*   **Dôvera, bezpečnosť a súlad s predpismi**: V mnohých aplikáciách je dôležité zabezpečiť, aby sa agenti správali bezpečne a eticky. Observovateľnosť poskytuje auditnú stopu činností a rozhodnutí agenta. Možno ju použiť na odhaľovanie a zmierňovanie problémov, ako je injektáž výziev, vytváranie škodlivého obsahu alebo nesprávne zaobchádzanie s osobne identifikovateľnými údajmi (PII). Môžete napríklad skontrolovať trasovania a zistiť, prečo agent poskytol určitú odpoveď alebo použil konkrétny nástroj.
*   **Cykly neustáleho zlepšovania**: Údaje z observovateľnosti sú základom iteratívneho vývojového procesu. Monitorovaním výkonu agentov v reálnom svete môžu tímy identifikovať oblasti na zlepšenie, zhromažďovať údaje na dolaďovanie modelov a overovať vplyv zmien. Vzniká tak spätná väzba, v ktorej poznatky z online vyhodnocovania v produkcii informujú o offline experimentoch a zdokonaľovaní, čo vedie k postupnému zlepšovaniu výkonu agentov.

## Kľúčové metriky na sledovanie

Na monitorovanie a pochopenie správania agentov by sa mal sledovať celý rad metrík a signálov. Konkrétne metriky sa môžu líšiť podľa účelu agenta, no niektoré sú dôležité všeobecne.

Tu sú niektoré z najbežnejších metrík, ktoré nástroje observovateľnosti monitorujú:

**Latencia:** Ako rýchlo agent odpovedá? Dlhé čakanie negatívne vplýva na používateľskú skúsenosť. Latenciu úloh aj jednotlivých krokov by ste mali merať trasovaním behov agenta. Agent, ktorému napríklad všetky volania modelu trvajú 20 sekúnd, by sa dal zrýchliť použitím rýchlejšieho modelu alebo súbežným spustením volaní modelu.

**Náklady:** Koľko stojí jeden beh agenta? AI agenti sa spoliehajú na volania LLM účtované za token alebo na externé rozhrania API. Časté používanie nástrojov alebo viaceré výzvy môžu náklady rýchlo zvýšiť. Ak napríklad agent zavolá LLM päťkrát, aby dosiahol len nepatrné zlepšenie kvality, musíte posúdiť, či sú náklady opodstatnené, alebo či môžete znížiť počet volaní či použiť lacnejší model. Monitorovanie v reálnom čase môže tiež pomôcť odhaliť neočakávané nárasty (napr. chyby spôsobujúce nadmerné cykly volaní API).

**Chyby požiadaviek:** Koľko požiadaviek agent nespracoval úspešne? Môže ísť o chyby API alebo neúspešné volania nástrojov. Aby bol váš agent v produkcii voči takýmto chybám odolnejší, môžete nastaviť záložné riešenia alebo opakované pokusy. Napríklad ak poskytovateľ LLM A nefunguje, ako zálohu použijete poskytovateľa LLM B.

**Spätná väzba používateľov:** Zhromažďovanie priameho hodnotenia od používateľov poskytuje cenné poznatky. Môže ísť o výslovné hodnotenia (👍palec hore/👎palec dole, ⭐1 až 5 hviezdičiek) alebo textové komentáre. Trvalá negatívna spätná väzba by vás mala upozorniť, pretože naznačuje, že agent nefunguje podľa očakávaní. 

**Nepriama spätná väzba používateľov:** Správanie používateľov poskytuje nepriamu spätnú väzbu aj bez výslovných hodnotení. Môže ísť o okamžité preformulovanie otázky, opakované dopyty alebo kliknutie na tlačidlo opakovania. Ak si napríklad všimnete, že používatelia opakovane kladú tú istú otázku, znamená to, že agent nefunguje podľa očakávaní.

**Presnosť:** Ako často agent vytvára správne alebo požadované výstupy? Definícia presnosti sa líši (napr. správnosť riešenia problémov, presnosť vyhľadávania informácií, spokojnosť používateľov). Prvým krokom je určiť, ako vyzerá úspech pre vášho agenta. Presnosť môžete sledovať pomocou automatizovaných kontrol, skóre vyhodnotenia alebo označení dokončenia úlohy. Trasovania môžete napríklad označiť ako „úspešné“ alebo „neúspešné“. 

**Metriky automatizovaného vyhodnocovania:** Môžete tiež nastaviť automatizované vyhodnocovanie. Napríklad môžete použiť LLM na ohodnotenie výstupu agenta, napr. či je užitočný, presný alebo nie. Existuje aj niekoľko open-source knižníc, ktoré pomáhajú hodnotiť rôzne aspekty agenta. Napríklad [RAGAS](https://docs.ragas.io/) pre agentov RAG alebo [LLM Guard](https://github.com/protectai/llm-guard) na odhaľovanie škodlivého jazyka alebo injektáže výziev. 

V praxi poskytuje najlepšie pokrytie stavu AI agenta kombinácia týchto metrík. V [ukážkovom notebooku](./code_samples/10-expense_claim-demo.ipynb) v tejto kapitole si ukážeme, ako tieto metriky vyzerajú na reálnych príkladoch, najprv sa však pozrieme na typický pracovný postup vyhodnocovania.

## Instrumentácia agenta

Na zhromažďovanie údajov o trasovaní budete musieť instrumentovať svoj kód. Cieľom je upraviť kód agenta tak, aby vytváral trasovania a metriky, ktoré môže platforma observovateľnosti zachytávať, spracovávať a vizualizovať.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) sa stalo priemyselným štandardom pre observovateľnosť LLM. Poskytuje súbor rozhraní API, súprav SDK a nástrojov na generovanie, zhromažďovanie a exportovanie telemetrických údajov. 

Existuje mnoho knižníc na instrumentáciu, ktoré obalujú existujúce rámce agentov a uľahčujú exportovanie rozsahov OpenTelemetry do nástroja observovateľnosti. Microsoft Agent Framework má natívnu integráciu s OpenTelemetry. Nižšie je uvedený príklad instrumentácie agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Ukážkový notebook](./code_samples/10-expense_claim-demo.ipynb) v tejto kapitole vám predvedie, ako instrumentovať agenta MAF.

**Manuálne vytváranie rozsahov:** Knižnice na instrumentáciu poskytujú dobrý základ, no často sa vyskytnú prípady, keď sú potrebné podrobnejšie alebo vlastné informácie. Na pridanie vlastnej logiky aplikácie môžete rozsahy vytvárať manuálne. Ešte dôležitejšie je, že nimi môžete obohatiť automaticky alebo manuálne vytvorené rozsahy o vlastné atribúty (známe aj ako značky alebo metadáta). Tieto atribúty môžu zahŕňať údaje špecifické pre danú oblasť podnikania, priebežné výpočty alebo akýkoľvek kontext užitočný na ladenie či analýzu, napríklad `user_id`, `session_id` alebo `model_version`.

Príklad manuálneho vytvárania trasovaní a rozsahov pomocou [súpravy SDK Langfuse pre Python](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Vyhodnocovanie agentov

Observovateľnosť nám poskytuje metriky, ale vyhodnocovanie je proces analýzy týchto údajov (a vykonávania testov) s cieľom zistiť, ako dobre AI agent funguje a ako ho možno zlepšiť. Inými slovami, keď už máte k dispozícii trasovania a metriky, ako ich použijete na posúdenie agenta a prijímanie rozhodnutí? 

Pravidelné vyhodnocovanie je dôležité, pretože AI agenti sú často nedeterministickí a môžu sa vyvíjať (prostredníctvom aktualizácií alebo meniaceho sa správania modelu) – bez vyhodnocovania by ste nevedeli, či váš „inteligentný agent“ skutočne dobre plní svoju úlohu, alebo či sa jeho výkon zhoršil.

Vyhodnocovanie AI agentov sa delí na dve kategórie: **online vyhodnocovanie** a **offline vyhodnocovanie**. Obe sú užitočné a navzájom sa dopĺňajú. Zvyčajne začíname offline vyhodnocovaním, pretože je to nevyhnutné minimum pred nasadením každého agenta.

### Offline vyhodnocovanie

![Položky množiny údajov v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Zahŕňa to vyhodnocovanie agenta v kontrolovanom prostredí, zvyčajne pomocou testovacích množín údajov, nie živých dopytov používateľov. Používate starostlivo zostavené množiny údajov, pri ktorých poznáte očakávaný výstup alebo správne správanie, a potom na nich spustíte svojho agenta. 

Ak ste napríklad vytvorili agenta na riešenie slovných matematických úloh, môžete mať [testovaciu množinu údajov](https://huggingface.co/datasets/openai/gsm8k) so 100 úlohami so známymi odpoveďami. Offline vyhodnocovanie sa často vykonáva počas vývoja (a môže byť súčasťou kanálov CI/CD) na kontrolu zlepšení alebo prevenciu regresií. Výhodou je, že **je opakovateľné a poskytuje jasné metriky presnosti, pretože máte k dispozícii referenčné údaje**. Môžete tiež simulovať dopyty používateľov a porovnávať odpovede agenta s ideálnymi odpoveďami alebo použiť automatizované metriky opísané vyššie. 

Hlavnou výzvou offline vyhodnocovania je zabezpečiť, aby bola testovacia množina údajov komplexná a naďalej relevantná – agent môže dosahovať dobré výsledky na pevne stanovenej testovacej množine, no v produkcii sa stretnúť s veľmi odlišnými dopytmi. Preto by ste mali testovacie množiny priebežne aktualizovať o nové okrajové prípady a príklady zodpovedajúce situáciám v reálnom svete​. Užitočná je kombinácia malých súborov „základných testov“ a väčších súborov na vyhodnocovanie: malé súbory na rýchle kontroly a väčšie na širšie meranie výkonu​.

### Online vyhodnocovanie 

![Prehľad metrík observovateľnosti](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Ide o vyhodnocovanie agenta v živom prostredí reálneho sveta, teda počas skutočného používania v produkcii. Online vyhodnocovanie zahŕňa monitorovanie výkonu agenta pri skutočných interakciách s používateľmi a priebežnú analýzu výsledkov. 

Môžete napríklad sledovať mieru úspešnosti, skóre spokojnosti používateľov alebo iné metriky v živej prevádzke. Výhodou online vyhodnocovania je, že **zachytáva situácie, ktoré by ste v laboratórnych podmienkach nemuseli predvídať** – môžete pozorovať posun modelu v čase (ak účinnosť agenta klesá so zmenou vzorcov vstupov) a zachytiť neočakávané dopyty alebo situácie, ktoré sa vo vašich testovacích údajoch nevyskytovali​. Poskytuje skutočný obraz o tom, ako sa agent správa v reálnom prostredí. 

Online vyhodnocovanie často zahŕňa zhromažďovanie nepriamej aj priamej spätnej väzby od používateľov, ako už bolo spomenuté, a prípadné spúšťanie tieňových testov alebo A/B testov (pri ktorých nová verzia agenta beží súbežne so starou, aby sa dali porovnať). Výzvou je, že môže byť ťažké získať spoľahlivé označenia alebo skóre pre živé interakcie – možno sa budete musieť spoliehať na spätnú väzbu používateľov alebo následné metriky (napríklad či používateľ klikol na výsledok). 

### Kombinovanie oboch prístupov

Online a offline vyhodnocovanie sa navzájom nevylučujú; naopak, výborne sa dopĺňajú. Poznatky z online monitorovania (napr. nové typy dopytov používateľov, pri ktorých agent dosahuje slabé výsledky) možno využiť na rozšírenie a zlepšenie offline testovacích množín údajov. Agenti, ktorí dosahujú dobré výsledky v offline testoch, môžu byť naopak nasadení s väčšou istotou a monitorovaní online. 

Mnohé tímy v skutočnosti používajú tento cyklus: 

_offline vyhodnotenie -> nasadenie -> online monitorovanie -> zhromažďovanie nových prípadov zlyhania -> pridanie do offline množiny údajov -> zdokonalenie agenta -> opakovanie_.

## Bežné problémy

Pri nasadzovaní AI agentov do produkcie môžete naraziť na rôzne výzvy. Tu je niekoľko bežných problémov a ich možných riešení:

| **Problém**    | **Možné riešenie**   |
| ------------- | ------------------ |
| AI agent nevykonáva úlohy konzistentne | - Spresnite výzvu zadanú AI agentovi; jasne stanovte ciele.<br>- Zistite, kde môže pomôcť rozdelenie úloh na podúlohy a ich spracovanie viacerými agentmi. |
| AI agent sa dostáva do nekonečných cyklov  | - Zabezpečte jasne definované podmienky ukončenia, aby agent vedel, kedy má proces zastaviť.<br>- Pri komplexných úlohách vyžadujúcich uvažovanie a plánovanie použite väčší model špecializovaný na úlohy uvažovania. |
| Volania nástrojov AI agenta nefungujú dobre   | - Otestujte a overte výstup nástroja mimo systému agenta.<br>- Spresnite definované parametre, výzvy a názvy nástrojov.  |
| Systém viacerých agentov nefunguje konzistentne | - Spresnite výzvy zadané jednotlivým agentom, aby boli konkrétne a navzájom odlišné.<br>- Vytvorte hierarchický systém s agentom na „smerovanie“ alebo riadiacim agentom, ktorý určí, ktorý agent je ten správny. |

Mnohé z týchto problémov možno účinnejšie identifikovať vďaka zavedenej observovateľnosti. Trasovania a metriky, o ktorých sme hovorili, pomáhajú presne určiť, kde v pracovnom postupe agenta vznikajú problémy, a výrazne tak zefektívňujú ladenie a optimalizáciu.

## Riadenie nákladov

Tu je niekoľko stratégií na riadenie nákladov pri nasadzovaní AI agentov do produkcie:

**Používanie menších modelov:** Malé jazykové modely (SLM) môžu dobre fungovať v určitých agentických prípadoch použitia a výrazne znížia náklady. Ako už bolo spomenuté, najlepším spôsobom, ako zistiť, ako dobre bude SLM fungovať vo vašom prípade použitia, je vytvoriť systém vyhodnocovania, ktorý určí a porovná výkonnosť s väčšími modelmi. Zvážte použitie SLM na jednoduchšie úlohy, ako je klasifikácia zámerov alebo extrakcia parametrov, a väčšie modely si ponechajte na zložité uvažovanie.

**Používanie smerovacieho modelu:** Podobnou stratégiou je používať rôzne modely a ich veľkosti. Na smerovanie požiadaviek podľa zložitosti k najvhodnejším modelom môžete použiť LLM/SLM alebo bezserverovú funkciu. Pomôže to tiež znížiť náklady a zároveň zabezpečiť výkonnosť pri vhodných úlohách. Napríklad smerujte jednoduché dopyty na menšie, rýchlejšie modely a drahé veľké modely používajte iba na úlohy vyžadujúce zložité uvažovanie.

**Ukladanie odpovedí do vyrovnávacej pamäte:** Identifikácia častých požiadaviek a úloh a poskytnutie odpovedí ešte predtým, ako prejdú vaším agentickým systémom, je dobrý spôsob, ako znížiť počet podobných požiadaviek. Môžete dokonca implementovať postup, ktorý pomocou jednoduchších modelov AI určí, nakoľko sa požiadavka podobá požiadavkám uloženým vo vyrovnávacej pamäti. Táto stratégia môže výrazne znížiť náklady pri často kladených otázkach alebo bežných pracovných postupoch.

## Pozrime sa, ako to funguje v praxi

Ak chcete spustiť [notebook na vyhodnocovanie Foundry](./code_samples/10-python-agent-framework.ipynb), dokončite [nastavenie kurzu](../00-course-setup/README.md#verify-your-setup). Jeho vyhodnocovač používa rovnaké nasadenie modelu a nevyžaduje externú službu telemetrie.

V [ukážkovom notebooku tejto časti](./code_samples/10-expense_claim-demo.ipynb) uvidíme príklady použitia nástrojov na pozorovateľnosť na monitorovanie a vyhodnocovanie nášho agenta.


### Máte ďalšie otázky o AI agentoch v produkcii?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde sa môžete stretnúť s ďalšími študentmi, zúčastniť sa konzultačných hodín a získať odpovede na otázky o AI agentoch.

## Predchádzajúca lekcia

[Návrhový vzor metakognície](../09-metacognition/README.md)

## Nasledujúca lekcia

[Agentické protokoly](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->