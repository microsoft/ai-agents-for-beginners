---
name: jupyter-notebook
description: Use am wen user ask make you create, set up, or edit Jupyter notebooks
  (`.ipynb`) for experiments, explorations, or tutorials; prefer di templates wey
  come wit am and run di helper script `new_notebook.py` to generate one clean notebook
  to start wit.
---
# Jupyter Notebook Skill

Make clean, reproducible Jupyter notebooks for two main kinds of work:

- Experiments and exploratory analysis
- Tutorials and teaching-style walkthroughs

Use the templates wey come with am and the helper script to keep structure consistent and reduce JSON mistakes.

## When to use am
- Make new `.ipynb` notebook from scratch.
- Change rough notes or scripts into notebook wey get clear structure.
- Arrange existing notebook again so e go easy to reproduce and scan.
- Build experiments or tutorials wey other people go read or run again.

## Decision tree
- If the request na for exploration, analysis, or testing a hypothesis, choose `experiment`.
- If the request na for teaching, step-by-step guide, or particular audience, choose `tutorial`.
- If you dey edit notebook wey already dey, treat am as rework: keep the original purpose and improve the structure.

## Skill path (set once)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Skills wey belong to user dey install under `$CODEX_HOME/skills` (default: `~/.codex/skills`).

## Workflow
1. Set the purpose clearly.
Identify the kind of notebook: `experiment` or `tutorial`.
Write down the objective, who go use am, and how you go know say the work don finish.

2. Start with the template.
Use the helper script so you no go need to write raw notebook JSON by hand.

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

3. Fill the notebook with small steps wey fit run.
Make each code cell focus on one step.
Add short markdown cells wey explain the purpose and the result wey people suppose see.
No put large, noisy outputs if short summary fit do the work.

4. Use the right pattern.
For experiments, follow `references/experiment-patterns.md`.
For tutorials, follow `references/tutorial-patterns.md`.

5. Edit carefully when you dey work with notebooks wey already dey.
Keep the notebook structure; no rearrange cells unless e go make the story clearer from top to bottom.
Make targeted changes instead of rewriting everything.
If you must edit raw JSON, check `references/notebook-structure.md` first.

6. Validate the result.
Run the notebook from top to bottom if the environment allow am.
If you no fit run am, talk am clearly and explain how to validate am locally.
Use the final-pass checklist inside `references/quality-checklist.md`.

## Templates and helper script
- Templates dey inside `assets/experiment-template.ipynb` and `assets/tutorial-template.ipynb`.
- The helper script loads a template, updates the title cell, and writes a notebook.

Script path:
- `$JUPYTER_NOTEBOOK_CLI` (default after installation: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Temp and output rules
- Use `tmp/jupyter-notebook/` for temporary files; delete dem when you don finish.
- Write final files under `output/jupyter-notebook/` when you dey work inside this repo.
- Use filenames wey stable and clear (for example, `ablation-temperature.ipynb`).

## Dependencies (install only when e dey necessary)
Prefer `uv` for managing dependencies.

Optional Python packages for running notebook locally:

```bash
uv pip install jupyterlab ipykernel
```

The scaffold script wey come with am uses only the Python standard library, so e no need extra dependencies.

## Environment
No environment variables wey you must set.

## Reference map
- `references/experiment-patterns.md`: experiment structure and heuristics.
- `references/tutorial-patterns.md`: tutorial structure and teaching flow.
- `references/notebook-structure.md`: notebook JSON shape and safe editing rules.
- `references/quality-checklist.md`: final validation checklist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->