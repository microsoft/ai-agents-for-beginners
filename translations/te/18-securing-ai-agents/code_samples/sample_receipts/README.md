# నమూనా రసీదు ఫిక్చర్లు

నోట్‌బుక్‌ను అమలు చేయకుండానే పరిశీలించడానికి ముందుగానే రూపొందించిన నాలుగు రసీదు ఫైళ్లు.

| ఫైల్ | దాని వివరణ |
|---|---|
| `01_valid_receipt.json` | ఒక `lookup_flights` టూల్ కాల్ కోసం చెల్లుబాటు అయ్యే సంతకం చేసిన రసీదు. ధృవీకరణ Trueని తిరిగి ఇస్తుంది. |
| `02_tampered_receipt.json` | సంతకం చేసిన తర్వాత ఒక ఫీల్డ్‌ను మార్చిన అదే రసీదు. ధృవీకరణ Falseని తిరిగి ఇస్తుంది. |
| `03_chain_three_receipts.json` | మూడు చెల్లుబాటు అయ్యే రసీదుల గొలుసు (search, hold, book) తో `previous_receipt_hash` ప్రతి దానినీ మునుపటి దానితో అనుసంధానిస్తూ. |
| `04_resigned_receipt.json` | దాడి చేసిన వ్యక్తి మార్చి, ఆపై మళ్లీ సంతకం చేసిన అదే రసీదు; దాడి చేసిన వ్యక్తి సొంత పబ్లిక్ కీ కూడా అందులో పొందుపరిచి ఉంటుంది. దానిలోని కీతో ధృవీకరణ అవుతుంది. జారీదారుడి కీతో ధృవీకరణ విఫలమవుతుంది. |

ఫిక్చర్లలోని పేలోడ్ యొక్క ప్రామాణిక JCS బైట్‌లపై నేరుగా Ed25519తో సంతకం చేస్తారు.
కంటెంట్ డైజెస్ట్‌లు, రసీదు-గొలుసు లింక్‌ల కోసం SHA-256 ఇప్పటికీ ఉపయోగంలో ఉంది; అయితే సంతకం చేయడానికి ముందు చేసే
అదనపు ప్రీ-హాష్‌గా కాదు.

## నమూనాలను ధృవీకరించడం

ఈ `18-signed-receipts.ipynb`లో, ముందుగా Setup మరియు Sections 1 నుండి 3 వరకు అమలు చేయండి.
Section 3 నిర్వచిస్తుంది `verify_chain`; Sections 1 మరియు 2 మాత్రమే సరిపోవు.
ఆపై, నోట్‌బుక్ పని చేసే డైరెక్టరీని
కు సెట్ చేసి `18-securing-ai-agents/code_samples`. దిగువ ఫిక్చర్ మార్గాలు ఆ డైరెక్టరీకి సాపేక్షంగా ఉంటాయి.
ఆ డైరెక్టరీకి.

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

### Jupyter లేకుండా ఉదాహరణను తనిఖీ చేయడం

రిపాజిటరీ మూలం నుండి, పాఠానికి అవసరమైన డిపెండెన్సీలను ఇన్‌స్టాల్ చేసి, ఈ ఆదేశాన్ని అమలు చేయండి:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

ఈ పరీక్షలు నోట్‌బుక్‌లోని Python ఉదాహరణలను, పైన ఉన్న ఖచ్చితమైన README బ్లాక్‌ను అమలు చేస్తాయి.
అలాగే, మార్పులు చేసిన రసీదులు, పిన్ చేయని కీలు తిరస్కరించబడుతున్నాయో లేదో కూడా తనిఖీ చేస్తాయి.
ధృవీకరణ సాధనాలు. ఈ పరీక్షలు నోట్‌బుక్‌లోని `%pip` సెటప్ సెల్‌ను దాటవేస్తాయి, ఎందుకంటే డిపెండెన్సీలు
వేరుగా ఇన్‌స్టాల్ చేయబడతాయి. అవి నోట్‌బుక్‌ను లేదా ఫిక్చర్లను మార్చవు.

## వీటిని ఎలా రూపొందించారు

ఫిక్చర్ల కోసం నోట్‌బుక్‌లో ఉన్న అదే కోడ్ మార్గాన్ని ఉపయోగించారు; బైట్‌ల పునరుత్పాదకత కోసం ఒక స్థిర సంతకం కీని, స్థిర టైమ్‌స్టాంప్‌లను ఉపయోగించారు. మళ్లీ రూపొందించడానికి:
రిపాజిటరీ మూలం నుండి, పాఠానికి అవసరమైన డిపెండెన్సీలను ఇన్‌స్టాల్ చేసి, ఈ ఆదేశాన్ని అమలు చేయండి:

```bash
python3 generate_fixtures.py
```

(స్క్రిప్ట్ ఈ చోట ఉంది `generate_fixtures.py` ఈ డైరెక్టరీలో.)

`../test_signed_receipts.py` ఇవన్నీ ఆటోమేటిక్‌గా తనిఖీ చేస్తుంది: ఇది
నోట్‌బుక్ కోడ్‌ను అమలు చేసి, ఈ నాలుగు ఫిక్చర్లను నోట్‌బుక్‌లోని దానితో ధృవీకరిస్తుంది
`verify_receipt` మరియు `verify_chain`, అలాగే
ఫిక్చర్లను మళ్లీ రూపొందించినప్పుడు ఒకేలా ఉండే బైట్‌లు వస్తాయని నిర్ధారిస్తుంది. ఇక్కడి నుండి `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## ముడి JSONను పరిశీలించడం ద్వారా విద్యార్థులు నేర్చుకునేవి

ముడి రసీదు ఫార్మాట్‌ను చదవడం వల్ల, నోట్‌బుక్‌లోని సెల్‌లు ఎల్లప్పుడూ అందించని అవగాహన ఏర్పడుతుంది.
JSONను పైపైన చూసే విద్యార్థులు తరచుగా గమనించేవి:

1. సంతకం అర్థంకాని base64url స్ట్రింగ్‌గా ఉంటుంది, కానీ మిగతా ప్రతి ఫీల్డ్ చదవగలిగే
   JSON. సంతకం కంటెంట్‌ను గుప్తీకరించదు; దానికి ప్రామాణికతను నిర్ధారిస్తుంది.
2. ఆ `public_key` రసీదులో పొందుపరిచి ఉంటుంది. దీనివల్ల ఫైల్ స్వయం-సంపూర్ణమవుతుంది, కానీ ఆడిటర్ ధృవీకరించే కీ మాత్రం ఇది కాదు. దీనిని
   దీనితో పోల్చండి
   `02_tampered_receipt.json` తో `04_resigned_receipt.json`: రెండింటినీ
   సంతకం చేసిన తర్వాత మార్చారు, కానీ రెండోదానికి దాడి చేసిన వ్యక్తి సొంత కీతో
   మళ్లీ సంతకం చేశారు; అందువల్ల అది తనలో ఉన్న కీతో ధృవీకరణ అవుతుంది. పొందుపరిచిన కీ
   ఫైల్ అంతర్గతంగా స్థిరంగా ఉందని చెబుతుంది. వేరే చోటు నుండి పొందిన కీ మాత్రమే
   దాన్ని ఎవరు జారీ చేశారో చెబుతుంది.
3. దీనికి వెలుపల ఉన్న ఏదైనా ఫీల్డ్‌లోని ఒక్క అక్షరాన్ని మార్చి `signature`, ఆపై
   ఈ ఫైల్‌ను మళ్లీ దీనితో పోల్చడం `02_tampered_receipt.json`,
   బైట్-స్థాయి విధానాన్ని స్పష్టంగా అర్థమయ్యేలా చేస్తుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->