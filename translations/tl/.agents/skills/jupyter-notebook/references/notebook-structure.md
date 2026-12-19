# Istruktura ng Notebook

Mga dokumentong JSON ang mga Jupyter notebook na may ganitong pangkalahatang anyo:

- `nbformat` at `nbformat_minor`
- `metadata`
- `cells` (isang listahan ng mga cell na markdown at code)

Kapag nag-e-edit ng `.ipynb` mga file gamit ang programmatic na paraan:

- Panatilihin `nbformat` at `nbformat_minor` mula sa template.
- Panatilihin ang `cells` bilang isang nakaayos na listahan; huwag baguhin ang pagkakasunod-sunod maliban kung sinasadya.
- Para sa mga code cell, itakda ang `execution_count` sa `null` kapag hindi alam.
- Para sa mga code cell, itakda ang `outputs` sa isang walang lamang listahan kapag bumubuo ng panimulang balangkas.
- Para sa mga markdown cell, panatilihin ang `cell_type="markdown"` at `metadata={}`.

Mas mainam na bumuo ng panimulang balangkas mula sa mga nakapaketeng template o `new_notebook.py` (halimbawa, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) sa halip na mano-manong gumawa ng hilaw na JSON ng notebook.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->