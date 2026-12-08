# 🎨 Các mẫu thiết kế tác tử với Microsoft Foundry (Responses API) (.NET)

## 📋 Mục tiêu học tập

Ví dụ này minh họa các mẫu thiết kế cấp doanh nghiệp để xây dựng tác tử thông minh bằng Microsoft Agent Framework trong .NET, tích hợp Microsoft Foundry (Responses API). Bạn sẽ tìm hiểu các mẫu chuyên nghiệp và phương pháp kiến trúc giúp tác tử sẵn sàng đưa vào môi trường thực tế, dễ bảo trì và có khả năng mở rộng.

### Các mẫu thiết kế cấp doanh nghiệp

- 🏭 **Mẫu Factory**: Tạo tác tử theo chuẩn với dependency injection
- 🔧 **Mẫu Builder**: Cấu hình và thiết lập tác tử theo phong cách fluent
- 🧵 **Mẫu an toàn luồng**: Quản lý hội thoại đồng thời
- 📋 **Mẫu Repository**: Quản lý có tổ chức các công cụ và khả năng

## 🎯 Lợi ích kiến trúc riêng của .NET

### Tính năng cấp doanh nghiệp

- **Kiểu dữ liệu mạnh**: Xác thực tại thời điểm biên dịch và hỗ trợ IntelliSense
- **Dependency Injection**: Tích hợp sẵn với vùng chứa DI
- **Quản lý cấu hình**: Các mẫu IConfiguration và Options
- **Async/Await**: Hỗ trợ lập trình bất đồng bộ hạng nhất

### Các mẫu sẵn sàng cho môi trường thực tế

- **Tích hợp ghi nhật ký**: Hỗ trợ ILogger và ghi nhật ký có cấu trúc
- **Kiểm tra tình trạng**: Tích hợp sẵn tính năng giám sát và chẩn đoán
- **Xác thực cấu hình**: Kiểu dữ liệu mạnh với chú thích dữ liệu
- **Xử lý lỗi**: Quản lý ngoại lệ có cấu trúc

## 🔧 Kiến trúc kỹ thuật

### Các thành phần .NET cốt lõi

- **Microsoft.Extensions.AI**: Các lớp trừu tượng dịch vụ AI hợp nhất
- **Microsoft.Agents.AI**: Khung điều phối tác tử cấp doanh nghiệp
- **Microsoft Foundry (Responses API)**: Các mẫu ứng dụng khách API hiệu suất cao
- **Hệ thống cấu hình**: Tích hợp appsettings.json và môi trường

### Triển khai mẫu thiết kế

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Các mẫu cấp doanh nghiệp được minh họa

### 1. **Các mẫu khởi tạo**

- **Agent Factory**: Tạo tác tử tập trung với cấu hình nhất quán
- **Mẫu Builder**: API fluent để cấu hình tác tử phức tạp
- **Mẫu Singleton**: Quản lý tài nguyên dùng chung và cấu hình
- **Dependency Injection**: Giảm sự phụ thuộc lẫn nhau và tăng khả năng kiểm thử

### 2. **Các mẫu hành vi**

- **Mẫu Strategy**: Các chiến lược thực thi công cụ có thể thay thế cho nhau
- **Mẫu Command**: Đóng gói các thao tác của tác tử cùng khả năng hoàn tác/làm lại
- **Mẫu Observer**: Quản lý vòng đời tác tử theo hướng sự kiện
- **Template Method**: Quy trình thực thi tác tử được chuẩn hóa

### 3. **Các mẫu cấu trúc**

- **Mẫu Adapter**: Lớp tích hợp Microsoft Foundry (Responses API)
- **Mẫu Decorator**: Tăng cường khả năng của tác tử
- **Mẫu Facade**: Các giao diện tương tác với tác tử được đơn giản hóa
- **Mẫu Proxy**: Tải chậm và lưu vào bộ nhớ đệm để cải thiện hiệu suất

## 📚 Các nguyên tắc thiết kế .NET

### Các nguyên tắc SOLID

- **Trách nhiệm đơn nhất**: Mỗi thành phần có một mục đích rõ ràng
- **Mở/Đóng**: Có thể mở rộng mà không cần sửa đổi
- **Thay thế Liskov**: Triển khai công cụ dựa trên giao diện
- **Phân tách giao diện**: Các giao diện chuyên biệt, gắn kết
- **Đảo ngược phụ thuộc**: Phụ thuộc vào các lớp trừu tượng, không phải các lớp cụ thể

### Kiến trúc sạch

- **Lớp miền**: Các lớp trừu tượng cốt lõi của tác tử và công cụ
- **Lớp ứng dụng**: Điều phối tác tử và quy trình làm việc
- **Lớp hạ tầng**: Tích hợp Microsoft Foundry (Responses API) và dịch vụ bên ngoài
- **Lớp trình bày**: Tương tác với người dùng và định dạng phản hồi

## 🔒 Các cân nhắc cấp doanh nghiệp

### Bảo mật

- **Quản lý thông tin xác thực**: Xử lý khóa API an toàn với IConfiguration
- **Xác thực đầu vào**: Kiểu dữ liệu mạnh và xác thực chú thích dữ liệu
- **Làm sạch đầu ra**: Xử lý và lọc phản hồi an toàn
- **Ghi nhật ký kiểm toán**: Theo dõi hoạt động toàn diện

### Hiệu suất

- **Mẫu bất đồng bộ**: Các thao tác I/O không chặn
- **Gom nhóm kết nối**: Quản lý ứng dụng khách HTTP hiệu quả
- **Lưu vào bộ nhớ đệm**: Lưu phản hồi vào bộ nhớ đệm để cải thiện hiệu suất
- **Quản lý tài nguyên**: Các mẫu giải phóng và dọn dẹp phù hợp

### Khả năng mở rộng

- **An toàn luồng**: Hỗ trợ thực thi tác tử đồng thời
- **Gom nhóm tài nguyên**: Sử dụng tài nguyên hiệu quả
- **Quản lý tải**: Xử lý giới hạn tốc độ và áp lực ngược
- **Giám sát**: Số liệu hiệu suất và kiểm tra tình trạng

## 🚀 Triển khai môi trường thực tế

- **Quản lý cấu hình**: Cài đặt riêng theo môi trường
- **Chiến lược ghi nhật ký**: Ghi nhật ký có cấu trúc với ID tương quan
- **Xử lý lỗi**: Xử lý ngoại lệ toàn cục với cơ chế khôi phục phù hợp
- **Giám sát**: Application Insights và bộ đếm hiệu suất
- **Kiểm thử**: Các mẫu kiểm thử đơn vị, kiểm thử tích hợp và kiểm thử tải

Sẵn sàng xây dựng các tác tử thông minh cấp doanh nghiệp bằng .NET chưa? Hãy cùng thiết kế một hệ thống vững chắc! 🏢✨

## 🚀 Bắt đầu

Các tác tử trong ví dụ này chạy trong tiến trình. Chúng gọi Responses API của dự án để suy luận mô hình; chúng không phải là các phiên bản tác tử đã đăng ký trong Foundry. Các gói SDK được ghim phiên bản đánh dấu một số kiểu Responses và công cụ là thử nghiệm; các ví dụ chủ động bật tường minh các chẩn đoán đó.

### Điều kiện tiên quyết

- [Bộ SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) trở lên
- Một [gói đăng ký Azure](https://azure.microsoft.com/free/) có dự án Microsoft Foundry và một triển khai mô hình hỗ trợ Responses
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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Hoặc dùng dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Xem [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) để biết mã đầy đủ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->