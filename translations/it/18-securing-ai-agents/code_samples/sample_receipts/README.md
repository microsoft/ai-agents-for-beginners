# File di ricevute di esempio

Quattro file di ricevute pre-generati da esaminare senza eseguire il notebook.

| File | Descrizione |
|---|---|
| `01_valid_receipt.json` | Una ricevuta firmata valida per una `lookup_flights` chiamata dello strumento. La verifica restituisce True. |
| `02_tampered_receipt.json` | La stessa ricevuta con un campo modificato dopo la firma. La verifica restituisce False. |
| `03_chain_three_receipts.json` | Una catena di tre ricevute valide (search, hold, book) con `previous_receipt_hash` ciascuna collegata alla precedente. |
| `04_resigned_receipt.json` | La stessa ricevuta manomessa e poi firmata nuovamente da un aggressore, con la sua chiave pubblica incorporata. La verifica riesce usando la chiave al suo interno. Fallisce usando la chiave dell'emittente. |

I fixture firmano direttamente i byte JCS canonici del payload con Ed25519.
SHA-256 resta in uso per i digest dei contenuti e i collegamenti della catena di ricevute, non come un
hash preliminare aggiuntivo prima della firma.

## Verifica degli esempi

Nel `18-signed-receipts.ipynb`, esegui prima Setup e le sezioni da 1 a 3.
La sezione 3 definisce `verify_chain`; le sole sezioni 1 e 2 non bastano.
Poi esegui il blocco seguente in una nuova cella, impostando la directory di lavoro del notebook
su `18-securing-ai-agents/code_samples`. I percorsi dei fixture qui sotto sono relativi
a quella directory.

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

### Verificare l'esempio senza Jupyter

Dalla radice del repository, installa le dipendenze della lezione ed esegui:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Questi test eseguono gli esempi Python del notebook e l'esatto blocco del README
qui sopra. Verificano inoltre che i verificatori rifiutino i dati manomessi e le chiavi non fissate.
I test saltano la cella di `%pip` setup del notebook perché le dipendenze
vengono installate separatamente. Non modificano il notebook né i fixture.

## Come sono stati generati

I fixture usano lo stesso percorso del codice del notebook, con una chiave di firma fissa
e timestamp fissi per garantire la riproducibilità byte per byte. Per rigenerarli:

```bash
python3 generate_fixtures.py
```

(Lo script si trova in `generate_fixtures.py` in questa directory.)

`../test_signed_receipts.py` controlla automaticamente tutto questo: esegue il
codice del notebook e verifica questi quattro fixture usando
`verify_receipt` e `verify_chain`, e conferma che la rigenerazione dei
fixture produce byte identici. Da `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Cosa imparano gli studenti esaminando il JSON grezzo

Leggere il formato grezzo delle ricevute sviluppa un'intuizione che le celle del notebook
non sempre forniscono. Gli studenti che scorrono rapidamente il JSON spesso notano:

1. La firma è una stringa opaca in base64url, ma tutti gli altri campi sono JSON leggibile in chiaro. La firma non cifra il contenuto: ne attesta l'autenticità.
   La firma è una stringa opaca in base64url, ma tutti gli altri campi sono JSON leggibile in chiaro. La firma non cifra il contenuto: ne attesta l'autenticità.
2. La `public_key` è incorporata nella ricevuta, il che rende il file
   autonomo, ma non è quella rispetto alla quale verifica un revisore. Confronta
   `02_tampered_receipt.json` con `04_resigned_receipt.json`: entrambi sono stati
   modificati dopo la firma, ma il secondo è stato firmato nuovamente con la
   chiave personale dell'aggressore, quindi la verifica riesce usando la chiave che contiene. La chiave incorporata
   dimostra che il file è internamente coerente. Solo una chiave ottenuta
   altrove indica chi l'ha emesso.
3. Modificare un singolo carattere di qualsiasi campo al di fuori di `signature`, poi
   confrontare nuovamente questo file con `02_tampered_receipt.json`, rende concreto il
   meccanismo a livello di byte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->