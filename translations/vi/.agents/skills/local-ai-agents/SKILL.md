---
name: local-ai-agents
license: MIT
---
# Tạo tác nhân AI cục bộ với Foundry Local và Qwen

> Kỹ năng đi kèm cho [Bài học 17 – Tạo tác nhân AI cục bộ](../../../17-creating-local-ai-agents/README.md).
> Sử dụng nó để giúp người học xây dựng một tác nhân có khả năng suy luận, gọi công cụ và tìm kiếm
> tài liệu hoàn toàn trên máy của họ — không sử dụng suy luận đám mây. Mọi
> đề xuất đều dựa trên nội dung bài học và sổ tay có thể chạy.

## Kích hoạt

Kích hoạt kỹ năng này khi người học muốn:
- Chạy tác nhân **hoàn toàn trên thiết bị** vì lý do bảo mật, chi phí hoặc ngoại tuyến.
- Phục vụ mô hình cục bộ với **Foundry Local** và kết nối qua điểm cuối tương thích OpenAI.
- Sử dụng mô hình **gọi hàm Qwen** để vận hành các cuộc gọi công cụ cục bộ một cách đáng tin cậy.
- Thêm **RAG cục bộ** (Chroma) hoặc **máy chủ MCP cục bộ**.
- Thiết kế chiến lược định tuyến **lai** giữa cục bộ/đám mây.

## Mô hình tư duy cốt lõi

Một SLM đánh đổi độ rộng kiến thức lấy bảo mật, chi phí và vận hành ngoại tuyến. Chiến lược thắng cuộc:
**để SLM điều phối và để công cụ làm phần lớn công việc nặng nhọc.** Mô hình
không cần *biết* toàn bộ codebase — nó chỉ cần biết khi nào gọi
`read_file` và `search_docs`. Điều này phát huy thế mạnh của SLM (quyết định có phạm vi
như việc lựa chọn công cụ) và tránh điểm yếu của nó (kiến thức rộng, suy luận đa bước nhiều lớp).


## Tại sao lại dùng những thành phần cụ thể này

- **Foundry Local** cung cấp một **điểm cuối HTTP tương thích OpenAI**, vì vậy code tác nhân đám mây chỉ cần thay đổi `base_url` (và dùng khóa API giả cục bộ). Nó cũng tự động chọn bản build tốt nhất (CPU/GPU/NPU) cho máy.
- Các mô hình **Qwen** được huấn luyện để gọi hàm và luôn phát ra cuộc gọi công cụ đúng định dạng — điều này biến một mô hình *chat* cục bộ thành một *tác nhân* cục bộ.
- **Chroma** chạy trong tiến trình và lưu trữ vector lên đĩa, nên toàn bộ pipeline RAG (embed → lưu trữ → truy vấn → suy luận) được giữ cục bộ.
- **MCP** là giao thức vận chuyển, không phải dịch vụ đám mây: máy chủ MCP có thể chạy cục bộ qua `stdio`.

## Các phần thiết lập cần thiết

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

~8 GB RAM là mức tối thiểu thực tế; một GPU/NPU sẽ tốt nhưng không bắt buộc.

## Các mẫu chính để tái tạo

Hướng người học tới sổ tay
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Công cụ trong môi trường riêng biệt**: mỗi công cụ xử lý file giải quyết đường dẫn và từ chối mọi thứ ngoài một thư mục dự án duy nhất — ngay cả khi cục bộ, một công cụ chạy với quyền người dùng.
- **Vòng lặp gọi công cụ**: đăng ký công cụ theo schema công cụ OpenAI, thực thi công cụ yêu cầu cục bộ, trả kết quả lại, lặp lại cho tới khi có câu trả lời cuối cùng.
- **RAG cục bộ**: chèn tài liệu vào bộ sưu tập Chroma; `search_docs` trả về các đoạn top-k.
- **MCP cục bộ**: kết nối với máy chủ cục bộ qua `stdio`; giới hạn phạm vi trong thư mục dự án và xác thực kết quả đầu ra.

## Định tuyến lai (cục bộ là một trong các mô hình)

| Tình huống | Nơi vận hành |
|-----------|---------------|
| Dữ liệu nhạy cảm / ngoại tuyến | SLM cục bộ |
| Nhiệm vụ đơn giản, phạm vi hạn chế | SLM cục bộ (rẻ, nhanh) |
| Suy luận đa bước khó trên dữ liệu không nhạy cảm | Mô hình đám mây |
| Mất kết nối đám mây | SLM cục bộ (giảm chất lượng dần dần) |

Điều này phản ánh ý tưởng định tuyến mô hình từ Bài 16, với máy trạm là một trong các tuyến đường. Ưu tiên các thiết kế có thể quay về cục bộ để tác nhân giảm chất lượng
dần thay vì thất bại hoàn toàn.


## Các biện pháp bảo vệ cho trợ lý

- Giữ mọi thao tác file/công cụ trong phạm vi thư mục dự án riêng biệt.
- Không gửi code hay dữ liệu lên đám mây khi mục tiêu của người học là bảo mật/ngoại tuyến — giữ toàn bộ pipeline cục bộ.
- Đặt kỳ vọng thực tế về chất lượng SLM; dựa vào công cụ và RAG hơn là kiến thức đã nhớ của mô hình.
- Lưu ý rằng Bài 17 **không có** điểm cuối Foundry Responses, nên thao tác kiểm thử đám mây không áp dụng — xác thực bằng cách chạy sổ tay cục bộ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->