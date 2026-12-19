[![Úvod do AI agentov](../../../translated_images/sk/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknutím na obrázok vyššie si pozrite video k tejto lekcii)_

# Úvod do AI agentov a prípady ich použitia

Vitajte v kurze **AI agenti pre začiatočníkov** kurz! Tento kurz vám poskytne základné znalosti — a funkčný kód — potrebné na to, aby ste mohli začať vytvárať AI agentov od základov.

Príďte nás pozdraviť v komunite <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI na Discorde</a> — nájdete tam množstvo študentov a tvorcov AI, ktorí vám radi odpovedia na otázky.

Skôr než sa pustíme do tvorby, uistime sa, že naozaj rozumieme tomu, čo AI agent *je* a kedy má zmysel ho použiť.

---

## Úvod

V tejto lekcii sa dozviete:

- Čo sú AI agenti a aké rôzne typy existujú
- Na aké druhy úloh sa AI agenti hodia najviac
- Základné stavebné prvky, ktoré použijete pri návrhu agentického riešenia

## Ciele vzdelávania

Na konci tejto lekcie by ste mali vedieť:

- Vysvetliť, čo je AI agent a čím sa líši od bežného riešenia AI
- Vedieť, kedy siahnuť po AI agentovi (a kedy nie)
- Navrhnúť základné agentické riešenie skutočného problému

---

## Definícia AI agentov a ich typy

### Čo sú AI agenti?

Môžeme sa na to pozrieť takto:

> **AI agenti sú systémy, ktoré umožňujú veľkým jazykovým modelom (LLM) naozaj *konať* — tým, že im poskytujú nástroje a znalosti na pôsobenie vo svete, nielen na odpovedanie na výzvy.**

Pozrime sa na to podrobnejšie:

- **Systém** — AI agent nie je iba jedna vec. Je to súbor vzájomne spolupracujúcich častí. Každý agent má vo svojom jadre tri zložky:
  - **Prostredie** — Priestor, v ktorom agent pracuje. V prípade agenta na rezerváciu ciest by to bola samotná rezervačná platforma.
  - **Senzory** — Spôsob, akým agent zisťuje aktuálny stav svojho prostredia. Náš cestovný agent by mohol kontrolovať dostupnosť hotelov alebo ceny leteniek.
  - **Akčné prvky** — Spôsob, akým agent vykonáva činnosti. Cestovný agent by mohol rezervovať izbu, odoslať potvrdenie alebo zrušiť rezerváciu.

![Čo sú AI agenti?](../../../translated_images/sk/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veľké jazykové modely** — Agenti existovali aj pred LLM, no práve LLM robia moderných agentov takými výkonnými. Rozumejú prirodzenému jazyku, uvažujú v kontexte a dokážu premeniť nejasnú požiadavku používateľa na konkrétny akčný plán.

- **Vykonávanie činností** — Bez agentického systému LLM iba generuje text. V rámci agentického systému môže LLM skutočne *vykonávať* jednotlivé kroky — vyhľadávať v databáze, volať rozhranie API, odosielať správu.

- **Prístup k nástrojom** — To, ktoré nástroje môže agent používať, závisí od (1) prostredia, v ktorom funguje, a od toho, (2) čo mu vývojár sprístupnil. Cestovný agent môže vyhľadávať lety, ale nemusí mať možnosť upravovať záznamy zákazníkov — všetko závisí od toho, čo mu nastavíte.

- **Pamäť a znalosti** — Agenti môžu mať krátkodobú pamäť (aktuálnej konverzácie) aj dlhodobú pamäť (databázy zákazníkov a predchádzajúcich interakcií). Cestovný agent si môže „zapamätať“, že uprednostňujete sedadlá pri okne.

---

### Rôzne typy AI agentov

Nie všetci agenti fungujú rovnako. Tu je prehľad hlavných typov na príklade agenta na rezerváciu ciest:

| **Typ agenta** | **Čo robí** | **Príklad cestovného agenta** |
|---|---|---|
| **Jednoduchí reflexní agenti** | Riadia sa pevne zakódovanými pravidlami — bez pamäte a plánovania. | Uvidia e-mail so sťažnosťou → prepošlú ho zákazníckemu servisu. A tým to končí. |
| **Modelovo založení reflexní agenti** | Udržiavajú si interný model sveta a aktualizujú ho podľa zmien. | Sledujú historické ceny leteniek a upozorňujú na trasy, ktoré náhle zdraželi. |
| **Cieľovo orientovaní agenti** | Majú stanovený cieľ a postupne zisťujú, ako ho dosiahnuť. | Zarezervujú celý výlet (lety, auto, hotel) z aktuálnej polohy až do cieľovej destinácie. |
| **Agenti založení na užitočnosti** | Nehľadajú len *nejaké* riešenie — hľadajú *najlepšie* riešenie na základe zváženia rôznych kompromisov. | Vyvažujú cenu a pohodlie, aby našli cestu s najlepším hodnotením podľa vašich preferencií. |
| **Učiaci sa agenti** | Postupom času sa zlepšujú tým, že sa učia zo spätnej väzby. | Upravujú budúce odporúčania rezervácií na základe výsledkov dotazníka po ceste. |
| **Hierarchickí agenti** | Agent na vyššej úrovni rozdeľuje prácu na čiastkové úlohy a deleguje ich na agentov nižšej úrovne. | Požiadavka „zrušiť cestu“ sa rozdelí na zrušenie letu, hotela a prenájmu auta — každú úlohu spracuje samostatný podagent. |
| **Systémy s viacerými agentmi (MAS)** | Spolupracuje viacero nezávislých agentov (alebo si konkurujú). | Spolupráca: samostatní agenti sa starajú o hotely, lety a zábavu. Konkurencia: viacerí agenti súťažia o rezerváciu hotelových izieb za najlepšiu cenu. |

Platformy Microsoftu klasifikujú agentov aj podľa toho, kto riadi orchestráciu — logiku, ktorá rozhoduje o ďalšom kroku. Tieto možnosti platforiem sa líšia od vyššie uvedených typov založených na správaní: váš cestovný asistent môže využívať orchestráciu od Microsoftu alebo vlastný kód. Porovnanie možností nájdete v časti [Prehľad typov agentov od Microsoftu v lekcii 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kedy používať AI agentov

To, že *môžete* použiť AI agenta, ešte neznamená, že by ste ho vždy *mali*. použiť. Tu sú situácie, v ktorých sa agentom naozaj darí:

![Kedy používať AI agentov?](../../../translated_images/sk/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Otvorené problémy** — Keď sa kroky potrebné na vyriešenie problému nedajú naprogramovať vopred. LLM musí dynamicky určiť postup.
- **Viackrokové procesy** — Úlohy, pri ktorých treba používať nástroje počas viacerých interakcií, nielen vykonať jedno vyhľadanie alebo generovanie.
- **Postupné zlepšovanie** — Keď chcete, aby sa systém zlepšoval na základe spätnej väzby používateľov alebo signálov z prostredia.

Podrobnejšie sa pozrieme na to, kedy (a kedy *nepoužívať*) AI agentov v lekcii **Tvorba dôveryhodných AI agentov** neskôr v kurze.

---

## Základy agentických riešení

### Vývoj agentov

Pri tvorbe agenta najprv definujete, *čo dokáže* — teda jeho nástroje, činnosti a správanie.

V tomto kurze používame ako hlavnú platformu **Microsoft Foundry Agent Service** . Podporuje:

- modely od poskytovateľov, ako sú OpenAI, Mistral a Meta (Llama)
- licencované údaje od poskytovateľov, ako je Tripadvisor
- štandardizované definície nástrojov OpenAPI 3.0

### Agentické vzory

S LLM komunikujete prostredníctvom výziev. Pri agentoch nie je vždy možné ručne vytvoriť každú výzvu — agent musí vykonávať činnosti v mnohých krokoch. Práve tu prichádzajú na rad **agentické vzory** . Ide o opakovane použiteľné stratégie na zadávanie výziev LLM a ich orchestráciu, ktoré sú škálovateľnejšie a spoľahlivejšie.

Tento kurz je zameraný na najbežnejšie a najužitočnejšie agentické vzory.

### Agentické frameworky

Agentické frameworky poskytujú vývojárom hotové šablóny, nástroje a infraštruktúru na tvorbu agentov. Uľahčujú:

- prepájanie nástrojov a funkcií
- sledovanie činnosti agenta (a ladenie problémov)
- spoluprácu viacerých agentov

V tomto kurze sa zameriame na **Microsoft Agent Framework (MAF)** na tvorbu agentov pripravených na produkčné nasadenie.

---

## Ukážky kódu

Pred spustením poznámkového bloku Pythonu dokončite [prípravu kurzu a kontroly prihlásenia](../00-course-setup/README.md#verify-your-setup). Stačí osobné konto Microsoft s prístupom k projektu Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Máte otázky?

Pridajte sa na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a spojte sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o AI agentoch od komunity.


---

## Testovanie agenta (Voliteľné)

Keď sa naučíte nasadzovať agentov v lekcii [16](../16-deploying-scalable-agents/README.md), môžete pridať rýchlu kontrolu stavu po nasadení pre túto lekciu `TravelAgent` z hotového katalógu [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Pozrite si [`tests/README.md`](../tests/README.md) postup spustenia.

---

## Predchádzajúca lekcia

[Nastavenie kurzu](../00-course-setup/README.md)

## Nasledujúca lekcia

[Skúmanie agentických frameworkov](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->