# Estrutura dos notebooks

Os notebooks Jupyter são documentos JSON com a seguinte estrutura de alto nível:

- `nbformat` e `nbformat_minor`
- `metadata`
- `cells` (uma lista de células Markdown e de código)

Ao editar `.ipynb` ficheiros

- Mantenha `nbformat` e `nbformat_minor` do modelo.
- Mantenha `cells` como uma lista ordenada; não reordene, a menos que seja intencional.
- Nas células de código, defina `execution_count` como `null` quando desconhecido.
- Nas células de código, defina `outputs` como uma lista vazia ao criar a estrutura.
- Nas células Markdown, mantenha `cell_type="markdown"` e `metadata={}`.

Prefira criar a estrutura a partir dos modelos incluídos ou `new_notebook.py` (por exemplo, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) em vez de escrever manualmente JSON bruto de notebooks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->