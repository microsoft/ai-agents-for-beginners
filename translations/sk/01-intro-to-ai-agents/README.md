[![Úvod do AI agentov](../../../translated_images/sk/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknite na obrázok vyššie pre prehratie videa k tejto lekcii)_

# Úvod do AI agentov a prípadov použitia agentov

Vitajte v kurze **AI Agentov pre začiatočníkov**! Tento kurz vám poskytne základné poznatky — a skutočný funkčný kód — na začatie tvorby AI agentov od základov.

Príďte sa pozdraviť na <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord komunitu Azure AI</a> — je plná študentov a tvorcov AI, ktorí radi odpovedia na vaše otázky.

Predtým, než sa pustíme do stavby, poďme sa uistiť, že naozaj chápeme, čo AI agent *je* a kedy má zmysel ho použiť.

---

## Úvod

Táto lekcia pokrýva:

- Čo sú AI agenti a aké rôzne typy existujú
- Pre aké druhy úloh sú AI agenti najvhodnejší
- Základné stavebné prvky, ktoré použijete pri navrhovaní agentického riešenia

## Ciele učenia

Na konci tejto lekcie by ste mali byť schopní:

- Vysvetliť, čo je AI agent a ako sa líši od bežného AI riešenia
- Vedieť, kedy siahnuť po AI agentovi (a kedy nie)
- Načrtnúť základný návrh agentického riešenia pre reálny problém

---

## Definovanie AI agentov a typov AI agentov

### Čo sú AI agenti?

Tu je jednoduchý spôsob, ako o tom premýšľať:

> **AI agenti sú systémy, ktoré umožňujú veľkým jazykovým modelom (LLM) skutočne *čosi robiť* — tým, že im dávajú nástroje a vedomosti, aby mohli konať vo svete, nielen odpovedať na podnety.**

Poďme si to trochu rozobrať:

- **Systém** — AI agent nie je len jedna vec. Je to kolekcia častí, ktoré spolupracujú. V jadre má každý agent tri časti:
  - **Prostredie** — Priestor, v ktorom agent pracuje. Pre cestovného agenta by to bola samotná rezervačná platforma.
  - **Senzory** — Ako agent číta aktuálny stav svojho prostredia. Náš cestovný agent by mohol kontrolovať dostupnosť hotelov alebo ceny leteniek.
  - **Aktuátory** — Ako agent vykonáva akciu. Cestovný agent by mohol rezervovať izbu, poslať potvrdenie alebo zrušiť rezerváciu.

![Čo sú AI agenti?](../../../translated_images/sk/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veľké jazykové modely** — Agenti existovali aj pred LLM, ale práve LLM robia moderných agentov tak mocnými. Dokážu rozumieť prirodzenému jazyku, uvažovať o kontexte a premeniť nejasnú požiadavku používateľa na konkrétny plán akcie.

- **Vykonávanie akcií** — Bez agentného systému LLM len generuje text. V agentnom systéme LLM môže skutočne *vykonávať* kroky — vyhľadávať v databáze, volať API, posielať správu.

- **Prístup k nástrojom** — Aké nástroje môže agent používať závisí od (1) prostredia, v ktorom beží, a (2) čo mu vývojár umožní. Cestovný agent môže vedieť vyhľadávať lety, ale nemusí mať prístup k úpravám zákazníckych záznamov — všetko závisí od prepojenia.

- **Pamäť + vedomosti** — Agenti môžu mať krátkodobú pamäť (aktuálnu konverzáciu) a dlhodobú pamäť (zákaznícku databázu, predchádzajúce interakcie). Cestovný agent si môže "pamätať", že preferujete sedadlá pri okne.

---

### Rôzne typy AI agentov

Nie všetci agenti sú stavaní rovnako. Tu je prehľad hlavných typov, na príklade cestovného agenta:

| **Typ agenta** | **Čo robí** | **Príklad cestovného agenta** |
|---|---|---|
| **Agent s jednoduchou reflexiou** | Nasleduje pevne dané pravidlá — žiadna pamäť, žiadne plánovanie. | Vidí sťažnosť v e-maile → prepája ju na zákaznícky servis. To je všetko. |
| **Agent s modelom reflexie** | Udržiava interný model sveta a aktualizuje ho s meniacimi sa podmienkami. | Sleduje historické ceny leteniek a upozorňuje na trasy, ktoré náhle zdraželi. |
| **Agent so zameraním na cieľ** | Má cieľ a krok za krokom zvažuje, ako ho dosiahnuť. | Rezervuje celú cestu (lety, auto, hotel) začínajúc od vašej aktuálnej polohy až do cieľa. |
| **Agent založený na užitočnosti** | Nielenže nájde *nejaké* riešenie — nájde *najlepšie* riešenie vážením kompromisov. | Vyvažuje náklady vs. pohodlie aby našiel cestu, ktorá najviac vyhovuje vašim preferenciám. |
| **Učiaci sa agent** | Zlepšuje sa v čase učením sa z spätnej väzby. | Prispôsobuje budúce odporúčania pre rezervácie na základe dotazníkov po ceste. |
| **Hierarchický agent** | Vysokoúrovňový agent rozdeľuje prácu na podúlohy a deleguje ich nižším agentom. | Požiadavka "zrušiť cestu" sa rozdelí na: zrušiť let, zrušiť hotel, zrušiť prenájom auta — každé rieši podagent. |
| **Systémy viacerých agentov (MAS)** | Viacero nezávislých agentov pracuje spolu (alebo súťaží). | Spolupráca: samostatní agenti riešia hotely, lety a zábavu. Súťaž: viacerí agenti súťažia o obsadenie hotelových izieb za najlepšiu cenu. |

Microsoft platformy tiež klasifikujú agentov podľa toho, kto riadi orchestráciu — logiku rozhodujúcu, ktorý krok nasleduje. Tieto platformové kategórie sú nezávislé od vyššie spomenutých typov založených na správaní: váš cestovný asistent môže používať orchestráciu Microsoftu alebo váš vlastný kód. Porovnajte možnosti v [Microsoft typy agentov na prvý pohľad v lekcii 02](../02-explore-agentic-frameworks/README.md#typy-microsoft-agentov-na-prvý-pohľad).

---

## Kedy použiť AI agentov

To, že *môžete* použiť AI agenta, ešte neznamená, že *vždy* by ste ho mali použiť. Tu sú situácie, kde agenti naozaj vynikajú:

![Kedy použiť AI agentov?](../../../translated_images/sk/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Otvorené problémy** — keď sa kroky na vyriešenie problému nedajú vopred naprogramovať. Potrebujete, aby LLM dynamicky určil cestu.
- **Viacstupňové procesy** — úlohy, ktoré vyžadujú použitie nástrojov počas viacerých krokov, nie len jedno jednoduché vyhľadanie alebo generovanie.
- **Zlepšovanie v čase** — keď chcete, aby sa systém zlepšoval na základe spätnej väzby používateľov alebo signálov z prostredia.

Hlbšie sa pozrieme na to, kedy (a kedy *nie*) použiť AI agentov v lekcii **Budovanie dôveryhodných AI agentov** neskôr v kurze.

---

## Základy agentických riešení

### Vývoj agenta

Prvou vecou, ktorú urobíte pri tvorbe agenta, je definovať *čo môže robiť* — jeho nástroje, akcie a správanie.

V tomto kurze používame **Microsoft Foundry Agent Service** ako našu hlavnú platformu. Podporuje:

- Modely od poskytovateľov ako OpenAI, Mistral a Meta (Llama)
- Licencované dáta od poskytovateľov ako Tripadvisor
- Štandardizované definície nástrojov OpenAPI 3.0

### Agentické vzory

Komunikujete s LLM prostredníctvom podnetov (promptov). Pri agentoch nemôžete vždy ručne vymyslieť každý podnet — agent potrebuje konať v mnohých krokoch. Tu prichádzajú na rad **agentické vzory**. Sú to opakovane použiteľné stratégie na podávanie podnetov a orchestráciu LLM spôsobom, ktorý je škálovateľnejší a spoľahlivejší.

Tento kurz je štruktúrovaný okolo najbežnejších a najpoužívanejších agentických vzorov.

### Agentické rámce

Agentické rámce poskytujú vývojárom pripravené šablóny, nástroje a infraštruktúru na tvorbu agentov. Uľahčujú:

- Prepojenie nástrojov a schopností
- Sledovanie, čo agent robí (a ladenie pri problémoch)
- Spoluprácu medzi viacerými agentmi

V tomto kurze sa zameriavame na **Microsoft Agent Framework (MAF)** pre tvorbu produkčne pripravených agentov.

---

## Ukážky kódu

Pripravení vidieť to v akcii? Tu sú ukážky kódu pre túto lekciu:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Máte otázky?

Pridajte sa do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pre spojenie s ďalšími študentmi, účasť na konzultačných hodinách a získanie odpovedí na vaše otázky o AI agentoch od komunity.


---

## Rýchle testovanie tohto agenta (voliteľné)

Keď sa naučíte nasadzovať agentov v [lekcii 16](../16-deploying-scalable-agents/README.md), môžete pridať rýchlu kontrolu stavu po nasadení pre tento `TravelAgent` lekcie s pripraveným katalógom [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Pozrite si [`tests/README.md`](../tests/README.md), ako ho spustiť.

---

## Predchádzajúca lekcia

[Nastavenie kurzu](../00-course-setup/README.md)

## Nasledujúca lekcia

[Preskúmanie agentických rámcov](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->