[![Ako navrhovať dobrých AI agentov](../../../translated_images/sk/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Kliknutím na obrázok vyššie zobrazíte video k tejto lekcii)_
# Princípy návrhu agentických systémov AI

## Úvod

Existuje mnoho spôsobov, ako uvažovať o vytváraní agentických systémov AI. Keďže nejednoznačnosť je pri návrhu generatívnej AI vlastnosťou, nie chybou, inžinieri niekedy ťažko zisťujú, kde vôbec začať. Vytvorili sme súbor princípov návrhu UX zameraných na človeka, ktoré vývojárom umožňujú vytvárať agentické systémy orientované na zákazníka, aby riešili jeho obchodné potreby. Tieto princípy návrhu nepredstavujú záväznú architektúru, ale skôr východiskový bod pre tímy, ktoré definujú a vytvárajú agentické prostredia.

Vo všeobecnosti by agenti mali:

- Rozširovať a znásobovať ľudské schopnosti (brainstorming, riešenie problémov, automatizácia atď.)
- Dopĺňať medzery vo vedomostiach (pomôcť mi zorientovať sa v oblastiach poznania, preklad atď.)
- Uľahčovať a podporovať spoluprácu spôsobmi, ktoré nám ako jednotlivcom vyhovujú pri práci s ostatnými
- Pomáhať nám stať sa lepšou verziou samých seba (napr. životný kouč/úlohový majster, pomáhať nám učiť sa zručnostiam emočnej regulácie a všímavosti, budovať odolnosť atď.)

## Čo sa naučíte v tejto lekcii

- Aké sú princípy návrhu agentických systémov
- Aké pokyny treba dodržiavať pri uplatňovaní týchto princípov návrhu
- Príklady použitia princípov návrhu

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

1. Vysvetliť, čo sú princípy návrhu agentických systémov
2. Vysvetliť pokyny na používanie princípov návrhu agentických systémov
3. Pochopiť, ako vytvoriť agenta pomocou princípov návrhu agentických systémov

## Princípy návrhu agentických systémov

![Princípy návrhu agentických systémov](../../../translated_images/sk/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (priestor)

Toto je prostredie, v ktorom agent funguje. Tieto princípy usmerňujú, ako navrhujeme agentov na pôsobenie vo fyzickom a digitálnom svete.

- **Prepájanie, nie rozdeľovanie** – pomáhať prepájať ľudí s inými ľuďmi, udalosťami a využiteľnými poznatkami na podporu spolupráce a vytvárania spojení.
- Agenti pomáhajú prepájať udalosti, poznatky a ľudí.
- Agenti zbližujú ľudí. Nie sú navrhnutí tak, aby ľudí nahrádzali alebo znevažovali.
- **Ľahko dostupný, no občas neviditeľný** – agent pracuje prevažne na pozadí a upozorní nás len vtedy, keď je to relevantné a vhodné.
  - Agent je ľahko vyhľadateľný a dostupný oprávneným používateľom na akomkoľvek zariadení alebo platforme.
  - Agent podporuje multimodálne vstupy a výstupy (zvuk, hlas, text atď.).
  - Agent môže plynulo prepínať medzi popredím a pozadím, medzi proaktívnym a reaktívnym režimom, podľa toho, ako vyhodnocuje potreby používateľa.
  - Agent môže fungovať neviditeľne, no jeho procesy na pozadí a spolupráca s inými agentmi sú pre používateľa transparentné a používateľ ich môže ovládať.

### Agent (čas)

Toto opisuje, ako agent funguje v čase. Tieto princípy usmerňujú, ako navrhujeme agentov, ktorí pracujú s minulosťou, prítomnosťou a budúcnosťou.

- **Minulosť**: Zohľadňovanie histórie zahŕňajúcej stav aj kontext.
  - Agent poskytuje relevantnejšie výsledky na základe analýzy rozsiahlejších historických údajov, nielen samotnej udalosti, ľudí alebo stavov.
  - Agent vytvára prepojenia na základe minulých udalostí a aktívne reflektuje spomienky, aby sa zapojil do aktuálnych situácií.
- **Prítomnosť**: Upozorňovanie namiesto oznamovania.
  - Agent uplatňuje komplexný prístup k interakcii s ľuďmi. Keď nastane udalosť, ide nad rámec statického oznámenia alebo inej formálnej statickej podoby. Agent môže zjednodušiť postupy alebo dynamicky vytvárať podnety, ktoré v správnom okamihu upriamia pozornosť používateľa.
  - Agent poskytuje informácie na základe kontextového prostredia a spoločenských a kultúrnych zmien, prispôsobené zámeru používateľa.
  - Interakcia s agentom môže byť postupná a môže sa vyvíjať/rásť na zložitosti, aby používateľov dlhodobo posilňovala.
- **Budúcnosť**: Prispôsobovanie a vývoj.
  - Agent sa prispôsobuje rôznym zariadeniam, platformám a modalitám.
  - Agent sa prispôsobuje správaniu používateľa a jeho potrebám v oblasti prístupnosti a možno ho ľubovoľne prispôsobiť.
  - Agent sa formuje a vyvíja prostredníctvom neustálej interakcie s používateľom.

### Agent (jadro)

Toto sú kľúčové prvky jadra návrhu agenta.

- **Prijať neistotu, ale budovať dôveru**.
  - Určitá miera neistoty agenta sa očakáva. Neistota je kľúčovým prvkom návrhu agenta.
  - Dôvera a transparentnosť sú základnými vrstvami návrhu agenta.
  - Ľudia majú kontrolu nad tým, kedy je agent zapnutý/vypnutý, a stav agenta je vždy jasne viditeľný.

## Pokyny na uplatňovanie týchto princípov

Pri používaní uvedených princípov návrhu postupujte podľa týchto pokynov:

1. **Transparentnosť**: Informujte používateľa o zapojení AI, o tom, ako funguje (vrátane predchádzajúcich akcií), a o tom, ako poskytnúť spätnú väzbu a upraviť systém.
2. **Kontrola**: Umožnite používateľovi prispôsobiť systém, zadať preferencie a personalizovať ho a mať kontrolu nad systémom a jeho atribútmi (vrátane možnosti zabudnúť).
3. **Konzistentnosť**: Usilujte sa o konzistentné multimodálne prostredie naprieč zariadeniami a koncovými bodmi. Vždy, keď je to možné, používajte známe prvky UI/UX (napr. ikonu mikrofónu na hlasovú interakciu) a čo najviac znižujte kognitívnu záťaž zákazníka (napr. usilujte sa o stručné odpovede, vizuálne pomôcky a obsah „Ďalšie informácie“).

## Ako navrhnúť cestovného agenta pomocou týchto princípov a pokynov

Predstavte si, že navrhujete cestovného agenta. Takto môžete uvažovať o použití princípov a pokynov návrhu:

1. **Transparentnosť** – Oznámte používateľovi, že cestovný agent využíva AI. Poskytnite základné pokyny, ako začať (napr. správu „Dobrý deň“ a vzorové pokyny). Jasne to zdokumentujte na stránke produktu. Zobrazte zoznam pokynov, ktoré používateľ zadal v minulosti. Vysvetlite, ako poskytnúť spätnú väzbu (palce nahor a nadol, tlačidlo Odoslať spätnú väzbu atď.). Jasne uveďte, či má agent obmedzenia používania alebo tém.
2. **Kontrola** – Dbajte na to, aby bolo jasné, ako môže používateľ upraviť agenta po jeho vytvorení, napríklad prostredníctvom systémového pokynu. Umožnite používateľovi vybrať si, ako podrobný má agent byť, aký štýl písania má používať a aké obmedzenia sa vzťahujú na témy, o ktorých agent nemá hovoriť. Umožnite používateľovi zobraziť a odstrániť všetky súvisiace súbory alebo údaje, pokyny a predchádzajúce konverzácie.
3. **Konzistentnosť** – Dbajte na to, aby boli ikony Zdieľať pokyn, pridať súbor alebo fotografiu a označiť niekoho alebo niečo štandardné a rozpoznateľné. Na označenie nahrávania/zdieľania súboru s agentom použite ikonu kancelárskej sponky a na označenie nahrávania obrázka ikonu obrázka.

## Ukážkové kódy

Použite rovnaké prihlásenie cez CLI, projekt Foundry a nasadenie modelu ako v lekciách 01 a 02. Ak dôjde k chybe poverení, skontrolujte [nájomníka, predplatné a rolu v projekte](../00-course-setup/README.md#verify-your-setup) pred zmenou účtov.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Máte ďalšie otázky o vzoroch návrhu agentických systémov AI?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde sa môžete stretnúť s ďalšími študentmi, zúčastniť sa konzultačných hodín a získať odpovede na otázky o agentoch AI.

## Ďalšie zdroje

- <a href="https://openai.com" target="_blank">Postupy na správu agentických systémov AI | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projekt HAX Toolkit – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Súbor nástrojov pre zodpovednú AI</a>

## Predchádzajúca lekcia

[Skúmanie agentických frameworkov](../02-explore-agentic-frameworks/README.md)

## Nasledujúca lekcia

[Vzor návrhu používania nástrojov](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->