# Beispiel-Belegdateien

Vier vorab generierte Belegdateien zur Prüfung, ohne das Notebook auszuführen.

| Datei | Beschreibung |
|---|---|
| `01_valid_receipt.json` | Ein gültiger signierter Beleg für einen `lookup_flights` Werkzeugaufruf. Bei der Überprüfung wird True zurückgegeben. |
| `02_tampered_receipt.json` | Derselbe Beleg mit einem Feld, das nach dem Signieren geändert wurde. Bei der Überprüfung wird False zurückgegeben. |
| `03_chain_three_receipts.json` | Eine Kette aus drei gültigen Belegen (Suche, Reservierung, Buchung) mit `previous_receipt_hash` wobei jeder mit dem vorherigen verknüpft ist. |
| `04_resigned_receipt.json` | Derselbe manipulierte Beleg, der anschließend vom Angreifer neu signiert wurde und den eigenen öffentlichen Schlüssel des Angreifers enthält. Die Überprüfung mit dem darin enthaltenen Schlüssel ist erfolgreich. Mit dem Schlüssel des Ausstellers schlägt sie fehl. |

Die Fixtures signieren die kanonischen JCS-Bytes der Nutzdaten direkt mit Ed25519.
SHA-256 wird weiterhin für Inhalts-Hashes und Verknüpfungen in der Belegkette verwendet, nicht als
zusätzlicher Vorab-Hash vor dem Signieren.

## Die Beispiele überprüfen

Führen Sie im `18-signed-receipts.ipynb`zuerst Setup und die Abschnitte 1 bis 3 aus.
Abschnitt 3 definiert `verify_chain`; die Abschnitte 1 und 2 allein reichen nicht aus.
Führen Sie dann den folgenden Block in einer neuen Zelle aus und legen Sie das Arbeitsverzeichnis des Notebooks
auf `18-securing-ai-agents/code_samples`fest. Die unten angegebenen Fixture-Pfade sind relativ
zu diesem Verzeichnis.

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

### Das Beispiel ohne Jupyter überprüfen

Installieren Sie im Stammverzeichnis des Repositorys die Abhängigkeiten der Lektion und führen Sie Folgendes aus:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Diese Tests führen die Python-Beispiele des Notebooks und den exakten README-Block
oben aus. Außerdem überprüfen sie, dass die Verifizierer Manipulationen und nicht angeheftete Schlüssel zurückweisen. Die Tests überspringen die
Setup-Zelle des Notebooks, da die Abhängigkeiten `%pip` separat installiert werden. Sie ändern weder das Notebook noch die Fixtures.
Sie ändern weder das Notebook noch die Fixtures.

## So wurden diese generiert

Die Fixtures verwenden denselben Codepfad wie das Notebook, mit einem festen Signierschlüssel
und festen Zeitstempeln, um identische Bytes zu gewährleisten. So werden sie neu generiert:

```bash
python3 generate_fixtures.py
```

(Das Skript befindet sich unter `generate_fixtures.py` in diesem Verzeichnis.)

`../test_signed_receipts.py` überprüft all dies automatisch: Es führt den
Code des Notebooks aus, überprüft diese vier Fixtures mit dem
`verify_receipt` des Notebooks und `verify_chain`und bestätigt, dass die erneute Generierung der
Fixtures identische Bytes ergibt. Im `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Was Studierende durch die Untersuchung des rohen JSON lernen

Das Lesen des Rohformats von Belegen vermittelt ein Verständnis, das die Zellen im Notebook
nicht immer bieten. Wer das JSON überfliegt, bemerkt oft Folgendes:

1. Die Signatur ist eine undurchsichtige Base64url-Zeichenfolge, aber alle anderen Felder bestehen aus normalem
   lesbarem JSON. Die Signatur verschlüsselt den Inhalt nicht, sondern bestätigt seine Echtheit.
2. Der `public_key` ist in den Beleg eingebettet, wodurch die Datei
   in sich abgeschlossen ist, aber nicht als Grundlage für die Prüfung durch einen Auditor dient. Vergleichen Sie
   `02_tampered_receipt.json` mit `04_resigned_receipt.json`: Beide wurden
   nach dem Signieren verändert, aber der zweite wurde mit dem eigenen Schlüssel des
   Angreifers neu signiert und lässt sich daher mit dem darin enthaltenen Schlüssel überprüfen. Der eingebettete Schlüssel
   zeigt, dass die Datei in sich konsistent ist. Nur ein anderweitig
   beschaffter Schlüssel verrät Ihnen, wer den Beleg ausgestellt hat.
3. Wenn Sie ein einzelnes Zeichen eines beliebigen Feldes außerhalb von `signature`ändern und dann
   diese Datei erneut mit `02_tampered_receipt.json`vergleichen, wird der
   Byte-Mechanismus anschaulich.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->