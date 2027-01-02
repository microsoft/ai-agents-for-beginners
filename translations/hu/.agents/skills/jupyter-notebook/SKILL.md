---
name: jupyter-notebook
---
# Jupyter Notebook-készség

Készíts tiszta, reprodukálható Jupyter-notebookokat két fő célra:

- Kísérletek és feltáró elemzések
- Oktatóanyagok és tanítási célú útmutatók

Az egységes felépítés és a kevesebb JSON-hiba érdekében részesítsd előnyben a mellékelt sablonokat és segédszkriptet.

## Mikor használd
- Hozz létre egy új `.ipynb` jegyzetfüzetet a semmiből.
- Alakítsd a vázlatos jegyzeteket vagy szkripteket strukturált jegyzetfüzetté.
- Dolgozz át egy meglévő jegyzetfüzetet, hogy reprodukálhatóbb és könnyebben áttekinthető legyen.
- Készíts olyan kísérleteket vagy oktatóanyagokat, amelyeket mások is elolvasnak vagy újra lefuttatnak.

## Döntési fa
- Ha a kérés feltáró, elemző vagy hipotézisvezérelt, válaszd a `experiment`.
- Ha a kérés oktatási célú, lépésről lépésre haladó vagy egy adott közönségre szabott, válaszd a `tutorial`.
- Meglévő jegyzetfüzet szerkesztésekor kezeld a feladatot átdolgozásként: őrizd meg a szándékot, és javítsd a felépítést.

## Készség útvonala (egyszeri beállítás)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

A felhasználói szintű készségek ide kerülnek: `$CODEX_HOME/skills` (alapértelmezés szerint: `~/.codex/skills`).

## Munkafolyamat
1. Határozd meg a szándékot.
Azonosítsd a jegyzetfüzet típusát: `experiment` vagy `tutorial`.
Rögzítsd a célt, a közönséget, és azt, hogy mit jelent a feladat elkészülte.

2. Indulj ki a sablonból.
Használd a segédszkriptet, hogy ne kelljen kézzel megírnod a nyers notebook-JSON-t.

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

3. Töltsd meg a jegyzetfüzetet kis, futtatható lépésekkel.
Minden kódcellában egyetlen lépésre összpontosíts.
Rövid Markdown-cellákkal magyarázd el a célt és a várt eredményt.
Kerüld a nagy, zajos kimeneteket, ha egy rövid összefoglaló is elegendő.

4. Alkalmazd a megfelelő mintát.
Kísérleteknél kövesd ezt: `references/experiment-patterns.md`.
Oktatóanyagoknál kövesd ezt: `references/tutorial-patterns.md`.

5. Meglévő jegyzetfüzetek szerkesztésekor járj el biztonságosan.
Őrizd meg a jegyzetfüzet felépítését; ne rendezd át a cellákat, kivéve, ha ez javítja a felülről lefelé haladó történetvezetést.
A teljes átírás helyett részesítsd előnyben a célzott módosításokat.
Ha nyers JSON-t kell szerkesztened, először nézd át ezt: `references/notebook-structure.md` először.

6. Ellenőrizd az eredményt.
Ha a környezet lehetővé teszi, futtasd végig a jegyzetfüzetet az elejétől a végéig.
Ha a végrehajtás nem lehetséges, ezt mondd ki egyértelműen, és írd le, hogyan ellenőrizhető helyben.
Használd az utolsó ellenőrzési listát itt: `references/quality-checklist.md`.

## Sablonok és segédszkript
- A sablonok itt találhatók: `assets/experiment-template.ipynb` és `assets/tutorial-template.ipynb`.
- A segédszkript betölt egy sablont, frissíti a címcellát, majd elmenti a jegyzetfüzetet.

Szkript útvonala:
- `$JUPYTER_NOTEBOOK_CLI` (telepítéskor alapértelmezés szerint: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Ideiglenes és kimeneti fájlokra vonatkozó konvenciók
- Használd ezt: `tmp/jupyter-notebook/` köztes fájlokhoz; ha végeztél, töröld őket.
- A végleges fájlokat ide mentsd: `output/jupyter-notebook/` ha ebben a repóban dolgozol.
- Használj stabil, leíró fájlneveket, (például: `ablation-temperature.ipynb`).

## Függőségek (csak szükség esetén telepíts)
Részesítsd előnyben ezt: `uv` a függőségek kezeléséhez.

Opcionális Python-csomagok a jegyzetfüzetek helyi futtatásához:

```bash
uv pip install jupyterlab ipykernel
```

A mellékelt vázlatkészítő szkript csak a Python standard könyvtárát használja, és nem igényel további függőségeket.

## Környezet
Nincsenek kötelező környezeti változók.

## Hivatkozási térkép
- `references/experiment-patterns.md`: kísérleti felépítés és heurisztikák.
- `references/tutorial-patterns.md`: oktatóanyag-felépítés és tanítási folyamat.
- `references/notebook-structure.md`: a notebook JSON-felépítése és a biztonságos szerkesztés szabályai.
- `references/quality-checklist.md`: végső ellenőrzési lista.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->