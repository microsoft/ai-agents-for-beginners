# Struktura notatnika

Notatniki Jupyter są dokumentami JSON o następującej ogólnej strukturze:

- `nbformat` oraz `nbformat_minor`
- `metadata`
- `cells` (lista komórek Markdown i komórek kodu)

Podczas programowej edycji `.ipynb` plików:

- Zachowaj `nbformat` oraz `nbformat_minor` z szablonu.
- Zachowuj `cells` jako uporządkowaną listę; nie zmieniaj kolejności, chyba że jest to zamierzone.
- W przypadku komórek kodu ustaw `execution_count` na `null` w przypadku braku danych.
- W przypadku komórek kodu ustaw `outputs` na pustą listę podczas tworzenia szkieletu.
- W przypadku komórek Markdown zachowaj `cell_type="markdown"` oraz `metadata={}`.

Preferuj tworzenie szkieletu na podstawie dołączonych szablonów lub `new_notebook.py` (na przykład `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) zamiast ręcznie tworzyć surowy kod JSON notatnika.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->