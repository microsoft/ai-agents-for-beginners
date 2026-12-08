---
name: deploying-scalable-agents
license: MIT
---
# Implementacija skalabilnih agenata uz Microsoft Foundry

> Prateća vještina za [Lekciju 16 – Implementacija skalabilnih agenata](../../../16-deploying-scalable-agents/README.md).
> Upotrijebite je kako biste pomogli polazniku da premjesti agenta iz prototipa u skalabilnu
> produkcijsku implementaciju koju je moguće nadzirati. Svaku preporuku utemeljite na sadržaju lekcije i
> bilježnici koju je moguće pokrenuti; nemojte izmišljati Foundry API-je.

## Okidači

Aktivirajte ovu vještinu kada polaznik želi:
- Implementirati agenta u Microsoft Foundry kao **hostanog agenta** te mu omogućiti upravljanje verzijama i nadzor.
- Odabrati između obrazaca implementacije **na strani klijenta, hostanog agenta i tijeka rada agenta**.
- Dodati **usmjeravanje modela**, **predmemoriranje odgovora** ili **ograničenu istodobnost** radi kontrole latencije i troškova.
- Dodati **evaluacijsku kontrolnu točku** kako se ne bi isporučila loša verzija agenta.
- Dodati korak **odobrenja uz ljudsku intervenciju** za visokorizične radnje.
- Instrumentirati agenta praćenjem **OpenTelemetry** radi vidljivosti u produkciji.
- **Testirati osnovnu funkcionalnost** implementiranog agenta kao brzu provjeru nakon implementacije.

## Temeljni mentalni model

Produkcijski agent uglavnom čini operativni kostur *oko* modela (~80 %),
a ne sam model. Povežite svaku preporuku s jednim od ovih područja:

| Područje | Prototip → produkcija |
|---------|------------------------|
| Hosting | bilježnica → hostana usluga s upravljanjem verzijama |
| Identitet | vaš `az login` → upravljani identitet + RBAC ograničenog opsega |
| Stanje | u memoriji → vanjska pohrana niti/ memorije |
| Pogreške | trag stoga → ponovni pokušaji, zamjenske mogućnosti, upozorenja |
| Trošak | „nekoliko centi” → praćen, usmjeren, predmemoriran, s određenim proračunom |
| Kvaliteta | procjena od oka → automatizirana evaluacijska kontrolna točka |
| Povjerenje | vi odobravate → pravila + ljudska intervencija |

## Obrasci implementacije (odaberite jedan ili ih kombinirajte)

1. **Na strani klijenta** — petlja zaključivanja izvodi se u vašem procesu. Najveća kontrola; vi ste odgovorni za skaliranje/stanje.
2. **Hostani agent (Foundry Agent Service)** — Foundry hosta petlju, pohranjuje niti, provodi RBAC/sigurnost sadržaja i prikazuje agenta na portalu. Manje kontrole, znatno manji operativni teret.
3. **Tijek rada agenta** — više agenata/alata sastavljenih u graf s grananjem, čvorovima za odobravanje i trajnim kontrolnim točkama.

## Životni ciklus (petlja kojom se agent isporučuje)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Izvanmrežna evaluacija je kontrolna točka, a ne naknadna misao** — verzija se ne isporučuje
ako ne prijeđe prag. Mrežni nadzor vraća stvarne pogreške
u skup izvanmrežnih testova.

## Poluge za skaliranje i troškove (po prioritetu)

1. **Odaberite model odgovarajuće veličine** — upotrijebite najmanji model koji prolazi evaluacijsku kontrolnu točku.
2. **Usmjeravajte prema složenosti** — mali/brzi model za jednostavne zahtjeve, veliki model za stvarno zaključivanje (vlastiti klasifikator ili Foundry Model Router).
3. **Predmemorirajte** — poslužujte gotovo identične zahtjeve bez pozivanja modela.
4. **Dizajn bez stanja + ograničena istodobnost** — pohranite stanje izvan procesa; ponovite pokušaj uz postupno povećavanje čekanja.

## Ključni obrasci za ponovnu primjenu

Uputite polaznika na sljedeće obrasce iz bilježnice
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obrađivač zahtjeva**: predmemorija → usmjeravanje prema složenosti → raspon praćenja → pokretanje → predmemorija.
- **Evaluacijska kontrolna točka**: ocijenite izvanmrežni skup testova; vratite `pass_rate >= threshold` i implementirajte samo ako je vrijednost true.
- **Ljudsko odobrenje**: `@tool(approval_mode="always_require")` za radnje poput velikih povrata novca.
- **Praćenje**: obuhvatite svaki zahtjev s `tracer.start_as_current_span(...)` i postavite atribute poput `routed.model`, `customer.id`.

## Testiranje osnovne funkcionalnosti implementiranog agenta

Nakon implementacije provjerite odgovara li krajnja točka doista (zelena oznaka implementacije ne znači da agent nije
tih). Upotrijebite radnju [AI test osnovne funkcionalnosti](https://github.com/marketplace/actions/ai-smoke-test)
putem [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
uz katalog iz [`tests/`](../../../tests/README.md). Pokretač šalje svaki
upit POST-om na `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
i provjerava tekst odgovora. Upotrijebite **Foundry Agent Consumer** za agenta ili
za projekt ako imate više agenata. Zatražite token za publiku Foundry.

Složite kontrolne točke: **test osnovne funkcionalnosti** (dostupan/odgovara, pri svakoj implementaciji) → **izvanmrežna
evaluacija** (dovoljno dobro za isporuku, prije promicanja) → **mrežna evaluacija** (kako
se ponaša u stvarnim uvjetima, kontinuirano).

## Kontrole za poduzeća

- **RBAC**: svakom hostanom agentu dodijelite upravljani identitet s najmanjim potrebnim ovlastima.
- **MCP u produkciji**: svaki MCP poslužitelj smatrajte nepouzdanom granicom — fiksirajte verziju, ograničite opseg njegova identiteta, provjeravajte izlaze, ograničite učestalost zahtjeva i nikada ne izlažite tajne.

## Zaštitne smjernice za asistenta

- Dajte prednost kanonskom obrascu `FoundryChatClient(...)` + `provider.as_agent(...)` koji se upotrebljava u cijelom tečaju.
- Nemojte obećavati rezultate iz Azurea uživo koje niste provjerili; preporučite tijek rada za testiranje osnovne funkcionalnosti radi potvrde implementacije.
- Savjete o evaluaciji i troškovima uvijek povezujte: evaluacija postavlja minimalnu razinu kvalitete, a usmjeravanje/predmemoriranje održavaju trošak blizu te razine.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->