[강의 동영상 보기: 암호화 영수증으로 AI 에이전트 보안 강화](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(강의 동영상과 썸네일은 병합 후 Microsoft 콘텐츠 팀에서 추가하며, 강의 14의 / 15 패턴을 따릅니다.)_

# 암호화 영수증으로 AI 에이전트 보안 강화

## 소개

이 강의에서는 다음 내용을 다룹니다.

- 규정 준수, 디버깅, 신뢰를 위해 AI 에이전트의 감사 추적이 중요한 이유
- 암호화 영수증이 무엇이며 서명되지 않은 로그 항목과 어떻게 다른지
- 일반 Python으로 에이전트의 도구 호출에 서명된 영수증을 생성하는 방법
- 영수증을 오프라인에서 검증하고 변조를 감지하는 방법
- 영수증을 연결해 하나를 제거하거나 순서를 바꾸면 체인이 끊어지게 하는 방법
- 영수증이 입증하는 것과 명시적으로 입증하지 않는 것

## 학습 목표

이 강의를 마치면 다음을 수행할 수 있습니다.

- 에이전트 동작에 암호화 출처 증명이 필요한 이유가 되는 실패 유형을 식별합니다.
- 정규 JSON 페이로드에 대해 Ed25519 서명 영수증을 생성합니다.
- 서명자의 공개 키만 사용해 영수증을 독립적으로 검증합니다.
- 수정된 영수증을 다시 검증해 변조를 감지합니다.
- 해시 체인으로 연결된 영수증 시퀀스를 만들고 체인이 중요한 이유를 설명합니다.
- 영수증이 입증하는 범위의 경계 (귀속, 무결성, 순서) 그리고 입증하지 않는 것의 경계를 인식합니다 (동작의 정확성, 정책의 타당성).

## 문제: 에이전트의 감사 추적

Contoso Travel에 AI 에이전트를 배포했다고 가정해 보겠습니다. 에이전트는 고객 요청을 읽고, 항공편 API를 호출해 선택지를 조회한 다음, 고객을 대신해 좌석을 예약합니다. 지난 분기에 이 에이전트는 예약 5만 건을 처리했습니다.

오늘 감사 담당자가 찾아와 간단한 질문을 합니다. "에이전트가 한 일을 보여 주세요."

로그 파일을 건네자 감사 담당자는 더 어려운 질문을 합니다. "이 로그가 편집되지 않았다는 것을 어떻게 알 수 있죠?"

이것이 감사 추적의 문제입니다. 오늘날 대부분의 에이전트 배포는 다음에 의존합니다.

- **애플리케이션 로그**: 에이전트 자체가 작성하며, 파일 시스템에 접근할 수 있는 누구나 편집할 수 있습니다.
- **클라우드 로깅 서비스**: 플랫폼 수준에서는 변조를 감지할 수 있지만, 감사 담당자가 플랫폼 운영자를 신뢰하는 경우에만 가능합니다.
- **데이터베이스 트랜잭션 로그**: 데이터베이스 변경에는 적합하지만 임의의 도구 호출에는 적합하지 않습니다.

이들 중 어느 것도 누군가를 신뢰하도록 요구하지 않고 감사 담당자의 질문에 답할 수 없습니다. (귀하, 클라우드 제공업체, 데이터베이스 공급업체)내부 용도라면 이러한 신뢰는 대개 허용할 수 있습니다. 규제 대상 워크로드에서는 (금융, 의료, EU AI Act 적용 대상인 모든 분야)그렇지 않습니다.

암호화 영수증은 서명된 진술을 독립적으로 검증할 수 있게 해 이 문제를 줄여 줍니다. 감사 담당자는 여전히 서명 키와 진술을 생성한 구성 요소를 신뢰할 이유를 별도로 확보해야 합니다.
진술을 생성한 구성 요소도 마찬가지입니다. 내장된 키는 자체 일관성만 입증하며,
발급자 신원이나 정책 집행 위치를 입증하지는 않습니다.
발급자 신원이나 정책 집행 위치를 입증하지는 않습니다.

## 암호화 영수증이란?

영수증은 에이전트가 수행한 작업을 기록하고 디지털 서명으로 서명한 JSON 객체입니다.

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

최소한의 영수증은 다음과 같습니다.

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

다음 세 가지 속성이 핵심 역할을 합니다.

1. <strong>서명</strong>. 영수증은 에이전트 게이트웨이의 Ed25519 개인 키로 서명됩니다. 해당 공개 키를 가진 사람은 누구나 오프라인에서 서명을 검증할 수 있습니다. 검증 당사자는 그 키를 고정하거나 영수증 외부의 신뢰할 수 있는 레지스트리에서 조회해야 합니다. 서명된 필드를 하나라도 변조하면 서명이 무효화됩니다.

2. **정규 인코딩**. 서명하기 전에 영수증은 JSON Canonicalization Scheme을 사용해 직렬화됩니다. (JCS, RFC 8785)이를 통해 동일한 논리적 영수증을 생성하는 두 구현이 바이트 단위로 동일한 출력을 만들 수 있습니다. 정규화가 없다면 JSON 직렬화 도구마다 같은 콘텐츠에 대해 서로 다른 서명을 생성합니다.

3. **해시 체인**. 이 `previous_receipt_hash` 필드는 각 영수증을 바로 앞의 영수증과 연결합니다. 영수증을 제거하거나 순서를 바꾸면 제시된 시퀀스가 깨집니다. 잘림이나 서명자가 통제하는 재작성까지 감지하려면 현재 체인 헤드를 고정하거나, 독립적으로 증명된 체크포인트 또는 인증된 폐쇄 집합 커밋먼트가 필요합니다.

이러한 속성을 함께 사용하면 세 가지를 보장할 수 있습니다.

- **키에 대한 귀속**: 이 키가 이 콘텐츠에 서명했습니다. 조직 또는 개인의 신원을 확인하려면 신뢰할 수 있는 키 연결 정보가 필요합니다.
- <strong>무결성</strong>: 서명 이후 콘텐츠가 변경되지 않았습니다.
- **검증된 시퀀스 내 순서**: 이 영수증은 해당 선행 영수증과 연결됩니다.

## Python으로 영수증 생성하기

영수증을 생성하는 데 특별한 라이브러리는 필요하지 않습니다. 암호화 기본 요소는 널리 제공되며 로직은 Python 수십 줄이면 구현할 수 있습니다.

실습에서는 `code_samples/18-signed-receipts.ipynb` 전체 과정을 살펴봅니다. 소스 관리되는 `code_samples/18-signed-receipts.execution-receipt.json` 기록에는 강의에 저장된 출력을 변경하지 않고 가장 최근의 깨끗한 실행에서 확인된 정확한 노트북 해시, Python 환경, 셀 수, 검사 결과가 담깁니다. 요약하면 다음과 같습니다.

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

이것이 서명 파이프라인의 전부입니다. 노트북의 실습에서는 각 단계를 살펴봅니다.

## 영수증 검증 및 변조 감지

검증은 역연산입니다.

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

이 함수는 영수증과 발급자의 공개 키를 입력받아 다음을 반환합니다. `True` 서명이 유효한 경우 `False` 그렇지 않으면 입력 형식이 잘못된 경우를 포함해 실패를 반환합니다. 네트워크 호출도 검증 서비스도 필요하지 않습니다. 발급자의 키를 보유하고 나면 검증은 완전히 로컬에서 오프라인으로 수행됩니다. 다만 영수증 자체가 아닌 다른 출처에서 얻은 키는 여전히 필요합니다.

변조 감지가 실제로 어떻게 작동하는지 확인하기 위해 노트북에서는 다음을 살펴봅니다.

1. 유효한 영수증을 생성하고 검증되는지 확인합니다.
2. 의 바이트 하나를 수정합니다. `tool_args_hash` 필드를 수정합니다.
3. 검증을 다시 실행해 실패하는지 확인합니다.
4. 다시 변조하되, 이번에는 공격자가 생성한 키로 재서명하고 그 키를 영수증에 넣습니다.

곱씹어 볼 만한 단계는 4입니다. 해당 영수증은 내부적으로 일관됩니다. 서명은 콘텐츠와 포함된 키에 대해 유효하므로 영수증 안의 키를 사용하면 검증됩니다. 실제 발급자 키로 확인할 때만 실패합니다. 2단계와 3단계는 재서명하지 않은 공격자를 잡고, 4단계는 재서명한 공격자를 잡습니다.

이것은 영수증이 변조를 감지할 수 있음을 보여 주는 실질적인 예입니다. 공격자가 제공하지 않은 키로 검증하는 한, 서명된 필드를 변경하면 서명이 깨집니다. 단, `signature` 객체 자체는 서명된 바이트에 포함되지 않으므로, 검증에 사용하는 키는 영수증이 아닌 다른 출처에서 가져와야 합니다.

## 다단계 에이전트의 영수증 연결하기

서명된 영수증 하나는 하나의 동작을 보호합니다. 영수증 체인은 일련의 동작을 보호합니다.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

각 영수증에는 앞선 영수증의 해시가 기록됩니다. 공격자가 영수증 2를 들키지 않고 제거하려면 다음 중 하나를 해야 합니다.

- 영수증 3의 `previous_receipt_hash` 필드를 수정합니다. (그러면 영수증 3의 서명이 깨집니다.)또는
- 수정된 영수증 3에 새 서명을 위조합니다. (이 경우 에이전트의 개인 키가 필요합니다.).

개인 키가 하드웨어 키 보관소에 있고 검증자가 발급자의 공개 키를 독립적으로 확보해 모든 영수증을 확인한다면 (게시된 JWK Set 또는 고정된 구성 값)두 공격 모두 탐지되지 않은 채 성공할 수 없습니다. 각 영수증에 키를 넣는 것만으로는 충분하지 않습니다. 공격자는 자신의 키로 다시 서명하고 그 키를 대신 넣을 수 있으며, 이는 픽스처입니다. `04_resigned_receipt.json`.

노트북에서는 다음을 살펴봅니다.

1. 영수증 세 개로 체인을 만듭니다.
2. 각 영수증의 `previous_receipt_hash` 값이 이전 영수증의 실제 해시와 일치하는지 검증합니다.
3. 중간의 영수증 하나를 변조해 바로 그 지점에서 체인이 끊어지는 것을 확인합니다.

이렇게 하면 외부 감사 담당자가 다음을 바탕으로 감사 추적을 검증할 수 있습니다.
자신이 고정한 발급자 키와 체인 체크포인트를 사용하므로, 변경 가능한 로그 저장소를 신뢰할 필요가 없습니다.

## 영수증이 입증하는 것 (그리고 입증하지 않는 것)

이 부분은 이 강의에서 가장 중요한 섹션입니다. 영수증은 강력하지만 그 효력에는 한계가 있습니다.

**영수증이 입증하는 세 가지 사항:**

1. <strong>귀속</strong>: 특정 키가 특정 페이로드에 서명했습니다.
2. <strong>무결성</strong>: 서명 이후 페이로드가 변경되지 않았습니다.
3. **제시되고 검증된 시퀀스 내 순서**: 이 영수증은 해당 선행 영수증과 연결됩니다.

**영수증이 입증하지 않는 사항:**

1. <strong>정확성</strong>: 에이전트의 동작이 올바른 동작이었다는 점은 입증하지 않습니다. 잘못된 답변에도 올바른 답변과 똑같이 깔끔하게 서명할 수 있습니다.
2. **정책 준수**: 에 참조된 정책이 `policy_id` 실제로 평가되었는지, 또는 확인했더라면 이 동작을 허용했을지는 입증하지 않습니다. 영수증은 집행된 내용이 아니라 주장된 내용을 기록합니다.
3. **키를 넘어선 신원**: 영수증이 말해 주는 것은 "이 키가 이 콘텐츠에 서명했다"는 것입니다. "이 사람이 이를 승인했다"고 말해 주지는 않습니다. 키를 개인이나 조직에 연결하려면 별도의 신원 인프라가 필요합니다. (디렉터리, 공개 키 레지스트리 등).
4. **입력의 진실성**: 에이전트가 조작된 프롬프트를 받아 이를 바탕으로 동작하면 영수증은 그 동작을 충실히 기록합니다. 영수증은 입력 검증 이후에 생성되며, 입력 검증을 대신하지 않습니다.
5. **실행 또는 현실 세계의 결과**: 호출 후 영수증은 발급자가 발생했다고 주장하는 내용을 기록합니다. 요청이 실제로 접수되었음을 입증하거나 외부 효과를 대조하려면 실제 실행자 또는 제공업체 경계에서 얻은 증거가 필요합니다.
6. <strong>완전성</strong>: 영수증이 없다는 것은 차단, 누락, 손실 또는 계측되지 않음을 의미할 수 있습니다. 인증된 폐쇄 집합 안에서만 부재가 증거가 됩니다.
7. **신뢰할 수 있는 시간**: 서명된 타임스탬프는 서명자가 해당 값을 포함했다는 사실만 입증할 뿐, 값이 정확했음을 입증하지는 않습니다. 신뢰할 수 있는 시간에는 별도의 시간 기관이나 증명된 체크포인트가 필요합니다.

**영수증에 포함된 키는 검증에 사용하는 키가 아닙니다.** 이는 3번 항목에서 이어지는 내용이며, 이해를 바꾸는 데 그치지 않고 코드까지 바꿔야 하는 지점입니다. 위 예시의 `public_key` 는 예제를 자체 완결적으로 만들기 위해 포함되어 있습니다. 검증자는 이를 절대 신뢰해서는 안 됩니다. 누구나 영수증을 가져와 수정하고 자신이 생성한 키로 서명한 다음 그 키를 포함할 수 있으며, 그러면 결과는 자체적으로 완벽하게 검증됩니다. 이는 `04_resigned_receipt.json` 의 픽스처이며, `sample_receipts/`그렇기 때문에 `verify_receipt` 위 예제에서는 영수증에서 키를 읽는 대신 인수로 키를 전달합니다. 발급자의 키는 아래 프로덕션 체크리스트의 JWK Set이나 미리 고정한 다른 앵커에서 독립적으로 가져와 이를 사용해 검증하세요. 같은 봉투에 들어 있는 키로 서명을 확인하면 봉투가 자체적으로 일관된다는 점만 입증됩니다.

이 경계가 중요한 이유는 두 가지입니다.

- 영수증이 어떤 용도에 유용한지 알려 줍니다. 조직 간에도 에이전트 동작을 감사 가능하고 변조 감지 가능하게 만들 수 있습니다.
- 여전히 필요한 추가 계층이 무엇인지 알려 줍니다. 입력 검증 (강의 6)정책 집행 (아래에서 간략히 다룹니다)그리고 신원 인프라 (이 강의의 범위 밖입니다).

흔히 "영수증이 있다"는 것이 "거버넌스를 갖추었다"는 뜻이라고 착각합니다. 그렇지 않습니다. 영수증은 기반입니다. 거버넌스는 그 위에 구축하는 시스템입니다.

## 승인자의 서명을 정확한 동작에 결부하기

위의 3번 항목은 별도 섹션에서 다룰 가치가 있습니다. 동작 영수증은 "이 키가 이 콘텐츠에 서명했다"고 말할 뿐, "사람이 승인했다"고 말하지는 않습니다. 고위험 동작의 경우 (환불, 삭제, 전신 송금)별도의 승인자 서명으로 정확한 동작에 결부할 수 있습니다. 해당 키를 사람에게 연결하고 사람이 실제로 참여했는지 확인하는 일은 별도의 책임으로 남습니다.

후속 노트북에서는 `code_samples/human-authorization-receipts.ipynb` 두 번째 종류의 영수증인 `human.approval.v1`을 추가합니다. 강의의 영수증과 동일한 봉투 형태를 따릅니다. (정규화된 JCS 바이트에 대해 Ed25519로 서명된 형식 지정 페이로드이며, `signature` 객체는 서명된 바이트에 포함되지 않습니다.)승인자 키는 다음에 서명합니다. **정규 형식의 전체 동작과 그 다이제스트**; 에이전트 키는 다음을 포함하는 주장을 서명합니다. **동일한 동작 다이제스트** 그리고 `parent_approval_ref`를 포함합니다. 여기서 `receipt_hash` 은 `previous_receipt_hash` 과 같은 규칙을 따릅니다. 앞서 만든 체인에서도 마찬가지입니다. 하나의 `verify_chain` 는 두 아티팩트를 모두 처리하면서 **서로 분리된 고정 키 레지스트리** (승인자 키와 에이전트 키)를 사용하므로 코드 경로는 공유되지만 권한 주체는 결코 섞이지 않습니다.

이렇게 얻는 속성을 정확히 표현하면 다음과 같습니다. *고정된 승인자 키가 정확히 이
동작에 서명했고, 이후 에이전트 키가 동일한 동작 다이제스트를 포함한 진술에 서명했습니다..*
이는 유용한 증거지만, 그 자체로 동작이 실행되었다는 증명은 아닙니다. 실행을
통제하려면 정확한 승인을 실제 실행자 경계에서 예약하고 한 번만 소비해야 하며,
결과를 알 수 없는 제공업체 응답은 맹목적으로 재시도하지 말고 알 수 없는 상태로
남겨야 합니다. 노트북의 거부 픽스처는 영수증 체인 계층을 테스트합니다.

- 변조, 혼동된 대리인, 양측의 위조 키, 잘못된 형식의 입력
- **오래된 권한**: 서명은 여전히 검증되지만 정책 버전이 바뀌었거나, 승인자 키가 고정된 레지스트리에서 교체되었거나, 제공된 검증 시각 전에 승인이 만료되었기 때문에 거부됩니다.
- **다이제스트 대체**: 유효하게 서명된 동작 영수증이 다음을 가리킵니다. <em>실제</em> 승인 영수증이 결부하는 것은 <em>다른</em> 정규 형식의 동작입니다.

각 실패는 서로 다른 이유로 거부되므로, 감사 담당자는 거부 내용을 읽고 권한이 만료된 것인지 주장된 동작이 변경된 것인지 알 수 있습니다. 검증은 읽기 전용이며 반복해도 같은 결과가 나옵니다. 승인을 소비하거나 제공업체를 호출하지 않습니다. 별도의 실행자는 지속성 있고 원자적인 재생 방지와 성공, 실패, 불확정 결과를 명시적으로 처리해야 합니다. 사람 승인 영수증은 이 강의에서 정의한 교육용 조합이며, 다음에서 정의한 영수증 유형은 아닙니다. `draft-farley-acta-signed-receipts`.

## 프로덕션 참고 자료

이 강의의 Python 코드는 모든 줄을 읽고 정확히 어떤 일이 일어나는지 이해할 수 있도록 의도적으로 최소한으로 작성했습니다. 프로덕션 환경에서는 두 가지 선택지가 있습니다.

1. **암호화 기본 요소를 직접 사용하기.** 앞에서 본 50줄은 많은 사용 사례에 충분합니다. PyNaCl (Ed25519) 와 `jcs` 패키지 (정규 JSON) 은 잘 관리되고 감사를 거친 라이브러리입니다.

2. **프로덕션용 영수증 라이브러리 사용하기.** 여러 오픈 소스 프로젝트가 추가 기능을 갖춘 동일한 패턴을 구현합니다 (키 순환, 일괄 검증, JWK Set 배포, 정책 엔진 통합):
   - 서명 파이프라인은 독립 IETF 인터넷 초안의 JCS 및 서명 범위 규약을 사용합니다 ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), 개정판 02). 이 강의의 단순한 교육용 영수증은 초안의 `{payload, signature}` 엔벌로프와 다르며, 적합성 구현으로 제시되지 않습니다. 초안은 해당 와이어 형식을 대상으로 하는 구현을 위한 공통 적합성 테스트 모음인 ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) 을 공개합니다.
   - Microsoft Agent Governance Toolkit은 영수증을 Cedar 기반 정책 결정과 결합합니다. 엔드투엔드 예제는 해당 저장소의 Tutorial 33을 참조하세요.
   - 다음 `protect-mcp` (npm) 및 `@veritasacta/verify` (npm) 패키지는 영수증 서명과 오프라인 검증의 Node 기반 구현을 제공합니다. 변조 증거가 있는 감사 추적을 추가해 모든 MCP 서버를 래핑하는 용도로 사용할 수 있으며, 일시 중지된 작업이 작업 다이제스트에 연결된 승인 영수증을 내보내는 공동 서명 대기 흐름도 포함합니다 (데스크톱 흐름에서는 WebAuthn으로 뒷받침됩니다). 이는 앞의 사람 승인 노트북과 동일한 승인 영수증 패턴입니다.
   - 다음 **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) 는 LangChain 및 CrewAI 통합을 포함해 동일한 Ed25519 + JCS 서명 패턴을 Python으로 제공합니다. 공개된 교차 검증 테스트 벡터와 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** 은 이를 보완하는 정확한 작업 강제 적용 계층을 제공합니다. 오프라인 검증 가능한 승인 영수증, 고정된 WebAuthn 또는 정족수 권한, 실행기 경계에서의 일회성 소비, 명시적인 결과 불확정 경로가 포함됩니다. 이 프레임워크 어댑터에서 영수증은 외부 효과가 실제로 발생했다는 증명이 아니라 필요한 증거로 취급됩니다.

직접 구현할지 라이브러리를 사용할지 결정하는 것은 직접 JWT 라이브러리를 작성할지 검증된 라이브러리를 사용할지 결정하는 것과 비슷합니다. 둘 다 합리적인 선택입니다. 라이브러리는 시간을 절약하고 감사 범위를 줄여 주며, 처음부터 직접 구현하면 각 기본 요소를 이해하게 됩니다. 이 강의에서는 어느 쪽을 선택하든 기반이 될 수 있도록 처음부터 구현하는 방법을 가르칩니다.

## 지식 확인

실습으로 넘어가기 전에 이해한 내용을 확인하세요.

**1. 영수증은 에이전트의 Ed25519 개인 키로 서명됩니다. 감사자는 공개 키만 가지고 있습니다. 감사자는 오프라인에서 영수증을 검증할 수 있을까요?**

<details>
<summary>답변</summary>

네. 암호화 검증에는 공개 키와 서명된 바이트만 필요합니다.
감사자는 영수증과 별도로 허용된 공개 키를 확보하고 고정해야 합니다.
그 신뢰 구성을 설정한 뒤에는 네트워크 호출이 필요하지 않습니다.
</details>

**2. 공격자가 영수증의 `policy_id` 필드를 수정해 더 관대한 정책의 적용을 받은 것처럼 주장합니다. 서명은 원래 페이로드에 대해 생성되었습니다. 검증 중에는 어떤 일이 일어날까요?**

<details>
<summary>답변</summary>

검증에 실패합니다. 서명은 원래 페이로드의 정규 바이트에 대해 계산되었습니다. 페이로드 필드를 하나라도 수정하면 해당 바이트가 바뀌어 서명이 유효하지 않게 됩니다. 공격자는 새 유효 서명을 만들려면 개인 키가 필요하지만, 개인 키를 가지고 있지 않습니다.
</details>

**3. 영수증에 `tool_args_hash` 및 `result_hash` 필드를 포함하고 원본 인수와 결과를 포함하지 않는 이유는 무엇일까요?**

<details>
<summary>답변</summary>

두 가지 이유가 있습니다. 첫째, 원본 콘텐츠 유출이 문제가 되는 환경에서 영수증을 보관하거나 전송해야 할 수 있습니다 (PII, 비즈니스 데이터) 가 그런 예입니다. 해시를 사용하면 영수증을 작게 유지하면서 콘텐츠를 비공개로 보존할 수 있습니다. 감사자는 해시가 별도로 저장된 실제 콘텐츠 사본과 일치하는지 확인합니다. 둘째, 해시는 크기가 고정되어 있습니다. 해시를 사용한 영수증은 입력과 출력이 아무리 커도 크기가 제한됩니다.
</details>

**4. 영수증의 `previous_receipt_hash` 필드는 각 영수증을 앞선 영수증에 연결합니다. 공격자가 체인 중간의 영수증 하나를 몰래 삭제하면 무엇이 유효하지 않게 될까요?**

<details>
<summary>답변</summary>

삭제된 영수증 뒤에 오는 모든 영수증입니다. 해당 영수증의 `previous_receipt_hash` 필드가 실제 체인과 더 이상 일치하지 않습니다 (참조 대상 영수증이 더 이상 존재하지 않거나 체인이 이제 다른 선행 영수증을 가리키기 때문입니다). 삭제를 숨기려면 공격자는 그 뒤의 모든 영수증에 다시 서명해야 하며, 이를 위해서는 발급자의 개인 키가 필요합니다. 다른 키로 다시 서명한 경우 발급자의 키로 확인할 때 검증에 실패합니다.
</details>

**5. 영수증이 문제없이 검증되었습니다. 이것이 에이전트의 작업이 정확했고 타당했으며 정책을 준수했음을 증명할까요?**

<details>
<summary>답변</summary>

아니요. 고정된 키와 체인 컨텍스트를 전제로, 유효한 영수증은 서명의 귀속, 콘텐츠의 무결성, 그리고 제시된 선행 영수증에 대한 연결을 증명합니다.
이는 해당
작업이 정확했거나 실행되었는지, 정책이 평가되었는지, 타임스탬프를 신뢰할 수 있는지
또는 기록 집합이 완전한지는 증명하지 않습니다. 이것이 이 강의에서 가장 중요한 경계입니다.
</details>

## 실습 과제

열고 `code_samples/18-signed-receipts.ipynb` 네 섹션을 모두 완료하세요.

1. **섹션 1**: 첫 영수증에 서명하고 검증합니다.
2. **섹션 2**: 영수증을 변조하고 검증에 실패하는지 확인합니다.
3. **섹션 3**: 영수증 세 개로 체인을 만들고 체인 무결성을 검증합니다.
4. **섹션 4**: Microsoft Agent Framework로 만든 에이전트에 이 패턴을 적용합니다. 도구 호출을 영수증 서명으로 래핑한 다음 영수증을 독립적으로 검증합니다.

**심화 과제 1:** 원하는 필드를 추가해 영수증 스키마를 확장하고 (예를 들어 추적용 요청 ID)정규 서명 로직에서 해당 필드를 포함하도록 업데이트한 다음, 영수증이 검증 과정에서 정상적으로 왕복하는지 확인합니다. 그런 다음 서명 후 필드를 수정하고 검증이 실패하는지 확인합니다. 이를 통해 정규 인코딩의 모든 바이트가 서명에 어떻게 반영되는지 이해할 수 있습니다.

**심화 과제 2:** 영수증 두 개를 SHA-256으로 해시하고 (정해진 순서대로 두 영수증의 정규 바이트를 연결한 뒤) 그 결과 다이제스트를 세 번째 영수증의 새 필드로 넣고 서명합니다. 세 영수증 모두 검증 과정에서 정상적으로 왕복하는지 확인합니다. 이제 한 단계 포함 증명을 만든 것입니다. 세 번째 영수증을 가진 사람은 콘텐츠를 공개하지 않고도 서명 당시 첫 두 영수증이 존재했음을 증명할 수 있습니다. 이것이 선택적 공개 영수증에서 대규모로 사용하는 패턴입니다 (Merkle 커밋먼트, RFC 6962).

## 결론

암호화 영수증은 AI 에이전트에 다음과 같은 감사 추적을 제공합니다.

- **고정된 신뢰를 기반으로 독립 검증 가능**: 허용된 공개 키와 서명된 바이트를 가진 당사자는 서비스에 의존하지 않고 검증할 수 있습니다.
- **변조 증거 제공**: 수정이 발생하면 서명이 무효가 됩니다.
- **이식 가능**: 영수증은 작은 JSON 파일이므로 어디서나 보관하고 전송하고 검증할 수 있습니다.
- **표준에 부합**: Ed25519 기반 (RFC 8032), JCS (RFC 8785), SHA-256 등 널리 배포된 기본 요소를 사용합니다.

영수증은 입력 검증, 정책 강제 적용, 실행기 승인,
결과 증거, 완전성 제어 또는 ID 인프라를 대체하지 않습니다. 영수증은 이러한 계층을
위한 기반입니다. 규제 대상 또는 여러 조직이 참여하는 워크플로에서는 감사자 자신의
신뢰 구성에 따라 발급자의 특정 주장을 독립적으로 확인할 수 있게 해 줍니다.

가장 중요한 점은 영수증이 특정 키가 특정
콘텐츠에 서명했음을 증명한다는 것입니다. 타임스탬프를 별도로 시간 인증하지 않았다면, 영수증에 포함된 타임스탬프는 서명자의 주장일 뿐입니다. 영수증은 콘텐츠가 사실인지, 작업이 실행되었는지,
또는
기록 집합이 완전한지 증명하지 않습니다. 이러한 구분을 명확히 기억하세요.

## 프로덕션 체크리스트

이 강의에서 배포 환경의 영수증 서명 에이전트로 나아갈 준비가 되면 다음 사항을 확인하세요.

- [ ] **서명 키를 개발자 노트북에서 분리하기.** Azure Key Vault, AWS KMS 또는 하드웨어 보안 모듈을 사용하세요. 영수증에 서명하는 개인 키는 소스 제어에 저장하거나 애플리케이션 시스템에 평문으로 보관해서는 안 됩니다.
- [ ] **검증기 키 신뢰 체계 확립하기.** JWK Set 또는 레지스트리를 통해 키를 공개한 다음, 신뢰 당사자가 개별 영수증 외부에서 허용된 발급자 ID, 키 집합 및 순환 정책을 고정하도록 합니다. 인라인 키만으로는 신뢰 앵커가 되지 않습니다.
- [ ] **체인을 외부에 고정하기.** 최신 체인 헤드 해시를 투명성 로그에 주기적으로 기록합니다 (Sigstore Rekor, RFC 3161 타임스탬프 기관 또는 두 번째 내부 시스템) 을 사용하면 외부 당사자가 "이 체인이 이 시점에 존재했다"고 확인할 수 있습니다.
- [ ] **영수증을 변경 불가능하게 저장하기.** 추가 전용 블롭 저장소 (불변성 정책이 적용된 Azure Storage, AWS S3 Object Lock) 를 사용하면 내부자가 저장소 계층에서 과거 기록을 다시 쓰지 못하게 할 수 있습니다.
- [ ] **보존 기간 결정하기.** 많은 규정 준수 제도에서는 여러 해 동안의 보존을 요구합니다. 영수증 증가량을 고려해 계획하세요 (영수증 하나는 ~500바이트입니다. 하루에 10K번 호출하는 에이전트는 ~연간 1.8 GB를 생성합니다).
- [ ] **영수증이 다루지 않는 사항 문서화하기.** 영수증은 귀속, 무결성 및 순서를 증명합니다. 운영 지침서에는 다음과 같은 추가 제어 항목을 명시해야 합니다 (입력 검증, 정책 강제 적용, 속도 제한, ID 인프라) 이 거버넌스 체계에서 영수증과 함께 적용되는지 명시하세요.

### AI 에이전트 보안에 관해 더 궁금한 점이 있나요?

참여하세요 [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) 에서 다른 학습자를 만나고, 오피스 아워에 참여하고, AI 에이전트에 관한 질문에 답변을 받아 보세요.

## 이 강의 이후

이 강의에서는 단일 영수증 서명과 해시 체인 시퀀스를 다룹니다. 동일한 기본 요소를 조합하면 거버넌스 체계가 발전하면서 접하게 될 몇 가지 고급 패턴을 구현할 수 있습니다.

- **선택적 공개.** 영수증의 필드가 독립적으로 커밋되어 있다면 (RFC 6962 스타일 Merkle 트리)를 사용해 특정 감사자에게 특정 필드를 공개하고 나머지 필드를 노출하지 않은 채 변경되지 않았음을 증명할 수 있습니다. 포괄적인 감사를 원하는 경우와 (완전성을 요구하는 경우) 및 GDPR 같은 데이터 최소화 규정이 동시에 적용될 때 유용합니다 (이러한 규정은 감사자에게 필요한 최소한의 정보만 공개하도록 요구합니다).
- **영수증 폐기.** 서명 키가 침해되면 특정 시점 이후 해당 키로 서명한 모든 영수증을 신뢰할 수 없다고 표시할 방법이 필요합니다. 일반적인 패턴은 짧은 수명의 서명 키와 공개 폐기 목록을 사용하거나, 폐기 항목이 포함된 투명성 로그를 사용하는 것입니다.
- **양자 간 / 분할 서명 영수증.** 일부 구현에서는 서명된 페이로드를 실행 전 (`authorization_*`) 및 실행 후 (`result_*`) 부분으로 나누고 각각 독립적으로 서명합니다. 승인 결정과 관찰된 결과가 서로 다른 행위자에 의해 생성되거나 서로 다른 시점에 생성될 때 유용합니다. 이 패턴은 이 강의에서 다룬 영수증 형식 위에 추가로 조합할 수 있습니다.
- **페이로드 구성.** 영수증은 페이로드에 넣은 바이트라면 무엇이든 봉인합니다 `result_hash`. 실제 페이로드는 도구 호출 결과 하나보다 더 풍부한 경우가 많습니다. 의사 결정 전 추론 (모델 예측, 고려한 선택지, 증거와 그 완전성, 위험 태세, 책임 추적 체인, 게이트 결과) 등을 단일 영수증으로 봉인되는 페이로드에 넣을 수 있습니다. 이렇게 하면 영수증 형식은 최소한으로 유지하면서 도메인별로 페이로드 스키마를 발전시킬 수 있습니다.
- **구현 간 적합성.** 동일한 영수증 형식을 구현한 여러 독립 구현이 (Python, TypeScript, Rust, Go) 공통 테스트 벡터를 기준으로 서로 검증합니다. 자체 구현을 만들 경우 공개된 벡터를 기준으로 검증하면 와이어 호환성이 확인됩니다.
- **양자 내성으로의 전환.** Ed25519는 현재 널리 배포되어 있지만 양자 내성이 없습니다. `alg` 같은 레이블을 붙이는 것만으로는 전환이 아닙니다. 프로파일에서 ML-DSA 키 인코딩, 정규 서명 바이트, 검증, 신뢰 당사자 정책, 다운그레이드 저항성 및 전환 의미를 정의해야 합니다. 호환성을 주장하기 전에 공통 벡터를 기준으로 이중 서명 전환을 계획하고 테스트하세요.

## 추가 자료

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF 인터넷 초안: 머신 간 액세스 제어를 위한 서명된 결정 영수증</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry의 책임 있는 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-Curve 디지털 서명 알고리즘 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON 정규화 스킴 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: 인증서 투명성</a> (선택적 공개 영수증에 사용되는 Merkle 트리 구성)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: 오프라인 검증 가능한 결정 영수증</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">구현 간 적합성 테스트 벡터</a> 이 강의에서 사용하는 영수증 형식에 대한 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 문서</a> (Python의 Ed25519)

## 이전 강의

[로컬 AI 에이전트 만들기](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->