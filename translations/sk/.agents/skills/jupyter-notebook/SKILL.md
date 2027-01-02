---
name: jupyter-notebook
description: Použite, keď používateľ požiada o vytvorenie, prípravu alebo úpravu notebookov
  Jupyter (`.ipynb`) na experimenty, prieskumy alebo návody; uprednostnite pribalené
  šablóny a spustite pomocný skript `new_notebook.py`, aby ste vytvorili čistý východiskový
  notebook.
---
# Zručnosť pre Jupyter Notebook

Vytvárajte čisté a reprodukovateľné notebooky Jupyter na dva hlavné účely:

- Experimenty a prieskumná analýza
- Návody a výučbové postupy

Uprednostňujte pribalené šablóny a pomocný skript, aby ste zachovali jednotnú štruktúru a predišli chybám v JSON.

## Kedy použiť
- Vytvorte nový `.ipynb` notebook od začiatku.
- Preveďte neucelené poznámky alebo skripty na štruktúrovaný notebook.
- Upravte existujúci notebook tak, aby bol reprodukovateľnejší a prehľadnejší.
- Vytvárajte experimenty alebo návody, ktoré budú čítať alebo opätovne spúšťať iní ľudia.

## Rozhodovací strom
- Ak je požiadavka prieskumná, analytická alebo založená na hypotéze, vyberte `experiment`.
- Ak je požiadavka výučbová, postupuje krok za krokom alebo je určená konkrétnemu publiku, vyberte `tutorial`.
- Ak upravujete existujúci notebook, považujte to za refaktorovanie: zachovajte zámer a zlepšite štruktúru.

## Cesta k zručnosti (nastaviť raz)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Zručnosti určené pre konkrétneho používateľa sa inštalujú do `$CODEX_HOME/skills` (predvolené umiestnenie: `~/.codex/skills`).

## Postup
1. Ujasnite si zámer.
Určte typ notebooku: `experiment` alebo `tutorial`.
Zaznamenajte cieľ, publikum a to, ako vyzerá „hotový“ výsledok.

2. Vytvorte základ zo šablóny.
Použite pomocný skript, aby ste nemuseli ručne vytvárať surový JSON notebooku.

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

3. Vyplňte notebook malými krokmi, ktoré sa dajú spustiť.
Každú bunku s kódom zamerajte na jeden krok.
Pridajte krátke bunky Markdownu, ktoré vysvetľujú účel a očakávaný výsledok.
Vyhnite sa rozsiahlym a neprehľadným výstupom, ak stačí krátke zhrnutie.

4. Použite vhodný vzor.
Pri experimentoch postupujte podľa `references/experiment-patterns.md`.
Pri návodoch postupujte podľa `references/tutorial-patterns.md`.

5. Pri práci s existujúcimi notebookmi upravujte bezpečne.
Zachovajte štruktúru notebooku; bunky nepreskupujte, pokiaľ to nezlepší postup čítania od začiatku do konca.
Uprednostňujte cielené úpravy pred kompletným prepisovaním.
Ak musíte upravovať surový JSON, najprv si prečítajte `references/notebook-structure.md` ako prvé.

6. Overte výsledok.
Ak to prostredie umožňuje, spustite notebook od začiatku do konca.
Ak spustenie nie je možné, výslovne to uveďte a vysvetlite, ako výsledok overiť lokálne.
Pri záverečnej kontrole použite kontrolný zoznam v `references/quality-checklist.md`.

## Šablóny a pomocný skript
- Šablóny sa nachádzajú v `assets/experiment-template.ipynb` a `assets/tutorial-template.ipynb`.
- Pomocný skript načíta šablónu, aktualizuje bunku s názvom a vytvorí notebook.

Cesta k skriptu:
- `$JUPYTER_NOTEBOOK_CLI` (predvolené umiestnenie po inštalácii: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Zásady pre dočasné a výstupné súbory
- Dočasné súbory ukladajte do `tmp/jupyter-notebook/` ; po dokončení ich odstráňte.
- Konečné výstupy ukladajte do `output/jupyter-notebook/` pri práci v tomto repozitári.
- Používajte stabilné a výstižné názvy súborov (napríklad `ablation-temperature.ipynb`).

## Závislosti (inštalujte iba v prípade potreby)
Uprednostňujte `uv` na správu závislostí.

Voliteľné balíky Pythonu na lokálne spúšťanie notebookov:

```bash
uv pip install jupyterlab ipykernel
```

Pribalený skript na vytvorenie základnej štruktúry používa iba štandardnú knižnicu Pythonu a nevyžaduje ďalšie závislosti.

## Prostredie
Nie sú potrebné žiadne premenné prostredia.

## Prehľad referencií
- `references/experiment-patterns.md`: štruktúra experimentu a heuristiky.
- `references/tutorial-patterns.md`: štruktúra návodu a priebeh výučby.
- `references/notebook-structure.md`: štruktúra JSON notebooku a pravidlá bezpečných úprav.
- `references/quality-checklist.md`: záverečný kontrolný zoznam.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->