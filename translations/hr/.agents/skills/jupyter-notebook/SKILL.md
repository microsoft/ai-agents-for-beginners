---
name: jupyter-notebook
---
# Vještina za Jupyter Notebook

Izradite čiste Jupyter bilježnice koje se mogu reproducirati za dva glavna načina rada:

- Eksperimenti i istraživačka analiza
- Vodiči i upute namijenjene poučavanju

Dajte prednost priloženim predlošcima i pomoćnoj skripti kako biste dobili dosljednu strukturu i izbjegli pogreške u JSON-u.

## Kada koristiti
- Izradite novu `.ipynb` bilježnicu od nule.
- Pretvorite nesređene bilješke ili skripte u strukturiranu bilježnicu.
- Refaktorirajte postojeću bilježnicu kako bi se mogla bolje reproducirati i lakše pregledavati.
- Izradite eksperimente ili vodiče koje će čitati ili ponovno pokretati drugi ljudi.

## Stablo odluke
- Ako je zahtjev istraživački, analitički ili usmjeren na provjeru hipoteze, odaberite `experiment`.
- Ako je zahtjev poučan, sastoji se od koraka ili je namijenjen određenoj publici, odaberite `tutorial`.
- Ako uređujete postojeću bilježnicu, pristupite tome kao refaktoriranju: sačuvajte namjeru i poboljšajte strukturu.

## Putanja vještine (postavlja se jednom)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Vještine ograničene na korisnika instaliraju se u `$CODEX_HOME/skills` (zadano: `~/.codex/skills`).

## Tijek rada
1. Jasno odredite namjeru.
Odredite vrstu bilježnice: `experiment` ili `tutorial`.
Zabilježite cilj, publiku i kako izgleda dovršen rezultat.

2. Započnite s predloškom.
Upotrijebite pomoćnu skriptu kako biste izbjegli ručno pisanje sirovog JSON-a bilježnice.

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

3. Ispunite bilježnicu kratkim koracima koji se mogu pokrenuti.
Svaka ćelija koda neka bude usmjerena na jedan korak.
Dodajte kratke Markdown ćelije koje objašnjavaju svrhu i očekivani rezultat.
Izbjegavajte velike i nepregledne izlaze kada je dovoljan kratak sažetak.

4. Primijenite odgovarajući obrazac.
Za eksperimente slijedite `references/experiment-patterns.md`.
Za vodiče slijedite `references/tutorial-patterns.md`.

5. Sigurno uređujte postojeće bilježnice.
Sačuvajte strukturu bilježnice; izbjegavajte promjenu redoslijeda ćelija, osim ako to poboljšava priču koja se razvija od početka do kraja.
Dajte prednost ciljanim izmjenama umjesto potpunom prepisivanju.
Ako morate uređivati sirovi JSON, najprije pregledajte `references/notebook-structure.md` .

6. Provjerite rezultat.
Pokrenite bilježnicu od početka do kraja kada to okruženje dopušta.
Ako izvršavanje nije moguće, to izričito navedite i objasnite kako lokalno provjeriti bilježnicu.
Upotrijebite kontrolni popis za završnu provjeru u `references/quality-checklist.md`.

## Predlošci i pomoćna skripta
- Predlošci se nalaze u `assets/experiment-template.ipynb` i `assets/tutorial-template.ipynb`.
- Pomoćna skripta učitava predložak, ažurira ćeliju naslova i zapisuje bilježnicu.

Putanja skripte:
- `$JUPYTER_NOTEBOOK_CLI` (zadano instalirano: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Pravila za privremene i izlazne datoteke
- Upotrijebite `tmp/jupyter-notebook/` za privremene datoteke; izbrišite ih kada završite.
- Završne datoteke spremite u `output/jupyter-notebook/` kada radite u ovom repozitoriju.
- Upotrijebite stabilne i opisne nazive datoteka (primjerice, `ablation-temperature.ipynb`).

## Ovisnosti (instalirajte samo kada je potrebno)
Dajte prednost alatu `uv` za upravljanje ovisnostima.

Neobavezni Python paketi za lokalno izvršavanje bilježnica:

```bash
uv pip install jupyterlab ipykernel
```

Priložena skripta za izradu kostura upotrebljava samo standardnu Pythonovu biblioteku i ne zahtijeva dodatne ovisnosti.

## Okruženje
Nema obaveznih varijabli okruženja.

## Pregled referenci
- `references/experiment-patterns.md`: struktura eksperimenata i heuristike.
- `references/tutorial-patterns.md`: struktura vodiča i tijek poučavanja.
- `references/notebook-structure.md`: oblik JSON-a bilježnice i pravila sigurnog uređivanja.
- `references/quality-checklist.md`: kontrolni popis za završnu provjeru.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->