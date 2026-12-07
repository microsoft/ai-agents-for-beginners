[강의 영상 보기: 암호학적 영수증으로 AI 에이전트 보안 강화](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(강의 영상과 썸네일은 병합 후 Microsoft 콘텐츠 팀이 강의 14 / 15의 패턴에 맞춰 추가할 예정입니다.)_

# 암호학적 영수증으로 AI 에이전트 보안 강화

## 소개

이 강의에서 다루는 내용은 다음과 같습니다:

- AI 에이전트의 감사 추적이 규정 준수, 디버깅, 신뢰에 중요한 이유.
- 암호학적 영수증의 정의와 서명되지 않은 로그 항목과의 차이.
- 일반 Python으로 에이전트의 도구 호출에 대한 서명된 영수증을 생성하는 방법.
- 영수증을 오프라인으로 검증하고 변조를 탐지하는 방법.
- 영수증을 제거하거나 순서를 바꾸면 체인이 깨지도록 영수증을 연결하는 방법.
- 영수증이 증명하는 것과 명시적으로 증명하지 않는 것.

## 학습 목표

이 강의를 마치면 다음을 수행할 수 있습니다:

- 에이전트 작업에 암호학적 출처 증명이 필요한 이유가 되는 실패 유형을 식별합니다.
- 정규화된 JSON 페이로드에 대해 Ed25519로 서명된 영수증을 생성합니다.
- 서명자의 공개 키만 사용하여 영수증을 독립적으로 검증합니다.
- 수정된 영수증을 다시 검증하여 변조를 탐지합니다.
- 해시로 연결된 영수증 시퀀스를 만들고 체인이 중요한 이유를 설명합니다.
- 영수증이 증명하는 것 (서명 주체의 귀속, 무결성, 순서) 과 증명하지 않는 것 사이의 경계를 이해합니다 (작업의 정확성, 정책의 타당성).

## 문제: 에이전트의 감사 추적

Contoso Travel에 AI 에이전트를 배포했다고 가정해 보겠습니다. 이 에이전트는 고객 요청을 읽고, 항공편 API를 호출해 선택지를 조회한 다음, 고객을 대신해 좌석을 예약합니다. 지난 분기에 에이전트는 예약 50,000건을 처리했습니다.

오늘 감사자가 찾아와 간단한 질문을 합니다. "에이전트가 무엇을 했는지 보여주세요."

로그 파일을 건네자 감사자는 이를 살펴보고 더 어려운 질문을 합니다. "이 로그가 수정되지 않았다는 것을 어떻게 알 수 있나요?"

이것이 감사 추적 문제입니다. 오늘날 대부분의 에이전트 배포는 다음에 의존합니다:

- **애플리케이션 로그**: 에이전트가 직접 작성하며, 파일 시스템에 접근할 수 있는 사람이라면 누구나 수정할 수 있습니다.
- **클라우드 로깅 서비스**: 플랫폼 수준에서 변조 여부를 확인할 수 있지만, 감사자가 플랫폼 운영자를 신뢰해야 합니다.
- **데이터베이스 트랜잭션 로그**: 데이터베이스 변경에는 적합하지만 임의의 도구 호출에는 적합하지 않습니다.

이 중 어느 것도 감사자가 누군가를 신뢰하지 않고서는 감사자의 질문에 답할 수 없습니다 (여러분, 클라우드 공급자, 데이터베이스 공급업체). 내부 용도라면 이러한 신뢰가 허용되는 경우가 많습니다. 하지만 규제 대상 워크로드 (금융, 의료, EU AI Act 적용 대상 업무)에서는 그렇지 않습니다.

암호학적 영수증은 서명된 진술을 독립적으로
검증할 수 있게 하여 이 문제를 완화합니다. 감사자는 여전히 별도의 경로를 통해 서명 키와
진술을 생성한 구성 요소를 신뢰할 근거가 필요합니다. 내장된 키가 증명하는 것은 자체 일관성이지
발급자의 신원이나 정책 시행 위치가 아닙니다.

## 암호학적 영수증이란?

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

최소한의 영수증은 다음과 같습니다:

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

핵심 역할을 하는 속성은 세 가지입니다:

1. <strong>서명</strong>. 영수증은 에이전트의 게이트웨이가 Ed25519 개인 키로 서명합니다. 해당 공개 키가 있는 사람은 누구나 오프라인으로 서명을 검증할 수 있습니다. 이 서명에 의존하는 당사자는 해당 키를 고정하거나 영수증 외부의 신뢰할 수 있는 레지스트리에서 찾아야 합니다. 서명된 필드를 변조하면 서명이 무효가 됩니다.

2. **정규 인코딩**. 서명하기 전에 영수증은 JSON Canonicalization Scheme을 사용하여 직렬화됩니다 (JCS, RFC 8785). 이렇게 하면 논리적으로 동일한 영수증을 생성하는 두 구현이 바이트 단위로 동일한 출력을 생성합니다. 정규화하지 않으면 JSON 직렬화 방식에 따라 같은 내용에 대해서도 서로 다른 서명이 생성됩니다.

3. **해시 체인**. 각 영수증의 `previous_receipt_hash` 필드는 바로 앞 영수증을 가리킵니다. 영수증을 제거하거나 순서를 바꾸면 제시된 시퀀스가 깨집니다. 끝부분의 삭제나 서명자가 통제하여 다시 작성한 내역을 탐지하려면 고정된 현재 체인 헤드, 독립적으로 입증된 체크포인트 또는 인증된 폐쇄 집합 커밋먼트도 필요합니다.

이 속성들은 함께 다음 세 가지를 보장합니다:

- **키에 대한 귀속**: 이 키가 이 내용에 서명했습니다. 조직이나 개인의 신원을 확인하려면 신뢰할 수 있는 키 바인딩이 필요합니다.
- <strong>무결성</strong>: 서명 이후 내용이 변경되지 않았습니다.
- **검증된 시퀀스 내의 순서**: 이 영수증은 해당 선행 영수증에 연결됩니다.

## Python으로 영수증 생성하기

영수증을 생성하는 데 특별한 라이브러리는 필요하지 않습니다. 암호학적 기본 기능은 널리 제공되며, 로직은 수십 줄의 Python 코드로 구현할 수 있습니다.

실습은 다음에 있는 `code_samples/18-signed-receipts.ipynb` 에서 전체 흐름을 안내합니다. 소스 관리되는 `code_samples/18-signed-receipts.execution-receipt.json` 에는 강의에 저장된 출력을 변경하지 않고 최근 클린 실행의 정확한 노트북 해시, Python 환경, 셀 수 및 검사 결과가 기록됩니다. 요약하면 다음과 같습니다:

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

이것이 전체 서명 파이프라인입니다. 노트북의 실습에서 각 단계를 살펴봅니다.

## 영수증 검증 및 변조 탐지

검증은 반대 과정입니다:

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

이 함수는 영수증과 발급자의 공개 키를 받아 서명이 유효하면 `True` 을 반환하고, 입력이 잘못된 형식인 경우를 포함해 그렇지 않으면 `False` 을 반환합니다. 네트워크 호출이나 검증 서비스는 필요하지 않습니다. 발급자의 키를 확보하면 검증은 전적으로 로컬에서 오프라인으로 이루어집니다. 다만 그 키는 영수증 자체가 아닌 다른 곳에서 확보해야 합니다.

변조 탐지가 실제로 작동하는 모습을 보기 위해 노트북에서는 다음을 수행합니다:

1. 유효한 영수증을 생성하고 검증되는지 확인합니다.
2. 다음 `tool_args_hash` 필드의 1바이트를 수정합니다.
3. 검증을 다시 실행하여 실패하는 것을 확인합니다.
4. 다시 변조하되, 이번에는 공격자가 생성한 키로 다시 서명하고 그 키를 영수증에 내장합니다.

4단계를 주의 깊게 살펴볼 필요가 있습니다. 해당 영수증은 내부적으로 일관됩니다. 내용과 내장된 키에 대한 서명이 유효하므로 내부 키로 검증하면 통과합니다. 발급자의 실제 키로 검사해야만 실패합니다. 2단계와 3단계는 재서명하지 않은 공격자를 잡아내고, 4단계는 재서명한 공격자를 잡아냅니다.

이는 영수증의 변조 여부를 확인할 수 있다는 사실을 실제로 보여줍니다. 공격자가 제공하지 않은 키로 검증한다면 서명된 필드를 조금이라도 변경할 경우 서명이 무효가 됩니다. 다음 `signature` 객체 자체는 서명된 바이트에 포함되지 않으므로 검증에 사용하는 키는 영수증이 아닌 다른 곳에서 가져와야 합니다.

## 다단계 에이전트를 위한 영수증 체인 연결

서명된 영수증 하나는 하나의 작업을 보호합니다. 영수증 체인은 작업 시퀀스를 보호합니다.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

각 영수증에는 이전 영수증의 해시가 기록됩니다. 영수증 2를 들키지 않고 제거하려면 공격자는 다음 중 하나를 해야 합니다:

- 영수증 3의 `previous_receipt_hash` 필드 수정 (영수증 3의 서명이 무효가 됨), 또는
- 수정된 영수증 3에 대한 새 서명 위조 (에이전트의 개인 키가 필요함).

개인 키가 하드웨어 키 자격 증명 모음에 있고 검증자가 독립적으로 확보한 발급자의 공개 키로 모든 영수증을 검사한다면 (게시된 JWK Set 또는 고정된 구성 값), 두 공격 모두 탐지되지 않은 채 성공할 수 없습니다. 각 영수증에 키를 공개하는 것만으로는 충분하지 않습니다. 공격자가 자신의 키로 다시 서명하고 그 키를 대신 내장할 수 있기 때문이며, 이는 다음 테스트 픽스처에 해당합니다 `04_resigned_receipt.json`.

노트북에서는 다음을 수행합니다:

1. 영수증 세 개로 체인을 구성합니다.
2. 각 영수증의 `previous_receipt_hash` 가 이전 영수증의 실제 해시와 일치하는지 검증합니다.
3. 중간의 영수증 하나를 변조하고 바로 그 지점에서 체인이 깨지는 것을 확인합니다.

이렇게 하면 외부 감사자가 변경 가능한 로그 저장소를 신뢰하지 않고도
자신이 고정한 발급자 키와 체인 체크포인트로 검증할 수 있는 감사 추적을 생성할 수 있습니다.

## 영수증이 증명하는 것 (그리고 증명하지 않는 것)

이 강의에서 가장 중요한 부분입니다. 영수증은 강력하지만 그 효력에는 한계가 있습니다.

**영수증은 세 가지를 증명합니다:**

1. <strong>귀속</strong>: 특정 키가 특정 페이로드에 서명했습니다.
2. <strong>무결성</strong>: 서명 이후 페이로드가 변경되지 않았습니다.
3. **제시되고 검증된 시퀀스 내의 순서**: 이 영수증은 해당 선행 영수증에 연결됩니다.

**영수증이 증명하지 않는 것:**

1. <strong>정확성</strong>: 에이전트의 작업이 올바른 작업이었는지는 증명하지 않습니다. 정답에 서명할 때와 마찬가지로 오답에 대해서도 문제없이 영수증에 서명할 수 있습니다.
2. **정책 준수**: 다음에서 참조한 정책이 `policy_id` 실제로 평가되었는지, 또는 검사했다면 이 작업을 허용했을지는 증명하지 않습니다. 영수증은 주장된 내용을 기록할 뿐, 실제로 시행된 내용을 기록하지 않습니다.
3. **키를 넘어서는 신원**: 영수증은 "이 키가 이 내용에 서명했다"고 말할 뿐, "이 사람이 이를 승인했다"고 말하지 않습니다. 키를 개인이나 조직에 연결하려면 별도의 신원 인프라가 필요합니다 (디렉터리, 공개 키 레지스트리 등).
4. **입력의 진실성**: 에이전트가 조작된 프롬프트를 받아 그에 따라 행동하면 영수증은 그 작업을 충실히 기록합니다. 영수증은 입력 검증 이후에 생성되며 입력 검증을 대체하지 않습니다.
5. **실행 또는 현실 세계에 미친 영향**: 호출 후 영수증은 발급자가 발생했다고 주장하는 내용을 기록합니다. 실행 승인을 증명하거나 외부 효과를 대조하려면 실제 실행자 또는 공급자 경계의 증거가 필요합니다.
6. <strong>완전성</strong>: 영수증이 없다는 것은 차단, 누락, 유실 또는 계측되지 않음을 의미할 수 있습니다. 부재는 인증된 폐쇄 집합 내에서만 증거가 됩니다.
7. **신뢰할 수 있는 시간**: 서명된 타임스탬프는 서명자가 그 값을 포함했다는 것만 증명하며, 값이 정확하다는 것은 증명하지 않습니다. 신뢰할 수 있는 시간에는 별도의 시간 인증 기관이나 입증된 체크포인트가 필요합니다.

**영수증의 키는 검증에 사용하는 키가 아닙니다.** 이는 위의 세 번째 항목에서 이어지는 내용이며, 이해뿐 아니라 코드도 바꿔야 하는 핵심적인 부분입니다. 위 예제의 `public_key` 은 예제 자체에 필요한 정보를 모두 담기 위해 존재합니다. 검증자는 이를 절대 신뢰해서는 안 됩니다. 누구나 영수증을 가져와 수정하고, 자신이 생성한 키로 서명한 뒤 그 키를 내장할 수 있습니다. 그 결과는 자체 키로 완벽하게 검증됩니다. 이것은 다음 테스트 픽스처 `04_resigned_receipt.json` 가 있는 위치: `sample_receipts/`이며, 이것이 `verify_receipt` 이 위에서 영수증에서 키를 읽지 않고 인수로 받는 이유입니다. 아래 운영 환경 체크리스트의 JWK Set이나 미리 고정한 다른 신뢰 앵커에서 발급자의 키를 독립적으로 확보하여 그 키로 검증하세요. 같은 봉투에 담겨 도착한 키로 검사한 서명은 그 봉투가 자체적으로 일관된다는 것만 증명합니다.

이 경계가 중요한 이유는 두 가지입니다:

- 조직 경계를 넘어서는 경우에도 에이전트의 동작을 감사하고 변조 여부를 확인할 수 있게 한다는, 영수증의 유용성을 알려줍니다.
- 여전히 필요한 추가 계층을 알려줍니다. 입력 검증 (강의 6), 정책 시행 (아래에서 간략히 설명), 신원 인프라 (이 강의의 범위 밖).

흔한 실수는 "영수증이 있다"는 것이 "거버넌스가 갖춰져 있다"는 뜻이라고 가정하는 것입니다. 그렇지 않습니다. 영수증은 토대입니다. 거버넌스는 그 위에 구축하는 시스템입니다.

## 승인자의 서명을 정확한 작업에 바인딩하기

위의 세 번째 항목은 별도로 다룰 가치가 있습니다. 작업 영수증은 "이 키가 이 내용에 서명했다"고 말할 뿐, "사람이 이를 승인했다"고 말하지 않습니다. 고위험 작업 (환불, 삭제, 전신 송금)에서는 별도의 승인자 서명으로 정확한 작업을 바인딩할 수 있습니다. 해당 키를 사람에게 연결하고 실제 사람의 참여를 확인하는 것은 여전히 별도의 책임입니다.

후속 노트북 `code_samples/human-authorization-receipts.ipynb` 은 두 번째 영수증 종류인 `human.approval.v1`을 강의의 영수증과 같은 봉투 형태로 추가합니다 (정규 JCS 바이트에 대해 Ed25519로 서명된 타입 지정 페이로드이며, `signature` 객체는 서명된 바이트 밖에 있음). 승인자 키는 다음에 서명합니다: **정규화된 전체 작업과 그 다이제스트**; 에이전트 키는 다음을 담은 주장에 서명합니다: **동일한 작업 다이제스트** 및 `parent_approval_ref`, 즉 승인에 대한 `receipt_hash` 이며, 위에서 만든 체인의 `previous_receipt_hash` 과 같은 규칙을 따릅니다. 하나의 `verify_chain` 이 두 아티팩트를 다음을 사용하여 순회합니다: **별도로 고정된 키 레지스트리** (승인자 키와 에이전트 키). 따라서 코드 경로는 공유하지만 권한 주체는 절대 공유하지 않습니다.

이를 통해 얻는 속성을 신중하게 표현하면 다음과 같습니다: *고정된 승인자 키가 이 정확한
작업에 서명했고, 이후 에이전트 키가 같은 작업 다이제스트를 담은 진술에 서명했습니다.*
이는 유용한 증거이지만 그 자체로 작업이 실행되었다는 증거는 아닙니다.
실행을 제어하려면 정확한 승인을
실제 실행자 경계에서 예약하고 한 번만 소비해야 합니다. 공급자 결과를 알 수 없다면
무작정 재시도하지 말고 알 수 없는 상태로 유지해야 합니다. 노트북의 거부 테스트 픽스처는 영수증 체인 계층을 검사합니다:

- 변조, 혼동된 대리자, 양측의 위조된 키, 잘못된 형식의 입력
- **오래된 권한**: 서명은 여전히 검증되지만 정책 버전이 변경되었거나 승인자 키가 교체되어 고정된 레지스트리에서 제거되었거나, 제공된 검증 시각 전에 승인이 만료되어 거부되는 경우
- **다이제스트 대체**: 유효하게 서명된 작업 영수증이 <em>실제</em> 승인을 가리키지만, 그 승인이 바인딩하는 정규 작업은 <em>다른</em> 작업인 경우.

각 실패는 서로 다른 이유로 거부되므로 거부 내역을 읽는 감사자는 권한이 오래된 것인지 주장된 작업이 변경된 것인지 구분할 수 있습니다. 검증은 읽기 전용이며 반복할 수 있습니다. 승인을 소비하거나 공급자를 호출하지 않습니다. 별도의 실행자에는 영속적이고 원자적인 재실행 방지와 명시적인 성공, 실패 및 미확정 결과가 필요합니다. 사람의 승인 영수증은 이 강의에서 정의한 교육용 구성물이며, 다음에서 정의한 영수증 유형이 아닙니다 `draft-farley-acta-signed-receipts`.

## 운영 환경 참고 자료

이 강의의 Python 코드는 모든 줄을 읽고 정확히 어떤 일이 일어나는지 이해할 수 있도록 의도적으로 최소한으로 작성했습니다. 프로덕션 환경에서는 두 가지 선택지가 있습니다.

1. **암호화 기본 요소를 직접 활용합니다.** 위에서 본 50줄이면 많은 사용 사례에 충분합니다. PyNaCl (Ed25519) 및 `jcs` 패키지(정규화된 JSON)는 잘 관리되고 감사된 라이브러리입니다.

2. **프로덕션용 영수증 라이브러리를 사용합니다.** 몇몇 오픈 소스 프로젝트는 추가 기능(키 교체, 일괄 검증, JWK Set 배포, 정책 엔진 통합)을 갖춰 동일한 패턴을 구현합니다.
   - 서명 파이프라인은 독립적인 IETF Internet-Draft의 JCS 및 서명 범위 규칙([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), 개정판 02)을 사용합니다. 이 강의의 단순한 교육용 영수증은 초안의 `{payload, signature}` envelope와 다르며, 초안을 준수하는 구현이라고 제시하지 않습니다. 초안은 해당 와이어 형식을 대상으로 하는 구현을 위한 공유 적합성 테스트 모음([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors))을 공개합니다.
   - Microsoft Agent Governance Toolkit은 Cedar 기반 정책 결정과 영수증을 결합합니다. 엔드투엔드 예제는 해당 저장소의 튜토리얼 33을 참조하세요.
   - `protect-mcp` (npm) 및 `@veritasacta/verify` (npm) 패키지는 Node 기반의 영수증 서명 및 오프라인 검증 구현을 제공합니다. 변조를 감지할 수 있는 감사 추적을 위해 모든 MCP 서버를 감싸는 용도이며, 일시 중지된 작업이 작업 다이제스트에 결합된 승인 영수증을 생성하는 공동 서명 대기 흐름도 포함합니다(데스크톱 흐름에서는 WebAuthn으로 뒷받침됨). 이는 위의 사람 승인 노트북과 동일한 승인 영수증 패턴입니다.
   - **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK(`pip install nobulex`)는 LangChain 및 CrewAI 통합과 함께 동일한 Ed25519 + JCS 서명 패턴을 Python으로 제공합니다. 공개된 교차 검증 테스트 벡터와 [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210)을 통해 기여된 규정 준수 매핑도 포함합니다.
   - <strong>[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)</strong>은 상호 보완적인 정확한 작업 시행 계층을 제공합니다. 오프라인 검증이 가능한 승인 영수증, 고정된 WebAuthn 또는 쿼럼 권한, 실행기 경계에서의 일회성 소비, 명시적인 불확정 결과 처리 경로를 포함합니다. 해당 프레임워크 어댑터는 영수증을 외부 효과가 발생했다는 증명이 아니라 필요한 증거로 취급합니다.

직접 구현할지 라이브러리를 사용할지 결정하는 것은 직접 JWT 라이브러리를 작성할지 검증된 라이브러리를 사용할지 결정하는 것과 비슷합니다. 둘 다 합리적인 선택입니다. 라이브러리는 시간을 절약하고 감사 범위를 줄여 주며, 처음부터 구현하면 모든 기본 요소를 이해할 수밖에 없습니다. 이 강의에서는 두 선택지 중 어느 것을 택하든 기초가 되도록 처음부터 구현하는 방법을 알려줍니다.

## 이해도 확인

실습으로 넘어가기 전에 이해도를 확인하세요.

**1. 에이전트의 비공개 Ed25519 키로 영수증에 서명했습니다. 감사자는 공개 키만 가지고 있습니다. 감사자는 오프라인에서 영수증을 검증할 수 있나요?**

<details>
<summary>정답</summary>

예. 암호화 검증에는 공개 키와 서명된 바이트만 있으면 됩니다. 감사자는 영수증과는 별도로 승인된 공개 키를 확보하고 고정해야 합니다.

신뢰 구성을 설정하고 나면 네트워크 호출은 필요하지 않습니다.
</details>

**2. 공격자가 영수증의 `policy_id` 필드를 수정해 더 관대한 정책의 적용을 받았다고 주장합니다. 서명은 원래 페이로드에 대해 생성되었습니다. 검증 중에는 어떤 일이 발생하나요?**

<details>
<summary>정답</summary>

검증이 실패합니다. 서명은 원래 페이로드의 정규화된 바이트에 대해 계산되었습니다. 페이로드 필드를 수정하면 해당 바이트가 변경되어 서명이 무효가 됩니다. 공격자가 유효한 새 서명을 만들려면 비공개 키가 필요하지만, 공격자는 그 키를 가지고 있지 않습니다.
</details>

**3. 영수증에는 원시 인수와 결과 대신 `tool_args_hash` 및 `result_hash`가 포함되는 이유는 무엇인가요?**

<details>
<summary>정답</summary>

두 가지 이유가 있습니다. 첫째, 원시 콘텐츠(개인 식별 정보, 비즈니스 데이터)가 유출되면 문제가 되는 환경에서 영수증을 보관하거나 전송해야 할 수 있습니다. 해시를 사용하면 영수증의 크기를 작게 유지하면서 콘텐츠를 비공개로 보호할 수 있습니다. 감사자는 해시가 별도로 저장된 실제 콘텐츠의 사본과 일치하는지 확인합니다. 둘째, 해시의 크기는 고정되어 있으므로 해시가 포함된 영수증은 입력과 출력의 크기와 관계없이 크기가 제한됩니다.
</details>

**4. `previous_receipt_hash` 필드는 각 영수증을 이전 영수증에 연결합니다. 공격자가 체인의 중간에서 영수증 하나를 조용히 삭제하면 무엇이 무효가 되나요?**

<details>
<summary>정답</summary>

삭제된 영수증 뒤에 있던 모든 영수증입니다. 해당 영수증의 `previous_receipt_hash` 필드가 실제 체인과 더 이상 일치하지 않습니다(참조하던 영수증이 더 이상 존재하지 않거나, 체인이 이제 다른 이전 영수증을 가리키기 때문입니다). 삭제를 감추려면 공격자는 이후의 모든 영수증에 다시 서명해야 하는데, 그러려면 발급자의 비공개 키가 필요합니다. 다른 키로 다시 서명하면 발급자의 키로 확인할 때 실패합니다.
</details>

**5. 영수증 검증이 정상적으로 완료되었습니다. 이것으로 에이전트의 작업이 올바르고 타당하며 정책을 준수했음을 증명할 수 있나요?**

<details>
<summary>정답</summary>

아니요. 고정된 키와 체인 컨텍스트를 전제로 할 때 유효한 영수증은 서명을 한 주체,
콘텐츠 무결성, 그리고 제시된 이전 영수증과의 연결을 증명합니다. 하지만 작업이 올바르게 수행되었거나 실행되었는지,
정책이 평가되었는지, 타임스탬프를 신뢰할 수 있는지, 또는 기록 세트가 완전한지는 증명하지 않습니다.
이것이 이 강의에서 가장 중요한 한계입니다.
</details>

## 실습

`code_samples/18-signed-receipts.ipynb`을 열고 네 섹션을 모두 완료하세요.

1. **섹션 1**: 첫 영수증에 서명하고 검증합니다.
2. **섹션 2**: 영수증을 변조하고 검증이 실패하는 것을 확인합니다.
3. **섹션 3**: 영수증 세 개로 체인을 만들고 체인 무결성을 검증합니다.
4. **섹션 4**: Microsoft Agent Framework로 만든 에이전트에 이 패턴을 적용합니다. 도구 호출을 영수증 서명으로 감싼 다음 영수증을 독립적으로 검증합니다.

**심화 과제 1:** 직접 선택한 필드(예: 추적을 위한 요청 ID)를 영수증 스키마에 추가하고, 이를 포함하도록 정규 서명 로직을 업데이트한 다음 영수증이 검증을 거쳐도 왕복 처리되는지 확인합니다. 그런 다음 서명 후 필드를 수정하고 검증이 실패하는지 확인합니다. 이 과제를 통해 정규 인코딩의 모든 바이트가 서명에 어떻게 기여하는지 이해하게 됩니다.

**심화 과제 2:** 영수증 두 개를 함께 SHA-256 해시합니다(정해진 순서에 따라 정규 바이트를 연결). 서명하기 전에 결과 다이제스트를 세 번째 영수증의 새 필드로 넣습니다. 세 영수증 모두 검증을 거쳐도 왕복 처리되는지 확인합니다. 이제 한 단계 포함 증명을 만든 것입니다. 세 번째 영수증을 가진 사람은 콘텐츠를 공개하지 않고도 서명 시점에 앞의 두 영수증이 존재했음을 증명할 수 있습니다. 이것이 선택적 공개 영수증이 대규모로 사용하는 패턴입니다(Merkle 커밋먼트, RFC 6962).

## 결론

암호화 영수증은 AI 에이전트에 다음과 같은 감사 추적을 제공합니다.

- **고정된 신뢰를 바탕으로 독립 검증 가능**: 승인된 공개 키와 서명된 바이트를 가진 당사자는 서비스에 의존하지 않고 검증할 수 있습니다.
- **변조 감지 가능**: 수정이 있으면 서명이 무효가 됩니다.
- **이식 가능**: 영수증은 작은 JSON 파일이므로 어디서나 보관, 전송, 검증할 수 있습니다.
- **표준 준수**: Ed25519 (RFC 8032), JCS (RFC 8785), SHA-256 등 널리 배포된 기본 요소를 기반으로 합니다.

영수증은 입력 검증, 정책 시행, 실행기 승인,
결과 증거, 완전성 제어 또는 ID 인프라를 대체하지 않습니다. 영수증은 이러한 계층의 기반입니다.
규제가 적용되거나 여러 조직이 참여하는 워크플로에서 영수증을 사용하면 감사자가 자체 신뢰 구성에 따라 특정
발급자의 주장을 독립적으로 확인할 수 있습니다.

가장 중요한 점은 영수증이 특정 키로 특정 콘텐츠에 서명했다는 사실을 증명한다는 것입니다.
별도로 시간 인증을 받지 않는 한, 포함된 타임스탬프는 서명자의 주장입니다.
영수증은 콘텐츠가 사실인지, 작업이 실행되었는지, 또는
기록 세트가 완전한지 증명하지 않습니다. 이 구분을 명확히 유지하세요.

## 프로덕션 체크리스트

이 강의를 마치고 실제 환경에 영수증 서명 에이전트를 배포할 준비가 되면 다음을 확인하세요.

- [ ] **서명 키를 개발자 노트북에서 옮기세요.** Azure Key Vault, AWS KMS 또는 하드웨어 보안 모듈을 사용하세요. 영수증에 서명하는 비공개 키를 소스 제어에 두거나 애플리케이션 시스템에 평문으로 저장해서는 안 됩니다.
- [ ] **검증자 키 신뢰를 설정하세요.** JWK Set 또는 레지스트리를 통해 키를 공개한 다음, 영수증 외부에서 신뢰 당사자가 승인된 발급자 ID, 키 세트 및 키 교체 정책을 고정하도록 하세요. 영수증 안에 있는 키만으로는 신뢰 앵커가 되지 않습니다.
- [ ] **체인을 외부에 고정하세요.** 정기적으로 최신 체인 헤시를 투명성 로그(Sigstore Rekor, RFC 3161 타임스탬프 기관 또는 두 번째 내부 시스템)에 기록하여 외부 당사자가 "이 체인이 이 시점에 존재했다"는 사실을 확인할 수 있도록 하세요.
- [ ] **영수증을 변경 불가능하게 저장하세요.** 추가만 가능한 Blob 저장소(Azure Storage의 변경 불가능성 정책, AWS S3 Object Lock)를 사용하면 내부자가 저장소 계층에서 이력을 다시 쓰지 못하게 할 수 있습니다.
- [ ] **보존 기간을 결정하세요.** 많은 규정 준수 제도에서 여러 해 동안의 보존을 요구합니다. 영수증 증가량을 고려하세요(영수증 하나는 약 500바이트이며, 하루에 10K번 호출하는 에이전트는 연간 약 1.8 GB를 생성합니다).
- [ ] **영수증이 보장하지 않는 사항을 문서화하세요.** 영수증은 귀속, 무결성, 순서를 증명합니다. 운영 지침서에는 거버넌스 체계에서 영수증과 함께 사용되는 추가 제어(입력 검증, 정책 시행, 속도 제한, ID 인프라)를 명시적으로 나열해야 합니다.

### AI 에이전트 보안에 관해 더 궁금한 점이 있으신가요?

[Microsoft Foundry Discord](https://aka.ms/ai-agents/discord)에 참여해 다른 학습자들을 만나고, 오피스 아워에 참석하고, AI 에이전트에 관한 질문에 답변을 받아보세요.

## 이 강의 이후

이 강의에서는 단일 영수증 서명과 해시 체인 시퀀스를 다룹니다. 거버넌스 체계가 성숙해지면 동일한 기본 요소를 조합해 다음과 같은 고급 패턴을 구현할 수 있습니다.

- **선택적 공개.** 영수증 필드가 각각 독립적으로 커밋된 경우(RFC 6962 스타일 Merkle 트리), 특정 감사자에게 특정 필드를 공개하면서 나머지 필드가 변경되지 않았음을 증명할 수 있습니다. 완전성을 원하는 종합 감사와 감사자가 필요한 최소한의 정보만 보기를 원하는 GDPR 같은 데이터 최소화 규정을 동시에 충족해야 하는 경우에 유용합니다.
- **영수증 폐기.** 서명 키가 유출되면 특정 시점 이후 해당 키로 서명된 모든 영수증을 신뢰할 수 없다고 표시할 방법이 필요합니다. 일반적인 패턴으로는 수명이 짧은 서명 키와 공개된 폐기 목록을 사용하거나 폐기 항목이 포함된 투명성 로그를 사용하는 방법이 있습니다.
- **양자 간 / 분할 서명 영수증.** 일부 구현은 서명된 페이로드를 실행 전(`authorization_*`) 및 실행 후(`result_*`) 절반으로 나누고 각각 별도로 서명합니다. 이는 승인 결정과 관찰된 결과를 서로 다른 행위자가 생성하거나 서로 다른 시점에 생성하는 경우에 유용합니다. 이 방식은 이 강의에서 가르치는 영수증 형식에 추가로 적용할 수 있습니다.
- **페이로드 구성.** 영수증은 `result_hash`에 넣은 바이트를 모두 봉인합니다. 실제 페이로드는 단일 도구 호출 결과보다 풍부한 경우가 많습니다. 사전 결정 추론(모델 예측, 고려한 선택지, 증거와 그 완전성, 위험 태세, 책임 소재의 연결, 게이트 결과)을 페이로드에 모두 넣고 영수증 하나로 봉인할 수 있습니다. 이렇게 하면 영수증 형식은 최소한으로 유지하면서 페이로드 스키마는 각 도메인에 맞춰 발전시킬 수 있습니다.
- **구현 간 적합성.** 동일한 영수증 형식을 구현한 여러 독립 구현(Python, TypeScript, Rust, Go)이 공유 테스트 벡터를 바탕으로 서로 검증합니다. 직접 구현하는 경우 공개된 벡터를 사용해 검증하면 와이어 호환성을 확인할 수 있습니다.
- **양자 후 암호로의 마이그레이션.** Ed25519는 현재 널리 배포되어 있지만 양자 내성을 갖추지 않았습니다. `alg` 레이블만 붙이는 것은 마이그레이션이 아닙니다. 프로파일에서 ML-DSA 키 인코딩, 정규화된 서명 바이트, 검증, 신뢰 당사자 정책, 다운그레이드 방지, 전환 의미를 정의해야 합니다. 호환성을 주장하기 전에 공유 벡터를 기준으로 이중 서명 전환을 계획하고 테스트하세요.

## 추가 자료

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: 머신 간 액세스 제어를 위한 서명된 결정 영수증</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry의 책임 있는 AI</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-Curve 디지털 서명 알고리즘 (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON 정규화 스킴 (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: 인증서 투명성</a> (선택적 공개 영수증에 사용되는 Merkle 트리 구성)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, 튜토리얼 33: 오프라인 검증이 가능한 결정 영수증</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">교차 구현 적합성 테스트 벡터</a> 이 강의에서 사용된 영수증 형식용 (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl 문서</a> (Python의 Ed25519)

## 이전 강의

[로컬 AI 에이전트 만들기](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->