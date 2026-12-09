# 🔍 RAG doanh nghiệp với Microsoft Foundry (.NET)

## 📋 Mục tiêu học tập

Sử dụng Microsoft Agent Framework và một tác tử Microsoft Foundry đã tạo phiên bản để trả lời câu hỏi về bảo hiểm du lịch từ `document.md` được cung cấp.

- Tải tài liệu lên và chờ tài liệu hoàn tất lập chỉ mục trong kho vectơ.
- Cấp cho tác tử công cụ File Search được giới hạn trong kho đó.
- Yêu cầu câu trả lời có trích dẫn. Thử một câu hỏi không liên quan để xem tác tử có làm theo chỉ dẫn từ chối hay không.
- Xóa tệp đã tải lên, kho và phiên bản tác tử sau bài thực hành.

## 🎯 Kiến trúc RAG doanh nghiệp

### Các thành phần cốt lõi dành cho doanh nghiệp
- **Microsoft Foundry**: Nền tảng AI doanh nghiệp được quản lý, tích hợp bảo mật và tuân thủ
- **Tác tử có phiên bản**: Định nghĩa tác tử Foundry theo kiểu khai báo liên kết File Search với kho vectơ của lượt chạy này
- **Quản lý kho vectơ**: Lập chỉ mục và truy xuất tài liệu cấp doanh nghiệp
- **Tích hợp danh tính**: Xác thực Microsoft Entra ID và kiểm soát truy cập dựa trên vai trò

### Lợi ích doanh nghiệp của .NET
- **An toàn kiểu**: Kiểm tra xác thực lúc biên dịch cho các thao tác RAG và cấu trúc dữ liệu
- **Hiệu năng bất đồng bộ**: Xử lý tài liệu và thao tác tìm kiếm không chặn
- **Quản lý bộ nhớ**: Sử dụng tài nguyên hiệu quả cho các tập hợp tài liệu lớn
- **Mẫu tích hợp**: Tích hợp dịch vụ Azure nguyên bản với tiêm phụ thuộc

## 🏗️ Kiến trúc kỹ thuật

### Quy trình RAG doanh nghiệp
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Các thành phần cốt lõi của .NET
- **Azure.AI.Projects**: Tạo tác tử có phiên bản và nhận các ứng dụng khách tệp, kho vectơ và Responses trong phạm vi dự án.
- **Azure.Identity**: Sử dụng `AzureCliCredential` sau `az login`.
- **Microsoft Agent Framework**: Chuyển đổi ứng dụng khách Responses gắn với phiên bản thành một `AIAgent` và đặt câu hỏi trong một `AgentSession`.

## 🔧 Tính năng và lợi ích dành cho doanh nghiệp

Các phần về bảo mật, khả năng mở rộng và triển khai mô tả những điều cần cân nhắc khi mở rộng mẫu này, chứ không phải các biện pháp kiểm soát được bản minh họa triển khai.

### Bảo mật và tuân thủ
- **Tích hợp Microsoft Entra ID**: Quản lý và xác thực danh tính doanh nghiệp
- **Truy cập dựa trên vai trò**: Quyền chi tiết đối với hoạt động và quyền truy cập tài liệu
- **Bảo vệ dữ liệu**: Mã hóa dữ liệu nhạy cảm khi lưu trữ và truyền tải
- **Ghi nhật ký kiểm tra**: Theo dõi hoạt động toàn diện để đáp ứng yêu cầu tuân thủ

### Hiệu năng và khả năng mở rộng
- **Gộp kết nối**: Quản lý kết nối dịch vụ Azure hiệu quả
- **Xử lý bất đồng bộ**: Các thao tác không chặn cho những tình huống cần thông lượng cao
- **Chiến lược bộ nhớ đệm**: Bộ nhớ đệm thông minh cho tài liệu được truy cập thường xuyên
- **Cân bằng tải**: Xử lý phân tán cho các triển khai quy mô lớn

### Quản lý và giám sát
- **Kiểm tra tình trạng**: Giám sát tích hợp sẵn cho các thành phần hệ thống RAG
- **Số liệu hiệu năng**: Phân tích chi tiết chất lượng tìm kiếm và thời gian phản hồi
- **Xử lý lỗi**: Quản lý ngoại lệ toàn diện cùng chính sách thử lại
- **Quản lý cấu hình**: Cài đặt riêng theo môi trường cùng bước xác thực

## ⚙️ Điều kiện tiên quyết và thiết lập

Chạy từ `05-agentic-rag/code_samples` để `document.md` được phân giải. Sử dụng nhân C# (.NET Interactive) cho sổ ghi chép. Các gói SDK được ghim phiên bản đánh dấu một số kiểu Responses và công cụ là thử nghiệm; các ví dụ chủ động cho phép những chẩn đoán đó.

**Môi trường phát triển:**
- .NET 10 SDK trở lên
- Visual Studio có hỗ trợ .NET 10 hoặc VS Code với phần mở rộng C#
- Gói đăng ký Azure có quyền truy cập Microsoft Foundry

**Các gói NuGet bắt buộc:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Môi trường và quyền:** Đăng nhập bằng `az login`. Danh tính của bạn cần có vai trò **Foundry User** trong dự án để tạo phiên bản tác tử và sử dụng File Search. Làm theo [Thiết lập khóa học](../../00-course-setup/README.md) để xác minh quyền truy cập dự án. Đặt các biến shell này hoặc đưa chúng vào tệp `.env` không được theo dõi:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Mô hình triển khai phải hỗ trợ Responses và File Search. Ứng dụng chỉ tải lên `document.md` được cung cấp, chờ lập chỉ mục, sau đó truy vấn phiên bản mà ứng dụng đã tạo. Ứng dụng cố gắng xóa phiên bản đó, kho vectơ và tệp đã tải lên trong `finally`. Nếu lượt chạy bị gián đoạn, hãy kiểm tra dự án để tìm các tài nguyên còn sót lại.

## 📊 Các mẫu RAG doanh nghiệp

### Mẫu quản lý tài liệu
- **Tải lên hàng loạt**: Xử lý hiệu quả các tập hợp tài liệu lớn
- **Cập nhật tăng dần**: Thêm và sửa đổi tài liệu theo thời gian thực
- **Kiểm soát phiên bản**: Quản lý phiên bản tài liệu và theo dõi thay đổi
- **Quản lý siêu dữ liệu**: Thuộc tính và hệ thống phân loại tài liệu phong phú

### Mẫu tìm kiếm và truy xuất
- **Tìm kiếm kết hợp**: Kết hợp tìm kiếm ngữ nghĩa và từ khóa để có kết quả tối ưu
- **Tìm kiếm theo khía cạnh**: Lọc và phân loại theo nhiều chiều
- **Tinh chỉnh mức độ liên quan**: Thuật toán chấm điểm tùy chỉnh cho các nhu cầu đặc thù theo lĩnh vực
- **Xếp hạng kết quả**: Xếp hạng nâng cao tích hợp logic nghiệp vụ

### Mẫu bảo mật
- **Bảo mật cấp tài liệu**: Kiểm soát truy cập chi tiết cho từng tài liệu
- **Phân loại dữ liệu**: Tự động gắn nhãn và bảo vệ dữ liệu nhạy cảm
- **Nhật ký kiểm tra**: Ghi nhật ký toàn diện mọi thao tác RAG
- **Bảo vệ quyền riêng tư**: Khả năng phát hiện và che thông tin nhận dạng cá nhân

## 🔒 Tính năng bảo mật doanh nghiệp

### Xác thực và ủy quyền
`AIProjectClient` sử dụng danh tính Azure CLI của bạn. Việc chỉ định vai trò trong dự án, chứ không phải chỉ dẫn trong lời nhắc, quyết định ai có thể tạo tác tử hoặc đọc các tệp đã tải lên.

### Bảo vệ dữ liệu
- **Mã hóa**: Mã hóa đầu cuối cho tài liệu và chỉ mục tìm kiếm
- **Kiểm soát truy cập**: Tích hợp Microsoft Entra ID để quản lý quyền của người dùng và nhóm
- **Lưu trú dữ liệu**: Kiểm soát vị trí địa lý của dữ liệu để đáp ứng yêu cầu tuân thủ
- **Sao lưu và khôi phục**: Khả năng sao lưu tự động và khôi phục sau thảm họa

## 📈 Tối ưu hóa hiệu năng

### Mẫu xử lý bất đồng bộ
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Quản lý bộ nhớ
- **Xử lý theo luồng**: Xử lý tài liệu lớn mà không gặp vấn đề về bộ nhớ
- **Gộp tài nguyên**: Tái sử dụng hiệu quả các tài nguyên tốn kém
- **Thu gom rác**: Các mẫu cấp phát bộ nhớ được tối ưu hóa
- **Quản lý kết nối**: Quản lý vòng đời kết nối dịch vụ Azure đúng cách

### Chiến lược bộ nhớ đệm
- **Bộ nhớ đệm truy vấn**: Lưu bộ nhớ đệm cho các lượt tìm kiếm được thực hiện thường xuyên
- **Bộ nhớ đệm tài liệu**: Lưu tài liệu thường dùng trong bộ nhớ
- **Bộ nhớ đệm chỉ mục**: Lưu bộ nhớ đệm chỉ mục vectơ theo cách tối ưu
- **Bộ nhớ đệm kết quả**: Lưu bộ nhớ đệm thông minh cho các phản hồi được tạo

## 📊 Các trường hợp sử dụng RAG doanh nghiệp

### Quản lý tri thức
- **Wiki doanh nghiệp**: Tìm kiếm thông minh trên các kho tri thức của công ty
- **Chính sách và quy trình**: Hướng dẫn tự động về tuân thủ và quy trình
- **Tài liệu đào tạo**: Hỗ trợ học tập và phát triển thông minh
- **Cơ sở dữ liệu nghiên cứu**: Hệ thống phân tích bài báo học thuật và nghiên cứu

### Hỗ trợ khách hàng
- **Cơ sở tri thức hỗ trợ**: Tự động tạo phản hồi dịch vụ khách hàng
- **Tài liệu sản phẩm**: Truy xuất thông tin sản phẩm thông minh
- **Hướng dẫn khắc phục sự cố**: Hỗ trợ giải quyết vấn đề theo ngữ cảnh
- **Hệ thống FAQ**: Tạo FAQ linh hoạt từ các tập hợp tài liệu

### Tuân thủ quy định
- **Phân tích tài liệu pháp lý**: Khai thác thông tin từ hợp đồng và tài liệu pháp lý
- **Giám sát tuân thủ**: Tự động kiểm tra tuân thủ quy định
- **Đánh giá rủi ro**: Phân tích và báo cáo rủi ro dựa trên tài liệu
- **Hỗ trợ kiểm toán**: Tìm kiếm tài liệu thông minh phục vụ kiểm toán

## 🚀 Triển khai sản xuất

### Giám sát và khả năng quan sát
- **Application Insights**: Đo từ xa chi tiết và giám sát hiệu năng
- **Số liệu tùy chỉnh**: Theo dõi KPI và cảnh báo theo nhu cầu nghiệp vụ
- **Theo dõi phân tán**: Theo dõi yêu cầu đầu cuối trên nhiều dịch vụ
- **Bảng điều khiển tình trạng**: Trực quan hóa tình trạng và hiệu năng hệ thống theo thời gian thực

### Khả năng mở rộng và độ tin cậy
- **Tự động mở rộng**: Tự động điều chỉnh quy mô dựa trên tải và số liệu hiệu năng
- **Tính sẵn sàng cao**: Triển khai nhiều vùng cùng khả năng chuyển đổi dự phòng
- **Kiểm thử tải**: Xác thực hiệu năng trong điều kiện tải doanh nghiệp
- **Khôi phục sau thảm họa**: Quy trình sao lưu và khôi phục tự động

Sẵn sàng xây dựng hệ thống RAG cấp doanh nghiệp có thể xử lý tài liệu nhạy cảm ở quy mô lớn chưa? Hãy cùng thiết kế các hệ thống tri thức thông minh cho doanh nghiệp! 🏢📖✨

## Triển khai mã

[Phiên bản sổ ghi chép](./05-dotnet-agent-framework.ipynb) · [Ứng dụng dựa trên tệp](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Để chạy ví dụ:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Hoặc sử dụng trực tiếp `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Mã minh họa:

1. **Cài đặt gói**: Cài đặt các gói NuGet cần thiết cho Azure AI Agents
2. **Cấu hình môi trường**: Tải cài đặt điểm cuối và mô hình Microsoft Foundry
3. **Tải tài liệu lên**: Tải tài liệu lên để xử lý RAG
4. **Tạo kho vectơ**: Tạo kho vectơ để tìm kiếm ngữ nghĩa
5. **Cấu hình tác tử**: Thiết lập tác tử AI có khả năng tìm kiếm tệp
6. **Thực thi truy vấn**: Chạy truy vấn trên tài liệu đã tải lên

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->