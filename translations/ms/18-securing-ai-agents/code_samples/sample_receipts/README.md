# Contoh Fail Resit

Empat fail resit yang dijana terlebih dahulu untuk diperiksa tanpa menjalankan buku nota.

| Fail | Perihal |
|---|---|
| `01_valid_receipt.json` | Resit bertandatangan yang sah untuk `lookup_flights` Pengesahan mengembalikan True. |
| `02_tampered_receipt.json` | Resit yang sama dengan satu medan diubah suai selepas ditandatangani. Pengesahan mengembalikan False. |
| `03_chain_three_receipts.json` | Rantaian tiga resit yang sah (carian, tahan, tempah) dengan `previous_receipt_hash` setiap satunya dipautkan kepada resit sebelumnya. |
| `04_resigned_receipt.json` | Resit yang sama, diusik kemudian ditandatangani semula oleh penyerang, dengan kunci awam penyerang sendiri disematkan di dalamnya. Lulus pengesahan menggunakan kunci di dalamnya. Gagal menggunakan kunci pengeluar. |

Fixture ini menandatangani bait JCS kanonik bagi muatan secara langsung menggunakan Ed25519.
SHA-256 masih digunakan untuk digest kandungan dan pautan rantaian resit, bukan sebagai
prapencincangan tambahan sebelum penandatanganan.

## Mengesahkan sampel

Dalam `18-signed-receipts.ipynb`, jalankan Setup dan Sections 1 hingga 3 terlebih dahulu.
Bahagian 3 mentakrifkan `verify_chain`; Sections 1 dan 2 sahaja tidak mencukupi.
Kemudian jalankan blok berikut dalam sel baharu, dengan direktori kerja buku nota
ditetapkan kepada `18-securing-ai-agents/code_samples`. Laluan fixture di bawah adalah relatif
kepada direktori tersebut.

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

### Menyemak contoh tanpa Jupyter

Dari akar repositori, pasang kebergantungan pengajaran dan jalankan:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Ujian ini menjalankan contoh Python dalam buku nota dan blok README yang tepat
di atas. Ujian ini juga menyemak bahawa pengusikan dan kunci yang tidak dipinkan ditolak oleh
pengesah. Ujian ini melangkau sel `%pip` persediaan buku nota kerana kebergantungan
dipasang secara berasingan. Ujian ini tidak mengubah buku nota atau fixture.

## Cara fixture ini dijana

Fixture ini menggunakan laluan kod yang sama seperti buku nota, dengan satu kunci penandatanganan tetap
dan cap masa tetap untuk kebolehulangan bait. Untuk menjana semula:

```bash
python3 generate_fixtures.py
```

(Skrip terletak di `generate_fixtures.py` dalam direktori ini.)

`../test_signed_receipts.py` menyemak semua ini secara automatik: ia menjalankan kod
buku nota, mengesahkan empat fixture ini menggunakan
`verify_receipt` buku nota dan `verify_chain`, serta mengesahkan bahawa penjanaan semula
fixture menghasilkan bait yang sama. Dari `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Perkara yang dipelajari pelajar dengan memeriksa JSON mentah

Membaca format resit mentah membina pemahaman yang tidak selalu diberikan oleh sel-sel
dalam buku nota. Pelajar yang meneliti JSON sering menyedari bahawa:

1. Tandatangan ialah rentetan base64url legap, tetapi setiap medan lain ialah JSON
   yang boleh dibaca. Tandatangan tidak menyulitkan kandungan; tandatangan mengesahkannya.
2. Kunci `public_key` disematkan di dalam resit, menjadikan fail itu
   serba lengkap tetapi bukan kunci yang digunakan juruaudit untuk pengesahan. Bandingkan
   `02_tampered_receipt.json` dengan `04_resigned_receipt.json`: kedua-duanya telah
   diubah selepas ditandatangani, tetapi yang kedua ditandatangani semula menggunakan
   kunci penyerang sendiri, maka ia lulus pengesahan menggunakan kunci yang dibawanya. Kunci terbenam
   memberitahu anda bahawa fail itu konsisten secara dalaman. Hanya kunci yang diperoleh
   dari tempat lain memberitahu anda siapa yang mengeluarkannya.
3. Mengubah satu aksara dalam mana-mana medan di luar `signature`, kemudian
   membandingkan semula fail ini dengan `02_tampered_receipt.json`, menjadikan mekanisme peringkat bait
   lebih nyata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->