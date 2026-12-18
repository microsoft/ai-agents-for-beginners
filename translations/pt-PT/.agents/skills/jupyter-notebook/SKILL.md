---
name: jupyter-notebook
---
# Competência para notebooks Jupyter

Crie notebooks Jupyter limpos e reproduzíveis para dois modos principais:

- Experiências e análise exploratória
- Tutoriais e guias orientados para o ensino

Prefira os modelos incluídos e o script auxiliar para manter uma estrutura consistente e reduzir erros no JSON.

## Quando utilizar
- Crie um novo `.ipynb` notebook de raiz.
- Converta notas ou scripts preliminares num notebook estruturado.
- Refatore um notebook existente para o tornar mais reproduzível e fácil de percorrer.
- Crie experiências ou tutoriais que outras pessoas possam ler ou executar novamente.

## Árvore de decisão
- Se o pedido for exploratório, analítico ou orientado por hipóteses, escolha `experiment`.
- Se o pedido for instrutivo, passo a passo ou direcionado a um público específico, escolha `tutorial`.
- Se estiver a editar um notebook existente, trate-o como uma refatoração: preserve o objetivo e melhore a estrutura.

## Caminho da competência (definir uma vez)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

As competências instaladas ao nível do utilizador ficam em `$CODEX_HOME/skills` (por predefinição: `~/.codex/skills`).

## Fluxo de trabalho
1. Defina o objetivo.
Identifique o tipo de notebook: `experiment` ou `tutorial`.
Registe o objetivo, o público-alvo e o que significa concluir o trabalho.

2. Crie a estrutura inicial com o modelo.
Utilize o script auxiliar para evitar criar manualmente o JSON bruto do notebook.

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

3. Preencha o notebook com passos pequenos e executáveis.
Mantenha cada célula de código centrada num único passo.
Adicione células Markdown curtas que expliquem o objetivo e o resultado esperado.
Evite resultados extensos e confusos quando bastar um resumo curto.

4. Aplique o padrão adequado.
Para experiências, siga `references/experiment-patterns.md`.
Para tutoriais, siga `references/tutorial-patterns.md`.

5. Edite com segurança quando trabalhar com notebooks existentes.
Preserve a estrutura do notebook; evite reordenar as células, a menos que isso melhore a sequência de leitura do início ao fim.
Prefira alterações pontuais a reescritas completas.
Se tiver de editar o JSON bruto, reveja `references/notebook-structure.md` primeiro.

6. Valide o resultado.
Execute o notebook do início ao fim, se o ambiente o permitir.
Se não for possível executá-lo, indique-o explicitamente e explique como validá-lo localmente.
Utilize a lista de verificação da revisão final em `references/quality-checklist.md`.

## Modelos e script auxiliar
- Os modelos encontram-se em `assets/experiment-template.ipynb` e `assets/tutorial-template.ipynb`.
- O script auxiliar carrega um modelo, atualiza a célula do título e grava um notebook.

Caminho do script:
- `$JUPYTER_NOTEBOOK_CLI` (predefinição instalada: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Convenções para ficheiros temporários e de saída
- Utilize `tmp/jupyter-notebook/` para ficheiros intermédios; elimine-os quando terminar.
- Guarde os artefactos finais em `output/jupyter-notebook/` quando trabalhar neste repositório.
- Utilize nomes de ficheiro estáveis e descritivos (por exemplo, `ablation-temperature.ipynb`).

## Dependências (instale apenas quando necessário)
Prefira `uv` para gerir dependências.

Pacotes Python opcionais para executar notebooks localmente:

```bash
uv pip install jupyterlab ipykernel
```

O script de criação da estrutura incluído utiliza apenas a biblioteca padrão do Python e não requer dependências adicionais.

## Ambiente
Não são necessárias variáveis de ambiente.

## Mapa de referências
- `references/experiment-patterns.md`: estrutura e heurísticas de experiências.
- `references/tutorial-patterns.md`: estrutura de tutoriais e fluxo de ensino.
- `references/notebook-structure.md`: formato JSON dos notebooks e regras para os editar com segurança.
- `references/quality-checklist.md`: lista de verificação da validação final.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->