---
name: local-ai-agents
license: MIT
---
# Membuat Agen AI Lokal dengan Foundry Local dan Qwen

> Keterampilan pendamping untuk [Pelajaran 17 – Membuat Agen AI Lokal](../../../17-creating-local-ai-agents/README.md).
> Gunakan ini untuk membantu pembelajar membangun agen yang dapat bernalar, memanggil alat, dan mencari
> dokumentasi sepenuhnya di mesin mereka sendiri — tanpa inferensi awan. Dasarkan setiap
> rekomendasi pada konten pelajaran dan notebook yang dapat dijalankan.

## Pemicu

Aktifkan keterampilan ini ketika pembelajar ingin:
- Menjalankan agen **sepenuhnya di perangkat** untuk alasan privasi, biaya, atau offline.
- Menyajikan model secara lokal dengan **Foundry Local** dan menghubungkan melalui endpoint yang kompatibel dengan OpenAI.
- Menggunakan model **pemanggilan fungsi Qwen** untuk menggerakkan panggilan alat lokal yang andal.
- Menambahkan **RAG lokal** (Chroma) atau **server MCP lokal**.
- Merancang strategi pengaturan **hibrida** lokal/awan.

## Model mental inti

SLM menukar jangkauan dengan privasi, biaya, dan operasi offline. Strategi kemenangan:
**biarkan SLM mengatur dan biarkan alat melakukan pekerjaan berat.** The
model tidak perlu *mengetahui* basis kode — model perlu tahu kapan memanggil
`read_file` dan `search_docs`. Itu sesuai dengan kekuatan SLM (keputusan terbatas
seperti pemilihan alat) dan menjauh dari kelemahannya (pengetahuan luas, penalaran lompat-multi panjang).


## Mengapa bagian-bagian khusus ini

- **Foundry Local** mengekspos sebuah **endpoint HTTP kompatibel OpenAI**, sehingga kode agen cloud dipindahkan hanya dengan mengubah `base_url` (dan menggunakan kunci API placeholder lokal). Ia juga secara otomatis memilih build terbaik (CPU/GPU/NPU) untuk mesin.
- Model **Qwen** dilatih untuk pemanggilan fungsi dan secara konsisten mengeluarkan panggilan alat yang terstruktur dengan baik — inilah yang mengubah model *chat* lokal menjadi *agen* lokal.
- **Chroma** berjalan dalam proses dan menyimpan vektor di disk, sehingga seluruh pipeline RAG (embed → simpan → ambil → beralasan) tetap lokal.
- **MCP** adalah transportasi, bukan layanan cloud: server MCP dapat dijalankan secara lokal melalui `stdio`.

## Hal-hal penting dalam pengaturan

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

Sekitar 8 GB RAM adalah minimum realistis; GPU/NPU membantu tapi tidak wajib.

## Pola utama untuk direplikasi

Arahkan pembelajar ke notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Alat berlakon pasir**: setiap alat file menyelesaikan path dan menolak apa pun di luar root proyek tunggal — bahkan secara lokal, alat berjalan dengan izin pengguna.
- **Loop pemanggilan alat**: daftarkan alat dengan skema alat OpenAI, jalankan alat yang diminta secara lokal, masukkan hasilnya kembali, ulangi sampai jawaban akhir.
- **RAG Lokal**: upsert dokumen ke koleksi Chroma; `search_docs` mengembalikan chunk top-k.
- **MCP Lokal**: sambungkan ke server lokal melalui `stdio`; batasi ruang lingkup ke direktori proyek dan validasi keluarannya.

## Routing hybrid (lokal sebagai salah satu model)

| Situasi | Dimana berjalan |
|-----------|---------------|
| Data sensitif / offline | SLM Lokal |
| Tugas sederhana, terbatas | SLM Lokal (murah, cepat) |
| Penalaran multi-lompat sulit pada data tidak sensitif | Model cloud |
| Gangguan cloud | SLM Lokal (degradasi terkelola) |

Ini mencerminkan ide routing model dari Pelajaran 16, dengan workstation sebagai
salah satu rute. Pilih desain yang kembali ke lokal sehingga agen menurun
dalam kualitas daripada gagal total.

## Penjaga untuk asisten

- Jaga setiap operasi file/alat agar dibatasi di direktori proyek berlakon pasir.
- Jangan kirim kode atau data ke cloud saat tujuan pembelajar adalah privasi/offline — jaga seluruh pipeline tetap lokal.
- Tetapkan ekspektasi realistis untuk kualitas SLM; andalkan alat dan RAG daripada pengetahuan model yang dihafal.
- Catat bahwa Pelajaran 17 **tidak memiliki** endpoint Respons Foundry, jadi aksi smoke-test cloud tidak berlaku — lakukan validasi dengan menjalankan notebook secara lokal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->