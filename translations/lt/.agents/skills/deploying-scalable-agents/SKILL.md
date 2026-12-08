---
name: deploying-scalable-agents
license: MIT
---
# Keičiamo masto agentų diegimas naudojant Microsoft Foundry

> Papildomas įgūdis, skirtas [16 pamokai – keičiamo masto agentų diegimas](../../../16-deploying-scalable-agents/README.md).
> Naudokite jį, kad padėtumėte besimokančiajam perkelti agentą iš prototipo į keičiamo masto ir stebimą
> gamybinę aplinką. Kiekvieną rekomendaciją pagrįskite pamokos turiniu ir
> vykdomu bloknotu; neišgalvokite Foundry API.

## Aktyvinimo sąlygos

Aktyvinkite šį įgūdį, kai besimokantysis nori:
- Diegti agentą į Microsoft Foundry kaip **priglobtą agentą** ir užtikrinti jo versijavimą bei stebimumą.
- Pasirinkti iš **kliento priglobto, priglobto agento ir agento darbo eigos** diegimo šablonų.
- Pridėti **modelių maršrutizavimą**, **atsakymų spartinimą podėlyje** arba **ribotą lygiagretumą**, kad būtų galima valdyti delsą ir išlaidas.
- Pridėti **vertinimo vartus**, kad nebūtų galima išleisti prastos agento versijos.
- Pridėti **žmogaus patvirtinimo cikle** žingsnį didelės rizikos veiksmams.
- Įrankinti agentą **OpenTelemetry** sekimo funkcija, kad būtų užtikrintas gamybinės aplinkos stebimumas.
- Atlikti įdiegto agento **dūmų testą** kaip greitą patikrą po diegimo.

## Pagrindinis mąstymo modelis

Gamybinis agentas daugiausia yra operacinis karkasas *aplink* modelį (~80 %),
o ne pats modelis. Kiekvieną rekomendaciją susiekite su vienu iš šių aspektų:

| Aspektas | Prototipas → gamybinė aplinka |
|---------|------------------------|
| Priegloba | bloknotas → versijuota priglobta paslauga |
| Tapatybė | jūsų `az login` → valdoma tapatybė + apribotos apimties RBAC |
| Būsena | atmintyje → išorinė gijų / atminties saugykla |
| Triktis | sekimo informacija → pakartotiniai bandymai, atsarginės parinktys, įspėjimai |
| Išlaidos | „keli centai“ → sekamos, maršrutizuojamos, spartinamos podėlyje, biudžetuojamos |
| Kokybė | vertinimas akimis → automatizuoti vertinimo vartai |
| Patikimumas | jūs patvirtinate → strategija + žmogus patvirtinimo cikle |

## Diegimo šablonai (pasirinkite vieną arba derinkite)

1. **Kliento priglobtas** — samprotavimo ciklas vykdomas jūsų procese. Maksimali kontrolė; jūs atsakote už mastelio keitimą ir būseną.
2. **Priglobtas agentas (Foundry Agent Service)** — Foundry priglobia ciklą, saugo gijas, taiko RBAC / turinio saugos taisykles ir rodo agentą portale. Mažiau kontrolės, gerokai mažiau operacinės priežiūros.
3. **Agento darbo eiga** — keli agentai / įrankiai sujungiami į grafą su šakojimusi, patvirtinimo mazgais ir patikimais kontroliniais taškais.

## Gyvavimo ciklas (ciklas, kuriuo agentas išleidžiamas)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Vertinimas neprisijungus yra vartai, o ne paskutinės minutės mintis** — versija neišleidžiama,
jei nepasiekia nustatyto slenksčio. Stebėjimas prisijungus perduoda realias klaidas
atgal į testų rinkinį neprisijungus.

## Mastelio keitimo ir išlaidų valdymo priemonės (prioriteto tvarka)

1. **Parinkite tinkamo dydžio modelį** — naudokite mažiausią modelį, kuris įveikia vertinimo vartus.
2. **Maršrutizuokite pagal sudėtingumą** — paprastoms užklausoms naudokite mažą / greitą modelį, o tikram samprotavimui – didelį modelį (savo klasifikatorių arba Foundry Model Router).
3. **Naudokite podėlį** — apdorokite beveik identiškas užklausas nekviesdami modelio.
4. **Būsenos neturinti konstrukcija + ribotas lygiagretumas** — perkelkite būseną į išorinę saugyklą; pakartotinai bandykite su didėjančiomis delsomis.

## Pagrindiniai šablonai, kuriuos verta atkartoti

Nukreipkite besimokantįjį į šiuos šablonus bloknote
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Užklausų apdorojimo programa**: podėlis → maršrutizavimas pagal sudėtingumą → sekimo intervalas → vykdymas → podėlis.
- **Vertinimo vartai**: įvertinkite testų rinkinį neprisijungus; grąžinkite `pass_rate >= threshold` ir diekite tik tada, jei reikšmė yra true.
- **Žmogaus patvirtinimas**: `@tool(approval_mode="always_require")` tokiems veiksmams kaip dideli pinigų grąžinimai.
- **Sekimas**: apgaubkite kiekvieną užklausą `tracer.start_as_current_span(...)` ir nustatykite tokius atributus kaip `routed.model`, `customer.id`.

## Įdiegto agento dūmų testavimas

Įdiegę patikrinkite, ar galinis punktas iš tiesų atsako (žalia diegimo būsena dar nereiškia, kad
atsakoma). Naudokite veiksmą [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
per [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
su katalogu iš [`tests/`](../../../tests/README.md). Vykdyklė siunčia kiekvieną
raginimą POST metodu į `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
ir tikrina atsakymo tekstą. Naudokite **Foundry Agent Consumer** agentui arba
projektui, jei turite kelis agentus. Paprašykite žetono, skirto Foundry auditorijai.

Taikykite patikras sluoksniais: **dūmų testas** (pasiekiamas / atsako, po kiekvieno diegimo) → **vertinimas
neprisijungus** (pakankamai geras išleidimui, prieš paaukštinimą) → **vertinimas prisijungus** (kaip
jis veikia realiomis sąlygomis, nuolat).

## Įmonės lygmens kontrolės priemonės

- **RBAC**: kiekvienam priglobtam agentui suteikite valdomą tapatybę su mažiausiomis būtinomis teisėmis.
- **MCP gamybinėje aplinkoje**: kiekvieną MCP serverį laikykite nepatikima riba — užfiksuokite versiją, apribokite tapatybės teises, tikrinkite išvestis, ribokite užklausų dažnį, niekada neatskleiskite slaptų duomenų.

## Asistento apsaugos priemonės

- Pirmenybę teikite kanoniniam `FoundryChatClient(...)` + `provider.as_agent(...)` šablonui, naudojamam visame kurse.
- Nežadėkite nepatikrintų tiesioginių Azure rezultatų; rekomenduokite dūmų testavimo darbo eigą, kad būtų patvirtintas diegimas.
- Vertinimo ir išlaidų rekomendacijas pateikite kartu: vertinimas nustato minimalų kokybės lygį, o maršrutizavimas / spartinimas podėlyje padeda išlaikyti išlaidas artimas tam lygiui.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->