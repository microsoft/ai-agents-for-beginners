# 🛠️ Sử dụng công cụ nâng cao với Microsoft Foundry (Responses API) (.NET)

## 📋 Mục tiêu học tập

Notebook này minh họa các mẫu tích hợp công cụ cấp doanh nghiệp bằng Microsoft Agent Framework trong .NET với Microsoft Foundry (Responses API). Bạn sẽ học cách xây dựng các tác tử tinh vi với nhiều công cụ chuyên biệt, tận dụng C#với khả năng kiểm tra kiểu mạnh mẽ và các tính năng dành cho doanh nghiệp của .NET.

### Các khả năng nâng cao của công cụ bạn sẽ thành thạo

- 🔧 **Kiến trúc đa công cụ**: Xây dựng tác tử với nhiều khả năng chuyên biệt
- 🎯 **Thực thi công cụ an toàn kiểu**: Tận dụng khả năng kiểm tra lúc biên dịch của C##
- 📊 **Mẫu công cụ cấp doanh nghiệp**: Thiết kế công cụ sẵn sàng cho môi trường sản xuất và xử lý lỗi
- 🔗 **Kết hợp công cụ**: Kết hợp các công cụ cho quy trình nghiệp vụ phức tạp

## 🎯 Lợi ích của kiến trúc công cụ .NET

### Tính năng công cụ dành cho doanh nghiệp

- **Kiểm tra lúc biên dịch**: Kiểu mạnh đảm bảo tính chính xác của tham số công cụ
- **Tiêm phụ thuộc**: Tích hợp vùng chứa IoC để quản lý công cụ
- **Bất đồng bộ/Mẫu Await**: Thực thi công cụ không chặn cùng với quản lý tài nguyên phù hợp
- **Ghi nhật ký có cấu trúc**: Tích hợp ghi nhật ký sẵn có để giám sát quá trình thực thi công cụ

### Mẫu sẵn sàng cho môi trường sản xuất

- **Xử lý ngoại lệ**: Quản lý lỗi toàn diện bằng các ngoại lệ có kiểu
- **Quản lý tài nguyên**: Mẫu giải phóng tài nguyên và quản lý bộ nhớ phù hợp
- **Giám sát hiệu năng**: Các chỉ số và bộ đếm hiệu năng tích hợp
- **Quản lý cấu hình**: Cấu hình an toàn kiểu với xác thực

## 🔧 Kiến trúc kỹ thuật

### Các thành phần công cụ cốt lõi của .NET

- **Microsoft.Extensions.AI**: Lớp trừu tượng công cụ hợp nhất
- **Microsoft.Agents.AI**: Điều phối công cụ cấp doanh nghiệp
- **Microsoft Foundry (Responses API)**: Ứng dụng khách API hiệu năng cao với khả năng gộp kết nối

### Quy trình thực thi công cụ

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Danh mục và mẫu công cụ

### 1. **Công cụ xử lý dữ liệu**

- **Xác thực đầu vào**: Kiểu mạnh với chú thích dữ liệu
- **Thao tác chuyển đổi**: Chuyển đổi và định dạng dữ liệu an toàn kiểu
- **Logic nghiệp vụ**: Công cụ tính toán và phân tích dành riêng cho miền nghiệp vụ
- **Định dạng đầu ra**: Tạo phản hồi có cấu trúc

### 2. **Công cụ tích hợp** 

- **Kết nối API**: Tích hợp dịch vụ RESTful bằng HttpClient
- **Công cụ cơ sở dữ liệu**: Tích hợp Entity Framework để truy cập dữ liệu
- **Thao tác tệp**: Thao tác hệ thống tệp an toàn kèm xác thực
- **Dịch vụ bên ngoài**: Các mẫu tích hợp dịch vụ bên thứ ba

### 3. **Công cụ tiện ích**

- **Xử lý văn bản**: Tiện ích thao tác và định dạng chuỗi
- **Ngày/Giờ**: ngày/giờ
- **Công cụ toán học**: Tính toán chính xác và các thao tác thống kê
- **Công cụ xác thực**: Xác thực quy tắc nghiệp vụ và kiểm tra dữ liệu

Bạn đã sẵn sàng xây dựng các tác tử cấp doanh nghiệp với khả năng sử dụng công cụ mạnh mẽ, an toàn kiểu trong .NET chưa? Hãy cùng thiết kế những giải pháp chuyên nghiệp! 🏢⚡

## 🚀 Bắt đầu

Các tác tử trong mẫu này chạy trong tiến trình. Chúng gọi Responses API của dự án để suy luận mô hình; chúng không phải là các phiên bản tác tử được đăng ký trong Foundry. Các gói SDK được ghim phiên bản đánh dấu một số kiểu Responses và công cụ là thử nghiệm; các ví dụ chủ động bật những chẩn đoán đó.

### Điều kiện tiên quyết

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) trở lên
- Một [gói đăng ký Azure](https://azure.microsoft.com/free/) có dự án Microsoft Foundry và một triển khai mô hình hỗ trợ Responses
- Azure CLI [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — đăng nhập bằng `az login`

### Biến môi trường bắt buộc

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Hoặc dùng dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Xem [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) để biết mã hoàn chỉnh.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->