---
name: local-ai-agents
license: MIT
---
# Membina Ejen AI Tempatan dengan Foundry Local dan Qwen

> Kemahiran pendamping untuk [Pelajaran 17 – Membina Ejen AI Tempatan](../../../17-creating-local-ai-agents/README.md).
> Gunakannya untuk membantu pelajar membina ejen yang menaakul, memanggil alat dan mencari
> dokumentasi sepenuhnya pada mesin mereka sendiri — tanpa inferens awan. Asaskan setiap
> cadangan pada kandungan pelajaran dan buku nota yang boleh dijalankan.

## Pencetus

Aktifkan kemahiran ini apabila pelajar mahu:
- Menjalankan ejen **sepenuhnya pada peranti** demi privasi, penjimatan kos atau penggunaan luar talian.
- Menyediakan model secara setempat dengan **Foundry Local** dan menyambungkannya melalui titik akhir yang serasi dengan OpenAI.
- Menggunakan model **Qwen untuk panggilan fungsi** bagi mengendalikan panggilan alat setempat yang boleh diharap.
- Menambah **RAG setempat** (Chroma) atau pelayan MCP **setempat.**.
- Mereka bentuk strategi penghalaan **hibrid** setempat//awan.

## Model mental teras

SLM mengorbankan keluasan demi privasi, kos dan operasi luar talian. Strategi
yang berkesan: **biarkan SLM menyelaraskan tugas dan biarkan alat melakukan kerja berat.** Model
tidak perlu *mengetahui* pangkalan kod — model hanya perlu tahu bila hendak memanggil
`read_file` dan `search_docs`. Ini memanfaatkan kekuatan SLM (keputusan yang terbatas
seperti pemilihan alat) dan mengelakkan kelemahannya (pengetahuan luas dan penaakulan berbilang langkah yang panjang
.).

## Mengapa komponen khusus ini

- **Foundry Local** menyediakan **titik akhir HTTP yang serasi dengan OpenAI**, supaya kod ejen awan boleh digunakan semula dengan hanya menukar `base_url` (dan menggunakan kunci API setempat pemegang tempat). Ia juga memilih binaan terbaik secara automatik (CPU/GPU/NPU) untuk mesin tersebut.
- **Model** Qwen dilatih untuk panggilan fungsi dan secara konsisten menghasilkan panggilan alat yang tersusun dengan baik — inilah yang menukar model *sembang* setempat menjadi ejen *setempat.*.
- **Chroma** berjalan dalam proses dan menyimpan vektor pada cakera, jadi keseluruhan saluran paip RAG (benam → simpan → dapatkan semula → buat penaakulan) kekal setempat.
- **MCP** ialah protokol pengangkutan, bukannya perkhidmatan awan: pelayan MCP boleh berjalan secara setempat melalui `stdio`.

## Keperluan persediaan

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

~RAM 8 GB ialah minimum yang munasabah; GPU atau/NPU membantu tetapi tidak wajib.

## Corak utama untuk ditiru

Arahkan pelajar kepada buku nota
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Alat berkotak pasir**: setiap alat fail menyelesaikan laluan dan menolak apa-apa yang berada di luar satu direktori akar projek — walaupun secara setempat, alat berjalan dengan kebenaran pengguna.
- **Gelung panggilan alat**: daftarkan alat menggunakan skema alat OpenAI, laksanakan alat yang diminta secara setempat, hantar hasil kembali dan ulangi sehingga jawapan akhir diberikan.
- **RAG setempat**: masukkan atau kemas kini dokumen dalam koleksi Chroma; `search_docs` mengembalikan cebisan teratas mengikut k.
- **MCP setempat**: sambung ke pelayan setempat melalui `stdio`; hadkannya kepada direktori projek dan sahkan outputnya.

## Penghalaan hibrid (setempat sebagai salah satu model)

| Situasi | Lokasi pelaksanaan |
|-----------|---------------|
| Data sensitif / luar talian | SLM setempat |
| Tugas ringkas dan terbatas | SLM setempat (murah, pantas) |
| Penaakulan berbilang langkah yang sukar pada data tidak sensitif | Model awan |
| Gangguan awan | SLM setempat (pengurangan keupayaan secara terkawal) |

Ini mencerminkan idea penghalaan model daripada Pelajaran 16, dengan stesen kerja sebagai salah satu
laluan. Utamakan reka bentuk yang beralih kepada setempat supaya kualiti ejen merosot
dan bukannya gagal sepenuhnya.

## Langkah perlindungan untuk pembantu

- Pastikan setiap operasi alat/fail dihadkan kepada direktori projek berkotak pasir.
- Jangan hantar kod atau data ke awan apabila matlamat yang dinyatakan pelajar ialah privasi/atau penggunaan luar talian — pastikan keseluruhan saluran paip kekal setempat.
- Tetapkan jangkaan yang realistik tentang kualiti SLM; bergantunglah pada alat dan RAG, bukannya pengetahuan yang dihafal oleh model.
- Perhatikan bahawa Pelajaran 17 tidak mempunyai titik akhir **Foundry Responses** maka tindakan ujian asap awan tidak terpakai — sahkan dengan menjalankan buku nota secara setempat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->