[Tonton video pelajaran: Mengamankan Agen AI dengan Tanda Terima Kriptografis](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video pelajaran dan gambar mini akan ditambahkan oleh tim konten Microsoft setelah penggabungan, mengikuti pola pelajaran 14 / 15.)_

# Mengamankan Agen AI dengan Tanda Terima Kriptografis

## Pendahuluan

Pelajaran ini akan membahas:

- Mengapa jejak audit untuk agen AI penting bagi kepatuhan, proses debug, dan kepercayaan.
- Apa itu tanda terima kriptografis dan perbedaannya dengan baris log tanpa tanda tangan.
- Cara membuat tanda terima bertanda tangan untuk pemanggilan alat oleh agen menggunakan Python biasa.
- Cara memverifikasi tanda terima secara luring dan mendeteksi manipulasi.
- Cara merangkai tanda terima agar penghapusan atau pengurutan ulang salah satunya memutus rantai.
- Apa yang dibuktikan tanda terima dan apa yang secara tegas tidak dibuktikannya.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Mengidentifikasi mode kegagalan yang mendorong penggunaan provenans kriptografis untuk tindakan agen.
- Membuat tanda terima dengan tanda tangan Ed25519 atas payload JSON kanonis.
- Memverifikasi tanda terima secara independen hanya dengan menggunakan kunci publik penanda tangan.
- Mendeteksi manipulasi dengan menjalankan ulang verifikasi pada tanda terima yang telah diubah.
- Membangun rangkaian tanda terima yang dirangkai dengan hash dan menjelaskan alasan pentingnya rantai tersebut.
- Mengenali batas antara hal yang dibuktikan tanda terima (atribusi, integritas, pengurutan) dan hal yang tidak dibuktikannya (kebenaran tindakan, validitas kebijakan).

## Masalahnya: Jejak Audit Agen Anda

Bayangkan Anda telah menerapkan agen AI untuk Contoso Travel. Agen tersebut membaca permintaan pelanggan, memanggil API penerbangan untuk mencari opsi, lalu memesan kursi atas nama pelanggan. Kuartal lalu, agen memproses 50.000 pemesanan.

Hari ini seorang auditor datang. Mereka mengajukan pertanyaan sederhana: "Tunjukkan apa yang dilakukan agen Anda."

Anda menyerahkan berkas log. Auditor melihatnya dan mengajukan pertanyaan yang lebih sulit: "Bagaimana saya tahu bahwa log ini tidak diedit?"

Inilah masalah jejak audit. Saat ini, sebagian besar penerapan agen mengandalkan:

- **Log aplikasi**: yang ditulis oleh agen itu sendiri dan dapat diedit oleh siapa pun yang memiliki akses ke sistem berkas.
- **Layanan pencatatan log cloud**: yang kedap manipulasi pada tingkat platform, tetapi hanya jika auditor memercayai operator platform.
- **Log transaksi basis data**: yang cocok untuk perubahan basis data, tetapi tidak untuk pemanggilan alat sembarang.

Tak satu pun dari ini dapat menjawab pertanyaan auditor tanpa mengharuskan auditor memercayai seseorang (Anda, penyedia cloud Anda, vendor basis data Anda). Untuk penggunaan internal, kepercayaan itu sering kali dapat diterima. Untuk beban kerja yang diatur (keuangan, layanan kesehatan, apa pun yang tunduk pada EU AI Act), kepercayaan itu tidak dapat diterima.

Tanda terima kriptografis mempersempit masalah ini dengan membuat pernyataan bertanda tangan dapat diverifikasi secara
independen. Auditor tetap membutuhkan alasan di luar band untuk memercayai kunci penanda tangan dan
komponen yang menghasilkan pernyataan tersebut. Kunci yang disematkan membuktikan konsistensi internal,
bukan identitas penerbit atau penempatan penegakan.

## Apa Itu Tanda Terima Kriptografis?

Tanda terima adalah objek JSON yang mencatat tindakan agen dan ditandatangani dengan tanda tangan digital.

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

Tanda terima minimal terlihat seperti ini:

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

Ada tiga properti yang berperan:

1. **Tanda tangan**. Tanda terima ditandatangani oleh gateway agen menggunakan kunci privat Ed25519. Siapa pun yang memiliki kunci publik yang sesuai dapat memverifikasi tanda tangan secara luring. Pihak yang mengandalkan tanda terima harus menetapkan kunci tersebut atau mengambilnya dari registri tepercaya di luar tanda terima. Manipulasi pada bidang bertanda tangan mana pun akan membatalkan tanda tangan.

2. **Pengodean kanonis**. Sebelum ditandatangani, tanda terima diserialisasi menggunakan JSON Canonicalization Scheme (JCS, RFC 8785). Ini memastikan bahwa dua implementasi yang menghasilkan tanda terima logis yang sama akan menghasilkan keluaran identik byte demi byte. Tanpa kanonisasi, serializer JSON yang berbeda akan menghasilkan tanda tangan yang berbeda untuk konten yang sama.

3. **Perangkaian hash**. Bidang `previous_receipt_hash` menghubungkan setiap tanda terima dengan tanda terima sebelumnya. Menghapus atau mengurutkan ulang tanda terima akan memutus rangkaian yang disajikan. Untuk mendeteksi pemotongan atau penulisan ulang yang dikendalikan penanda tangan, diperlukan pula kepala rantai terkini yang telah ditetapkan, titik pemeriksaan yang disaksikan secara independen, atau komitmen populasi tertutup yang terautentikasi.

Secara bersama-sama, properti ini memberikan tiga jaminan:

- **Atribusi ke sebuah kunci**: kunci ini menandatangani konten ini. Identitas organisasi atau manusia memerlukan pengikatan kunci yang tepercaya.
- **Integritas**: konten tidak berubah sejak ditandatangani.
- **Pengurutan dalam rangkaian yang diverifikasi**: tanda terima ini terhubung ke tanda terima sebelumnya.

## Membuat Tanda Terima dengan Python

Anda tidak memerlukan pustaka khusus untuk membuat tanda terima. Primitif kriptografis tersedia secara luas dan logikanya hanya terdiri dari beberapa puluh baris Python.

Latihan praktik di `code_samples/18-signed-receipts.ipynb` memandu Anda melalui seluruh alur. Berkas sumber yang dikendalikan versi `code_samples/18-signed-receipts.execution-receipt.json` mencatat hash notebook, lingkungan Python, jumlah sel, dan pemeriksaan yang tepat dari eksekusi bersih terbaru tanpa mengubah keluaran tersimpan pelajaran. Ringkasan versinya:

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

Itulah seluruh alur penandatanganan. Latihan di notebook memandu Anda melalui setiap langkah.

## Memverifikasi Tanda Terima dan Mendeteksi Manipulasi

Verifikasi adalah operasi kebalikannya:

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

Fungsi ini menerima tanda terima dan kunci publik penerbit, lalu mengembalikan `True` jika tanda tangannya valid dan `False` jika tidak, termasuk saat masukan tidak terbentuk dengan benar. Tidak ada panggilan jaringan maupun layanan verifikasi: setelah memiliki kunci penerbit, verifikasi sepenuhnya dilakukan secara lokal dan luring. Namun, proses ini tetap memerlukan kunci tersebut, yang harus diperoleh dari sumber selain tanda terima itu sendiri.

Untuk melihat deteksi manipulasi beraksi, notebook memandu Anda melalui:

1. Membuat tanda terima yang valid dan memastikan bahwa tanda terima tersebut lolos verifikasi.
2. Mengubah satu byte pada bidang `tool_args_hash` .
3. Menjalankan ulang verifikasi dan melihatnya gagal.
4. Melakukan manipulasi lagi, tetapi kali ini menandatangani ulang dengan kunci yang dibuat penyerang lalu menyematkan kunci tersebut di tanda terima.

Langkah 4 patut direnungkan. Tanda terima itu konsisten secara internal: tanda tangannya asli untuk konten dan kunci yang dibawanya, sehingga tanda terima lolos verifikasi terhadap kunci yang ada di dalamnya. Tanda terima hanya gagal saat diperiksa dengan kunci asli penerbit. Langkah 2 dan 3 mendeteksi penyerang yang tidak repot menandatangani ulang; langkah 4 mendeteksi penyerang yang melakukannya.

Inilah demonstrasi praktis bahwa tanda terima kedap manipulasi: setiap perubahan pada bidang bertanda tangan merusak tanda tangan, asalkan Anda memverifikasinya dengan kunci yang tidak diberikan oleh penyerang. Objek `signature` itu sendiri berada di luar byte yang ditandatangani, sehingga kunci yang Anda gunakan untuk verifikasi harus berasal dari sumber selain tanda terima.

## Merangkai Tanda Terima untuk Agen dengan Banyak Langkah

Satu tanda terima bertanda tangan melindungi satu tindakan. Rangkaian tanda terima melindungi satu urutan tindakan.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Setiap tanda terima mencatat hash tanda terima sebelumnya. Untuk menghapus tanda terima 2 secara diam-diam, penyerang harus melakukan salah satu hal berikut:

- Mengubah bidang `previous_receipt_hash` pada tanda terima 3 (sehingga tanda tangan tanda terima 3 tidak lagi valid), ATAU
- Memalsukan tanda tangan baru pada tanda terima 3 yang telah diubah (yang memerlukan kunci privat agen).

Jika kunci privat berada di brankas kunci perangkat keras dan verifikator memeriksa setiap tanda terima dengan kunci publik penerbit yang diperoleh secara independen (misalnya, JWK Set yang dipublikasikan atau nilai konfigurasi yang telah ditetapkan), kedua serangan itu tidak dapat dilakukan tanpa terdeteksi. Mempublikasikan kunci di dalam setiap tanda terima saja tidak cukup: penyerang dapat menandatangani ulang dengan kunci miliknya sendiri dan menyematkan kunci itu sebagai gantinya, yang merupakan fixture `04_resigned_receipt.json`.

Notebook memandu Anda melalui:

1. Membangun rangkaian tiga tanda terima.
2. Memverifikasi bahwa `previous_receipt_hash` setiap tanda terima cocok dengan hash aktual tanda terima sebelumnya.
3. Memanipulasi satu tanda terima di tengah dan melihat rantai terputus tepat di titik tersebut.

Beginilah cara Anda membuat jejak audit yang dapat diverifikasi auditor eksternal dengan menggunakan
kunci penerbit dan titik pemeriksaan rantainya sendiri yang telah ditetapkan, tanpa memercayai penyimpanan log Anda yang dapat diubah.

## Hal yang Dibuktikan Tanda Terima (dan Hal yang Tidak Dibuktikannya)

Ini adalah bagian terpenting dalam pelajaran ini. Tanda terima memang ampuh, tetapi kemampuannya memiliki batas.

**Tanda terima membuktikan tiga hal:**

1. **Atribusi**: sebuah kunci tertentu menandatangani payload tertentu.
2. **Integritas**: payload tidak berubah sejak ditandatangani.
3. **Pengurutan dalam rangkaian yang disajikan dan diverifikasi**: tanda terima ini terhubung ke tanda terima sebelumnya.

**Tanda terima TIDAK membuktikan:**

1. **Kebenaran**: bahwa tindakan agen merupakan tindakan yang benar. Tanda terima dapat ditandatangani untuk jawaban yang salah semudah untuk jawaban yang benar.
2. **Kepatuhan terhadap kebijakan**: bahwa kebijakan yang dirujuk di `policy_id` benar-benar dievaluasi, atau bahwa kebijakan itu akan mengizinkan tindakan ini jika diperiksa. Tanda terima mencatat apa yang diklaim, bukan apa yang ditegakkan.
3. **Identitas di luar kunci**: tanda terima menyatakan "kunci ini menandatangani konten ini." Tanda terima tidak menyatakan "orang ini mengizinkannya." Menghubungkan kunci dengan seseorang atau organisasi memerlukan infrastruktur identitas tersendiri (seperti direktori, registri kunci publik, dan sebagainya.).
4. **Kebenaran masukan**: jika agen menerima prompt yang telah dimanipulasi lalu bertindak berdasarkan prompt tersebut, tanda terima mencatat tindakan itu dengan setia. Tanda terima berada di hilir validasi masukan, bukan penggantinya.
5. **Eksekusi atau dampak di dunia nyata**: tanda terima pascapemanggilan mencatat klaim penerbit tentang apa yang terjadi. Membuktikan penerimaan atau mencocokkan dampak eksternal memerlukan bukti dari batas eksekutor atau penyedia yang sebenarnya.
6. **Kelengkapan**: tanda terima yang tidak ada dapat berarti tindakan diblokir, tidak dicatat, hilang, atau tidak diinstrumentasi. Ketiadaan baru menjadi bukti dalam populasi tertutup yang terautentikasi.
7. **Waktu tepercaya**: stempel waktu bertanda tangan membuktikan bahwa penanda tangan membawa nilai tersebut, bukan bahwa nilainya benar. Waktu tepercaya memerlukan otoritas waktu terpisah atau titik pemeriksaan yang disaksikan.

**Kunci di dalam tanda terima bukanlah kunci yang Anda gunakan untuk verifikasi.** Hal ini mengikuti poin 3, dan inilah satu hal yang mengharuskan Anda mengubah kode, bukan sekadar pemahaman. Bidang `public_key` pada contoh di atas disertakan agar contoh ini dapat berdiri sendiri. Verifikator tidak boleh memercayainya. Siapa pun dapat mengambil tanda terima, mengubahnya, menandatanganinya dengan kunci yang dibuat sendiri, lalu menyematkan kunci itu; hasilnya akan lolos verifikasi terhadap dirinya sendiri. Itulah fixture `04_resigned_receipt.json` dalam `sample_receipts/`, dan itulah sebabnya `verify_receipt` di atas menerima kunci sebagai argumen, alih-alih membacanya dari tanda terima. Dapatkan kunci penerbit secara independen, dari JWK Set dalam Daftar Periksa Produksi di bawah atau jangkar lain yang telah Anda tetapkan sebelumnya, lalu lakukan verifikasi dengan kunci tersebut. Tanda tangan yang diperiksa menggunakan kunci yang datang dalam amplop yang sama hanya membuktikan bahwa amplop itu konsisten secara internal.

Batasan ini penting karena dua alasan:

- Batasan ini menjelaskan manfaat tanda terima: membuat perilaku agen dapat diaudit dan kedap manipulasi, bahkan lintas batas organisasi.
- Batasan ini menjelaskan lapisan tambahan yang masih Anda perlukan: validasi masukan (Pelajaran 6), penegakan kebijakan (dibahas secara singkat di bawah), dan infrastruktur identitas (di luar cakupan pelajaran ini).

Kesalahan umum adalah menganggap bahwa "kami memiliki tanda terima" berarti "kami telah memiliki tata kelola." Tidak demikian. Tanda terima adalah fondasi. Tata kelola adalah sistem yang Anda bangun di atasnya.

## Mengikat Tanda Tangan Pemberi Persetujuan ke Tindakan yang Tepat

Poin 3 di atas layak dibahas tersendiri: tanda terima tindakan menyatakan "kunci ini menandatangani konten ini," bukan "manusia mengizinkan tindakan ini." Untuk tindakan berisiko tinggi (seperti pengembalian dana, penghapusan, dan transfer kawat), tanda tangan pemberi persetujuan yang terpisah dapat mengikat tindakan yang tepat. Menghubungkan kunci tersebut dengan manusia dan memeriksa kehadiran manusia tetap merupakan tanggung jawab terpisah.

Notebook lanjutan `code_samples/human-authorization-receipts.ipynb` menambahkan jenis tanda terima kedua, `human.approval.v1`, dengan bentuk amplop yang sama seperti tanda terima dalam pelajaran (payload bertipe yang ditandatangani Ed25519 atas byte JCS kanonisnya, dengan objek `signature` berada di luar byte yang ditandatangani). Kunci pemberi persetujuan menandatangani **tindakan kanonis lengkap beserta digest-nya**; kunci agen menandatangani klaim yang membawa **digest tindakan yang sama** dan sebuah `parent_approval_ref`, yakni `receipt_hash` persetujuan, dengan konvensi yang sama seperti `previous_receipt_hash` dalam rantai yang Anda bangun di atas. Satu `verify_chain` memeriksa kedua artefak dengan menggunakan **registri kunci terpisah yang telah ditetapkan** (kunci pemberi persetujuan vs kunci agen), sehingga jalur kodenya digunakan bersama, tetapi otoritasnya tidak pernah dicampur.

Manfaat yang diperoleh, jika dinyatakan dengan cermat: *kunci pemberi persetujuan yang telah ditetapkan menandatangani
tindakan yang tepat ini, lalu kunci agen menandatangani pernyataan yang membawa digest tindakan yang sama.*
Ini merupakan bukti yang berguna, tetapi dengan sendirinya tidak membuktikan bahwa tindakan telah dieksekusi. Untuk
mengendalikan eksekusi, persetujuan yang tepat juga harus dicadangkan dan digunakan satu kali pada
batas eksekutor yang sebenarnya; hasil penyedia yang tidak diketahui harus tetap dianggap tidak diketahui, bukan
dicoba ulang secara membabi buta. Fixture penolakan dalam notebook menguji lapisan rantai tanda terima:

- manipulasi, confused deputy, kunci palsu di kedua sisi, dan masukan yang tidak terbentuk dengan benar;
- **otoritas kedaluwarsa**: tanda tangan yang masih lolos verifikasi, tetapi tetap ditolak karena versi kebijakan telah berubah, kunci pemberi persetujuan telah dirotasi keluar dari registri yang ditetapkan, atau persetujuan kedaluwarsa sebelum waktu verifikasi yang diberikan;
- **substitusi digest**: tanda terima tindakan bertanda tangan yang valid dan mengarah ke persetujuan *nyata* yang mengikat *tindakan kanonis yang berbeda* .

Setiap kegagalan ditolak dengan alasan yang berbeda, sehingga auditor yang membaca penolakan dapat mengetahui apakah otoritas telah kedaluwarsa atau tindakan yang diklaim telah berubah. Verifikasi bersifat hanya-baca dan dapat diulang: proses ini tidak menggunakan persetujuan atau memanggil penyedia. Eksekutor terpisah memerlukan perlindungan pemutaran ulang yang persisten dan atomik serta hasil eksplisit berupa berhasil, gagal, atau tidak dapat dipastikan. Tanda terima persetujuan manusia ini merupakan komposisi edukatif yang didefinisikan oleh pelajaran ini, bukan jenis tanda terima yang didefinisikan oleh `draft-farley-acta-signed-receipts`.

## Referensi Produksi

Kode Python dalam pelajaran ini sengaja dibuat seminimal mungkin agar Anda dapat membaca setiap baris dan memahami dengan tepat apa yang terjadi. Dalam produksi, Anda memiliki dua pilihan:

1. **Bangun langsung di atas primitif kriptografi.** 50 baris yang Anda lihat di atas sudah memadai untuk banyak kasus penggunaan. PyNaCl (Ed25519) dan `jcs` paket (JSON kanonis) adalah pustaka yang terawat dengan baik dan telah diaudit.

2. **Gunakan pustaka tanda terima produksi.** Beberapa proyek sumber terbuka menerapkan pola yang sama dengan fitur tambahan (rotasi kunci, verifikasi batch, distribusi JWK Set, integrasi dengan mesin kebijakan):
   - Alur penandatanganan menggunakan konvensi JCS dan cakupan tanda tangan dalam draf Internet IETF independen ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisi 02). Tanda terima edukasional datar dalam pelajaran ini berbeda dari `{payload, signature}` envelope dalam draf tersebut dan tidak disajikan sebagai implementasi yang sesuai standar. Draf tersebut menerbitkan rangkaian uji kesesuaian bersama ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) bagi implementasi yang menargetkan format wire-nya.
   - Microsoft Agent Governance Toolkit menggabungkan tanda terima dengan keputusan kebijakan berbasis Cedar; lihat Tutorial 33 di repositori tersebut untuk contoh menyeluruh.
   - Paket `protect-mcp` (npm) dan `@veritasacta/verify` (npm) menyediakan implementasi berbasis Node untuk penandatanganan tanda terima dan verifikasi luring, yang ditujukan untuk membungkus server MCP apa pun dengan jejak audit yang menunjukkan jika terjadi pengubahan, termasuk alur persetujuan bersama yang ditahan, ketika tindakan yang dijeda menghasilkan tanda terima persetujuan yang terikat pada digest tindakan (yang didukung WebAuthn dalam alur desktop), pola tanda terima persetujuan yang sama seperti di notebook otorisasi manusia di atas.
   - SDK **[nobulex](https://github.com/arian-gogani/nobulex)** Python (`pip install nobulex`) menyediakan pola penandatanganan Ed25519 + JCS yang sama dalam Python dengan integrasi LangChain dan CrewAI, termasuk vektor uji validasi silang yang dipublikasikan dan pemetaan kepatuhan yang dikontribusikan melalui [PR OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** menyediakan lapisan penegakan tindakan persis yang saling melengkapi: tanda terima persetujuan yang dapat diverifikasi luring, otoritas WebAuthn atau kuorum yang dipatok, penggunaan satu kali di batas eksekutor, serta jalur hasil yang secara eksplisit dinyatakan tidak pasti. Adaptor framework-nya memperlakukan tanda terima sebagai bukti yang diperlukan, bukan sebagai bukti bahwa efek eksternal benar-benar terjadi.

Keputusan antara membuat sendiri dan menggunakan pustaka serupa dengan keputusan antara menulis pustaka JWT sendiri dan menggunakan pustaka yang telah teruji: keduanya sama-sama masuk akal; pustaka menghemat waktu dan mengurangi cakupan audit; pendekatan dari awal memaksa Anda memahami setiap primitif. Pelajaran ini mengajarkan pendekatan dari awal agar Anda memiliki dasar untuk memilih keduanya.

## Uji Pemahaman

Uji pemahaman Anda sebelum melanjutkan ke latihan praktik.

**1. Tanda terima ditandatangani dengan kunci privat Ed25519 milik agen. Auditor hanya memiliki kunci publik. Dapatkah auditor memverifikasi tanda terima secara luring?**

<details>
<summary>Jawaban</summary>

Ya, verifikasi kriptografis hanya memerlukan kunci publik dan byte yang ditandatangani. Namun,
auditor tetap harus memperoleh dan mematok kunci publik yang diterima secara terpisah dari tanda terima.
Setelah konfigurasi kepercayaan tersebut ditetapkan, tidak diperlukan panggilan jaringan.
</details>

**2. Penyerang mengubah `policy_id` bidang?**

<details>
<summary>tanda terima untuk menyatakan bahwa tanda terima itu diatur oleh kebijakan yang lebih permisif. Tanda tangan dibuat atas payload asli. Apa yang terjadi saat verifikasi</summary>

Jawaban
</details>

**Verifikasi gagal. Tanda tangan dihitung atas byte kanonis dari payload asli; mengubah bidang payload apa pun akan mengubah byte tersebut sehingga tanda tangan menjadi tidak valid. Penyerang perlu memiliki kunci privat untuk menghasilkan tanda tangan baru yang valid, tetapi mereka tidak memilikinya. `tool_args_hash` hash `result_hash` dan?**

<details>
<summary>alih-alih argumen mentah dan hasilnya</summary>

Jawaban (PII, data bisnis) Ada dua alasan. Pertama, tanda terima mungkin perlu diarsipkan atau dikirimkan dalam lingkungan yang melarang kebocoran konten mentah
</details>

**menjadi masalah `previous_receipt_hash` Hash menjaga tanda terima tetap kecil dan kontennya tetap privat; auditor memverifikasi bahwa hash cocok dengan salinan konten sebenarnya yang disimpan secara terpisah. Kedua, hash memiliki ukuran tetap; ukuran tanda terima yang menggunakan hash tetap terbatas, terlepas dari besarnya masukan dan keluaran.?**

<details>
<summary>4. Bidang</summary>

Answer `previous_receipt_hash` menautkan setiap tanda terima ke pendahulunya. Jika penyerang diam-diam menghapus satu tanda terima dari tengah rantai, apa yang menjadi tidak valid (Jawaban)Semua tanda terima yang muncul setelah tanda terima yang dihapus. Bidang
</details>

**tidak lagi cocok dengan rantai yang sebenarnya?**

<details>
<summary>karena tanda terima yang dirujuknya sudah tidak ada, atau rantai kini menunjuk ke pendahulu yang berbeda</summary>

. Untuk menyembunyikan penghapusan itu, penyerang harus menandatangani ulang setiap tanda terima berikutnya, yang memerlukan kunci privat penerbit. Tanda tangan ulang dengan kunci lain akan gagal saat diperiksa menggunakan kunci penerbit.
5. Tanda terima berhasil diverifikasi. Apakah ini membuktikan bahwa tindakan agen benar, tepat, atau mematuhi kebijakan
Jawaban
Tidak. Dengan kunci yang dipatok dan konteks rantai, tanda terima yang valid membuktikan atribusi tanda tangan,
</details>

## integritas konten, dan tautan ke pendahulu yang disajikan. Tanda terima TIDAK membuktikan bahwa

tindakan itu benar atau telah dijalankan, bahwa kebijakan telah dievaluasi, bahwa stempel waktunya `code_samples/18-signed-receipts.ipynb` tepercaya, atau bahwa kumpulan catatannya lengkap. Inilah batasan terpenting dalam pelajaran ini.

1. **Latihan Praktik**: Buka
2. **dan selesaikan keempat bagian:**: Bagian 1
3. **Tandatangani tanda terima pertama Anda dan verifikasikan.**: Bagian 2
4. **Ubah tanda terima dan amati kegagalan verifikasi.**: Bagian 3

**Buat rantai tiga tanda terima dan verifikasi integritas rantainya.:** Bagian 4 (Terapkan pola ini pada agen yang dibuat dengan Microsoft Agent Framework: bungkus pemanggilan alat dengan penandatanganan tanda terima, lalu verifikasi tanda terima secara independen.)Tantangan tambahan 1

**perluas skema tanda terima dengan bidang tambahan pilihan Anda:** misalnya, ID permintaan untuk pelacakan (, perbarui logika penandatanganan kanonis agar mencakupnya, dan pastikan tanda terima tetap dapat diproses pulang-pergi melalui verifikasi. Lalu ubah bidang tersebut setelah penandatanganan dan pastikan verifikasi gagal. Ini mengharuskan Anda memahami bagaimana setiap byte dalam pengodean kanonis berkontribusi pada tanda tangan.) Tantangan tambahan 2 (Hitung hash SHA-256 dari dua tanda terima Anda).

## gabungkan byte kanonisnya dengan urutan deterministik

dan sematkan digest yang dihasilkan sebagai bidang baru pada tanda terima ketiga sebelum menandatanganinya. Pastikan ketiga tanda terima tetap dapat diproses pulang-pergi. Anda baru saja membuat bukti inklusi satu langkah: siapa pun yang memegang tanda terima ketiga dapat membuktikan bahwa dua tanda terima pertama sudah ada saat tanda terima tersebut ditandatangani, tanpa perlu mengungkapkan isinya. Inilah pola yang digunakan tanda terima pengungkapan selektif dalam skala besar

- **komitmen Merkle, RFC 6962**: Kesimpulan
- **Tanda terima kriptografis memberikan jejak audit bagi agen AI yang:**: Dapat diverifikasi secara independen dengan kepercayaan yang dipatok
- **pihak yang memiliki kunci publik yang diterima dan byte yang ditandatangani dapat melakukan verifikasi tanpa bergantung pada layanan.**: Menunjukkan jika terjadi pengubahan
- **modifikasi apa pun membuat tanda tangan tidak valid.**: Portabel (tanda terima adalah berkas JSON berukuran kecil; tanda terima dapat diarsipkan, dikirimkan, dan diverifikasi di mana saja.)Selaras dengan standar (dibangun dengan Ed25519)RFC 8032

, JCS
RFC 8785
, dan SHA-256, semuanya merupakan primitif yang digunakan secara luas.
Tanda terima bukan pengganti validasi masukan, penegakan kebijakan, penerimaan oleh eksekutor,

bukti hasil, kontrol kelengkapan, atau infrastruktur identitas. Tanda terima adalah fondasi
bagi lapisan-lapisan tersebut. Dalam alur kerja yang diatur regulasi atau melibatkan banyak organisasi, tanda terima membuat pernyataan spesifik dari
penerbit dapat diperiksa secara independen berdasarkan konfigurasi kepercayaan milik auditor sendiri.
Hal terpenting yang perlu diingat: tanda terima membuktikan bahwa kunci tertentu menandatangani konten tertentu. Stempel waktu yang disertakan adalah pernyataan penanda tangan, kecuali jika waktu tersebut diautentikasi secara terpisah. Tanda terima tidak membuktikan bahwa kontennya benar, bahwa tindakan telah dijalankan, atau bahwa kumpulan catatannya lengkap. Pahami perbedaan-perbedaan ini dengan saksama.

## Daftar Periksa Produksi

Saat siap beralih dari pelajaran ini ke penerapan agen bertanda tangan tanda terima di lingkungan nyata:

- [ ] **Pindahkan kunci penandatanganan dari laptop pengembang.** Gunakan Azure Key Vault, AWS KMS, atau modul keamanan perangkat keras. Kunci privat yang menandatangani tanda terima Anda tidak boleh disimpan di kontrol versi atau dalam teks biasa di mesin aplikasi.
- [ ] **Tetapkan kepercayaan pada kunci verifikator.** Publikasikan kunci melalui JWK Set atau registri, lalu minta pihak yang mengandalkannya mematok identitas penerbit, kumpulan kunci, dan kebijakan rotasi yang diterima di luar tanda terima masing-masing. Kunci yang disertakan langsung saja bukanlah jangkar kepercayaan.
- [ ] **Jangkar rantai secara eksternal.** Secara berkala, tulis hash kepala rantai terbaru ke log transparansi (Sigstore Rekor, otoritas stempel waktu RFC 3161, atau sistem internal kedua) agar pihak eksternal dapat mengonfirmasi "rantai ini sudah ada pada waktu tersebut."
- [ ] **Simpan tanda terima secara imutabel.** Penyimpanan blob yang hanya dapat ditambahkan (Azure Storage dengan kebijakan imutabilitas, AWS S3 Object Lock) mencegah orang dalam menulis ulang riwayat pada lapisan penyimpanan.
- [ ] **Tentukan retensi.** Banyak rezim kepatuhan mewajibkan retensi selama beberapa tahun. Rencanakan pertumbuhan tanda terima (setiap tanda terima berukuran ~500 byte; agen yang melakukan 10K panggilan per hari menghasilkan ~1,8 GB per tahun).
- [ ] **Dokumentasikan hal-hal yang tidak dicakup tanda terima.** Tanda terima membuktikan atribusi, integritas, dan urutan. Runbook Anda harus secara eksplisit mencantumkan kontrol tambahan apa saja (validasi masukan, penegakan kebijakan, pembatasan laju, infrastruktur identitas) yang menyertai tanda terima dalam postur tata kelola Anda.

### Masih Punya Pertanyaan tentang Pengamanan Agen AI?

Bergabunglah dengan [Discord Microsoft Foundry](https://aka.ms/ai-agents/discord) untuk bertemu pelajar lain, mengikuti jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Di Luar Pelajaran Ini

Pelajaran ini membahas penandatanganan tanda terima tunggal dan rangkaian yang dirantai dengan hash. Primitif yang sama dapat dirangkai menjadi beberapa pola lanjutan yang mungkin Anda temui seiring berkembangnya postur tata kelola:

- **Pengungkapan selektif.** Ketika bidang-bidang tanda terima dikomitmenkan secara terpisah (pohon Merkle bergaya RFC 6962), Anda dapat mengungkapkan bidang tertentu kepada auditor tertentu dan membuktikan bahwa bidang lainnya tidak berubah tanpa mengeksposnya. Berguna ketika tanda terima yang sama harus memenuhi kebutuhan audit menyeluruh (yang menghendaki kelengkapan) dan regulasi minimalisasi data seperti GDPR (yang menghendaki agar auditor hanya melihat informasi sesedikit yang diperlukan).
- **Pencabutan tanda terima.** Jika kunci penandatanganan disusupi, Anda memerlukan cara untuk menandai semua tanda terima yang ditandatangani dengan kunci tersebut sebagai tidak tepercaya sejak suatu waktu dan seterusnya. Pola standar: kunci penandatanganan berumur pendek ditambah daftar pencabutan yang dipublikasikan, atau log transparansi dengan entri pencabutan.
- **Bilateral / tanda terima dengan tanda tangan terpisah.** Beberapa implementasi membagi payload bertanda tangan menjadi bagian sebelum eksekusi (`authorization_*`) dan setelah eksekusi (`result_*`) dengan tanda tangan independen; ini berguna ketika keputusan otorisasi dan hasil yang diamati dihasilkan oleh aktor yang berbeda atau pada waktu yang berbeda. Pola ini dapat ditambahkan di atas format tanda terima yang diajarkan dalam pelajaran ini.
- **Komposisi payload.** Tanda terima menyegel byte apa pun yang Anda masukkan ke dalamnya `result_hash`. Payload di dunia nyata sering kali lebih kaya daripada hasil satu pemanggilan alat: penalaran sebelum keputusan (prediksi model, opsi yang dipertimbangkan, bukti dan kelengkapannya, postur risiko, rantai akuntabilitas, hasil gerbang) semuanya dapat berada di dalam payload dan disegel oleh satu tanda terima. Dengan demikian, format tanda terima tetap minimal sementara skema payload dapat berkembang sesuai bidangnya.
- **Kesesuaian lintas implementasi.** Beberapa implementasi independen atas format tanda terima yang sama (Python, TypeScript, Rust, Go) saling memverifikasi menggunakan vektor uji bersama. Jika Anda membuat implementasi sendiri, validasi terhadap vektor yang dipublikasikan memastikan kompatibilitas format wire.
- **Migrasi pascakuantum.** Ed25519 digunakan secara luas saat ini, tetapi tidak tahan terhadap serangan kuantum. Label `alg` saja bukanlah migrasi: sebuah profil harus menetapkan pengodean kunci ML-DSA, byte bertanda tangan kanonis, verifikasi, kebijakan pihak yang mengandalkan, ketahanan terhadap penurunan versi, dan semantik transisi. Rencanakan dan uji transisi tanda tangan ganda terhadap vektor bersama sebelum membuat klaim kompatibilitas.

## Sumber Daya Tambahan

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Draf Internet IETF: Tanda Terima Keputusan Bertanda Tangan untuk Kontrol Akses Antarmesin</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI yang Bertanggung Jawab untuk Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritma Tanda Tangan Digital Kurva Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Skema Kanonisasi JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparansi Sertifikat</a> (Konstruksi pohon Merkle yang digunakan oleh tanda terima pengungkapan selektif)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Tanda Terima Keputusan yang Dapat Diverifikasi Luring</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vektor uji kesesuaian lintas implementasi</a> untuk format tanda terima yang digunakan dalam pelajaran ini (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentasi PyNaCl</a> (Ed25519 dalam Python)

## Pelajaran Sebelumnya

[Membuat Agen AI Lokal](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->