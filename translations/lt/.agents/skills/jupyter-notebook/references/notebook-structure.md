# Užrašinės struktūra

Jupyter užrašinės yra JSON dokumentai, kurių aukšto lygio struktūra tokia:

- `nbformat` ir `nbformat_minor`
- `metadata`
- `cells` (Markdown ir kodo langelių sąrašas)

Redaguojant `.ipynb` failus programiškai:

- Išsaugokite `nbformat` ir `nbformat_minor` iš šablono.
- Laikykite `cells` kaip sutvarkytą sąrašą; neperrikiuokite, nebent tai daroma tyčia.
- Kodo langeliuose nustatykite `execution_count` į `null` kai reikšmė nežinoma.
- Kodo langeliuose nustatykite `outputs` į tuščią sąrašą, kai kuriate karkasą.
- Markdown langeliuose palikite `cell_type="markdown"` ir `metadata={}`.

Verčiau kurkite pradinį karkasą iš kartu pateiktų šablonų arba `new_notebook.py` (pavyzdžiui, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) užuot rankiniu būdu kūrę neapdorotą užrašinės JSON struktūrą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->