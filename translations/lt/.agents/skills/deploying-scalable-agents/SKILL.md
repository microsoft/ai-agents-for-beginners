---
name: deploying-scalable-agents
license: MIT
---
# Keičiamo mastelio agentų diegimas naudojant Microsoft Foundry

> Papildomas įgūdis, skirtas [16 pamokai – Keičiamo mastelio agentų diegimas](../../../16-deploying-scalable-agents/README.md).
> Naudokite jį padėdami besimokančiajam perkelti agentą nuo prototipo prie keičiamo mastelio ir stebimo
> produkcinio diegimo. Kiekvieną rekomendaciją pagrįskite pamokos turiniu ir
> vykdomu bloknotu; neišgalvokite Foundry API.

## Suaktyvinimo sąlygos

Suaktyvinkite šį įgūdį, kai besimokantysis nori:
- Diegti agentą į Microsoft Foundry kaip **talpinamą agentą** ir užtikrinti, kad jis būtų versijuojamas bei/stebimas.
- Pasirinkti iš **kliento aplinkoje talpinamo agento, talpinamo agento ir agentų darbo eigos** diegimo modelių.
- Pridėti **modelių parinkimą**, **atsakymų spartinančiąją atmintinę**, arba **ribotą lygiagretumą** delsai ir sąnaudoms valdyti.
- Pridėti **vertinimo patikrą** kad nebūtų galima išleisti prastos agento versijos.
- Pridėti **žmogaus patvirtinimo cikle** etapą didelės rizikos veiksmams.
- Instrumentuoti agentą naudojant **OpenTelemetry** sekimą, kad gamybinėje aplinkoje būtų galima stebėti veikimą.
- **Atlikti** diegto agento dūminį testą kaip greitą patikrą po diegimo.

## Pagrindinis veikimo modelis

Gamybinį agentą daugiausia sudaro operacinis karkasas, *supantis* modelį, (~80%),
o ne pats modelis. Susiekite kiekvieną rekomendaciją su vienu iš šių aspektų:

| Aspektas | Nuo prototipo iki gamybinės aplinkos |
|---------|------------------------|
| Talpinimas | bloknotas → versijuojama talpinama paslauga |
| Tapatybė | jūsų `az login` → valdoma tapatybė + ribotos apimties RBAC |
| Būsena | atmintyje → išorinė gijų/atmintinė |
| Gedimai | pėdsako informacija → pakartotiniai bandymai, atsarginės parinktys, įspėjimai |
| Sąnaudos | „keli centai“ → sekamos, valdomos parinkimu, spartinančiąja atmintine ir biudžetu |
| Kokybė | įvertinimas akimis → automatizuota vertinimo patikra |
| Pasitikėjimas | jūs patvirtinate → politika + žmogaus patvirtinimas cikle |

## Diegimo modeliai (pasirinkite vieną arba derinkite)

1. **Kliento aplinkoje talpinamas agentas** — samprotavimo ciklas vykdomas jūsų procese. Daugiausia kontrolės; mastelio keitimu rūpinatės jūs,/taip pat ir būsena.
2. **Talpinamas agentas (Foundry Agent Service)** — Foundry talpina ciklą, saugo gijas, taiko RBAC ir/turinio saugą, o agentą rodo portale. Mažiau kontrolės, bet gerokai mažiau operacinės priežiūros.
3. **Agentų darbo eiga** — keli agentai ir/įrankiai sudaryti į šakotą grafą su šakojimosi, patvirtinimo mazgais ir patikimais kontroliniais taškais.

## Gyvavimo ciklas (ciklas, kurio metu agentas išleidžiamas)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Vertinimas neprisijungus yra patikra, o ne paskutinės minutės darbas** — versija neišleidžiama,
jei nepasiekia nustatyto slenksčio. Stebėjimo realiuoju laiku duomenys apie faktinius gedimus grąžinami
į neprisijungus vykdomų testų rinkinį.

## Mastelio keitimo ir sąnaudų valdymo priemonės (pagal prioritetą)

1. **Parinkite tinkamą modelio dydį** — naudokite mažiausią modelį, kuris įveikia vertinimo patikrą.
2. **Parinkite modelį pagal sudėtingumą** — mažą,/greitą modelį paprastoms užklausoms, o didelį modelį tikram samprotavimui (savarankiškai sukurtas klasifikatorius arba Foundry Model Router).
3. **Spartinančioji atmintinė** — pateikite beveik pasikartojančių užklausų atsakymus nekviesdami modelio.
4. **Būsenos neturintis dizainas ir ribotas lygiagretumas** — perkelkite būseną į išorę; kartokite bandymus su didėjančiomis pauzėmis.

## Svarbiausi atkartotini šablonai

Nurodykite besimokančiajam šiuos šablonus bloknote
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Užklausų apdorojimo tvarkytuvė**: spartinančioji atmintinė → parinkimas pagal sudėtingumą → sekimo atkarpa → vykdymas → spartinančioji atmintinė.
- **Vertinimo patikra**: įvertinkite neprisijungus vykdomų testų rinkinį; grąžinkite `pass_rate >= threshold` ir diekite tik tuo atveju, jei reikšmė yra true.
- **Žmogaus patvirtinimas**: `@tool(approval_mode="always_require")` tokiems veiksmams kaip didelės pinigų grąžinimo sumos.
- **Sekimas**: apgaubkite kiekvieną užklausą `tracer.start_as_current_span(...)` ir nustatykite tokius atributus kaip `routed.model`, `customer.id`.

## Diegto agento dūminis testavimas

Įdiegę patikrinkite, ar galinis punktas iš tikrųjų atsako (sėkmingai užbaigtas diegimas vis tiek gali būti
neveiklus). Naudokite [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
veiksmą per [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
su katalogu, esančiu [`tests/`](../../../tests/README.md). Vykdyklė siunčia POST kiekvieną
užklausą į `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
ir patikrina atsakymo tekstą. Naudokite **Foundry Agent Consumer** agentui arba
projektui, jei naudojate kelis agentus. Paprašykite prieigos rakto, skirto Foundry auditorijai.

Taikykite patikras sluoksniais: **dūminis testas** (pasiekiamas/atsako, kiekvienas diegimas) → **neprisijungus vykdomas
vertinimas** (pakankamai geras išleisti prieš perkėlimą į kitą etapą) → **vertinimas realiuoju laiku** (kaip
jis veikia realiomis sąlygomis, nuolat).

## Įmonės kontrolės priemonės

- **RBAC**: kiekvienam talpinamam agentui suteikite valdomą tapatybę su mažiausiomis būtinomis teisėmis.
- **MCP gamybinėje aplinkoje**: kiekvieną MCP serverį laikykite nepatikima riba — užfiksuokite versiją, apribokite tapatybės teises, tikrinkite išvestis, ribokite užklausų dažnį ir niekada neatskleiskite paslapčių.

## Asistento apsaugos priemonės

- Pirmenybę teikite kanoniniam `FoundryChatClient(...)` + `provider.as_agent(...)` šablonui, naudojamam visame kurse.
- Nežadėkite nepatikrintų veikimo rezultatų tiesioginėje Azure aplinkoje; rekomenduokite dūminio testavimo darbo eigą diegimui patvirtinti.
- Vertinimo ir sąnaudų rekomendacijas susiekite: vertinimas nustato žemiausią priimtiną kokybės lygį, o parinkimas/ir spartinančioji atmintinė padeda išlaikyti sąnaudas arti to lygio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->