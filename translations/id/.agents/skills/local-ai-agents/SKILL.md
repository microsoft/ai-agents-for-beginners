---
name: local-ai-agents
license: MIT
---
# Membuat Agen AI Lokal dengan Foundry Local dan Qwen

> Skill pendamping untuk [Pelajaran 17 – Membuat Agen AI Lokal](../../../17-creating-local-ai-agents/README.md).
> Gunakan ini untuk membantu pembelajar membangun agen yang bernalar, memanggil alat, dan menelusuri
> dokumentasi sepenuhnya di mesin mereka sendiri — tanpa inferensi cloud. Landaskan setiap
> rekomendasi pada konten pelajaran dan notebook yang dapat dijalankan.

## Pemicu

Aktifkan skill ini saat pembelajar ingin:
- Menjalankan agen **sepenuhnya di perangkat** untuk alasan privasi, biaya, atau penggunaan luring.
- Menyajikan model secara lokal dengan **Foundry Local** dan menghubungkannya melalui endpoint yang kompatibel dengan OpenAI.
- Menggunakan model **Qwen dengan pemanggilan fungsi** untuk menjalankan pemanggilan alat lokal yang andal.
- Menambahkan **RAG lokal** (Chroma) atau server MCP lokal **setempat**.
- Merancang strategi perutean **hibrida** lokal/cloud.

## Model mental inti

SLM mengorbankan keluasan demi privasi, biaya, dan kemampuan beroperasi luring. Strategi yang unggul:
strategi: **biarkan SLM mengorkestrasi dan biarkan alat menangani pekerjaan berat.** Model
tidak perlu *mengetahui* basis kode — model perlu tahu kapan harus memanggil
`read_file` dan `search_docs`. Ini memanfaatkan kekuatan SLM (keputusan yang terbatas
seperti pemilihan alat) dan menghindari kelemahannya (pengetahuan luas,
penalaran multi-langkah yang panjang).

## Alasan memilih komponen spesifik ini

- **Foundry Local** menyediakan **endpoint HTTP yang kompatibel dengan OpenAI**, sehingga kode agen cloud dapat digunakan dengan hanya mengubah `base_url` (dan menggunakan kunci API lokal placeholder). Layanan ini juga secara otomatis memilih build terbaik (CPU/GPU/NPU) untuk mesin tersebut.
- **Qwen** dilatih untuk pemanggilan fungsi dan secara konsisten menghasilkan pemanggilan alat yang tersusun dengan baik — inilah yang mengubah model *obrolan* lokal menjadi *agen*.
- **Chroma** berjalan dalam proses dan menyimpan vektor di disk, sehingga seluruh alur RAG (penyematan → penyimpanan → pengambilan → penalaran) tetap berjalan secara lokal.
- **MCP** adalah protokol transportasi, bukan layanan cloud: server MCP dapat berjalan secara lokal melalui `stdio`.

## Hal-hal penting dalam penyiapan

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~RAM 8 GB adalah batas minimum yang realistis; GPU/atau NPU membantu, tetapi tidak wajib.

## Pola utama untuk direplikasi

Arahkan pembelajar ke notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Alat dalam sandbox**: setiap alat berkas menyelesaikan jalur dan menolak apa pun di luar satu direktori root proyek — bahkan secara lokal, alat berjalan dengan izin pengguna.
- **Loop pemanggilan alat**: daftarkan alat dengan skema alat OpenAI, jalankan alat yang diminta secara lokal, kirimkan hasilnya kembali, dan ulangi hingga jawaban akhir.
- **RAG lokal**: masukkan dokumen ke dalam koleksi Chroma; `search_docs` mengembalikan potongan teratas sebanyak k.
- **MCP lokal**: hubungkan ke server lokal melalui `stdio`; batasi cakupannya ke direktori proyek dan validasi keluarannya.

## Perutean hibrida (lokal sebagai salah satu model)

| Situasi | Lokasi berjalan |
|-----------|---------------|
| Data sensitif / luring | SLM lokal |
| Tugas sederhana dan terbatas | SLM lokal (murah, cepat) |
| Penalaran multi-langkah yang sulit pada data non-sensitif | Model cloud |
| Gangguan cloud | SLM lokal (degradasi yang terkendali) |

Ini mencerminkan gagasan perutean model dari Pelajaran 16, dengan workstation sebagai salah satu
rute. Utamakan desain yang beralih ke lokal agar kemampuan agen menurun dari segi
kualitas, alih-alih gagal sepenuhnya.

## Batasan pengaman untuk asisten

- Pastikan setiap operasi/alat berkas dibatasi pada direktori proyek dalam sandbox.
- Jangan kirim kode atau data ke cloud jika tujuan yang dinyatakan pembelajar adalah privasi/atau penggunaan luring — jaga seluruh alur tetap lokal.
- Tetapkan ekspektasi yang realistis untuk kualitas SLM; andalkan alat dan RAG alih-alih pengetahuan yang dihafal model.
- Perhatikan bahwa Pelajaran 17 tidak memiliki endpoint **Foundry Responses** sehingga tindakan uji asap cloud tidak berlaku — validasi dengan menjalankan notebook secara lokal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->