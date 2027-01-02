# Eksempelfiler for kvitteringer

Fire forhåndsgenererte kvitteringsfiler som kan inspiseres uten å kjøre notatboken.

| Fil | Hva det er |
|---|---|
| `01_valid_receipt.json` | En gyldig signert kvittering for et `lookup_flights` verktøykall. Verifisering returnerer True. |
| `02_tampered_receipt.json` | Den samme kvitteringen med ett felt endret etter signering. Verifisering returnerer False. |
| `03_chain_three_receipts.json` | En kjede med tre gyldige kvitteringer (søk, hold, bestill) med `previous_receipt_hash` som hver lenker til den forrige. |
| `04_resigned_receipt.json` | Den samme kvitteringen, manipulert og deretter signert på nytt av en angriper, med angriperens egen offentlige nøkkel innebygd. Verifiseres mot nøkkelen i kvitteringen. Mislykkes mot utstederens nøkkel. |

Eksempelfilene signerer nyttelastens kanoniske JCS-bytes direkte med Ed25519.
SHA-256 brukes fortsatt til innholdsdigester og lenker i kvitteringskjeden, men ikke som en
ekstra forhåndshashing før signering.

## Verifisere eksemplene

I `18-signed-receipts.ipynb`, kjør først Setup og del 1 til 3.
Del 3 definerer `verify_chain`; del 1 og 2 alene er ikke nok.
Kjør deretter følgende blokk i en ny celle, med arbeidskatalogen til notatboken
satt til `18-securing-ai-agents/code_samples`. Banene til eksempelfilene nedenfor er relative
til den katalogen.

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

### Kontrollere eksemplet uten Jupyter

Installer leksjonens avhengigheter fra rotkatalogen til repositoriet, og kjør:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Disse testene kjører Python-eksemplene i notatboken og den nøyaktige README-blokken
ovenfor. De kontrollerer også at verifikatorene avviser manipulering og nøkler som ikke er låst til en bestemt nøkkel.
Testene hopper over notatbokens `%pip` setup-celle fordi avhengighetene
installeres separat. De endrer ikke notatboken eller eksempelfilene.

## Slik ble disse generert

Eksempelfilene bruker samme kodebane som notatboken, med én fast signeringsnøkkel
og faste tidsstempler for reproduserbare bytes. Slik genererer du dem på nytt:

```bash
python3 generate_fixtures.py
```

(Skriptet ligger på `generate_fixtures.py` i denne katalogen.)

`../test_signed_receipts.py` kontrollerer alt dette automatisk: det kjører
koden i notatboken, verifiserer disse fire eksempelfilene med notatbokens
`verify_receipt` og `verify_chain`, og bekrefter at regenerering av
eksempelfilene gir identiske bytes. Fra `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Hva studenter lærer av å inspisere rå JSON

Å lese det rå kvitteringsformatet gir en intuisjon som cellene i notatboken
ikke alltid gir. Studenter som skumleser JSON, legger ofte merke til:

1. Signaturen er en uleselig base64url-streng, men alle andre felt er vanlig
   lesbar JSON. Signaturen krypterer ikke innholdet; den attesterer det.
2. Den `public_key` er innebygd i kvitteringen, noe som gjør filen
   selvstendig, men det er ikke den en revisor verifiserer mot. Sammenlign
   `02_tampered_receipt.json` med `04_resigned_receipt.json`: begge ble
   endret etter signering, men den andre ble signert på nytt med angriperens
   egen nøkkel, så den verifiseres mot nøkkelen den inneholder. Den innebygde nøkkelen
   forteller deg at filen er internt konsistent. Bare en nøkkel hentet
   et annet sted forteller deg hvem som utstedte den.
3. Å endre ett enkelt tegn i et hvilket som helst felt utenfor `signature`og deretter
   sammenligne denne filen på nytt med `02_tampered_receipt.json`, gjør
   mekanismen på bytenivå konkret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->