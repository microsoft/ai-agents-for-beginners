---
name: local-ai-agents
license: MIT
---
# Stvaranje lokalnih AI agenata s Foundry Local i Qwen

> Vještina pratitelj za [Lekcija 17 – Stvaranje lokalnih AI agenata](../../../17-creating-local-ai-agents/README.md).
> Koristite je za pomoć učeniku u izgradnji agenta koji razmišlja, poziva alate i pretražuje
> dokumentaciju potpuno na vlastitom računalu — bez oblačnog izvođenja. Svaku
> preporuku oslonite na sadržaj lekcije i reproducibilni bilježnik.

## Okidači

Aktivirajte ovu vještinu kada učenik želi:
- Pokrenuti agenta **potpuno na uređaju** zbog privatnosti, troškova ili rada bez internetske veze.
- Poslužiti model lokalno s **Foundry Local** i spojiti se putem OpenAI-kompatibilne krajnje točke.
- Koristiti **Qwen model s pozivom funkcija** za pouzdane lokalne pozive alata.
- Dodati **lokalni RAG** (Chroma) ili **lokalni MCP poslužitelj**.
- Dizajnirati **hibridnu** strategiju usmjeravanja lokalno/u oblak.

## Temeljni mentalni model

SLM žrtvuje širinu znanja zbog privatnosti, troškova i rada bez internetske veze. Pobjednička
strategija: **dopustiti SLM-u da orkestrira i alatima prepustiti teške zadatke.** Model
ne mora *poznavati* bazu koda — mora znati kada pozvati
`read_file` i `search_docs`. To je snaga SLM-a (ograničene odluke
poput odabira alata) i izbjegava njegovu slabost (široko znanje, dugotrajno
višestupanjsko razmišljanje).

## Zašto baš ovi dijelovi

- **Foundry Local** izlaže **OpenAI-kompatibilnu HTTP krajnju točku**, tako da se kod agenta u oblaku prenosi samo promjenom `base_url` (i korištenjem lokalnog privremenog API ključa). Također automatski odabire najbolju verziju (CPU/GPU/NPU) za stroj.
- **Qwen** modeli su trenirani za pozivanje funkcija i dosljedno generiraju pravilno oblikovane pozive alata — to lokalni *chat* model pretvara u lokalnog *agenta*.
- **Chroma** radi unutar procesa i pohranjuje vektore na disk, tako da cijeli RAG postupak (ugrađivanje → pohrana → dohvat → zaključivanje) ostaje lokalno.
- **MCP** je transport, a ne usluga u oblaku: MCP poslužitelj može raditi lokalno preko `stdio`.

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

~8 GB RAM-a je realističan minimum; GPU/NPU pomaže, ali nije obavezno.

## Ključni obrasci za reprodukciju

Uputite učenika na bilježnicu
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Izolirani alati**: svaki alat za datoteke rješava putanje i odbacuje sve izvan jedne korijenske mape projekta — čak i lokalno alat radi s korisničkim dozvolama.
- **Petlja poziva alata**: registrirajte alate sa OpenAI shemom alata, izvršavajte zatražene alate lokalno, vraćajte rezultate natrag, ponavljajte dok ne dobijete konačni odgovor.
- **Lokalni RAG**: umetnite ili ažurirajte dokumente u Chroma kolekciju; `search_docs` vraća top-k dijelove.
- **Lokalni MCP**: povežite se s lokalnim poslužiteljem preko `stdio`; ograničite ga na direktorij projekta i provjerite njegove rezultate.

## Hibridno usmjeravanje (lokalno kao jedan od modela)

| Situacija | Gdje se izvodi |
|-----------|---------------|
| Osjetljivi podaci / bez interneta | Lokalni SLM |
| Jednostavan, ograničen zadatak | Lokalni SLM (jeftino, brzo) |
| Teško višestupanjsko zaključivanje na neosjetljivim podacima | Model u oblaku |
| Izlaz iz oblaka | Lokalni SLM (postupno propadanje) |

Ovo odražava ideju usmjeravanja modela iz Lekcije 16, sa radnom stanicom kao jednim
od usmjerenja. Preferirajte dizajne koji se vraćaju na lokalno kako agent gubi na
kvaliteti umjesto da potpuno zakaže.

## Sigurnosne mjere za asistenta

- Svaka operacija datoteke/alata treba biti ograničena na izolirani direktorij projekta.
- Ne šaljite kod ili podatke u oblak kada je cilj učenika privatnost/bez mreže — cijeli postupak neka ostane lokalno.
- Postavite realna očekivanja za kvalitetu SLM-a; oslonite se više na alate i RAG nego na memorirano znanje modela.
- Imajte na umu da Lekcija 17 **nema** Foundry Responses krajnju točku, pa akcija testiranja u oblaku ne vrijedi — potvrdite izvođenjem bilježnice lokalno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->