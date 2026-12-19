---
name: jupyter-notebook
---
# Jupyter Notebook-færdighed

Opret rene, reproducerbare Jupyter-notesbøger til to primære formål:

- Eksperimenter og eksplorativ analyse
- Vejledninger og undervisningsorienterede gennemgange

Foretræk de medfølgende skabeloner og hjælpescriptet for at få en ensartet struktur og undgå JSON-fejl.

## Hvornår skal den bruges?
- Opret en ny `.ipynb` notesbog fra bunden.
- Konvertér løse noter eller scripts til en struktureret notesbog.
- Refaktorér en eksisterende notesbog, så den bliver mere reproducerbar og nemmere at overskue.
- Lav eksperimenter eller vejledninger, som andre skal læse eller køre igen.

## Beslutningstræ
- Hvis anmodningen er eksplorativ, analytisk eller hypotesedrevet, skal du vælge `experiment`.
- Hvis anmodningen er instruktiv, trinvis eller målrettet en bestemt målgruppe, skal du vælge `tutorial`.
- Hvis du redigerer en eksisterende notesbog, skal du betragte det som en refaktorering: Bevar hensigten, og forbedr strukturen.

## Færdighedens sti (angives én gang)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Brugerafgrænsede færdigheder installeres under `$CODEX_HOME/skills` (standard: `~/.codex/skills`).

## Arbejdsgang
1. Fastlæg hensigten.
Find ud af, hvilken type notesbog det er: `experiment` eller `tutorial`.
Beskriv målet, målgruppen og hvad det vil sige, at opgaven er løst.

2. Opret grundstrukturen ud fra skabelonen.
Brug hjælpescriptet for at undgå at skrive rå notebook-JSON i hånden.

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

3. Udfyld notesbogen med små trin, der kan køres.
Lad hver kodecelle fokusere på ét trin.
Tilføj korte Markdown-celler, der forklarer formålet og det forventede resultat.
Undgå store, støjende output, når et kort resumé er tilstrækkeligt.

4. Følg det relevante mønster.
Følg for eksperimenter `references/experiment-patterns.md`.
Følg for vejledninger `references/tutorial-patterns.md`.

5. Redigér sikkert, når du arbejder med eksisterende notesbøger.
Bevar notesbogens struktur; undgå at ændre rækkefølgen af celler, medmindre det forbedrer fortællingen fra start til slut.
Foretræk målrettede redigeringer frem for fuldstændige omskrivninger.
Hvis du er nødt til at redigere rå JSON, skal du gennemgå `references/notebook-structure.md` først.

6. Validér resultatet.
Kør notesbogen fra start til slut, når miljøet tillader det.
Hvis det ikke er muligt at køre den, skal du sige det tydeligt og beskrive, hvordan den kan valideres lokalt.
Brug tjeklisten til den afsluttende gennemgang i `references/quality-checklist.md`.

## Skabeloner og hjælpescript
- Skabelonerne findes i `assets/experiment-template.ipynb` og `assets/tutorial-template.ipynb`.
- Hjælpescriptet indlæser en skabelon, opdaterer titelcellen og skriver en notesbog.

Scriptsti:
- `$JUPYTER_NOTEBOOK_CLI` (standardinstallation: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Konventioner for midlertidige filer og output
- Brug `tmp/jupyter-notebook/` til mellemliggende filer; slet dem, når du er færdig.
- Gem de endelige artefakter under `output/jupyter-notebook/` når du arbejder i dette repo.
- Brug stabile, beskrivende filnavne (for eksempel, `ablation-temperature.ipynb`).

## Afhængigheder (installer kun efter behov)
Foretræk `uv` til håndtering af afhængigheder.

Valgfrie Python-pakker til lokal kørsel af notesbøger:

```bash
uv pip install jupyterlab ipykernel
```

Det medfølgende script til oprettelse af grundstrukturen bruger kun Pythons standardbibliotek og kræver ingen ekstra afhængigheder.

## Miljø
Der kræves ingen miljøvariabler.

## Referenceoversigt
- `references/experiment-patterns.md`: struktur og heuristikker for eksperimenter.
- `references/tutorial-patterns.md`: struktur og undervisningsforløb for vejledninger.
- `references/notebook-structure.md`: notebook-JSON-format og regler for sikker redigering.
- `references/quality-checklist.md`: endelig valideringstjekliste.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->