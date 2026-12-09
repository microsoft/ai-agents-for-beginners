# 🎯 Mẫu lập kế hoạch & thiết kế với Microsoft Foundry (Responses API) (.NET)

## 📋 Mục tiêu học tập

Notebook này minh họa các mẫu lập kế hoạch và thiết kế cấp doanh nghiệp để xây dựng các tác tử thông minh bằng Microsoft Agent Framework trong .NET với Microsoft Foundry (Responses API). Bạn sẽ học cách tạo các tác tử có thể phân rã các vấn đề phức tạp, lập kế hoạch giải pháp gồm nhiều bước và thực thi các quy trình làm việc tinh vi với các tính năng doanh nghiệp của .NET.

## ⚙️ Điều kiện tiên quyết & Thiết lập

Các tác tử trong mẫu này chạy trong tiến trình. Chúng gọi Responses API của dự án để suy luận mô hình; chúng không phải là các phiên bản tác tử đã đăng ký trong Foundry. Một số kiểu Responses và công cụ trong các gói SDK được ghim phiên bản được đánh dấu là thử nghiệm; các ví dụ chủ động bật rõ ràng các chẩn đoán đó.

**Môi trường phát triển:**
- .NET 10 SDK trở lên
- Visual Studio hỗ trợ .NET 10 hoặc VS Code có phần mở rộng C#
- Một gói đăng ký Azure có dự án Microsoft Foundry và một triển khai mô hình hỗ trợ Responses
- Azure CLI — đăng nhập bằng `az login`

**Các phần phụ thuộc bắt buộc:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Cấu hình môi trường (tệp .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Chạy mã

Bài học này bao gồm phần triển khai ứng dụng .NET dạng tệp đơn. Để chạy:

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

## Triển khai mã

Phần triển khai hoàn chỉnh có trong `07-dotnet-agent-framework.cs`, minh họa:

- Tải cấu hình môi trường bằng DotNetEnv
- Cấu hình ứng dụng khách Microsoft Foundry và tạo tác tử AI bằng `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Định nghĩa các mô hình dữ liệu có cấu trúc (Plan và TravelPlan) với tuần tự hóa JSON
- Tạo tác tử AI có đầu ra cấu trúc bằng lược đồ JSON
- Thực thi các yêu cầu lập kế hoạch với phản hồi an toàn về kiểu

## Các khái niệm chính

### Lập kế hoạch có cấu trúc với các mô hình an toàn về kiểu

Tác tử dùng các lớp C# để xác định cấu trúc của đầu ra lập kế hoạch:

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

### Lược đồ JSON cho đầu ra có cấu trúc

Tác tử được cấu hình để trả về các phản hồi khớp với lược đồ TravelPlan:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Hướng dẫn cho tác tử lập kế hoạch

Bộ lập kế hoạch nhận hướng dẫn định tuyến thông qua `ChatOptions.Instructions` và dùng chúng để giao các tác vụ phụ cho những tác tử được liệt kê bên dưới.

- FlightBooking: Để đặt vé máy bay và cung cấp thông tin chuyến bay
- HotelBooking: Để đặt khách sạn và cung cấp thông tin khách sạn
- CarRental: Để đặt xe và cung cấp thông tin thuê xe
- ActivitiesBooking: Để đặt hoạt động và cung cấp thông tin về hoạt động
- DestinationInfo: Để cung cấp thông tin về các điểm đến
- DefaultAgent: Để xử lý các yêu cầu chung

## Kết quả mong đợi

Khi chạy tác tử với một yêu cầu lập kế hoạch du lịch, tác tử sẽ phân tích yêu cầu và tạo kế hoạch có cấu trúc với các nhiệm vụ được giao phù hợp cho các tác tử chuyên biệt, định dạng dưới dạng JSON tuân theo lược đồ TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->