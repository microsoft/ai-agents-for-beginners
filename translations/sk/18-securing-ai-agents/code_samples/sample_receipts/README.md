# Ukážkové súbory potvrdení

Štyri vopred vygenerované súbory potvrdení na kontrolu bez spustenia notebooku.

| Súbor | Čo obsahuje |
|---|---|
| `01_valid_receipt.json` | Platné podpísané potvrdenie pre `lookup_flights` volanie nástroja. Overenie vráti True. |
| `02_tampered_receipt.json` | Rovnaké potvrdenie s jedným poľom upraveným po podpísaní. Overenie vráti False. |
| `03_chain_three_receipts.json` | Reťazec troch platných potvrdení (search, hold, book) pričom `previous_receipt_hash` každé odkazuje na predchádzajúce. |
| `04_resigned_receipt.json` | Rovnaké potvrdenie, pozmenené a následne znovu podpísané útočníkom, pričom je v ňom vložený vlastný verejný kľúč útočníka. Overenie pomocou kľúča, ktorý obsahuje, je úspešné. Overenie pomocou kľúča vydavateľa zlyhá. |

Ukážkové súbory podpisujú kanonické bajty JCS obsahu priamo pomocou Ed25519.
SHA-256 sa naďalej používa pre súhrny obsahu a odkazy v reťazci potvrdení, nie ako
dodatočný predbežný hash pred podpísaním.

## Overenie ukážok

V `18-signed-receipts.ipynb`, najprv spustite nastavenie a oddiely 1 až 3.
Oddiel 3 definuje `verify_chain`; samotné oddiely 1 a 2 nestačia.
Potom spustite nasledujúci blok v novej bunke; pracovný adresár notebooku musí byť
nastavený na `18-securing-ai-agents/code_samples`. Cesty k ukážkovým súborom nižšie sú relatívne
k tomuto adresáru.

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

### Kontrola príkladu bez Jupyteru

V koreňovom adresári repozitára nainštalujte závislosti lekcie a spustite:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Tieto testy spúšťajú príklady v Pythone z notebooku a presný blok z README
uvedený vyššie. Kontrolujú tiež, či overovacie funkcie odmietnu pozmenené údaje a kľúče bez pripnutého odtlačku.
Testy preskočia bunku `%pip` nastavenia notebooku, pretože závislosti
sa inštalujú samostatne. Notebook ani ukážkové súbory nemenia.

## Ako boli vygenerované

Ukážkové súbory používajú rovnakú cestu vykonávania kódu ako notebook, jeden pevne určený podpisový kľúč
a pevne určené časové značky, aby sa bajty dali reprodukovať. Opätovné vygenerovanie:

```bash
python3 generate_fixtures.py
```

(Skript sa nachádza `generate_fixtures.py` v tomto adresári.)

`../test_signed_receipts.py` automaticky kontroluje toto všetko: spustí kód
notebooku, overí tieto štyri ukážkové súbory pomocou
`verify_receipt` notebooku a `verify_chain`a potvrdí, že opätovné vygenerovanie
ukážkových súborov vytvorí totožné bajty. Z `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Čo sa študenti naučia pri skúmaní surového JSON

Čítanie surového formátu potvrdenia pomáha vytvoriť si predstavu o veciach, ktoré bunky v notebooku
nemusia vždy objasniť. Študenti, ktorí si JSON prezerajú len zbežne, si často všimnú:

1. Podpis je nepriehľadný reťazec base64url, ale všetky ostatné polia sú čitateľný text
   vo formáte JSON. Podpis obsah nezašifruje, ale potvrdzuje jeho pravosť.
2. Kľúč `public_key` je vložený v potvrdení, vďaka čomu je súbor
   samostatný, ale audítor pri overovaní nepoužíva tento kľúč. Porovnajte ho
   `02_tampered_receipt.json` s `04_resigned_receipt.json`: oba súbory boli
   po podpísaní pozmenené, ale druhý bol znovu podpísaný vlastným kľúčom útočníka,
   preto sa overí pomocou kľúča, ktorý obsahuje. Vložený kľúč
   potvrdzuje, že súbor je vnútorne konzistentný. Iba kľúč získaný
   z iného zdroja prezradí, kto ho vydal.
3. Úprava jediného znaku v ktoromkoľvek poli mimo `signature`, a následné
   opätovné porovnanie tohto súboru s `02_tampered_receipt.json`, názorne ukazuje
   mechanizmus na úrovni bajtov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->