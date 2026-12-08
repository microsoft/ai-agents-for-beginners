---
name: deploying-scalable-agents
license: MIT
---
# Uvajanje razširljivih agentov z Microsoft Foundry

> Spremljevalna veščina za [Lekcija 16 – Uvajanje razširljivih agentov](../../../16-deploying-scalable-agents/README.md).
> Uporabite jo za pomoč udeležencu pri prehodu agenta od prototipa do razširljive in opazljive
> produkcijske uvedbe. Vsako priporočilo utemeljite z vsebino lekcije in
> izvedljivim zvezkom; ne izmišljajte si API-jev Foundry.

## Sprožilci

To veščino aktivirajte, ko želi udeleženec:
- Uvesti agenta v Microsoft Foundry kot **gostujočega agenta** in mu dodeliti različico ter ga narediti/opazljivega.
- Izbirati med **vzorci uvajanja z gostovanjem pri odjemalcu, gostujočim agentom in potekom dela agenta** .
- Dodati **usmerjanje modelov**, **predpomnjenje odgovorov**, ali **omejeno sočasnost** za nadzor zakasnitve in stroškov.
- Dodati **ocenjevalno zaporo** za preprečitev uvedbe slabe različice agenta.
- Dodati **korak odobritve s človekom v zanki** za dejanja z visokim tveganjem.
- Instrumentirati agenta z **sledenjem OpenTelemetry** za opazljivost v produkciji.
- **Preizkusiti delovanje** uvedenega agenta s hitrim preverjanjem po uvedbi.

## Osrednji miselni model

Produkcijski agent je večinoma operativno ogrodje *okoli* modela (~80%),
in ne model sam. Vsako priporočilo povežite z enim od teh vidikov:

| Vidik | Prototip → produkcija |
|---------|------------------------|
| Gostovanje | zvezek → storitev z različicami in gostovanjem |
| Identiteta | vaša `az login` → upravljana identiteta + RBAC z omejenim obsegom |
| Stanje | v pomnilniku → eksternalizirana nit/shramba pomnilnika |
| Napaka | sled sklada → ponovni poskusi, nadomestne možnosti, opozorila |
| Stroški | »nekaj centov« → spremljani, usmerjani, predpomnjeni, omejeni s proračunom |
| Kakovost | subjektivna presoja → avtomatizirana ocenjevalna zapora |
| Zaupanje | vi odobrite → pravilnik + človek v zanki |

## Vzorci uvajanja (izberite enega ali jih kombinirajte)

1. **Gostovanje pri odjemalcu** — zanka sklepanja se izvaja v vašem procesu. Največ nadzora; sami skrbite za skaliranje/in stanje.
2. **Gostujoči agent (Foundry Agent Service)** — Foundry gosti zanko, shranjuje niti, uveljavlja RBAC,/varnost vsebine in prikaže agenta na portalu. Manj nadzora, precej manj operativnega bremena.
3. **Potek dela agenta** — več agentov/in orodij, sestavljenih v graf z razvejanjem, vozlišči za odobritve in trajnimi kontrolnimi točkami.

## Življenjski cikel (zanka, ki spravi agenta v produkcijo)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Evalvacija brez povezave je zapora, ne naknadna misel** — različica ni uvedena,
če ne doseže praga. Opazljivost v spletu posreduje dejanske napake nazaj
v testni nabor brez povezave.

## Vzvodi za skaliranje in stroške (po prednostnem vrstnem redu)

1. **Izberite ustrezno velik model** — uporabite najmanjši model, ki opravi ocenjevalno zaporo.
2. **Usmerjajte glede na zapletenost** — majhen/hiter model za preproste zahteve, velik model za dejansko sklepanje (lastni klasifikator ali Foundry Model Router).
3. **Predpomnite** — podobne zahteve obravnavajte brez klica modela.
4. **Zasnova brez stanja + omejena sočasnost** — stanje shranite zunaj; poskusite znova z naraščajočimi zamiki.

## Ključni vzorci za ponovitev

Udeleženca usmerite na te vzorce v zvezku
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obdelovalnik zahtev**: predpomnjenje → usmerjanje glede na zapletenost → razpon sledenja → izvajanje → predpomnjenje.
- **Ocenjevalna zapora**: ocenite testni nabor brez povezave; vrnite `pass_rate >= threshold` in uvedite samo, če je vrednost true.
- **Odobritev človeka**: `@tool(approval_mode="always_require")` za dejanja, kot so velika vračila.
- **Sledenje**: ovijte vsako zahtevo v `tracer.start_as_current_span(...)` in nastavite atribute, kot je `routed.model`, `customer.id`.

## Preizkušanje delovanja uvedenega agenta

Po uvedbi preverite, ali se končna točka dejansko odziva (zelena uvedba je lahko še vedno
tiha). Uporabite [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
dejanje prek [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
s katalogom v [`tests/`](../../../tests/README.md). Izvajalnik pošlje zahtevo POST za vsak
poziv v `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
in preveri besedilo odgovora. Uporabite **Foundry Agent Consumer** za agenta ali
za projekt, če je agentov več. Zahtevajte žeton za ciljno skupino Foundry.

Zapore uporabite po plasteh: **preizkus delovanja** (dosegljiv,/odziven; pri vsaki uvedbi) → **evalvacija
brez povezave** (dovolj dober za uvedbo pred napredovanjem) → **evalvacija v spletu** (kako
se obnese v praksi, neprekinjeno).

## Kontrole za podjetja

- **RBAC**: vsakemu gostujočemu agentu dodelite upravljano identiteto z najmanjšimi potrebnimi dovoljenji.
- **MCP v produkciji**: vsak strežnik MCP obravnavajte kot nezaupanja vredno mejo — zaklenite različico, omejite obseg njegove identitete, preverjajte izhode, omejite hitrost zahtev, nikoli ne razkrivajte skrivnosti.

## Varovalke za pomočnika

- Dajte prednost kanoničnemu `FoundryChatClient(...)` + `provider.as_agent(...)` vzorcu, ki se uporablja v celotnem tečaju.
- Ne obljubljajte rezultatov v živo v Azure, ki jih niste preverili; priporočite potek preizkusa delovanja za potrditev uvedbe.
- Nasvete o evalvaciji in stroških obravnavajte skupaj: evalvacija določa spodnjo mejo kakovosti, usmerjanje/in predpomnjenje pa ohranjata stroške blizu te meje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->