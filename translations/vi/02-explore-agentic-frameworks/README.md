[![Khám Phá Các Khung Công Tác AI Agent](../../../translated_images/vi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Nhấp vào hình ảnh trên để xem video bài học này)_

# Khám Phá Các Khung Công Tác AI Agent

Các khung công tác AI agent là các nền tảng phần mềm được thiết kế để đơn giản hóa việc tạo, triển khai và quản lý các AI agent. Các khung này cung cấp cho nhà phát triển các thành phần được xây dựng sẵn, các trừu tượng và công cụ giúp đơn giản hóa việc phát triển các hệ thống AI phức tạp.

Những khung công tác này giúp nhà phát triển tập trung vào các khía cạnh đặc thù của ứng dụng bằng cách cung cấp các phương pháp tiêu chuẩn cho các thách thức phổ biến trong phát triển AI agent. Chúng nâng cao khả năng mở rộng, tính truy cập và hiệu quả trong xây dựng các hệ thống AI.

## Giới thiệu

Bài học này sẽ bao gồm:

- Ai là AI Agent Framework và chúng cho phép nhà phát triển làm gì?
- Các nhóm có thể sử dụng chúng để nhanh chóng tạo mẫu, lặp và cải thiện khả năng của agent như thế nào?
- Sự khác biệt giữa các khung và công cụ được Microsoft tạo ra (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> và <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>) là gì?
- Tôi có thể tích hợp trực tiếp công cụ trong hệ sinh thái Azure hiện có của mình, hay tôi cần các giải pháp độc lập?
- Microsoft Foundry Agent Service là gì và nó giúp ích gì cho tôi?
- Các loại agent Microsoft phù hợp với nhu cầu của bạn là gì, và Microsoft Copilot harness (xem trước) thay đổi runtime như thế nào?

## Mục tiêu học tập

Mục tiêu của bài học này nhằm giúp bạn hiểu:

- Vai trò của AI Agent Framework trong phát triển AI.
- Cách tận dụng AI Agent Framework để xây dựng các agent thông minh.
- Các khả năng chính được cho phép bởi AI Agent Framework.
- Sự khác biệt giữa Microsoft Agent Framework và Microsoft Foundry Agent Service.
- Cách chọn loại agent Microsoft dựa trên người sở hữu orchestration và runtime, và phân biệt loại agent với Microsoft Copilot harness (xem trước).

## AI Agent Framework là gì và chúng cho phép nhà phát triển làm gì?

Các khung công tác AI truyền thống có thể giúp bạn tích hợp AI vào ứng dụng của mình và làm cho các ứng dụng tốt hơn theo các cách sau:

- **Cá nhân hóa**: AI có thể phân tích hành vi và sở thích người dùng để cung cấp các đề xuất, nội dung và trải nghiệm cá nhân hóa.
Ví dụ: Các dịch vụ streaming như Netflix sử dụng AI để đề xuất phim và chương trình dựa trên lịch sử xem, tăng cường sự tương tác và sự hài lòng của người dùng.
- **Tự động hóa và Hiệu quả**: AI có thể tự động hóa các công việc lặp đi lặp lại, tối ưu hóa quy trình làm việc và cải thiện hiệu quả hoạt động.
Ví dụ: Các ứng dụng dịch vụ khách hàng sử dụng chatbot AI để xử lý các câu hỏi phổ biến, giảm thời gian phản hồi và giải phóng nhân viên cho các vấn đề phức tạp hơn.
- **Trải nghiệm người dùng nâng cao**: AI có thể cải thiện trải nghiệm người dùng tổng thể bằng cách cung cấp các tính năng thông minh như nhận dạng giọng nói, xử lý ngôn ngữ tự nhiên và dự đoán văn bản.
Ví dụ: Các trợ lý ảo như Siri và Google Assistant sử dụng AI để hiểu và phản hồi các lệnh giọng nói, giúp người dùng dễ dàng tương tác với thiết bị của họ.

### Nghe có vẻ tuyệt phải không, vậy tại sao chúng ta cần AI Agent Framework?

AI Agent Framework thể hiện nhiều hơn chỉ các khung công tác AI bình thường. Chúng được thiết kế để tạo ra các agent thông minh có thể tương tác với người dùng, các agent khác và môi trường nhằm đạt được các mục tiêu cụ thể. Các agent này có thể biểu hiện hành vi tự chủ, ra quyết định và thích ứng với các điều kiện thay đổi. Hãy xem một số khả năng chính được AI Agent Framework kích hoạt:

- **Cộng tác và Phối hợp Agent**: Cho phép tạo nhiều AI agent có thể làm việc cùng nhau, giao tiếp và phối hợp để giải quyết các nhiệm vụ phức tạp.
- **Tự động hóa và Quản lý Nhiệm vụ**: Cung cấp cơ chế tự động hóa quy trình làm việc đa bước, phân công nhiệm vụ và quản lý nhiệm vụ động giữa các agent.
- **Hiểu bối cảnh và Thích ứng**: Trang bị cho các agent khả năng hiểu bối cảnh, thích ứng với môi trường thay đổi và ra quyết định dựa trên thông tin thời gian thực.

Tóm lại, agent cho phép bạn làm được nhiều hơn, đưa tự động hóa lên tầm cao mới, tạo ra các hệ thống thông minh hơn có khả năng thích nghi và học hỏi từ môi trường.

## Cách nhanh chóng tạo mẫu, lặp và cải thiện khả năng của agent?

Đây là một lĩnh vực biến động nhanh, nhưng có một số điểm chung giữa hầu hết các AI Agent Framework giúp bạn nhanh chóng tạo mẫu và lặp lại, gồm các thành phần mô-đun, công cụ cộng tác và học tập thời gian thực. Hãy cùng tìm hiểu:

- **Sử dụng Thành Phần Mô-đun**: SDK AI cung cấp các thành phần xây dựng sẵn như kết nối AI và bộ nhớ, gọi hàm bằng ngôn ngữ tự nhiên hoặc plugin code, mẫu prompt, và nhiều hơn nữa.
- **Tận dụng Công Cụ Hợp Tác**: Thiết kế các agent với vai trò và nhiệm vụ cụ thể, cho phép họ thử nghiệm và hoàn thiện các quy trình làm việc phối hợp.
- **Học Tập Thời Gian Thực**: Triển khai các vòng phản hồi nơi agent học hỏi từ các tương tác và điều chỉnh hành vi một cách linh động.

### Sử dụng Thành Phần Mô-đun

Các SDK như Microsoft Agent Framework cung cấp các thành phần xây dựng sẵn như kết nối AI, định nghĩa công cụ và quản lý agent.

**Cách các nhóm có thể sử dụng**: Các nhóm có thể nhanh chóng kết hợp các thành phần này để tạo một mẫu chức năng mà không phải bắt đầu từ đầu, giúp thử nghiệm và lặp lại nhanh chóng.

**Thực tế hoạt động**: Bạn có thể sử dụng bộ phân tích cú pháp xây dựng sẵn để trích xuất thông tin từ đầu vào người dùng, mô-đun bộ nhớ để lưu trữ và truy xuất dữ liệu, và bộ tạo prompt để tương tác với người dùng, tất cả mà không cần xây dựng các thành phần này từ đầu.

**Ví dụ mã**. Hãy xem ví dụ về cách sử dụng Microsoft Agent Framework với `FoundryChatClient` để mô hình phản hồi đầu vào người dùng kèm gọi công cụ:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Bạn có thể thấy từ ví dụ này cách tận dụng bộ phân tích cú pháp sẵn có để trích xuất thông tin chính từ đầu vào người dùng, chẳng hạn như nguồn gốc, điểm đến và ngày đặt chuyến bay. Cách tiếp cận mô-đun này giúp bạn tập trung vào logic cấp cao.

### Tận dụng Công Cụ Hợp Tác

Các khung công tác như Microsoft Agent Framework tạo điều kiện cho việc tạo ra nhiều agent có thể làm việc cùng nhau.

**Cách các nhóm có thể sử dụng**: Các nhóm có thể thiết kế các agent với vai trò và nhiệm vụ cụ thể, cho phép họ thử nghiệm và cải thiện quy trình làm việc hợp tác và nâng cao hiệu quả hệ thống tổng thể.

**Thực tế hoạt động**: Bạn có thể tạo một nhóm các agent, mỗi agent có chức năng chuyên biệt, như truy xuất dữ liệu, phân tích hoặc ra quyết định. Các agent này có thể giao tiếp và chia sẻ thông tin để đạt được mục tiêu chung, như trả lời câu hỏi người dùng hoặc hoàn thành nhiệm vụ.

**Ví dụ mã (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Bạn thấy trong đoạn mã trước cách tạo một nhiệm vụ liên quan nhiều agent làm việc cùng để phân tích dữ liệu. Mỗi agent thực hiện một chức năng cụ thể, và nhiệm vụ được thi hành bằng cách phối hợp các agent để đạt kết quả mong muốn. Bằng cách tạo các agent chuyên dụng với vai trò chuyên biệt, bạn có thể cải thiện hiệu quả và hiệu năng nhiệm vụ.

### Học Tập Thời Gian Thực

Các khung nâng cao cung cấp khả năng hiểu và thích ứng ngữ cảnh thời gian thực.

**Cách các nhóm có thể sử dụng**: Các nhóm có thể triển khai các vòng phản hồi nơi agent học hỏi từ các tương tác và điều chỉnh hành vi linh hoạt, dẫn đến cải tiến liên tục và hoàn thiện khả năng.

**Thực tế hoạt động**: Các agent có thể phân tích phản hồi người dùng, dữ liệu môi trường và kết quả nhiệm vụ để cập nhật kiến thức, điều chỉnh thuật toán ra quyết định và nâng cao hiệu năng theo thời gian. Quá trình học lặp này giúp agent thích ứng với điều kiện thay đổi và sở thích người dùng, tăng hiệu quả tổng thể của hệ thống.

## Sự khác biệt giữa Microsoft Agent Framework và Microsoft Foundry Agent Service là gì?

Có nhiều cách so sánh các phương pháp này, nhưng hãy xem một vài điểm khác biệt lớn về thiết kế, khả năng và mục đích sử dụng:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework cung cấp một SDK tinh gọn để xây dựng AI agent sử dụng `FoundryChatClient`. Nó cho phép nhà phát triển tạo agent tận dụng các mô hình Azure OpenAI với gọi công cụ tích hợp, quản lý hội thoại và bảo mật cấp doanh nghiệp thông qua định danh Azure.

**Trường hợp sử dụng**: Xây dựng agent AI sẵn sàng sản xuất với sử dụng công cụ, quy trình đa bước và tích hợp doanh nghiệp.

Dưới đây là một số khái niệm cốt lõi quan trọng của Microsoft Agent Framework:

- **Agent**. Một agent được tạo qua `FoundryChatClient` và cấu hình tên, hướng dẫn và công cụ. Agent có thể:
  - **Xử lý tin nhắn người dùng** và tạo phản hồi dùng mô hình Azure OpenAI.
  - **Gọi công cụ** tự động dựa trên ngữ cảnh hội thoại.
  - **Duy trì trạng thái hội thoại** qua nhiều tương tác.

  Đây là đoạn mã minh họa tạo agent:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Công cụ**. Framework hỗ trợ định nghĩa công cụ dưới dạng hàm Python mà agent có thể gọi tự động. Công cụ được đăng ký khi tạo agent:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Phối hợp đa Agent**. Bạn có thể tạo nhiều agent với chuyên môn khác nhau và phối hợp công việc của chúng:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Tích hợp Định danh Azure**. Framework sử dụng `AzureCliCredential` (hoặc `DefaultAzureCredential`) để xác thực an toàn không cần khóa khóa API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (trước đây là Azure AI Agent Service) là nền tảng được quản lý để xây dựng, triển khai và mở rộng agent. Nó hỗ trợ agent prompt, agent prompt dựa trên giọng nói và agent được lưu trữ, với mô hình và công cụ hỗ trợ từ Microsoft Foundry.

Foundry cung cấp định danh, khả năng mở rộng và quan sát. Lựa chọn loại agent quyết định liệu Foundry quản lý orchestration hay bạn tự chạy mã agent.

Khóa học này sử dụng Microsoft Agent Framework với Foundry Agent Service V2. Triển khai mã framework của bạn dưới dạng agent được lưu trữ khi bạn muốn hosting do Foundry quản lý.

Tình trạng xem trước phụ thuộc vào khả năng. Microsoft Copilot harness (xem trước) là runtime tùy chọn, không phải tình trạng toàn bộ dịch vụ.

Các đoạn mã SDK và khái niệm thread/run dưới đây minh họa API Agent Service cũ hơn, không phải ngăn xếp API Responses V2 của khóa học. Sử dụng tài liệu [current prompt-agent documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) cho mô hình đó. Ví dụ cũ tạo agent với công cụ do người dùng định nghĩa:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Khái niệm cốt lõi

Microsoft Foundry Agent Service có các khái niệm cốt lõi sau:

- **Agent**. Microsoft Foundry Agent Service tích hợp với Microsoft Foundry. Trong Microsoft Foundry, một AI Agent hoạt động như một microservice "thông minh" có thể trả lời câu hỏi (RAG), thực hiện hành động hoặc hoàn toàn tự động quy trình làm việc. Agent đạt được điều này bằng cách kết hợp sức mạnh các mô hình generative AI với công cụ cho phép truy cập và tương tác với nguồn dữ liệu thực tế. Dưới đây là ví dụ về một agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Trong ví dụ này, một agent được tạo với mô hình `gpt-5-mini`, tên `my-agent`, và hướng dẫn `You are helpful agent`. Agent được trang bị công cụ và tài nguyên để thực hiện các nhiệm vụ giải thích code.

- **Thread và tin nhắn**. Thread là khái niệm quan trọng khác. Nó đại diện cho một cuộc hội thoại hoặc tương tác giữa agent và người dùng. Thread có thể dùng để theo dõi tiến trình hội thoại, lưu trữ thông tin bối cảnh, và quản lý trạng thái tương tác. Dưới đây là ví dụ về một thread:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    Trong đoạn mã trước, một thread được tạo. Sau đó, tin nhắn được gửi đến thread. Bằng cách gọi `create_and_process_run`, agent được yêu cầu thực hiện công việc trên thread. Cuối cùng, các tin nhắn được lấy và ghi lại để xem phản hồi của agent. Các tin nhắn biểu thị tiến trình hội thoại giữa người dùng và agent. Cũng quan trọng là hiểu rằng tin nhắn có thể có các loại khác nhau như văn bản, hình ảnh hoặc tập tin, đó là kết quả công việc của agent ví dụ như một bức ảnh hay phản hồi văn bản. Là nhà phát triển, bạn có thể dùng thông tin này để xử lý thêm phản hồi hoặc hiển thị cho người dùng.

- **Tích hợp với Microsoft Agent Framework**. Microsoft Foundry Agent Service hoạt động liền mạch với Microsoft Agent Framework, nghĩa là bạn có thể xây dựng agent bằng `FoundryChatClient` và triển khai chúng qua Agent Service cho kịch bản sản xuất.

**Trường hợp sử dụng**: Microsoft Foundry Agent Service được thiết kế cho ứng dụng doanh nghiệp cần triển khai AI agent an toàn, có khả năng mở rộng và linh hoạt.

## Khác biệt giữa các phương pháp này là gì?
 
Có vẻ có sự trùng lặp, nhưng có một số khác biệt chính về thiết kế, khả năng và mục đích sử dụng:
 
- **Microsoft Agent Framework (MAF)**: Là SDK sẵn sàng sản xuất để xây dựng AI agent. Nó cung cấp API tinh gọn để tạo agent với gọi công cụ, quản lý hội thoại và tích hợp định danh Azure.
- **Microsoft Foundry Agent Service**: Là nền tảng và dịch vụ triển khai trong Microsoft Foundry dành cho agent. Nó cung cấp kết nối tích hợp sẵn với dịch vụ như Azure OpenAI, Azure AI Search, Bing Search và thực thi code.
 
Vẫn chưa chắc chọn cái nào?

### Trường hợp sử dụng
 
Hãy xem nếu chúng tôi có thể giúp bạn qua một số trường hợp sử dụng phổ biến:
 
> Hỏi: Tôi đang xây dựng ứng dụng AI agent sản xuất và muốn bắt đầu nhanh
>

>Trả lời: Microsoft Agent Framework là lựa chọn tuyệt vời. Nó cung cấp API Pythonic đơn giản qua `FoundryChatClient` cho phép bạn định nghĩa agent với công cụ và hướng dẫn chỉ với vài dòng mã.

>Hỏi: Tôi cần triển khai cấp doanh nghiệp với tích hợp Azure như Search và thực thi code
>
> Trả lời: Microsoft Foundry Agent Service là lựa chọn phù hợp nhất. Đây là dịch vụ nền tảng cung cấp khả năng tích hợp nhiều mô hình, Azure AI Search, Bing Search và Azure Functions. Nó giúp bạn dễ dàng xây dựng agent trên Portal Foundry và triển khai quy mô.
 
> Hỏi: Tôi vẫn bối rối, cho tôi một lựa chọn thôi
>
> Trả lời: Bắt đầu với Microsoft Agent Framework để xây dựng agent, rồi dùng Microsoft Foundry Agent Service khi cần triển khai và mở rộng chúng trong sản xuất. Cách làm này giúp bạn lặp nhanh logic agent trong khi có lộ trình rõ ràng cho triển khai doanh nghiệp.
 
Hãy tóm tắt các khác biệt chính trong bảng:

| Framework | Trọng tâm | Khái niệm cốt lõi | Trường hợp sử dụng |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Bộ SDK đại lý tinh gọn với khả năng gọi công cụ | Đại lý, Công cụ, Azure Identity | Xây dựng đại lý AI, sử dụng công cụ, quy trình công việc đa bước |
| Microsoft Foundry Agent Service | Mô hình linh hoạt, bảo mật doanh nghiệp, Sinh mã, Gọi công cụ | Tính mô đun, Hợp tác, Điều phối quy trình | Triển khai đại lý AI an toàn, có thể mở rộng và linh hoạt |

## Các loại đại lý Microsoft trong nháy mắt

Microsoft phân loại đại lý theo nền tảng, vì vậy cùng một từ có thể mô tả các lựa chọn khác nhau. Bắt đầu với một câu hỏi: **ai là người sở hữu điều phối và runtime — Microsoft hay bạn?** Điều phối là quyết định bước tiếp theo sẽ làm gì: gọi mô hình, sử dụng công cụ hoặc ủy quyền công việc. Runtime là môi trường thực thi các bước đó.

Giữ câu hỏi đó tách biệt với các loại đại lý dựa trên hành vi trong Bài học 01. Một trợ lý du lịch dựa trên mục tiêu có thể sử dụng nhiều nền tảng Microsoft khác nhau. Ở đây, bạn đang chọn cách xây dựng và vận hành nó, không phải thay đổi mục tiêu. Trước tiên hãy quyết định bạn cần sở hữu bao nhiêu phần thực thi của đại lý, rồi so sánh các lựa chọn nền tảng.

### Microsoft 365 Copilot

Nếu người dùng của bạn làm việc trong Microsoft 365 Copilot, hãy chọn giữa việc mở rộng engine riêng của Copilot hoặc kết nối đại lý có engine riêng. Cả hai cách đều có thể đưa đại lý đến nơi người dùng làm việc; sự khác biệt quan trọng là ai kiểm soát mô hình và điều phối.

| Loại | Là gì | Ai vận hành | Xây dựng bằng |
| --- | --- | --- | --- |
| Đại lý khai báo | Thêm các hướng dẫn, kiến thức, và hành động của bạn vào bộ điều phối và mô hình của Copilot. Kế thừa bảo mật, tuân thủ và yêu cầu Responsible AI của Microsoft 365. | Microsoft vận hành engine trong Microsoft 365. Không cần host đại lý riêng. | Agent Builder hoặc Copilot Studio; Work IQ Dev Tools hiện là đề xuất cho các kịch bản code chuyên nghiệp được hỗ trợ. |
| Đại lý engine tùy chỉnh | Cho phép bạn chọn mô hình, điều phối, kiến thức và kỹ năng cho các kịch bản phức tạp, tự chủ hoặc đại lý giao tiếp với đại lý. | Engine bạn chọn vận hành bên ngoài bộ điều phối tích hợp của Copilot. Giải pháp tùy chỉnh yêu cầu hosting ngoài Microsoft 365; Copilot Studio cung cấp lựa chọn quản lý. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Đừng chọn chỉ dựa vào ứng dụng nơi đại lý xuất hiện. Một trải nghiệm Teams hoặc Outlook không tự động nghĩa là đại lý khai báo. Nếu bạn cần mô hình và điều phối riêng phía sau trải nghiệm đó, hãy xem xét đại lý engine tùy chỉnh. Với engine tùy chỉnh, bạn cũng chịu trách nhiệm đảm bảo giải pháp tuân thủ bảo mật, tuân thủ và Responsible AI.

### Microsoft Foundry Agent Service

Trong Azure, Foundry Agent Service cung cấp lựa chọn tương tự giữa cấu hình và mã. Chọn đại lý prompt khi chỉ cần mô tả qua hướng dẫn, mô hình và công cụ. Chọn đại lý hosted khi ứng dụng của bạn cần cung cấp khung và điều phối.

| Loại | Là gì | Ai vận hành | Chọn khi nào |
| --- | --- | --- | --- |
| Đại lý prompt | Cấu hình phiên bản hóa mô hình, hướng dẫn và công cụ, được gọi qua Responses API. | Foundry điều phối và runtime. | Bạn muốn con đường nhanh nhất mà không phải triển khai mã điều phối. |
| Đại lý prompt giọng nói | Đại lý giọng nói thời gian thực kết nối qua Voice Live. | Foundry quản lý điều phối giọng nói. | Bạn cần tương tác bằng lời nói mà không phải host điều phối giọng nói. |
| Đại lý hosted | Mã và khung của bạn, như Microsoft Agent Framework hoặc LangGraph, chạy trong container. | Bạn sở hữu logic đại lý; Foundry cung cấp endpoint, nhận dạng, mở rộng và giám sát. | Bạn cần khung riêng, trạng thái, middlewares hoặc điều phối đa đại lý. Đây là đường triển khai cho mã Agent Framework của khóa học. |

Gọi Foundry không nhất thiết phải có đại lý đã lưu. Gọi trực tiếp Responses API nếu ứng dụng của bạn cung cấp mô hình, hướng dẫn và công cụ cho mỗi yêu cầu. Giữ lựa chọn này tách biệt so với đại lý prompt đã lưu: định nghĩa đại lý nằm trong ứng dụng của bạn thay vì trong tài nguyên đại lý phiên bản hóa của Foundry.

> [!NOTE]
> Quy trình khai báo Foundry (xem trước) đã ngừng hoạt động từ 1 tháng 12 năm 2026. Thay vào đó, hãy dùng điều phối dựa trên mã với Microsoft Agent Framework. Việc ngừng hoạt động này không ảnh hưởng đến điều phối dựa trên mã trong đại lý hosted. Xem [hướng dẫn di cư quy trình làm việc](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Dây đai Microsoft Copilot — một runtime, không phải loại đại lý mới

Dây đai là engine xung quanh mô hình điều hành vòng đại lý. **Dây đai Microsoft Copilot (xem trước)** quyết định bước tiếp theo tại runtime, gọi công cụ, áp dụng kỹ năng, làm việc với tệp trong sandbox và ủy quyền tác vụ cho các đại lý con. Microsoft vận hành vòng và sandbox đó; bạn cung cấp kiến thức, kỹ năng và công cụ.

**Trong Foundry (xem trước công khai)**, được công bố ngày 28 tháng 10 năm 2026, dây đai là runtime tùy chọn cho đại lý prompt. Tài nguyên của bạn vẫn là đại lý prompt, và bạn vẫn gọi nó qua Responses API. Chọn runtime này không biến đại lý của bạn thành đại lý hosted.

Nó bổ sung công cụ hệ thống tệp, shell, web-fetch và đại lý con, cùng với công cụ MCP được hỗ trợ và kỹ năng tái sử dụng đóng gói dưới dạng thư mục với `SKILL.md`. Mỗi cuộc hội thoại có một không gian làm việc sandbox riêng biệt. Kết nối ý tưởng này với [kỹ thuật ngữ cảnh trong Bài 12](../12-context-engineering/README.md): kỹ năng cung cấp cho đại lý các thủ tục có thể tái sử dụng và ngữ cảnh hỗ trợ công việc của nó.

**Trong Copilot Studio (xem trước)**, dây đai là lựa chọn thay thế cho dây đai chuẩn. Mô tả đại lý bằng ngôn ngữ tự nhiên thay vì tạo chủ đề hội thoại rõ ràng. Kỹ năng thay thế công cụ prompt, hooks thay thế chủ đề, và trình thông dịch mã được tích hợp sẵn. Bộ nhớ (xem trước) bổ sung ngữ cảnh từ tương tác trước; xem lại [Bài 13](../13-agent-memory/README.md) để hiểu các khái niệm bộ nhớ cơ bản. Việc xây dựng, thử nghiệm, đánh giá, và sử dụng các đại lý này có thể tiêu tốn Copilot Credits qua thanh toán theo mức sử dụng.

Kiểm tra giới hạn xem trước trước khi chọn. Trong Foundry, chỉ chọn dây đai khi tạo đại lý; bạn không thể chuyển đổi đại lý hiện có, và không hỗ trợ mang mô hình riêng. Trong Copilot Studio, bạn cũng chọn khi tạo, nhưng tài liệu hiện tại hỗ trợ tạo đại lý dùng dây đai từ đại lý dây đai tiêu chuẩn; không hỗ trợ chuyển lại. Đừng cho rằng hai nền tảng có các tùy chọn di cư giống hệt nhau. Microsoft không khuyến nghị dùng bản xem trước dây đai Foundry cho khối lượng công việc sản xuất.

### Tôi nên chọn loại nào?

> Hỏi: Đại lý của tôi nằm trong Teams hoặc Outlook, và tôi muốn Microsoft vận hành mọi thứ.
>
> Đáp: Chọn đại lý khai báo dùng engine của Microsoft 365 Copilot.

> Hỏi: Tôi muốn đại lý được quản lý nhanh nhất trên Azure.
>
> Đáp: Bắt đầu với đại lý prompt Foundry.

> Hỏi: Đại lý prompt của tôi cần làm việc đa bước với tệp, công cụ và kỹ năng, và xem trước là OK.
>
> Đáp: Xem xét đại lý prompt với dây đai Microsoft Copilot (xem trước).

> Hỏi: Tôi cần khung riêng, trạng thái, middlewares, hoặc điều phối đa đại lý.
>
> Đáp: Chọn đại lý hosted Foundry.

> Hỏi: Tôi cần mô hình và điều phối riêng, nhưng người dùng gặp đại lý trong Microsoft 365 Copilot.
>
> Đáp: Chọn đại lý engine tùy chỉnh.

Nguyên tắc chung: **Muốn Microsoft vận hành trung tâm xử lý? chọn đại lý khai báo hoặc prompt. Cần sở hữu trung tâm xử lý? chọn engine tùy chỉnh hoặc đại lý hosted.** Ở đây, "trung tâm xử lý" nghĩa là điều phối, không chỉ chọn mô hình.

### Kiểm tra kiến thức

**1. Dây đai Microsoft Copilot có phải loại đại lý mới không?**

<details>
<summary>Trả lời</summary>

Không. Đó là lựa chọn runtime; đại lý prompt Foundry vẫn giữ nguyên dạng prompt.
</details>

**2. Loại đại lý Foundry nào triển khai mã Microsoft Agent Framework?**

<details>
<summary>Trả lời</summary>

Đại lý hosted.
</details>

**3. Loại đại lý Microsoft 365 nào sử dụng bộ điều phối của Copilot?**

<details>
<summary>Trả lời</summary>

Đại lý khai báo.
</details>

## Tôi có thể tích hợp trực tiếp các công cụ hệ sinh thái Azure hiện có, hay tôi cần giải pháp độc lập?

Câu trả lời là có, bạn có thể tích hợp trực tiếp các công cụ hệ sinh thái Azure hiện có, đặc biệt với Microsoft Foundry Agent Service vì nó được xây dựng để hoạt động liền mạch với các dịch vụ Azure khác. Ví dụ, bạn có thể tích hợp Bing, Azure AI Search, và Azure Functions. Ngoài ra còn có tích hợp sâu với Microsoft Foundry.

Microsoft Agent Framework cũng tích hợp với dịch vụ Azure thông qua `FoundryChatClient` và nhận diện Azure, cho phép bạn gọi dịch vụ Azure trực tiếp từ công cụ đại lý của mình.

## Mã mẫu

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Có Thêm Câu Hỏi về Các Khung Đại lý AI?

Tham gia [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ các học viên khác, tham dự giờ làm việc và được giải đáp câu hỏi về Đại lý AI.

## Tài liệu tham khảo

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Tổng quan Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">So sánh đại lý khai báo và engine tùy chỉnh của Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Tổng quan Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Đại lý prompt trong Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Sử dụng dây đai Microsoft Copilot với đại lý prompt (xem trước)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Công bố dây đai Microsoft Copilot trong Foundry (28 tháng 10 năm 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Dây đai Microsoft Copilot trong Copilot Studio (xem trước)</a>

## Bài học trước

[Giới thiệu về Đại lý AI và Trường hợp sử dụng](../01-intro-to-ai-agents/README.md)

## Bài học tiếp theo

[Hiểu Các Mẫu Thiết Kế đại lý](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->