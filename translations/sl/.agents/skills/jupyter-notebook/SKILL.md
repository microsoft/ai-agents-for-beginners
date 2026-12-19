---
name: jupyter-notebook
---
# Veščina za Jupyter Notebook

Ustvarite čiste in ponovljive zvezke Jupyter za dva glavna načina uporabe:

- Poskusi in raziskovalna analiza
- Učne vsebine in vodniki za poučevanje

Za dosledno strukturo in manj napak v JSON raje uporabite priložene predloge in pomožni skript.

## Kdaj uporabiti
- Ustvarite nov `.ipynb` zvezek od začetka.
- Pretvorite grobe zapiske ali skripte v strukturiran zvezek.
- Preoblikujte obstoječi zvezek, da bo bolj ponovljiv in pregleden.
- Pripravite poskuse ali učne vsebine, ki jih bodo drugi brali ali znova izvajali.

## Odločitveno drevo
- Če je zahteva raziskovalna, analitična ali temelji na hipotezah, izberite `experiment`.
- Če je zahteva poučna, korak za korakom ali prilagojena določenemu občinstvu, izberite `tutorial`.
- Če urejate obstoječi zvezek, ga obravnavajte kot preoblikovanje: ohranite namen in izboljšajte strukturo.

## Pot veščine (nastavite enkrat)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Veščine na ravni uporabnika se namestijo v `$CODEX_HOME/skills` (privzeto: `~/.codex/skills`).

## Potek dela
1. Določite namen.
Določite vrsto zvezka: `experiment` ali `tutorial`.
Opredelite cilj, občinstvo in to, kako je videti »končano«.

2. Začnite s predlogo.
Uporabite pomožni skript, da se izognete ročnemu ustvarjanju surovega JSON-a zvezka.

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

3. Zvezek izpolnite z majhnimi koraki, ki jih je mogoče izvesti.
Vsaka celica s kodo naj bo osredotočena na en korak.
Dodajte kratke celice Markdown, ki pojasnijo namen in pričakovani rezultat.
Izogibajte se obsežnim, nepreglednim izpisom, kadar zadostuje kratek povzetek.

4. Uporabite ustrezen vzorec.
Pri poskusih upoštevajte `references/experiment-patterns.md`.
Pri učnih vsebinah upoštevajte `references/tutorial-patterns.md`.

5. Obstoječe zvezke urejajte varno.
Ohranite strukturo zvezka; celice prerazporedite le, če s tem izboljšate pripoved od začetka do konca.
Raje uporabite ciljno usmerjene spremembe kot popolno prepisovanje.
Če morate urejati surovi JSON, najprej preglejte `references/notebook-structure.md` najprej.

6. Preverite rezultat.
Če okolje to omogoča, zaženite zvezek od začetka do konca.
Če izvajanje ni mogoče, to izrecno navedite in pojasnite, kako ga preveriti lokalno.
Pri zadnjem pregledu uporabite kontrolni seznam v `references/quality-checklist.md`.

## Predloge in pomožni skript
- Predloge so v `assets/experiment-template.ipynb` in `assets/tutorial-template.ipynb`.
- Pomožni skript naloži predlogo, posodobi naslovno celico in zapiše zvezek.

Pot do skripta:
- `$JUPYTER_NOTEBOOK_CLI` (privzeto nameščeno: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Pravila za začasne in izhodne datoteke
- Za vmesne datoteke uporabite `tmp/jupyter-notebook/` ; po koncu jih izbrišite.
- Končne artefakte zapišite v `output/jupyter-notebook/` pri delu v tem repozitoriju.
- Uporabljajte stabilna, opisna imena datotek (na primer, `ablation-temperature.ipynb`).

## Odvisnosti (namestite le, kadar je potrebno)
Za upravljanje odvisnosti dajte prednost `uv` .

Izbirni paketi Pythona za lokalno izvajanje zvezkov:

```bash
uv pip install jupyterlab ipykernel
```

Priloženi skript za pripravo ogrodja uporablja samo standardno knjižnico Pythona in ne potrebuje dodatnih odvisnosti.

## Okolje
Obveznih okoljskih spremenljivk ni.

## Pregled referenc
- `references/experiment-patterns.md`: struktura poskusov in hevristike.
- `references/tutorial-patterns.md`: struktura učnih vsebin in potek poučevanja.
- `references/notebook-structure.md`: oblika JSON-a zvezka in pravila za varno urejanje.
- `references/quality-checklist.md`: končni kontrolni seznam za preverjanje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->