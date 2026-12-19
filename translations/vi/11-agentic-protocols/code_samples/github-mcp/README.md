# Ví dụ về GitHub MCP Server

## Mô tả

Đây là bản demo được tạo cho Hackathon AI Agents do Microsoft Reactor tổ chức.

Công cụ này được dùng để đề xuất các dự án hackathon dựa trên kho lưu trữ GitHub của người dùng.
Việc này được thực hiện bằng cách:

1. **Tác tử GitHub** - Sử dụng GitHub MCP Server để truy xuất các kho lưu trữ và thông tin về những kho lưu trữ đó.
2. **Tác tử Hackathon** - Nhận dữ liệu từ Tác tử GitHub và đề xuất các ý tưởng dự án hackathon sáng tạo dựa trên các dự án, ngôn ngữ người dùng sử dụng và các chủ đề của hackathon AI Agents.
3. **Tác tử Sự kiện** - Dựa trên đề xuất của tác tử Hackathon, tác tử Sự kiện sẽ đề xuất các sự kiện phù hợp thuộc chuỗi AI Agent Hackathon.
## Chạy mã 

### Cài đặt các phần phụ thuộc

Giao diện Chainlit tùy chọn này sử dụng tích hợp MCP tích hợp sẵn của Chainlit. Chainlit
2.12.0 hiện yêu cầu `mcp<2`, trong khi các ví dụ MCP khác trong khóa học sử dụng
MCP SDK 2.3.0. Hãy giữ bản demo này trong môi trường ảo riêng:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Biến môi trường

Bản demo này sử dụng Microsoft Agent Framework, Azure OpenAI Service, GitHub MCP Server và Azure AI Search.

Đảm bảo bạn đã thiết lập các biến môi trường phù hợp để sử dụng những công cụ này:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Chạy Chainlit Server

Để kết nối với máy chủ MCP, bản demo này sử dụng Chainlit làm giao diện trò chuyện. 

Để chạy máy chủ, hãy sử dụng lệnh sau trong terminal:

```bash
chainlit run app.py -w
```

Thao tác này sẽ khởi chạy Chainlit server tại `localhost:8000` đồng thời điền vào Chỉ mục Azure AI Search của bạn `event-descriptions.md` nội dung. 

## Kết nối với MCP Server

Để kết nối với GitHub MCP Server, hãy chọn biểu tượng "phích cắm" bên dưới hộp trò chuyện "Nhập tin nhắn của bạn tại đây..":

![Kết nối MCP](../../../../../translated_images/vi/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Tại đó, bạn có thể nhấp vào "Connect an MCP" để thêm lệnh kết nối với GitHub MCP Server:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Hãy thay thế "[YOUR PERSONAL ACCESS TOKEN]" bằng Mã thông báo truy cập cá nhân thực tế của bạn. 

Sau khi kết nối, bạn sẽ thấy (1) bên cạnh biểu tượng phích cắm để xác nhận rằng kết nối đã được thiết lập. Nếu không, hãy thử khởi động lại Chainlit server bằng `chainlit run app.py -w`.

## Sử dụng bản demo 

Để bắt đầu quy trình làm việc của tác tử nhằm đề xuất các dự án hackathon, bạn có thể nhập một tin nhắn như: 

"Đề xuất các dự án hackathon cho người dùng GitHub koreyspace"

Tác tử Bộ định tuyến sẽ phân tích yêu cầu của bạn và xác định tổ hợp tác tử nào (GitHub, Hackathon và Sự kiện) phù hợp nhất để xử lý truy vấn của bạn. Các tác tử phối hợp với nhau để đưa ra những đề xuất toàn diện dựa trên phân tích kho lưu trữ GitHub, lên ý tưởng dự án và các sự kiện công nghệ phù hợp.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->