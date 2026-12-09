[Tonton video pelajaran: Melindungi Ejen AI dengan Resit Kriptografi](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video pelajaran dan lakaran kecil akan ditambahkan oleh pasukan kandungan Microsoft selepas penggabungan, mengikut corak pelajaran 14 / 15.)_

# Melindungi Ejen AI dengan Resit Kriptografi

## Pengenalan

Pelajaran ini akan merangkumi:

- Sebab jejak audit untuk ejen AI penting bagi pematuhan, penyahpepijatan dan kepercayaan.
- Maksud resit kriptografi dan perbezaannya daripada baris log yang tidak ditandatangani.
- Cara menghasilkan resit bertandatangan untuk panggilan alat ejen dalam Python biasa.
- Cara mengesahkan resit di luar talian dan mengesan pengusikan.
- Cara merantaikan resit supaya pemadaman atau penyusunan semula salah satu resit memutuskan rantaian.
- Perkara yang dibuktikan oleh resit dan perkara yang secara jelas tidak dibuktikannya.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara:

- Mengenal pasti mod kegagalan yang mendorong penggunaan provenans kriptografi untuk tindakan ejen.
- Menghasilkan resit yang ditandatangani Ed25519 pada muatan JSON kanonik.
- Mengesahkan resit secara bebas dengan hanya menggunakan kunci awam penandatangan.
- Mengesan pengusikan dengan menjalankan semula pengesahan pada resit yang diubah suai.
- Membina jujukan resit berantai hash dan menerangkan sebab rantaian itu penting.
- Memahami batas antara perkara yang dibuktikan oleh resit (atribusi, integriti, tertib) dengan perkara yang tidak dibuktikannya (ketepatan tindakan, kemantapan dasar).

## Masalah: Jejak Audit Ejen Anda

Bayangkan anda telah menggunakan ejen AI untuk Contoso Travel. Ejen itu membaca permintaan pelanggan, memanggil API penerbangan untuk mencari pilihan, dan menempah tempat duduk bagi pihak pelanggan. Suku tahun lalu, ejen itu memproses 50,000 tempahan.

Hari ini seorang juruaudit tiba. Mereka bertanya soalan mudah: "Tunjukkan perkara yang dilakukan oleh ejen anda."

Anda menyerahkan fail log anda. Juruaudit melihatnya lalu bertanya soalan yang lebih sukar: "Bagaimanakah saya tahu log ini tidak disunting?"

Inilah masalah jejak audit. Kebanyakan penggunaan ejen hari ini bergantung pada:

- **Log aplikasi**: ditulis oleh ejen itu sendiri, dan boleh disunting oleh sesiapa sahaja yang mempunyai akses sistem fail.
- **Perkhidmatan pengelogan awan**: jelas daripada pengusikan pada peringkat platform, tetapi hanya jika juruaudit mempercayai pengendali platform.
- **Log transaksi pangkalan data**: sesuai untuk perubahan pangkalan data tetapi bukan untuk panggilan alat sewenang-wenangnya.

Tiada satu pun daripada ini dapat menjawab soalan juruaudit tanpa menghendaki juruaudit mempercayai seseorang (anda, penyedia awan anda, vendor pangkalan data anda). Untuk kegunaan dalaman, kepercayaan itu selalunya boleh diterima. Untuk beban kerja terkawal selia (kewangan, penjagaan kesihatan, apa-apa sahaja yang tertakluk pada Akta AI EU), kepercayaan itu tidak boleh diterima.

Resit kriptografi mengecilkan masalah ini dengan menjadikan pernyataan bertandatangan boleh
disahkan secara bebas. Juruaudit masih memerlukan sebab luar jalur untuk mempercayai kunci
penandatanganan dan komponen yang menghasilkan pernyataan itu. Kunci yang disertakan membuktikan
konsistensi kendiri, bukan identiti pengeluar atau lokasi penguatkuasaan.

## Apakah Resit Kriptografi?

Resit ialah objek JSON yang merekodkan perkara yang dilakukan oleh ejen, dan ditandatangani dengan tandatangan digital.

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

Tiga sifat menjalankan peranan penting:

1. **Tandatangan**. Resit ditandatangani oleh gerbang ejen menggunakan kunci persendirian Ed25519. Sesiapa sahaja yang mempunyai kunci awam yang sepadan boleh mengesahkan tandatangan itu di luar talian. Pihak yang bergantung pada kunci itu mesti memakukan kunci tersebut atau mendapatkannya daripada daftar dipercayai di luar resit. Pengusikan pada mana-mana medan yang ditandatangani akan membatalkan tandatangan.

2. **Pengekodan kanonik**. Sebelum ditandatangani, resit disirikan menggunakan JSON Canonicalization Scheme (JCS, RFC 8785). Ini memastikan dua pelaksanaan yang menghasilkan resit logik yang sama akan menghasilkan output bait demi bait yang serupa. Tanpa pengkanonikan, pensiri JSON yang berbeza akan menghasilkan tandatangan yang berbeza untuk kandungan yang sama.

3. **Perantaian hash**. Medan `previous_receipt_hash` memautkan setiap resit kepada resit sebelumnya. Pemadaman atau penyusunan semula resit akan memutuskan jujukan yang dikemukakan. Pengesanan pemotongan atau penulisan semula yang dikawal penandatangan juga memerlukan kepala rantaian semasa yang dipakukan, pusat pemeriksaan yang disaksikan secara bebas atau komitmen populasi tertutup yang disahkan.

Secara bersama, sifat-sifat ini memberikan tiga jaminan:

- **Atribusi kepada kunci**: kunci ini menandatangani kandungan ini. Identiti organisasi atau manusia memerlukan pengikatan kunci yang dipercayai.
- **Integriti**: kandungan tidak berubah sejak ditandatangani.
- **Tertib dalam jujukan yang disahkan**: resit ini memautkan kepada resit sebelumnya.

## Menghasilkan Resit dalam Python

Anda tidak memerlukan pustaka khas untuk menghasilkan resit. Primitif kriptografi tersedia secara meluas dan logiknya hanya memerlukan beberapa puluh baris Python.

Latihan amali dalam `code_samples/18-signed-receipts.ipynb` menerangkan keseluruhan aliran kerja. `code_samples/18-signed-receipts.execution-receipt.json` yang dikawal sumber merekodkan cincangan buku nota yang tepat, persekitaran Python, bilangan sel dan semakan daripada pelaksanaan bersih yang terkini tanpa mengubah output tersimpan pelajaran. Versi ringkasnya:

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

Itulah keseluruhan saluran pemeteraian. Latihan dalam buku nota menerangkan setiap langkah.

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

Fungsi ini mengambil resit dan kunci awam pengeluar, lalu mengembalikan `True` jika tandatangan itu sah dan `False` jika tidak, termasuk apabila input tidak terbentuk dengan betul. Tiada panggilan rangkaian dan tiada perkhidmatan pengesahan: setelah anda memiliki kunci pengeluar, pengesahan dilakukan sepenuhnya secara setempat dan di luar talian. Namun, fungsi ini tetap memerlukan kunci tersebut, yang diperoleh dari tempat selain resit itu sendiri.

Untuk melihat pengesanan pengusikan dalam tindakan, buku nota menerangkan:

1. Menghasilkan resit yang sah dan mengesahkan bahawa resit itu lulus pengesahan.
2. Mengubah satu bait medan `tool_args_hash`.
3. Menjalankan semula pengesahan dan melihatnya gagal.
4. Mengusik sekali lagi, tetapi kali ini menandatangani semula dengan kunci yang dijana oleh penyerang dan menyertakan kunci itu dalam resit.

Langkah 4 ialah langkah yang wajar direnungkan. Resit itu konsisten secara dalaman: tandatangannya sah untuk kandungannya dan kunci yang dibawanya, maka resit itu lulus pengesahan menggunakan kunci di dalamnya. Resit itu hanya gagal apabila disemak menggunakan kunci sebenar pengeluar. Langkah 2 dan 3 mengesan penyerang yang tidak menandatangani semula; langkah 4 mengesan penyerang yang berbuat demikian.

Inilah demonstrasi praktikal bahawa resit jelas daripada pengusikan: sebarang perubahan pada medan yang ditandatangani akan memutuskan tandatangan, dengan syarat anda mengesahkannya menggunakan kunci yang tidak dibekalkan oleh penyerang. Objek `signature` itu sendiri berada di luar bait yang ditandatangani, sebab itulah kunci yang anda gunakan untuk pengesahan mesti diperoleh dari tempat selain resit itu.

## Merantaikan Resit untuk Ejen Berbilang Langkah

Satu resit bertandatangan melindungi satu tindakan. Rantaian resit melindungi satu jujukan.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Setiap resit merekodkan cincangan resit sebelumnya. Untuk memadamkan resit 2 secara senyap, penyerang perlu sama ada:

- Mengubah medan `previous_receipt_hash` bagi resit 3 (memutuskan tandatangan resit 3), ATAU
- Memalsukan tandatangan baharu pada resit 3 yang diubah suai (memerlukan kunci persendirian ejen).

Jika kunci persendirian berada dalam peti besi kunci perkakasan dan pengesah menyemak setiap resit menggunakan kunci awam pengeluar yang diperoleh secara bebas (JWK Set yang diterbitkan atau nilai konfigurasi yang dipakukan), kedua-dua serangan itu tidak dapat dilakukan tanpa dikesan. Menerbitkan kunci di dalam setiap resit tidak mencukupi: penyerang boleh menandatangani semula menggunakan kunci mereka sendiri dan menyertakan kunci itu, iaitu fixture `04_resigned_receipt.json`.

Buku nota menerangkan:

1. Membina rantaian tiga resit.
2. Mengesahkan bahawa `previous_receipt_hash` setiap resit sepadan dengan cincangan sebenar resit sebelumnya.
3. Mengusik satu resit di tengah-tengah dan melihat rantaian itu terputus tepat pada titik tersebut.

Beginilah caranya anda menghasilkan jejak audit yang boleh disahkan oleh juruaudit luaran
menggunakan kunci pengeluar dan pusat pemeriksaan rantaian yang dipakukan olehnya sendiri, tanpa mempercayai stor log anda yang boleh diubah.

## Perkara yang Dibuktikan oleh Resit (dan Perkara yang Tidak Dibuktikannya)

Inilah bahagian paling penting dalam pelajaran ini. Resit amat berkuasa, tetapi kuasanya ada batasnya.

**Resit membuktikan tiga perkara:**

1. **Atribusi**: kunci tertentu menandatangani muatan tertentu.
2. **Integriti**: muatan tidak berubah sejak ditandatangani.
3. **Tertib dalam jujukan yang dikemukakan dan disahkan**: resit ini memautkan kepada resit sebelumnya.

**Resit TIDAK membuktikan:**

1. **Ketepatan**: bahawa tindakan ejen itu tindakan yang betul. Resit boleh ditandatangani untuk jawapan yang salah semudah untuk jawapan yang betul.
2. **Pematuhan dasar**: bahawa dasar yang dirujuk dalam `policy_id` benar-benar dinilai, atau bahawa dasar itu akan membenarkan tindakan ini jika disemak. Resit merekodkan perkara yang didakwa, bukan perkara yang dikuatkuasakan.
3. **Identiti di luar kunci**: resit menyatakan "kunci ini menandatangani kandungan ini." Resit tidak menyatakan "manusia ini membenarkannya." Menghubungkan kunci dengan seseorang atau organisasi memerlukan infrastruktur identiti yang berasingan (direktori, daftar kunci awam dan sebagainya).
4. **Kesahihan input**: jika ejen menerima gesaan yang dimanipulasi lalu bertindak atasnya, resit merekodkan tindakan itu dengan tepat. Resit berada selepas pengesahan input dalam aliran kerja, bukannya pengganti kepada pengesahan input.
5. **Pelaksanaan atau kesan dunia sebenar**: resit selepas panggilan merekodkan perkara yang didakwa telah berlaku oleh pengeluar. Pembuktian kemasukan atau penyelarasan kesan luaran memerlukan bukti daripada pelaksana sebenar atau sempadan penyedia.
6. **Kesempurnaan**: ketiadaan resit boleh bermaksud tindakan disekat, digugurkan, hilang atau tidak dilengkapi instrumentasi. Ketiadaan hanya menjadi bukti dalam populasi tertutup yang disahkan.
7. **Masa yang dipercayai**: cap masa bertandatangan membuktikan bahawa penandatangan menyertakan nilai itu, bukan bahawa nilai itu betul. Masa yang dipercayai memerlukan pihak berkuasa masa yang berasingan atau pusat pemeriksaan yang disaksikan.

**Kunci dalam resit bukan kunci yang anda gunakan untuk pengesahan.** Hal ini berpunca daripada perkara 3, dan inilah satu-satunya bahagian yang memerlukan anda mengubah kod, bukan pemahaman anda. `public_key` dalam contoh di atas disertakan supaya contoh itu lengkap dengan sendirinya. Pengesah tidak boleh mempercayainya sama sekali. Sesiapa sahaja boleh mengambil resit, mengubahnya, menandatanganinya dengan kunci yang dijana sendiri dan menyertakan kunci itu; hasilnya akan lulus pengesahan dengan sempurna apabila dibandingkan dengan dirinya sendiri. Itulah fixture `04_resigned_receipt.json` dalam `sample_receipts/`, dan sebab `verify_receipt` di atas mengambil kunci sebagai argumen dan bukannya membacanya daripada resit. Dapatkan kunci pengeluar secara bebas, daripada JWK Set dalam Senarai Semak Produksi di bawah atau daripada sauh lain yang anda pakukan lebih awal, lalu sahkannya menggunakan kunci itu. Tandatangan yang disemak menggunakan kunci yang tiba dalam sampul yang sama hanya membuktikan bahawa sampul itu konsisten secara dalaman.

Batas ini penting atas dua sebab:

- Batas ini memberitahu anda kegunaan resit: menjadikan tingkah laku ejen boleh diaudit dan jelas daripada pengusikan, termasuk merentas sempadan organisasi.
- Batas ini memberitahu anda lapisan tambahan yang masih diperlukan: pengesahan input (Pelajaran 6), penguatkuasaan dasar (dibincangkan secara ringkas di bawah) dan infrastruktur identiti (di luar skop pelajaran ini).

Kesilapan lazim ialah menganggap bahawa "kami mempunyai resit" bermaksud "tadbir urus kami teratur." Tidak begitu. Resit ialah asas. Tadbir urus ialah sistem yang anda bina di atas asas itu.

## Mengikat Tandatangan Pelulus pada Tindakan yang Tepat

Perkara 3 di atas wajar diberikan bahagian tersendiri: resit tindakan menyatakan "kunci ini menandatangani kandungan ini," bukannya "manusia membenarkan ini." Untuk tindakan berisiko tinggi (bayaran balik, pemadaman, pindahan wang), tandatangan pelulus yang berasingan boleh mengikat tindakan yang tepat. Menghubungkan kunci itu dengan manusia dan menyemak kehadiran manusia kekal sebagai tanggungjawab yang berasingan.

Buku nota susulan `code_samples/human-authorization-receipts.ipynb` menambah jenis resit kedua, `human.approval.v1`, dengan bentuk sampul yang sama seperti resit dalam pelajaran ini (muatan bertip yang ditandatangani Ed25519 pada bait JCS kanoniknya, dengan objek `signature` berada di luar bait yang ditandatangani). Kunci pelulus menandatangani **tindakan kanonik penuh dan cerapannya**; kunci ejen menandatangani tuntutan yang membawa **cerapan tindakan yang sama** serta `parent_approval_ref`, `receipt_hash` kelulusan, mengikut konvensyen yang sama seperti `previous_receipt_hash` dalam rantaian yang anda bina di atas. Satu `verify_chain` menelusuri kedua-dua artifak menggunakan **daftar kunci berasingan yang dipakukan** (kunci pelulus berbanding kunci ejen), jadi laluan kodnya dikongsi tetapi pihak berkuasanya tidak pernah sama.

Sifat yang diperoleh, dinyatakan dengan teliti: *kunci pelulus yang dipakukan menandatangani tindakan
yang tepat ini, kemudian kunci ejen menandatangani pernyataan yang membawa cerapan tindakan yang sama.*
Itu bukti yang berguna, tetapi dengan sendirinya bukan bukti bahawa tindakan itu telah dilaksanakan. Untuk
mengawal pelaksanaan, kelulusan yang tepat itu juga mesti dikhususkan dan digunakan sekali sahaja pada
sempadan pelaksana sebenar; hasil penyedia yang tidak diketahui mesti kekal tidak diketahui dan bukannya
dicuba semula secara membuta tuli. Fixture penolakan dalam buku nota menguji lapisan rantaian resit:

- pengusikan, timbalan yang keliru, kunci palsu pada kedua-dua pihak dan input yang tidak terbentuk dengan betul;
- **kuasa yang lapuk**: tandatangan yang masih lulus pengesahan tetapi tetap ditolak kerana versi dasar telah berubah, kunci pelulus telah dikeluarkan daripada daftar yang dipakukan, atau kelulusan telah luput sebelum masa pengesahan yang diberikan;
- **penggantian cerapan**: resit tindakan yang ditandatangani dengan sah tetapi merujuk kepada kelulusan *sebenar* yang mengikat tindakan kanonik *berbeza*.

Setiap kegagalan ditolak dengan sebab yang berbeza, supaya juruaudit yang membaca penolakan dapat mengetahui sama ada kuasa telah luput atau tindakan yang didakwa telah berubah. Pengesahan bersifat baca sahaja dan boleh diulang: ia tidak menggunakan kelulusan atau memanggil penyedia. Pelaksana yang berasingan memerlukan perlindungan ulangan yang berkekalan dan atomik serta hasil yang jelas bagi kejayaan, kegagalan dan keadaan tidak tentu. Resit kelulusan manusia ialah gubahan pendidikan yang ditakrifkan oleh pelajaran ini, bukannya jenis resit yang ditakrifkan oleh `draft-farley-acta-signed-receipts`.

## Rujukan Produksi

Kod Python dalam pelajaran ini sengaja dibuat minimum supaya anda boleh membaca setiap baris dan memahami dengan tepat apa yang sedang berlaku. Dalam persekitaran produksi, anda mempunyai dua pilihan:

1. **Bina terus berasaskan primitif kriptografi.** 50 baris yang anda lihat di atas mencukupi untuk banyak kes penggunaan. PyNaCl (Ed25519) dan pakej `jcs` (JSON kanonik) ialah pustaka yang diselenggara dengan baik dan diaudit.

2. **Gunakan pustaka resit produksi.** Beberapa projek sumber terbuka melaksanakan corak yang sama dengan ciri tambahan (penggiliran kunci, pengesahan kelompok, pengedaran JWK Set, penyepaduan dengan enjin dasar):
   - Aliran kerja penandatanganan menggunakan konvensyen JCS dan skop tandatangan dalam draf Internet IETF bebas ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), semakan 02). Resit pendidikan rata dalam pelajaran ini berbeza daripada sampul `{payload, signature}` dalam draf tersebut dan tidak dikemukakan sebagai pelaksanaan yang mematuhi piawaian. Draf itu menerbitkan suite pematuhan bersama ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) untuk pelaksanaan yang menyasarkan format wayarnya.
   - Microsoft Agent Governance Toolkit menggabungkan resit dengan keputusan dasar berasaskan Cedar; lihat Tutorial 33 dalam repositori itu untuk contoh hujung ke hujung.
   - Pakej `protect-mcp` (npm) dan `@veritasacta/verify` (npm) menyediakan pelaksanaan berasaskan Node bagi penandatanganan resit dan pengesahan luar talian, yang bertujuan untuk membalut mana-mana pelayan MCP dengan jejak audit yang jelas menunjukkan pengusikan, termasuk aliran tunggu untuk tandatangan bersama apabila tindakan yang dijeda mengeluarkan resit kelulusan yang terikat pada digest tindakan (disokong WebAuthn dalam aliran desktop), corak resit kelulusan yang sama seperti buku nota kebenaran manusia di atas.
   - SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) menyediakan corak penandatanganan Ed25519 + JCS yang sama dalam Python dengan penyepaduan LangChain dan CrewAI, termasuk vektor ujian pengesahan silang yang diterbitkan dan pemetaan pematuhan yang disumbangkan melalui [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Protokol EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** menyediakan lapisan penguatkuasaan tindakan tepat yang saling melengkapi: resit kelulusan yang boleh disahkan di luar talian, kuasa WebAuthn atau kuorum yang dipinkan, penggunaan sekali sahaja pada sempadan pelaksana, dan laluan hasil tidak tentu yang jelas. Penyesuai rangkanya menganggap resit sebagai bukti yang diperlukan, bukannya bukti bahawa kesan luaran telah berlaku.

Keputusan antara membina sendiri dengan menggunakan pustaka mencerminkan keputusan antara menulis pustaka JWT sendiri dengan menggunakan pustaka yang telah diuji: kedua-duanya munasabah; pustaka menjimatkan masa dan mengurangkan skop audit; pendekatan dari awal memaksa anda memahami setiap primitif. Pelajaran ini mengajar pendekatan dari awal supaya anda mempunyai asas untuk kedua-dua pilihan.

## Uji Pengetahuan

Uji pemahaman anda sebelum beralih kepada latihan amali.

**1. Resit ditandatangani dengan kunci Ed25519 peribadi ejen. Juruaudit hanya mempunyai kunci awam. Bolehkah juruaudit mengesahkan resit itu di luar talian?**

<details>
<summary>Jawapan</summary>

Ya, pengesahan kriptografi hanya memerlukan kunci awam dan bait yang ditandatangani. Juruaudit
tetap perlu mendapatkan dan mempin kunci awam yang diterima secara berasingan daripada resit.
Tiada panggilan rangkaian diperlukan selepas konfigurasi kepercayaan itu diwujudkan.
</details>

**2. Penyerang mengubah suai medan `policy_id` pada resit untuk mendakwa bahawa resit itu ditadbir oleh dasar yang lebih permisif. Tandatangan dibuat terhadap muatan asal. Apakah yang berlaku semasa pengesahan?**

<details>
<summary>Jawapan</summary>

Pengesahan gagal. Tandatangan dikira berdasarkan bait kanonik muatan asal; pengubahsuaian mana-mana medan muatan akan mengubah bait tersebut, lalu menjadikan tandatangan tidak sah. Penyerang memerlukan kunci peribadi untuk menghasilkan tandatangan sah yang baharu, tetapi mereka tidak memilikinya.
</details>

**3. Mengapakah resit menyertakan `tool_args_hash` dan `result_hash` dan bukannya argumen dan hasil mentah?**

<details>
<summary>Jawapan</summary>

Dua sebab. Pertama, resit mungkin perlu diarkibkan atau dihantar dalam persekitaran yang kebocoran kandungan mentah (PII, data perniagaan) menjadi masalah. Pencincangan menjadikan resit kecil dan kandungannya sulit; juruaudit mengesahkan bahawa cincangan sepadan dengan salinan kandungan sebenar yang disimpan secara berasingan. Kedua, cincangan mempunyai saiz tetap; saiz resit yang menggunakan cincangan adalah terhad tanpa mengira saiz input dan output.
</details>

**4. Medan `previous_receipt_hash` memautkan setiap resit kepada resit sebelumnya. Jika penyerang memadam satu resit secara senyap dari tengah-tengah rantaian, apakah yang menjadi tidak sah?**

<details>
<summary>Jawapan</summary>

Setiap resit yang datang selepas resit yang dipadam itu. Medan `previous_receipt_hash` mereka tidak lagi sepadan dengan rantaian sebenar (kerana resit yang dirujuknya sudah tiada, atau rantaian itu kini menunjuk kepada resit sebelumnya yang lain). Untuk menyembunyikan pemadaman itu, penyerang perlu menandatangani semula setiap resit selepasnya, yang memerlukan kunci peribadi penerbit. Tandatangan semula dengan mana-mana kunci lain akan gagal apabila disemak menggunakan kunci penerbit.
</details>

**5. Resit berjaya disahkan. Adakah ini membuktikan bahawa tindakan ejen itu betul, kukuh atau mematuhi dasar?**

<details>
<summary>Jawapan</summary>

Tidak. Di bawah konteks kunci dan rantaian yang dipinkan, resit yang sah membuktikan atribusi tandatangan,
integriti kandungan, dan pautan kepada resit sebelumnya yang dikemukakan. Ia TIDAK membuktikan bahawa
tindakan itu betul atau dilaksanakan, bahawa dasar telah dinilai, bahawa cap masa itu
boleh dipercayai, atau bahawa set rekod itu lengkap. Inilah batas paling penting dalam pelajaran ini.
</details>

## Latihan Amali

Buka `code_samples/18-signed-receipts.ipynb` dan lengkapkan keempat-empat bahagian:

1. **Bahagian 1**: Tandatangani resit pertama anda dan sahkannya.
2. **Bahagian 2**: Usik resit itu dan perhatikan kegagalan pengesahan.
3. **Bahagian 3**: Bina rantaian tiga resit dan sahkan integriti rantaian itu.
4. **Bahagian 4**: Gunakan corak ini pada ejen yang dibina dengan Microsoft Agent Framework: balut panggilan alat dengan penandatanganan resit, kemudian sahkan resit itu secara berasingan.

**Cabaran lanjutan 1:** lanjutkan skema resit dengan medan tambahan pilihan anda sendiri (contohnya, ID permintaan untuk penjejakan), kemas kini logik penandatanganan kanonik agar medan itu disertakan, dan sahkan bahawa resit masih boleh melalui proses pergi-balik pengesahan. Kemudian ubah suai medan itu selepas ditandatangani dan sahkan bahawa pengesahan gagal. Ini memaksa anda memahami bagaimana setiap bait pengekodan kanonik menyumbang kepada tandatangan.

**Cabaran lanjutan 2:** cincang dua resit anda dengan SHA-256 (cantumkan bait kanoniknya dalam susunan deterministik) dan benamkan digest yang terhasil sebagai medan baharu pada resit ketiga sebelum menandatanganinya. Sahkan bahawa ketiga-tiga resit masih boleh melalui proses pergi-balik. Anda baru sahaja membina bukti pemasukan satu langkah: sesiapa sahaja yang memegang resit ketiga boleh membuktikan bahawa dua resit pertama wujud pada masa resit itu ditandatangani, tanpa perlu mendedahkan kandungannya. Inilah corak yang digunakan oleh resit pendedahan terpilih pada skala besar (komitmen Merkle, RFC 6962).

## Kesimpulan

Resit kriptografi memberikan jejak audit kepada ejen AI yang:

- **Boleh disahkan secara bebas di bawah kepercayaan yang dipinkan**: pihak yang mempunyai kunci awam yang diterima dan bait yang ditandatangani boleh membuat pengesahan tanpa kebergantungan pada perkhidmatan.
- **Jelas menunjukkan pengusikan**: sebarang pengubahsuaian membatalkan tandatangan.
- **Mudah alih**: resit ialah fail JSON kecil; ia boleh diarkibkan, dihantar dan disahkan di mana-mana sahaja.
- **Sejajar dengan piawaian**: dibina berasaskan Ed25519 (RFC 8032), JCS (RFC 8785) dan SHA-256, iaitu primitif yang digunakan secara meluas.

Resit bukan pengganti bagi pengesahan input, penguatkuasaan dasar, kemasukan pelaksana,
bukti hasil, kawalan kelengkapan atau infrastruktur identiti. Resit ialah asas
bagi lapisan-lapisan tersebut. Dalam aliran kerja terkawal atau berbilang organisasi, resit menjadikan pernyataan khusus
penerbit boleh disemak secara bebas berdasarkan konfigurasi kepercayaan milik juruaudit sendiri.

Perkara paling penting untuk diingati: resit membuktikan bahawa kunci tertentu menandatangani
kandungan tertentu. Cap masa yang dibawa ialah pernyataan penandatangan melainkan disahkan masa secara berasingan. Resit
tidak membuktikan bahawa kandungannya benar, bahawa tindakan telah dilaksanakan atau bahawa
set rekod itu lengkap. Kekalkan perbezaan ini dengan jelas.

## Senarai Semak Produksi

Apabila anda bersedia untuk beralih daripada pelajaran ini kepada penggunaan ejen bertandatangan resit dalam persekitaran sebenar:

- [ ] **Alihkan kunci penandatanganan daripada komputer riba pembangun.** Gunakan Azure Key Vault, AWS KMS atau modul keselamatan perkakasan. Kunci peribadi yang menandatangani resit anda tidak boleh disimpan dalam kawalan sumber atau dalam teks biasa pada mesin aplikasi.
- [ ] **Wujudkan kepercayaan terhadap kunci pengesah.** Terbitkan kunci melalui JWK Set atau registri, kemudian pastikan pihak yang bergantung padanya mempin identiti penerbit, set kunci dan dasar penggiliran yang diterima di luar resit individu. Kunci sebaris sahaja bukan sauh kepercayaan.
- [ ] **Sauhkan rantaian secara luaran.** Tulis cincangan kepala rantaian terkini secara berkala ke log ketelusan (Sigstore Rekor, pihak berkuasa cap masa RFC 3161 atau sistem dalaman kedua) supaya pihak luar boleh mengesahkan "rantaian ini wujud pada masa ini."
- [ ] **Simpan resit secara kekal dan tidak boleh diubah.** Storan blob tambahan sahaja (Azure Storage dengan dasar ketidakbolehubahan, AWS S3 Object Lock) menghalang orang dalam daripada menulis semula sejarah pada lapisan storan.
- [ ] **Tentukan tempoh penyimpanan.** Banyak rejim pematuhan memerlukan penyimpanan selama berbilang tahun. Rancang pertumbuhan resit (setiap resit bersaiz ~500 bait; ejen yang membuat 10K panggilan sehari menghasilkan ~1.8 GB setahun).
- [ ] **Dokumentasikan perkara yang tidak diliputi oleh resit.** Resit membuktikan atribusi, integriti dan susunan. Buku panduan operasi anda perlu menyenaraikan dengan jelas kawalan tambahan (pengesahan input, penguatkuasaan dasar, pengehadan kadar, infrastruktur identiti) yang melengkapi resit dalam pendekatan tadbir urus anda.

### Ada Lagi Soalan tentang Melindungi Ejen AI?

Sertai [Discord Microsoft Foundry](https://aka.ms/ai-agents/discord) untuk berkenalan dengan pelajar lain, menghadiri sesi waktu pejabat dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Melangkaui Pelajaran Ini

Pelajaran ini merangkumi penandatanganan resit tunggal dan jujukan berantai cincangan. Primitif yang sama boleh digabungkan menjadi beberapa corak yang lebih canggih, yang mungkin anda temui apabila pendekatan tadbir urus anda semakin matang:

- **Pendedahan terpilih.** Apabila medan resit dikomit secara berasingan (pepohon Merkle gaya RFC 6962), anda boleh mendedahkan medan tertentu kepada juruaudit tertentu dan membuktikan bahawa medan lain tidak berubah tanpa mendedahkannya. Berguna apabila resit yang sama perlu memenuhi audit menyeluruh (yang memerlukan kelengkapan) dan peraturan pengurangan data seperti GDPR (yang mahu juruaudit melihat sekadar yang perlu).
- **Pembatalan resit.** Jika kunci penandatanganan dikompromi, anda memerlukan cara untuk menandakan semua resit yang ditandatangani oleh kunci itu sebagai tidak dipercayai mulai suatu masa tertentu. Corak standard: kunci penandatanganan berjangka pendek berserta senarai pembatalan yang diterbitkan, atau log ketelusan dengan entri pembatalan.
- **Resit dua hala / tandatangan berasingan.** Sesetengah pelaksanaan membahagikan muatan bertandatangan kepada bahagian prapelaksanaan (`authorization_*`) dan pascapelaksanaan (`result_*`) dengan tandatangan berasingan, berguna apabila keputusan kebenaran dan hasil yang diperhatikan dihasilkan oleh pelaku yang berlainan atau pada masa yang berlainan. Ini boleh digabungkan secara tambahan di atas format resit yang diajar dalam pelajaran ini.
- **Penggubahan muatan.** Resit mengedapkan apa sahaja bait yang anda letakkan dalam `result_hash`. Muatan dunia sebenar selalunya lebih kaya daripada hasil satu panggilan alat: penaakulan prakeputusan (ramalan model, pilihan yang dipertimbangkan, bukti dan kelengkapannya, pendekatan risiko, rantaian akauntabiliti, hasil gerbang) semuanya boleh diletakkan dalam muatan yang dimeterai oleh satu resit. Ini mengekalkan format resit yang minimum sambil membolehkan skema muatan berkembang mengikut domain.
- **Pematuhan silang pelaksanaan.** Berbilang pelaksanaan bebas bagi format resit yang sama (Python, TypeScript, Rust, Go) mengesahkan satu sama lain menggunakan vektor ujian bersama. Jika anda membina pelaksanaan sendiri, pengesahan terhadap vektor yang diterbitkan mengesahkan keserasian wayar.
- **Migrasi pascakuantum.** Ed25519 digunakan secara meluas hari ini tetapi tidak tahan kuantum. Label `alg` sahaja bukanlah migrasi: profil mesti mentakrifkan pengekodan kunci ML-DSA, bait bertandatangan kanonik, pengesahan, dasar pihak yang bergantung padanya, ketahanan terhadap penurunan taraf dan semantik peralihan. Rancang dan uji peralihan tandatangan berganda berdasarkan vektor bersama sebelum membuat tuntutan keserasian.

## Sumber Tambahan

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Draf Internet IETF: Resit Keputusan Bertandatangan untuk Kawalan Akses Mesin-ke-Mesin</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI Bertanggungjawab untuk Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Algoritma Tandatangan Digital Lengkung Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Skema Kanonisasi JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Ketelusan Sijil</a> (pembinaan pepohon Merkle yang digunakan oleh resit pendedahan terpilih)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Resit Keputusan Boleh Disahkan di Luar Talian</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vektor ujian pematuhan silang pelaksanaan</a> untuk format resit yang digunakan dalam pelajaran ini (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentasi PyNaCl</a> (Ed25519 dalam Python)

## Pelajaran Sebelumnya

[Mencipta Ejen AI Tempatan](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->