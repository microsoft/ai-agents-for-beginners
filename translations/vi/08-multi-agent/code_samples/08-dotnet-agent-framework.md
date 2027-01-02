# 🤝 Hệ thống quy trình làm việc đa tác tử cho doanh nghiệp (.NET)

## 📋 Mục tiêu học tập

Notebook này minh họa cách xây dựng các hệ thống đa tác tử cấp doanh nghiệp tinh vi bằng Microsoft Agent Framework trong .NET với Microsoft Foundry (Responses API). Bạn sẽ học cách điều phối nhiều tác tử chuyên biệt phối hợp với nhau thông qua các quy trình làm việc có cấu trúc, tận dụng các tính năng doanh nghiệp của .NET để tạo ra giải pháp sẵn sàng cho môi trường sản xuất.

**Các khả năng đa tác tử cho doanh nghiệp bạn sẽ xây dựng:**
- 👥 **Cộng tác giữa các tác tử**: Điều phối tác tử an toàn về kiểu với khả năng xác thực tại thời điểm biên dịch
- 🔄 **Điều phối quy trình làm việc**: Định nghĩa quy trình làm việc khai báo với các mẫu bất đồng bộ của .NET
- 🎭 **Chuyên môn hóa vai trò**: Tính cách và lĩnh vực chuyên môn của tác tử được định kiểu mạnh
- 🏢 **Tích hợp doanh nghiệp**: Các mẫu sẵn sàng cho môi trường sản xuất với chức năng giám sát và xử lý lỗi

## ⚙️ Điều kiện tiên quyết & Thiết lập

Các tác tử trong mẫu này chạy trong cùng tiến trình. Chúng gọi Responses API của dự án để suy luận mô hình; chúng không phải là các phiên bản tác tử được đăng ký trong Foundry. Các gói SDK được ghim phiên bản đánh dấu một số loại Responses và công cụ là thử nghiệm; các ví dụ chủ động bật rõ ràng những chẩn đoán đó.

**Môi trường phát triển:**
- .NET 10 SDK trở lên
- Visual Studio hỗ trợ .NET 10 hoặc VS Code với C# tiện ích mở rộng
- Dự án Microsoft Foundry có triển khai mô hình hỗ trợ Responses; đăng nhập bằng `az login`

**Các gói NuGet bắt buộc:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Cấu hình môi trường** (biến shell hoặc một tệp chưa được theo dõi `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Mẫu mã

Mã hoàn chỉnh có thể chạy cho bài học này nằm trong tệp C đi kèm# tệp: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Để chạy mẫu:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Hoặc sử dụng .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Mẫu này minh họa điều gì

Hệ thống quy trình làm việc đa tác tử này tạo ra một dịch vụ đề xuất du lịch khách sạn với hai tác tử chuyên biệt:

1. **Tác tử FrontDesk**: Một tác tử du lịch đưa ra các gợi ý về hoạt động và địa điểm
2. **Tác tử Concierge**: Đánh giá các gợi ý để đảm bảo trải nghiệm chân thực, không mang tính du lịch đại trà

Các tác tử phối hợp với nhau trong một quy trình làm việc, trong đó:
- Tác tử FrontDesk nhận yêu cầu du lịch ban đầu
- Tác tử Concierge xem xét và tinh chỉnh đề xuất
- Quy trình làm việc truyền phát phản hồi theo thời gian thực

## Các khái niệm chính

### Điều phối tác tử
Mẫu này minh họa cách điều phối tác tử an toàn về kiểu bằng Microsoft Agent Framework với khả năng xác thực tại thời điểm biên dịch.

### Điều phối quy trình làm việc
Sử dụng định nghĩa quy trình làm việc khai báo cùng các mẫu bất đồng bộ của .NET để kết nối nhiều tác tử trong một chuỗi xử lý.

### Truyền phát phản hồi
Triển khai truyền phát phản hồi của tác tử theo thời gian thực bằng các enumerable bất đồng bộ và kiến trúc hướng sự kiện.

### Tích hợp doanh nghiệp
Minh họa các mẫu sẵn sàng cho môi trường sản xuất, bao gồm:
- Cấu hình biến môi trường
- Quản lý thông tin xác thực an toàn
- Xử lý lỗi
- Xử lý sự kiện bất đồng bộ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->