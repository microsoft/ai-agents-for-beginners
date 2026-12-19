---
name: jupyter-notebook
---
# Habilidade para Jupyter Notebook

Crie notebooks Jupyter limpos e reproduzíveis para dois modos principais:

- Experimentos e análise exploratória
- Tutoriais e explicações voltadas ao ensino

Prefira os modelos incluídos e o script auxiliar para manter uma estrutura consistente e evitar erros de JSON.

## Quando usar
- Crie um novo `.ipynb` notebook do zero.
- Converta anotações ou scripts preliminares em um notebook estruturado.
- Refatore um notebook existente para torná-lo mais reproduzível e fácil de percorrer.
- Crie experimentos ou tutoriais que serão lidos ou executados novamente por outras pessoas.

## Árvore de decisão
- Se a solicitação for exploratória, analítica ou orientada por hipóteses, escolha `experiment`.
- Se a solicitação for instrucional, passo a passo ou voltada a um público específico, escolha `tutorial`.
- Se estiver editando um notebook existente, trate-o como uma refatoração: preserve a intenção e melhore a estrutura.

## Caminho da habilidade (configurado uma vez)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

As habilidades no escopo do usuário são instaladas em `$CODEX_HOME/skills` (padrão: `~/.codex/skills`).

## Fluxo de trabalho
1. Defina claramente o objetivo.
Identifique o tipo de notebook: `experiment` ou `tutorial`.
Registre o objetivo, o público e como será o resultado esperado.

2. Crie a estrutura a partir do modelo.
Use o script auxiliar para evitar criar manualmente o JSON bruto do notebook.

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

3. Preencha o notebook com etapas pequenas e executáveis.
Mantenha cada célula de código focada em uma única etapa.
Adicione células Markdown curtas que expliquem o objetivo e o resultado esperado.
Evite saídas grandes e ruidosas quando um resumo curto for suficiente.

4. Aplique o padrão adequado.
Para experimentos, siga `references/experiment-patterns.md`.
Para tutoriais, siga `references/tutorial-patterns.md`.

5. Edite com segurança ao trabalhar com notebooks existentes.
Preserve a estrutura do notebook; evite reordenar as células, a menos que isso melhore a narrativa do início ao fim.
Prefira edições pontuais a reescritas completas.
Se precisar editar o JSON bruto, revise `references/notebook-structure.md` antes.

6. Valide o resultado.
Execute o notebook do início ao fim quando o ambiente permitir.
Se não for possível executar, informe isso explicitamente e explique como validar localmente.
Use a lista de verificação final em `references/quality-checklist.md`.

## Modelos e script auxiliar
- Os modelos ficam em `assets/experiment-template.ipynb` e `assets/tutorial-template.ipynb`.
- O script auxiliar carrega um modelo, atualiza a célula do título e grava um notebook.

Caminho do script:
- `$JUPYTER_NOTEBOOK_CLI` (padrão instalado: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Convenções para arquivos temporários e de saída
- Use `tmp/jupyter-notebook/` para arquivos intermediários; exclua-os ao terminar.
- Grave os artefatos finais em `output/jupyter-notebook/` ao trabalhar neste repositório.
- Use nomes de arquivo estáveis e descritivos (por exemplo, `ablation-temperature.ipynb`).

## Dependências (instale somente quando necessário)
Prefira `uv` para gerenciar dependências.

Pacotes Python opcionais para executar notebooks localmente:

```bash
uv pip install jupyterlab ipykernel
```

O script de estrutura incluído usa apenas a biblioteca padrão do Python e não exige dependências extras.

## Ambiente
Não há variáveis de ambiente obrigatórias.

## Mapa de referências
- `references/experiment-patterns.md`: estrutura e heurísticas para experimentos.
- `references/tutorial-patterns.md`: estrutura de tutoriais e fluxo de ensino.
- `references/notebook-structure.md`: formato JSON de notebooks e regras para edição segura.
- `references/quality-checklist.md`: lista de verificação para validação final.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->