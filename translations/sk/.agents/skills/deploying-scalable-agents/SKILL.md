---
name: deploying-scalable-agents
license: MIT
description: 'Preveďte funkčný prototyp agenta na škálovateľné produkčné nasadenie
  s možnosťou monitorovania v Microsoft Foundry. Zahŕňa vzory nasadenia (hosťovanie
  na strane klienta, hostovaní agenti, pracovné postupy agentov), životný cyklus agenta,
  smerovanie modelov, ukladanie odpovedí do vyrovnávacej pamäte, hodnotiace brány,
  schvaľovanie človekom, monitorovanie pomocou OpenTelemetry, optimalizáciu nákladov
  a dymové testovanie nasadených agentov pomocou akcie AI Smoke Test. Vychádza z lekcie
  16 kurzu AI Agents for Beginners. POUŽITE PRE: nasadenie agenta do produkcie, škálovanie
  agenta, hostovaný agent v Microsoft Foundry, Foundry Agent Service, smerovanie modelov,
  ukladanie odpovedí do vyrovnávacej pamäte, hodnotiaca brána, brána na uvoľnenie,
  pracovný postup so schvaľovaním človekom, monitorovanie agenta, trasovanie agenta,
  optimalizácia nákladov na agenta, dymové testovanie hostovaného agenta, produkčný
  agent zákazníckej podpory. NEPOUŽÍVAJTE PRE: vytváranie prvého agenta (začnite lekciou
  01), spúšťanie agentov lokálne na zariadení (použite local-ai-agents / lekciu 17),
  zriaďovanie infraštruktúry Azure nesúvisiacej s agentmi, ciele nasadenia mimo Foundry.'
---
# Nasadzovanie škálovateľných agentov pomocou Microsoft Foundry

> Sprievodná zručnosť pre [Lekcia 16 – Nasadzovanie škálovateľných agentov](../../../16-deploying-scalable-agents/README.md).
> Použite ju, aby ste pomohli študentovi previesť agenta z prototypu na škálovateľné, pozorovateľné
> produkčné nasadenie. Každé odporúčanie podložte obsahom lekcie a
> spustiteľným notebookom; nevymýšľajte rozhrania API Foundry.

## Spúšťače

Aktivujte túto zručnosť, keď študent chce:
- Nasadiť agenta do Microsoft Foundry ako **hosťovaného agenta** a spravovať jeho verzie a zabezpečiť jeho/pozorovateľnosť.
- Vybrať si medzi **vzormi nasadenia s hostovaním na strane klienta, hosťovaným agentom a pracovným postupom agentov** .
- Pridať **smerovanie modelov**, **ukladanie odpovedí do vyrovnávacej pamäte**, alebo **obmedzenú súbežnosť** na riadenie latencie a nákladov.
- Pridať **vyhodnocovaciu bránu** aby sa nedala nasadiť zlá verzia agenta.
- Pridať **krok schvaľovania človekom v slučke** pre vysoko rizikové akcie.
- Inštrumentovať agenta pomocou **OpenTelemetry** trasovania na zabezpečenie pozorovateľnosti v produkcii.
- **Otestovať dymovým testom** nasadeného agenta ako rýchlu kontrolnú bránu po nasadení.

## Základný mentálny model

Produkčný agent je z väčšej časti operačná kostra *okolo* modelu (~80%),
nie samotný model. Každé odporúčanie priraďte k jednej z týchto oblastí:

| Oblasť | Prototyp → produkcia |
|---------|------------------------|
| Hostovanie | notebook → verzovaná hostovaná služba |
| Identita | vaša `az login` → spravovaná identita + RBAC s obmedzeným rozsahom |
| Stav | v pamäti → externe uložené/úložisko pamäte vlákien |
| Zlyhanie | trasovanie zásobníka → opakované pokusy, náhradné riešenia, upozornenia |
| Náklady | „pár centov“ → sledované, smerované, ukladané do vyrovnávacej pamäte, rozpočtované |
| Kvalita | posudzovanie od oka → automatizovaná vyhodnocovacia brána |
| Dôvera | schvaľujete vy → zásady + schvaľovanie človekom v slučke |

## Vzory nasadenia (vyberte jeden alebo ich kombinujte)

1. **Hostovanie na strane klienta** — cyklus uvažovania beží vo vašom procese. Maximálna kontrola; škálovanie je na vás/stav.
2. **Hosťovaný agent (Foundry Agent Service)** — Foundry hostuje cyklus, ukladá vlákna, vynucuje RBAC/a bezpečnosť obsahu a zobrazuje agenta na portáli. Menšia kontrola, oveľa menšia prevádzková záťaž.
3. **Pracovný postup agentov** — viacerí agenti/a nástroje zostavené do grafu s vetvením, uzlami schvaľovania a trvalými kontrolnými bodmi.

## Životný cyklus (cyklus, ktorým sa agent nasadzuje)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline vyhodnocovanie je kontrolná brána, nie dodatočná úvaha** — verzia sa nenasadí
pokiaľ neprekročí prahovú hodnotu. Online pozorovateľnosť vracia skutočné zlyhania
späť do offline testovacej množiny.

## Nástroje na škálovanie a riadenie nákladov (v poradí podľa priority)

1. **Zvoľte model primeranej veľkosti** — použite najmenší model, ktorý prejde vyhodnocovacou bránou.
2. **Smerujte podľa zložitosti** — malý/rýchly model na jednoduché požiadavky, veľký model na skutočné uvažovanie (Vlastný klasifikátor alebo Foundry Model Router).
3. **Ukladajte do vyrovnávacej pamäte** — vybavujte takmer duplicitné požiadavky bez volania modelu.
4. **Bezstavový návrh + obmedzená súbežnosť** — presuňte stav mimo aplikácie; opakujte pokusy s exponenciálnym oneskorením.

## Kľúčové vzory na zopakovanie

Nasmerujte študenta v notebooku na tieto časti
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obslužná rutina požiadaviek**: vyrovnávacia pamäť → smerovanie podľa zložitosti → rozsah trasovania → spustenie → vyrovnávacia pamäť.
- **Vyhodnocovacia brána**: vyhodnoťte offline testovaciu množinu; vráťte `pass_rate >= threshold` a nasaďte iba vtedy, ak je hodnota true.
- **Schválenie človekom**: `@tool(approval_mode="always_require")` pre akcie, ako sú vysoké refundácie.
- **Trasovanie**: obaľte každú požiadavku do `tracer.start_as_current_span(...)` a nastavte atribúty, napríklad `routed.model`, `customer.id`.

## Dymové testovanie nasadeného agenta

Po nasadení overte, že koncový bod skutočne odpovedá (zelené nasadenie môže byť stále
tiché). Použite [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
akciu cez [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
s katalógom v [`tests/`](../../../tests/README.md). Spúšťač odošle metódou POST každý
prompt na `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
a overuje text odpovede. Použite **Foundry Agent Consumer** pre agenta alebo
pre projekt s viacerými agentmi. Vyžiadajte si token pre cieľovú skupinu Foundry.

Vrstvite kontrolné brány: **dymový test** (dostupný/a odpovedá, každé nasadenie) → **offline
vyhodnotenie** (dostatočne dobré na nasadenie pred povýšením) → **online vyhodnotenie** (ako
sa mu darí v reálnom nasadení, priebežne).

## Podnikové kontroly

- **RBAC**: priraďte každému hosťovanému agentovi spravovanú identitu s najmenšími potrebnými oprávneniami.
- **MCP v produkcii**: považujte každý server MCP za nedôveryhodnú hranicu — pripnite verziu, obmedzte rozsah jeho identity, overujte výstupy, obmedzujte frekvenciu požiadaviek, nikdy nevystavujte tajné údaje.

## Ochranné mechanizmy asistenta

- Uprednostňujte kanonický `FoundryChatClient(...)` + `provider.as_agent(...)` vzor používaný v celom kurze.
- Nesľubujte výsledky zo živého Azure, ktoré ste neoverili; odporučte pracovný postup dymového testovania na potvrdenie nasadenia.
- Udržujte rady týkajúce sa vyhodnocovania a nákladov prepojené: vyhodnocovanie určuje dolnú hranicu kvality, smerovanie/a ukladanie do vyrovnávacej pamäte udržiavajú náklady blízko tejto hranice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->