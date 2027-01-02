# Hướng dẫn tích hợp MCP Server

## Điều kiện tiên quyết
- Đã cài đặt Node.js (phiên bản 14 trở lên)
- Trình quản lý gói npm
- Môi trường Python với các phần phụ thuộc cần thiết

## Các bước thiết lập

1. **Cài đặt gói MCP Server**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Khởi động MCP Server**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Máy chủ sẽ khởi động và hiển thị URL kết nối.

3. **Xác minh kết nối**
   - Tìm biểu tượng phích cắm (🔌) trong giao diện Chainlit của bạn
   - Một con số (1) sẽ xuất hiện bên cạnh biểu tượng phích cắm, cho biết kết nối đã thành công
   - Bảng điều khiển sẽ hiển thị: "GitHub plugin setup completed successfully" (cùng với các dòng trạng thái bổ sung)

## Khắc phục sự cố

### Các vấn đề thường gặp

1. **Xung đột cổng**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Giải pháp: Thay đổi cổng bằng lệnh:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Sự cố xác thực**
   - Đảm bảo thông tin xác thực GitHub được cấu hình đúng cách
   - Kiểm tra tệp .env có chứa các token cần thiết
   - Xác minh quyền truy cập API GitHub

3. **Kết nối thất bại**
   - Xác nhận máy chủ đang chạy trên cổng dự kiến
   - Kiểm tra cài đặt tường lửa
   - Xác minh môi trường Python có các gói cần thiết

## Xác minh kết nối

MCP server của bạn đã được kết nối đúng cách khi:
1. Bảng điều khiển hiển thị "GitHub plugin setup completed successfully"
2. Nhật ký kết nối hiển thị "✓ MCP Connection Status: Active"
3. Các lệnh GitHub hoạt động trong giao diện trò chuyện

## Biến môi trường

Cần có trong tệp .env của bạn:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Kiểm tra kết nối

Gửi tin nhắn kiểm tra này trong cuộc trò chuyện:
```
Show me the repositories for username: [GitHub Username]
```
Phản hồi thành công sẽ hiển thị thông tin kho lưu trữ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->