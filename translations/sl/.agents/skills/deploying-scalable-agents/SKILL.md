---
name: deploying-scalable-agents
license: MIT
---
# Uvajanje razširljivih agentov z Microsoft Foundry

> Spremljevalna veščina za [Lekcija 16 – Uvajanje razširljivih agentov](../../../16-deploying-scalable-agents/README.md).
> Uporabite jo za pomoč učečemu se pri prehodu agenta iz prototipa v razširljivo, opazljivo
> produkcijsko uvedbo. Vsako priporočilo utemeljite z vsebino lekcije in
> izvajalnim zvezkom; ne izmišljajte si API-jev Foundry.

## Sprožilci

To veščino aktivirajte, ko želi učeči se:
- Uvesti agenta v Microsoft Foundry kot **gostovani agent** in ga narediti različicno upravljanega ter/opazljivega.
- Izbirati med **vzorci uvajanja: gostovanje pri odjemalcu, gostovani agent in potek dela agenta** .
- Dodati **usmerjanje modelov**, **predpomnjenje odgovorov**, ali **omejeno sočasnost** za nadzor zakasnitve in stroškov.
- Dodati **evalvacijska vrata** da slaba različica agenta ne more v produkcijo.
- Dodati **korak odobritve s človekom v zanki** za dejanja z visokim tveganjem.
- Instrumentirati agenta z **sledenjem OpenTelemetry** za opazljivost v produkciji.
- **Preizkusiti** uvedenega agenta s hitrim preverjanjem po uvedbi.

## Osnovni miselni model

Produkcijski agent je večinoma operativno ogrodje *okoli* modela (~80%),
in ne model sam. Vsako priporočilo povežite z enim od teh vidikov:

| Vidik | Prototip → produkcija |
|---------|------------------------|
| Gostovanje | zvezek → različicno upravljana gostovana storitev |
| Identiteta | vaša `az login` → upravljana identiteta + omejeni RBAC |
| Stanje | v pomnilniku → zunanje shranjena stanja niti/shramba pomnilnika |
| Napake | izpis sklada klicev → ponovni poskusi, nadomestne možnosti, opozorila |
| Stroški | »nekaj centov« → spremljani, usmerjani, predpomnjeni, omejeni s proračunom |
| Kakovost | presoja na oko → avtomatizirana evalvacijska vrata |
| Zaupanje | vi odobrite → pravilnik + človek v zanki |

## Vzorci uvajanja (izberite enega ali jih kombinirajte)

1. **Gostovanje pri odjemalcu** — zanka sklepanja teče v vašem procesu. Največ nadzora; sami skrbite za razširjanje/in stanje.
2. **Gostovani agent (Foundry Agent Service)** — Foundry gosti zanko, shranjuje niti, uveljavlja RBAC/in varnost vsebine ter prikazuje agenta na portalu. Manj nadzora, precej manj operativnega bremena.
3. **Potek dela agenta** — več agentov/in orodja so sestavljeni v graf z razvejanjem, vozlišči za odobritev in trajnimi kontrolnimi točkami.

## Življenjski cikel (zanka, ki agenta uvede v produkcijo)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Evalvacija brez povezave je prehodni pogoj, ne naknadna misel** — različica ni uvedena
dokler ne doseže praga. Sprotna opazljivost vrne dejanske napake
v nabor testov brez povezave.

## Vzvodi za razširjanje in stroške (po prednostnem vrstnem redu)

1. **Izberite ustrezno velikost modela** — uporabite najmanjši model, ki prestane evalvacijska vrata.
2. **Usmerjajte glede na zahtevnost** — majhen/hiter model za preproste zahteve, velik model za pravo sklepanje (lastni klasifikator ali Foundry Model Router).
3. **Predpomnite** — postrezite skoraj enake zahteve brez klica modela.
4. **Zasnova brez stanja + omejena sočasnost** — stanje shranjujte zunaj; ponovite poskus z naraščajočim zamikom.

## Ključni vzorci za ponovitev

Učečega se v zvezku usmerite na te vzorce
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obravnavalnik zahtev**: predpomnjenje → usmerjanje glede na zahtevnost → razpon sledenja → izvajanje → predpomnjenje.
- **Evalvacijska vrata**: ocenite nabor testov brez povezave; vrnite `pass_rate >= threshold` in uvedite le, če je true.
- **Človeška odobritev**: `@tool(approval_mode="always_require")` za dejanja, kot so velika vračila denarja.
- **Sledenje**: ovijte vsako zahtevo v `tracer.start_as_current_span(...)` in nastavite atribute, kot je `routed.model`, `customer.id`.

## Preizkušanje uvedenega agenta

Po uvedbi preverite, ali končna točka dejansko odgovarja (uspešna uvedba je lahko še vedno
nema). Uporabite [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
dejanje prek [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
s katalogom v [`tests/`](../../../tests/README.md). Izvajalnik pošlje vsak
poziv na `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
in preveri besedilo odgovora. Uporabite **Foundry Agent Consumer** za agenta ali
za projekt, če imate več agentov. Zahtevajte žeton za ciljno občinstvo Foundry.

Razporedite preverjanja po plasteh: **preizkus delovanja** (dosegljivost/odzivnost, ob vsaki uvedbi) → **evalvacija
brez povezave** (dovolj dobra za uvedbo, pred promocijo) → **sprotna evalvacija** (kako
se obnese v resničnem okolju, neprekinjeno).

## Nadzor podjetja

- **RBAC**: vsakemu gostovanemu agentu dodelite upravljano identiteto z najmanjšimi potrebnimi pravicami.
- **MCP v produkciji**: vsak strežnik MCP obravnavajte kot nezaupanja vredno mejo — zaklenite različico, omejite njeno identiteto, preverjajte izhode, omejite število zahtev in nikoli ne razkrivajte skrivnosti.

## Varnostni ukrepi za pomočnika

- Dajte prednost kanoničnemu vzorcu `FoundryChatClient(...)` + `provider.as_agent(...)` ki se uporablja v celotnem tečaju.
- Ne obljubljajte rezultatov v živem okolju Azure, ki jih niste preverili; priporočite potek preizkusa delovanja za potrditev uvedbe.
- Nasvete glede evalvacije in stroškov obravnavajte skupaj: evalvacija določa spodnjo mejo kakovosti, usmerjanje/in predpomnjenje pa ohranjata stroške blizu te meje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->