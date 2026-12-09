[Tonton video pelajaran: Mengamankan Agen AI dengan Tanda Terima Kriptografis](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video pelajaran dan gambar mini akan ditambahkan oleh tim konten Microsoft setelah penggabungan, mengikuti pola pelajaran 14 / 15.)_

# Mengamankan Agen AI dengan Tanda Terima Kriptografis

## Pendahuluan

Pelajaran ini akan membahas:

- Mengapa jejak audit untuk agen AI penting bagi kepatuhan, debugging, dan kepercayaan.
- Apa itu tanda terima kriptografis dan perbedaannya dengan baris log yang tidak ditandatangani.
- Cara membuat tanda terima bertanda tangan untuk pemanggilan alat oleh agen dengan Python biasa.
- Cara memverifikasi tanda terima secara offline dan mendeteksi manipulasi.
- Cara merangkai tanda terima sehingga menghapus atau mengurutkan ulang satu tanda terima akan memutus rantai.
- Apa yang dibuktikan oleh tanda terima dan apa yang secara tegas tidak dibuktikannya.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Mengidentifikasi mode kegagalan yang menjadi alasan perlunya provenance kriptografis untuk tindakan agen.
- Membuat tanda terima bertanda tangan Ed25519 atas payload JSON kanonis.
- Memverifikasi tanda terima secara mandiri hanya dengan menggunakan kunci publik penanda tangan.
- Mendeteksi manipulasi dengan menjalankan ulang verifikasi pada tanda terima yang telah diubah.
- Membuat rangkaian tanda terima berantai hash dan menjelaskan pentingnya rantai tersebut.
- Mengenali batas antara hal yang dibuktikan oleh tanda terima (atribusi, integritas, urutan) dan hal yang tidak dibuktikannya (kebenaran tindakan, keandalan kebijakan).

## Masalah: Jejak Audit Agen Anda

Bayangkan Anda telah menerapkan agen AI untuk Contoso Travel. Agen tersebut membaca permintaan pelanggan, memanggil API penerbangan untuk mencari opsi, lalu memesan kursi atas nama pelanggan. Kuartal lalu, agen tersebut memproses 50.000 pemesanan.

Hari ini seorang auditor datang. Mereka mengajukan pertanyaan sederhana: "Tunjukkan apa yang dilakukan agen Anda."

Anda menyerahkan berkas log. Auditor melihatnya dan mengajukan pertanyaan yang lebih sulit: "Bagaimana saya tahu bahwa log ini tidak diedit?"

Inilah masalah jejak audit. Sebagian besar penerapan agen saat ini mengandalkan:

- **Log aplikasi**: ditulis oleh agen itu sendiri, dapat diedit oleh siapa pun yang memiliki akses ke sistem berkas.
- **Layanan pencatatan log cloud**: tahan terhadap manipulasi di tingkat platform, tetapi hanya jika auditor memercayai operator platform.
- **Log transaksi basis data**: cocok untuk perubahan basis data, tetapi tidak untuk pemanggilan alat sembarang.

Tak satu pun dari hal ini dapat menjawab pertanyaan auditor tanpa mengharuskan auditor memercayai seseorang (Anda, penyedia cloud Anda, vendor basis data Anda). Untuk penggunaan internal, kepercayaan tersebut sering kali dapat diterima. Untuk beban kerja yang diatur (keuangan, layanan kesehatan, apa pun yang tunduk pada EU AI Act), hal itu tidak dapat diterima.

Tanda terima kriptografis mempersempit masalah ini dengan membuat pernyataan bertanda tangan dapat
diverifikasi secara mandiri. Auditor tetap memerlukan alasan di luar jalur untuk memercayai kunci penanda tangan dan
komponen yang menghasilkan pernyataan tersebut. Kunci yang disematkan membuktikan konsistensi internal,
bukan identitas penerbit atau penempatan penegakan.

## Apa Itu Tanda Terima Kriptografis?

Tanda terima adalah objek JSON yang mencatat tindakan agen, ditandatangani dengan tanda tangan digital.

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

1. **Tanda tangan**. Tanda terima ditandatangani oleh gateway agen menggunakan kunci privat Ed25519. Siapa pun yang memiliki kunci publik terkait dapat memverifikasi tanda tangan secara offline. Pihak yang mengandalkan tanda terima harus memasang kunci tersebut sebagai kunci tepercaya atau mendapatkannya dari registri tepercaya di luar tanda terima. Mengubah bidang bertanda tangan apa pun akan membatalkan tanda tangan.

2. **Pengodean kanonis**. Sebelum ditandatangani, tanda terima diserialisasi menggunakan JSON Canonicalization Scheme (JCS, RFC 8785). Ini memastikan bahwa dua implementasi yang menghasilkan tanda terima logis yang sama akan menghasilkan keluaran yang identik byte demi byte. Tanpa kanonisasi, serializer JSON yang berbeda akan menghasilkan tanda tangan yang berbeda untuk konten yang sama.

3. **Perangkaian hash**. Bidang `previous_receipt_hash` menghubungkan setiap tanda terima dengan tanda terima sebelumnya. Menghapus atau mengurutkan ulang tanda terima akan memutus urutan yang disajikan. Mendeteksi pemotongan atau penulisan ulang yang dikendalikan penanda tangan juga memerlukan kepala rantai saat ini yang dipasang sebagai tepercaya, titik pemeriksaan yang disaksikan secara independen, atau komitmen populasi tertutup yang terautentikasi.

Secara keseluruhan, properti ini memberikan tiga jaminan:

- **Atribusi ke kunci**: kunci ini menandatangani konten ini. Identitas organisasi atau manusia memerlukan pengikatan kunci tepercaya.
- **Integritas**: konten tidak berubah sejak ditandatangani.
- **Urutan dalam rangkaian yang diverifikasi**: tanda terima ini terhubung ke pendahulu tersebut.

## Membuat Tanda Terima dengan Python

Anda tidak memerlukan pustaka khusus untuk membuat tanda terima. Primitif kriptografis tersedia secara luas dan logikanya hanya terdiri atas beberapa lusin baris Python.

Latihan langsung di `code_samples/18-signed-receipts.ipynb` memandu Anda melalui alur lengkap. `code_samples/18-signed-receipts.execution-receipt.json` yang dikendalikan kode sumber mencatat hash notebook, lingkungan Python, jumlah sel, dan pemeriksaan persis dari eksekusi bersih terbaru tanpa mengubah keluaran pelajaran yang tersimpan. Berikut versi ringkasnya:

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

Itulah keseluruhan alur penandatanganan. Latihan di notebook membahas setiap langkah.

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

Fungsi ini menerima tanda terima dan kunci publik penerbit, lalu mengembalikan `True` jika tanda tangannya valid dan `False` jika tidak, termasuk saat masukan tidak valid. Tidak ada panggilan jaringan dan tidak ada layanan verifikasi: setelah Anda memegang kunci penerbit, verifikasi sepenuhnya dilakukan secara lokal dan offline. Namun, proses ini tetap memerlukan kunci tersebut, yang diperoleh dari tempat selain tanda terima itu sendiri.

Untuk melihat deteksi manipulasi secara langsung, notebook membahas:

1. Membuat tanda terima yang valid dan memastikan tanda terima tersebut berhasil diverifikasi.
2. Mengubah satu byte dari bidang `tool_args_hash`.
3. Menjalankan ulang verifikasi dan melihatnya gagal.
4. Memanipulasi lagi, tetapi kali ini menandatangani ulang dengan kunci yang dibuat penyerang dan menyematkan kunci tersebut di tanda terima.

Langkah 4 perlu dicermati. Tanda terima itu konsisten secara internal: tanda tangannya asli untuk konten dan kunci yang dibawanya, sehingga tanda terima tersebut berhasil diverifikasi terhadap kunci di dalamnya. Tanda terima itu hanya gagal ketika diperiksa dengan kunci asli penerbit. Langkah 2 dan 3 menangkap penyerang yang tidak repot menandatangani ulang; langkah 4 menangkap penyerang yang melakukannya.

Inilah demonstrasi praktis bahwa tanda terima tahan terhadap manipulasi: perubahan apa pun pada bidang bertanda tangan akan merusak tanda tangan, asalkan Anda memverifikasinya dengan kunci yang tidak diberikan oleh penyerang. Objek `signature` itu sendiri berada di luar byte yang ditandatangani; karena itulah kunci yang digunakan untuk verifikasi harus diperoleh dari tempat selain tanda terima.

## Merangkai Tanda Terima untuk Agen Multi-Langkah

Satu tanda terima bertanda tangan melindungi satu tindakan. Rangkaian tanda terima melindungi urutan tindakan.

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

- Mengubah bidang `previous_receipt_hash` pada tanda terima 3 (merusak tanda tangan tanda terima 3), ATAU
- Memalsukan tanda tangan baru pada tanda terima 3 yang telah diubah (memerlukan kunci privat agen).

Jika kunci privat berada di brankas kunci perangkat keras dan pemverifikasi memeriksa setiap tanda terima terhadap kunci publik penerbit yang diperoleh secara independen (JWK Set yang dipublikasikan atau nilai konfigurasi yang dipasang sebagai tepercaya), kedua serangan tersebut tidak dapat dilakukan tanpa terdeteksi. Menerbitkan kunci di dalam setiap tanda terima tidaklah cukup: penyerang dapat menandatangani ulang dengan kunci mereka sendiri dan menyematkan kunci tersebut, yang merupakan fixture `04_resigned_receipt.json`.

Notebook membahas:

1. Membuat rantai yang terdiri atas tiga tanda terima.
2. Memverifikasi bahwa `previous_receipt_hash` setiap tanda terima cocok dengan hash sebenarnya dari tanda terima sebelumnya.
3. Memanipulasi satu tanda terima di tengah dan melihat rantai terputus tepat pada titik itu.

Beginilah cara Anda membuat jejak audit yang dapat diverifikasi oleh auditor eksternal menggunakan
kunci penerbit yang dipasang sebagai tepercaya dan titik pemeriksaan rantainya sendiri, tanpa memercayai penyimpanan log Anda yang dapat diubah.

## Hal yang Dibuktikan Tanda Terima (dan yang Tidak Dibuktikannya)

Ini adalah bagian terpenting dari pelajaran ini. Tanda terima sangat ampuh, tetapi kemampuannya memiliki batas.

**Tanda terima membuktikan tiga hal:**

1. **Atribusi**: kunci tertentu menandatangani payload tertentu.
2. **Integritas**: payload tidak berubah sejak ditandatangani.
3. **Urutan dalam rangkaian yang disajikan dan diverifikasi**: tanda terima ini terhubung ke pendahulu tersebut.

**Tanda terima TIDAK membuktikan:**

1. **Kebenaran**: bahwa tindakan agen merupakan tindakan yang tepat. Tanda terima dapat ditandatangani untuk jawaban yang salah semudah untuk jawaban yang benar.
2. **Kepatuhan terhadap kebijakan**: bahwa kebijakan yang dirujuk di `policy_id` benar-benar dievaluasi, atau bahwa kebijakan itu akan mengizinkan tindakan ini jika diperiksa. Tanda terima mencatat apa yang diklaim, bukan apa yang ditegakkan.
3. **Identitas di luar kunci**: tanda terima menyatakan "kunci ini menandatangani konten ini." Tanda terima tidak menyatakan "manusia ini mengizinkannya." Menghubungkan kunci dengan seseorang atau organisasi memerlukan infrastruktur identitas terpisah (direktori, registri kunci publik, dan sebagainya).
4. **Kebenaran masukan**: jika agen menerima prompt yang dimanipulasi lalu bertindak berdasarkan prompt tersebut, tanda terima mencatat tindakan itu dengan akurat. Tanda terima berada di tahap setelah validasi masukan, bukan penggantinya.
5. **Eksekusi atau dampak di dunia nyata**: tanda terima pascapemanggilan mencatat klaim penerbit tentang apa yang terjadi. Membuktikan penerimaan atau merekonsiliasi dampak eksternal memerlukan bukti dari pelaksana sebenarnya atau batas penyedia.
6. **Kelengkapan**: tidak adanya tanda terima dapat berarti tindakan diblokir, dihilangkan, hilang, atau tidak dilengkapi instrumentasi. Ketiadaan baru menjadi bukti dalam populasi tertutup yang terautentikasi.
7. **Waktu tepercaya**: stempel waktu bertanda tangan membuktikan bahwa penanda tangan membawa nilai tersebut, bukan bahwa nilainya benar. Waktu tepercaya memerlukan otoritas waktu terpisah atau titik pemeriksaan yang disaksikan.

**Kunci dalam tanda terima bukan kunci yang Anda gunakan untuk memverifikasi.** Hal ini mengikuti poin 3, dan inilah satu bagian yang perbedaannya harus mengubah kode Anda, bukan sekadar pemahaman Anda. `public_key` dalam contoh di atas ada agar contoh ini berdiri sendiri. Pemverifikasi tidak boleh memercayainya. Siapa pun dapat mengambil tanda terima, mengubahnya, menandatanganinya dengan kunci yang mereka buat, lalu menyematkan kunci tersebut; hasilnya akan terverifikasi dengan sempurna terhadap dirinya sendiri. Itu adalah fixture `04_resigned_receipt.json` di `sample_receipts/`, dan itulah alasan `verify_receipt` di atas menerima kunci sebagai argumen alih-alih membacanya dari tanda terima. Dapatkan kunci penerbit secara independen, dari JWK Set dalam Daftar Periksa Produksi di bawah atau jangkar lain yang telah Anda pasang sebelumnya, lalu verifikasikan dengan kunci tersebut. Tanda tangan yang diperiksa menggunakan kunci yang diterima dalam amplop yang sama hanya membuktikan bahwa amplop tersebut konsisten dengan dirinya sendiri.

Batas ini penting karena dua alasan:

- Batas ini memberi tahu kegunaan tanda terima: membuat perilaku agen dapat diaudit dan tahan terhadap manipulasi, bahkan lintas batas organisasi.
- Batas ini memberi tahu lapisan tambahan yang masih Anda perlukan: validasi masukan (Pelajaran 6), penegakan kebijakan (dibahas secara singkat di bawah), dan infrastruktur identitas (di luar cakupan pelajaran ini).

Kesalahan umum adalah menganggap bahwa "kami memiliki tanda terima" berarti "kami telah memiliki tata kelola." Tidak demikian. Tanda terima adalah fondasi. Tata kelola adalah sistem yang Anda bangun di atasnya.

## Mengikat Tanda Tangan Pemberi Persetujuan ke Tindakan yang Tepat

Poin 3 di atas layak dibahas dalam bagiannya sendiri: tanda terima tindakan menyatakan "kunci ini menandatangani konten ini," bukan "manusia mengizinkan ini." Untuk tindakan berisiko tinggi (pengembalian dana, penghapusan, transfer kawat), tanda tangan pemberi persetujuan yang terpisah dapat mengikat tindakan yang tepat. Menghubungkan kunci tersebut dengan manusia dan memeriksa kehadiran manusia tetap menjadi tanggung jawab terpisah.

Notebook lanjutan `code_samples/human-authorization-receipts.ipynb` menambahkan jenis tanda terima kedua, `human.approval.v1`, dengan bentuk amplop yang sama seperti tanda terima dalam pelajaran ini (payload bertipe yang ditandatangani dengan Ed25519 atas byte JCS kanonisnya, dengan objek `signature` berada di luar byte yang ditandatangani). Kunci pemberi persetujuan menandatangani **tindakan kanonis lengkap beserta digest-nya**; kunci agen menandatangani klaim yang membawa **digest tindakan yang sama** dan sebuah `parent_approval_ref`, yakni `receipt_hash` dari persetujuan, dengan konvensi yang sama seperti `previous_receipt_hash` pada rantai yang Anda buat di atas. Satu `verify_chain` memeriksa kedua artefak menggunakan **registri kunci terpisah yang dipasang sebagai tepercaya** (kunci pemberi persetujuan vs kunci agen), sehingga jalur kodenya sama tetapi otoritasnya tidak pernah disatukan.

Jika dinyatakan secara cermat, properti yang diperoleh adalah: *kunci pemberi persetujuan yang dipasang sebagai tepercaya menandatangani tindakan
yang tepat ini, dan kunci agen kemudian menandatangani pernyataan yang membawa digest tindakan yang sama.*
Bukti ini berguna, tetapi dengan sendirinya tidak membuktikan bahwa tindakan telah dieksekusi. Untuk
mengendalikan eksekusi, persetujuan yang tepat juga harus dicadangkan dan digunakan satu kali di
batas pelaksana yang sebenarnya; hasil penyedia yang tidak diketahui harus tetap tidak diketahui, bukan
dicoba ulang begitu saja. Fixture penolakan dalam notebook menguji lapisan rantai tanda terima:

- manipulasi, deputy yang bingung, kunci palsu di salah satu sisi, dan masukan yang tidak valid;
- **otoritas kedaluwarsa**: tanda tangan yang masih dapat diverifikasi, tetapi tetap ditolak karena versi kebijakan telah berubah, kunci pemberi persetujuan telah dikeluarkan dari registri tepercaya yang dipasang, atau persetujuan telah kedaluwarsa sebelum waktu verifikasi yang diberikan;
- **substitusi digest**: tanda terima tindakan bertanda tangan yang valid yang menunjuk ke persetujuan *nyata* yang mengikat tindakan kanonis *berbeda*.

Setiap kegagalan ditolak dengan alasan yang berbeda, sehingga auditor yang membaca penolakan dapat mengetahui apakah otoritas telah kedaluwarsa atau tindakan yang diklaim telah berubah. Verifikasi bersifat hanya-baca dan dapat diulang: proses ini tidak menggunakan persetujuan atau memanggil penyedia. Pelaksana terpisah memerlukan perlindungan pemutaran ulang yang persisten dan atomik serta hasil eksplisit berupa berhasil, gagal, dan tidak dapat ditentukan. Tanda terima persetujuan manusia ini adalah komposisi edukatif yang didefinisikan oleh pelajaran ini, bukan jenis tanda terima yang didefinisikan oleh `draft-farley-acta-signed-receipts`.

## Referensi Produksi

Kode Python dalam pelajaran ini sengaja dibuat sangat sederhana agar Anda dapat membaca setiap baris dan memahami dengan tepat apa yang terjadi. Dalam lingkungan produksi, Anda memiliki dua opsi:

1. **Bangun langsung di atas primitif kriptografi.** 50 baris yang Anda lihat di atas sudah cukup untuk banyak kasus penggunaan. PyNaCl (Ed25519) dan paket `jcs` (JSON kanonis) adalah pustaka yang terawat baik dan telah diaudit.

2. **Gunakan pustaka tanda terima produksi.** Beberapa proyek sumber terbuka menerapkan pola yang sama dengan fitur tambahan (rotasi kunci, verifikasi batch, distribusi JWK Set, integrasi dengan mesin kebijakan):
   - Alur penandatanganan menggunakan konvensi JCS dan cakupan tanda tangan dalam IETF Internet-Draft independen ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisi 02). Tanda terima edukatif datar dalam pelajaran ini berbeda dari amplop `{payload, signature}` dalam draf tersebut dan tidak disajikan sebagai implementasi yang sesuai. Draf tersebut menerbitkan rangkaian uji kesesuaian bersama ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) untuk implementasi yang menargetkan format kabelnya.
   - Microsoft Agent Governance Toolkit menggabungkan tanda terima dengan keputusan kebijakan berbasis Cedar; lihat Tutorial 33 di repositori tersebut untuk contoh menyeluruh.
   - Paket `protect-mcp` (npm) dan `@veritasacta/verify` (npm) menyediakan implementasi berbasis Node untuk penandatanganan tanda terima dan verifikasi luring, yang ditujukan untuk membungkus server MCP apa pun dengan jejak audit yang tahan terhadap gangguan, termasuk alur yang ditahan untuk tanda tangan bersama, di mana tindakan yang dijeda mengeluarkan tanda terima persetujuan yang terikat pada digest tindakan (didukung WebAuthn dalam alur desktop), dengan pola tanda terima persetujuan yang sama seperti notebook otorisasi manusia di atas.
   - SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) menyediakan pola penandatanganan Ed25519 + JCS yang sama dalam Python dengan integrasi LangChain dan CrewAI, termasuk vektor uji validasi silang yang diterbitkan dan pemetaan kepatuhan yang disumbangkan melalui [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Protokol EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** menyediakan lapisan penegakan tindakan tepat yang saling melengkapi: tanda terima persetujuan yang dapat diverifikasi secara luring, otoritas WebAuthn atau kuorum yang dipatok, konsumsi satu kali di batas eksekutor, dan jalur hasil eksplisit yang tidak dapat ditentukan. Adaptor kerangkanya memperlakukan tanda terima sebagai bukti yang diperlukan, bukan sebagai bukti bahwa efek eksternal telah terjadi.

Keputusan antara membuat sendiri dan menggunakan pustaka mencerminkan keputusan antara menulis pustaka JWT sendiri dan menggunakan yang telah diuji: keduanya masuk akal; pustaka menghemat waktu dan mengurangi cakupan audit; pendekatan dari awal memaksa Anda memahami setiap primitif. Pelajaran ini mengajarkan pendekatan dari awal agar Anda memiliki dasar untuk memilih salah satu opsi.

## Uji Pemahaman

Uji pemahaman Anda sebelum beralih ke latihan praktik.

**1. Sebuah tanda terima ditandatangani dengan kunci privat Ed25519 milik agen. Auditor hanya memiliki kunci publik. Dapatkah auditor memverifikasi tanda terima secara luring?**

<details>
<summary>Jawaban</summary>

Ya, verifikasi kriptografis hanya memerlukan kunci publik dan byte yang ditandatangani. Auditor
tetap harus memperoleh dan mematok kunci publik yang diterima secara terpisah dari tanda terima.
Tidak diperlukan panggilan jaringan setelah konfigurasi kepercayaan tersebut ditetapkan.
</details>

**2. Penyerang mengubah bidang `policy_id` pada tanda terima untuk mengklaim bahwa tanda terima itu diatur oleh kebijakan yang lebih permisif. Tanda tangan dibuat atas payload asli. Apa yang terjadi selama verifikasi?**

<details>
<summary>Jawaban</summary>

Verifikasi gagal. Tanda tangan dihitung atas byte kanonis payload asli; mengubah bidang payload apa pun akan mengubah byte tersebut, sehingga tanda tangan menjadi tidak valid. Penyerang memerlukan kunci privat untuk menghasilkan tanda tangan valid yang baru, tetapi mereka tidak memilikinya.
</details>

**3. Mengapa tanda terima menyertakan `tool_args_hash` dan `result_hash` alih-alih argumen dan hasil mentah?**

<details>
<summary>Jawaban</summary>

Ada dua alasan. Pertama, tanda terima mungkin perlu diarsipkan atau dikirimkan dalam lingkungan yang membuat kebocoran konten mentah (PII, data bisnis) menjadi masalah. Hashing menjaga ukuran tanda terima tetap kecil dan konten tetap privat; auditor memverifikasi bahwa hash cocok dengan salinan konten sebenarnya yang disimpan secara terpisah. Kedua, hash memiliki ukuran tetap; ukuran tanda terima yang menggunakan hash dibatasi, terlepas dari seberapa besar input dan outputnya.
</details>

**4. Bidang `previous_receipt_hash` menghubungkan setiap tanda terima ke pendahulunya. Jika penyerang diam-diam menghapus satu tanda terima dari tengah rantai, apa yang menjadi tidak valid?**

<details>
<summary>Jawaban</summary>

Setiap tanda terima yang muncul setelah tanda terima yang dihapus. Bidang `previous_receipt_hash` milik tanda terima tersebut tidak lagi cocok dengan rantai yang sebenarnya (karena tanda terima yang dirujuknya sudah tidak ada, atau rantai kini menunjuk ke pendahulu yang berbeda). Untuk menyembunyikan penghapusan tersebut, penyerang harus menandatangani ulang setiap tanda terima berikutnya, yang memerlukan kunci privat penerbit. Tanda tangan ulang dengan kunci lain apa pun akan gagal saat diperiksa menggunakan kunci penerbit.
</details>

**5. Tanda terima berhasil diverifikasi. Apakah itu membuktikan bahwa tindakan agen benar, tepat, atau mematuhi kebijakan?**

<details>
<summary>Jawaban</summary>

Tidak. Dengan kunci dan konteks rantai yang dipatok, tanda terima yang valid membuktikan atribusi tanda tangan,
integritas konten, dan tautan ke pendahulu yang disajikan. Tanda terima TIDAK membuktikan bahwa
tindakan itu benar atau telah dijalankan, bahwa kebijakan telah dievaluasi, bahwa stempel waktunya
tepercaya, atau bahwa kumpulan catatannya lengkap. Inilah batasan terpenting dalam pelajaran ini.
</details>

## Latihan Praktik

Buka `code_samples/18-signed-receipts.ipynb` dan selesaikan keempat bagian:

1. **Bagian 1**: Tandatangani tanda terima pertama Anda dan verifikasikan.
2. **Bagian 2**: Ubah tanda terima dan amati kegagalan verifikasi.
3. **Bagian 3**: Bangun rantai tiga tanda terima dan verifikasi integritas rantainya.
4. **Bagian 4**: Terapkan pola ini pada agen yang dibuat dengan Microsoft Agent Framework: bungkus pemanggilan alat dengan penandatanganan tanda terima, lalu verifikasi tanda terima secara terpisah.

**Tantangan tambahan 1:** perluas skema tanda terima dengan bidang tambahan pilihan Anda sendiri (misalnya, ID permintaan untuk pelacakan), perbarui logika penandatanganan kanonis agar menyertakannya, dan pastikan tanda terima tetap dapat melalui proses bolak-balik verifikasi. Kemudian ubah bidang tersebut setelah penandatanganan dan pastikan verifikasi gagal. Ini akan memaksa Anda memahami bagaimana setiap byte dari pengodean kanonis berkontribusi pada tanda tangan.

**Tantangan tambahan 2:** hitung hash SHA-256 dari dua tanda terima Anda (gabungkan byte kanonisnya dalam urutan deterministik) dan sematkan digest yang dihasilkan sebagai bidang baru pada tanda terima ketiga sebelum menandatanganinya. Verifikasikan bahwa ketiga tanda terima tetap dapat melalui proses bolak-balik. Anda baru saja membuat bukti inklusi satu langkah: siapa pun yang memegang tanda terima ketiga dapat membuktikan bahwa dua tanda terima pertama ada pada saat tanda terima ketiga ditandatangani, tanpa perlu mengungkapkan kontennya. Inilah pola yang digunakan tanda terima pengungkapan selektif dalam skala besar (komitmen Merkle, RFC 6962).

## Kesimpulan

Tanda terima kriptografis memberi agen AI jejak audit yang:

- **Dapat diverifikasi secara independen dengan kepercayaan yang dipatok**: pihak yang memiliki kunci publik yang diterima dan byte yang ditandatangani dapat memverifikasi tanpa bergantung pada layanan.
- **Tahan terhadap gangguan**: modifikasi apa pun membatalkan tanda tangan.
- **Portabel**: tanda terima adalah berkas JSON kecil; berkas ini dapat diarsipkan, dikirimkan, dan diverifikasi di mana saja.
- **Selaras dengan standar**: dibangun di atas Ed25519 (RFC 8032), JCS (RFC 8785), dan SHA-256, yang semuanya merupakan primitif yang digunakan secara luas.

Tanda terima bukan pengganti validasi input, penegakan kebijakan, penerimaan eksekutor,
bukti hasil, kontrol kelengkapan, atau infrastruktur identitas. Tanda terima menjadi landasan
bagi lapisan-lapisan tersebut. Dalam alur kerja yang diatur regulasi atau melibatkan banyak organisasi, tanda terima membuat
pernyataan spesifik dari penerbit dapat diperiksa secara independen berdasarkan konfigurasi kepercayaan milik auditor sendiri.

Hal terpenting yang perlu diingat: tanda terima membuktikan bahwa kunci tertentu menandatangani konten
tertentu. Stempel waktu yang disertakan merupakan pernyataan penanda tangan kecuali waktu tersebut dibuktikan secara terpisah. Sebuah
tanda terima tidak membuktikan bahwa kontennya benar, bahwa suatu tindakan telah dijalankan, atau bahwa
kumpulan catatannya lengkap. Pahami perbedaan-perbedaan itu dengan saksama.

## Daftar Periksa Produksi

Saat Anda siap beralih dari pelajaran ini ke penerapan agen bertanda tangan tanda terima di lingkungan nyata:

- [ ] **Pindahkan kunci penandatanganan dari laptop pengembang.** Gunakan Azure Key Vault, AWS KMS, atau modul keamanan perangkat keras. Kunci privat yang menandatangani tanda terima Anda tidak boleh disimpan dalam kontrol sumber atau dalam teks biasa di mesin aplikasi.
- [ ] **Tetapkan kepercayaan pada kunci verifikator.** Publikasikan kunci melalui JWK Set atau registri, lalu minta pihak yang mengandalkan kunci tersebut mematok identitas penerbit, kumpulan kunci, dan kebijakan rotasi yang diterima di luar tanda terima masing-masing. Kunci yang disematkan saja bukanlah jangkar kepercayaan.
- [ ] **Tambatkan rantai secara eksternal.** Tulis hash kepala rantai terbaru secara berkala ke log transparansi (Sigstore Rekor, otoritas stempel waktu RFC 3161, atau sistem internal kedua) agar pihak eksternal dapat mengonfirmasi "rantai ini ada pada waktu tersebut."
- [ ] **Simpan tanda terima secara permanen dan tidak dapat diubah.** Penyimpanan blob hanya-tambah (Azure Storage dengan kebijakan kekekalan, AWS S3 Object Lock) mencegah orang dalam menulis ulang riwayat pada lapisan penyimpanan.
- [ ] **Tentukan masa retensi.** Banyak rezim kepatuhan mewajibkan retensi selama beberapa tahun. Rencanakan pertumbuhan tanda terima (setiap tanda terima berukuran ~500 byte; agen yang membuat 10K panggilan per hari menghasilkan ~1,8 GB per tahun).
- [ ] **Dokumentasikan hal-hal yang tidak dicakup tanda terima.** Tanda terima membuktikan atribusi, integritas, dan urutan. Runbook Anda harus secara eksplisit mencantumkan kontrol tambahan apa saja (validasi input, penegakan kebijakan, pembatasan laju, infrastruktur identitas) yang mendampingi tanda terima dalam postur tata kelola Anda.

### Masih Punya Pertanyaan tentang Mengamankan Agen AI?

Bergabunglah dengan [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) untuk bertemu dengan pelajar lain, mengikuti sesi tanya jawab, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Setelah Pelajaran Ini

Pelajaran ini membahas penandatanganan tanda terima tunggal dan rangkaian yang dirangkai dengan hash. Primitif yang sama dapat dirangkai menjadi beberapa pola yang lebih canggih yang mungkin Anda temui seiring berkembangnya postur tata kelola:

- **Pengungkapan selektif.** Ketika bidang-bidang tanda terima dikomitmenkan secara independen (pohon Merkle bergaya RFC 6962), Anda dapat mengungkapkan bidang tertentu kepada auditor tertentu dan membuktikan bahwa bidang lainnya tidak berubah tanpa mengungkapkannya. Berguna ketika tanda terima yang sama harus memenuhi kebutuhan audit menyeluruh (yang menginginkan kelengkapan) sekaligus peraturan minimalisasi data seperti GDPR (yang menginginkan auditor melihat sesedikit mungkin).
- **Pencabutan tanda terima.** Jika kunci penandatanganan disusupi, Anda memerlukan cara untuk menandai semua tanda terima yang ditandatangani dengan kunci tersebut sebagai tidak tepercaya mulai waktu tertentu. Pola standar: kunci penandatanganan berumur pendek ditambah daftar pencabutan yang dipublikasikan, atau log transparansi dengan entri pencabutan.
- **Tanda terima bilateral / tanda tangan terpisah.** Beberapa implementasi membagi payload yang ditandatangani menjadi bagian pra-eksekusi (`authorization_*`) dan pasca-eksekusi (`result_*`) dengan tanda tangan independen, berguna ketika keputusan otorisasi dan hasil yang diamati dihasilkan oleh aktor yang berbeda atau pada waktu yang berbeda. Pola ini dapat ditambahkan di atas format tanda terima yang diajarkan dalam pelajaran ini.
- **Komposisi payload.** Tanda terima menyegel byte apa pun yang Anda masukkan ke dalam `result_hash`. Payload di dunia nyata sering kali lebih kaya daripada hasil satu pemanggilan alat: penalaran sebelum keputusan (prediksi model, opsi yang dipertimbangkan, bukti dan kelengkapannya, postur risiko, rantai akuntabilitas, hasil gerbang) semuanya dapat dimasukkan ke dalam payload dan disegel oleh satu tanda terima. Dengan begitu, format tanda terima tetap minimal sementara skema payload dapat berkembang sesuai bidang masing-masing.
- **Kesesuaian lintas implementasi.** Beberapa implementasi independen dari format tanda terima yang sama (Python, TypeScript, Rust, Go) saling memverifikasi menggunakan vektor uji bersama. Jika Anda membangun implementasi sendiri, memvalidasinya terhadap vektor yang diterbitkan akan mengonfirmasi kompatibilitas format kabel.
- **Migrasi pascakuantum.** Ed25519 digunakan secara luas saat ini, tetapi tidak tahan terhadap komputasi kuantum. Label `alg` saja bukanlah migrasi: sebuah profil harus menentukan pengodean kunci ML-DSA, byte bertanda tangan kanonis, verifikasi, kebijakan pihak yang mengandalkan kunci, ketahanan terhadap penurunan tingkat keamanan, dan semantik transisi. Rencanakan dan uji transisi tanda tangan ganda menggunakan vektor bersama sebelum membuat klaim kompatibilitas.

## Sumber Daya Tambahan

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Tanda Terima Keputusan Bertanda Tangan untuk Kontrol Akses Mesin-ke-Mesin</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI yang Bertanggung Jawab untuk Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritma Tanda Tangan Digital Kurva Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Skema Kanonisasi JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Transparansi Sertifikat</a> (konstruksi pohon Merkle yang digunakan oleh tanda terima pengungkapan selektif)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Tanda Terima Keputusan yang Dapat Diverifikasi secara Luring</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vektor uji kesesuaian lintas implementasi</a> untuk format tanda terima yang digunakan dalam pelajaran ini (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentasi PyNaCl</a> (Ed25519 dalam Python)

## Pelajaran Sebelumnya

[Membuat Agen AI Lokal](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->