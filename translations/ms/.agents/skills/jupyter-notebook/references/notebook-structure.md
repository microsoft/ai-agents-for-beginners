# Struktur Notebook

Notebook Jupyter ialah dokumen JSON dengan bentuk aras tinggi berikut:

- `nbformat` dan `nbformat_minor`
- `metadata`
- `cells` (senarai sel Markdown dan kod)

Apabila mengedit `.ipynb` fail secara programatik:

- Kekalkan `nbformat` dan `nbformat_minor` daripada templat.
- Pastikan `cells` sebagai senarai tersusun; jangan susun semula melainkan disengajakan.
- Bagi sel kod, tetapkan `execution_count` kepada `null` apabila tidak diketahui.
- Bagi sel kod, tetapkan `outputs` kepada senarai kosong semasa menyediakan rangka.
- Bagi sel Markdown, kekalkan `cell_type="markdown"` dan `metadata={}`.

Utamakan penyediaan rangka daripada templat yang disertakan atau `new_notebook.py` (contohnya, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) daripada menulis JSON notebook mentah secara manual.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->