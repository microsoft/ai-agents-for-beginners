---
name: jupyter-notebook
---
# Jupyter Notebook-ferdighet

Opprett ryddige, reproduserbare Jupyter-notatbøker for to hovedformål:

- Eksperimenter og utforskende analyse
- Opplæringsmateriell og trinnvise veiledninger for undervisning

Bruk de medfølgende malene og hjelpeskriptet for å få en konsistent struktur og unngå JSON-feil.

## Når du bør bruke den
- Opprett en ny `.ipynb` notatbok fra bunnen av.
- Gjør grove notater eller skript om til en strukturert notatbok.
- Omstrukturer en eksisterende notatbok slik at den blir enklere å reprodusere og skumlese.
- Lag eksperimenter eller veiledninger som andre skal lese eller kjøre på nytt.

## Beslutningstre
- Hvis forespørselen gjelder utforskning, analyse eller hypoteser, velger du `experiment`.
- Hvis forespørselen gjelder opplæring, trinnvise instruksjoner eller en bestemt målgruppe, velger du `tutorial`.
- Hvis du redigerer en eksisterende notatbok, behandler du det som en omstrukturering: Bevar hensikten og forbedre strukturen.

## Ferdighetsbane (angi én gang)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Brukeravgrensede ferdigheter installeres under `$CODEX_HOME/skills` (standard: `~/.codex/skills`).

## Arbeidsflyt
1. Avklar hensikten.
Identifiser typen notatbok: `experiment` eller `tutorial`.
Beskriv målet, målgruppen og hva som regnes som «ferdig».

2. Ta utgangspunkt i malen.
Bruk hjelpeskriptet for å unngå å skrive rå JSON for hånd.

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

3. Fyll notatboken med små, kjørbare trinn.
La hver kodecelle fokusere på ett trinn.
Legg til korte Markdown-celler som forklarer formålet og forventet resultat.
Unngå store, støyende utdata når et kort sammendrag er tilstrekkelig.

4. Bruk riktig mønster.
For eksperimenter følger du `references/experiment-patterns.md`.
For veiledninger følger du `references/tutorial-patterns.md`.

5. Rediger trygt når du arbeider med eksisterende notatbøker.
Bevar notatbokstrukturen; unngå å endre rekkefølgen på cellene med mindre det forbedrer den gjennomgående fortellingen.
Foretrekk målrettede redigeringer fremfor fullstendige omskrivinger.
Hvis du må redigere rå JSON, bør du først gå gjennom `references/notebook-structure.md` først.

6. Valider resultatet.
Kjør notatboken fra begynnelse til slutt når miljøet tillater det.
Hvis det ikke er mulig å kjøre den, si det tydelig og forklar hvordan den kan valideres lokalt.
Bruk sjekklisten for siste gjennomgang i `references/quality-checklist.md`.

## Maler og hjelpeskript
- Malene ligger i `assets/experiment-template.ipynb` og `assets/tutorial-template.ipynb`.
- Hjelpeskriptet laster inn en mal, oppdaterer tittelen i den første cellen og skriver en notatbok.

Skriptbane:
- `$JUPYTER_NOTEBOOK_CLI` (installert som standard: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Konvensjoner for midlertidige filer og utdata
- Bruk `tmp/jupyter-notebook/` for mellomliggende filer; slett dem når du er ferdig.
- Lagre endelige artefakter under `output/jupyter-notebook/` når du arbeider i dette repositoriet.
- Bruk stabile, beskrivende filnavn (for eksempel `ablation-temperature.ipynb`).

## Avhengigheter (installer bare ved behov)
Foretrekk `uv` for håndtering av avhengigheter.

Valgfrie Python-pakker for lokal kjøring av notatbøker:

```bash
uv pip install jupyterlab ipykernel
```

Det medfølgende opprettingsskriptet bruker bare Pythons standardbibliotek og krever ingen ekstra avhengigheter.

## Miljø
Ingen obligatoriske miljøvariabler.

## Referanseoversikt
- `references/experiment-patterns.md`: eksperimentstruktur og heuristikker.
- `references/tutorial-patterns.md`: struktur for veiledninger og undervisningsflyt.
- `references/notebook-structure.md`: struktur for Notebook-JSON og regler for trygg redigering.
- `references/quality-checklist.md`: sjekkliste for endelig validering.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->