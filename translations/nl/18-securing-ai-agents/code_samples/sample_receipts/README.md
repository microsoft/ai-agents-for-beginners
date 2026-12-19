# Voorbeeldbestanden met ontvangstbewijzen

Vier vooraf gegenereerde ontvangstbewijsbestanden om te inspecteren zonder het notebook uit te voeren.

| Bestand | Wat het is |
|---|---|
| `01_valid_receipt.json` | Een geldig ondertekend ontvangstbewijs voor een `lookup_flights` toolaanroep. Verificatie retourneert True. |
| `02_tampered_receipt.json` | Hetzelfde ontvangstbewijs met één veld dat na ondertekening is gewijzigd. Verificatie retourneert False. |
| `03_chain_three_receipts.json` | Een keten van drie geldige ontvangstbewijzen (zoeken, vasthouden, boeken) met `previous_receipt_hash` die elk aan het vorige zijn gekoppeld. |
| `04_resigned_receipt.json` | Hetzelfde ontvangstbewijs, gemanipuleerd en vervolgens opnieuw ondertekend door een aanvaller, met de eigen openbare sleutel van de aanvaller erin opgenomen. De verificatie slaagt met de sleutel die erin staat. De verificatie mislukt met de sleutel van de uitgever. |

De voorbeeldbestanden ondertekenen de canonieke JCS-bytes van de payload rechtstreeks met Ed25519.
SHA-256 wordt nog steeds gebruikt voor inhoudsdigests en koppelingen in de ontvangstbewijsketen, maar niet als
extra voorhash vóór het ondertekenen.

## De voorbeelden verifiëren

In `18-signed-receipts.ipynb`, voer je eerst Setup en secties 1 tot en met 3 uit.
Sectie 3 definieert `verify_chain`; alleen secties 1 en 2 zijn niet voldoende.
Voer vervolgens het volgende blok uit in een nieuwe cel, met de werkmap van het notebook
ingesteld op `18-securing-ai-agents/code_samples`. De paden naar de voorbeeldbestanden hieronder zijn relatief
ten opzichte van die map.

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

### Het voorbeeld controleren zonder Jupyter

Installeer vanuit de hoofdmap van de repository de afhankelijkheden van de les en voer het volgende uit:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Deze tests voeren de Python-voorbeelden uit het notebook en het exacte README-blok
hierboven uit. Ze controleren ook of de verificateurs manipulatie en niet-vastgepinde sleutels afwijzen. De tests slaan de
setupcel van het notebook over, omdat de verificateurs `%pip` afzonderlijk worden geïnstalleerd. Ze wijzigen het notebook of de voorbeeldbestanden niet.
De afhankelijkheden worden afzonderlijk geïnstalleerd. Ze wijzigen het notebook of de voorbeeldbestanden niet.

## Hoe deze zijn gegenereerd

De voorbeeldbestanden gebruiken hetzelfde codepad als het notebook, met één vaste ondertekeningssleutel
en vaste tijdstempels voor reproduceerbaarheid op byteniveau. Genereer ze opnieuw met:

```bash
python3 generate_fixtures.py
```

(Het script staat in `generate_fixtures.py` deze map.)

`../test_signed_receipts.py` controleert dit allemaal automatisch: het voert de
code van het notebook uit en verifieert deze vier voorbeeldbestanden met de
`verify_receipt` en `verify_chain`, en bevestigt dat het opnieuw genereren van de
voorbeeldbestanden identieke bytes oplevert. Voer dit uit vanuit `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Wat studenten leren door onbewerkte JSON te bekijken

Het lezen van het onbewerkte formaat van ontvangstbewijzen helpt intuïtie op te bouwen die de cellen in het notebook
niet altijd bieden. Studenten die de JSON vluchtig bekijken, merken vaak het volgende op:

1. De handtekening is een ondoorzichtige base64url-tekenreeks, maar elk ander veld is gewone
   leesbare JSON. De handtekening versleutelt de inhoud niet, maar bevestigt de echtheid ervan.
2. De `public_key` is opgenomen in het ontvangstbewijs, waardoor het bestand
   op zichzelf staat, maar niet de sleutel is waartegen een auditor verifieert. Vergelijk
   `02_tampered_receipt.json` met `04_resigned_receipt.json`: beide zijn
   na ondertekening gewijzigd, maar het tweede is opnieuw ondertekend met de
   eigen sleutel van de aanvaller, dus de verificatie slaagt met de sleutel die erin staat. De opgenomen sleutel
   vertelt je dat het bestand intern consistent is. Alleen een sleutel die je
   ergens anders vandaan hebt, vertelt je wie het heeft uitgegeven.
3. Als je één teken wijzigt in een veld buiten `signature`, en dit bestand vervolgens opnieuw vergelijkt met
   , wordt het `02_tampered_receipt.json`mechanisme op byteniveau
   concreet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->