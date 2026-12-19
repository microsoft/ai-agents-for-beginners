# Struktur Notebook

Notebook Jupyter adalah dokumen JSON dengan bentuk umum berikut:

- `nbformat` dan `nbformat_minor`
- `metadata`
- `cells` (daftar sel markdown dan kode)

Saat mengedit `.ipynb` file secara terprogram:

- Pertahankan `nbformat` dan `nbformat_minor` dari templat.
- Pertahankan `cells` sebagai daftar berurutan; jangan mengubah urutannya kecuali memang disengaja.
- Untuk sel kode, atur `execution_count` menjadi `null` jika tidak diketahui.
- Untuk sel kode, atur `outputs` menjadi daftar kosong saat membuat kerangka.
- Untuk sel markdown, pertahankan `cell_type="markdown"` dan `metadata={}`.

Sebaiknya gunakan kerangka dari templat bawaan atau `new_notebook.py` (misalnya, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) alih-alih menulis JSON notebook mentah secara manual.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->