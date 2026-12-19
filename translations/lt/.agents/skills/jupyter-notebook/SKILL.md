---
name: jupyter-notebook
---
# Jupyter Notebook įgūdis

Kurkite tvarkingus, atkuriamus Jupyter bloknotus dviem pagrindiniams tikslams:

- Eksperimentams ir tiriamajai analizei
- Mokomosioms priemonėms ir mokymuisi skirtiems nuosekliems vadovams

Kad struktūra būtų nuosekli ir būtų išvengta JSON klaidų, pirmenybę teikite pateiktiems šablonams ir pagalbiniam scenarijui.

## Kada naudoti
- Sukurkite naują `.ipynb` bloknotą nuo nulio.
- Paverskite neapdorotus užrašus ar scenarijus struktūruotu bloknotu.
- Pertvarkykite esamą bloknotą, kad jį būtų lengviau atkurti ir peržvelgti.
- Kurkite eksperimentus ar mokomąsias priemones, kurias skaitys arba vykdys kiti žmonės.

## Sprendimų medis
- Jei užklausa susijusi su tiriamąja ar analitine veikla arba hipotezių tikrinimu, pasirinkite `experiment`.
- Jei užklausa yra mokomoji, skirta nuosekliam paaiškinimui arba konkrečiai auditorijai, pasirinkite `tutorial`.
- Redaguodami esamą bloknotą, laikykite tai pertvarkymu: išsaugokite pradinį tikslą ir patobulinkite struktūrą.

## Įgūdžio kelias (nustatomas vieną kartą)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Naudotojo lygmens įgūdžiai įdiegiami į `$CODEX_HOME/skills` (numatytoji vieta: `~/.codex/skills`).

## Darbo eiga
1. Aiškiai apibrėžkite tikslą.
Nustatykite bloknoto tipą: `experiment` arba `tutorial`.
Apibrėžkite tikslą, auditoriją ir tai, kaip atrodys užbaigtas darbas.

2. Pradėkite nuo šablono.
Naudokite pagalbinį scenarijų, kad nereikėtų rankomis kurti neapdoroto bloknoto JSON.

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

3. Užpildykite bloknotą mažais, vykdomais žingsniais.
Kiekviename kodo langelyje sutelkite dėmesį į vieną žingsnį.
Pridėkite trumpų „Markdown“ langelių, paaiškinančių paskirtį ir laukiamą rezultatą.
Venkite didelių, triukšmingų išvesčių, kai pakanka trumpos santraukos.

4. Taikykite tinkamą šabloną.
Eksperimentams vadovaukitės `references/experiment-patterns.md`.
Mokomosioms priemonėms vadovaukitės `references/tutorial-patterns.md`.

5. Saugiai redaguokite esamus bloknotus.
Išsaugokite bloknoto struktūrą; neperrikiuokite langelių, nebent taip pagerėtų pasakojimo eiga nuo pradžios iki pabaigos.
Pirmenybę teikite tiksliniams pakeitimams, o ne visko perrašymui.
Jei privalote redaguoti neapdorotą JSON, pirmiausia peržiūrėkite `references/notebook-structure.md` pirmiausia.

6. Patikrinkite rezultatą.
Jei aplinka leidžia, vykdykite bloknotą nuo pradžios iki pabaigos.
Jei vykdyti neįmanoma, aiškiai tai nurodykite ir paaiškinkite, kaip patikrinti vietoje.
Paskutiniam patikrinimui naudokite kontrolinį sąrašą, pateiktą faile `references/quality-checklist.md`.

## Šablonai ir pagalbinis scenarijus
- Šablonai yra `assets/experiment-template.ipynb` ir `assets/tutorial-template.ipynb`.
- Pagalbinis scenarijus įkelia šabloną, atnaujina pavadinimo langelį ir įrašo bloknotą.

Scenarijaus kelias:
- `$JUPYTER_NOTEBOOK_CLI` (įdiegus numatytoji vieta: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Laikinųjų failų ir išvesties tvarka
- Naudokite `tmp/jupyter-notebook/` tarpiniams failams; baigę juos ištrinkite.
- Galutinius failus įrašykite į `output/jupyter-notebook/` kai dirbate šioje saugykloje.
- Naudokite pastovius, aprašomuosius failų pavadinimus (pavyzdžiui, `ablation-temperature.ipynb`).

## Priklausomybės (diekite tik tada, kai reikia)
Priklausomybėms tvarkyti pirmenybę teikite `uv` priklausomybėms tvarkyti.

Pasirenkami vietinio bloknotų vykdymo Python paketai:

```bash
uv pip install jupyterlab ipykernel
```

Pateiktas karkaso kūrimo scenarijus naudoja tik standartinę Python biblioteką ir nereikalauja papildomų priklausomybių.

## Aplinka
Privalomų aplinkos kintamųjų nėra.

## Nuorodų sąrašas
- `references/experiment-patterns.md`: eksperimentų struktūra ir euristikos.
- `references/tutorial-patterns.md`: mokomųjų priemonių struktūra ir mokymo eiga.
- `references/notebook-structure.md`: bloknoto JSON struktūra ir saugaus redagavimo taisyklės.
- `references/quality-checklist.md`: galutinis patikrinimo sąrašas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->