# Näidiskviitungite failid

Neli eelgenereeritud kviitungifaili, mida saab uurida märkmikku käivitamata.

| Fail | Sisu |
|---|---|
| `01_valid_receipt.json` | Kehtiv allkirjastatud kviitung ühe `lookup_flights` tööriistakutse jaoks. Kontrollimine tagastab True. |
| `02_tampered_receipt.json` | Sama kviitung, mille üht välja muudeti pärast allkirjastamist. Kontrollimine tagastab False. |
| `03_chain_three_receipts.json` | Kolmest kehtivast kviitungist koosnev ahel (otsing, hoidmine, broneerimine) koos `previous_receipt_hash` igaüks viitab eelmisele. |
| `04_resigned_receipt.json` | Sama kviitung, mida muudeti ja seejärel ründaja poolt uuesti allkirjastati ning millesse lisati ründaja enda avalik võti. Kontrollimine õnnestub selles sisalduva võtmega, kuid ebaõnnestub väljastaja võtmega. |

Fixture-failid allkirjastavad koormuse kanoonilised JCS-baidid otse Ed25519-ga.
SHA-256 kasutatakse endiselt sisu räside ja kviitungiahela viidete jaoks, mitte
täiendava eelräsi arvutamiseks enne allkirjastamist.

## Näidiste kontrollimine

Märkmikus `18-signed-receipts.ipynb`, käivita esmalt Setup ja jaotised 1 kuni 3.
Jaotises 3 määratletakse `verify_chain`; ainult jaotistest 1 ja 2 ei piisa.
Seejärel käivita järgmine plokk uues lahtris, nii et märkmiku töökataloog oleks
määratud väärtuseks `18-securing-ai-agents/code_samples`. Allolevad fixture-failide teed on suhtelised
selle kataloogi suhtes.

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

### Näite kontrollimine Jupyterita

Käivita hoidla juurkataloogist õppetunni sõltuvuste installimine ja käivita:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Need testid käivitavad märkmiku Pythoni näited ja täpselt ülaltoodud README-ploki.
Samuti kontrollivad need, et kontrollijad lükkavad võltsimise ja kinnitamata võtmed tagasi.
Testid jätavad märkmiku `%pip` seadistuslahtri vahele, sest sõltuvused
installitakse eraldi. Need ei muuda märkmikku ega fixture-faile.

## Kuidas need genereeriti

Fixture-failid kasutavad märkmikuga sama kooditeed, üht kindlat allkirjastamisvõtit
ja fikseeritud ajatempleid baitide tasemel reprodutseeritavuse tagamiseks. Uuesti genereerimiseks:

```bash
python3 generate_fixtures.py
```

(Skript asub `generate_fixtures.py` selles kataloogis.)

`../test_signed_receipts.py` kontrollib seda kõike automaatselt: käivitab
märkmiku koodi, kontrollib neid nelja fixture-faili märkmiku
`verify_receipt` ja `verify_chain`abil ning kinnitab, et fixture-failide uuesti genereerimine annab identsed baidid.
Asukohast `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Mida õpilased toor-JSON-i uurides õpivad

Toorkviitungi vormingu lugemine aitab kujundada arusaama, mida märkmiku lahtrid
alati ei paku. Õpilased, kes JSON-i põgusalt sirvivad, märkavad sageli järgmist:

1. Allkiri on läbipaistmatu base64url-string, kuid kõik muud väljad on lihtloetav
   JSON. Allkiri ei krüpti sisu, vaid tõendab selle autentsust.
2. Võti `public_key` on kviitungisse manustatud, mis muudab faili
   iseseisvaks, kuid audiitor ei kontrolli selle alusel. Võrdle
   `02_tampered_receipt.json` failiga `04_resigned_receipt.json`: mõlemat
   muudeti pärast allkirjastamist, kuid teine allkirjastati uuesti ründaja
   enda võtmega, seega saab seda kontrollida võtmega, mida see sisaldab. Manustatud võti
   näitab, et fail on sisemiselt kooskõlaline. Ainult mujalt hangitud võti
   ütleb, kes selle väljastas.
3. Üheainsa märgi muutmine mis tahes väljal väljaspool `signature`, seejärel
   selle faili uuesti võrdlemine failiga `02_tampered_receipt.json`, muudab
   baiditaseme mehhanismi käegakatsutavaks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->