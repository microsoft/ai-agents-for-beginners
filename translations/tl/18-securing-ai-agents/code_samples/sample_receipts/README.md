# Mga Halimbawang Fixture ng Resibo

Apat na paunang binuong file ng resibo para masuri nang hindi pinapatakbo ang notebook.

| File | Ano ito |
|---|---|
| `01_valid_receipt.json` | Isang wastong nilagdaang resibo para sa isang `lookup_flights` tawag sa tool. Nagbabalik ng True ang beripikasyon. |
| `02_tampered_receipt.json` | Ang parehong resibo na may isang binagong field pagkatapos lagdaan. Nagbabalik ng False ang beripikasyon. |
| `03_chain_three_receipts.json` | Isang hanay ng tatlong wastong resibo (search, hold, book) na may `previous_receipt_hash` bawat isa ay naka-link sa nauna rito. |
| `04_resigned_receipt.json` | Ang parehong resibo na pinakialaman at muling nilagdaan ng isang attacker, na may nakapaloob na sarili nitong pampublikong key. Nagiging beripikado gamit ang key na nasa loob nito. Nabibigo naman gamit ang key ng nag-isyu. |

Direktang nilalagdaan ng mga fixture ang canonical JCS bytes ng payload gamit ang Ed25519.
Patuloy na ginagamit ang SHA-256 para sa mga digest ng nilalaman at mga link sa hanay ng mga resibo, hindi bilang
karagdagang paunang pagha-hash bago lagdaan.

## Pagberipika sa mga sample

Sa `18-signed-receipts.ipynb`, patakbuhin muna ang Setup at Sections 1 hanggang 3.
Tinutukoy ng Section 3 ang `verify_chain`; hindi sapat ang Sections 1 at 2 lamang.
Pagkatapos, patakbuhin ang sumusunod na block sa bagong cell, nang nakatakda ang gumaganang direktoryo ng notebook
sa `18-securing-ai-agents/code_samples`. Kaugnay ng direktoryong iyon ang mga path ng fixture sa ibaba
.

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

### Pagsusuri sa halimbawa nang walang Jupyter

Mula sa ugat ng repository, i-install ang mga dependency ng aralin at patakbuhin ang:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Isinasagawa ng mga test na ito ang mga halimbawa ng Python sa notebook at ang eksaktong block mula sa README
sa itaas. Sinusuri rin ng mga ito na tinatanggihan ng mga verifier ang mga pinakialamang file at mga hindi naka-pin na key. Nilalaktawan ng mga test ang
cell ng setup ng notebook dahil `%pip` hiwalay na ini-install ang mga dependency. Hindi binabago ng mga ito ang notebook o mga fixture.
Hindi binabago ng mga ito ang notebook o mga fixture.

## Paano ginawa ang mga ito

Ginagamit ng mga fixture ang kaparehong landas ng code gaya ng notebook, gamit ang isang nakapirming signing key
at mga nakapirming timestamp para maging reproduktibo ang mga byte. Para muling buuin:

```bash
python3 generate_fixtures.py
```

(Nasa `generate_fixtures.py` ang script sa direktoryong ito.)

`../test_signed_receipts.py` awtomatikong sinusuri ang lahat ng ito: pinapatakbo nito ang
code ng notebook, bini-verify ang apat na fixture na ito gamit ang
`verify_receipt` at `verify_chain`, at kinukumpirmang magkapareho ang mga byte kapag muling binuo ang
mga fixture. Mula sa `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Mga natututuhan ng mga estudyante sa pagsisiyasat sa hilaw na JSON

Nagbibigay ng pagkaunawa ang pagbasa sa hilaw na format ng resibo na hindi palaging naibibigay ng mga cell sa notebook
. Madalas mapansin ng mga estudyanteng mabilis sumilip sa JSON ang mga sumusunod:

1. Malabong basahin na base64url string ang lagda, pero karaniwang nababasang JSON ang lahat ng iba pang field.
   Hindi ini-encrypt ng lagda ang nilalaman; pinatutunayan nito ang pagiging tunay nito.
2. Ang `public_key` ay nakapaloob sa resibo, kaya kumpleto na sa sarili nito ang file
   ngunit hindi ito ang ginagamit ng auditor sa pag-verify. Ihambing ang
   `02_tampered_receipt.json` sa `04_resigned_receipt.json`: parehong binago ang mga ito pagkatapos lagdaan, pero muling nilagdaan ang pangalawa gamit ang sariling key ng attacker, kaya nagiging beripikado ito gamit ang key na taglay nito.
   kaya nagiging beripikado ito gamit ang key na taglay nito.
   Ipinapakita ng nakapaloob na key na panloob na magkakatugma ang file.
   Ang key lamang na nakuha
   sa ibang pinagmulan ang makapagsasabi kung sino ang nag-isyu nito.
3. Ang pagbabago sa iisang character ng anumang field sa labas ng `signature`, pagkatapos ay
   muling paghahambing sa file na ito sa `02_tampered_receipt.json`, ginagawang kongkreto ang
   mekanismo sa antas ng byte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->