# Eksempelfiler med kvitteringer

Fire færdiggenererede kvitteringsfiler, som kan inspiceres uden at køre notesbogen.

| Fil | Hvad den er |
|---|---|
| `01_valid_receipt.json` | En gyldig signeret kvittering for et `lookup_flights` værktøjskald. Verifikationen returnerer True. |
| `02_tampered_receipt.json` | Den samme kvittering med ét felt ændret efter signeringen. Verifikationen returnerer False. |
| `03_chain_three_receipts.json` | En kæde af tre gyldige kvitteringer (search, hold, book) med `previous_receipt_hash` der hver især linker til den foregående. |
| `04_resigned_receipt.json` | Den samme kvittering manipuleret og derefter signeret igen af en angriber, med angriberens egen offentlige nøgle indlejret. Verificeres med nøglen i kvitteringen. Fejler med udstederens nøgle. |

Fixture-filerne signerer payloadens kanoniske JCS-bytes direkte med Ed25519.
SHA-256 bruges fortsat til indholdsdigester og links i kvitteringskæden, ikke som en
ekstra forudgående hashning før signering.

## Verificering af eksemplerne

I `18-signed-receipts.ipynb`, kør først Setup og afsnit 1 til 3.
Afsnit 3 definerer `verify_chain`; afsnit 1 og 2 alene er ikke nok.
Kør derefter følgende blok i en ny celle, med notesbogens arbejdsmappe
indstillet til `18-securing-ai-agents/code_samples`. Fixture-stierne nedenfor er relative
til den mappe.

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

### Sådan kontrollerer du eksemplet uden Jupyter

Installér lektionens afhængigheder fra roden af repository'et, og kør:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Disse tests kører notesbogens Python-eksempler og den præcise README-blok
ovenfor. De kontrollerer også, at verificeringsfunktionerne afviser manipulation og nøgler, der ikke er fastlåst.
Testene springer notesbogens `%pip` opsætningscelle over, fordi afhængighederne
installeres separat. De ændrer ikke notesbogen eller fixture-filerne.

## Sådan blev de genereret

Fixture-filerne bruger samme kodevej som notesbogen, med én fast signeringsnøgle
og faste tidsstempler for reproducerbarhed på byteniveau. Sådan regenereres de:

```bash
python3 generate_fixtures.py
```

(Scriptet findes på `generate_fixtures.py` i denne mappe.)

`../test_signed_receipts.py` kontrollerer automatisk alt dette: det kører
notesbogens kode, verificerer disse fire fixture-filer med notesbogens
`verify_receipt` og `verify_chain`, og bekræfter, at regenerering af
fixture-filerne giver identiske bytes. Fra `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Hvad de studerende lærer ved at inspicere rå JSON

Ved at læse det rå kvitteringsformat får man en fornemmelse, som cellerne i notesbogen
ikke altid giver. Studerende, der skimmer JSON'en, lægger ofte mærke til:

1. Signaturen er en uigennemsigtig base64url-streng, men alle andre felter er almindelig
   læsbar JSON. Signaturen krypterer ikke indholdet; den attesterer det.
2. Den `public_key` er indlejret i kvitteringen, hvilket gør filen
   selvstændig, men det er ikke den nøgle, en revisor verificerer mod. Sammenlign
   `02_tampered_receipt.json` med `04_resigned_receipt.json`: begge blev
   ændret efter signeringen, men den anden blev signeret igen med angriberens
   egen nøgle, så den verificeres med den nøgle, den indeholder. Den indlejrede nøgle
   viser, at filen er internt konsistent. Kun en nøgle, der er indhentet
   et andet sted, fortæller dig, hvem der har udstedt den.
3. Hvis du ændrer et enkelt tegn i et felt uden for `signature`, og derefter
   sammenligner denne fil igen med `02_tampered_receipt.json`, bliver mekanismen på
   byteniveau konkret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->