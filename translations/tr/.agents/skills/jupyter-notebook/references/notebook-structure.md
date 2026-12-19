# Not Defterinin Yapısı

Jupyter not defterleri şu üst düzey yapıya sahip JSON belgeleridir:

- `nbformat` ve `nbformat_minor`
- `metadata`
- `cells` (markdown ve kod hücrelerinin listesi)

Düzenlerken `.ipynb` dosyalarını programlı olarak:

- Koruyun `nbformat` ve `nbformat_minor` şablondakileri.
- Tutun `cells` sıralı bir liste olarak; bilinçli bir tercih olmadıkça sıralamayı değiştirmeyin.
- Kod hücrelerinde `execution_count` değerini `null` bilinmiyorsa ayarlayın.
- Kod hücrelerinde `outputs` iskelet oluştururken boş bir liste olarak ayarlayın.
- Markdown hücrelerinde `cell_type="markdown"` ve `metadata={}`.

Birlikte sunulan şablonlardan veya `new_notebook.py` (örneğin, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) ham not defteri JSON'unu elle yazmak yerine bunlardan yararlanarak iskelet oluşturmayı tercih edin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->