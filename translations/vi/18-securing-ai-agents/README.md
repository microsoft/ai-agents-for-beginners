[Xem video bài học: Bảo mật tác tử AI bằng biên nhận mật mã](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video bài học và hình thu nhỏ sẽ được nhóm nội dung Microsoft bổ sung sau khi hợp nhất, theo mẫu của bài học 14 / 15.)_

# Bảo mật tác tử AI bằng biên nhận mật mã

## Giới thiệu

Bài học này sẽ trình bày:

- Vì sao dấu vết kiểm tra cho tác tử AI quan trọng đối với việc tuân thủ, gỡ lỗi và tạo dựng niềm tin.
- Biên nhận mật mã là gì và khác với một dòng nhật ký không có chữ ký như thế nào.
- Cách tạo biên nhận có chữ ký cho lệnh gọi công cụ của tác tử bằng Python thuần.
- Cách xác minh biên nhận ngoại tuyến và phát hiện giả mạo.
- Cách liên kết chuỗi biên nhận để việc xóa hoặc sắp xếp lại một biên nhận làm đứt chuỗi.
- Biên nhận chứng minh được điều gì và rõ ràng không chứng minh được điều gì.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Nhận diện các dạng lỗi thúc đẩy nhu cầu về nguồn gốc mật mã cho hành động của tác tử.
- Tạo biên nhận trên tải trọng JSON chuẩn hóa có chữ ký Ed25519.
- Tự xác minh biên nhận chỉ bằng khóa công khai của người ký.
- Phát hiện giả mạo bằng cách chạy lại xác minh trên biên nhận đã bị sửa đổi.
- Tạo chuỗi biên nhận liên kết bằng hàm băm và giải thích vì sao chuỗi này quan trọng.
- Nhận biết ranh giới giữa những gì biên nhận chứng minh được (quy kết, tính toàn vẹn, thứ tự) và những gì biên nhận không chứng minh được (tính đúng đắn của hành động, tính hợp lý của chính sách).

## Vấn đề: Dấu vết kiểm tra của tác tử

Hãy tưởng tượng bạn đã triển khai một tác tử AI cho Contoso Travel. Tác tử đọc yêu cầu của khách hàng, gọi API chuyến bay để tra cứu các lựa chọn và đặt chỗ thay mặt khách hàng. Quý trước, tác tử đã xử lý 50.000 lượt đặt chỗ.

Hôm nay, một kiểm toán viên đến. Họ hỏi một câu đơn giản: "Hãy cho tôi xem tác tử của bạn đã làm gì."

Bạn đưa cho họ các tệp nhật ký. Kiểm toán viên xem qua rồi hỏi câu khó hơn: "Làm sao tôi biết những nhật ký này chưa bị chỉnh sửa?"

Đây là vấn đề về dấu vết kiểm tra. Hiện nay, phần lớn triển khai tác tử dựa vào:

- **Nhật ký ứng dụng**: do chính tác tử ghi lại, bất kỳ ai có quyền truy cập hệ thống tệp đều có thể chỉnh sửa.
- **Dịch vụ ghi nhật ký đám mây**: có khả năng phát hiện giả mạo ở cấp nền tảng, nhưng chỉ khi kiểm toán viên tin tưởng đơn vị vận hành nền tảng.
- **Nhật ký giao dịch cơ sở dữ liệu**: phù hợp với các thay đổi trong cơ sở dữ liệu nhưng không phù hợp với các lệnh gọi công cụ tùy ý.

Không phương thức nào trong số này có thể trả lời câu hỏi của kiểm toán viên mà không yêu cầu họ tin tưởng một bên nào đó (bạn, nhà cung cấp đám mây, nhà cung cấp cơ sở dữ liệu của bạn). Với mục đích sử dụng nội bộ, niềm tin đó thường có thể chấp nhận được. Nhưng với các khối lượng công việc chịu quy định (tài chính, chăm sóc sức khỏe, bất kỳ lĩnh vực nào chịu sự điều chỉnh của Đạo luật AI EU), thì không.

Biên nhận mật mã thu hẹp vấn đề này bằng cách tạo ra một tuyên bố có chữ ký mà người khác có thể tự mình
xác minh. Kiểm toán viên vẫn cần một cơ sở ngoài băng để tin cậy khóa ký và
thành phần tạo ra tuyên bố đó. Khóa được nhúng chứng minh tính nhất quán nội tại,
chứ không chứng minh danh tính đơn vị phát hành hay vị trí thực thi.

## Biên nhận mật mã là gì?

Biên nhận là một đối tượng JSON ghi lại những gì tác tử đã làm, được ký bằng chữ ký số.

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

Biên nhận tối giản trông như sau:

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

Ba thuộc tính sau phát huy tác dụng:

1. **Chữ ký**. Biên nhận được cổng tác tử ký bằng khóa riêng Ed25519. Bất kỳ ai có khóa công khai tương ứng đều có thể xác minh chữ ký ngoại tuyến. Bên dựa vào chữ ký phải ghim khóa đó hoặc tra cứu khóa từ một kho đăng ký đáng tin cậy bên ngoài biên nhận. Việc giả mạo bất kỳ trường nào được ký đều làm chữ ký mất hiệu lực.

2. **Mã hóa chuẩn hóa**. Trước khi ký, biên nhận được tuần tự hóa bằng JSON Canonicalization Scheme (JCS, RFC 8785). Điều này đảm bảo rằng hai cách triển khai tạo ra cùng một biên nhận logic sẽ cho ra đầu ra giống hệt từng byte. Nếu không chuẩn hóa, các bộ tuần tự hóa JSON khác nhau sẽ tạo ra chữ ký khác nhau cho cùng một nội dung.

3. **Liên kết hàm băm**. Trường `previous_receipt_hash` liên kết mỗi biên nhận với biên nhận đứng trước nó. Xóa hoặc sắp xếp lại một biên nhận sẽ làm đứt chuỗi được trình bày. Để phát hiện việc cắt ngắn hoặc việc người ký tự ý viết lại chuỗi, cũng cần có đầu chuỗi hiện tại được ghim, điểm kiểm tra được chứng kiến độc lập hoặc cam kết có xác thực về một tập hợp khép kín.

Kết hợp lại, các thuộc tính này mang đến ba bảo đảm:

- **Quy kết cho một khóa**: khóa này đã ký nội dung này. Muốn xác định danh tính tổ chức hoặc cá nhân thì cần có liên kết khóa đáng tin cậy.
- **Tính toàn vẹn**: nội dung không thay đổi kể từ khi được ký.
- **Thứ tự trong chuỗi đã xác minh**: biên nhận này liên kết với biên nhận đứng trước nó.

## Tạo biên nhận bằng Python

Bạn không cần thư viện đặc biệt để tạo biên nhận. Các phép toán mật mã có sẵn rộng rãi và logic chỉ dài vài chục dòng Python.

Các bài thực hành trong `code_samples/18-signed-receipts.ipynb` hướng dẫn toàn bộ quy trình. Tệp được quản lý bằng hệ thống kiểm soát nguồn `code_samples/18-signed-receipts.execution-receipt.json` ghi lại chính xác hàm băm của sổ tay, môi trường Python, số lượng ô lệnh và các bước kiểm tra từ lần thực thi sạch gần nhất mà không làm thay đổi đầu ra đã lưu của bài học. Tóm tắt như sau:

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

Đó là toàn bộ quy trình ký. Các bài thực hành trong sổ tay hướng dẫn từng bước.

## Xác minh biên nhận và phát hiện giả mạo

Xác minh là thao tác ngược lại:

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

Hàm này nhận một biên nhận và khóa công khai của đơn vị phát hành, rồi trả về `True` nếu chữ ký hợp lệ và `False` nếu không, kể cả khi đầu vào sai định dạng. Không cần gọi mạng hay dùng dịch vụ xác minh: một khi bạn có khóa của đơn vị phát hành, việc xác minh hoàn toàn cục bộ và ngoại tuyến. Điều kiện cần duy nhất là có khóa đó, được lấy từ một nguồn khác với chính biên nhận.

Để xem phát hiện giả mạo hoạt động như thế nào, sổ tay hướng dẫn các bước sau:

1. Tạo biên nhận hợp lệ và xác nhận rằng biên nhận được xác minh thành công.
2. Sửa đổi một byte của trường `tool_args_hash` .
3. Chạy lại xác minh và thấy xác minh thất bại.
4. Tiếp tục giả mạo, nhưng lần này ký lại bằng khóa do kẻ tấn công tạo ra rồi nhúng khóa đó vào biên nhận.

Bước 4 đáng để suy ngẫm. Biên nhận đó nhất quán nội tại: chữ ký của nó là thật đối với nội dung và khóa mà nó mang theo, vì vậy nó được xác minh thành công bằng khóa bên trong. Nó chỉ thất bại khi được kiểm tra bằng khóa thật của đơn vị phát hành. Bước 2 và 3 phát hiện kẻ tấn công không ký lại; bước 4 phát hiện kẻ đã ký lại.

Đây là minh họa thực tế cho thấy biên nhận có khả năng phát hiện giả mạo: mọi thay đổi đối với trường được ký đều làm chữ ký mất hiệu lực, miễn là bạn xác minh bằng một khóa không do kẻ tấn công cung cấp. Bản thân đối tượng `signature` nằm ngoài các byte được ký; vì vậy khóa dùng để xác minh phải được lấy từ một nguồn khác với chính biên nhận.

## Liên kết biên nhận cho tác tử nhiều bước

Một biên nhận có chữ ký bảo vệ một hành động. Một chuỗi biên nhận bảo vệ cả trình tự hành động.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Mỗi biên nhận ghi lại hàm băm của biên nhận đứng trước nó. Để âm thầm xóa biên nhận 2, kẻ tấn công phải thực hiện một trong hai việc:

- Sửa trường `previous_receipt_hash` của biên nhận 3 (khiến chữ ký của biên nhận 3 mất hiệu lực), HOẶC
- Tạo chữ ký mới cho biên nhận 3 đã bị sửa đổi (việc này đòi hỏi khóa riêng của tác tử).

Nếu khóa riêng được lưu trong kho khóa phần cứng và bên xác minh kiểm tra mọi biên nhận bằng khóa công khai của đơn vị phát hành lấy từ một nguồn độc lập (một JWK Set được công bố hoặc một giá trị cấu hình được ghim), cả hai kiểu tấn công đều không thể thực hiện mà không bị phát hiện. Chỉ công bố khóa trong từng biên nhận là chưa đủ: kẻ tấn công có thể ký lại bằng khóa riêng của chúng rồi nhúng khóa đó thay thế; đây là fixture `04_resigned_receipt.json`.

Sổ tay hướng dẫn các bước sau:

1. Tạo chuỗi gồm ba biên nhận.
2. Xác minh rằng giá trị của mỗi biên nhận `previous_receipt_hash` khớp với hàm băm thực tế của biên nhận đứng trước.
3. Giả mạo một biên nhận ở giữa và thấy chuỗi bị đứt đúng tại vị trí đó.

Đây là cách tạo dấu vết kiểm tra mà kiểm toán viên bên ngoài có thể xác minh bằng
các khóa của đơn vị phát hành và điểm kiểm tra chuỗi được ghim của riêng họ, mà không cần tin vào kho nhật ký có thể sửa đổi của bạn.

## Biên nhận chứng minh được gì (và không chứng minh được gì)

Đây là phần quan trọng nhất của bài học. Biên nhận rất hữu ích nhưng khả năng của chúng có giới hạn.

**Biên nhận chứng minh được ba điều:**

1. **Quy kết**: một khóa cụ thể đã ký một tải trọng cụ thể.
2. **Tính toàn vẹn**: tải trọng không thay đổi kể từ khi được ký.
3. **Thứ tự trong chuỗi được trình bày và xác minh**: biên nhận này liên kết với biên nhận đứng trước nó.

**Biên nhận KHÔNG chứng minh được:**

1. **Tính đúng đắn**: rằng hành động của tác tử là hành động đúng. Biên nhận có thể được ký cho một câu trả lời sai dễ dàng như cho một câu trả lời đúng.
2. **Tuân thủ chính sách**: rằng chính sách được tham chiếu trong `policy_id` đã thực sự được đánh giá, hoặc nếu được kiểm tra thì chính sách sẽ cho phép hành động này. Biên nhận ghi lại điều được tuyên bố, chứ không ghi lại điều đã được thực thi.
3. **Danh tính ngoài phạm vi khóa**: biên nhận nói rằng "khóa này đã ký nội dung này." Biên nhận không nói rằng "người này đã cho phép việc này." Việc liên kết khóa với một cá nhân hoặc tổ chức đòi hỏi hạ tầng danh tính riêng (chẳng hạn như thư mục, kho đăng ký khóa công khai, v.v.).
4. **Tính xác thực của đầu vào**: nếu tác tử nhận được lời nhắc đã bị thao túng rồi hành động theo đó, biên nhận sẽ ghi lại trung thực hành động ấy. Biên nhận được tạo sau bước xác thực đầu vào, chứ không thể thay thế bước đó.
5. **Việc thực thi hoặc tác động trong thế giới thực**: biên nhận sau lệnh gọi ghi lại điều mà đơn vị phát hành tuyên bố đã xảy ra. Để chứng minh hành động đã được tiếp nhận hoặc đối chiếu một tác động bên ngoài, cần có bằng chứng từ chính đơn vị thực thi hoặc ranh giới của nhà cung cấp.
6. **Tính đầy đủ**: không có biên nhận có thể có nghĩa là hành động bị chặn, bị bỏ sót, thất lạc hoặc không được ghi nhận. Việc không có biên nhận chỉ trở thành bằng chứng trong một tập hợp khép kín đã được xác thực.
7. **Thời gian đáng tin cậy**: dấu thời gian có chữ ký chứng minh người ký đã mang theo giá trị đó, chứ không chứng minh giá trị là chính xác. Muốn có thời gian đáng tin cậy cần một cơ quan cung cấp thời gian riêng hoặc một điểm kiểm tra được chứng kiến.

**Khóa trong biên nhận không phải là khóa dùng để xác minh.** Điều này xuất phát từ điểm 3, và đây là chỗ duy nhất mà sự phân biệt này cần làm thay đổi mã của bạn chứ không chỉ cách hiểu. Trường `public_key` trong ví dụ trên có mặt để ví dụ tự đầy đủ. Bên xác minh tuyệt đối không được tin cậy trường này. Bất kỳ ai cũng có thể lấy một biên nhận, sửa đổi, ký bằng khóa họ tự tạo rồi nhúng khóa đó vào; kết quả sẽ được xác minh hoàn hảo bằng chính nó. Đó là fixture `04_resigned_receipt.json` trong `sample_receipts/`, và đó là lý do `verify_receipt` ở trên nhận khóa làm đối số thay vì đọc khóa từ biên nhận. Hãy lấy khóa của đơn vị phát hành từ một nguồn độc lập, chẳng hạn JWK Set trong Danh sách kiểm tra triển khai bên dưới hoặc một điểm tin cậy khác mà bạn đã ghim từ trước, rồi xác minh bằng khóa đó. Chữ ký được kiểm tra bằng một khóa nằm trong cùng gói chỉ chứng minh rằng gói đó nhất quán nội tại.

Ranh giới này quan trọng vì hai lý do:

- Nó cho bạn biết biên nhận hữu ích ở đâu: giúp hành vi của tác tử có thể được kiểm tra và phát hiện giả mạo, kể cả giữa các tổ chức.
- Nó cho bạn biết những lớp bổ sung nào vẫn cần thiết: xác thực đầu vào (Bài học 6), thực thi chính sách (được đề cập ngắn gọn bên dưới), và hạ tầng danh tính (nằm ngoài phạm vi bài học này).

Một sai lầm phổ biến là cho rằng "chúng ta có biên nhận" đồng nghĩa với "chúng ta có cơ chế quản trị." Điều đó không đúng. Biên nhận là nền tảng. Quản trị là hệ thống bạn xây dựng bên trên.

## Gắn chữ ký của người phê duyệt với hành động chính xác

Điểm 3 ở trên đáng được trình bày thành một phần riêng: biên nhận hành động nói rằng "khóa này đã ký nội dung này", chứ không bao giờ nói rằng "một người đã cho phép việc này." Với các hành động rủi ro cao (hoàn tiền, xóa dữ liệu, chuyển khoản), chữ ký riêng của người phê duyệt có thể gắn với chính xác hành động đó. Việc liên kết khóa với một người và xác minh sự hiện diện của người đó vẫn là các trách nhiệm riêng biệt.

Sổ tay bổ sung `code_samples/human-authorization-receipts.ipynb` thêm một loại biên nhận thứ hai, `human.approval.v1`, với cùng cấu trúc gói như các biên nhận trong bài học (một tải trọng có kiểu, được ký bằng Ed25519 trên các byte JCS chuẩn hóa, với đối tượng `signature` nằm ngoài các byte được ký). Khóa của người phê duyệt ký **hành động chuẩn hóa đầy đủ và hàm băm của hành động đó**; khóa của tác tử ký một tuyên bố chứa **cùng hàm băm hành động** và một `parent_approval_ref`, tức `receipt_hash` của nội dung phê duyệt, theo cùng quy ước với `previous_receipt_hash` trong chuỗi bạn đã tạo ở trên. Một `verify_chain` xác minh cả hai thành phần bằng **các kho đăng ký khóa được ghim riêng biệt** (khóa của người phê duyệt và khóa của tác tử), vì vậy đường dẫn mã được dùng chung nhưng các bên có thẩm quyền thì không bao giờ giống nhau.

Hãy diễn đạt cẩn trọng thuộc tính mà cách làm này mang lại: *khóa người phê duyệt đã ghim ký chính xác
hành động này, và sau đó khóa của tác tử ký một tuyên bố mang cùng hàm băm hành động.*
Đây là bằng chứng hữu ích, nhưng tự nó không chứng minh rằng hành động đã được thực thi. Để
kiểm soát việc thực thi, phê duyệt chính xác đó cũng phải được giữ chỗ và chỉ được sử dụng một lần tại
ranh giới thực thi thực tế; kết quả không xác định từ nhà cung cấp phải tiếp tục được xem là không xác định thay vì bị
thử lại một cách mù quáng. Các mẫu từ chối trong sổ tay kiểm tra lớp chuỗi biên nhận:

- giả mạo, nhầm lẫn giữa các bên ủy quyền, khóa giả ở cả hai phía và đầu vào sai định dạng;
- **thẩm quyền đã hết hiệu lực**: chữ ký vẫn xác minh được nhưng vẫn bị từ chối vì phiên bản chính sách đã thay đổi, khóa người phê duyệt đã bị loại khỏi kho đăng ký được ghim hoặc phê duyệt đã hết hạn trước thời điểm xác minh được cung cấp;
- **thay thế hàm băm**: một biên nhận hành động được ký hợp lệ nhưng trỏ đến một phê duyệt *thật* mà phê duyệt đó lại ràng buộc với một *khác* hành động chuẩn hóa.

Mỗi lỗi đều bị từ chối với một lý do riêng, nhờ đó kiểm toán viên đọc thông báo từ chối có thể biết thẩm quyền đã hết hiệu lực hay hành động được tuyên bố đã thay đổi. Việc xác minh chỉ đọc và có thể lặp lại: nó không sử dụng phê duyệt hay gọi nhà cung cấp. Một bộ thực thi riêng cần có cơ chế chống phát lại bền vững, nguyên tử và các trạng thái kết quả rõ ràng gồm thành công, thất bại và không xác định. Biên nhận phê duyệt của con người là một cấu trúc kết hợp mang tính giáo dục do bài học này định nghĩa, không phải loại biên nhận được định nghĩa bởi `draft-farley-acta-signed-receipts`.

## Tài liệu tham khảo cho môi trường triển khai

Mã Python trong bài học này được giữ ở mức tối giản có chủ ý để bạn có thể đọc từng dòng và hiểu chính xác điều gì đang diễn ra. Trong môi trường sản xuất, bạn có hai lựa chọn:

1. **Xây dựng trực tiếp dựa trên các nguyên hàm mật mã.** 50 dòng mã bạn thấy ở trên là đủ cho nhiều trường hợp sử dụng. PyNaCl (Ed25519) và gói `jcs` gói (JSON chuẩn tắc) là các thư viện được duy trì tốt và đã qua kiểm toán.

2. **Sử dụng thư viện biên nhận dành cho môi trường sản xuất.** Một số dự án mã nguồn mở triển khai cùng mẫu này với các tính năng bổ sung (xoay vòng khóa, xác minh hàng loạt, phân phối JWK Set, tích hợp với các bộ máy chính sách):
   - Quy trình ký sử dụng các quy ước JCS và phạm vi chữ ký trong một Bản thảo Internet IETF độc lập ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), bản sửa đổi 02). Biên nhận phẳng mang tính giáo dục của bài học này khác với `{payload, signature}` định dạng bao ngoài của bản thảo và không được giới thiệu là một triển khai tuân thủ. Bản thảo công bố một bộ kiểm thử tuân thủ dùng chung ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) cho các triển khai nhắm đến định dạng truyền tải của bản thảo.
   - Microsoft Agent Governance Toolkit kết hợp biên nhận với các quyết định chính sách dựa trên Cedar; xem Hướng dẫn 33 trong kho lưu trữ đó để biết ví dụ từ đầu đến cuối.
   - Các `protect-mcp` (npm) và `@veritasacta/verify` (npm) gói cung cấp cách triển khai ký biên nhận và xác minh ngoại tuyến dựa trên Node, nhằm bọc bất kỳ máy chủ MCP nào bằng dấu vết kiểm toán chống giả mạo, bao gồm quy trình chờ đồng ký, trong đó một hành động tạm dừng phát ra biên nhận phê duyệt được ràng buộc với bản tóm lược của hành động (được hỗ trợ bởi WebAuthn trong quy trình trên máy tính để bàn), cùng một mẫu biên nhận phê duyệt như trong sổ tay về sự cho phép của con người ở trên.
   - Bộ **[nobulex](https://github.com/arian-gogani/nobulex)** SDK Python (`pip install nobulex`) cung cấp cùng mẫu ký Ed25519 + JCS bằng Python, tích hợp với LangChain và CrewAI, bao gồm các vector kiểm thử đối chiếu chéo đã công bố và ánh xạ tuân thủ do [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[Giao thức EMILIA](https://github.com/emiliaprotocol/emilia-protocol)** cung cấp một lớp thực thi chính xác theo hành động bổ trợ: biên nhận phê duyệt có thể xác minh ngoại tuyến, thẩm quyền WebAuthn hoặc theo nhóm túc số được ghim, chỉ sử dụng một lần tại ranh giới bộ thực thi và đường xử lý kết quả không xác định rõ ràng. Các bộ điều hợp khung của giao thức xem biên nhận là bằng chứng cần thiết, chứ không phải bằng chứng rằng một tác động bên ngoài đã xảy ra.

Quyết định tự xây dựng hay sử dụng thư viện cũng giống như quyết định tự viết thư viện JWT hay dùng một thư viện đã được kiểm thử: cả hai đều hợp lý; thư viện giúp tiết kiệm thời gian và giảm phạm vi cần kiểm toán; cách tự xây dựng buộc bạn phải hiểu từng nguyên hàm. Bài học này hướng dẫn cách tự xây dựng để bạn có nền tảng cho cả hai lựa chọn.

## Kiểm tra kiến thức

Hãy kiểm tra mức độ hiểu bài trước khi chuyển sang bài tập thực hành.

**1. Biên nhận được ký bằng khóa riêng Ed25519 của tác tử. Kiểm toán viên chỉ có khóa công khai. Kiểm toán viên có thể xác minh biên nhận ngoại tuyến không?**

<details>
<summary>Đáp án</summary>

Có, việc xác minh mật mã chỉ cần khóa công khai và các byte đã ký. Tuy nhiên,
kiểm toán viên vẫn phải lấy và ghim khóa công khai được chấp nhận một cách độc lập với biên nhận.
Sau khi thiết lập cấu hình tin cậy đó, không cần gọi mạng.
</details>

**2. Kẻ tấn công sửa đổi `policy_id` trường của biên nhận để tuyên bố rằng biên nhận chịu sự điều chỉnh của một chính sách dễ dãi hơn. Chữ ký được tạo trên tải trọng ban đầu. Điều gì xảy ra khi xác minh?**

<details>
<summary>Đáp án</summary>

Việc xác minh thất bại. Chữ ký được tính trên các byte chuẩn tắc của tải trọng ban đầu; sửa đổi bất kỳ trường nào trong tải trọng đều làm thay đổi các byte đó, khiến chữ ký không hợp lệ. Kẻ tấn công cần khóa riêng để tạo chữ ký hợp lệ mới, nhưng họ không có khóa đó.
</details>

**3. Vì sao biên nhận bao gồm một `tool_args_hash` và `result_hash` thay vì các đối số thô và kết quả?**

<details>
<summary>Đáp án</summary>

Có hai lý do. Thứ nhất, biên nhận có thể cần được lưu trữ hoặc truyền đi trong những môi trường mà việc làm lộ nội dung thô (thông tin nhận dạng cá nhân, dữ liệu kinh doanh) là vấn đề. Băm giúp biên nhận nhỏ gọn và giữ kín nội dung; kiểm toán viên xác minh rằng giá trị băm khớp với bản sao nội dung thực tế được lưu riêng. Thứ hai, giá trị băm có kích thước cố định; biên nhận chứa các giá trị băm có kích thước giới hạn bất kể đầu vào và đầu ra lớn đến đâu.
</details>

**4. Trường `previous_receipt_hash` liên kết mỗi biên nhận với biên nhận đứng trước nó. Nếu kẻ tấn công âm thầm xóa một biên nhận ở giữa chuỗi, điều gì sẽ trở nên không hợp lệ?**

<details>
<summary>Đáp án</summary>

Mọi biên nhận xuất hiện sau biên nhận đã bị xóa. Các trường `previous_receipt_hash` không còn khớp với chuỗi thực tế (vì biên nhận được chúng tham chiếu không còn tồn tại, hoặc chuỗi hiện trỏ đến một biên nhận đứng trước khác). Để che giấu việc xóa, kẻ tấn công phải ký lại mọi biên nhận về sau, việc này đòi hỏi khóa riêng của bên phát hành. Chữ ký lại bằng bất kỳ khóa nào khác sẽ không hợp lệ khi được kiểm tra bằng khóa của bên phát hành.
</details>

**5. Một biên nhận được xác minh thành công. Điều đó có chứng minh rằng hành động của tác tử là đúng, hợp lý hoặc tuân thủ chính sách không?**

<details>
<summary>Đáp án</summary>

Không. Với khóa được ghim và ngữ cảnh chuỗi, biên nhận hợp lệ chứng minh việc quy kết chữ ký,
tính toàn vẹn nội dung và liên kết đến biên nhận đứng trước được đưa ra. Nó KHÔNG chứng minh rằng
hành động là đúng hoặc đã được thực thi, rằng chính sách đã được đánh giá, rằng dấu thời gian là
đáng tin cậy, hoặc tập bản ghi là đầy đủ. Đây là ranh giới quan trọng nhất của bài học.
</details>

## Bài tập thực hành

Mở `code_samples/18-signed-receipts.ipynb` và hoàn thành cả bốn phần:

1. **Phần 1**: Ký biên nhận đầu tiên của bạn và xác minh nó.
2. **Phần 2**: Can thiệp vào biên nhận và quan sát việc xác minh thất bại.
3. **Phần 3**: Tạo chuỗi gồm ba biên nhận và xác minh tính toàn vẹn của chuỗi.
4. **Phần 4**: Áp dụng mẫu này cho một tác tử được xây dựng bằng Microsoft Agent Framework: bọc lệnh gọi công cụ trong quy trình ký biên nhận, sau đó xác minh biên nhận một cách độc lập.

**Thử thách nâng cao 1:** mở rộng lược đồ biên nhận bằng một trường bổ sung do bạn tự chọn (ví dụ: mã yêu cầu để theo dõi), cập nhật logic ký chuẩn tắc để đưa trường đó vào, rồi xác nhận rằng biên nhận vẫn có thể được xác minh sau khi chuyển đổi vòng. Sau đó sửa trường này sau khi ký và xác nhận việc xác minh thất bại. Bài tập này giúp bạn hiểu cách từng byte trong mã hóa chuẩn tắc góp phần tạo nên chữ ký.

**Thử thách nâng cao 2:** băm SHA-256 hai biên nhận của bạn cùng nhau (nối các byte chuẩn tắc của chúng theo một thứ tự xác định) và nhúng giá trị tóm lược thu được làm trường mới trên biên nhận thứ ba trước khi ký. Xác minh rằng cả ba biên nhận vẫn có thể được chuyển đổi vòng. Bạn vừa xây dựng một bằng chứng bao hàm một bước: bất kỳ ai có biên nhận thứ ba đều có thể chứng minh rằng hai biên nhận đầu tiên đã tồn tại vào thời điểm biên nhận thứ ba được ký mà không cần tiết lộ nội dung của chúng. Đây là mẫu mà biên nhận tiết lộ có chọn lọc sử dụng ở quy mô lớn (cam kết Merkle, RFC 6962).

## Kết luận

Biên nhận mật mã cung cấp cho tác tử AI một dấu vết kiểm toán có thể:

- **Xác minh độc lập dựa trên độ tin cậy được ghim**: một bên có khóa công khai được chấp nhận và các byte đã ký có thể xác minh mà không phụ thuộc vào dịch vụ.
- **Có thể phát hiện giả mạo**: mọi sửa đổi đều làm chữ ký mất hiệu lực.
- **Di động**: biên nhận là một tệp JSON nhỏ; có thể lưu trữ, truyền đi và xác minh ở bất cứ đâu.
- **Phù hợp với tiêu chuẩn**: được xây dựng trên Ed25519 (RFC 8032), JCS (RFC 8785)và SHA-256, tất cả đều là các nguyên hàm được triển khai rộng rãi.

Chúng không thay thế cho việc xác thực đầu vào, thực thi chính sách, kiểm soát tiếp nhận của bộ thực thi,
bằng chứng kết quả, kiểm soát tính đầy đủ hoặc hạ tầng định danh. Chúng là nền tảng
cho các lớp đó. Trong quy trình chịu sự quản lý hoặc có nhiều tổ chức tham gia, biên nhận giúp các tuyên bố cụ thể của
bên phát hành có thể được kiểm tra độc lập theo cấu hình tin cậy riêng của kiểm toán viên.

Điều quan trọng nhất cần ghi nhớ: biên nhận chứng minh rằng một khóa cụ thể đã ký một nội dung cụ thể. Dấu thời gian được ghi kèm là tuyên bố của bên ký, trừ khi được chứng thực thời gian riêng. Một
biên nhận không chứng minh rằng nội dung của nó là đúng, rằng một hành động đã được thực thi hay rằng
tập bản ghi là đầy đủ. Hãy phân biệt rõ những điều này.
Hãy luôn phân biệt rõ những điều này.

## Danh sách kiểm tra cho môi trường sản xuất

Khi sẵn sàng chuyển từ bài học này sang triển khai các tác tử ký biên nhận trong môi trường thực tế:

- [ ] **Đưa khóa ký ra khỏi máy tính xách tay của nhà phát triển.** Sử dụng Azure Key Vault, AWS KMS hoặc mô-đun bảo mật phần cứng. Khóa riêng dùng để ký biên nhận tuyệt đối không được lưu trong hệ thống quản lý mã nguồn hoặc ở dạng văn bản thuần trên máy ứng dụng.
- [ ] **Thiết lập độ tin cậy cho khóa xác minh.** Công bố khóa thông qua JWK Set hoặc sổ đăng ký, sau đó để các bên dựa vào đó ghim danh tính bên phát hành, bộ khóa và chính sách xoay vòng được chấp nhận bên ngoài từng biên nhận. Chỉ có khóa đính kèm trong biên nhận không tạo thành điểm neo tin cậy.
- [ ] **Neo chuỗi vào hệ thống bên ngoài.** Định kỳ ghi giá trị băm đầu chuỗi mới nhất vào nhật ký minh bạch (chẳng hạn Sigstore Rekor, cơ quan đóng dấu thời gian RFC 3161 hoặc một hệ thống nội bộ thứ hai) để bên ngoài có thể xác nhận “chuỗi này đã tồn tại vào thời điểm đó”.
- [ ] **Lưu trữ biên nhận bất biến.** Kho lưu trữ blob chỉ cho phép ghi nối thêm (Azure Storage với chính sách bất biến, AWS S3 Object Lock) ngăn người nội bộ viết lại lịch sử ở lớp lưu trữ.
- [ ] **Quyết định thời hạn lưu trữ.** Nhiều chế độ tuân thủ yêu cầu lưu trữ trong nhiều năm. Hãy dự trù mức tăng của biên nhận (mỗi biên nhận có kích thước ~500 byte; một tác tử thực hiện 10K lệnh gọi mỗi ngày tạo ra ~1,8 GB mỗi năm).
- [ ] **Ghi rõ những điều biên nhận không bao quát.** Biên nhận chứng minh việc quy kết, tính toàn vẹn và thứ tự. Tài liệu quy trình vận hành của bạn cần liệt kê rõ những biện pháp kiểm soát bổ sung nào (xác thực đầu vào, thực thi chính sách, giới hạn tốc độ, hạ tầng định danh) được áp dụng cùng với biên nhận trong khuôn khổ quản trị của bạn.

### Bạn còn thắc mắc về việc bảo mật tác tử AI?

Tham gia [Discord Microsoft Foundry](https://aka.ms/ai-agents/discord) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về tác tử AI.

## Ngoài bài học này

Bài học này trình bày cách ký một biên nhận đơn lẻ và các chuỗi liên kết bằng giá trị băm. Có thể kết hợp cùng những nguyên hàm này thành một số mẫu nâng cao hơn mà bạn có thể gặp khi khuôn khổ quản trị của mình phát triển:

- **Tiết lộ có chọn lọc.** Khi các trường của biên nhận được cam kết độc lập bằng (cây Merkle kiểu RFC 6962), bạn có thể tiết lộ các trường cụ thể cho từng kiểm toán viên và chứng minh rằng những trường còn lại không bị thay đổi mà không cần phơi bày chúng. Hữu ích khi cùng một biên nhận phải đáp ứng cả một cuộc kiểm toán toàn diện (yêu cầu tính đầy đủ) và các quy định giảm thiểu dữ liệu như GDPR (yêu cầu kiểm toán viên chỉ xem lượng thông tin tối thiểu cần thiết).
- **Thu hồi biên nhận.** Nếu khóa ký bị xâm phạm, bạn cần một cách để đánh dấu tất cả biên nhận được ký bằng khóa đó là không đáng tin cậy kể từ một thời điểm trở đi. Các mẫu tiêu chuẩn: dùng khóa ký có thời hạn ngắn cùng danh sách thu hồi được công bố, hoặc nhật ký minh bạch có các mục thu hồi.
- **Biên nhận song phương / chữ ký tách đôi.** Một số triển khai chia tải trọng được ký thành phần trước khi thực thi (`authorization_*`) và phần sau khi thực thi (`result_*`) với các chữ ký độc lập; hữu ích khi quyết định cấp quyền và kết quả quan sát được do các bên khác nhau tạo ra hoặc được tạo ra vào những thời điểm khác nhau. Mẫu này có thể kết hợp bổ sung trên định dạng biên nhận được trình bày trong bài học này.
- **Kết hợp tải trọng.** Biên nhận đóng dấu bất kỳ byte nào bạn đưa vào `result_hash`. Tải trọng trong thực tế thường phong phú hơn kết quả của một lệnh gọi công cụ đơn lẻ: lập luận trước quyết định (dự đoán của mô hình, các lựa chọn được cân nhắc, bằng chứng và mức độ đầy đủ của bằng chứng, tư thế rủi ro, chuỗi trách nhiệm giải trình, kết quả kiểm soát) đều có thể nằm trong tải trọng, được đóng dấu bằng một biên nhận duy nhất. Cách này giữ định dạng biên nhận tối giản, đồng thời cho phép lược đồ tải trọng phát triển theo từng lĩnh vực.
- **Tuân thủ liên triển khai.** Nhiều triển khai độc lập của cùng một định dạng biên nhận (Python, TypeScript, Rust, Go) đối chiếu xác minh với nhau bằng các vector kiểm thử dùng chung. Nếu bạn tự xây dựng triển khai, việc xác thực bằng các vector đã công bố sẽ xác nhận khả năng tương thích định dạng truyền tải.
- **Chuyển đổi sang hậu lượng tử.** Ed25519 hiện được triển khai rộng rãi nhưng không kháng lượng tử. Chỉ thêm nhãn `alg` không phải là chuyển đổi: một hồ sơ phải định nghĩa cách mã hóa khóa ML-DSA, các byte ký chuẩn tắc, quy trình xác minh, chính sách của bên dựa vào, khả năng chống hạ cấp và ngữ nghĩa chuyển đổi. Hãy lập kế hoạch và kiểm thử quá trình chuyển đổi chữ ký kép bằng các vector dùng chung trước khi tuyên bố về khả năng tương thích.

## Tài nguyên bổ sung

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Bản thảo Internet IETF: Biên nhận quyết định đã ký cho kiểm soát truy cập giữa máy với máy</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI có trách nhiệm cho Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Thuật toán chữ ký số đường cong Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Lược đồ chuẩn tắc hóa JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Tính minh bạch của chứng chỉ</a> (Cấu trúc cây Merkle được biên nhận tiết lộ có chọn lọc sử dụng)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Hướng dẫn 33: Biên nhận quyết định có thể xác minh ngoại tuyến</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Các vector kiểm thử tuân thủ liên triển khai</a> cho định dạng biên nhận được sử dụng trong bài học này (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Tài liệu PyNaCl</a> (Ed25519 trong Python)

## Bài học trước

[Tạo các tác nhân AI cục bộ](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->