# Δείγματα αποδείξεων

Τέσσερα προδημιουργημένα αρχεία αποδείξεων για επιθεώρηση χωρίς εκτέλεση του notebook.

| Αρχείο | Τι είναι |
|---|---|
| `01_valid_receipt.json` | Μια έγκυρη υπογεγραμμένη απόδειξη για μια `lookup_flights` κλήση εργαλείου. Η επαλήθευση επιστρέφει True. |
| `02_tampered_receipt.json` | Η ίδια απόδειξη με τροποποιημένο ένα πεδίο μετά την υπογραφή. Η επαλήθευση επιστρέφει False. |
| `03_chain_three_receipts.json` | Μια αλυσίδα τριών έγκυρων αποδείξεων (search, hold, book) με `previous_receipt_hash` σύνδεση καθεμιάς με την προηγούμενη. |
| `04_resigned_receipt.json` | Η ίδια απόδειξη, αλλοιωμένη και στη συνέχεια υπογεγραμμένη ξανά από έναν εισβολέα, με ενσωματωμένο το δικό του δημόσιο κλειδί. Επαληθεύεται με βάση το κλειδί που περιέχει. Αποτυγχάνει με βάση το κλειδί του εκδότη. |

Τα δείγματα υπογράφουν απευθείας τα κανονικοποιημένα byte JCS του ωφέλιμου φορτίου με Ed25519.
Το SHA-256 εξακολουθεί να χρησιμοποιείται για σύνοψη περιεχομένου και συνδέσμους αλυσίδας αποδείξεων, όχι ως
επιπλέον προ-κατακερματισμός πριν από την υπογραφή.

## Επαλήθευση των δειγμάτων

Στο `18-signed-receipts.ipynb`, εκτελέστε πρώτα τα Setup και Sections 1 έως 3.
Η ενότητα 3 ορίζει `verify_chain`· μόνο οι ενότητες 1 και 2 δεν αρκούν.
Στη συνέχεια, εκτελέστε το ακόλουθο μπλοκ σε ένα νέο κελί, με τον κατάλογο εργασίας του notebook
ορισμένο σε `18-securing-ai-agents/code_samples`. Οι παρακάτω διαδρομές των fixtures είναι σχετικές
με αυτόν τον κατάλογο.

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

### Έλεγχος του παραδείγματος χωρίς Jupyter

Από τη ρίζα του αποθετηρίου, εγκαταστήστε τις εξαρτήσεις του μαθήματος και εκτελέστε:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Αυτές οι δοκιμές εκτελούν τα παραδείγματα Python του notebook και το ακριβές μπλοκ του README
παραπάνω. Ελέγχουν επίσης ότι οι επαληθευτές απορρίπτουν την αλλοίωση και τα μη καρφιτσωμένα κλειδιά.
Οι δοκιμές παραλείπουν το κελί `%pip` εγκατάστασης του notebook, επειδή οι εξαρτήσεις
εγκαθίστανται ξεχωριστά. Δεν αλλάζουν το notebook ή τα fixtures.

## Πώς δημιουργήθηκαν

Τα fixtures χρησιμοποιούν την ίδια διαδρομή κώδικα με το notebook, με ένα σταθερό κλειδί υπογραφής
και σταθερές χρονικές σημάνσεις για αναπαραγωγιμότητα σε επίπεδο byte. Για αναδημιουργία:

```bash
python3 generate_fixtures.py
```

(Το script βρίσκεται στο `generate_fixtures.py` σε αυτόν τον κατάλογο.)

`../test_signed_receipts.py` ελέγχει αυτόματα όλα αυτά: εκτελεί τον
κώδικα του notebook, επαληθεύει αυτά τα τέσσερα fixtures με το
`verify_receipt` και το `verify_chain`, και επιβεβαιώνει ότι η αναδημιουργία των
fixtures παράγει πανομοιότυπα byte. Από `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Τι μαθαίνουν οι φοιτητές εξετάζοντας ακατέργαστο JSON

Η ανάγνωση της ακατέργαστης μορφής της απόδειξης βοηθά στην κατανόηση εννοιών που τα κελιά του notebook
δεν μεταδίδουν πάντα. Οι φοιτητές που περιηγούνται γρήγορα στο JSON συχνά παρατηρούν:

1. Η υπογραφή είναι μια αδιαφανής συμβολοσειρά base64url, αλλά κάθε άλλο πεδίο είναι απλό
   αναγνώσιμο JSON. Η υπογραφή δεν κρυπτογραφεί το περιεχόμενο· πιστοποιεί την αυθεντικότητά του.
2. Το `public_key` είναι ενσωματωμένο στην απόδειξη, γεγονός που καθιστά το αρχείο
   αυτοτελές, αλλά δεν είναι αυτό με βάση το οποίο επαληθεύει ένας ελεγκτής. Συγκρίνετε
   `02_tampered_receipt.json` με το `04_resigned_receipt.json`: και τα δύο
   τροποποιήθηκαν μετά την υπογραφή, αλλά το δεύτερο υπογράφηκε ξανά με το κλειδί του
   ίδιου του εισβολέα, οπότε επαληθεύεται με βάση το κλειδί που περιέχει. Το ενσωματωμένο κλειδί
   σάς λέει ότι το αρχείο είναι εσωτερικά συνεπές. Μόνο ένα κλειδί που αποκτήθηκε
   από αλλού σάς λέει ποιος το εξέδωσε.
3. Η τροποποίηση ενός μόνο χαρακτήρα οποιουδήποτε πεδίου εκτός του `signature`, και στη συνέχεια
   η εκ νέου σύγκριση αυτού του αρχείου με το `02_tampered_receipt.json`, καθιστά τον
   μηχανισμό σε επίπεδο byte απτό.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->