# 🌍 Trợ lý du lịch AI với Microsoft Agent Framework (.NET)

## 📋 Tổng quan kịch bản

Ví dụ này minh họa cách xây dựng một tác tử lập kế hoạch du lịch thông minh bằng Microsoft Agent Framework cho .NET. Tác tử có thể tự động tạo lịch trình chuyến đi trong ngày được cá nhân hóa cho các điểm đến ngẫu nhiên trên khắp thế giới.

### Các khả năng chính:

- 🎲 **Chọn điểm đến ngẫu nhiên**: Sử dụng công cụ tùy chỉnh để chọn địa điểm nghỉ dưỡng
- 🗺️ **Lập kế hoạch chuyến đi thông minh**: Tạo lịch trình chi tiết theo từng ngày
- 🔄 **Phát trực tuyến theo thời gian thực**: Hỗ trợ cả phản hồi tức thì và phản hồi phát trực tuyến
- 🛠️ **Tích hợp công cụ tùy chỉnh**: Minh họa cách mở rộng khả năng của tác tử

## 🔧 Kiến trúc kỹ thuật

### Các công nghệ cốt lõi

- **Microsoft Agent Framework**: Bản triển khai .NET mới nhất dành cho phát triển tác tử AI
- **Microsoft Foundry (Responses API)**: Sử dụng Microsoft Foundry Responses API để suy luận mô hình
- **Azure Identity**: Đăng nhập an toàn thông qua `AzureCliCredential` (`az login`)
- **Cấu hình bảo mật**: Quản lý endpoint dựa trên môi trường

### Các thành phần chính

1. **AIAgent**: Bộ điều phối tác tử chính xử lý luồng hội thoại
2. **Công cụ tùy chỉnh**: `GetRandomDestination()` hàm có sẵn cho tác tử
3. **Responses Client**: Giao diện hội thoại dựa trên Microsoft Foundry Responses
4. **Hỗ trợ phát trực tuyến**: Khả năng tạo phản hồi theo thời gian thực

### Mô hình tích hợp

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Bắt đầu

Các tác tử trong mẫu này chạy trong tiến trình. Chúng gọi Responses API của dự án để suy luận mô hình; chúng không phải là các phiên bản tác tử được đăng ký trong Foundry. Các gói SDK được ghim phiên bản đánh dấu một số kiểu Responses và công cụ là tính năng thử nghiệm; các ví dụ chủ động bật rõ ràng những cảnh báo chẩn đoán đó.

### Điều kiện tiên quyết

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) hoặc phiên bản mới hơn
- Một [gói đăng ký Azure](https://azure.microsoft.com/free/) có dự án Microsoft Foundry và triển khai mô hình hỗ trợ Responses
- Giao diện [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — đăng nhập bằng `az login`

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

1. **Kiến trúc tác tử**: Microsoft Agent Framework cung cấp cách tiếp cận rõ ràng, an toàn kiểu dữ liệu để xây dựng tác tử AI trong .NET
2. **Tích hợp công cụ**: Các hàm được trang trí bằng thuộc tính `[Description]` sẽ trở thành công cụ có sẵn cho tác tử
3. **Quản lý cấu hình**: Các biến môi trường và việc xử lý thông tin xác thực an toàn tuân theo các phương pháp tốt nhất của .NET
4. **Microsoft Foundry Responses API**: Tác tử sử dụng Microsoft Foundry Responses API thông qua Azure.AI.Projects SDK

## 🔗 Tài nguyên bổ sung

- [Tài liệu Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->