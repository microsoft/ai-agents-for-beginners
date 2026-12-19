[Tonton video pelajaran: Melindungi Ejen AI dengan Resit Kriptografi](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video pelajaran dan imej kecil akan ditambahkan oleh pasukan kandungan Microsoft selepas penggabungan, mengikut / corak 15.)_

# Melindungi Ejen AI dengan Resit Kriptografi

## Pengenalan

Pelajaran ini akan merangkumi:

- Sebab jejak audit untuk ejen AI penting bagi pematuhan, penyahpepijatan dan kepercayaan.
- Maksud resit kriptografi dan perbezaannya daripada baris log tanpa tandatangan.
- Cara menghasilkan resit bertandatangan untuk panggilan alat ejen menggunakan Python biasa.
- Cara mengesahkan resit di luar talian dan mengesan pengusikan.
- Cara merantaikan resit supaya penghapusan atau penyusunan semula satu resit memutuskan rantaian.
- Perkara yang dibuktikan oleh resit dan perkara yang secara jelas tidak dibuktikannya.

## Matlamat Pembelajaran

Selepas menamatkan pelajaran ini, anda akan tahu cara untuk:

- Mengenal pasti mod kegagalan yang mendorong penggunaan asal-usul kriptografi bagi tindakan ejen.
- Menghasilkan resit dengan tandatangan Ed25519 pada muatan JSON kanonik.
- Mengesahkan resit secara bebas dengan hanya menggunakan kunci awam penandatangan.
- Mengesan pengusikan dengan menjalankan semula pengesahan pada resit yang diubah suai.
- Membina jujukan resit berantaian cincangan dan menerangkan sebab rantaian itu penting.
- Mengenali batas perkara yang dibuktikan oleh resit (atribusi, integriti, tertib) dan perkara yang tidak dibuktikannya (ketepatan tindakan, kemunasabahan dasar).

## Masalah: Jejak Audit Ejen Anda

Bayangkan anda telah menggunakan ejen AI untuk Contoso Travel. Ejen itu membaca permintaan pelanggan, memanggil API penerbangan untuk mencari pilihan, dan menempah tempat duduk bagi pihak pelanggan. Suku tahun lalu, ejen itu memproses 50,000 tempahan.

Hari ini seorang juruaudit tiba. Mereka bertanya soalan mudah: "Tunjukkan apa yang dilakukan oleh ejen anda."

Anda menyerahkan fail log anda. Juruaudit melihatnya lalu bertanya soalan yang lebih sukar: "Bagaimanakah saya tahu bahawa log ini tidak disunting?"

Inilah masalah jejak audit. Kebanyakan penggunaan ejen hari ini bergantung pada:

- **Log aplikasi**: yang ditulis oleh ejen itu sendiri dan boleh disunting oleh sesiapa sahaja yang mempunyai akses kepada sistem fail.
- **Perkhidmatan pengelogan awan**: yang kalis usikan pada peringkat platform, tetapi hanya jika juruaudit mempercayai pengendali platform.
- **Log transaksi pangkalan data**: yang sesuai untuk perubahan pangkalan data tetapi bukan untuk panggilan alat sewenang-wenangnya.

Tiada satu pun daripada ini dapat menjawab soalan juruaudit tanpa menghendaki juruaudit mempercayai seseorang (anda, penyedia awan anda, vendor pangkalan data anda). Untuk kegunaan dalaman, kepercayaan itu sering kali boleh diterima. Bagi beban kerja terkawal (kewangan, penjagaan kesihatan, apa-apa sahaja yang tertakluk pada Akta AI EU), kepercayaan itu tidak boleh diterima.

Resit kriptografi mengecilkan skop masalah ini dengan menjadikan pernyataan bertandatangan dapat disahkan secara bebas
. Juruaudit masih memerlukan alasan di luar jalur untuk mempercayai kunci penandatanganan dan
komponen yang menghasilkan pernyataan itu. Kunci terbenam membuktikan konsistensi kendiri,
bukan identiti penerbit atau penempatan penguatkuasaan.

## Apakah Resit Kriptografi?

Resit ialah objek JSON yang merekodkan tindakan yang dilakukan oleh ejen, ditandatangani dengan tandatangan digital.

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

Resit minimum kelihatan seperti ini:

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

Tiga sifat berikut menjalankan tugasnya:

1. **Tandatangan**. Resit ditandatangani oleh get laluan ejen menggunakan kunci persendirian Ed25519. Sesiapa sahaja yang mempunyai kunci awam yang sepadan boleh mengesahkan tandatangan itu di luar talian. Pihak yang bergantung pada tandatangan mesti menetapkan kunci itu secara jelas atau mendapatkannya daripada daftar dipercayai di luar resit. Pengusikan pada mana-mana medan bertandatangan akan membatalkan tandatangan.

2. **Pengekodan kanonik**. Sebelum ditandatangani, resit disirikan menggunakan Skema Pengkanonikan JSON (JCS, RFC 8785). Ini memastikan dua pelaksanaan yang menghasilkan resit logik yang sama akan menghasilkan output bait yang serupa. Tanpa pengkanonikan, penyiri JSON yang berlainan akan menghasilkan tandatangan berbeza untuk kandungan yang sama.

3. **Perantaian cincangan**. Medan `previous_receipt_hash` memautkan setiap resit kepada resit sebelumnya. Menghapus atau menyusun semula resit akan memutuskan jujukan yang dikemukakan. Pengesanan pemotongan atau penulisan semula yang dikawal penandatangan juga memerlukan kepala rantaian semasa yang ditetapkan secara jelas, titik semak yang disaksikan secara bebas atau komitmen populasi tertutup yang disahkan.

Secara bersama, sifat-sifat ini memberikan tiga jaminan:

- **Atribusi kepada kunci**: kunci ini menandatangani kandungan ini. Identiti organisasi atau manusia memerlukan pengikatan kunci yang dipercayai.
- **Integriti**: kandungan tidak berubah sejak ditandatangani.
- **Tertib dalam jujukan yang disahkan**: resit ini memautkan kepada resit sebelumnya itu.

## Menghasilkan Resit dalam Python

Anda tidak memerlukan pustaka khas untuk menghasilkan resit. Primitif kriptografi tersedia secara meluas dan logiknya hanya beberapa puluh baris kod Python.

Latihan amali dalam `code_samples/18-signed-receipts.ipynb` membimbing anda melalui keseluruhan aliran. Sumber terkawal versi `code_samples/18-signed-receipts.execution-receipt.json` merekodkan cincangan buku nota yang tepat, persekitaran Python, bilangan sel dan semakan daripada pelaksanaan bersih yang terkini tanpa mengubah output pelajaran yang disimpan. Ringkasan versinya:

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

Itulah keseluruhan saluran paip penandatanganan. Latihan dalam buku nota membimbing anda melalui setiap langkah.

## Mengesahkan Resit dan Mengesan Pengusikan

Pengesahan ialah operasi songsang:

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

Fungsi ini menerima resit dan kunci awam penerbit, lalu memulangkan `True` jika tandatangan itu sah dan `False` jika tidak, termasuk apabila input tidak terbentuk dengan betul. Tiada panggilan rangkaian dan tiada perkhidmatan pengesahan: sebaik sahaja anda memegang kunci penerbit, pengesahan berlaku sepenuhnya secara setempat dan di luar talian. Namun, anda masih memerlukan kunci itu, yang diperoleh dari tempat lain dan bukannya daripada resit itu sendiri.

Untuk melihat pengesanan pengusikan dalam tindakan, buku nota membimbing anda melalui langkah berikut:

1. Menghasilkan resit yang sah dan mengesahkan bahawa resit itu lulus pengesahan.
2. Mengubah suai satu bait medan `tool_args_hash` .
3. Menjalankan semula pengesahan dan melihatnya gagal.
4. Mengusik sekali lagi, tetapi kali ini menandatangani semula dengan kunci yang dijana oleh penyerang dan membenamkan kunci itu dalam resit.

Langkah 4 wajar direnungkan. Resit itu konsisten secara dalaman: tandatangannya tulen untuk kandungan dan kunci yang dibawanya, jadi ia lulus pengesahan terhadap kunci di dalamnya. Ia hanya gagal apabila diperiksa menggunakan kunci sebenar penerbit. Langkah 2 dan 3 mengesan penyerang yang tidak bersusah payah menandatangani semula; langkah 4 mengesan penyerang yang melakukannya.

Inilah demonstrasi praktikal bahawa resit kalis usikan: sebarang perubahan pada medan bertandatangan akan memutuskan tandatangan, dengan syarat anda mengesahkannya menggunakan kunci yang tidak dibekalkan oleh penyerang. Objek `signature` itu sendiri berada di luar bait bertandatangan, sebab itulah kunci yang anda gunakan untuk mengesahkan mesti diperoleh dari tempat lain dan bukannya daripada resit itu.

## Merantaikan Resit untuk Ejen Berbilang Langkah

Satu resit bertandatangan melindungi satu tindakan. Rantaian resit melindungi satu jujukan tindakan.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Setiap resit merekodkan cincangan resit sebelumnya. Untuk menghapuskan resit 2 secara senyap, penyerang perlu melakukan salah satu perkara berikut:

- Mengubah suai medan `previous_receipt_hash` resit 3 (akan memutuskan tandatangan resit 3), ATAU
- Memalsukan tandatangan baharu pada resit 3 yang diubah suai (memerlukan kunci persendirian ejen).

Jika kunci persendirian berada dalam peti besi kunci perkakasan dan pengesah memeriksa setiap resit menggunakan kunci awam penerbit yang diperoleh secara bebas (Set JWK yang diterbitkan atau nilai konfigurasi yang ditetapkan secara jelas), kedua-dua serangan tidak dapat dilakukan tanpa dikesan. Menerbitkan kunci di dalam setiap resit tidak mencukupi: penyerang boleh menandatangani semula menggunakan kunci mereka sendiri dan membenamkan kunci itu, yang menjadikannya lekapan `04_resigned_receipt.json`.

Buku nota membimbing anda melalui langkah berikut:

1. Membina rantaian tiga resit.
2. Mengesahkan bahawa `previous_receipt_hash` setiap resit sepadan dengan cincangan sebenar resit sebelumnya.
3. Mengusik satu resit di tengah dan melihat rantaian terputus tepat pada titik itu.

Beginilah cara anda menghasilkan jejak audit yang boleh disahkan oleh juruaudit luar berdasarkan
kunci penerbit dan titik semak rantaian yang ditetapkan secara jelas olehnya, tanpa mempercayai stor log anda yang boleh diubah.

## Perkara yang Dibuktikan oleh Resit (dan Perkara yang Tidak Dibuktikannya)

Inilah bahagian paling penting dalam pelajaran ini. Resit berkuasa, tetapi kuasanya terbatas.

**Resit membuktikan tiga perkara:**

1. **Atribusi**: kunci tertentu menandatangani muatan tertentu.
2. **Integriti**: muatan tidak berubah sejak ditandatangani.
3. **Tertib dalam jujukan yang dikemukakan dan disahkan**: resit ini memautkan kepada resit sebelumnya itu.

**Resit TIDAK membuktikan:**

1. **Ketepatan**: bahawa tindakan ejen itu ialah tindakan yang betul. Resit boleh ditandatangani dengan sama mudah untuk jawapan yang salah mahupun yang betul.
2. **Pematuhan dasar**: bahawa dasar yang dirujuk dalam `policy_id` benar-benar dinilai, atau bahawa dasar itu akan membenarkan tindakan ini jika diperiksa. Resit merekodkan perkara yang didakwa, bukan perkara yang dikuatkuasakan.
3. **Identiti selain identiti kunci**: resit menyatakan "kunci ini menandatangani kandungan ini." Resit tidak menyatakan "manusia ini membenarkannya." Mengaitkan kunci dengan seseorang atau organisasi memerlukan infrastruktur identiti yang berasingan (seperti direktori, daftar kunci awam dan sebagainya.).
4. **Kebenaran input**: jika ejen menerima gesaan yang dimanipulasi lalu bertindak berdasarkan gesaan itu, resit merekodkan tindakan tersebut dengan tepat. Resit berada di hiliran pengesahan input, bukannya penggantinya.
5. **Pelaksanaan atau kesan dunia sebenar**: resit selepas panggilan merekodkan dakwaan penerbitnya tentang perkara yang berlaku. Membuktikan kemasukan atau menyelaraskan kesan luaran memerlukan bukti daripada pelaksana sebenar atau sempadan penyedia.
6. **Kelengkapan**: ketiadaan resit boleh bermakna tindakan disekat, ditinggalkan, hilang atau tidak dilengkapi instrumentasi. Ketiadaan hanya menjadi bukti dalam populasi tertutup yang disahkan.
7. **Masa yang dipercayai**: cap masa bertandatangan membuktikan penandatangan membawa nilai itu, bukan bahawa nilai itu betul. Masa yang dipercayai memerlukan pihak berkuasa masa berasingan atau titik semak yang disaksikan.

**Kunci dalam resit bukan kunci yang anda gunakan untuk mengesahkan.** Hal ini mengikuti perkara 3, dan inilah satu-satunya tempat yang memerlukan anda mengubah kod, bukan sekadar pemahaman. Medan `public_key` dalam contoh di atas disertakan supaya contoh itu lengkap dengan sendirinya. Pengesah tidak boleh sekali-kali mempercayainya. Sesiapa sahaja boleh mengambil resit, mengubahnya, menandatanganinya dengan kunci yang dijana sendiri dan membenamkan kunci itu; hasilnya akan lulus pengesahan terhadap dirinya sendiri. Itulah lekapan `04_resigned_receipt.json` dalam `sample_receipts/`, dan sebab itulah `verify_receipt` di atas menerima kunci sebagai argumen dan bukannya membacanya daripada resit. Dapatkan kunci penerbit secara bebas, daripada Set JWK dalam Senarai Semak Pengeluaran di bawah atau sauh lain yang anda tetapkan lebih awal, lalu sahkannya menggunakan kunci itu. Tandatangan yang diperiksa menggunakan kunci yang tiba dalam sampul yang sama hanya membuktikan bahawa sampul itu konsisten secara dalaman.

Batas ini penting atas dua sebab:

- Ia menunjukkan kegunaan resit: menjadikan tingkah laku ejen boleh diaudit dan kalis usikan, termasuk merentasi sempadan organisasi.
- Ia menunjukkan lapisan tambahan yang masih anda perlukan: pengesahan input (Pelajaran 6), penguatkuasaan dasar (yang dibincangkan secara ringkas di bawah), dan infrastruktur identiti (di luar skop pelajaran ini).

Kesilapan lazim ialah menganggap bahawa "kita mempunyai resit" bermaksud "kita ditadbir dengan baik." Tidak begitu. Resit ialah asas. Tadbir urus ialah sistem yang anda bina di atasnya.

## Mengikat Tandatangan Pelulus pada Tindakan yang Tepat

Perkara 3 di atas wajar dibincangkan dalam bahagiannya sendiri: resit tindakan menyatakan "kunci ini menandatangani kandungan ini," bukannya "manusia membenarkan tindakan ini." Bagi tindakan berisiko tinggi (bayaran balik, pemadaman, pindahan kawat), tandatangan pelulus yang berasingan boleh mengikat tindakan yang tepat. Mengaitkan kunci itu dengan manusia dan memastikan kehadiran manusia kekal sebagai tanggungjawab yang berasingan.

Buku nota susulan `code_samples/human-authorization-receipts.ipynb` menambah jenis resit kedua, `human.approval.v1`, dengan bentuk sampul yang sama seperti resit dalam pelajaran ini (muatan bertip yang ditandatangani Ed25519 melalui bait JCS kanoniknya, dengan objek `signature` di luar bait bertandatangan). Kunci pelulus menandatangani **tindakan kanonik penuh dan cerapannya**; kunci ejen menandatangani dakwaan yang membawa **cerapan tindakan yang sama** serta `parent_approval_ref`, iaitu `receipt_hash` kelulusan, mengikut konvensyen yang sama seperti `previous_receipt_hash` dalam rantaian yang anda bina di atas. Satu `verify_chain` mengesahkan kedua-dua artifak menggunakan **daftar kunci berasingan yang ditetapkan secara jelas** (kunci pelulus berbanding kunci ejen), maka laluan kod dikongsi tetapi pihak berkuasa tidak pernah disatukan.

Sifat yang diperoleh, dinyatakan dengan teliti: *kunci pelulus yang ditetapkan secara jelas menandatangani tindakan
yang tepat ini, dan kunci ejen kemudiannya menandatangani pernyataan yang membawa cerapan tindakan yang sama.*
Itu ialah bukti yang berguna, tetapi dengan sendirinya bukan bukti bahawa tindakan itu dilaksanakan. Untuk
mengawal pelaksanaan, kelulusan yang tepat juga mesti ditempah dan digunakan sekali sahaja pada
sempadan pelaksana sebenar; hasil penyedia yang tidak diketahui mesti kekal tidak diketahui dan bukannya
dicuba semula secara membuta tuli. Lekapan penolakan dalam buku nota menguji lapisan rantaian resit:

- pengusikan, timbalan yang keliru, kunci palsu pada kedua-dua pihak dan input tidak terbentuk dengan betul;
- **kuasa yang lapuk**: tandatangan yang masih lulus pengesahan tetapi tetap ditolak kerana versi dasar berubah, kunci pelulus telah dikeluarkan daripada daftar yang ditetapkan secara jelas, atau kelulusan tamat tempoh sebelum masa pengesahan yang diberikan;
- **penggantian cerapan**: resit tindakan bertandatangan yang sah tetapi merujuk kepada *kelulusan* sah yang mengikat *tindakan kanonik yang* berbeza.

Setiap kegagalan ditolak dengan sebab yang berbeza, supaya juruaudit yang membaca penolakan dapat mengetahui sama ada kuasa telah lapuk atau tindakan yang didakwa telah berubah. Pengesahan bersifat baca sahaja dan boleh diulang: ia tidak menggunakan kelulusan atau memanggil penyedia. Pelaksana berasingan memerlukan perlindungan main semula yang tahan lama dan atomik serta hasil yang jelas bagi kejayaan, kegagalan dan ketakpastian. Resit kelulusan manusia ialah gubahan pendidikan yang ditakrifkan oleh pelajaran ini, bukannya jenis resit yang ditakrifkan oleh `draft-farley-acta-signed-receipts`.

## Rujukan Pengeluaran

Kod Python dalam pelajaran ini sengaja dibuat seminimum mungkin supaya anda boleh membaca setiap baris dan memahami dengan tepat apa yang sedang berlaku. Dalam pengeluaran, anda mempunyai dua pilihan:

1. **Bina terus berasaskan primitif kriptografi.** 50 baris yang anda lihat di atas mencukupi untuk banyak kes penggunaan. PyNaCl (Ed25519) dan `jcs` pakej (JSON kanonik) ialah pustaka yang diselenggara dengan baik dan diaudit.

2. **Gunakan pustaka resit untuk persekitaran pengeluaran.** Beberapa projek sumber terbuka melaksanakan corak yang sama dengan ciri tambahan (penggiliran kunci, pengesahan kelompok, pengedaran JWK Set, integrasi dengan enjin dasar):
   - Aliran kerja tandatangan menggunakan konvensyen JCS dan skop tandatangan dalam draf Internet IETF bebas ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), semakan 02). Resit pendidikan rata dalam pelajaran ini berbeza daripada `{payload, signature}` sampul draf tersebut dan tidak dikemukakan sebagai pelaksanaan yang mematuhi spesifikasi. Draf itu menerbitkan suite pematuhan bersama ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) untuk pelaksanaan yang menyasarkan format wayarnya.
   - Microsoft Agent Governance Toolkit menggabungkan resit dengan keputusan dasar berasaskan Cedar; lihat Tutorial 33 dalam repositori itu untuk contoh menyeluruh.
   - Pakej `protect-mcp` (npm) dan `@veritasacta/verify` (npm) menyediakan pelaksanaan berasaskan Node bagi tandatangan resit dan pengesahan luar talian, yang bertujuan membungkus mana-mana pelayan MCP dengan jejak audit kalis gangguan, termasuk aliran pegangan untuk tandatangan bersama yang tindakan dijeda mengeluarkan resit kelulusan yang terikat pada digest tindakan (disokong WebAuthn dalam aliran desktop), corak resit kelulusan yang sama seperti dalam buku nota kebenaran manusia di atas.
   - SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** SDK Python (`pip install nobulex`) menyediakan corak tandatangan Ed25519 + JCS yang sama dalam Python dengan integrasi LangChain dan CrewAI, termasuk vektor ujian pengesahan silang yang diterbitkan dan pemetaan pematuhan yang disumbangkan melalui [PR OWASP #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** menyediakan lapisan penguatkuasaan tindakan tepat yang saling melengkapi: resit kelulusan yang boleh disahkan luar talian, autoriti WebAuthn atau kuorum yang dipinkan, penggunaan sekali sahaja pada sempadan pelaksana, dan laluan hasil tidak tentu yang jelas. Penyesuai rangkanya menganggap resit sebagai bukti yang diperlukan, bukannya bukti bahawa kesan luaran telah berlaku.

Keputusan sama ada hendak membina sendiri atau menggunakan pustaka mencerminkan keputusan antara menulis pustaka JWT sendiri dengan menggunakan pustaka yang telah diuji: kedua-duanya munasabah; pustaka menjimatkan masa dan mengurangkan skop audit; pendekatan dari awal memaksa anda memahami setiap primitif. Pelajaran ini mengajar pendekatan dari awal supaya anda mempunyai asas untuk kedua-dua pilihan.

## Ujian Pengetahuan

Uji pemahaman anda sebelum beralih kepada latihan praktikal.

**1. Resit ditandatangani dengan kunci Ed25519 peribadi ejen. Juruaudit hanya mempunyai kunci awam. Bolehkah juruaudit mengesahkan resit itu secara luar talian?**

<details>
<summary>Jawapan</summary>

Ya, pengesahan kriptografi hanya memerlukan kunci awam dan bait yang ditandatangani. Juruaudit
masih perlu mendapatkan dan mempin kunci awam yang diterima secara berasingan daripada resit.
Tiada panggilan rangkaian diperlukan selepas konfigurasi kepercayaan itu ditetapkan.
</details>

**2. Penyerang mengubah suai medan `policy_id` dalam resit untuk mendakwa bahawa resit itu dikawal oleh dasar yang lebih permisif. Tandatangan dibuat pada muatan asal. Apakah yang berlaku semasa pengesahan?**

<details>
<summary>Jawapan</summary>

Pengesahan gagal. Tandatangan dikira berdasarkan bait kanonik muatan asal; pengubahsuaian pada mana-mana medan muatan akan mengubah bait tersebut, lalu menjadikan tandatangan tidak sah. Penyerang memerlukan kunci peribadi untuk menghasilkan tandatangan baharu yang sah, tetapi mereka tidak memilikinya.
</details>

**3. Mengapakah resit menyertakan `tool_args_hash` dan `result_hash` bukannya argumen dan hasil mentah?**

<details>
<summary>Jawapan</summary>

Dua sebab. Pertama, resit mungkin perlu diarkibkan atau dihantar dalam persekitaran yang mendedahkan kandungan mentah (PII, data perniagaan) menjadi masalah. Pencincangan menjadikan resit kecil dan kandungannya sulit; juruaudit mengesahkan bahawa cincangan sepadan dengan salinan kandungan sebenar yang disimpan secara berasingan. Kedua, cincangan mempunyai saiz tetap; saiz resit yang menggunakan cincangan dihadkan tanpa mengira saiz input dan output.
</details>

**4. Medan `previous_receipt_hash` menghubungkan setiap resit dengan pendahulunya. Jika penyerang memadam secara senyap satu resit dari tengah-tengah rantaian, apakah yang menjadi tidak sah?**

<details>
<summary>Jawapan</summary>

Setiap resit yang menyusul selepas resit yang dipadam. Medan `previous_receipt_hash` tidak lagi sepadan dengan rantaian sebenar (kerana resit yang dirujuknya sudah tiada, atau rantaian itu kini menunjuk kepada pendahulu yang berbeza). Untuk menyembunyikan pemadaman itu, penyerang perlu menandatangani semula setiap resit yang menyusul, yang memerlukan kunci peribadi penerbit. Tandatangan semula dengan mana-mana kunci lain akan gagal apabila disemak menggunakan kunci penerbit.
</details>

**5. Resit berjaya disahkan. Adakah ini membuktikan tindakan ejen itu betul, wajar atau mematuhi dasar?**

<details>
<summary>Jawapan</summary>

Tidak. Dengan kunci yang dipinkan dan konteks rantaian, resit yang sah membuktikan atribusi tandatangan,
integriti kandungan dan pautan kepada pendahulu yang dikemukakan. Resit itu TIDAK membuktikan bahawa
tindakan itu betul atau telah dilaksanakan, bahawa dasar telah dinilai, bahawa cap masa itu
dipercayai, atau bahawa set rekod itu lengkap. Inilah batasan paling penting dalam pelajaran ini.
</details>

## Latihan Praktikal

Buka `code_samples/18-signed-receipts.ipynb` dan lengkapkan keempat-empat bahagian:

1. **Bahagian 1**: Tandatangani resit pertama anda dan sahkannya.
2. **Bahagian 2**: Ubah resit dan perhatikan pengesahan gagal.
3. **Bahagian 3**: Bina rantaian tiga resit dan sahkan integriti rantaian itu.
4. **Bahagian 4**: Gunakan corak ini pada ejen yang dibina dengan Microsoft Agent Framework: bungkus panggilan alat dengan tandatangan resit, kemudian sahkan resit itu secara berasingan.

**Cabaran lanjutan 1:** luaskan skema resit dengan medan tambahan pilihan anda sendiri (contohnya, ID permintaan untuk penjejakan), kemas kini logik tandatangan kanonik supaya medan itu disertakan, dan sahkan bahawa resit masih boleh melalui pengesahan secara ulang-alik. Kemudian ubah medan itu selepas menandatangani dan sahkan bahawa pengesahan gagal. Ini memaksa anda memahami cara setiap bait pengekodan kanonik menyumbang kepada tandatangan.

**Cabaran lanjutan 2:** cincang dua resit anda bersama-sama menggunakan SHA-256 (cantumkan bait kanoniknya mengikut tertib yang deterministik) dan benamkan digest yang terhasil sebagai medan baharu pada resit ketiga sebelum menandatanganinya. Sahkan bahawa ketiga-tiga resit masih boleh melalui pengesahan secara ulang-alik. Anda baru sahaja membina bukti kemasukan satu langkah: sesiapa yang memegang resit ketiga boleh membuktikan bahawa dua resit pertama wujud pada masa resit itu ditandatangani, tanpa perlu mendedahkan kandungannya. Inilah corak yang digunakan oleh resit pendedahan terpilih pada skala besar (komitmen Merkle, RFC 6962).

## Kesimpulan

Resit kriptografi memberikan jejak audit kepada ejen AI yang:

- **Boleh disahkan secara bebas di bawah kepercayaan yang dipinkan**: pihak yang mempunyai kunci awam yang diterima dan bait yang ditandatangani boleh mengesahkannya tanpa bergantung pada perkhidmatan.
- **Kalis gangguan**: sebarang pengubahsuaian membatalkan tandatangan.
- **Mudah alih**: resit ialah fail JSON kecil; ia boleh diarkibkan, dihantar dan disahkan di mana-mana sahaja.
- **Selaras dengan piawaian**: dibina berasaskan Ed25519 (RFC 8032), JCS (RFC 8785)dan SHA-256, semuanya primitif yang digunakan secara meluas.

Resit bukan pengganti pengesahan input, penguatkuasaan dasar, kemasukan pelaksana,
bukti hasil, kawalan kelengkapan atau infrastruktur identiti. Resit ialah asas
untuk lapisan-lapisan tersebut. Dalam aliran kerja terkawal selia atau merentas organisasi, resit menjadikan pernyataan khusus
penerbit boleh disemak secara bebas berdasarkan konfigurasi kepercayaan juruaudit sendiri.

Perkara paling penting untuk diingati: resit membuktikan bahawa kunci tertentu menandatangani
kandungan tertentu. Cap masa yang dibawa ialah pernyataan penandatangan melainkan disahkan masa secara berasingan. Resit
tidak membuktikan bahawa kandungannya benar, bahawa tindakan telah dilaksanakan atau bahawa
set rekod itu lengkap. Fahami perbezaan ini dengan jelas.

## Senarai Semak Pengeluaran

Apabila anda bersedia untuk beralih daripada pelajaran ini kepada penggunaan ejen bertandatangan resit dalam persekitaran sebenar:

- [ ] **Alihkan kunci tandatangan daripada komputer riba pembangun.** Gunakan Azure Key Vault, AWS KMS atau modul keselamatan perkakasan. Kunci peribadi yang menandatangani resit anda tidak boleh disimpan dalam kawalan sumber atau dalam teks biasa pada mesin aplikasi.
- [ ] **Wujudkan kepercayaan terhadap kunci pengesah.** Terbitkan kunci melalui JWK Set atau daftar, kemudian tetapkan oleh pihak yang bergantung padanya identiti penerbit, set kunci dan dasar penggiliran yang diterima di luar resit individu. Kunci sebaris sahaja bukan sauh kepercayaan.
- [ ] **Sauhkan rantaian secara luaran.** Tulis cincangan kepala rantaian terkini ke log ketelusan secara berkala (Sigstore Rekor, autoriti cap masa RFC 3161 atau sistem dalaman kedua) supaya pihak luar boleh mengesahkan "rantaian ini wujud pada masa ini."
- [ ] **Simpan resit secara tidak boleh ubah.** Storan blob tambah sahaja (Azure Storage dengan dasar tidak boleh ubah, AWS S3 Object Lock) menghalang orang dalam daripada menulis semula sejarah pada lapisan storan.
- [ ] **Tentukan tempoh penyimpanan.** Banyak rejim pematuhan memerlukan penyimpanan selama beberapa tahun. Rancang pertumbuhan resit (setiap resit bersaiz ~500 bait; ejen yang membuat 10K panggilan sehari menghasilkan ~1.8 GB setahun).
- [ ] **Dokumentasikan perkara yang tidak diliputi oleh resit.** Resit membuktikan atribusi, integriti dan tertib. Buku panduan operasi anda harus menyenaraikan dengan jelas kawalan tambahan yang (pengesahan input, penguatkuasaan dasar, pengehad kadar, infrastruktur identiti) dilaksanakan bersama resit dalam pendekatan tadbir urus anda.

### Ada Lagi Soalan tentang Mengamankan Ejen AI?

Sertai [Discord Microsoft Foundry](https://aka.ms/ai-agents/discord) untuk berjumpa dengan pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Di Luar Pelajaran Ini

Pelajaran ini merangkumi tandatangan resit tunggal dan jujukan berantai cincangan. Primitif yang sama boleh digabungkan untuk membentuk beberapa corak lebih maju yang mungkin anda temui apabila pendekatan tadbir urus anda berkembang:

- **Pendedahan terpilih.** Apabila medan resit dikomitkan secara berasingan (pepohon Merkle gaya RFC 6962), anda boleh mendedahkan medan tertentu kepada juruaudit tertentu dan membuktikan bahawa medan selebihnya tidak berubah tanpa mendedahkannya. Berguna apabila resit yang sama perlu memenuhi keperluan audit menyeluruh (yang menuntut kelengkapan) dan peraturan peminimuman data seperti GDPR (yang mahu juruaudit melihat sesedikit mungkin).
- **Pembatalan resit.** Jika kunci tandatangan terjejas, anda memerlukan cara untuk menandakan semua resit yang ditandatangani dengan kunci itu sebagai tidak dipercayai mulai suatu masa tertentu. Corak standard: kunci tandatangan jangka pendek bersama senarai pembatalan yang diterbitkan, atau log ketelusan dengan entri pembatalan.
- **Dua hala / resit tandatangan terpisah.** Sesetengah pelaksanaan membahagikan muatan yang ditandatangani kepada bahagian prapelaksanaan (`authorization_*`) dan pascapelaksanaan (`result_*`) dengan tandatangan berasingan; ini berguna apabila keputusan kebenaran dan hasil yang diperhatikan dihasilkan oleh pelaku berbeza atau pada masa yang berlainan. Corak ini boleh digabungkan secara tambahan di atas format resit yang diajar dalam pelajaran ini.
- **Penggubahan muatan.** Resit mengunci apa sahaja bait yang anda masukkan `result_hash`. Muatan dunia sebenar selalunya lebih kaya daripada hasil satu panggilan alat: penaakulan prakeputusan (ramalan model, pilihan yang dipertimbangkan, bukti dan kelengkapannya, tahap risiko, rantaian akauntabiliti, hasil gerbang) semuanya boleh dimasukkan dalam muatan dan dikunci oleh satu resit. Ini memastikan format resit kekal minimum sambil membolehkan skema muatan berkembang mengikut bidang.
- **Pematuhan silang pelaksanaan.** Pelbagai pelaksanaan bebas bagi format resit yang sama (Python, TypeScript, Rust, Go) saling mengesahkan menggunakan vektor ujian bersama. Jika anda membina pelaksanaan sendiri, pengesahan menggunakan vektor yang diterbitkan mengesahkan keserasian wayar.
- **Migrasi pascakuantum.** Ed25519 digunakan secara meluas hari ini tetapi tidak tahan kuantum. Label `alg` sahaja bukanlah migrasi: profil mesti mentakrifkan pengekodan kunci ML-DSA, bait bertandatangan kanonik, pengesahan, dasar pihak yang bergantung padanya, ketahanan terhadap penurunan taraf dan semantik peralihan. Rancang dan uji peralihan tandatangan dwi berdasarkan vektor bersama sebelum membuat dakwaan keserasian.

## Sumber Tambahan

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Draf Internet IETF: Resit Keputusan Bertandatangan untuk Kawalan Akses Mesin-ke-Mesin</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI Bertanggungjawab untuk Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritma Tandatangan Digital Lengkung Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Skema Kanonisasi JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Ketelusan Sijil</a> (Pembinaan pepohon Merkle yang digunakan oleh resit pendedahan terpilih)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Resit Keputusan yang Boleh Disahkan Luar Talian</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vektor ujian pematuhan silang pelaksanaan</a> untuk format resit yang digunakan dalam pelajaran ini (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentasi PyNaCl</a> (Ed25519 dalam Python)

## Pelajaran Sebelumnya

[Mencipta Ejen AI Setempat](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->