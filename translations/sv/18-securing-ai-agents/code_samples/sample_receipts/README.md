# Exempelfiler för kvitton

Fyra förgenererade kvittofiler för granskning utan att köra notebooken.

| Fil | Vad det är |
|---|---|
| `01_valid_receipt.json` | Ett giltigt signerat kvitto för ett `lookup_flights` verktygsanrop. Verifieringen returnerar True. |
| `02_tampered_receipt.json` | Samma kvitto med ett fält ändrat efter signeringen. Verifieringen returnerar False. |
| `03_chain_three_receipts.json` | En kedja med tre giltiga kvitton (sökning, reservation, bokning) med `previous_receipt_hash` var och en länkad till den föregående. |
| `04_resigned_receipt.json` | Samma kvitto manipulerat och sedan omsignerat av en angripare, med angriparens egen publika nyckel inbäddad. Verifieras mot nyckeln i kvittot. Misslyckas mot utfärdarens nyckel. |

Exempelfilerna signerar nyttolastens kanoniska JCS-byte direkt med Ed25519.
SHA-256 används fortfarande för innehållsdigestar och länkar i kvittokedjan, men inte som en
extra förhashning före signering.

## Verifiera exemplen

I `18-signed-receipts.ipynb`, kör Setup och avsnitt 1 till 3 först.
Avsnitt 3 definierar `verify_chain`; enbart avsnitt 1 och 2 räcker inte.
Kör sedan följande block i en ny cell, med notebookens arbetskatalog
inställd på `18-securing-ai-agents/code_samples`. Sökvägarna till exempelfilerna nedan är relativa
till den katalogen.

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

### Kontrollera exemplet utan Jupyter

Installera lektionsberoendena från repositoryts rotkatalog och kör:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

De här testerna kör notebookens Python-exempel och exakt README-blocket
ovan. De kontrollerar också att verifierarna avvisar manipulerade kvitton och nycklar som inte är fastlåsta. Testerna hoppar över notebookens
verifierare. Testerna hoppar över notebookens `%pip` setup-cell eftersom beroendena
installeras separat. De ändrar inte notebooken eller exempelfilerna.

## Så här genererades de

Exempelfilerna använder samma kodväg som notebooken, med en fast signeringsnyckel
och fasta tidsstämplar för reproducerbarhet på bytenivå. Så här genererar du dem på nytt:

```bash
python3 generate_fixtures.py
```

(Skriptet finns på `generate_fixtures.py` i den här katalogen.)

`../test_signed_receipts.py` kontrollerar allt detta automatiskt: det kör
notebookens kod, verifierar de här fyra exempelfilerna med notebookens
`verify_receipt` och `verify_chain`, och bekräftar att en ny generering av
exempelfilerna ger identiska byte. Från `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Vad studenter lär sig av att granska rå JSON

Att läsa kvittoformatet i rå form ger en intuition som cellerna i notebooken
inte alltid förmedlar. Studenter som skummar JSON ser ofta följande:

1. Signaturen är en ogenomskinlig base64url-sträng, men alla andra fält är vanlig
   läsbar JSON. Signaturen krypterar inte innehållet; den intygar det.
2. Den `public_key` är inbäddad i kvittot, vilket gör filen
   självförsörjande, men det är inte den en revisor verifierar mot. Jämför
   `02_tampered_receipt.json` med `04_resigned_receipt.json`: båda ändrades
   efter signeringen, men den andra signerades om med angriparens
   egen nyckel, så den verifieras mot nyckeln den innehåller. Den inbäddade nyckeln
   visar att filen är internt konsekvent. Endast en nyckel som hämtats
   från en annan källa visar vem som utfärdade den.
3. Att ändra ett enda tecken i något fält utanför `signature`, och sedan
   jämföra den här filen på nytt med `02_tampered_receipt.json`, gör mekanismen på
   bytenivå konkret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->