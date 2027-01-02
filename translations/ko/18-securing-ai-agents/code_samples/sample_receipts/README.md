# 예시 영수증 픽스처

노트북을 실행하지 않고도 살펴볼 수 있도록 미리 생성한 영수증 파일 4개입니다.

| 파일 | 설명 |
|---|---|
| `01_valid_receipt.json` | 다음에 대한 유효한 서명 영수증입니다: `lookup_flights` 도구 호출. 검증 결과는 True입니다. |
| `02_tampered_receipt.json` | 서명 후 필드 하나를 수정한 동일한 영수증입니다. 검증 결과는 False입니다. |
| `03_chain_three_receipts.json` | 유효한 영수증 3개의 체인입니다 (search, hold, book) 이며 `previous_receipt_hash` 각 영수증은 이전 영수증에 연결됩니다. |
| `04_resigned_receipt.json` | 영수증을 변조한 뒤 공격자의 공개 키를 포함해 공격자가 다시 서명한 것입니다. 영수증에 포함된 키로 검증하면 통과합니다. 발급자의 키로 검증하면 실패합니다. |

픽스처는 Ed25519로 페이로드의 정규 JCS 바이트에 직접 서명합니다.
SHA-256은 콘텐츠 다이제스트와 영수증 체인 링크에 계속 사용되며, 서명 전에 추가로 해시하는 용도로는 사용되지 않습니다.
서명 전에 추가 해시를 적용하는 용도가 아닙니다.

## 샘플 검증

에서 `18-signed-receipts.ipynb`을 실행하기 전에 Setup과 1~3번 섹션을 먼저 실행하세요.
3번 섹션에서는 `verify_chain`를 정의합니다. 1번과 2번 섹션만으로는 충분하지 않습니다.
그런 다음 새 셀에서 다음 블록을 실행하세요. 이때 노트북의 작업 디렉터리를
로 설정하고 `18-securing-ai-agents/code_samples`아래 픽스처 경로는 해당 디렉터리를 기준으로 합니다.
기준입니다.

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

### Jupyter 없이 예제 확인하기

저장소 루트에서 강의 의존성을 설치하고 다음을 실행하세요:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

이 테스트는 노트북의 Python 예제와 위의 README 블록을 그대로 실행합니다.
또한 변조된 키와 고정되지 않은 키가 검증기에서 거부되는지도 확인합니다. 테스트는 노트북의
설정 셀은 건너뜁니다. 의존성은 별도로 `%pip` 설치하기 때문입니다.
노트북이나 픽스처는 변경하지 않습니다.

## 생성 방법

픽스처는 노트북과 동일한 코드 경로를 사용하며, 바이트 단위로 재현할 수 있도록 서명 키와 타임스탬프를 고정했습니다. 다시 생성하려면:
재생성하려면:

```bash
python3 generate_fixtures.py
```

(스크립트 위치: `generate_fixtures.py` 이 디렉터리.)

`../test_signed_receipts.py` 다음 항목을 모두 자동으로 확인합니다. 즉,
노트북 코드를 실행하고, 노트북의
`verify_receipt` 및 `verify_chain`로 이 네 개의 픽스처를 검증하며, 픽스처를 재생성했을 때 바이트가 동일한지 확인합니다.
에서 `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## 원시 JSON을 살펴보며 학생들이 배우는 점

원시 영수증 형식을 읽으면 노트북의 셀만으로는 항상 얻을 수 없는 직관이 생깁니다.
JSON을 훑어보는 학생들은 흔히 다음을 알아차립니다:

1. 서명은 불투명한 base64url 문자열이지만, 나머지 모든 필드는 읽을 수 있는 일반 JSON입니다.
   서명은 콘텐츠를 암호화하지 않습니다. 콘텐츠가 진짜임을 증명합니다.
2. 영수증에 `public_key` 가 포함되어 있어 파일 자체만으로 완결되지만, 감사자가 검증에 사용하는 키는 아닙니다.
   다음을 비교해 보세요:
   `02_tampered_receipt.json` 과 `04_resigned_receipt.json`두 항목 모두 서명 후 변경되었지만, 두 번째 항목은 공격자의
   키로 다시 서명되었으므로 그 영수증에 포함된 키로 검증됩니다.
   포함된 키는 파일이 내부적으로 일관됨을 알려 줍니다.
   다른 곳에서 얻은 키만이
   발급자가 누구인지 알려 줍니다.
3. 다음 필드 외부의 필드를 하나라도 수정한 뒤 `signature`다시
   와 이 파일을 비교하면 `02_tampered_receipt.json`바이트 수준의 메커니즘을
   실감할 수 있습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->