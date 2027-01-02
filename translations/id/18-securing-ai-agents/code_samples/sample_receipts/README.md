# Contoh Fixture Tanda Terima

Empat berkas tanda terima yang telah dibuat sebelumnya untuk diperiksa tanpa menjalankan notebook.

| Berkas | Deskripsi |
|---|---|
| `01_valid_receipt.json` | Tanda terima bertanda tangan yang valid untuk sebuah `lookup_flights` panggilan tool. Verifikasi menghasilkan True. |
| `02_tampered_receipt.json` | Tanda terima yang sama dengan satu bidang diubah setelah penandatanganan. Verifikasi menghasilkan False. |
| `03_chain_three_receipts.json` | Rangkaian tiga tanda terima valid (search, hold, book) dengan `previous_receipt_hash` masing-masing tertaut ke tanda terima sebelumnya. |
| `04_resigned_receipt.json` | Tanda terima yang sama dirusak lalu ditandatangani ulang oleh penyerang, dengan kunci publik penyerang disematkan. Terverifikasi dengan kunci di dalamnya. Gagal diverifikasi dengan kunci penerbit. |

Fixture ini menandatangani langsung byte JCS kanonis dari payload dengan Ed25519.
SHA-256 tetap digunakan untuk digest konten dan tautan rantai tanda terima, bukan sebagai
hash awal tambahan sebelum penandatanganan.

## Memverifikasi sampel

Di `18-signed-receipts.ipynb`, jalankan Setup dan Sections 1 hingga 3 terlebih dahulu.
Bagian 3 mendefinisikan `verify_chain`; Bagian 1 dan 2 saja belum cukup.
Kemudian jalankan blok berikut dalam sel baru, dengan direktori kerja notebook
diatur ke `18-securing-ai-agents/code_samples`. Jalur fixture di bawah ini relatif
terhadap direktori tersebut.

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

### Memeriksa contoh tanpa Jupyter

Dari root repositori, instal dependensi pelajaran lalu jalankan:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Pengujian ini menjalankan contoh Python notebook dan blok README yang persis
di atas. Pengujian ini juga memeriksa bahwa manipulasi dan kunci yang tidak dipatok ditolak oleh
verifikator. Pengujian melewati sel `%pip` penyiapan karena dependensi
dipasang secara terpisah. Pengujian ini tidak mengubah notebook atau fixture.

## Cara pembuatan berkas ini

Fixture menggunakan jalur kode yang sama dengan notebook, dengan satu kunci penandatanganan tetap
dan stempel waktu tetap agar byte yang dihasilkan dapat direproduksi. Untuk membuatnya ulang:

```bash
python3 generate_fixtures.py
```

(Skrip berada di `generate_fixtures.py` dalam direktori ini.)

`../test_signed_receipts.py` memeriksa semua ini secara otomatis: skrip menjalankan kode
notebook, memverifikasi keempat fixture ini dengan
`verify_receipt` dan `verify_chain`, serta memastikan bahwa pembuatan ulang
fixture menghasilkan byte yang identik. Dari `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Hal yang dipelajari siswa dengan memeriksa JSON mentah

Membaca format tanda terima mentah membantu membangun intuisi yang tidak selalu
diperoleh dari sel-sel notebook. Siswa yang membaca sekilas JSON sering menyadari:

1. Tanda tangan berupa string base64url buram, tetapi setiap bidang lainnya adalah JSON yang
   dapat dibaca. Tanda tangan tidak mengenkripsi konten; tanda tangan membuktikannya.
2. Kunci publik `public_key` disematkan dalam tanda terima, sehingga berkas tersebut
   mandiri, tetapi bukan kunci yang digunakan auditor untuk memverifikasi. Bandingkan
   `02_tampered_receipt.json` dengan `04_resigned_receipt.json`: keduanya
   diubah setelah penandatanganan, tetapi yang kedua ditandatangani ulang dengan
   kunci milik penyerang sendiri, sehingga terverifikasi dengan kunci yang dibawanya. Kunci yang disematkan
   memberi tahu Anda bahwa berkas tersebut konsisten secara internal. Hanya kunci yang diperoleh
   dari tempat lain yang memberi tahu Anda siapa penerbitnya.
3. Mengubah satu karakter dari bidang apa pun di luar `signature`, lalu
   membandingkan kembali berkas ini dengan `02_tampered_receipt.json`, membuat
   mekanisme tingkat byte menjadi konkret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->