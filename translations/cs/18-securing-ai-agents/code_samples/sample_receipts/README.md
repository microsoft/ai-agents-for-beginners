# Ukázkové soubory s potvrzeními

Čtyři předem vygenerované soubory s potvrzeními, které si můžete prohlédnout bez spuštění notebooku.

| Soubor | Popis |
|---|---|
| `01_valid_receipt.json` | Platné podepsané potvrzení pro `lookup_flights` volání nástroje. Ověření vrátí True. |
| `02_tampered_receipt.json` | Stejné potvrzení s jedním polem změněným po podepsání. Ověření vrátí False. |
| `03_chain_three_receipts.json` | Řetězec tří platných potvrzení (search, hold, book) a `previous_receipt_hash` každé propojuje s předchozím. |
| `04_resigned_receipt.json` | Stejné potvrzení, které bylo pozměněno a poté znovu podepsáno útočníkem; obsahuje jeho vlastní veřejný klíč. Ověření uspěje s klíčem, který obsahuje. S klíčem vydavatele selže. |

Testovací soubory podepisují kanonické bajty JCS datové části přímo pomocí Ed25519.
SHA-256 se nadále používá pro kontrolní součty obsahu a odkazy v řetězci potvrzení, nikoli jako
dodatečný předhash před podepsáním.

## Ověření ukázkových souborů

V `18-signed-receipts.ipynb`nejprve spusťte Setup a části 1 až 3.
Část 3 definuje `verify_chain`; samotné části 1 a 2 nestačí.
Poté spusťte následující blok v nové buňce a nastavte pracovní adresář notebooku
na `18-securing-ai-agents/code_samples`. Níže uvedené cesty k testovacím souborům jsou relativní
vzhledem k tomuto adresáři.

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

### Kontrola příkladu bez Jupyteru

V kořenovém adresáři repozitáře nainstalujte závislosti lekce a spusťte:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Tyto testy spouštějí ukázky Pythonu z notebooku i přesný blok z výše uvedeného souboru README.
Ověřují také, že ověřovací nástroje odmítnou pozměněná potvrzení a nepřipnuté klíče. Testy vynechávají buňku
nastavení notebooku, protože závislosti `%pip` se instalují samostatně. Testy nijak nemění notebook ani testovací soubory.
Jsou nainstalovány samostatně. Testy nijak nemění notebook ani testovací soubory.

## Jak byly vygenerovány

Testovací soubory používají stejnou cestu zpracování jako notebook, jeden pevně daný podpisový klíč a pevně daná časová razítka, aby byly bajty reprodukovatelné.
Opětovné vygenerování:

```bash
python3 generate_fixtures.py
```

(Skript se nachází v `generate_fixtures.py` tomto adresáři.)

`../test_signed_receipts.py` vše automaticky ověřuje: spouští kód
notebooku, ověřuje tato čtyři potvrzení pomocí
`verify_receipt` a `verify_chain`a potvrzuje, že opětovným vygenerováním vzniknou totožné bajty. Z
V `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Co se studenti naučí při prohlížení surového JSON

Čtení nezpracovaného formátu potvrzení pomáhá získat představu, kterou buňky notebooku ne vždy poskytují.
Studenti, kteří si JSON zběžně prohlédnou, si často všimnou:

1. Podpis je neprůhledný řetězec base64url, ale všechna ostatní pole jsou čitelný prostý JSON.
   Podpis obsah nezašifruje; potvrzuje jeho pravost.
2. Klíč `public_key` je vložen do potvrzení, díky čemuž je soubor soběstačný, ale auditor podle něj podpis neověřuje. Porovnejte
   Porovnejte
   `02_tampered_receipt.json` s `04_resigned_receipt.json`: obě byly
   po podepsání pozměněny, ale druhé bylo znovu podepsáno vlastním klíčem útočníka, takže je lze ověřit pomocí klíče, který obsahuje. Vložený klíč
   vlastním klíčem útočníka, takže je lze ověřit pomocí klíče, který obsahuje. Vložený klíč
   vám říká, že soubor je vnitřně konzistentní. Jen klíč získaný
   jinde vám řekne, kdo soubor vydal.
3. Změna jediného znaku libovolného pole mimo `signature`, a následné
   opětovné porovnání tohoto souboru s `02_tampered_receipt.json`demonstruje
   mechanismus na úrovni bajtů.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->