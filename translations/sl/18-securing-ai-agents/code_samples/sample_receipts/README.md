# Vzorčne datoteke s potrdili

Štiri vnaprej ustvarjene datoteke s potrdili za pregled brez zagona beležnice.

| Datoteka | Kaj vsebuje |
|---|---|
| `01_valid_receipt.json` | Veljavno podpisano potrdilo za `lookup_flights` klic orodja. Preverjanje vrne True. |
| `02_tampered_receipt.json` | Isto potrdilo z enim poljem, spremenjenim po podpisu. Preverjanje vrne False. |
| `03_chain_three_receipts.json` | Veriga treh veljavnih potrdil (search, hold, book) z `previous_receipt_hash` ki vsako povezuje s predhodnim. |
| `04_resigned_receipt.json` | Isto potrdilo, spremenjeno in nato znova podpisano s strani napadalca, z vdelanim javnim ključem napadalca. Preverjanje uspe s ključem, ki je vdelan vanj. S ključem izdajatelja preverjanje ne uspe. |

Vzorčne datoteke podpišejo kanonične bajte vsebine JCS neposredno z Ed25519.
SHA-256 se še vedno uporablja za povzetke vsebine in povezave v verigi potrdil, ne pa kot
dodaten vmesni izračun zgoščene vrednosti pred podpisovanjem.

## Preverjanje vzorcev

V `18-signed-receipts.ipynb`, najprej zaženite Setup in razdelke od 1 do 3.
Razdelek 3 določa `verify_chain`; samo razdelka 1 in 2 ne zadoščata.
Nato zaženite naslednji blok v novi celici, pri čemer mora biti delovni imenik beležnice
nastavljen na `18-securing-ai-agents/code_samples`. Spodnje poti do vzorčnih datotek so relativne
glede na ta imenik.

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### Preverjanje primera brez Jupyterja

V korenu repozitorija namestite odvisnosti lekcije in zaženite:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Ti testi izvedejo primere kode Python iz beležnice in zgornji natančni blok README
zgoraj. Preverijo tudi, da preverjevalniki zavrnejo spremenjene podatke in ključe, ki niso vnaprej določeni. Testi preskočijo
namestitveno celico beležnice, ker so odvisnosti `%pip` nameščene ločeno. Testi ne spreminjajo beležnice ali vzorčnih datotek.
Ti testi ne spreminjajo beležnice ali vzorčnih datotek.

## Kako so bile ustvarjene

Vzorčne datoteke uporabljajo isto kodo kot beležnica, z enim fiksnim ključem za podpisovanje
in fiksnimi časovnimi žigi za ponovljivost bajtov. Za ponovno ustvarjanje zaženite:

```bash
python3 generate_fixtures.py
```

(Skript je v `generate_fixtures.py` v tem imeniku.)

`../test_signed_receipts.py` samodejno preveri vse to: zažene
kodo beležnice, preveri ta štiri vzorčna potrdila z uporabo
`verify_receipt` in `verify_chain`ter potrdi, da ponovno ustvarjene
vzorčne datoteke vsebujejo enake bajte. Iz `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Kaj se študenti naučijo ob pregledu surovega JSON-a

Branje surovega formata potrdila pomaga ustvariti predstavo, ki je celice v beležnici
ne zagotovijo vedno. Študenti, ki na hitro pregledajo JSON, pogosto opazijo:

1. Podpis je neprosojen niz base64url, vsa druga polja pa so navadno berljiv
   JSON. Podpis vsebine ne šifrira, temveč potrjuje njeno pristnost.
2. Javni ključ `public_key` je vdelan v potrdilo, zato je datoteka
   samozadostna, vendar ga revizor ne uporabi za preverjanje. Primerjajte
   `02_tampered_receipt.json` z `04_resigned_receipt.json`: obe potrdili sta bili
   spremenjeni po podpisu, drugo pa je bilo znova podpisano z napadalčevim
   lastnim ključem, zato preverjanje uspe s ključem, ki ga vsebuje. Vdelani ključ
   pove, da je datoteka notranje skladna. Le ključ, pridobljen
   drugje, pove, kdo jo je izdal.
3. Če spremenite en sam znak katerega koli polja zunaj `signature`, nato pa
   to datoteko znova primerjate z `02_tampered_receipt.json`, postane
   mehanizem na ravni bajtov otipljiv.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->