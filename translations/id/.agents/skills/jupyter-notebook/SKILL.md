---
name: jupyter-notebook
---
# Keahlian Jupyter Notebook

Buat notebook Jupyter yang rapi dan dapat direproduksi untuk dua mode utama:

- Eksperimen dan analisis eksploratif
- Tutorial dan panduan untuk pengajaran

Utamakan templat yang disertakan dan skrip bantuan agar strukturnya konsisten dan kesalahan JSON lebih sedikit.

## Kapan digunakan
- Buat `.ipynb` notebook baru dari awal.
- Ubah catatan atau skrip kasar menjadi notebook yang terstruktur.
- Refaktor notebook yang sudah ada agar lebih mudah direproduksi dan dipindai.
- Buat eksperimen atau tutorial yang akan dibaca atau dijalankan ulang oleh orang lain.

## Pohon keputusan
- Jika permintaannya bersifat eksploratif, analitis, atau berorientasi hipotesis, pilih `experiment`.
- Jika permintaannya bersifat instruksional, langkah demi langkah, atau ditujukan untuk audiens tertentu, pilih `tutorial`.
- Jika mengedit notebook yang sudah ada, perlakukan sebagai refaktor: pertahankan maksudnya dan perbaiki strukturnya.

## Lokasi keahlian (atur sekali)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Keahlian yang dicakup pengguna dipasang di `$CODEX_HOME/skills` (default: `~/.codex/skills`).

## Alur kerja
1. Tetapkan maksudnya.
Tentukan jenis notebook: `experiment` atau `tutorial`.
Catat tujuan, audiens, dan seperti apa hasil yang dianggap "selesai".

2. Buat kerangka dari templat.
Gunakan skrip bantuan agar tidak perlu menulis JSON notebook mentah secara manual.

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. Isi notebook dengan langkah-langkah kecil yang dapat dijalankan.
Fokuskan setiap sel kode pada satu langkah.
Tambahkan sel Markdown singkat yang menjelaskan tujuan dan hasil yang diharapkan.
Hindari keluaran besar yang berisik jika ringkasan singkat sudah cukup.

4. Terapkan pola yang tepat.
Untuk eksperimen, ikuti `references/experiment-patterns.md`.
Untuk tutorial, ikuti `references/tutorial-patterns.md`.

5. Edit dengan aman saat bekerja dengan notebook yang sudah ada.
Pertahankan struktur notebook; hindari mengurutkan ulang sel kecuali hal itu memperbaiki alur dari awal hingga akhir.
Utamakan pengeditan terarah daripada penulisan ulang menyeluruh.
Jika harus mengedit JSON mentah, tinjau `references/notebook-structure.md` terlebih dahulu.

6. Validasi hasilnya.
Jalankan notebook dari awal hingga akhir jika lingkungan memungkinkan.
Jika eksekusi tidak memungkinkan, nyatakan dengan jelas dan jelaskan cara memvalidasinya secara lokal.
Gunakan daftar periksa pemeriksaan akhir di `references/quality-checklist.md`.

## Templat dan skrip bantuan
- Templat tersedia di `assets/experiment-template.ipynb` dan `assets/tutorial-template.ipynb`.
- Skrip bantuan memuat templat, memperbarui sel judul, lalu menulis notebook.

Lokasi skrip:
- `$JUPYTER_NOTEBOOK_CLI` (default terpasang: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Konvensi berkas sementara dan keluaran
- Gunakan `tmp/jupyter-notebook/` untuk berkas perantara; hapus setelah selesai.
- Simpan artefak final di `output/jupyter-notebook/` saat bekerja di repositori ini.
- Gunakan nama berkas yang stabil dan deskriptif (misalnya, `ablation-temperature.ipynb`).

## Dependensi (pasang hanya jika diperlukan)
Utamakan `uv` untuk pengelolaan dependensi.

Paket Python opsional untuk menjalankan notebook secara lokal:

```bash
uv pip install jupyterlab ipykernel
```

Skrip kerangka yang disertakan hanya menggunakan pustaka standar Python dan tidak memerlukan dependensi tambahan.

## Lingkungan
Tidak ada variabel lingkungan yang diwajibkan.

## Peta referensi
- `references/experiment-patterns.md`: struktur dan heuristik eksperimen.
- `references/tutorial-patterns.md`: struktur tutorial dan alur pengajaran.
- `references/notebook-structure.md`: bentuk JSON notebook dan aturan pengeditan yang aman.
- `references/quality-checklist.md`: daftar periksa validasi akhir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->