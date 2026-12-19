---
name: jupyter-notebook
---
# Kemahiran Jupyter Notebook

Cipta notebook Jupyter yang kemas dan boleh dihasilkan semula untuk dua kegunaan utama:

- Eksperimen dan analisis penerokaan
- Tutorial dan panduan berorientasikan pengajaran

Utamakan templat yang disertakan dan skrip pembantu untuk mendapatkan struktur yang konsisten serta mengurangkan kesilapan JSON.

## Bila hendak digunakan
- Cipta `.ipynb` notebook baharu dari awal.
- Tukarkan nota atau skrip kasar menjadi notebook berstruktur.
- Susun semula notebook sedia ada agar lebih mudah dihasilkan semula dan diimbas.
- Bina eksperimen atau tutorial yang akan dibaca atau dijalankan semula oleh orang lain.

## Carta keputusan
- Jika permintaan bersifat penerokaan, analitis atau dipacu hipotesis, pilih `experiment`.
- Jika permintaan bersifat pengajaran, langkah demi langkah atau khusus untuk khalayak tertentu, pilih `tutorial`.
- Jika mengedit notebook sedia ada, anggapnya sebagai kerja menyusun semula: kekalkan tujuannya dan perbaik strukturnya.

## Laluan kemahiran (tetapkan sekali)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Kemahiran untuk pengguna dipasang di `$CODEX_HOME/skills` (lalai: `~/.codex/skills`).

## Aliran kerja
1. Tetapkan tujuan.
Kenal pasti jenis notebook: `experiment` atau `tutorial`.
Catat objektif, khalayak dan maksud "selesai".

2. Sediakan rangka daripada templat.
Gunakan skrip pembantu supaya tidak perlu menulis JSON notebook mentah secara manual.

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

3. Isi notebook dengan langkah kecil yang boleh dijalankan.
Pastikan setiap sel kod tertumpu pada satu langkah.
Tambahkan sel Markdown ringkas yang menerangkan tujuan dan hasil yang dijangkakan.
Elakkan output yang besar dan berserabut jika ringkasan pendek sudah memadai.

4. Gunakan pola yang sesuai.
Untuk eksperimen, ikut `references/experiment-patterns.md`.
Untuk tutorial, ikut `references/tutorial-patterns.md`.

5. Edit dengan selamat apabila menggunakan notebook sedia ada.
Kekalkan struktur notebook; elakkan menyusun semula sel kecuali jika ia memperbaik jalan cerita dari atas ke bawah.
Utamakan suntingan terarah berbanding penulisan semula sepenuhnya.
Jika perlu mengedit JSON mentah, semak `references/notebook-structure.md` dahulu.

6. Sahkan hasilnya.
Jalankan notebook dari atas ke bawah apabila persekitaran membenarkannya.
Jika pelaksanaan tidak dapat dilakukan, nyatakan dengan jelas dan terangkan cara mengesahkannya secara setempat.
Gunakan senarai semak semakan akhir dalam `references/quality-checklist.md`.

## Templat dan skrip pembantu
- Templat terletak di `assets/experiment-template.ipynb` dan `assets/tutorial-template.ipynb`.
- Skrip pembantu memuatkan templat, mengemas kini sel tajuk dan menulis notebook.

Laluan skrip:
- `$JUPYTER_NOTEBOOK_CLI` (lalai yang dipasang: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Konvensyen fail sementara dan output
- Gunakan `tmp/jupyter-notebook/` untuk fail perantaraan; padamkannya setelah selesai.
- Simpan artifak akhir di bawah `output/jupyter-notebook/` apabila bekerja dalam repositori ini.
- Gunakan nama fail yang stabil dan deskriptif (contohnya, `ablation-temperature.ipynb`).

## Kebergantungan (pasang hanya apabila perlu)
Utamakan `uv` untuk pengurusan kebergantungan.

Pakej Python pilihan untuk pelaksanaan notebook secara setempat:

```bash
uv pip install jupyterlab ipykernel
```

Skrip rangka yang disertakan hanya menggunakan pustaka standard Python dan tidak memerlukan kebergantungan tambahan.

## Persekitaran
Tiada pemboleh ubah persekitaran yang diperlukan.

## Peta rujukan
- `references/experiment-patterns.md`: struktur eksperimen dan heuristik.
- `references/tutorial-patterns.md`: struktur tutorial dan aliran pengajaran.
- `references/notebook-structure.md`: bentuk JSON notebook dan peraturan penyuntingan selamat.
- `references/quality-checklist.md`: senarai semak pengesahan akhir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->