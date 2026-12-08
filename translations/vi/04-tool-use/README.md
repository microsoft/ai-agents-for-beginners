[![Cách thiết kế các tác tử AI tốt](../../../translated_images/vi/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

# Mẫu thiết kế sử dụng công cụ

Công cụ rất hữu ích vì chúng giúp tác tử AI có thêm nhiều khả năng. Thay vì chỉ có một tập hợp hành động hạn chế, tác tử có thể thực hiện nhiều loại hành động khác nhau khi được bổ sung công cụ. Trong chương này, chúng ta sẽ tìm hiểu Mẫu thiết kế sử dụng công cụ, mô tả cách tác tử AI có thể dùng các công cụ cụ thể để đạt được mục tiêu.

## Giới thiệu

Trong bài học này, chúng ta sẽ trả lời các câu hỏi sau:

- Mẫu thiết kế sử dụng công cụ là gì?
- Mẫu này có thể áp dụng trong những trường hợp sử dụng nào?
- Các yếu tố/khối cấu thành cần thiết để triển khai mẫu thiết kế là gì?
- Cần lưu ý những gì để xây dựng tác tử AI đáng tin cậy bằng Mẫu thiết kế sử dụng công cụ?

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Định nghĩa Mẫu thiết kế sử dụng công cụ và mục đích của mẫu này.
- Xác định các trường hợp sử dụng phù hợp với Mẫu thiết kế sử dụng công cụ.
- Hiểu các yếu tố chính cần thiết để triển khai mẫu thiết kế.
- Nhận biết những điều cần lưu ý để bảo đảm độ tin cậy của tác tử AI sử dụng mẫu thiết kế này.

## Mẫu thiết kế sử dụng công cụ là gì?

Mẫu thiết kế **Sử dụng công cụ** tập trung vào việc cung cấp cho LLM khả năng tương tác với các công cụ bên ngoài để đạt được những mục tiêu cụ thể. Công cụ là mã mà tác tử có thể thực thi để thực hiện hành động. Công cụ có thể là một hàm đơn giản như máy tính, hoặc một lệnh gọi API đến dịch vụ bên thứ ba như tra cứu giá cổ phiếu hay dự báo thời tiết. Trong bối cảnh tác tử AI, các công cụ được thiết kế để tác tử thực thi nhằm đáp lại **các lệnh gọi hàm do mô hình tạo ra**.

## Mẫu này có thể áp dụng trong những trường hợp sử dụng nào?

Tác tử AI có thể tận dụng công cụ để hoàn thành các nhiệm vụ phức tạp, truy xuất thông tin hoặc đưa ra quyết định. Mẫu thiết kế sử dụng công cụ thường được dùng trong những tình huống cần tương tác linh hoạt với các hệ thống bên ngoài, chẳng hạn như cơ sở dữ liệu, dịch vụ web hoặc trình thông dịch mã. Khả năng này hữu ích trong nhiều trường hợp sử dụng, bao gồm:

- **Truy xuất thông tin động:** Tác tử có thể truy vấn API hoặc cơ sở dữ liệu bên ngoài để lấy dữ liệu cập nhật (ví dụ: truy vấn cơ sở dữ liệu SQLite để phân tích dữ liệu, lấy giá cổ phiếu hoặc thông tin thời tiết).
- **Thực thi và diễn giải mã:** Tác tử có thể thực thi mã hoặc tập lệnh để giải toán, tạo báo cáo hoặc chạy mô phỏng.
- **Tự động hóa quy trình làm việc:** Tự động hóa các quy trình lặp đi lặp lại hoặc gồm nhiều bước bằng cách tích hợp những công cụ như bộ lập lịch tác vụ, dịch vụ email hoặc quy trình dữ liệu.
- **Hỗ trợ khách hàng:** Tác tử có thể tương tác với hệ thống CRM, nền tảng quản lý phiếu hỗ trợ hoặc cơ sở tri thức để giải đáp thắc mắc của người dùng.
- **Tạo và chỉnh sửa nội dung:** Tác tử có thể tận dụng các công cụ như trình kiểm tra ngữ pháp, công cụ tóm tắt văn bản hoặc bộ đánh giá an toàn nội dung để hỗ trợ việc tạo nội dung.

## Các yếu tố/khối cấu thành cần thiết để triển khai mẫu thiết kế sử dụng công cụ là gì?

Những khối cấu thành này cho phép tác tử AI thực hiện nhiều loại tác vụ. Hãy cùng xem các yếu tố chính cần thiết để triển khai Mẫu thiết kế sử dụng công cụ:

- **Lược đồ hàm/công cụ**: Các định nghĩa chi tiết về những công cụ hiện có, bao gồm tên hàm, mục đích, tham số bắt buộc và đầu ra dự kiến. Những lược đồ này giúp LLM hiểu những công cụ nào có sẵn và cách tạo yêu cầu hợp lệ.

- **Logic thực thi hàm**: Quy định cách thức và thời điểm gọi công cụ dựa trên ý định của người dùng và ngữ cảnh hội thoại. Logic này có thể bao gồm các mô-đun lập kế hoạch, cơ chế định tuyến hoặc luồng điều kiện để xác định linh hoạt việc sử dụng công cụ.

- **Hệ thống xử lý thông điệp**: Các thành phần quản lý luồng hội thoại giữa đầu vào của người dùng, phản hồi của LLM, lệnh gọi công cụ và đầu ra của công cụ.

- **Khung tích hợp công cụ**: Cơ sở hạ tầng kết nối tác tử với nhiều công cụ khác nhau, dù đó là các hàm đơn giản hay dịch vụ bên ngoài phức tạp.

- **Xử lý lỗi và xác thực**: Các cơ chế xử lý lỗi khi thực thi công cụ, xác thực tham số và quản lý những phản hồi ngoài dự kiến.

- **Quản lý trạng thái**: Theo dõi ngữ cảnh hội thoại, các lần tương tác trước đó với công cụ và dữ liệu được lưu giữ để bảo đảm tính nhất quán trong các lượt hội thoại.

Tiếp theo, hãy tìm hiểu về/Gọi hàm/công cụ chi tiết hơn.
 
### Gọi/hàm/công cụ

Gọi hàm là cách chủ yếu để cho phép các Mô hình Ngôn ngữ Lớn (LLM) tương tác với công cụ. Bạn thường thấy các từ 'Function' và 'Tool' được dùng thay thế cho nhau vì 'functions' (các khối mã có thể tái sử dụng) là những 'công cụ' mà tác tử dùng để thực hiện tác vụ. Để thực thi mã của một hàm, LLM phải so sánh yêu cầu của người dùng với phần mô tả hàm. Để làm điều này, một lược đồ chứa phần mô tả của tất cả các hàm hiện có sẽ được gửi đến LLM. Sau đó, LLM chọn hàm phù hợp nhất với tác vụ và trả về tên hàm cùng các đối số. Hàm đã chọn sẽ được gọi, phản hồi của hàm được gửi lại cho LLM, rồi LLM sử dụng thông tin đó để trả lời yêu cầu của người dùng.

Để triển khai tính năng gọi hàm cho tác tử, nhà phát triển cần có:

1. Một mô hình LLM hỗ trợ gọi hàm
2. Một lược đồ chứa phần mô tả các hàm
3. Mã cho từng hàm được mô tả

Hãy dùng ví dụ lấy giờ hiện tại ở một thành phố để minh họa:

1. **Khởi tạo LLM hỗ trợ gọi hàm:**

    Không phải mô hình nào cũng hỗ trợ gọi hàm, vì vậy điều quan trọng là phải kiểm tra xem LLM bạn đang dùng có hỗ trợ tính năng này hay không.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> hỗ trợ gọi hàm. Chúng ta có thể bắt đầu bằng cách khởi tạo ứng dụng khách OpenAI để kết nối với Azure OpenAI **Responses API** (ổn định `/openai/v1/` endpoint — không cần `api_version` thiết lập). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Tạo lược đồ hàm**:

    Tiếp theo, chúng ta sẽ định nghĩa một lược đồ JSON chứa tên hàm, mô tả chức năng của hàm, cùng tên và phần mô tả các tham số của hàm.
    Sau đó, chúng ta sẽ chuyển lược đồ này cho ứng dụng khách đã tạo trước đó, cùng với yêu cầu tìm giờ ở San Francisco của người dùng. Điều quan trọng cần lưu ý là kết quả trả về là một **lệnh gọi công cụ** , **chứ không phải** câu trả lời cuối cùng cho câu hỏi. Như đã đề cập trước đó, LLM trả về tên hàm mà nó chọn cho tác vụ và các đối số sẽ được truyền cho hàm đó.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Mã hàm cần thiết để thực hiện tác vụ:**

    Sau khi LLM chọn hàm cần chạy, chúng ta cần triển khai và thực thi mã thực hiện tác vụ đó.
    Chúng ta có thể triển khai mã Python để lấy giờ hiện tại. Ngoài ra, chúng ta cần viết mã để trích xuất tên và các đối số từ response_message để lấy kết quả cuối cùng.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Gọi hàm là trọng tâm của hầu hết, nếu không phải tất cả, các thiết kế sử dụng công cụ của tác tử. Tuy nhiên, đôi khi việc triển khai từ đầu có thể gặp khó khăn.
Như đã tìm hiểu trong [Bài học 2](../../../02-explore-agentic-frameworks) các khung tác tử cung cấp sẵn những khối cấu thành để triển khai việc sử dụng công cụ.
 
## Ví dụ sử dụng công cụ với các khung tác tử

Sau đây là một số ví dụ về cách triển khai Mẫu thiết kế sử dụng công cụ bằng các khung tác tử khác nhau:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> là một khung AI mã nguồn mở để xây dựng tác tử AI. Khung này đơn giản hóa việc gọi hàm bằng cách cho phép bạn định nghĩa công cụ dưới dạng các hàm Python có gắn `@tool` decorator. Khung này xử lý việc trao đổi qua lại giữa mô hình và mã của bạn. Khung cũng cung cấp quyền truy cập vào các công cụ dựng sẵn như File Search và Code Interpreter thông qua `FoundryChatClient`.

Sơ đồ sau minh họa quy trình gọi hàm bằng Microsoft Agent Framework:

![gọi hàm](../../../translated_images/vi/functioncalling-diagram.a84006fc287f6014.webp)

Trong Microsoft Agent Framework, công cụ được định nghĩa dưới dạng các hàm có gắn decorator. Chúng ta có thể chuyển đổi `get_current_time` hàm `@tool` đã xem trước đó thành công cụ bằng cách dùng decorator. Khung này sẽ tự động tuần tự hóa hàm và các tham số của hàm, tạo lược đồ để gửi đến LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Công cụ từ máy chủ MCP

Công cụ không nhất thiết phải là hàm trong mã của bạn. Một máy chủ hỗ trợ Model Context Protocol (MCP, được đề cập trong [Bài học 11](../11-agentic-protocols/README.md)) công bố các công cụ cùng với lược đồ của chúng; khung có thể tải chúng theo cách tương tự như khi tuần tự hóa một hàm có gắn decorator. `MCPStreamableHTTPTool` kết nối với máy chủ như vậy qua HTTP, đọc lược đồ công cụ và cung cấp chúng cho mô hình cùng với mọi công cụ cục bộ.

Ví dụ dưới đây sử dụng máy chủ tìm kiếm web do <a href="https://keenable.ai" target="_blank">Keenable</a>lưu trữ. Bạn có thể sử dụng miễn phí mà không cần tài khoản hoặc khóa API (các yêu cầu bị giới hạn tần suất theo IP); vì vậy, thông tin xác thực duy nhất bạn cần là thông tin cho mô hình. Cũng như mọi công cụ từ xa, các truy vấn do mô hình tạo ra sẽ được gửi đến máy chủ đó.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Máy chủ công bố hai công cụ, `search_web_pages` và `fetch_page_content`. Khi câu hỏi cần thông tin cập nhật, mô hình gọi `search_web_pages`, nhận lại tiêu đề, URL và các đoạn văn bản, rồi dựa vào đó viết câu trả lời — cùng một quy trình như trong `get_current_time` ví dụ ở trên.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) là dịch vụ được quản lý, không phải một khung tác tử thứ hai. Nơi chạy công cụ rất quan trọng: Foundry thực thi các công cụ được lưu trữ như Code Interpreter, trong khi ứng dụng của bạn phải thực thi lệnh gọi hàm tùy chỉnh và trả về kết quả. Một cuộc hội thoại có thể lưu lịch sử qua nhiều lượt; API/thread run kiểu cũ là không cần thiết.

Hãy hình dung một chuyên viên phân tích bán hàng tại Contoso. Một hàm cục bộ có thể truy xuất số liệu bán hàng được cấp quyền. Sau đó, một công cụ được lưu trữ có thể phân tích số liệu đó mà không cần chạy mã do mô hình tạo ra trên máy trạm của chuyên viên.

![Agentic Service đang hoạt động](../../../translated_images/vi/agent-service-in-action.34fb465c9a84659e.webp)

Ví dụ sau cô lập bước phân tích bằng các số liệu tổng hợp. Ví dụ gọi trực tiếp Responses API của dự án mà không tạo tác tử được lưu trữ lâu dài. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) yêu cầu mô hình và khu vực được hỗ trợ, đồng thời có thể phát sinh phí riêng cho container. Công cụ này **không** bắt buộc đối với notebook của bài học.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Cần lưu ý những gì để xây dựng tác tử AI đáng tin cậy bằng Mẫu thiết kế sử dụng công cụ?

Một mối lo ngại thường gặp với SQL được LLM tạo ra một cách linh hoạt là vấn đề bảo mật, đặc biệt là nguy cơ chèn SQL hoặc thực hiện hành động độc hại như xóa hay giả mạo cơ sở dữ liệu. Những lo ngại này có cơ sở, nhưng có thể giảm thiểu hiệu quả bằng cách cấu hình đúng quyền truy cập cơ sở dữ liệu. Với hầu hết cơ sở dữ liệu, điều này bao gồm việc đặt cơ sở dữ liệu ở chế độ chỉ đọc. Với các dịch vụ cơ sở dữ liệu như PostgreSQL hoặc Azure SQL, ứng dụng cần được cấp vai trò chỉ có quyền (SELECT) .

Chạy ứng dụng trong môi trường an toàn sẽ tăng cường bảo vệ hơn nữa. Trong môi trường doanh nghiệp, dữ liệu thường được trích xuất và chuyển đổi từ các hệ thống vận hành sang cơ sở dữ liệu hoặc kho dữ liệu chỉ đọc với lược đồ thân thiện với người dùng. Cách tiếp cận này giúp bảo đảm dữ liệu an toàn, được tối ưu về hiệu năng và khả năng truy cập, đồng thời ứng dụng chỉ có quyền truy cập hạn chế, chỉ đọc.

## Mã mẫu

Hoàn tất [thiết lập notebook Foundry](../00-course-setup/README.md#verify-your-setup). Notebook Python sử dụng các hàm công cụ cục bộ; không cần máy chủ công cụ từ xa hay khóa API của mô hình.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Bạn còn thắc mắc về các mẫu thiết kế sử dụng công cụ?

Tham gia [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp thắc mắc về tác tử AI.

## Tài nguyên bổ sung

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Hội thảo Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Hội thảo đa tác tử Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Tổng quan về Microsoft Agent Framework</a>

## Kiểm tra nhanh tác tử này (Tùy chọn)

Sau khi học cách triển khai tác tử trong [Bài học 16](../16-deploying-scalable-agents/README.md), bạn có thể kiểm tra nhanh `TravelToolAgent` (xem tác tử vẫn gọi công cụ và trả lời hay không) bằng [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Xem [`tests/README.md`](../tests/README.md) để biết cách chạy.

## Bài học trước

[Tìm hiểu các mẫu thiết kế tác tử](../03-agentic-design-patterns/README.md)

## Bài học tiếp theo

[RAG tác tử](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->