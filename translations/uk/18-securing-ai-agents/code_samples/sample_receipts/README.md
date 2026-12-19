# Приклади квитанцій

Чотири попередньо згенеровані файли квитанцій для перегляду без запуску ноутбука.

| Файл | Опис |
|---|---|
| `01_valid_receipt.json` | Чинна підписана квитанція для `lookup_flights` виклику інструмента. Перевірка повертає True. |
| `02_tampered_receipt.json` | Та сама квитанція, у якій після підписання змінено одне поле. Перевірка повертає False. |
| `03_chain_three_receipts.json` | Ланцюжок із трьох чинних квитанцій (search, hold, book) із `previous_receipt_hash` посиланням кожної на попередню. |
| `04_resigned_receipt.json` | Та сама квитанція, підроблена, а потім повторно підписана зловмисником; у неї вбудовано власний відкритий ключ зловмисника. Перевірка проходить із ключем, вбудованим у квитанцію. Із ключем видавця — ні. |

Для підписання приклади безпосередньо використовують канонічні байти JCS корисного навантаження за допомогою Ed25519.
SHA-256 і далі використовується для дайджестів вмісту та посилань у ланцюжку квитанцій, але не як
додаткове попереднє хешування перед підписанням.

## Перевірка прикладів

У `18-signed-receipts.ipynb`спочатку виконайте Setup і розділи 1–3.
У розділі 3 визначено `verify_chain`; самих лише розділів 1 і 2 недостатньо.
Потім виконайте наведений нижче блок у новій клітинці, встановивши робочий каталог ноутбука
на `18-securing-ai-agents/code_samples`. Наведені нижче шляхи до файлів прикладів відносні
до цього каталогу.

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

### Перевірка прикладу без Jupyter

У кореневому каталозі репозиторію встановіть залежності уроку та виконайте:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Ці тести виконують приклади Python із ноутбука та наведений вище блок із README.
Вони також перевіряють, що засоби перевірки відхиляють підроблені дані та ключі без закріплення.
Тести пропускають клітинку налаштування ноутбука, оскільки залежності `%pip` встановлюються окремо.
Вони не змінюють ноутбук або файли прикладів.

## Як їх згенеровано

У прикладах використано той самий шлях виконання коду, що й у ноутбуці, з одним фіксованим ключем підпису
та фіксованими мітками часу для відтворюваності байтів. Щоб згенерувати їх повторно:

```bash
python3 generate_fixtures.py
```

(Скрипт розміщено в `generate_fixtures.py` у цьому каталозі.)

`../test_signed_receipts.py` автоматично перевіряє все це: виконує код
ноутбука, перевіряє ці чотири приклади за допомогою
`verify_receipt` і `verify_chain`, а також підтверджує, що повторна генерація
прикладів дає ідентичні байти. З `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Що студенти дізнаються, переглядаючи необроблений JSON

Читання необробленого формату квитанції допомагає сформувати інтуїтивне розуміння, яке не завжди дають клітинки ноутбука.
Студенти, які побіжно переглядають JSON, часто помічають:

1. Підпис — це непрозорий рядок у форматі base64url, але всі інші поля — звичайний
   читабельний JSON. Підпис не шифрує вміст, а засвідчує його.
2. Відкритий ключ `public_key` вбудовано у квитанцію, що робить файл
   самодостатнім, але аудитор перевіряє його не за цим ключем. Порівняйте
   `02_tampered_receipt.json` з `04_resigned_receipt.json`: обидва були
   змінені після підписання, але другий повторно підписали власним ключем
   зловмисника, тож його можна перевірити за ключем, який він містить. Вбудований ключ
   підтверджує внутрішню узгодженість файла. Лише ключ, отриманий
   в інший спосіб, дає змогу дізнатися, хто його видав.
3. Якщо змінити один символ будь-якого поля поза `signature`, а потім
   порівняти цей файл ще раз із `02_tampered_receipt.json`, то
   механізм на рівні байтів стане наочним.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->