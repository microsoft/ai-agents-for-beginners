---
name: testing-course-samples
---
# Kiểm thử các mẫu của khóa học

Xác thực rằng các sổ tay bài học và mẫu mã chạy được với một môi trường trực tiếp
Microsoft Foundry / Azure OpenAI. Kho lưu trữ có kèm trình chạy tại
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) mà
thực thi mọi sổ tay Python ở chế độ không giao diện và in ra ma trận ĐẠT//THẤT BẠI.

## Khi nào nên dùng
- “Xác thực tất cả sổ tay / và mẫu mã bằng gói đăng ký Azure của tôi.”
- “Kiểm tra nhanh khóa học sau khi nâng cấp gói hoặc thay đổi mô hình.”
- “Những bài học nào vẫn vượt qua / không vượt qua kiểm thử trực tiếp?”

Đừng **dùng** cái này cho GitHub Action AI Smoke Test (để xác thực *các tác nhân đã triển khai*
được lưu trữ — xem [`tests/README.md`](../../../tests/README.md)). Kỹ năng này
chạy các sổ tay trên máy cục bộ.

## Điều kiện tiên quyết (hãy kiểm tra trước)
Trước khi khởi chạy Python hoặc cài đặt các phần phụ thuộc, hãy xem xét trình chạy và
nội dung của mọi sổ tay bạn định thực thi. Dùng `-List` để xem trước nội dung lựa chọn
mà không khởi chạy Python. Không thực thi các nhánh PR chưa được xem xét hoặc bản sao đã bị can thiệp
trong môi trường có thông tin xác thực.

1. **Python 3.12+** với các phần phụ thuộc của khóa học: `python -m pip install -r requirements.txt`
   cộng với trình thực thi: `python -m pip install nbconvert ipykernel`.
2. **`.env` ở thư mục gốc của kho lưu trữ** (sao chép từ [`.env.example`](../../../../../.env.example)) có ít nhất:
   - `AZURE_AI_PROJECT_ENDPOINT` — điểm cuối dự án Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — một triển khai chưa bị phản đối sử dụng (ví dụ: `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) và `AZURE_OPENAI_DEPLOYMENT`
     cho các bài học gọi trực tiếp Azure OpenAI (Bài học 06, 02-azure-openai, 14 handoff/vòng lặp có người tham gia).
3. **`az login`** đã hoàn tất — các mẫu xác thực bằng `AzureCliCredential` (Entra ID, không cần khóa).
4. Xác minh rằng triển khai mô hình tồn tại:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Chạy quy trình xác thực
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
Quá trình thực thi sẽ dừng an toàn nếu thiếu `-TrustSelectedNotebooks` và một lựa chọn
(`-Filter`, `-Only`, hoặc `-All`). `-All` không thể kết hợp với các bộ lọc lựa chọn.
Bộ lọc là công cụ chọn tiện lợi, không phải ranh giới bảo mật; ký tự đại diện quá rộng có thể
bao gồm các sổ tay mới được thêm vào. Hãy xem xét nội dung đã chọn, không chỉ tên tệp.

Lời xác nhận về mức độ tin cậy **không phải là hộp cát**, kiểm tra chữ ký hay sự đảm bảo rằng
một sổ tay là an toàn. Mã trong sổ tay chạy với đặc quyền của người dùng và có thể truy cập
các tệp có thể đọc được (bao gồm `.env`), các biến môi trường được kế thừa, tài nguyên mạng
và thông tin xác thực Azure hiện có. Sổ tay được theo dõi trong Git hoặc cây Git sạch
không chứng minh được mức độ tin cậy. Trình chạy bị chỉnh sửa độc hại có thể tự gỡ bỏ cơ chế kiểm soát của nó.
Hãy dùng trình chạy đáng tin cậy và cơ chế cách ly được thực thi riêng, không có thông tin xác thực hoặc
các điểm gắn kết chứa dữ liệu nhạy cảm, nếu bạn cần kiểm tra hoặc thực thi mã thực sự không đáng tin cậy.

Tập lệnh ghi các bản sao đã thực thi, nhật ký cho từng sổ tay và `results.json` vào
`$env:TEMP\aiab-nbval` rồi thoát với số lượng lỗi.

Các lỗi tạm thời (giới hạn HTTP 429 của gói đăng ký dùng chung, đôi khi xảy ra sự cố
`AzureCliCredential` với mã thông báo hoặc hết thời gian chờ) sẽ được tự động thử lại
(`-Retries`, mặc định 2 lần, với `-RetryDelaySeconds` thời gian chờ tăng dần, mặc định 20). Nếu một
triển khai mô hình thường xuyên gặp lỗi 429, hãy kiểm tra hạn mức TPM GlobalStandard của gói đăng ký
TPM (`az cognitiveservices usage list -l <region>`) — tăng dung lượng của một
triển khai sẽ không giúp ích khi *hạn mức* của gói đăng ký đã cạn.

## Diễn giải kết quả
- `PASS` — sổ tay đã chạy từ đầu đến cuối mà không có lỗi ô lệnh nào.
- `FAIL` — dòng đầu tiên `*Error` / `*Exception` được hiển thị; mở tệp tương ứng
  `log_*.txt` trong thư mục đầu ra để xem toàn bộ dấu vết ngăn xếp.
- Lỗi của một sổ tay được giới hạn ở `-Timeout` (mỗi ô lệnh), vì vậy một ô lệnh
  có người tham gia bị treo sẽ hiển thị là `StdinNotImplementedError` thay vì khiến tiến trình bị treo.

## Các bài học cần thêm tài nguyên (dự kiến sẽ thất bại nếu thiếu các tài nguyên đó)
| Bài học | Yêu cầu bổ sung |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, khóa) — có đường dẫn dự phòng dùng bộ nhớ trong |
| 11 MCP / GitHub | máy chủ GitHub MCP + PAT |
| 13 bộ nhớ (cognee) | `cognee` được cấu hình với một nhà cung cấp mô hình |
| 15 browser-use | đã cài đặt trình duyệt Playwright (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 tác nhân cục bộ | thời gian chạy Foundry Local + mô hình Qwen đã tải xuống (chạy trên thiết bị, không dùng đám mây) |
| `*-dotnet-*` sổ tay | nhân .NET Interactive (bị loại trừ theo mặc định; hãy dùng `-IncludeDotnet`) |

## Báo cáo kết quả
Tóm tắt dưới dạng bảng ĐẠT//THẤT BẠI, nhóm theo bài học. Tách riêng các hồi quy thực sự
(mã/lỗi cấu hình cần khắc phục) với các thiếu sót của môi trường (thiếu Search/Foundry Local/PAT),
và dẫn chiếu `log_*.txt` cho từng lỗi thực sự.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->