---
name: jupyter-notebook
---
# Umiejętność Jupyter Notebook

Twórz przejrzyste, odtwarzalne notebooki Jupyter w dwóch głównych trybach:

- Eksperymenty i analiza eksploracyjna
- Samouczki i instruktaże zorientowane na nauczanie

Korzystaj z dołączonych szablonów i skryptu pomocniczego, aby zachować spójną strukturę i uniknąć błędów w JSON.

## Kiedy używać
- Utwórz nowy `.ipynb` notebook od podstaw.
- Przekształć nieuporządkowane notatki lub skrypty w uporządkowany notebook.
- Zrefaktoryzuj istniejący notebook, aby łatwiej było go odtworzyć i szybko przejrzeć.
- Przygotuj eksperymenty lub samouczki, które będą czytać lub ponownie uruchamiać inne osoby.

## Drzewo decyzyjne
- Jeśli zadanie ma charakter eksploracyjny, analityczny lub opiera się na hipotezach, wybierz `experiment`.
- Jeśli zadanie ma charakter instruktażowy, przebiega krok po kroku lub jest dostosowane do konkretnej grupy odbiorców, wybierz `tutorial`.
- Podczas edycji istniejącego notebooka potraktuj to jako refaktoryzację: zachowaj pierwotny zamysł i popraw strukturę.

## Ścieżka umiejętności (ustaw raz)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Umiejętności dostępne dla użytkownika są instalowane w `$CODEX_HOME/skills` (domyślnie: `~/.codex/skills`).

## Przebieg pracy
1. Określ cel.
Ustal rodzaj notebooka: `experiment` lub `tutorial`.
Określ cel, odbiorców i kryteria ukończenia.

2. Utwórz szkielet na podstawie szablonu.
Skorzystaj ze skryptu pomocniczego, aby uniknąć ręcznego tworzenia surowego JSON-a notebooka.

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

3. Wypełnij notebook krótkimi, możliwymi do uruchomienia krokami.
Każda komórka kodu powinna skupiać się na jednym kroku.
Dodaj krótkie komórki Markdown objaśniające cel i oczekiwany wynik.
Unikaj obszernych, mało czytelnych wyników, jeśli wystarczy krótkie podsumowanie.

4. Zastosuj odpowiedni wzorzec.
W przypadku eksperymentów postępuj zgodnie z `references/experiment-patterns.md`.
W przypadku samouczków postępuj zgodnie z `references/tutorial-patterns.md`.

5. Bezpiecznie edytuj istniejące notebooki.
Zachowaj strukturę notebooka; nie zmieniaj kolejności komórek, chyba że poprawi to narrację od początku do końca.
Wybieraj ukierunkowane zmiany zamiast przepisywania całości.
Jeśli musisz edytować surowy JSON, najpierw zapoznaj się z `references/notebook-structure.md` najpierw.

6. Sprawdź wynik.
Jeśli środowisko na to pozwala, uruchom notebook od początku do końca.
Jeśli uruchomienie nie jest możliwe, wyraźnie o tym napisz i wskaż, jak przeprowadzić lokalną weryfikację.
Skorzystaj z końcowej listy kontrolnej w `references/quality-checklist.md`.

## Szablony i skrypt pomocniczy
- Szablony znajdują się w `assets/experiment-template.ipynb` i `assets/tutorial-template.ipynb`.
- Skrypt pomocniczy wczytuje szablon, aktualizuje komórkę tytułową i zapisuje notebook.

Ścieżka do skryptu:
- `$JUPYTER_NOTEBOOK_CLI` (domyślnie instalowana lokalizacja: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Zasady dotyczące plików tymczasowych i wynikowych
- Używaj `tmp/jupyter-notebook/` do plików pośrednich; po zakończeniu usuń je.
- Zapisuj gotowe artefakty w `output/jupyter-notebook/` podczas pracy w tym repozytorium.
- Używaj stabilnych, opisowych nazw plików (na przykład `ablation-temperature.ipynb`).

## Zależności (instaluj tylko w razie potrzeby)
Preferuj `uv` do zarządzania zależnościami.

Opcjonalne pakiety Pythona do lokalnego uruchamiania notebooków:

```bash
uv pip install jupyterlab ipykernel
```

Dołączony skrypt tworzący szkielet korzysta wyłącznie ze standardowej biblioteki Pythona i nie wymaga dodatkowych zależności.

## Środowisko
Nie są wymagane żadne zmienne środowiskowe.

## Mapa materiałów referencyjnych
- `references/experiment-patterns.md`: struktura eksperymentu i heurystyki.
- `references/tutorial-patterns.md`: struktura samouczka i przebieg nauczania.
- `references/notebook-structure.md`: format JSON notebooka i zasady bezpiecznej edycji.
- `references/quality-checklist.md`: końcowa lista kontrolna walidacji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->