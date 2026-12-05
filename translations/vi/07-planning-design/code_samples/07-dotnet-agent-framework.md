# 🎯 Lập kế hoạch & Mẫu Thiết kế với Azure OpenAI (Responses API) (.NET)

## 📋 Mục Tiêu Học Tập

Sổ tay này trình bày các mẫu lập kế hoạch và thiết kế cấp doanh nghiệp để xây dựng các tác nhân thông minh sử dụng Microsoft Agent Framework trong .NET với Azure OpenAI (Responses API). Bạn sẽ học cách tạo các tác nhân có thể phân tích các vấn đề phức tạp, lập kế hoạch các giải pháp nhiều bước, và thực thi các quy trình phức tạp với các tính năng doanh nghiệp của .NET.

## ⚙️ Yêu Cầu & Cài Đặt

**Môi trường phát triển:**
- .NET 9.0 SDK hoặc cao hơn
- Visual Studio 2022 hoặc VS Code với extension C#
- Một thuê bao Azure với một tài nguyên Azure OpenAI và một triển khai mô hình
- Azure CLI — đăng nhập bằng `az login`

**Phụ thuộc cần thiết:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Cấu hình môi trường (file .env):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Chạy Mã Lệnh

Bài học này bao gồm một ứng dụng Single File App .NET. Để chạy nó:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Hoặc dùng lệnh dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Triển khai Mã Lệnh

Triển khai đầy đủ có trong `07-dotnet-agent-framework.cs`, trình bày:

- Tải cấu hình môi trường với DotNetEnv
- Cấu hình client Azure OpenAI và tạo một tác nhân AI dùng `GetChatClient().AsAIAgent()`
- Định nghĩa các mô hình dữ liệu có cấu trúc (Plan và TravelPlan) với serialization JSON
- Tạo một tác nhân AI với đầu ra có cấu trúc sử dụng JSON schema
- Thực thi các yêu cầu lập kế hoạch với phản hồi an toàn về kiểu dữ liệu

## Khái niệm Chính

### Lập Kế Hoạch Có Cấu Trúc với Các Mô Hình An Toàn Kiểu

Tác nhân sử dụng các lớp C# để định nghĩa cấu trúc của các đầu ra kế hoạch:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### JSON Schema cho Đầu ra Có Cấu Trúc

Tác nhân được cấu hình để trả về phản hồi phù hợp với schema TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Hướng Dẫn Cho Tác Nhân Lập Kế Hoạch

Bộ lập kế hoạch nhận các hướng dẫn định tuyến qua `ChatOptions.Instructions` và dùng chúng để phân công các nhiệm vụ phụ cho các tác nhân liệt kê bên dưới.

- FlightBooking: Dùng để đặt chỗ chuyến bay và cung cấp thông tin chuyến bay
- HotelBooking: Dùng để đặt khách sạn và cung cấp thông tin khách sạn
- CarRental: Dùng để đặt xe và cung cấp thông tin thuê xe
- ActivitiesBooking: Dùng để đặt các hoạt động và cung cấp thông tin về hoạt động
- DestinationInfo: Dùng để cung cấp thông tin về điểm đến
- DefaultAgent: Dùng để xử lý các yêu cầu chung

## Đầu Ra Mong Đợi

Khi bạn chạy tác nhân với một yêu cầu lập kế hoạch du lịch, nó sẽ phân tích yêu cầu và tạo ra một kế hoạch có cấu trúc với việc phân công nhiệm vụ phù hợp cho các tác nhân chuyên môn, được định dạng dưới dạng JSON tuân thủ schema TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->