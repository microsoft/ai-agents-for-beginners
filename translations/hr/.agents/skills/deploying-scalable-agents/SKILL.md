---
name: deploying-scalable-agents
license: MIT
---
# Implementacija skalabilnih agenata uz Microsoft Foundry

> Prateća vještina za [Lekcija 16 – Implementacija skalabilnih agenata](../../../16-deploying-scalable-agents/README.md).
> Upotrijebite je kako biste pomogli polazniku premjestiti agenta iz prototipa u skalabilnu,
> produkcijsku implementaciju s mogućnošću praćenja. Svaku preporuku utemeljite na sadržaju lekcije i
> bilježnici koja se može pokrenuti; nemojte izmišljati API-je za Foundry.

## Okidači

Aktivirajte ovu vještinu kada polaznik želi:
- Implementirati agenta u Microsoft Foundry kao **hostirani agent** i učiniti ga verzioniranim/i mogućim za praćenje.
- Odabrati između obrazaca implementacije **na klijentu, hostiranog agenta i tijeka rada agenata** .
- Dodati **usmjeravanje modela**, **predmemoriranje odgovora**, ili **ograničeni broj istodobnih zahtjeva** radi kontrole latencije i troškova.
- Dodati **kontrolni korak evaluacije** kako se ne bi implementirala loša verzija agenta.
- Dodati korak **odobrenja uz sudjelovanje čovjeka** za radnje visokog rizika.
- Instrumentirati agenta pomoću **praćenja OpenTelemetry** radi vidljivosti u produkciji.
- **Brzo testirati** implementiranog agenta kao brzu provjeru nakon implementacije.

## Osnovni mentalni model

Produkcijski agent uglavnom je operativni kostur *oko* modela, (~80%),
a ne sam model. Povežite svaku preporuku s jednim od ovih područja:

| Područje | Prototip → produkcija |
|---------|------------------------|
| Hosting | bilježnica → verzionirana hostirana usluga |
| Identitet | vaš `az login` → upravljani identitet + RBAC ograničen opsegom |
| Stanje | u memoriji → eksternalizirana pohrana/memorije niti |
| Pogreške | praćenje stoga poziva → ponovni pokušaji, zamjenske mogućnosti, upozorenja |
| Trošak | „nekoliko centi” → praćen, usmjeren, predmemoriran, ograničen proračunom |
| Kvaliteta | procjena od oka → automatizirani kontrolni korak evaluacije |
| Povjerenje | vi odobravate → pravila + sudjelovanje čovjeka |

## Obrasci implementacije (odaberite jedan ili ih kombinirajte)

1. **Hostirano na klijentu** — petlja zaključivanja izvršava se u vašem procesu. Najveća kontrola; vi upravljate skaliranjem i/stanjem.
2. **Hostirani agent (Foundry Agent Service)** — Foundry hostira petlju, pohranjuje niti, provodi RBAC i sigurnost sadržaja te prikazuje agenta na portalu. Manje kontrole, ali i znatno manje operativnog posla./i sigurnost sadržaja, prikazuje agenta na portalu. Manje kontrole, ali i znatno manje operativnog posla.
3. **Tijek rada agenata** — više agenata/i alata sastavljenih u graf s grananjem, čvorovima za odobravanje i trajnim kontrolnim točkama.

## Životni ciklus (petlja kojom se agent pušta u rad)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Izvanmrežna evaluacija kontrolni je korak, a ne nešto što se naknadno dodaje** — verzija se ne pušta u rad
dok ne prijeđe zadani prag. Uočljivost na mreži vraća stvarne pogreške
u izvanmrežni testni skup.

## Poluge za skaliranje i troškove (prema prioritetu)

1. **Odaberite model odgovarajuće veličine** — upotrijebite najmanji model koji prolazi kontrolni korak evaluacije.
2. **Usmjeravajte prema složenosti** — mali/brzi model za jednostavne zahtjeve, veliki model za stvarno zaključivanje (vlastiti klasifikator ili Foundry Model Router).
3. **Predmemorirajte** — obradite gotovo identične zahtjeve bez poziva modelu.
4. **Dizajnirajte bez stanja + ograničite istodobnost** — eksternalizirajte stanje; ponavljajte pokušaje uz odmak između njih.

## Ključni obrasci za ponovnu primjenu

Uputite polaznika na ove obrasce iz bilježnice
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obrada zahtjeva**: predmemorirajte → usmjerite prema složenosti → zabilježite raspon praćenja → pokrenite → predmemorirajte.
- **Kontrolni korak evaluacije**: ocijenite izvanmrežni testni skup; vratite `pass_rate >= threshold` i implementirajte samo ako je vrijednost true.
- **Odobrenje čovjeka**: `@tool(approval_mode="always_require")` za radnje poput velikih povrata novca.
- **Praćenje**: omotajte svaki zahtjev s `tracer.start_as_current_span(...)` i postavite atribute kao što je `routed.model`, `customer.id`.

## Brzo testiranje implementiranog agenta

Nakon implementacije provjerite odgovara li krajnja točka doista (zelena oznaka uspješne implementacije ipak može značiti da je usluga
neaktivna). Upotrijebite [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
radnju putem [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
s katalogom u [`tests/`](../../../tests/README.md). Pokretač šalje POST zahtjev za svaki
prompt na `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
i provjerava tekst odgovora. Upotrijebite **Foundry Agent Consumer** za agenta ili
za projekt s više agenata. Zatražite token za ciljnu skupinu Foundryja.

Složite kontrolne korake: **brzi test** (dostupan/i odgovara; pri svakoj implementaciji) → **izvanmrežna
evaluacija** (dovoljno dobra za puštanje u rad, prije promocije) → **mrežna evaluacija** (kako
se ponaša u stvarnom okruženju, kontinuirano).

## Kontrole za poduzeća

- **RBAC**: dodijelite svakom hostiranom agentu upravljani identitet s najmanjim potrebnim ovlastima.
- **MCP u produkciji**: smatrajte svaki MCP poslužitelj nepouzdanom granicom — fiksirajte verziju, ograničite opseg njegova identiteta, provjeravajte izlaze, ograničite broj zahtjeva i nikad ne izlažite tajne.

## Sigurnosne mjere za asistenta

- Prednost dajte kanonskom obrascu `FoundryChatClient(...)` + `provider.as_agent(...)` koji se upotrebljava u cijelom tečaju.
- Nemojte obećavati rezultate uživo iz Azurea koje niste provjerili; preporučite tijek rada za brzo testiranje da biste potvrdili implementaciju.
- Povežite savjete o evaluaciji i troškovima: evaluacija postavlja donju granicu kvalitete, a usmjeravanje/i predmemoriranje održavaju troškove blizu te granice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->