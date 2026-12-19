# 🔍 Khám phá Microsoft Agent Framework - Tác tử cơ bản (.NET)

## 📋 Mục tiêu học tập

Ví dụ này khám phá các khái niệm nền tảng của Microsoft Agent Framework thông qua việc triển khai một tác tử cơ bản trong .NET. Bạn sẽ tìm hiểu các mẫu tác tử cốt lõi và hiểu cách các tác tử thông minh hoạt động bên trong bằng C# và hệ sinh thái .NET.

### Bạn sẽ khám phá những gì

- 🏗️ **Kiến trúc tác tử**: Tìm hiểu cấu trúc cơ bản của các tác tử AI trong .NET
- 🛠️ **Tích hợp công cụ**: Cách tác tử sử dụng các hàm bên ngoài để mở rộng khả năng  
- 💬 **Luồng hội thoại**: Quản lý hội thoại nhiều lượt và ngữ cảnh bằng cơ chế quản lý phiên
- 🔧 **Mẫu cấu hình**: Các phương pháp tốt nhất để thiết lập và quản lý tác tử trong .NET

## 🎯 Các khái niệm chính được đề cập

### Các nguyên tắc của khuôn khổ tác tử

- **Tính tự chủ**: Cách tác tử đưa ra quyết định độc lập bằng các lớp trừu tượng AI của .NET
- **Khả năng phản ứng**: Phản hồi các thay đổi của môi trường và dữ liệu đầu vào từ người dùng
- **Tính chủ động**: Chủ động hành động dựa trên mục tiêu và ngữ cảnh
- **Khả năng xã hội**: Tương tác bằng ngôn ngữ tự nhiên thông qua các phiên tác tử

### Các thành phần kỹ thuật

- **AIAgent**: Điều phối tác tử cốt lõi và quản lý hội thoại (.NET)
- **Các hàm công cụ**: Mở rộng khả năng của tác tử bằng C# các phương thức và thuộc tính
- **Tích hợp Microsoft Foundry**: Tận dụng các mô hình ngôn ngữ thông qua Responses API của Microsoft Foundry
- **Cấu hình an toàn**: Quản lý endpoint dựa trên môi trường

## 🔧 Ngăn xếp công nghệ

### Công nghệ cốt lõi

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) tích hợp
- Các mẫu sử dụng ứng dụng khách Azure.AI.Projects
- Cấu hình dựa trên môi trường từ môi trường tiến trình

### Khả năng của tác tử

- Hiểu và tạo ngôn ngữ tự nhiên
- Gọi hàm và sử dụng công cụ bằng C# các thuộc tính
- Phản hồi nhận biết ngữ cảnh bằng các phiên hội thoại
- Kiến trúc có thể mở rộng với các mẫu tiêm phụ thuộc

## 📚 So sánh khuôn khổ

Ví dụ này minh họa cách tiếp cận của Microsoft Agent Framework so với các khuôn khổ tác tử khác:

| Tính năng | Microsoft Agent Framework | Các khuôn khổ khác |
|---------|-------------------------|------------------|
| **Tích hợp** | Hệ sinh thái Microsoft nguyên bản | Khả năng tương thích đa dạng |
| **Tính đơn giản** | API rõ ràng, trực quan | Thiết lập thường phức tạp |
| **Khả năng mở rộng** | Dễ dàng tích hợp công cụ | Phụ thuộc vào khuôn khổ |
| **Sẵn sàng cho doanh nghiệp** | Được xây dựng để đưa vào môi trường sản xuất | Tùy theo khuôn khổ |

## 🚀 Bắt đầu

Các tác tử trong mẫu này chạy trong tiến trình. Chúng gọi Responses API của dự án để suy luận mô hình; chúng không phải là các phiên bản tác tử được đăng ký trong Foundry. Các gói SDK được ghim phiên bản đánh dấu một số kiểu Responses và công cụ là thử nghiệm; các ví dụ chủ động cho phép những cảnh báo chẩn đoán này.

### Điều kiện tiên quyết

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) hoặc phiên bản mới hơn
- Một [gói đăng ký Azure](https://azure.microsoft.com/free/) có dự án Microsoft Foundry và một triển khai mô hình hỗ trợ Responses
- Azure [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — đăng nhập bằng `az login`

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
2. **Tích hợp công cụ**: Các hàm được trang trí bằng `[Description]` thuộc tính sẽ trở thành công cụ khả dụng cho tác tử
3. **Ngữ cảnh hội thoại**: Quản lý phiên cho phép thực hiện hội thoại nhiều lượt với khả năng nhận biết đầy đủ ngữ cảnh
4. **Quản lý cấu hình**: Biến môi trường và cách xử lý thông tin xác thực an toàn tuân theo các phương pháp tốt nhất của .NET
5. **Microsoft Foundry Responses API**: Tác tử sử dụng Microsoft Foundry Responses API thông qua SDK Azure.AI.Projects

## 🔗 Tài nguyên bổ sung

- [Tài liệu Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->