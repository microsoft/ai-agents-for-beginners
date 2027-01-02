---
name: jupyter-notebook
---
# Dovednost Jupyter Notebook

Vytvářejte přehledné a reprodukovatelné notebooky Jupyter pro dva hlavní účely:

- Experimenty a průzkumnou analýzu
- Výukové materiály a návody zaměřené na výuku

Upřednostňujte přibalené šablony a pomocný skript, abyste zajistili jednotnou strukturu a omezili chyby v JSON.

## Kdy použít
- Vytvořte nový `.ipynb` notebook od začátku.
- Převeďte hrubé poznámky nebo skripty na strukturovaný notebook.
- Upravte existující notebook tak, aby byl lépe reprodukovatelný a přehlednější.
- Vytvářejte experimenty nebo výukové materiály, které budou číst nebo znovu spouštět další lidé.

## Rozhodovací strom
- Pokud je požadavek průzkumný, analytický nebo vychází z hypotézy, zvolte `experiment`.
- Pokud je požadavek výukový, postupuje krok za krokem nebo je určen konkrétnímu publiku, zvolte `tutorial`.
- Při úpravě existujícího notebooku k ní přistupujte jako k refaktoringu: zachovejte záměr a vylepšete strukturu.

## Postup instalace dovednosti (nastavit jednou)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Dovednosti instalované pro uživatele se ukládají do `$CODEX_HOME/skills` (výchozí: `~/.codex/skills`).

## Postup
1. Ujasněte si záměr.
Určete typ notebooku: `experiment` nebo `tutorial`.
Stanovte cíl, cílové publikum a to, jak vypadá „hotovo“.

2. Vytvořte základ podle šablony.
Pomocí pomocného skriptu se vyhněte ručnímu vytváření nezpracovaného JSON notebooku.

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

3. Doplňte notebook malými, spustitelnými kroky.
Každou buňku kódu zaměřte na jeden krok.
Přidejte krátké buňky Markdown, které vysvětlují účel a očekávaný výsledek.
Vyhněte se rozsáhlým, nepřehledným výstupům, pokud stačí krátké shrnutí.

4. Použijte odpovídající vzor.
U experimentů postupujte podle `references/experiment-patterns.md`.
U výukových materiálů postupujte podle `references/tutorial-patterns.md`.

5. Při práci s existujícími notebooky upravujte bezpečně.
Zachovejte strukturu notebooku; buňky přeuspořádejte jen tehdy, pokud to zlepší návaznost obsahu od začátku do konce.
Upřednostňujte cílené úpravy před úplným přepisováním.
Pokud musíte upravovat nezpracovaný JSON, nejprve si prostudujte `references/notebook-structure.md` .

6. Ověřte výsledek.
Pokud to prostředí umožňuje, spusťte notebook od začátku do konce.
Pokud spuštění není možné, výslovně to uveďte a popište, jak ověření provést lokálně.
Použijte závěrečný kontrolní seznam v `references/quality-checklist.md`.

## Šablony a pomocný skript
- Šablony jsou v `assets/experiment-template.ipynb` a `assets/tutorial-template.ipynb`.
- Pomocný skript načte šablonu, aktualizuje buňku s názvem a zapíše notebook.

Cesta ke skriptu:
- `$JUPYTER_NOTEBOOK_CLI` (výchozí instalace: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Zásady pro dočasné a výstupní soubory
- Pro `tmp/jupyter-notebook/` používejte mezisoubory; po dokončení je smažte.
- Pokud pracujete v tomto repozitáři, ukládejte finální artefakty do `output/jupyter-notebook/` .
- Používejte stabilní a výstižné názvy souborů (například `ablation-temperature.ipynb`).

## Závislosti (instalujte pouze v případě potřeby)
Upřednostňujte `uv` pro správu závislostí.

Volitelné balíčky Pythonu pro lokální spouštění notebooků:

```bash
uv pip install jupyterlab ipykernel
```

Přibalený skript pro vytvoření základu používá pouze standardní knihovnu Pythonu a nevyžaduje žádné další závislosti.

## Prostředí
Žádné povinné proměnné prostředí.

## Přehled referenčních materiálů
- `references/experiment-patterns.md`: struktura experimentu a heuristiky.
- `references/tutorial-patterns.md`: struktura výukových materiálů a průběh výuky.
- `references/notebook-structure.md`: struktura JSON notebooku a pravidla bezpečných úprav.
- `references/quality-checklist.md`: závěrečný kontrolní seznam pro ověření.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->