# Esimerkkikuittitiedostot

Neljä valmiiksi luotua kuittitiedostoa tarkasteltavaksi ilman muistikirjan suorittamista.

| Tiedosto | Kuvaus |
|---|---|
| `01_valid_receipt.json` | Kelvollinen allekirjoitettu kuitti `lookup_flights` -työkalukutsulle. Vahvistus palauttaa arvon True. |
| `02_tampered_receipt.json` | Sama kuitti, jonka yhtä kenttää on muutettu allekirjoittamisen jälkeen. Vahvistus palauttaa arvon False. |
| `03_chain_three_receipts.json` | Kolmen kelvollisen kuitin ketju (search, hold, book) niin, että `previous_receipt_hash` kukin linkittyy edelliseen. |
| `04_resigned_receipt.json` | Sama kuitti peukaloituna ja sen jälkeen hyökkääjän uudelleen allekirjoittamana; siihen on upotettu hyökkääjän oma julkinen avain. Vahvistus onnistuu sen sisältämää avainta vasten. Vahvistus epäonnistuu myöntäjän avainta vasten. |

Mallitiedostot allekirjoittavat hyötykuorman kanoniset JCS-tavut suoraan Ed25519:llä.
SHA-256:ta käytetään edelleen sisällön tiivisteisiin ja kuittiketjun linkkeihin, ei
ylimääräisenä esitiivisteenä ennen allekirjoittamista.

## Näytteiden vahvistaminen

Tiedostossa `18-signed-receipts.ipynb`, suorita ensin Setup ja osiot 1–3.
Osiossa 3 määritellään `verify_chain`; pelkät osiot 1 ja 2 eivät riitä.
Suorita sitten seuraava lohko uudessa solussa niin, että muistikirjan työhakemistoksi
on asetettu `18-securing-ai-agents/code_samples`. Alla olevat mallitiedostopolut ovat suhteellisia
tähän hakemistoon.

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

### Esimerkin tarkistaminen ilman Jupyteria

Asenna oppitunnin riippuvuudet repositorion juuresta ja suorita:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Nämä testit suorittavat muistikirjan Python-esimerkit ja täsmälleen yllä olevan README-lohkon.
Ne tarkistavat myös, että vahvistimet hylkäävät peukaloinnin ja avaimet, joita ei ole kiinnitetty.
Testit ohittavat muistikirjan `%pip` asennussolun, koska riippuvuudet
asennetaan erikseen. Ne eivät muuta muistikirjaa tai mallitiedostoja.

## Näin nämä luotiin

Mallitiedostoissa käytetään samaa koodipolkua kuin muistikirjassa, yhtä kiinteää allekirjoitusavainta
ja kiinteitä aikaleimoja tavuntarkan toistettavuuden varmistamiseksi. Luo uudelleen näin:

```bash
python3 generate_fixtures.py
```

(Skripti on osoitteessa `generate_fixtures.py` tässä hakemistossa.)

`../test_signed_receipts.py` tarkistaa kaiken tämän automaattisesti: se suorittaa
muistikirjan koodin ja vahvistaa nämä neljä mallitiedostoa muistikirjan
`verify_receipt` ja `verify_chain`avulla. Lisäksi se varmistaa, että uudelleen luoduissa
mallitiedostoissa on identtiset tavut. Suorita komento hakemistosta `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Mitä opiskelijat oppivat raakaa JSONia tarkastelemalla

Raakamuotoisen kuitin lukeminen auttaa hahmottamaan asioita, joita muistikirjan solut
eivät aina tuo esiin. JSONia silmäilevät opiskelijat huomaavat usein:

1. Allekirjoitus on läpinäkymätön base64url-merkkijono, mutta kaikki muut kentät ovat tavallista
   luettavaa JSONia. Allekirjoitus ei salaa sisältöä, vaan todistaa sen aitouden.
2. Kenttä `public_key` on upotettu kuittiin, mikä tekee tiedostosta
   Vertaa
   `02_tampered_receipt.json` arvoon `04_resigned_receipt.json`: molempia
   muutettiin allekirjoittamisen jälkeen, mutta toinen allekirjoitettiin uudelleen hyökkääjän
   omalla avaimella, joten se vahvistuu sen kantamaa avainta vasten. Upotettu avain
   kertoo, että tiedosto on sisäisesti johdonmukainen. Vain muualta saatu avain
   kertoo, kuka sen myönsi.
3. Yhden merkin muuttaminen missä tahansa kentässä lukuun ottamatta `signature`, ja tämän tiedoston vertaaminen uudelleen tiedostoon
   tiedostoon `02_tampered_receipt.json`tekee
   tavutason mekanismin konkreettiseksi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->