# 🌍 Tác nhân du lịch AI với Microsoft Agent Framework (.NET)

## 📋 Tổng quan tình huống

Ví dụ này minh họa cách xây dựng một tác nhân lập kế hoạch du lịch thông minh bằng Microsoft Agent Framework cho .NET. Tác nhân có thể tự động tạo lịch trình chuyến đi trong ngày được cá nhân hóa cho các điểm đến ngẫu nhiên trên khắp thế giới.

### Các khả năng chính:

- 🎲 **Chọn điểm đến ngẫu nhiên**: Sử dụng công cụ tùy chỉnh để chọn các địa điểm nghỉ dưỡng
- 🗺️ **Lập kế hoạch chuyến đi thông minh**: Tạo lịch trình chi tiết theo từng ngày
- 🔄 **Truyền trực tuyến theo thời gian thực**: Hỗ trợ cả phản hồi tức thì và phản hồi truyền trực tuyến
- 🛠️ **Tích hợp công cụ tùy chỉnh**: Minh họa cách mở rộng khả năng của tác nhân

## 🔧 Kiến trúc kỹ thuật

### Công nghệ cốt lõi

- **Microsoft Agent Framework**: Bản triển khai .NET mới nhất dành cho phát triển tác nhân AI
- **Microsoft Foundry (Responses API)**: Sử dụng Responses API của Microsoft Foundry để suy luận mô hình
- **Azure Identity**: Đăng nhập an toàn qua `AzureCliCredential` (`az login`)
- **Cấu hình an toàn**: Quản lý điểm cuối dựa trên môi trường

### Các thành phần chính

1. **AIAgent**: Bộ điều phối tác nhân chính xử lý luồng hội thoại
2. **Công cụ tùy chỉnh**: Hàm `GetRandomDestination()` mà tác nhân có thể sử dụng
3. **Responses Client**: Giao diện hội thoại dựa trên Microsoft Foundry Responses
4. **Hỗ trợ truyền trực tuyến**: Khả năng tạo phản hồi theo thời gian thực

### Mẫu tích hợp

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Bắt đầu

Các tác nhân trong mẫu này chạy trong tiến trình. Chúng gọi Responses API của dự án để suy luận mô hình; chúng không phải là các phiên bản tác nhân được đăng ký trong Foundry. Các gói SDK được ghim phiên bản đánh dấu một số kiểu Responses và công cụ là thử nghiệm; các ví dụ chủ động chấp nhận những chẩn đoán đó.

### Điều kiện tiên quyết

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) trở lên
- Một [gói đăng ký Azure](https://azure.microsoft.com/free/) có dự án Microsoft Foundry và một bản triển khai mô hình hỗ trợ Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — đăng nhập bằng `az login`

### Các biến môi trường bắt buộc

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Mã mẫu

Để chạy ví dụ mã,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Hoặc sử dụng dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Xem [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) để biết mã hoàn chỉnh.

## 🎓 Những điểm chính cần ghi nhớ

1. **Kiến trúc tác nhân**: Microsoft Agent Framework cung cấp phương pháp rõ ràng, an toàn về kiểu để xây dựng tác nhân AI trong .NET
2. **Tích hợp công cụ**: Các hàm được trang trí bằng thuộc tính `[Description]` sẽ trở thành công cụ mà tác nhân có thể sử dụng
3. **Quản lý cấu hình**: Các biến môi trường và cách xử lý thông tin xác thực an toàn tuân theo các phương pháp tốt nhất của .NET
4. **Microsoft Foundry Responses API**: Tác nhân sử dụng Microsoft Foundry Responses API thông qua SDK Azure.AI.Projects

## 🔗 Tài nguyên bổ sung

- [Tài liệu Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Ứng dụng một tệp .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->