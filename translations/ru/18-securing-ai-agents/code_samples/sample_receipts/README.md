# Примеры квитанций

Четыре заранее созданных файла квитанций для изучения без запуска ноутбука.

| Файл | Описание |
|---|---|
| `01_valid_receipt.json` | Действительная подписанная квитанция для `lookup_flights` вызова инструмента. Проверка возвращает True. |
| `02_tampered_receipt.json` | Та же квитанция с одним изменённым после подписания полем. Проверка возвращает False. |
| `03_chain_three_receipts.json` | Цепочка из трёх действительных квитанций (поиск, удержание, бронирование) с `previous_receipt_hash` связывающим каждую с предыдущей. |
| `04_resigned_receipt.json` | Та же квитанция, изменённая и затем повторно подписанная злоумышленником с внедрённым в неё собственным открытым ключом. Проверка проходит с ключом внутри квитанции и не проходит с ключом издателя. |

Для подписания полезной нагрузки в примерах напрямую используются канонические байты JCS и Ed25519.
SHA-256 по-прежнему используется для дайджестов содержимого и ссылок в цепочке квитанций, но не как
дополнительное предварительное хеширование перед подписанием.

## Проверка примеров

В `18-signed-receipts.ipynb`, сначала выполните Setup и разделы с 1 по 3.
В разделе 3 определяется `verify_chain`; одних только разделов 1 и 2 недостаточно.
Затем выполните следующий блок в новой ячейке, установив рабочий каталог ноутбука
равным `18-securing-ai-agents/code_samples`. Пути к примерам ниже указаны относительно
этого каталога.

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

### Проверка примера без Jupyter

В корне репозитория установите зависимости урока и выполните:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Эти тесты запускают примеры Python из ноутбука и приведённый выше блок README.
Они также проверяют, что средства проверки отклоняют изменённые данные и ключи без фиксации.
Тесты пропускают ячейку `%pip` настройки ноутбука, поскольку зависимости
устанавливаются отдельно. Они не изменяют ноутбук или файлы примеров.

## Как это было сгенерировано

В примерах используется тот же путь выполнения кода, что и в ноутбуке, один фиксированный ключ подписи
и фиксированные временные метки для воспроизводимости на уровне байтов. Чтобы сгенерировать файлы заново:

```bash
python3 generate_fixtures.py
```

(Скрипт находится в `generate_fixtures.py` в этом каталоге.)

`../test_signed_receipts.py` автоматически проверяет всё это: запускает код
ноутбука, проверяет эти четыре примера с помощью
`verify_receipt` и `verify_chain`, а также подтверждает, что при повторной генерации
получаются идентичные байты. Из `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Что студенты узнают, изучая необработанный JSON

Чтение необработанного формата квитанции помогает понять то, чего ячейки ноутбука
не всегда позволяют увидеть. Просматривая JSON, студенты часто замечают:

1. Подпись — это непрозрачная строка в кодировке base64url, а все остальные поля представлены в обычном
   читаемом формате JSON. Подпись не шифрует содержимое, а подтверждает его подлинность.
2. Открытый ключ `public_key` встроен в квитанцию, что делает файл автономным, но именно с ним аудитор не сверяет данные. Сравните
   с
   `02_tampered_receipt.json` : оба файла были `04_resigned_receipt.json`изменены после подписания, но второй был повторно подписан собственным ключом злоумышленника, поэтому он проходит проверку с ключом, который содержит. Встроенный ключ
   показывает, что файл внутренне согласован. Только ключ, полученный
   из другого источника, позволяет установить, кто выдал квитанцию.
   Изменение одного символа в любом поле за пределами
   , а затем повторное сравнение этого файла с
3. делает наглядным механизм работы на уровне байтов. `signature`а затем
   повторное сравнение этого файла с `02_tampered_receipt.json`, делает
   механизм работы на уровне байтов наглядным.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->