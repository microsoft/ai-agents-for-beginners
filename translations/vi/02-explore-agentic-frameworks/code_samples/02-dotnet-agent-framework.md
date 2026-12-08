# 🔍 Khám phá Microsoft Agent Framework - Tác tử cơ bản (.NET)

## 📋 Mục tiêu học tập

Ví dụ này khám phá các khái niệm nền tảng của Microsoft Agent Framework thông qua việc triển khai một tác tử cơ bản bằng .NET. Bạn sẽ tìm hiểu các mẫu cốt lõi của tác tử và hiểu cách các tác tử thông minh hoạt động bên dưới bằng C# và hệ sinh thái .NET.

### Những điều bạn sẽ khám phá

- 🏗️ **Kiến trúc tác tử**: Tìm hiểu cấu trúc cơ bản của các tác tử AI trong .NET
- 🛠️ **Tích hợp công cụ**: Cách tác tử sử dụng các hàm bên ngoài để mở rộng khả năng  
- 💬 **Luồng hội thoại**: Quản lý hội thoại nhiều lượt và ngữ cảnh bằng cách quản lý phiên
- 🔧 **Mẫu cấu hình**: Các phương pháp tốt nhất để thiết lập và quản lý tác tử trong .NET

## 🎯 Các khái niệm chính được đề cập

### Nguyên tắc của framework tác tử

- **Tính tự chủ**: Cách các tác tử đưa ra quyết định độc lập bằng các lớp trừu tượng AI của .NET
- **Tính phản ứng**: Phản hồi các thay đổi của môi trường và dữ liệu đầu vào từ người dùng
- **Tính chủ động**: Chủ động hành động dựa trên mục tiêu và ngữ cảnh
- **Khả năng xã hội**: Tương tác bằng ngôn ngữ tự nhiên thông qua các phiên tác tử

### Các thành phần kỹ thuật

- **AIAgent**: Điều phối tác tử cốt lõi và quản lý hội thoại (.NET)
- **Hàm công cụ**: Mở rộng khả năng của tác tử bằng các phương thức và thuộc tính C#
- **Tích hợp Microsoft Foundry**: Tận dụng các mô hình ngôn ngữ thông qua Responses API của Microsoft Foundry
- **Cấu hình bảo mật**: Quản lý endpoint dựa trên môi trường

## 🔧 Ngăn xếp công nghệ

### Công nghệ cốt lõi

- Microsoft Agent Framework (.NET)
- Tích hợp Microsoft Foundry (Responses API)
- Các mẫu sử dụng client Azure.AI.Projects
- Cấu hình dựa trên môi trường từ môi trường của tiến trình

### Khả năng của tác tử

- Hiểu và tạo ngôn ngữ tự nhiên
- Gọi hàm và sử dụng công cụ bằng các thuộc tính C#
- Phản hồi nhận biết ngữ cảnh bằng các phiên hội thoại
- Kiến trúc có thể mở rộng với các mẫu tiêm phụ thuộc

## 📚 So sánh framework

Ví dụ này minh họa cách tiếp cận của Microsoft Agent Framework so với các framework tác tử khác:

| Tính năng | Microsoft Agent Framework | Các framework khác |
|---------|-------------------------|------------------|
| **Tích hợp** | Hệ sinh thái Microsoft gốc | Mức độ tương thích đa dạng |
| **Đơn giản** | API rõ ràng, trực quan | Thường cần thiết lập phức tạp |
| **Khả năng mở rộng** | Dễ dàng tích hợp công cụ | Tùy thuộc vào framework |
| **Sẵn sàng cho doanh nghiệp** | Được xây dựng cho môi trường sản xuất | Thay đổi tùy theo framework |

## 🚀 Bắt đầu

Các tác tử trong mẫu này chạy trong tiến trình. Chúng gọi Responses API của dự án để suy luận mô hình; chúng không phải là các phiên bản tác tử đã đăng ký trong Foundry. Các gói SDK được cố định phiên bản đánh dấu một số kiểu Responses và công cụ là thử nghiệm; các ví dụ chủ động chấp nhận các chẩn đoán đó.

### Điều kiện tiên quyết

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) trở lên
- Một [đăng ký Azure](https://azure.microsoft.com/free/) có dự án Microsoft Foundry và một triển khai mô hình hỗ trợ Responses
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Hoặc sử dụng dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Xem [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) để xem mã hoàn chỉnh.

## 🎓 Những điểm chính cần ghi nhớ

1. **Kiến trúc tác tử**: Microsoft Agent Framework cung cấp cách tiếp cận rõ ràng, an toàn về kiểu để xây dựng tác tử AI trong .NET
2. **Tích hợp công cụ**: Các hàm được trang trí bằng thuộc tính `[Description]` trở thành công cụ khả dụng cho tác tử
3. **Ngữ cảnh hội thoại**: Quản lý phiên cho phép thực hiện hội thoại nhiều lượt với khả năng nhận biết đầy đủ ngữ cảnh
4. **Quản lý cấu hình**: Các biến môi trường và việc xử lý thông tin xác thực an toàn tuân theo các phương pháp tốt nhất của .NET
5. **Microsoft Foundry Responses API**: Tác tử sử dụng Microsoft Foundry Responses API thông qua SDK Azure.AI.Projects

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