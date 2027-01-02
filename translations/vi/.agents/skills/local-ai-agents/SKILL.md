---
name: local-ai-agents
license: MIT
---
# Tạo tác tử AI cục bộ với Foundry Local và Qwen

> Kỹ năng đi kèm cho [Bài học 17 – Tạo tác tử AI cục bộ](../../../17-creating-local-ai-agents/README.md).
> Dùng kỹ năng này để giúp người học xây dựng một tác tử có khả năng suy luận, gọi công cụ và tìm kiếm
> tài liệu hoàn toàn trên máy của họ — không suy luận trên đám mây. Mọi
> đề xuất đều phải dựa trên nội dung bài học và sổ tay có thể chạy được.

## Điều kiện kích hoạt

Kích hoạt kỹ năng này khi người học muốn:
- Chạy một tác tử **hoàn toàn trên thiết bị** vì lý do riêng tư, chi phí hoặc cần hoạt động ngoại tuyến.
- Phục vụ mô hình cục bộ bằng **Foundry Local** và kết nối qua điểm cuối tương thích với OpenAI.
- Dùng mô hình **Qwen hỗ trợ gọi hàm** để thực hiện các lệnh gọi công cụ cục bộ đáng tin cậy.
- Thêm **RAG cục bộ** (Chroma) hoặc một máy chủ **MCP cục bộ**.
- Thiết kế một chiến lược định tuyến **lai** cục bộ/và đám mây.

## Mô hình tư duy cốt lõi

SLM đánh đổi độ bao quát để có quyền riêng tư, giảm chi phí và hoạt động ngoại tuyến. Chiến lược thành công là
chiến lược: **để SLM điều phối, còn các công cụ đảm nhận phần việc nặng.** Mô hình
không cần *biết* toàn bộ cơ sở mã — mà cần biết khi nào nên gọi
`read_file` và `search_docs`. Điều đó phù hợp với thế mạnh của SLM (các quyết định có phạm vi giới hạn
như chọn công cụ) và tránh điểm yếu của nó (kiến thức rộng, suy luận nhiều bước dài
suy luận).

## Vì sao chọn những thành phần cụ thể này

- **Foundry Local** cung cấp một **điểm cuối HTTP tương thích với OpenAI**, để mã tác tử trên đám mây có thể chuyển đổi chỉ bằng cách thay đổi `base_url` (và dùng khóa API cục bộ giả). Công cụ cũng tự động chọn cấu hình bản dựng tốt nhất (CPU/GPU/NPU) cho máy tính.
- **Qwen** Các mô hình được huấn luyện để gọi hàm và nhất quán tạo ra các lệnh gọi công cụ đúng định dạng — đây chính là yếu tố biến một mô hình *trò chuyện* cục bộ thành một tác tử *cục bộ*.
- **Chroma** chạy trong cùng tiến trình và lưu các vector trên đĩa, nhờ đó toàn bộ quy trình RAG (nhúng → lưu trữ → truy xuất → suy luận) đều diễn ra cục bộ.
- **MCP** là một giao thức truyền tải, không phải dịch vụ đám mây: máy chủ MCP có thể chạy cục bộ qua `stdio`.

## Các bước thiết lập thiết yếu

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM là mức tối thiểu thực tế; GPU hoặc/NPU sẽ hữu ích nhưng không bắt buộc.

## Các mẫu hình chính cần tái tạo

Hướng người học đến sổ tay
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Công cụ trong môi trường cô lập**: mọi công cụ thao tác với tệp đều phân giải đường dẫn và từ chối mọi đường dẫn nằm ngoài một thư mục gốc dự án duy nhất — ngay cả khi chạy cục bộ, công cụ vẫn có quyền hạn của người dùng.
- **Vòng lặp gọi công cụ**: đăng ký công cụ bằng lược đồ tools của OpenAI, thực thi cục bộ các công cụ được yêu cầu, gửi kết quả lại, rồi lặp lại cho đến khi có câu trả lời cuối cùng.
- **RAG cục bộ**: thêm tài liệu vào một bộ sưu tập Chroma; `search_docs` trả về các đoạn đứng đầu theo k.
- **MCP cục bộ**: kết nối với máy chủ cục bộ qua `stdio`; giới hạn phạm vi trong một thư mục dự án và xác thực đầu ra của máy chủ.

## Định tuyến lai (cục bộ là một trong các mô hình)

| Tình huống | Chạy ở đâu |
|-----------|---------------|
| Dữ liệu nhạy cảm / ngoại tuyến | SLM cục bộ |
| Tác vụ đơn giản, có phạm vi giới hạn | SLM cục bộ (rẻ, nhanh) |
| Suy luận nhiều bước khó trên dữ liệu không nhạy cảm | Mô hình đám mây |
| Sự cố đám mây | SLM cục bộ (suy giảm một cách ổn định) |

Điều này tương tự ý tưởng định tuyến mô hình trong Bài học 16, với máy trạm là một
trong các tuyến. Ưu tiên thiết kế có thể chuyển về cục bộ để tác tử suy giảm về
chất lượng thay vì ngừng hoạt động hoàn toàn.

## Các rào chắn cho trợ lý

- Giới hạn mọi thao tác/của công cụ với tệp trong một thư mục dự án được cô lập.
- Không gửi mã hoặc dữ liệu lên đám mây khi mục tiêu người học nêu ra là quyền riêng tư/và hoạt động ngoại tuyến — hãy giữ toàn bộ quy trình ở cục bộ.
- Đặt kỳ vọng thực tế về chất lượng SLM; hãy dựa vào công cụ và RAG thay vì kiến thức ghi nhớ của mô hình.
- Lưu ý rằng Bài học 17 **không có** điểm cuối Foundry Responses, vì vậy không áp dụng bước kiểm tra nhanh trên đám mây — hãy xác thực bằng cách chạy sổ tay cục bộ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->