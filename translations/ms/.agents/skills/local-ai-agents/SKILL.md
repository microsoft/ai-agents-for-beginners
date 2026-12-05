---
name: local-ai-agents
license: MIT
description: 'Bina ejen AI lokal-pertama yang berjalan sepenuhnya pada stesen kerja
  pembangun dengan Microsoft Foundry Local dan model pemanggilan fungsi Qwen. Merangkumi
  Model Bahasa Kecil (SLM), titik akhir tempatan yang serasi dengan OpenAI, alat tempatan
  yang berpasir, RAG tempatan dengan Chroma, pelayan MCP tempatan, penghalaan hibrid
  awan/tempatan, serta pertukaran privasi/kos/talian luar. Berdasarkan Pelajaran 17
  AI Agents for Beginners. GUNA UNTUK: menjalankan ejen secara tempatan, ejen luar
  talian, ejen dalam peranti, Foundry Local, pemanggilan fungsi Qwen, pemanggilan
  alat tempatan, RAG tempatan, pangkalan data vektor Chroma, pelayan MCP tempatan,
  ejen yang mengekalkan privasi, ejen hibrid tempatan dan awan, ejen model bahasa
  kecil, pembantu kejuruteraan di mesin saya. JANGAN GUNA UNTUK: menyebarkan ejen
  ke awan secara berskala (gunakan deploying-scalable-agents / Pelajaran 16), membina
  konsep ejen pertama anda (Pelajaran 01), ejen yang dihoskan di Foundry (awan), penyediaan
  inferens sisi pelayan / kluster GPU.'
---
# Mewujudkan Ejen AI Tempatan dengan Foundry Local dan Qwen

> Kemahiran pendamping untuk [Pelajaran 17 – Mewujudkan Ejen AI Tempatan](../../../17-creating-local-ai-agents/README.md).
> Gunakannya untuk membantu pelajar membina ejen yang berfikir, memanggil alat, dan mencari
> dokumentasi sepenuhnya pada mesin mereka sendiri — tiada inferens awan. Asaskan setiap
> cadangan dalam kandungan pelajaran dan buku nota yang boleh dijalankan.

## Pencetus

Aktifkan kemahiran ini apabila pelajar ingin:
- Menjalankan ejen **sepenuhnya di peranti** demi privasi, kos, atau sebab tanpa sambungan.
- Menyediakan model secara tempatan dengan **Foundry Local** dan bersambung menerusi titik akhir yang serasi OpenAI.
- Menggunakan model **Qwen panggil-fungsi** untuk memacu panggilan alat tempatan yang boleh dipercayai.
- Menambah **RAG tempatan** (Chroma) atau **pelayan MCP tempatan**.
- Mereka bentuk strategi penghalaan **hibrid** tempatan/awan.

## Model mental teras

SLM menukar keluasan untuk privasi, kos, dan operasi tanpa sambungan. Strategi menang:
**biarkan SLM mengorkestrasi dan biarkan alat melakukan kerja berat.** Model
tidak perlu *mengetahui* asas kod — ia perlu tahu bila hendak memanggil
`read_file` dan `search_docs`. Ini bermain pada kekuatan SLM (keputusan terhad
seperti pemilihan alat) dan menjauhkannya dari kelemahan (pengetahuan luas, kerangka pemikiran pelbagai lompatan panjang).


## Mengapa kepingan tertentu ini

- **Foundry Local** mendedahkan **titik akhir HTTP serasi OpenAI**, jadi kod ejen awan dipindahkan dengan menukar hanya `base_url` (dan menggunakan kunci API tempat letak tempatan). Ia juga secara automatik memilih binaan terbaik (CPU/GPU/NPU) untuk mesin itu.
- Model **Qwen** dilatih untuk panggilan fungsi dan menghasilkan panggilan alat yang terbentuk dengan baik secara konsisten — inilah yang mengubah model *chat* tempatan menjadi ejen *tempatan*.
- **Chroma** berjalan dalam proses dan menyimpan vektor pada cakera, jadi keseluruhan saluran RAG (embed → simpan → ambil → berfikir) kekal tempatan.
- **MCP** adalah pengangkut, bukan perkhidmatan awan: pelayan MCP boleh berjalan secara tempatan melalui `stdio`.

## Keperluan pemasangan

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

~8 GB RAM adalah minimum yang realistik; GPU/NPU membantu tetapi tidak wajib.

## Corak utama untuk ditonjolkan semula

Tunjukkan pelajar kepada buku nota
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Alat berpasir**: setiap alat fail menyelesaikan laluan dan menolak apa-apa di luar akar projek tunggal — walaupun secara tempatan, alat berjalan dengan kebenaran pengguna.
- **Gelung panggilan alat**: daftar alat dengan skema alat OpenAI, jalankan alat yang diminta secara tempatan, berikan hasil kembali, ulang sehingga jawapan akhir diperoleh.
- **RAG tempatan**: tambahkan dokumen ke dalam koleksi Chroma; `search_docs` mengembalikan kepingan top-k.
- **MCP tempatan**: sambung ke pelayan tempatan melalui `stdio`; fokuskan pada direktori projek dan sahkan keluarannya.

## Penghalaan hibrid (tempatan sebagai salah satu model)

| Situasi | Tempat ianya dijalankan |
|-----------|---------------|
| Data sensitif / luar talian | SLM Tempatan |
| Tugas mudah, terhad | SLM Tempatan (murah, pantas) |
| Pemikiran multi-lompatan sukar pada data tidak sensitif | Model Awan |
| Gangguan awan | SLM Tempatan (penurunan bertahap yang baik) |

Ini mencerminkan idea penghalaan model dari Pelajaran 16, dengan stesen kerja sebagai salah
satu laluan. Utamakan reka bentuk yang kembali kepada tempatan supaya ejen menurun
kualitinya daripada gagal sepenuhnya.

## Garis panduan untuk pembantu

- Pastikan setiap operasi fail/alat tertakluk kepada direktori projek berpasir.
- Jangan hantarkan kod atau data ke awan apabila matlamat pelajar dinyatakan adalah privasi/luar talian — pastikan keseluruhan saluran setempat.
- Tetapkan jangkaan realistik untuk kualiti SLM; bergantung kepada alat dan RAG daripada pengetahuan yang diingati model.
- Ambil perhatian bahawa Pelajaran 17 tidak mempunyai titik akhir Foundry Responses, jadi tindakan ujian asap awan tidak terpakai — sahkan dengan menjalankan buku nota secara tempatan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->