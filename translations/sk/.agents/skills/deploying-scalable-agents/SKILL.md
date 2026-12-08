---
name: deploying-scalable-agents
license: MIT
description: 'Preveďte funkčný prototyp agenta na škálovateľné a monitorovateľné produkčné
  nasadenie v Microsoft Foundry. Zahŕňa vzory nasadzovania (hostované klientom, hostované
  agenty, pracovné postupy agentov), životný cyklus agenta, smerovanie modelov, ukladanie
  odpovedí do vyrovnávacej pamäte, hodnotiace brány, schvaľovanie s účasťou človeka,
  monitorovateľnosť pomocou OpenTelemetry, optimalizáciu nákladov a dymové testovanie
  nasadených agentov pomocou akcie AI Smoke Test. Vychádza z lekcie 16 kurzu AI Agents
  for Beginners. POUŽITE PRE: nasadenie agenta do produkcie, škálovanie agenta, hostovaný
  agent Microsoft Foundry, Foundry Agent Service, smerovanie modelov, ukladanie odpovedí
  do vyrovnávacej pamäte, hodnotiaca brána, brána na vydanie, pracovný postup schvaľovania
  človekom, monitorovateľnosť agenta, trasovanie agenta, optimalizáciu nákladov agenta,
  dymový test hostovaného agenta, produkčný agent zákazníckej podpory. NEPOUŽÍVAJTE
  PRE: vytvorenie prvého agenta (začnite lekciou 01), lokálne spúšťanie agentov v
  zariadení (použite local-ai-agents / lekciu 17), zriaďovanie infraštruktúry Azure
  nesúvisiacej s agentmi, ciele nasadenia mimo Foundry.'
---
# Nasadzovanie škálovateľných agentov pomocou Microsoft Foundry

> Doplnková zručnosť k [Lekcia 16 – Nasadzovanie škálovateľných agentov](../../../16-deploying-scalable-agents/README.md).
> Pomôžte študentovi presunúť agenta od prototypu k škálovateľnému a monitorovateľnému
> produkčnému nasadeniu. Každé odporúčanie podložte obsahom lekcie a
> spustiteľným notebookom; nevymýšľajte rozhrania API Foundry.

## Spúšťače

Aktivujte túto zručnosť, keď študent chce:
- Nasadiť agenta do Microsoft Foundry ako **hosťovaného agenta** a zabezpečiť jeho verzovanie a monitorovateľnosť.
- Vybrať si medzi vzormi nasadenia **na strane klienta, ako hosťovaný agent a ako pracovný postup agenta**.
- Pridať **smerovanie modelov**, **ukladanie odpovedí do vyrovnávacej pamäte** alebo **obmedzenú súbežnosť** na riadenie latencie a nákladov.
- Pridať **evaluačnú bránu**, aby sa chybná verzia agenta nemohla nasadiť.
- Pridať krok **schvaľovania človekom v procese** pre vysoko rizikové akcie.
- Vybaviť agenta trasovaním **OpenTelemetry** na účely monitorovateľnosti v produkcii.
- Vykonať **rýchly test** nasadeného agenta ako rýchlu kontrolu po nasadení.

## Základný mentálny model

Produkčný agent tvorí prevažne prevádzková kostra *okolo* modelu (približne 80 %),
nie samotný model. Každé odporúčanie priraďte k jednej z týchto oblastí:

| Oblasť | Prototyp → Produkcia |
|---------|------------------------|
| Hosting | notebook → verzovaná hostovaná služba |
| Identita | vaše `az login` → spravovaná identita + RBAC s obmedzeným rozsahom |
| Stav | v pamäti → externé úložisko vlákien/pamäte |
| Zlyhania | traceback → opakovania pokusov, záložné riešenia, upozornenia |
| Náklady | „pár centov“ → sledované, smerované, ukladané do vyrovnávacej pamäte, rozpočtované |
| Kvalita | vizuálna kontrola → automatizovaná evaluačná brána |
| Dôvera | schvaľujete vy → zásady + človek v procese |

## Vzory nasadenia (vyberte jeden alebo ich skombinujte)

1. **Na strane klienta** — cyklus uvažovania beží vo vašom procese. Maximálna kontrola; škálovanie/stav spravujete vy.
2. **Hosťovaný agent (Foundry Agent Service)** — Foundry hostuje cyklus, ukladá vlákna, vynucuje RBAC/bezpečnosť obsahu a zobrazuje agenta na portáli. Menšia kontrola, omnoho menšia prevádzková záťaž.
3. **Pracovný postup agenta** — viacero agentov/nástrojov skombinovaných do grafu s vetvením, uzlami schvaľovania a trvalými kontrolnými bodmi.

## Životný cyklus (cyklus nasadenia agenta)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline evaluácia je brána, nie dodatočná záležitosť** — verzia sa nenasadí,
kým nesplní stanovený prah. Online monitorovateľnosť vracia skutočné zlyhania
späť do offline testovacej množiny.

## Možnosti škálovania a znižovania nákladov (v poradí podľa priority)

1. **Zvoľte vhodnú veľkosť modelu** — použite najmenší model, ktorý prejde evaluačnou bránou.
2. **Smerujte podľa zložitosti** — malý/rýchly model pre jednoduché požiadavky, veľký model na skutočné uvažovanie (vlastný klasifikátor alebo Foundry Model Router).
3. **Ukladajte do vyrovnávacej pamäte** — obsluhujte takmer duplicitné požiadavky bez volania modelu.
4. **Bezstavový návrh + obmedzená súbežnosť** — presuňte stav do externého úložiska; opakujte pokus s postupne sa predlžujúcou prestávkou.

## Kľúčové vzory na zopakovanie

Nasmerujte študenta na tieto časti notebooku
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obslužná rutina požiadavky**: vyrovnávacia pamäť → smerovanie podľa zložitosti → rozsah trasovania → spustenie → vyrovnávacia pamäť.
- **Evaluačná brána**: ohodnoťte offline testovaciu množinu; vráťte `pass_rate >= threshold` a nasaďte iba vtedy, ak je výsledok true.
- **Schválenie človekom**: `@tool(approval_mode="always_require")` pre akcie, ako sú vysoké refundácie.
- **Trasovanie**: obaľte každú požiadavku do `tracer.start_as_current_span(...)` a nastavte atribúty, ako sú `routed.model`, `customer.id`.

## Rýchle testovanie nasadeného agenta

Po nasadení overte, či koncový bod skutočne odpovedá (aj úspešné nasadenie môže
zostať bez odozvy). Použite akciu [Dymový test AI](https://github.com/marketplace/actions/ai-smoke-test)
cez [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
s katalógom v [`tests/`](../../../tests/README.md). Spúšťač odošle POST pre každú
výzvu do `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
a skontroluje text odpovede. Pre agenta použite **Foundry Agent Consumer**, prípadne
pre projekt, ak obsahuje viacero agentov. Vyžiadajte si token pre cieľovú skupinu Foundry.

Vrstvite kontroly: **dymový test** (dosiahnuteľný/odpovedá, pri každom nasadení) → **offline
evaluácia** (dostatočná kvalita na nasadenie, pred povýšením) → **online evaluácia** (ako
sa mu darí v reálnom prostredí, priebežne).

## Podnikové kontroly

- **RBAC**: každej hostovanej identite agenta prideľte spravovanú identitu s minimálnymi oprávneniami.
- **MCP v produkcii**: každý server MCP považujte za nedôveryhodnú hranicu — pripnite verziu, obmedzte rozsah jeho identity, overujte výstupy, obmedzte počet požiadaviek, nikdy nesprístupňujte tajné údaje.

## Ochranné pravidlá pre asistenta

- Uprednostňujte kanonický vzor `FoundryChatClient(...)` + `provider.as_agent(...)` používaný v celom kurze.
- Nesľubujte výsledky zo živého Azure, ktoré ste neoverili; odporučte pracovný postup dymového testu na potvrdenie nasadenia.
- Odporúčania týkajúce sa evaluácie a nákladov vždy prepájajte: evaluácia stanovuje minimálnu úroveň kvality, smerovanie/ukladanie do vyrovnávacej pamäte udržiavajú náklady blízko tejto hranice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->