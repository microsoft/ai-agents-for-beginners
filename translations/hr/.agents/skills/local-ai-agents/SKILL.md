---
name: local-ai-agents
license: MIT
---
# Stvaranje lokalnih AI agenata uz Foundry Local i Qwen

> Prateća vještina za [Lekcija 17 – Stvaranje lokalnih AI agenata](../../../17-creating-local-ai-agents/README.md).
> Upotrijebite je kako biste pomogli polazniku izraditi agenta koji zaključuje, poziva alate i pretražuje
> dokumentaciju u potpunosti na vlastitom računalu — bez izvođenja zaključaka u oblaku. Svaku
> preporuku utemeljite na sadržaju lekcije i bilježnici koju je moguće pokrenuti.

## Okidači

Aktivirajte ovu vještinu kada polaznik želi:
- Pokrenuti agenta **u potpunosti na uređaju** zbog privatnosti, troškova ili rada izvan mreže.
- Poslužiti model lokalno uz **Foundry Local** i povezati se putem krajnje točke kompatibilne s OpenAI API-jem.
- Upotrijebiti model **Qwen s pozivanjem funkcija** za pouzdano lokalno pozivanje alata.
- Dodati **lokalni RAG** (Chroma) ili lokalni **MCP poslužitelj**.
- Osmisliti **hibridnu** lokalnu/strategiju usmjeravanja u oblak.

## Osnovni mentalni model

SLM žrtvuje širinu znanja u korist privatnosti, nižih troškova i rada izvan mreže. Pobjednička
strategija: **prepustiti SLM-u orkestraciju, a alate teži dio posla.** Modelu
nije potrebno *poznavati* bazu koda — treba znati kada pozvati
`read_file` i `search_docs`. To iskorištava prednosti SLM-a (donošenje ograničenih odluka
poput odabira alata) i izbjegava njegove slabosti (široko znanje, dugotrajno višekoračno
zaključivanje).

## Zašto baš ovi dijelovi

- **Foundry Local** izlaže **HTTP krajnju točku kompatibilnu s OpenAI API-jem**, pa je dovoljno promijeniti samo `base_url` (i upotrijebiti lokalni zamjenski API ključ). Također automatski odabire najbolju izvedbu (CPU/GPU/NPU) za računalo.
- **Qwen** modeli su trenirani za pozivanje funkcija i dosljedno generiraju ispravno oblikovane pozive alata — to je ono što lokalni model *za čavrljanje* pretvara u lokalnog *agenta*.
- **Chroma** izvodi se unutar procesa i pohranjuje vektore na disk, pa cijeli RAG cjevovod (ugrađivanje → pohrana → dohvat → zaključivanje) ostaje lokalni.
- **MCP** je transportni protokol, a ne usluga u oblaku: MCP poslužitelj može se lokalno pokrenuti putem `stdio`.

## Osnove postavljanja

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM-a realističan je minimum; GPU/ili NPU pomaže, ali nije nužan.

## Ključni obrasci za ponoviti

Uputite polaznika na bilježnicu
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Alati u izoliranom okruženju**: svaki alat za rad s datotekama razrješava putanje i odbacuje sve što se nalazi izvan jedne korijenske projektne mape — čak i lokalno, alat se pokreće s dopuštenjima korisnika.
- **Petlja pozivanja alata**: registrirajte alate prema shemi OpenAI alata, izvršavajte zatražene alate lokalno, vraćajte rezultate i ponavljajte dok ne dobijete konačan odgovor.
- **Lokalni RAG**: umetnite dokumente u Chroma kolekciju; `search_docs` vraća najrelevantnijih k dijelova.
- **Lokalni MCP**: povežite se s lokalnim poslužiteljem putem `stdio`; ograničite ga na projektnu mapu i provjerite njegove izlazne podatke.

## Hibridno usmjeravanje (lokalni kao jedan od modela)

| Situacija | Gdje se izvršava |
|-----------|---------------|
| Osjetljivi podaci / izvan mreže | Lokalni SLM |
| Jednostavan, ograničen zadatak | Lokalni SLM (jeftin, brz) |
| Zahtjevno višekoračno zaključivanje nad neosjetljivim podacima | Model u oblaku |
| Prekid rada oblaka | Lokalni SLM (postupno pogoršanje usluge) |

Ovo odražava ideju usmjeravanja modela iz Lekcije 16, pri čemu je radna stanica jedna
od mogućih ruta. Prednost dajte rješenjima koja se prebacuju na lokalni model, tako da agentu opadne
kvaliteta umjesto da potpuno prestane raditi.

## Zaštitne mjere za asistenta

- Svaku operaciju/alata za rad s datotekama ograničite na izoliranu projektnu mapu.
- Nemojte slati kod ili podatke u oblak ako je polaznik naveo privatnost/ili rad izvan mreže kao cilj — cijeli cjevovod zadržite lokalnim.
- Postavite realna očekivanja o kvaliteti SLM-a; oslonite se na alate i RAG, a ne na znanje koje je model zapamtio.
- Imajte na umu da Lekcija 17 nema **krajnju točku** Foundry Responses pa se radnja probnog poziva u oblaku ne primjenjuje — provjerite valjanost pokretanjem bilježnice lokalno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->