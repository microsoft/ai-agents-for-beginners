[Xem video bài học: Bảo mật tác tử AI bằng biên nhận mật mã](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Video bài học và hình thu nhỏ sẽ được nhóm nội dung Microsoft bổ sung sau khi hợp nhất, theo mẫu của bài học 14 / 15.)_

# Bảo mật tác tử AI bằng biên nhận mật mã

## Giới thiệu

Bài học này sẽ trình bày:

- Vì sao nhật ký kiểm toán cho tác tử AI quan trọng đối với việc tuân thủ, gỡ lỗi và niềm tin.
- Biên nhận mật mã là gì và khác với một dòng nhật ký không có chữ ký như thế nào.
- Cách tạo biên nhận có chữ ký cho lệnh gọi công cụ của tác tử bằng Python thuần.
- Cách xác minh biên nhận ngoại tuyến và phát hiện hành vi giả mạo.
- Cách nối chuỗi biên nhận để việc xóa hoặc sắp xếp lại một biên nhận sẽ làm đứt chuỗi.
- Biên nhận chứng minh được điều gì và rõ ràng không chứng minh được điều gì.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Nhận diện các chế độ lỗi thúc đẩy nhu cầu về nguồn gốc mật mã cho hành động của tác tử.
- Tạo biên nhận được ký bằng Ed25519 trên tải trọng JSON chuẩn tắc.
- Xác minh biên nhận độc lập chỉ bằng khóa công khai của người ký.
- Phát hiện hành vi giả mạo bằng cách chạy lại xác minh trên một biên nhận đã bị sửa đổi.
- Tạo chuỗi biên nhận được liên kết bằng hàm băm và giải thích vì sao chuỗi này quan trọng.
- Nhận biết ranh giới giữa những gì biên nhận chứng minh (quy kết, tính toàn vẹn, thứ tự) và những gì chúng không chứng minh (tính đúng đắn của hành động, tính hợp lý của chính sách).

## Vấn đề: Nhật ký kiểm toán của tác tử

Hãy tưởng tượng bạn đã triển khai một tác tử AI cho Contoso Travel. Tác tử đọc yêu cầu của khách hàng, gọi API chuyến bay để tra cứu các lựa chọn và đặt chỗ thay mặt khách hàng. Quý trước, tác tử đã xử lý 50,000 lượt đặt chỗ.

Hôm nay, một kiểm toán viên đến. Họ hỏi một câu đơn giản: "Hãy cho tôi xem tác tử của bạn đã làm gì."

Bạn đưa các tệp nhật ký cho họ. Kiểm toán viên xem qua rồi hỏi câu khó hơn: "Làm sao tôi biết những nhật ký này chưa bị chỉnh sửa?"

Đây là vấn đề về nhật ký kiểm toán. Hiện nay, hầu hết các triển khai tác tử dựa vào:

- **Nhật ký ứng dụng**: do chính tác tử ghi lại, bất kỳ ai có quyền truy cập hệ thống tệp đều có thể chỉnh sửa.
- **Dịch vụ ghi nhật ký đám mây**: có thể phát hiện việc giả mạo ở cấp nền tảng, nhưng chỉ khi kiểm toán viên tin tưởng đơn vị vận hành nền tảng.
- **Nhật ký giao dịch cơ sở dữ liệu**: phù hợp với các thay đổi cơ sở dữ liệu, nhưng không phù hợp với các lệnh gọi công cụ tùy ý.

Không cách nào trong số này trả lời được câu hỏi của kiểm toán viên mà không yêu cầu họ tin tưởng một bên nào đó (bạn, nhà cung cấp đám mây hoặc nhà cung cấp cơ sở dữ liệu). Với mục đích sử dụng nội bộ, mức độ tin tưởng đó thường chấp nhận được. Với các khối lượng công việc chịu sự quản lý (tài chính, chăm sóc sức khỏe, bất cứ lĩnh vực nào chịu sự điều chỉnh của Đạo luật AI EU), thì không.

Biên nhận mật mã thu hẹp vấn đề này bằng cách tạo ra một tuyên bố có chữ ký mà người khác có thể
tự xác minh. Kiểm toán viên vẫn cần có lý do độc lập để tin tưởng khóa ký và
thành phần đã tạo ra tuyên bố đó. Khóa được nhúng chỉ chứng minh tính nhất quán nội tại,
chứ không chứng minh danh tính bên phát hành hoặc vị trí thực thi.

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

Một biên nhận tối giản trông như sau:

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

Ba thuộc tính sau tạo nên hiệu quả:

1. **Chữ ký**. Biên nhận được cổng của tác tử ký bằng khóa riêng Ed25519. Bất kỳ ai có khóa công khai tương ứng đều có thể xác minh chữ ký ngoại tuyến. Bên dựa vào chữ ký phải ghim khóa đó hoặc tra cứu khóa từ một danh mục đáng tin cậy nằm ngoài biên nhận. Việc giả mạo bất kỳ trường nào đã ký sẽ làm chữ ký mất hiệu lực.

2. **Mã hóa chuẩn tắc**. Trước khi ký, biên nhận được tuần tự hóa bằng JSON Canonicalization Scheme (JCS, RFC 8785). Điều này đảm bảo hai cách triển khai tạo ra cùng một biên nhận về mặt logic sẽ cho ra đầu ra giống hệt từng byte. Nếu không chuẩn tắc hóa, các bộ tuần tự hóa JSON khác nhau sẽ tạo ra chữ ký khác nhau cho cùng một nội dung.

3. **Liên kết bằng hàm băm**. Trường `previous_receipt_hash` liên kết mỗi biên nhận với biên nhận đứng trước nó. Xóa hoặc sắp xếp lại một biên nhận sẽ làm đứt chuỗi được trình bày. Việc phát hiện cắt cụt hoặc viết lại do người ký kiểm soát cũng đòi hỏi phải ghim đầu chuỗi hiện tại, có điểm kiểm tra được nhân chứng độc lập xác nhận hoặc có cam kết về một tập hợp đầy đủ đã được xác thực.

Kết hợp lại, các thuộc tính này cung cấp ba đảm bảo:

- **Quy kết cho một khóa**: khóa này đã ký nội dung này. Muốn xác định danh tính tổ chức hoặc con người thì cần có liên kết khóa đáng tin cậy.
- **Tính toàn vẹn**: nội dung không thay đổi kể từ khi được ký.
- **Thứ tự trong chuỗi đã xác minh**: biên nhận này liên kết với biên nhận đứng trước.

## Tạo biên nhận bằng Python

Bạn không cần thư viện đặc biệt để tạo biên nhận. Các nguyên hàm mật mã được phổ biến rộng rãi và chỉ cần vài chục dòng Python để triển khai logic.

Các bài tập thực hành trong `code_samples/18-signed-receipts.ipynb` hướng dẫn toàn bộ quy trình. `code_samples/18-signed-receipts.execution-receipt.json` được quản lý bằng mã nguồn ghi lại chính xác hàm băm của sổ tay, môi trường Python, số lượng ô và các bước kiểm tra từ lần chạy sạch mới nhất mà không thay đổi kết quả đã lưu của bài học. Bản tóm tắt:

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

Đó là toàn bộ quy trình ký. Các bài tập trong sổ tay hướng dẫn từng bước.

## Xác minh biên nhận và phát hiện hành vi giả mạo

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

Hàm này nhận một biên nhận và khóa công khai của bên phát hành, rồi trả về `True` nếu chữ ký hợp lệ và `False` trong các trường hợp còn lại, kể cả khi đầu vào sai định dạng. Không cần gọi mạng hay dịch vụ xác minh: một khi đã có khóa của bên phát hành, việc xác minh hoàn toàn cục bộ và ngoại tuyến. Tuy nhiên, thao tác này vẫn cần khóa đó, được lấy từ một nơi khác chứ không phải từ chính biên nhận.

Để xem cách phát hiện hành vi giả mạo trong thực tế, sổ tay hướng dẫn:

1. Tạo một biên nhận hợp lệ và xác nhận rằng biên nhận đó được xác minh thành công.
2. Sửa đổi một byte trong trường `tool_args_hash`.
3. Chạy lại bước xác minh và thấy nó thất bại.
4. Tiếp tục giả mạo, nhưng lần này ký lại bằng khóa do kẻ tấn công tạo ra và nhúng khóa đó vào biên nhận.

Bước 4 là bước đáng để suy ngẫm. Biên nhận đó nhất quán nội tại: chữ ký của nó là thật đối với nội dung và khóa mà nó mang theo, nên nó xác minh thành công khi dùng khóa bên trong. Biên nhận chỉ thất bại khi được kiểm tra bằng khóa thật của bên phát hành. Bước 2 và 3 phát hiện kẻ tấn công không ký lại; bước 4 phát hiện kẻ đã ký lại.

Đây là minh chứng thực tế cho thấy biên nhận có thể phát hiện việc giả mạo: mọi thay đổi đối với trường đã ký đều làm chữ ký mất hiệu lực, miễn là bạn xác minh bằng một khóa không do kẻ tấn công cung cấp. Bản thân đối tượng `signature` nằm ngoài các byte được ký, đó là lý do khóa dùng để xác minh phải được lấy từ một nơi khác chứ không phải từ biên nhận.

## Nối chuỗi biên nhận cho tác tử nhiều bước

Một biên nhận có chữ ký bảo vệ một hành động. Một chuỗi biên nhận bảo vệ một trình tự hành động.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Mỗi biên nhận ghi lại hàm băm của biên nhận đứng trước nó. Để âm thầm xóa biên nhận 2, kẻ tấn công phải:

- Sửa đổi trường `previous_receipt_hash` của biên nhận 3 (làm chữ ký của biên nhận 3 mất hiệu lực), HOẶC
- Làm giả chữ ký mới trên biên nhận 3 đã sửa đổi (cần có khóa riêng của tác tử).

Nếu khóa riêng nằm trong kho khóa phần cứng và bên xác minh kiểm tra từng biên nhận bằng khóa công khai của bên phát hành lấy từ nguồn độc lập (bộ JWK Set được công bố hoặc giá trị cấu hình đã ghim), thì không thể thực hiện cả hai cuộc tấn công mà không bị phát hiện. Công bố khóa bên trong mỗi biên nhận là chưa đủ: kẻ tấn công có thể ký lại bằng khóa của riêng mình rồi nhúng khóa đó thay thế, đây là fixture `04_resigned_receipt.json`.

Sổ tay hướng dẫn:

1. Tạo chuỗi gồm ba biên nhận.
2. Xác minh rằng `previous_receipt_hash` của mỗi biên nhận khớp với hàm băm thực tế của biên nhận trước đó.
3. Giả mạo một biên nhận ở giữa chuỗi và thấy chuỗi bị đứt chính xác tại điểm đó.

Đây là cách tạo nhật ký kiểm toán mà kiểm toán viên bên ngoài có thể xác minh bằng các khóa
của bên phát hành đã ghim và các điểm kiểm tra chuỗi riêng, mà không cần tin tưởng kho nhật ký có thể bị chỉnh sửa của bạn.

## Biên nhận chứng minh điều gì (và không chứng minh điều gì)

Đây là phần quan trọng nhất của bài học. Biên nhận rất mạnh mẽ, nhưng khả năng của chúng có giới hạn.

**Biên nhận chứng minh ba điều:**

1. **Quy kết**: một khóa cụ thể đã ký một tải trọng cụ thể.
2. **Tính toàn vẹn**: tải trọng không thay đổi kể từ khi được ký.
3. **Thứ tự trong chuỗi được trình bày và xác minh**: biên nhận này liên kết với biên nhận đứng trước.

**Biên nhận KHÔNG chứng minh:**

1. **Tính đúng đắn**: hành động của tác tử là hành động đúng. Một biên nhận có thể được ký cho một câu trả lời sai dễ dàng như cho một câu trả lời đúng.
2. **Tuân thủ chính sách**: chính sách được tham chiếu trong `policy_id` thực sự đã được đánh giá, hoặc chính sách đó sẽ cho phép hành động này nếu được kiểm tra. Biên nhận ghi lại điều được tuyên bố, chứ không phải điều đã được thực thi.
3. **Danh tính ngoài phạm vi khóa**: biên nhận nói rằng "khóa này đã ký nội dung này". Nó không nói rằng "con người này đã cho phép việc này". Việc liên kết khóa với một cá nhân hoặc tổ chức đòi hỏi cơ sở hạ tầng danh tính riêng (thư mục, danh mục khóa công khai, v.v.).
4. **Tính chân thực của đầu vào**: nếu tác tử nhận được lời nhắc đã bị thao túng và hành động dựa trên đó, biên nhận sẽ ghi lại hành động một cách trung thực. Biên nhận nằm sau bước xác thực đầu vào, không phải là sự thay thế cho bước đó.
5. **Việc thực thi hoặc tác động ngoài đời thực**: biên nhận sau lệnh gọi ghi lại điều mà bên phát hành tuyên bố đã xảy ra. Muốn chứng minh việc chấp nhận hoặc đối soát một tác động bên ngoài thì cần có bằng chứng từ chính bên thực thi hoặc ranh giới nhà cung cấp.
6. **Tính đầy đủ**: không có biên nhận có thể có nghĩa là hành động bị chặn, bị bỏ sót, bị thất lạc hoặc chưa được ghi nhận. Việc vắng mặt chỉ trở thành bằng chứng trong một tập hợp khép kín đã được xác thực.
7. **Thời gian đáng tin cậy**: dấu thời gian có chữ ký chứng minh người ký đã mang theo giá trị đó, chứ không chứng minh giá trị đó chính xác. Muốn có thời gian đáng tin cậy cần một cơ quan cung cấp thời gian riêng hoặc một điểm kiểm tra có nhân chứng.

**Khóa trong biên nhận không phải là khóa bạn dùng để xác minh.** Điều này xuất phát từ điểm 3 và là nơi duy nhất mà sự phân biệt này cần làm thay đổi mã của bạn, chứ không chỉ cách bạn hiểu vấn đề. `public_key` trong ví dụ phía trên có mặt để ví dụ được đầy đủ. Bên xác minh tuyệt đối không được tin vào khóa này. Bất kỳ ai cũng có thể lấy một biên nhận, sửa đổi nó, ký bằng khóa do họ tạo ra rồi nhúng khóa đó vào; kết quả sẽ xác minh hoàn hảo với chính nó. Đó là fixture `04_resigned_receipt.json` trong `sample_receipts/`, và cũng là lý do `verify_receipt` phía trên nhận khóa làm đối số thay vì đọc khóa từ biên nhận. Hãy lấy khóa của bên phát hành một cách độc lập, từ JWK Set trong Danh sách kiểm tra sản xuất bên dưới hoặc một nguồn xác thực khác mà bạn đã ghim từ trước, rồi dùng khóa đó để xác minh. Một chữ ký được kiểm tra bằng khóa nằm trong cùng phong bì chỉ chứng minh rằng phong bì đó nhất quán với chính nó.

Ranh giới này quan trọng vì hai lý do:

- Nó cho bạn biết biên nhận hữu ích ở điểm nào: giúp hành vi của tác tử có thể kiểm toán và phát hiện giả mạo, kể cả giữa các tổ chức.
- Nó cho bạn biết bạn vẫn cần những lớp bổ sung nào: xác thực đầu vào (Bài học 6), thực thi chính sách (được đề cập ngắn gọn bên dưới) và cơ sở hạ tầng danh tính (nằm ngoài phạm vi bài học này).

Một sai lầm thường gặp là cho rằng "chúng tôi có biên nhận" nghĩa là "chúng tôi có cơ chế quản trị". Điều đó không đúng. Biên nhận là nền tảng. Quản trị là hệ thống bạn xây dựng bên trên nền tảng đó.

## Gắn chữ ký của người phê duyệt với chính xác hành động

Điểm 3 ở trên đáng được trình bày thành một phần riêng: biên nhận hành động nói rằng "khóa này đã ký nội dung này", chứ không bao giờ nói rằng "con người đã cho phép việc này". Với các hành động rủi ro cao (hoàn tiền, xóa dữ liệu, chuyển khoản), một chữ ký phê duyệt riêng có thể gắn với chính xác hành động đó. Việc liên kết khóa đó với một con người và xác minh sự hiện diện của con người vẫn là những trách nhiệm riêng.

Sổ tay tiếp nối `code_samples/human-authorization-receipts.ipynb` bổ sung loại biên nhận thứ hai, `human.approval.v1`, với cùng cấu trúc phong bì như các biên nhận trong bài học (một tải trọng có kiểu được ký bằng Ed25519 trên các byte JCS chuẩn tắc, với đối tượng `signature` nằm ngoài các byte được ký). Khóa của người phê duyệt ký **hành động chuẩn tắc đầy đủ và giá trị băm của hành động đó**; khóa của tác tử ký một tuyên bố mang **cùng giá trị băm của hành động** và một `parent_approval_ref`, `receipt_hash` của lần phê duyệt, theo cùng quy ước với `previous_receipt_hash` trong chuỗi bạn đã tạo ở trên. Một `verify_chain` xử lý cả hai tạo tác bằng **các danh mục khóa được ghim riêng biệt** (khóa người phê duyệt và khóa tác tử), nên đường dẫn mã được dùng chung nhưng các bên có thẩm quyền thì không bao giờ được dùng chung.

Nếu diễn đạt cẩn thận, thuộc tính mà cách này mang lại là: *khóa người phê duyệt đã ghim đã ký chính xác
hành động này, và khóa của tác tử sau đó đã ký một tuyên bố mang cùng giá trị băm của hành động.*
Đây là bằng chứng hữu ích, nhưng tự nó không chứng minh rằng hành động đã được thực thi. Để
kiểm soát việc thực thi, phê duyệt chính xác đó cũng phải được dành riêng và sử dụng đúng một lần tại
ranh giới bên thực thi thực tế; các kết quả không xác định từ nhà cung cấp phải tiếp tục được coi là không xác định thay vì
mù quáng thử lại. Các fixture từ chối của sổ tay kiểm tra lớp chuỗi biên nhận:

- giả mạo, deputy bị nhầm lẫn, khóa giả ở cả hai phía và đầu vào sai định dạng;
- **thẩm quyền đã lỗi thời**: chữ ký vẫn xác minh thành công nhưng vẫn bị từ chối vì phiên bản chính sách đã thay đổi, khóa của người phê duyệt đã bị loại khỏi danh mục đã ghim hoặc phê duyệt đã hết hạn trước thời điểm xác minh được cung cấp;
- **thay thế giá trị băm**: biên nhận hành động được ký hợp lệ nhưng trỏ đến một phê duyệt *có thật* ràng buộc với một hành động chuẩn tắc *khác*.

Mỗi trường hợp lỗi đều bị từ chối với một lý do riêng biệt, để kiểm toán viên đọc lý do từ chối có thể phân biệt được liệu thẩm quyền đã lỗi thời hay hành động được tuyên bố đã thay đổi. Việc xác minh chỉ đọc và có thể lặp lại: nó không sử dụng phê duyệt hoặc gọi nhà cung cấp. Một bên thực thi riêng cần cơ chế chống phát lại bền vững, nguyên tử và các kết quả thành công, thất bại, không xác định rõ ràng. Biên nhận phê duyệt của con người là một cách kết hợp mang tính giáo dục do bài học này định nghĩa, không phải là loại biên nhận được `draft-farley-acta-signed-receipts` định nghĩa.

## Tài liệu tham khảo cho môi trường sản xuất

Mã Python trong bài học này được cố ý giữ ở mức tối giản để bạn có thể đọc từng dòng và hiểu chính xác điều gì đang diễn ra. Trong môi trường sản xuất, bạn có hai lựa chọn:

1. **Xây dựng trực tiếp trên các nguyên hàm mật mã.** 50 dòng bạn đã thấy ở trên đủ dùng cho nhiều trường hợp. PyNaCl (Ed25519) và gói `jcs` (JSON chuẩn tắc) là các thư viện được bảo trì tốt và đã được kiểm toán.

2. **Sử dụng thư viện biên nhận dành cho môi trường sản xuất.** Một số dự án mã nguồn mở triển khai cùng một mẫu với các tính năng bổ sung (xoay vòng khóa, xác minh hàng loạt, phân phối JWK Set, tích hợp với các công cụ chính sách):
   - Quy trình ký sử dụng các quy ước JCS và phạm vi chữ ký trong một Bản nháp Internet IETF độc lập ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), bản sửa đổi 02). Biên nhận giáo dục dạng phẳng trong bài học này khác với phong bì `{payload, signature}` của bản nháp và không được giới thiệu là một triển khai tuân thủ. Bản nháp công bố một bộ kiểm thử tuân thủ dùng chung ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) cho các triển khai nhắm đến định dạng dữ liệu trên đường truyền của bản nháp.
   - Microsoft Agent Governance Toolkit kết hợp biên nhận với các quyết định chính sách dựa trên Cedar; xem Hướng dẫn 33 trong kho lưu trữ đó để biết ví dụ đầu cuối.
   - Các gói `protect-mcp` (npm) và `@veritasacta/verify` (npm) cung cấp một triển khai dựa trên Node.js để ký biên nhận và xác minh ngoại tuyến, nhằm bọc bất kỳ máy chủ MCP nào bằng dấu vết kiểm toán chống giả mạo; bao gồm quy trình chờ đồng ký, trong đó một hành động bị tạm dừng sẽ phát ra biên nhận phê duyệt gắn với digest của hành động (được hỗ trợ bởi WebAuthn trong quy trình trên máy tính), cùng mẫu biên nhận phê duyệt như trong sổ tay về ủy quyền của con người ở trên.
   - SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) cung cấp cùng mẫu ký Ed25519 + JCS bằng Python với các tích hợp LangChain và CrewAI, bao gồm các vectơ kiểm thử xác thực chéo đã công bố và bản ánh xạ tuân thủ được đóng góp thông qua [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** cung cấp một lớp thực thi chính xác cho từng hành động bổ trợ: biên nhận phê duyệt có thể xác minh ngoại tuyến, thẩm quyền WebAuthn hoặc số đại biểu được ghim, tiêu thụ một lần tại ranh giới bộ thực thi và đường xử lý kết quả bất định được nêu rõ. Các bộ điều hợp khung của giao thức xem biên nhận là bằng chứng cần thiết, chứ không phải bằng chứng rằng một hiệu ứng bên ngoài đã xảy ra.

Quyết định tự xây dựng hay dùng thư viện tương tự như quyết định tự viết thư viện JWT hay dùng thư viện đã được kiểm thử: cả hai đều hợp lý; thư viện giúp tiết kiệm thời gian và giảm phạm vi cần kiểm toán; cách tiếp cận từ đầu buộc bạn phải hiểu từng nguyên hàm. Bài học này hướng dẫn cách làm từ đầu để bạn có nền tảng cho cả hai lựa chọn.

## Kiểm tra kiến thức

Hãy kiểm tra mức độ hiểu bài trước khi chuyển sang bài thực hành.

**1. Biên nhận được ký bằng khóa riêng Ed25519 của tác tử. Kiểm toán viên chỉ có khóa công khai. Kiểm toán viên có thể xác minh biên nhận ngoại tuyến không?**

<details>
<summary>Đáp án</summary>

Có, việc xác minh mật mã chỉ cần khóa công khai và các byte đã ký. Kiểm toán viên
vẫn phải tự lấy và ghim khóa công khai được chấp nhận, độc lập với biên nhận.
Sau khi thiết lập cấu hình tin cậy đó, không cần gọi mạng.
</details>

**2. Kẻ tấn công sửa trường `policy_id` của biên nhận để tuyên bố rằng biên nhận được chi phối bởi một chính sách dễ dãi hơn. Chữ ký được tạo trên payload gốc. Điều gì xảy ra trong quá trình xác minh?**

<details>
<summary>Đáp án</summary>

Việc xác minh thất bại. Chữ ký được tính trên các byte chuẩn tắc của payload gốc; sửa đổi bất kỳ trường nào trong payload đều làm thay đổi các byte đó, khiến chữ ký không hợp lệ. Kẻ tấn công cần khóa riêng để tạo chữ ký hợp lệ mới, nhưng họ không có khóa đó.
</details>

**3. Tại sao biên nhận bao gồm `tool_args_hash` và `result_hash` thay vì các đối số và kết quả thô?**

<details>
<summary>Đáp án</summary>

Có hai lý do. Thứ nhất, có thể cần lưu trữ hoặc truyền biên nhận trong các môi trường mà việc làm lộ nội dung thô (thông tin nhận dạng cá nhân, dữ liệu kinh doanh) là vấn đề. Băm giúp biên nhận nhỏ gọn và giữ kín nội dung; kiểm toán viên xác minh rằng giá trị băm khớp với bản sao nội dung thực tế được lưu riêng. Thứ hai, giá trị băm có kích thước cố định; biên nhận chứa giá trị băm có kích thước giới hạn bất kể đầu vào và đầu ra lớn đến đâu.
</details>

**4. Trường `previous_receipt_hash` liên kết mỗi biên nhận với biên nhận đứng trước nó. Nếu kẻ tấn công âm thầm xóa một biên nhận ở giữa chuỗi, điều gì sẽ trở nên không hợp lệ?**

<details>
<summary>Đáp án</summary>

Mọi biên nhận xuất hiện sau biên nhận bị xóa. Các trường `previous_receipt_hash` của chúng không còn khớp với chuỗi thực tế (vì biên nhận mà chúng tham chiếu không còn tồn tại, hoặc chuỗi hiện trỏ đến một biên nhận đứng trước khác). Để che giấu việc xóa, kẻ tấn công phải ký lại mọi biên nhận sau đó, việc này đòi hỏi khóa riêng của bên phát hành. Chữ ký lại bằng bất kỳ khóa nào khác sẽ không vượt qua kiểm tra bằng khóa của bên phát hành.
</details>

**5. Biên nhận được xác minh thành công. Điều đó có chứng minh rằng hành động của tác tử là đúng, hợp lý hoặc tuân thủ chính sách không?**

<details>
<summary>Đáp án</summary>

Không. Khi có khóa được ghim và ngữ cảnh chuỗi, biên nhận hợp lệ chứng minh nguồn gốc chữ ký,
tính toàn vẹn nội dung và liên kết đến biên nhận đứng trước được đưa ra. Điều đó KHÔNG chứng minh rằng
hành động là đúng hoặc đã được thực thi, rằng chính sách đã được đánh giá, rằng dấu thời gian là
đáng tin cậy, hay rằng tập bản ghi là đầy đủ. Đây là ranh giới quan trọng nhất trong bài học.
</details>

## Bài thực hành

Mở `code_samples/18-signed-receipts.ipynb` và hoàn thành cả bốn phần:

1. **Phần 1**: Ký biên nhận đầu tiên và xác minh biên nhận đó.
2. **Phần 2**: Giả mạo biên nhận và quan sát quá trình xác minh thất bại.
3. **Phần 3**: Tạo chuỗi gồm ba biên nhận và xác minh tính toàn vẹn của chuỗi.
4. **Phần 4**: Áp dụng mẫu này cho một tác tử được xây dựng bằng Microsoft Agent Framework: bọc một lệnh gọi công cụ bằng thao tác ký biên nhận, sau đó xác minh biên nhận một cách độc lập.

**Thử thách mở rộng 1:** mở rộng lược đồ biên nhận bằng một trường bổ sung do bạn tự chọn (ví dụ: ID yêu cầu để truy vết), cập nhật logic ký chuẩn tắc để đưa trường đó vào, rồi xác nhận rằng biên nhận vẫn có thể được tuần tự hóa và giải tuần tự hóa qua bước xác minh. Sau đó sửa đổi trường này sau khi ký và xác nhận rằng việc xác minh thất bại. Bài tập này buộc bạn hiểu cách mỗi byte trong mã hóa chuẩn tắc góp phần tạo nên chữ ký.

**Thử thách mở rộng 2:** băm SHA-256 hai biên nhận của bạn cùng nhau (nối các byte chuẩn tắc của chúng theo một thứ tự xác định) và nhúng digest thu được thành một trường mới trên biên nhận thứ ba trước khi ký biên nhận đó. Xác minh rằng cả ba biên nhận vẫn có thể được tuần tự hóa và giải tuần tự hóa. Bạn vừa xây dựng một bằng chứng bao hàm một bước: bất kỳ ai nắm giữ biên nhận thứ ba đều có thể chứng minh rằng hai biên nhận đầu đã tồn tại vào thời điểm biên nhận thứ ba được ký mà không cần tiết lộ nội dung của chúng. Đây là mẫu mà các biên nhận tiết lộ có chọn lọc sử dụng ở quy mô lớn (cam kết Merkle, RFC 6962).

## Kết luận

Biên nhận mật mã cung cấp cho tác tử AI một dấu vết kiểm toán có các đặc điểm:

- **Có thể xác minh độc lập dựa trên độ tin cậy đã ghim**: một bên có khóa công khai được chấp nhận và các byte đã ký có thể xác minh mà không phụ thuộc vào dịch vụ.
- **Có thể phát hiện giả mạo**: mọi sửa đổi đều làm chữ ký mất hiệu lực.
- **Có tính di động**: biên nhận là một tệp JSON nhỏ; có thể lưu trữ, truyền đi và xác minh ở bất kỳ đâu.
- **Phù hợp với tiêu chuẩn**: được xây dựng trên Ed25519 (RFC 8032), JCS (RFC 8785) và SHA-256, đều là các nguyên hàm được triển khai rộng rãi.

Chúng không thay thế cho việc xác thực đầu vào, thực thi chính sách, kiểm soát tiếp nhận của bộ thực thi,
bằng chứng kết quả, kiểm soát tính đầy đủ hoặc hạ tầng danh tính. Chúng là nền tảng
cho các lớp đó. Trong quy trình làm việc được quản lý hoặc giữa nhiều tổ chức, biên nhận giúp các tuyên bố cụ thể
của bên phát hành có thể được kiểm tra độc lập theo cấu hình tin cậy riêng của kiểm toán viên.

Điều quan trọng nhất cần nhớ: biên nhận chứng minh rằng một khóa cụ thể đã ký
nội dung cụ thể. Dấu thời gian đi kèm chỉ là lời xác nhận của bên ký, trừ khi được chứng thực thời gian riêng. Biên nhận
không chứng minh nội dung của nó là đúng, một hành động đã được thực thi hay
tập bản ghi là đầy đủ. Hãy luôn phân biệt rõ những điều này.

## Danh sách kiểm tra triển khai sản xuất

Khi bạn sẵn sàng chuyển từ bài học này sang triển khai các tác tử ký biên nhận trong môi trường thực tế:

- [ ] **Đưa khóa ký ra khỏi máy tính xách tay của nhà phát triển.** Sử dụng Azure Key Vault, AWS KMS hoặc mô-đun bảo mật phần cứng. Khóa riêng dùng để ký biên nhận tuyệt đối không được lưu trong hệ thống quản lý mã nguồn hoặc dưới dạng văn bản thuần trên các máy chạy ứng dụng.
- [ ] **Thiết lập độ tin cậy cho khóa xác minh.** Công bố khóa thông qua JWK Set hoặc một sổ đăng ký, sau đó yêu cầu các bên dựa vào khóa ghim riêng danh tính bên phát hành, bộ khóa và chính sách xoay vòng được chấp nhận, bên ngoài từng biên nhận. Chỉ có khóa nội tuyến không đủ làm điểm neo tin cậy.
- [ ] **Neo chuỗi ra bên ngoài.** Định kỳ ghi giá trị băm đầu chuỗi mới nhất vào nhật ký minh bạch (Sigstore Rekor, cơ quan đóng dấu thời gian RFC 3161 hoặc hệ thống nội bộ thứ hai) để bên ngoài có thể xác nhận rằng “chuỗi này đã tồn tại vào thời điểm này”.
- [ ] **Lưu trữ biên nhận theo cách bất biến.** Kho lưu trữ đối tượng chỉ cho phép ghi nối tiếp (Azure Storage với chính sách bất biến, AWS S3 Object Lock) ngăn người nội bộ viết lại lịch sử ở lớp lưu trữ.
- [ ] **Quyết định thời hạn lưu trữ.** Nhiều chế độ tuân thủ yêu cầu lưu trữ trong nhiều năm. Hãy lập kế hoạch cho mức tăng trưởng của biên nhận (mỗi biên nhận khoảng 500 byte; một tác tử thực hiện 10K lệnh gọi mỗi ngày tạo ra khoảng 1,8 GB mỗi năm).
- [ ] **Ghi lại những gì biên nhận không bao quát.** Biên nhận chứng minh nguồn gốc, tính toàn vẹn và thứ tự. Tài liệu vận hành của bạn nên liệt kê rõ những kiểm soát bổ sung nào (xác thực đầu vào, thực thi chính sách, giới hạn tốc độ, hạ tầng danh tính) được áp dụng song song với biên nhận trong cấu trúc quản trị của bạn.

### Bạn còn câu hỏi nào về việc bảo vệ tác tử AI?

Tham gia [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về Tác tử AI.

## Mở rộng nội dung bài học này

Bài học này đề cập đến việc ký biên nhận đơn lẻ và các chuỗi liên kết bằng giá trị băm. Những nguyên hàm tương tự có thể kết hợp thành một số mẫu nâng cao hơn mà bạn có thể gặp khi cấu trúc quản trị của mình trưởng thành:

- **Tiết lộ có chọn lọc.** Khi các trường của biên nhận được cam kết độc lập (cây Merkle theo kiểu RFC 6962), bạn có thể tiết lộ các trường cụ thể cho từng kiểm toán viên và chứng minh rằng các trường còn lại không thay đổi mà không cần phơi bày chúng. Hữu ích khi cùng một biên nhận cần đáp ứng cả yêu cầu kiểm toán toàn diện (đòi hỏi tính đầy đủ) lẫn các quy định giảm thiểu dữ liệu như GDPR (muốn kiểm toán viên chỉ xem những gì cần thiết).
- **Thu hồi biên nhận.** Nếu khóa ký bị xâm phạm, bạn cần có cách đánh dấu mọi biên nhận được ký bằng khóa đó là không đáng tin cậy kể từ một thời điểm trở đi. Các mẫu tiêu chuẩn gồm: khóa ký có thời hạn ngắn cùng danh sách thu hồi được công bố, hoặc nhật ký minh bạch có các mục thu hồi.
- **Biên nhận song phương / chữ ký tách đôi.** Một số triển khai chia payload đã ký thành hai phần tiền thực thi (`authorization_*`) và hậu thực thi (`result_*`), mỗi phần có chữ ký riêng; hữu ích khi quyết định ủy quyền và kết quả quan sát được tạo ra bởi các tác nhân khác nhau hoặc vào các thời điểm khác nhau. Mẫu này có thể bổ sung vào định dạng biên nhận được dạy trong bài học này.
- **Kết hợp payload.** Biên nhận niêm phong bất kỳ byte nào bạn đặt trong `result_hash`. Payload trong thực tế thường phong phú hơn kết quả của một lệnh gọi công cụ đơn lẻ: suy luận trước quyết định (dự đoán của mô hình, các phương án được cân nhắc, bằng chứng và mức độ đầy đủ của bằng chứng, trạng thái rủi ro, chuỗi trách nhiệm giải trình, kết quả cổng kiểm soát) đều có thể nằm trong payload và được niêm phong bằng một biên nhận duy nhất. Cách này giữ định dạng biên nhận ở mức tối giản, đồng thời cho phép các lược đồ payload phát triển theo từng lĩnh vực.
- **Tuân thủ chéo giữa các triển khai.** Nhiều triển khai độc lập cùng định dạng biên nhận (Python, TypeScript, Rust, Go) xác minh chéo dựa trên các vectơ kiểm thử dùng chung. Nếu tự xây dựng triển khai, việc xác thực bằng các vectơ đã công bố sẽ xác nhận khả năng tương thích trên đường truyền.
- **Chuyển đổi hậu lượng tử.** Ed25519 hiện được triển khai rộng rãi nhưng không có khả năng chống lượng tử. Chỉ gắn nhãn `alg` không có nghĩa là đã chuyển đổi: một hồ sơ phải xác định cách mã hóa khóa ML-DSA, các byte ký chuẩn tắc, quy trình xác minh, chính sách của bên dựa vào khóa, khả năng chống hạ cấp và ngữ nghĩa chuyển đổi. Hãy lập kế hoạch và kiểm thử quá trình chuyển đổi chữ ký kép dựa trên các vectơ dùng chung trước khi đưa ra tuyên bố về khả năng tương thích.

## Tài nguyên bổ sung

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Bản nháp Internet IETF: Biên nhận quyết định có chữ ký cho kiểm soát truy cập giữa máy với máy</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI có trách nhiệm cho Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Thuật toán chữ ký số đường cong Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Lược đồ chuẩn hóa JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Tính minh bạch của chứng chỉ</a> (cấu trúc cây Merkle được dùng trong biên nhận tiết lộ có chọn lọc)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Hướng dẫn 33: Biên nhận quyết định có thể xác minh ngoại tuyến</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Các vectơ kiểm thử tuân thủ chéo giữa các triển khai</a> cho định dạng biên nhận được dùng trong bài học này (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Tài liệu PyNaCl</a> (Ed25519 trong Python)

## Bài học trước

[Tạo các tác nhân AI cục bộ](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->