---
name: jupyter-notebook
---
# Jupyter Notebook 技能

为以下两种主要用途创建整洁、可复现的 Jupyter Notebook：

- 实验和探索性分析
- 教程和教学向操作指南

优先使用内置模板和辅助脚本，以保持结构一致并减少 JSON 错误。

## 适用场景
- 从头 `.ipynb` 创建新的 Notebook。
- 将零散笔记或脚本转换为结构化的 Notebook。
- 重构现有 Notebook，使其更具可复现性且更易浏览。
- 构建供他人阅读或重新运行的实验或教程。

## 决策树
- 如果请求侧重探索、分析或假设验证，请选择 `experiment`.
- 如果请求侧重教学、分步讲解或面向特定受众，请选择 `tutorial`.
- 如果要编辑现有 Notebook，请将其视为一次重构：保留原有意图并改进结构。

## 技能路径 (设置一次)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

用户级技能安装在 `$CODEX_HOME/skills` (默认： `~/.codex/skills`).

## 工作流程
1. 明确意图。
确定 Notebook 类型： `experiment` 或 `tutorial`.
明确目标、受众，以及怎样才算“完成”。

2. 根据模板搭建框架。
使用辅助脚本，避免手动编写原始 Notebook JSON。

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

3. 用简短、可运行的步骤填充 Notebook。
让每个代码单元格专注于一个步骤。
添加简短的 Markdown 单元格，说明目的和预期结果。
如果简短摘要就足够，请避免生成大量冗长输出。

4. 采用合适的模式。
对于实验，请遵循 `references/experiment-patterns.md`.
对于教程，请遵循 `references/tutorial-patterns.md`.

5. 安全地编辑现有 Notebook。
保留 Notebook 的结构；除非调整单元格顺序能改善从头到尾的叙述，否则不要重新排序。
优先进行有针对性的修改，而不是全面重写。
如果必须编辑原始 JSON，请先检查 `references/notebook-structure.md` 。

6. 验证结果。
环境允许时，从头到尾运行 Notebook。
如果无法执行，请明确说明，并指出如何在本地验证。
使用 `references/quality-checklist.md`.

## 模板和辅助脚本
- 模板位于 `assets/experiment-template.ipynb` 和 `assets/tutorial-template.ipynb`.
- 辅助脚本会加载模板、更新标题单元格并写入 Notebook。

脚本路径：
- `$JUPYTER_NOTEBOOK_CLI` (默认安装位置： `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## 临时文件和输出约定
- 使用 `tmp/jupyter-notebook/` 存放中间文件；完成后删除。
- 在此仓库中工作时，将最终产物写入 `output/jupyter-notebook/` 。
- 使用稳定且描述清晰的文件名 (例如， `ablation-temperature.ipynb`).

## 依赖项 (仅在需要时安装)
优先使用 `uv` 管理依赖项。

用于在本地执行 Notebook 的可选 Python 包：

```bash
uv pip install jupyterlab ipykernel
```

内置的框架搭建脚本仅使用 Python 标准库，无需额外依赖。

## 环境
没有必需的环境变量。

## 参考索引
- `references/experiment-patterns.md`：实验结构和启发式方法。
- `references/tutorial-patterns.md`：教程结构和教学流程。
- `references/notebook-structure.md`：Notebook JSON 格式和安全编辑规则。
- `references/quality-checklist.md`：最终验证清单。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->