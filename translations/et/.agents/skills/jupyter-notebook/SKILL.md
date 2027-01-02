---
name: jupyter-notebook
---
# Jupyter Notebooki oskus

Loo puhtad ja korratavad Jupyter Notebooki märkmikud kahe peamise kasutusviisi jaoks:

- Katsed ja uurimuslik analüüs
- Õpetused ja õppimisele suunatud samm-sammulised juhendid

Eelista komplektis olevaid malle ja abiskripti, et tagada ühtne struktuur ja vältida JSON-i vigu.

## Millal kasutada
- Loo uus `.ipynb` märkmik algusest peale.
- Teisenda visandid või skriptid struktureeritud märkmikuks.
- Refaktoreeri olemasolev märkmik, et muuta see paremini korratavaks ja hõlpsamini läbitavaks.
- Koosta katseid või õpetusi, mida teised loevad või uuesti käivitavad.

## Otsustuspuu
- Kui päring on uurimuslik, analüütiline või hüpoteesipõhine, vali `experiment`.
- Kui päring on õpetuslik, samm-sammuline või kindlale sihtrühmale suunatud, vali `tutorial`.
- Kui muudad olemasolevat märkmikku, käsitle seda refaktoreerimisena: säilita eesmärk ja paranda struktuuri.

## Oskuse asukoht (määra üks kord)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Kasutajapõhised oskused paigaldatakse asukohta `$CODEX_HOME/skills` (vaikimisi: `~/.codex/skills`).

## Töövoog
1. Määra eesmärk.
Tuvasta märkmiku tüüp: `experiment` või `tutorial`.
Pane kirja eesmärk, sihtrühm ja see, milline on valmis tulemus.

2. Loo alus mallist.
Kasuta abiskripti, et vältida toore märkmiku JSON-i käsitsi kirjutamist.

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

3. Täida märkmik väikeste käivitatavate sammudega.
Hoia iga koodilahter keskendununa ühele sammule.
Lisa lühikesed Markdowni lahtrid, mis selgitavad eesmärki ja oodatavat tulemust.
Väldi suuri mürarikkaid väljundeid, kui piisab lühikesest kokkuvõttest.

4. Rakenda sobivat mustrit.
Katsete puhul järgi `references/experiment-patterns.md`.
Õpetuste puhul järgi `references/tutorial-patterns.md`.

5. Muuda olemasolevaid märkmikke ohutult.
Säilita märkmiku struktuur; väldi lahtrite ümberjärjestamist, välja arvatud juhul, kui see parandab ülalt alla kulgevat jutustust.
Eelista sihipäraseid muudatusi täielikele ümberkirjutustele.
Kui pead muutma toorest JSON-i, vaata üle `references/notebook-structure.md` esmalt.

6. Kontrolli tulemust.
Käivita märkmik algusest lõpuni, kui keskkond seda võimaldab.
Kui käivitamine pole võimalik, ütle seda selgesõnaliselt ja kirjelda, kuidas kohapeal valideerida.
Kasuta viimase kontrolli loendit failis `references/quality-checklist.md`.

## Mallid ja abiskript
- Mallid asuvad kaustas `assets/experiment-template.ipynb` ja `assets/tutorial-template.ipynb`.
- Abiskript laadib malli, uuendab pealkirjalahtrit ja kirjutab märkmiku faili.

Skripti asukoht:
- `$JUPYTER_NOTEBOOK_CLI` (vaikimisi installimisel: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Ajutiste ja väljundfailide tavad
- Kasuta `tmp/jupyter-notebook/` vahefailide jaoks; kustuta need, kui oled lõpetanud.
- Salvesta lõplikud artefaktid asukohta `output/jupyter-notebook/` selles repositooriumis töötades.
- Kasuta püsivaid ja kirjeldavaid failinimesid (näiteks `ablation-temperature.ipynb`).

## Sõltuvused (paigalda ainult vajaduse korral)
Eelista `uv` sõltuvuste haldamiseks.

Valikulised Pythoni paketid märkmiku kohalikuks käivitamiseks:

```bash
uv pip install jupyterlab ipykernel
```

Komplektis olev alusstruktuuri loomise skript kasutab ainult Pythoni standardteeki ega vaja lisasõltuvusi.

## Keskkond
Nõutavaid keskkonnamuutujaid pole.

## Viidete kaart
- `references/experiment-patterns.md`: katse struktuur ja heuristikad.
- `references/tutorial-patterns.md`: õpetuse struktuur ja õpetamise kulg.
- `references/notebook-structure.md`: märkmiku JSON-i kuju ja ohutu muutmise reeglid.
- `references/quality-checklist.md`: lõplik kontroll-loend.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->