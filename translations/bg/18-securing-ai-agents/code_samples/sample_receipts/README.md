# Файлове с примерни разписки

Четири предварително генерирани файла с разписки за преглед, без да се изпълнява тетрадката.

| Файл | Какво представлява |
|---|---|
| `01_valid_receipt.json` | Валидна подписана разписка за `lookup_flights` извикване на инструмент. Проверката връща True. |
| `02_tampered_receipt.json` | Същата разписка с променено след подписването едно поле. Проверката връща False. |
| `03_chain_three_receipts.json` | Верига от три валидни разписки (search, hold, book) с `previous_receipt_hash` всяка от които е свързана с предходната. |
| `04_resigned_receipt.json` | Същата разписка, подправена и след това повторно подписана от нападател, като в нея е вграден неговият собствен публичен ключ. Проверката е успешна спрямо вградения в нея ключ. Неуспешна е спрямо ключа на издателя. |

Примерните файлове подписват каноничните JCS байтове на полезния товар директно с Ed25519.
SHA-256 продължава да се използва за дайджести на съдържанието и връзки във веригата от разписки, а не като
допълнително предварително хеширане преди подписването.

## Проверка на примерите

В `18-signed-receipts.ipynb`, изпълнете първо Setup и раздели 1–3.
Раздел 3 дефинира `verify_chain`; само раздели 1 и 2 не са достатъчни.
След това изпълнете следния блок в нова клетка, като работната директория на тетрадката е
зададена на `18-securing-ai-agents/code_samples`. Пътищата до примерните файлове по-долу са относителни
спрямо тази директория.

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

### Проверка на примера без Jupyter

От основната директория на хранилището инсталирайте зависимостите на урока и изпълнете:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Тези тестове изпълняват примерите на Python от тетрадката и точния блок от README
по-горе. Проверяват също дали проверяващите програми отхвърлят подправяне и ключове, които не са фиксирани.
Тестовете пропускат клетката за `%pip` настройка на тетрадката, тъй като зависимостите
се инсталират отделно. Те не променят тетрадката или примерните файлове.

## Как са генерирани

Примерните файлове използват същия път на изпълнение на кода като тетрадката, с един фиксиран ключ за подписване
и фиксирани времеви отметки за възпроизводимост на байтовете. За да ги генерирате отново:

```bash
python3 generate_fixtures.py
```

(Скриптът се намира в `generate_fixtures.py` в тази директория.)

`../test_signed_receipts.py` проверява автоматично всичко това: изпълнява кода на
тетрадката, проверява тези четири примерни файла с
`verify_receipt` и `verify_chain`, и потвърждава, че повторното генериране на
От `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Какво научават учениците, като разглеждат необработения JSON

Прочитането на необработения формат на разписката изгражда интуиция, която клетките в тетрадката
невинаги дават. Учениците, които преглеждат JSON набързо, често забелязват:

1. Подписът е непрозрачен низ в base64url, но всяко друго поле е обикновен
   четим JSON. Подписът не криптира съдържанието, а удостоверява автентичността му.
2. Публичният ключ `public_key` е вграден в разписката, което прави файла
   самостоятелен, но не е ключът, спрямо който проверява одиторът. Сравнете
   `02_tampered_receipt.json` с `04_resigned_receipt.json`: и двете са
   променени след подписването, но втората е подписана повторно със собствения
   ключ на нападателя, затова проверката ѝ е успешна спрямо ключа, който носи. Вграденият ключ
   показва, че файлът е вътрешно непротиворечив. Само ключ, получен
   от друго място, показва кой го е издал.
3. Промяната на един-единствен знак във всяко поле извън `signature`, а след това
   повторното сравняване на този файл с `02_tampered_receipt.json`, прави
   механизма на ниво байтове нагледен.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->