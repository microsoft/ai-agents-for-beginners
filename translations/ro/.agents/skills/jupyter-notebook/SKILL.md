---
name: jupyter-notebook
---
# Skill pentru Jupyter Notebook

Creează notebookuri Jupyter curate și reproductibile pentru două moduri principale:

- Experimente și analiză exploratorie
- Tutoriale și ghiduri cu scop didactic

Preferă șabloanele incluse și scriptul auxiliar pentru o structură consecventă și mai puține greșeli în JSON.

## Când se utilizează
- Creează un `.ipynb` notebook de la zero.
- Transformă notițe sau scripturi neprelucrate într-un notebook structurat.
- Refactorizează un notebook existent pentru a-l face mai reproductibil și mai ușor de parcurs.
- Construiește experimente sau tutoriale pe care alte persoane le vor citi sau executa din nou.

## Arbore decizional
- Dacă solicitarea este exploratorie, analitică sau bazată pe ipoteze, alege `experiment`.
- Dacă solicitarea este instructivă, pas cu pas sau adaptată unui anumit public, alege `tutorial`.
- Dacă editezi un notebook existent, tratează-l ca pe un refactor: păstrează intenția și îmbunătățește structura.

## Calea skillului (se setează o singură dată)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Skillurile cu domeniu de utilizare la nivel de utilizator se instalează în `$CODEX_HOME/skills` (implicit: `~/.codex/skills`).

## Flux de lucru
1. Stabilește intenția.
Identifică tipul de notebook: `experiment` sau `tutorial`.
Precizează obiectivul, publicul și cum arată rezultatul final.

2. Pornește de la șablon.
Folosește scriptul auxiliar pentru a evita scrierea manuală a JSON-ului brut al notebookului.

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

3. Completează notebookul cu pași mici, care pot fi executați.
Concentrează fiecare celulă de cod pe un singur pas.
Adaugă celule Markdown scurte care explică scopul și rezultatul așteptat.
Evită rezultatele voluminoase și zgomotoase când este suficient un rezumat scurt.

4. Aplică modelul potrivit.
Pentru experimente, urmează `references/experiment-patterns.md`.
Pentru tutoriale, urmează `references/tutorial-patterns.md`.

5. Editează în siguranță când lucrezi cu notebookuri existente.
Păstrează structura notebookului; evită reordonarea celulelor, cu excepția cazului în care aceasta îmbunătățește firul narativ de la început până la sfârșit.
Preferă editările punctuale în locul rescrierilor complete.
Dacă trebuie să editezi JSON-ul brut, consultă mai întâi `references/notebook-structure.md` mai întâi.

6. Validează rezultatul.
Execută notebookul de la început până la sfârșit, dacă mediul permite.
Dacă executarea nu este posibilă, precizează explicit acest lucru și explică cum se poate valida local.
Folosește lista de verificare pentru etapa finală din `references/quality-checklist.md`.

## Șabloane și script auxiliar
- Șabloanele se găsesc în `assets/experiment-template.ipynb` și `assets/tutorial-template.ipynb`.
- Scriptul auxiliar încarcă un șablon, actualizează celula de titlu și scrie un notebook.

Calea scriptului:
- `$JUPYTER_NOTEBOOK_CLI` (implicit la instalare: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Convenții pentru fișiere temporare și rezultate
- Folosește `tmp/jupyter-notebook/` pentru fișiere intermediare; șterge-le după ce ai terminat.
- Scrie artefactele finale în `output/jupyter-notebook/` când lucrezi în acest depozit.
- Folosește nume de fișiere stabile și descriptive (de exemplu, `ablation-temperature.ipynb`).

## Dependențe (instalează numai când este necesar)
Preferă `uv` pentru gestionarea dependențelor.

Pachete Python opționale pentru executarea locală a notebookurilor:

```bash
uv pip install jupyterlab ipykernel
```

Scriptul inclus pentru crearea structurii folosește numai biblioteca standard Python și nu necesită dependențe suplimentare.

## Mediu
Nu sunt necesare variabile de mediu.

## Hartă de referință
- `references/experiment-patterns.md`: structura experimentelor și euristici.
- `references/tutorial-patterns.md`: structura tutorialelor și fluxul didactic.
- `references/notebook-structure.md`: structura JSON a notebookurilor și reguli pentru editarea în siguranță.
- `references/quality-checklist.md`: listă de verificare pentru validarea finală.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->