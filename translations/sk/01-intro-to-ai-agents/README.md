[![Úvod do AI agentov](../../../translated_images/sk/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknutím na obrázok vyššie si pozriete video k tejto lekcii)_

# Úvod do AI agentov a prípady ich použitia

Vitajte v kurze **AI agenti pre začiatočníkov**! Tento kurz vám poskytne základné znalosti — a funkčný kód — ktoré potrebujete na to, aby ste mohli začať vytvárať AI agentov od úplných základov.

Príďte nás pozdraviť v <a href="https://discord.gg/kzRShWzttr" target="_blank">komunite Azure AI na Discorde</a> — nájdete tam veľa študentov a tvorcov AI, ktorí vám radi odpovedia na otázky.

Skôr než sa pustíme do tvorby, uistime sa, že naozaj rozumieme tomu, čo *je* AI agent a kedy má zmysel ho použiť.

---

## Úvod

Táto lekcia sa venuje týmto témam:

- Čo sú AI agenti a aké rôzne typy existujú
- Na aké druhy úloh sa AI agenti hodia najlepšie
- Základné stavebné prvky, ktoré budete používať pri navrhovaní agentického riešenia

## Ciele vzdelávania

Na konci tejto lekcie by ste mali vedieť:

- Vysvetliť, čo je AI agent a v čom sa líši od bežného riešenia AI
- Vedieť, kedy použiť AI agenta (a kedy nie)
- Načrtnúť základný návrh agentického riešenia skutočného problému

---

## Definícia AI agentov a typy AI agentov

### Čo sú AI agenti?

Jednoducho si to môžete predstaviť takto:

> **AI agenti sú systémy, ktoré umožňujú veľkým jazykovým modelom (LLM) skutočne *konať* — poskytujú im nástroje a znalosti, aby mohli pôsobiť vo svete, nielen reagovať na výzvy.**

Poďme si to trochu rozobrať:

- **Systém** — AI agent nie je len jedna vec. Je to súbor častí, ktoré spolupracujú. Každý agent má v jadre tri prvky:
  - **Prostredie** — Priestor, v ktorom agent pracuje. V prípade agenta na rezerváciu cestovania by to bola samotná rezervačná platforma.
  - **Senzory** — Spôsob, akým agent zisťuje aktuálny stav svojho prostredia. Náš cestovný agent môže kontrolovať dostupnosť hotelov alebo ceny leteniek.
  - **Akčné členy** — Spôsob, akým agent vykonáva činnosti. Cestovný agent môže rezervovať izbu, odoslať potvrdenie alebo zrušiť rezerváciu.

![Čo sú AI agenti?](../../../translated_images/sk/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veľké jazykové modely** — Agenti existovali aj pred LLM, no práve LLM dodávajú moderným agentom ich veľkú silu. Dokážu rozumieť prirodzenému jazyku, uvažovať o kontexte a premeniť nejasnú požiadavku používateľa na konkrétny plán činností.

- **Vykonávanie činností** — Bez systému agenta LLM iba generuje text. V rámci systému agenta môže LLM skutočne *vykonávať* kroky — vyhľadávať v databáze, volať API, odosielať správy.

- **Prístup k nástrojom** — To, aké nástroje môže agent používať, závisí od (1) prostredia, v ktorom beží, a (2) toho, čo mu vývojár sprístupnil. Cestovný agent môže vyhľadávať lety, ale nemusí mať možnosť upravovať záznamy zákazníkov — záleží na tom, čo mu zapojíte.

- **Pamäť + znalosti** — Agenti môžu mať krátkodobú pamäť (aktuálnu konverzáciu) a dlhodobú pamäť (databázu zákazníkov, predchádzajúce interakcie). Cestovný agent si môže „zapamätať“, že uprednostňujete sedadlá pri okne.

---

### Rôzne typy AI agentov

Nie všetci agenti sú vytvorení rovnako. Tu je prehľad hlavných typov na príklade cestovného agenta:

| **Typ agenta** | **Čo robí** | **Príklad cestovného agenta** |
|---|---|---|
| **Jednoduché reaktívne agenty** | Riadia sa pevne zakódovanými pravidlami — bez pamäte a plánovania. | Zaznamená e-mail so sťažnosťou → prepošle ho zákazníckemu servisu. A to je všetko. |
| **Modelovo založené reaktívne agenty** | Udržiavajú interný model sveta a aktualizujú ho pri zmenách. | Sledujú historické ceny leteniek a upozorňujú na trasy, ktorých ceny náhle stúpli. |
| **Cieľovo orientované agenty** | Majú stanovený cieľ a zisťujú, ako ho krok za krokom dosiahnuť. | Zarezervujú celú cestu (lety, auto, hotel) z vašej aktuálnej polohy do cieľovej destinácie. |
| **Agenty založené na užitočnosti** | Nehľadajú iba *nejaké* riešenie — nájdu *najlepšie* riešenie zvážením kompromisov. | Zvažujú cenu a pohodlie, aby našli cestu, ktorá najlepšie zodpovedá vašim preferenciám. |
| **Učiace sa agenty** | Postupne sa zlepšujú učením sa zo spätnej väzby. | Prispôsobujú budúce odporúčania pri rezervácii na základe výsledkov dotazníka po ceste. |
| **Hierarchické agenty** | Agent na vyššej úrovni rozdeľuje prácu na čiastkové úlohy a deleguje ich agentom na nižšej úrovni. | Požiadavka „zrušiť cestu“ sa rozdelí na zrušenie letu, hotela a prenájmu auta — každú úlohu vybaví podagent. |
| **Viacagentové systémy (MAS)** | Viaceré nezávislé agenty spolupracujú (alebo súťažia). | Spolupráca: samostatné agenty sa starajú o hotely, lety a zábavu. Súťaž: viaceré agenty súťažia o obsadenie hotelových izieb za najlepšiu cenu. |

Platformy Microsoftu klasifikujú agentov aj podľa toho, kto riadi orchestráciu — logiku, ktorá určuje, ktorý krok sa vykoná ako ďalší. Tieto platformové možnosti sa líšia od vyššie uvedených typov založených na správaní: váš cestovný asistent môže používať orchestráciu od Microsoftu alebo váš vlastný kód. Porovnajte možnosti v časti [Typy agentov Microsoftu v skratke v lekcii 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kedy používať AI agentov

To, že *môžete* použiť AI agenta, ešte neznamená, že by ste ho vždy *mali* použiť. Tu sú situácie, v ktorých sa agentom naozaj darí:

![Kedy používať AI agentov?](../../../translated_images/sk/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Otvorené problémy** — Keď kroky potrebné na vyriešenie problému nemožno vopred naprogramovať. Potrebujete, aby LLM dynamicky určil postup.
- **Viackrokové procesy** — Úlohy, ktoré si vyžadujú používanie nástrojov v niekoľkých krokoch, nielen jednorazové vyhľadanie alebo generovanie.
- **Postupné zlepšovanie** — Keď chcete, aby sa systém zlepšoval na základe spätnej väzby od používateľov alebo signálov z prostredia.

V lekcii **Tvorba dôveryhodných AI agentov**, ktorá nasleduje neskôr v kurze, sa podrobnejšie pozrieme na to, kedy AI agentov používať (a kedy *nie*).

---

## Základy agentických riešení

### Vývoj agentov

Pri tvorbe agenta najprv určíte, *čo dokáže* — jeho nástroje, činnosti a správanie.

V tomto kurze používame ako hlavnú platformu **Microsoft Foundry Agent Service**. Podporuje:

- Modely od poskytovateľov, ako sú OpenAI, Mistral a Meta (Llama)
- Licencované údaje od poskytovateľov, ako je Tripadvisor
- Štandardizované definície nástrojov OpenAPI 3.0

### Agentické vzory

S LLM komunikujete prostredníctvom výziev. Pri agentoch nemôžete vždy každú výzvu ručne vytvoriť — agent musí vykonávať činnosti v mnohých krokoch. Práve tu prichádzajú na rad **agentické vzory**. Sú to opakovane použiteľné stratégie na zadávanie výziev LLM a ich orchestráciu škálovateľnejším a spoľahlivejším spôsobom.

Tento kurz je postavený na najbežnejších a najužitočnejších agentických vzoroch.

### Agentické rámce

Agentické rámce poskytujú vývojárom hotové šablóny, nástroje a infraštruktúru na tvorbu agentov. Uľahčujú:

- Zapojenie nástrojov a schopností
- Sledovanie činnosti agenta (a ladenie problémov, keď sa niečo pokazí)
- Spoluprácu viacerých agentov

V tomto kurze sa zameriavame na **Microsoft Agent Framework (MAF)** na tvorbu agentov pripravených na produkčné nasadenie.

---

## Ukážky kódu

Pred spustením poznámkového bloku Pythonu dokončite [nastavenie kurzu a kontroly prihlásenia](../00-course-setup/README.md#verify-your-setup). Stačí osobné konto Microsoft s prístupom k projektu Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Máte otázky?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), spojte sa s ostatnými študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na svoje otázky o AI agentoch od komunity.


---

## Rýchly test tohto agenta (voliteľné)

Keď sa v [lekcii 16](../16-deploying-scalable-agents/README.md) naučíte nasadzovať agentov, môžete pre `TravelAgent` z tejto lekcie pridať rýchlu kontrolu stavu po nasadení pomocou hotového katalógu [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Informácie o spustení nájdete v časti [`tests/README.md`](../tests/README.md).

---

## Predchádzajúca lekcia

[Nastavenie kurzu](../00-course-setup/README.md)

## Nasledujúca lekcia

[Skúmanie agentických rámcov](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->