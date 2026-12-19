# Примерне датотеке са потврдама

Четири унапред генерисане датотеке са потврдама за преглед без покретања бележнице.

| Датотека | О чему је реч |
|---|---|
| `01_valid_receipt.json` | Важећа потписана потврда за `lookup_flights` позив алата. Провера враћа True. |
| `02_tampered_receipt.json` | Иста потврда са једним пољем измењеним након потписивања. Провера враћа False. |
| `03_chain_three_receipts.json` | Ланац од три важеће потврде (search, hold, book) са `previous_receipt_hash` од којих је свака повезана са претходном. |
| `04_resigned_receipt.json` | Иста потврда је измењена, а затим је нападач поново потписао својим јавним кључем, који је уградио у потврду. Провера успева помоћу кључа који се налази у њој. Не успева помоћу кључа издаваоца. |

Примерне датотеке потписују канонске JCS бајтове корисног садржаја директно помоћу Ed25519.
SHA-256 се и даље користи за сажетке садржаја и везе у ланцу потврда, а не као
додатно претходно хеширање пре потписивања.

## Провера примера

У `18-signed-receipts.ipynb`, прво покрените Setup и одељке од 1 до 3.
Одељак 3 дефинише `verify_chain`; само одељци 1 и 2 нису довољни.
Затим покрените следећи блок у новој ћелији, тако да радни директоријум бележнице буде
подешен на `18-securing-ai-agents/code_samples`. Путање до примерних датотека испод су релативне
у односу на тај директоријум.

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

### Провера примера без Jupyter-а

Из основног директоријума репозиторијума инсталирајте зависности за лекцију и покрените:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Ови тестови извршавају примере Python-а из бележнице и тачан блок из README-а
изнад. Такође проверавају да верификатори одбацују измене и неприкачене кључеве. Тестови прескачу
ћелију за подешавање у бележници `%pip` јер се зависности
инсталирају засебно. Они не мењају бележницу ни примерне датотеке.

## Како су генерисане

Примерне датотеке користе исти пут извршавања кода као бележница, са једним фиксним кључем за потписивање
и фиксним временским ознакама ради поновљивости бајтова. За поновно генерисање:

```bash
python3 generate_fixtures.py
```

(Скрипта се налази у `generate_fixtures.py` у овом директоријуму.)

`../test_signed_receipts.py` аутоматски проверава све ово: покреће
код бележнице, проверава ове четири примерне датотеке помоћу
`verify_receipt` и `verify_chain`, и потврђује да поновно генерисање
Директоријум: `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Шта студенти сазнају прегледом сировог JSON-а

Читање сировог формата потврде помаже да се стекне интуиција коју ћелије у бележници
не пружају увек. Студенти који летимично прегледају JSON често примете:

1. Потпис је непрозирни base64url низ, али су сва друга поља обичан
   читљиви JSON. Потпис не шифрује садржај; он потврђује његову веродостојност.
2. Јавни кључ `public_key` уграђен је у потврду, што датотеку чини
   самосталном, али то није кључ на основу ког је ревизор проверава. Упоредите
   `02_tampered_receipt.json` са `04_resigned_receipt.json`: обе су измењене након потписивања, али је друга поново потписана
   нападачевим сопственим кључем, па је провера успела помоћу кључа који садржи. Уграђени кључ
   говори вам да је датотека интерно доследна. Само кључ прибављен
   из другог извора говори вам ко ју је издао.
   Мењање једног знака у било ком пољу ван
3. , а затим `signature`поновно упоређивање ове датотеке са
   , чини механизам `02_tampered_receipt.json`на нивоу бајтова
   опипљивим.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->