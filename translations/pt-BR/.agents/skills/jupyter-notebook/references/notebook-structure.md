# Estrutura do notebook

Os notebooks Jupyter são documentos JSON com esta estrutura de alto nível:

- `nbformat` e `nbformat_minor`
- `metadata`
- `cells` (uma lista de células Markdown e de código)

Ao editar `.ipynb` arquivos de forma programática:

- Preserve `nbformat` e `nbformat_minor` do modelo.
- Mantenha `cells` como uma lista ordenada; não reordene, a menos que seja intencional.
- Para células de código, defina `execution_count` como `null` quando desconhecido.
- Para células de código, defina `outputs` como uma lista vazia ao criar a estrutura inicial.
- Para células Markdown, mantenha `cell_type="markdown"` e `metadata={}`.

Prefira criar a estrutura inicial usando os modelos incluídos ou `new_notebook.py` (por exemplo, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) em vez de escrever manualmente o JSON bruto do notebook.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->