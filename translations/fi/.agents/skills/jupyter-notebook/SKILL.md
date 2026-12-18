---
name: jupyter-notebook
---
# Jupyter Notebook -taito

Luo selkeitä ja toistettavia Jupyter-muistikirjoja kahteen ensisijaiseen käyttötarkoitukseen:

- Kokeet ja tutkiva analyysi
- Oppaat ja opetuskäyttöön tarkoitetut vaiheittaiset ohjeet

Suosi mukana toimitettuja malleja ja apuskriptiä, jotta rakenne pysyy yhtenäisenä ja JSON-virheitä tulee vähemmän.

## Milloin käyttää
- Luo uusi `.ipynb` muistikirja alusta alkaen.
- Muunna luonnosmaiset muistiinpanot tai skriptit jäsennellyksi muistikirjaksi.
- Muokkaa olemassa oleva muistikirja uudelleen niin, että sitä on helpompi toistaa ja silmäillä.
- Rakenna kokeita tai oppaita, joita muut lukevat tai suorittavat uudelleen.

## Päätöspuu
- Jos pyyntö on tutkiva, analyyttinen tai hypoteesilähtöinen, valitse `experiment`.
- Jos pyyntö on opastava, vaiheittainen tai tietylle yleisölle suunnattu, valitse `tutorial`.
- Jos muokkaat olemassa olevaa muistikirjaa, käsittele sitä uudelleenjärjestelynä: säilytä tarkoitus ja paranna rakennetta.

## Taitopolku (määritetään kerran)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Käyttäjäkohtaiset taidot asennetaan hakemistoon `$CODEX_HOME/skills` (oletus: `~/.codex/skills`).

## Työnkulku
1. Määritä tarkoitus.
Tunnista muistikirjan tyyppi: `experiment` tai `tutorial`.
Kirjaa tavoite, kohdeyleisö ja se, miltä "valmis" näyttää.

2. Luo runko mallista.
Käytä apuskriptiä, jotta sinun ei tarvitse laatia raakaa muistikirjan JSONia käsin.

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

3. Täydennä muistikirja pienillä, suoritettavilla vaiheilla.
Pidä kunkin koodisolun sisältö rajattuna yhteen vaiheeseen.
Lisää lyhyitä Markdown-soluja, joissa selitetään tarkoitus ja odotettu tulos.
Vältä suuria, kohinaisia tulosteita, kun lyhyt yhteenveto riittää.

4. Käytä sopivaa toimintamallia.
Kokeissa noudata `references/experiment-patterns.md`.
Oppaissa noudata `references/tutorial-patterns.md`.

5. Muokkaa turvallisesti, kun käsittelet olemassa olevia muistikirjoja.
Säilytä muistikirjan rakenne; vältä solujen järjestyksen muuttamista, ellei se paranna etenemistä alusta loppuun.
Suosi kohdennettuja muokkauksia kokonaisten uudelleenkirjoitusten sijaan.
Jos sinun täytyy muokata raakaa JSONia, tarkista `references/notebook-structure.md` ensin.

6. Tarkista tulos.
Suorita muistikirja alusta loppuun, jos ympäristö sallii.
Jos suorittaminen ei ole mahdollista, kerro siitä selvästi ja mainitse, miten sen voi tarkistaa paikallisesti.
Käytä kohdassa olevaa viimeisen tarkistuksen luetteloa `references/quality-checklist.md`.

## Mallit ja apuskripti
- Mallit sijaitsevat kansiossa `assets/experiment-template.ipynb` ja `assets/tutorial-template.ipynb`.
- Apuskripti lataa mallin, päivittää otsikkosolun ja kirjoittaa muistikirjan.

Skriptin polku:
- `$JUPYTER_NOTEBOOK_CLI` (asennuksen oletus: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Väliaikais- ja tulostekäytännöt
- Käytä `tmp/jupyter-notebook/` väliaikaisille tiedostoille; poista ne, kun olet valmis.
- Tallenna lopulliset artefaktit hakemistoon `output/jupyter-notebook/` kun työskentelet tässä repositoriossa.
- Käytä vakaita, kuvaavia tiedostonimiä (esimerkiksi, `ablation-temperature.ipynb`).

## Riippuvuudet (asenna vain tarvittaessa)
Suosi `uv` riippuvuuksien hallintaan.

Valinnaiset Python-paketit muistikirjojen paikalliseen suorittamiseen:

```bash
uv pip install jupyterlab ipykernel
```

Mukana toimitettu rungon luontiskripti käyttää vain Pythonin vakiokirjastoa eikä vaadi lisäriippuvuuksia.

## Ympäristö
Ympäristömuuttujia ei vaadita.

## Viitekartta
- `references/experiment-patterns.md`: kokeen rakenne ja heuristiikat.
- `references/tutorial-patterns.md`: oppaan rakenne ja opetuksen kulku.
- `references/notebook-structure.md`: muistikirjan JSON-rakenne ja turvallisen muokkauksen säännöt.
- `references/quality-checklist.md`: lopullinen tarkistuslista.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->