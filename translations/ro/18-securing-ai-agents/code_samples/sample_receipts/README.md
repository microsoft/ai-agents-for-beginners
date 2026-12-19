# Fișiere exemplu de chitanțe

Patru fișiere de chitanțe pre-generate pentru examinare fără a rula notebookul.

| Fișier | Ce conține |
|---|---|
| `01_valid_receipt.json` | O chitanță validă, semnată, pentru un `lookup_flights` apel de instrument. Verificarea returnează True. |
| `02_tampered_receipt.json` | Aceeași chitanță, cu un câmp modificat după semnare. Verificarea returnează False. |
| `03_chain_three_receipts.json` | Un lanț de trei chitanțe valide (search, hold, book) cu `previous_receipt_hash` care leagă fiecare chitanță de cea anterioară. |
| `04_resigned_receipt.json` | Aceeași chitanță, modificată și apoi semnată din nou de un atacator, cu propria cheie publică a atacatorului încorporată. Verificarea reușește folosind cheia inclusă în chitanță. Eșuează folosind cheia emitentului. |

Fișierele de test semnează direct octeții JCS canonici ai payloadului cu Ed25519.
SHA-256 rămâne utilizat pentru digesturile conținutului și legăturile lanțului de chitanțe, nu ca
pre-hash suplimentar înainte de semnare.

## Verificarea exemplelor

În `18-signed-receipts.ipynb`, rulează mai întâi configurarea și secțiunile 1–3.
Secțiunea 3 definește `verify_chain`; doar secțiunile 1 și 2 nu sunt suficiente.
Apoi rulează următorul bloc într-o celulă nouă, cu directorul de lucru al notebookului
setat la `18-securing-ai-agents/code_samples`. Căile fișierelor de test de mai jos sunt relative
la acel director.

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

### Verificarea exemplului fără Jupyter

Din rădăcina repository-ului, instalează dependențele lecției și rulează:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Aceste teste execută exemplele Python din notebook și blocul exact din README
de mai sus. De asemenea, verifică dacă verificatoarele resping modificările neautorizate și cheile nefixate. Testele ignoră celula
de `%pip` configurare a notebookului, deoarece dependențele
sunt instalate separat. Testele nu modifică notebookul sau fișierele de test.

## Cum au fost generate

Fișierele de test folosesc aceeași cale de cod ca notebookul, cu o singură cheie fixă de semnare
și marcaje temporale fixe pentru reproductibilitate la nivel de octet. Pentru regenerare:

```bash
python3 generate_fixtures.py
```

(Scriptul se află la `generate_fixtures.py` în acest director.)

`../test_signed_receipts.py` verifică automat toate acestea: rulează codul
notebookului, verifică aceste patru fișiere de test cu
`verify_receipt` și `verify_chain`, și confirmă că regenerarea
fișierelor de test produce octeți identici. Din `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Ce învață studenții examinând JSON-ul brut

Citirea formatului brut al chitanței oferă o intuiție pe care celulele din notebook
nu o oferă întotdeauna. Studenții care parcurg JSON-ul în grabă observă adesea:

1. Semnătura este un șir base64url opac, dar toate celelalte câmpuri sunt JSON
   lizibil. Semnătura nu criptează conținutul; ea îl atestă.
2. Cheia `public_key` este încorporată în chitanță, ceea ce face fișierul
   autonom, dar nu este cheia cu care verifică un auditor. Compară
   `02_tampered_receipt.json` cu `04_resigned_receipt.json`: ambele au fost
   modificate după semnare, dar a doua a fost semnată din nou cu cheia proprie
   a atacatorului, așadar verificarea reușește folosind cheia pe care o conține. Cheia încorporată
   îți spune că fișierul este consecvent intern. Numai o cheie obținută
   din altă parte îți spune cine l-a emis.
3. Modificarea unui singur caracter din orice câmp din afara `signature`, apoi
   compararea din nou a acestui fișier cu `02_tampered_receipt.json`, face
   mecanismul la nivel de octet concret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->