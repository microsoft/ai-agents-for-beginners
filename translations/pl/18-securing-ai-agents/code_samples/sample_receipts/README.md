# Przykładowe pliki paragonów

Cztery wcześniej wygenerowane pliki paragonów do sprawdzenia bez uruchamiania notatnika.

| Plik | Opis |
|---|---|
| `01_valid_receipt.json` | Prawidłowy podpisany paragon dla `lookup_flights` wywołania narzędzia. Weryfikacja zwraca True. |
| `02_tampered_receipt.json` | Ten sam paragon ze zmodyfikowanym po podpisaniu polem. Weryfikacja zwraca False. |
| `03_chain_three_receipts.json` | Łańcuch trzech prawidłowych paragonów (search, hold, book) z `previous_receipt_hash` powiązaniem każdego z poprzednim. |
| `04_resigned_receipt.json` | Ten sam paragon, zmodyfikowany, a następnie ponownie podpisany przez atakującego, z osadzonym kluczem publicznym atakującego. Weryfikacja przechodzi z użyciem zawartego w nim klucza. Nie przechodzi z użyciem klucza wystawcy. |

Pliki przykładowe podpisują bezpośrednio kanoniczne bajty JCS ładunku za pomocą Ed25519.
SHA-256 jest nadal używany do tworzenia skrótów treści i powiązań w łańcuchu paragonów, a nie jako
dodatkowy skrót wstępny przed podpisaniem.

## Weryfikacja przykładów

W `18-signed-receipts.ipynb`, najpierw uruchom Setup oraz sekcje od 1 do 3.
Sekcja 3 definiuje `verify_chain`; same sekcje 1 i 2 nie wystarczą.
Następnie uruchom poniższy blok w nowej komórce, ustawiając katalog roboczy notatnika
na `18-securing-ai-agents/code_samples`. Ścieżki do plików przykładowych poniżej są względne
względem tego katalogu.

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### Sprawdzanie przykładu bez Jupytera

W katalogu głównym repozytorium zainstaluj zależności lekcji i uruchom:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Te testy wykonują przykłady w Pythonie z notatnika oraz dokładny blok README
powyżej. Sprawdzają także, czy weryfikatory odrzucają zmodyfikowane dane i nieprzypięte klucze.
Testy pomijają komórkę `%pip` konfiguracji notatnika, ponieważ zależności
są instalowane osobno. Nie zmieniają notatnika ani plików przykładowych.

## Jak zostały wygenerowane

Pliki przykładowe korzystają z tej samej ścieżki kodu co notatnik, z jednym stałym kluczem podpisującym
i stałymi znacznikami czasu, aby zapewnić powtarzalność bajtową. Aby wygenerować je ponownie:

```bash
python3 generate_fixtures.py
```

(Skrypt znajduje się w `generate_fixtures.py` w tym katalogu.)

`../test_signed_receipts.py` automatycznie sprawdza to wszystko: uruchamia kod
notatnika, weryfikuje te cztery pliki przykładowe za pomocą notatnikowych
`verify_receipt` oraz `verify_chain`i potwierdza, że ponowne wygenerowanie
plików przykładowych daje identyczne bajty. Z `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Czego uczniowie uczą się, analizując surowy JSON

Czytanie surowego formatu paragonu pomaga wyrobić intuicję, której komórki w notatniku
nie zawsze dostarczają. Uczniowie, którzy pobieżnie przeglądają JSON, często zauważają:

1. Podpis jest nieprzejrzystym ciągiem base64url, ale każde pozostałe pole to zwykły
   czytelny JSON. Podpis nie szyfruje treści — poświadcza ją.
2. Klucz `public_key` jest osadzony w paragonie, dzięki czemu plik
   jest samowystarczalny, ale audytor nie używa go do weryfikacji. Porównaj
   `02_tampered_receipt.json` z `04_resigned_receipt.json`: oba pliki zostały
   zmienione po podpisaniu, ale drugi podpisano ponownie własnym kluczem atakującego,
   więc przechodzi weryfikację przy użyciu klucza, który zawiera. Osadzony klucz
   informuje, że plik jest wewnętrznie spójny. Tylko klucz uzyskany
   z innego źródła pozwala ustalić, kto go wystawił.
3. Zmiana pojedynczego znaku w dowolnym polu poza `signature`, a następnie
   ponowne porównanie tego pliku z `02_tampered_receipt.json`, pozwala namacalnie zrozumieć
   mechanizm działania na poziomie bajtów.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->