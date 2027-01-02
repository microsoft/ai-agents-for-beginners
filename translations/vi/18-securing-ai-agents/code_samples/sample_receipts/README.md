# Các tệp biên nhận mẫu

Bốn tệp biên nhận được tạo sẵn để kiểm tra mà không cần chạy notebook.

| Tệp | Nội dung |
|---|---|
| `01_valid_receipt.json` | Một biên nhận hợp lệ có chữ ký cho `lookup_flights` lệnh gọi công cụ. Việc xác minh trả về True. |
| `02_tampered_receipt.json` | Cùng biên nhận đó nhưng có một trường bị sửa đổi sau khi ký. Việc xác minh trả về False. |
| `03_chain_three_receipts.json` | Chuỗi gồm ba biên nhận hợp lệ (tìm kiếm, giữ chỗ, đặt chỗ) với `previous_receipt_hash` mỗi biên nhận liên kết đến biên nhận trước đó. |
| `04_resigned_receipt.json` | Cùng biên nhận đó bị can thiệp rồi được kẻ tấn công ký lại, trong đó khóa công khai của chính kẻ tấn công được nhúng vào. Xác minh thành công bằng khóa bên trong biên nhận. Thất bại khi dùng khóa của bên phát hành. |

Các tệp mẫu ký trực tiếp các byte JCS chuẩn tắc của tải trọng bằng Ed25519.
SHA-256 vẫn được dùng cho các giá trị băm nội dung và liên kết chuỗi biên nhận, chứ không phải
để băm trước thêm một lần trước khi ký.

## Xác minh các mẫu

Trong `18-signed-receipts.ipynb`, hãy chạy Setup và các Phần từ 1 đến 3 trước.
Phần 3 định nghĩa `verify_chain`; chỉ Phần 1 và Phần 2 thì chưa đủ.
Sau đó chạy khối sau trong một ô mới, với thư mục làm việc của notebook
được đặt thành `18-securing-ai-agents/code_samples`. Các đường dẫn đến tệp mẫu bên dưới là đường dẫn tương đối
so với thư mục đó.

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

### Kiểm tra ví dụ mà không cần Jupyter

Từ thư mục gốc của kho lưu trữ, cài đặt các thư viện phụ thuộc của bài học rồi chạy:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Các bài kiểm tra này thực thi những ví dụ Python trong notebook và chính xác khối README
ở trên. Chúng cũng kiểm tra rằng bộ xác minh từ chối các khóa bị can thiệp và chưa được ghim.
Các bài kiểm tra bỏ qua ô `%pip` thiết lập vì các thư viện phụ thuộc
được cài đặt riêng. Chúng không thay đổi notebook hay các tệp mẫu.

## Cách tạo các tệp này

Các tệp mẫu sử dụng cùng đường dẫn mã như notebook, với một khóa ký cố định
và các dấu thời gian cố định để đảm bảo khả năng tái tạo byte chính xác. Để tạo lại:

```bash
python3 generate_fixtures.py
```

(Tập lệnh nằm tại `generate_fixtures.py` trong thư mục này.)

`../test_signed_receipts.py` tự động kiểm tra tất cả những điều này: chạy mã trong
notebook, xác minh bốn tệp mẫu này bằng
`verify_receipt` và `verify_chain`, đồng thời xác nhận rằng việc tạo lại các
tệp mẫu cho ra byte giống hệt nhau. Từ `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Những điều học viên hiểu được khi kiểm tra JSON thô

Đọc định dạng biên nhận thô giúp hình thành trực giác mà các ô trong notebook
không phải lúc nào cũng mang lại. Học viên xem lướt JSON thường nhận thấy:

1. Chữ ký là một chuỗi base64url không thể đọc được, nhưng mọi trường khác đều là JSON
   dễ đọc. Chữ ký không mã hóa nội dung; nó xác nhận tính xác thực của nội dung.
2. Khóa `public_key` được nhúng trong biên nhận, khiến tệp trở nên
   tự chứa, nhưng không phải là khóa mà kiểm toán viên dùng để xác minh. Hãy so sánh
   `02_tampered_receipt.json` với `04_resigned_receipt.json`: cả hai đều đã bị
   thay đổi sau khi ký, nhưng tệp thứ hai được kẻ tấn công ký lại bằng
   khóa của chính kẻ đó, nên việc xác minh thành công bằng khóa đi kèm. Khóa được nhúng
   cho biết tệp nhất quán về mặt nội bộ. Chỉ một khóa lấy từ
   nguồn khác mới cho biết ai đã phát hành tệp.
3. Sửa một ký tự duy nhất trong bất kỳ trường nào nằm ngoài `signature`, rồi
   so sánh lại tệp này với `02_tampered_receipt.json`, sẽ giúp cơ chế ở cấp độ
   byte trở nên dễ hình dung.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->