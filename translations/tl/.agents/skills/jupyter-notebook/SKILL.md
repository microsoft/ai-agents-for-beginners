---
name: jupyter-notebook
---
# Kasanayan sa Jupyter Notebook

Gumawa ng malinis at madaling uliting mga Jupyter notebook para sa dalawang pangunahing gamit:

- Mga eksperimento at eksploratoryong pagsusuri
- Mga tutorial at gabay na nakatuon sa pagtuturo

Mas mainam gamitin ang mga kasamang template at helper script para sa pare-parehong istruktura at maiwasan ang mga pagkakamali sa JSON.

## Kailan ito gagamitin
- Gumawa ng bagong `.ipynb` notebook mula sa simula.
- Gawing organisadong notebook ang mga di-pormal na tala o script.
- Ayusin muli ang isang umiiral na notebook para mas madali itong ulitin at basahin nang mabilis.
- Bumuo ng mga eksperimento o tutorial na babasahin o muling tatakbuhin ng iba.

## Puno ng pagpapasya
- Kung eksploratoryo, analitikal, o nakabatay sa hypothesis ang kahilingan, piliin ang `experiment`.
- Kung panturo, sunod-sunod na hakbang, o para sa isang partikular na tagapakinig ang kahilingan, piliin ang `tutorial`.
- Kung nag-eedit ng umiiral na notebook, ituring ito bilang muling pagsasaayos: panatilihin ang layunin at pagandahin ang istruktura.

## Landas ng kasanayan (itakda nang isang beses)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Ini-install ang mga kasanayang para sa isang user sa `$CODEX_HOME/skills` (default: `~/.codex/skills`).

## Daloy ng trabaho
1. Tukuyin ang layunin.
Tukuyin ang uri ng notebook: `experiment` o `tutorial`.
Itala ang layunin, tagapakinig, at kung ano ang maituturing na "tapos na".

2. Simulan gamit ang template.
Gamitin ang helper script upang maiwasang manu-manong isulat ang hilaw na JSON ng notebook.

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

3. Punan ang notebook ng maliliit at maaaring patakbuhing hakbang.
Ituon ang bawat code cell sa iisang hakbang.
Magdagdag ng maiikling Markdown cell na nagpapaliwanag sa layunin at inaasahang resulta.
Iwasan ang malalaki at maingay na output kung sapat na ang maikling buod.

4. Ilapat ang angkop na padron.
Para sa mga eksperimento, sundin ang `references/experiment-patterns.md`.
Para sa mga tutorial, sundin ang `references/tutorial-patterns.md`.

5. Mag-edit nang ligtas kapag nagtatrabaho sa mga umiiral na notebook.
Panatilihin ang istruktura ng notebook; iwasang baguhin ang pagkakasunod-sunod ng mga cell maliban kung mapapahusay nito ang daloy mula simula hanggang dulo.
Mas mainam ang mga tiyak na pagbabago kaysa lubusang pagsulat muli.
Kung kailangan mong direktang i-edit ang hilaw na JSON, suriin muna ang `references/notebook-structure.md` bago ang iba pa.

6. Patunayan ang resulta.
Patakbuhin ang notebook mula simula hanggang dulo kung pinapayagan ng kapaligiran.
Kung hindi ito maaaring patakbuhin, tahasang sabihin ito at ilahad kung paano ito mabe-verify nang lokal.
Gamitin ang checklist ng huling pagsusuri sa `references/quality-checklist.md`.

## Mga template at helper script
- Matatagpuan ang mga template sa `assets/experiment-template.ipynb` at `assets/tutorial-template.ipynb`.
- Naglo-load ang helper script ng template, ina-update ang cell ng pamagat, at nagsusulat ng notebook.

Lokasyon ng script:
- `$JUPYTER_NOTEBOOK_CLI` (default na naka-install: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Mga tuntunin para sa pansamantala at output na mga file
- Gamitin ang `tmp/jupyter-notebook/` para sa mga pansamantalang file; burahin ang mga ito kapag tapos na.
- Isulat ang mga panghuling artifact sa `output/jupyter-notebook/` kapag nagtatrabaho sa repo na ito.
- Gumamit ng matatag at mapaglarawang mga filename (halimbawa, `ablation-temperature.ipynb`).

## Mga dependency (mag-install lamang kapag kailangan)
Mas mainam gamitin ang `uv` para sa pamamahala ng mga dependency.

Mga opsyonal na Python package para sa lokal na pagpapatakbo ng notebook:

```bash
uv pip install jupyterlab ipykernel
```

Karaniwang Python library lamang ang ginagamit ng kasamang scaffold script, kaya hindi nito kailangan ng mga karagdagang dependency.

## Kapaligiran
Walang kinakailangang variable ng kapaligiran.

## Mapa ng sanggunian
- `references/experiment-patterns.md`: istruktura at mga heuristic ng eksperimento.
- `references/tutorial-patterns.md`: istruktura ng tutorial at daloy ng pagtuturo.
- `references/notebook-structure.md`: hugis ng JSON ng notebook at mga tuntunin sa ligtas na pag-edit.
- `references/quality-checklist.md`: checklist ng panghuling pagpapatunay.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->