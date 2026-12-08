[![Khám phá các Framework Tác tử AI](../../../translated_images/vi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Nhấp vào hình ảnh phía trên để xem video bài học này)_

# Khám phá các Framework Tác tử AI

Framework tác tử AI là các nền tảng phần mềm được thiết kế để đơn giản hóa việc tạo, triển khai và quản lý các tác tử AI. Các framework này cung cấp cho nhà phát triển những thành phần, lớp trừu tượng và công cụ được xây dựng sẵn nhằm tinh giản quá trình phát triển các hệ thống AI phức tạp.

Các framework này giúp nhà phát triển tập trung vào những khía cạnh độc đáo của ứng dụng bằng cách cung cấp các phương pháp chuẩn hóa để giải quyết những thách thức thường gặp trong quá trình phát triển tác tử AI. Chúng tăng cường khả năng mở rộng, khả năng tiếp cận và hiệu quả khi xây dựng các hệ thống AI.

## Giới thiệu 

Bài học này sẽ đề cập đến:

- Framework tác tử AI là gì và chúng giúp nhà phát triển thực hiện được những gì?
- Các nhóm có thể sử dụng chúng như thế nào để nhanh chóng tạo mẫu thử nghiệm, lặp lại và cải thiện khả năng của tác tử?
- Sự khác biệt giữa các framework và công cụ do Microsoft tạo ra là gì (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> và <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Tôi có thể tích hợp trực tiếp các công cụ trong hệ sinh thái Azure hiện có hay cần các giải pháp độc lập?
- Microsoft Foundry Agent Service là gì và dịch vụ này giúp ích cho tôi như thế nào?
- Những loại tác tử Microsoft nào phù hợp với nhu cầu của bạn và Microsoft Copilot harness (bản xem trước) thay đổi môi trường thực thi như thế nào?

## Mục tiêu học tập

Mục tiêu của bài học này là giúp bạn hiểu:

- Vai trò của các Framework tác tử AI trong quá trình phát triển AI.
- Cách tận dụng các Framework tác tử AI để xây dựng các tác tử thông minh.
- Các khả năng chính được hỗ trợ bởi các Framework tác tử AI.
- Sự khác biệt giữa Microsoft Agent Framework và Microsoft Foundry Agent Service.
- Cách chọn loại tác tử Microsoft dựa trên bên chịu trách nhiệm điều phối và môi trường thực thi, cũng như cách phân biệt loại tác tử với Microsoft Copilot harness (bản xem trước).

## Framework tác tử AI là gì và chúng giúp nhà phát triển thực hiện những gì?

Các Framework AI truyền thống có thể giúp bạn tích hợp AI vào ứng dụng và cải thiện các ứng dụng này theo những cách sau:

- **Cá nhân hóa**: AI có thể phân tích hành vi và sở thích của người dùng để đưa ra các đề xuất, nội dung và trải nghiệm được cá nhân hóa.
Ví dụ: Các dịch vụ phát trực tuyến như Netflix sử dụng AI để đề xuất phim và chương trình dựa trên lịch sử xem, qua đó tăng mức độ tương tác và sự hài lòng của người dùng.
- **Tự động hóa và Hiệu quả**: AI có thể tự động hóa các tác vụ lặp đi lặp lại, tinh giản quy trình làm việc và cải thiện hiệu quả vận hành.
Ví dụ: Các ứng dụng dịch vụ khách hàng sử dụng chatbot hỗ trợ AI để xử lý các câu hỏi thường gặp, giảm thời gian phản hồi và giúp nhân viên hỗ trợ có thêm thời gian xử lý các vấn đề phức tạp hơn.
- **Nâng cao Trải nghiệm Người dùng**: AI có thể cải thiện trải nghiệm tổng thể của người dùng bằng cách cung cấp các tính năng thông minh như nhận dạng giọng nói, xử lý ngôn ngữ tự nhiên và văn bản dự đoán.
Ví dụ: Các trợ lý ảo như Siri và Google Assistant sử dụng AI để hiểu và phản hồi lệnh thoại, giúp người dùng tương tác với thiết bị dễ dàng hơn.

### Nghe có vẻ tuyệt vời, phải không? Vậy tại sao chúng ta cần Framework tác tử AI?

Framework tác tử AI không chỉ đơn thuần là các framework AI. Chúng được thiết kế để hỗ trợ tạo ra các tác tử thông minh có thể tương tác với người dùng, các tác tử khác và môi trường nhằm đạt được những mục tiêu cụ thể. Các tác tử này có thể thể hiện hành vi tự chủ, đưa ra quyết định và thích ứng với những điều kiện thay đổi. Hãy cùng xem một số khả năng chính mà các Framework tác tử AI hỗ trợ:

- **Cộng tác và Điều phối Tác tử**: Hỗ trợ tạo nhiều tác tử AI có thể cùng làm việc, giao tiếp và phối hợp để giải quyết các tác vụ phức tạp.
- **Tự động hóa và Quản lý Tác vụ**: Cung cấp cơ chế tự động hóa quy trình làm việc nhiều bước, phân công tác vụ và quản lý tác vụ linh hoạt giữa các tác tử.
- **Hiểu ngữ cảnh và Thích ứng**: Trang bị cho tác tử khả năng hiểu ngữ cảnh, thích ứng với môi trường thay đổi và đưa ra quyết định dựa trên thông tin theo thời gian thực.

Tóm lại, các tác tử cho phép bạn làm được nhiều hơn, đưa tự động hóa lên một tầm cao mới và tạo ra các hệ thống thông minh hơn có thể thích ứng và học hỏi từ môi trường.

## Cách nhanh chóng tạo mẫu thử nghiệm, lặp lại và cải thiện khả năng của tác tử?

Đây là một lĩnh vực thay đổi nhanh chóng, nhưng có một số điểm chung trong hầu hết các Framework tác tử AI có thể giúp bạn nhanh chóng tạo mẫu thử nghiệm và lặp lại, cụ thể là các thành phần mô-đun, công cụ cộng tác và khả năng học theo thời gian thực. Hãy cùng tìm hiểu:

- **Sử dụng các Thành phần Mô-đun**: Các SDK AI cung cấp những thành phần được xây dựng sẵn như trình kết nối AI và bộ nhớ, gọi hàm bằng ngôn ngữ tự nhiên hoặc plugin mã, mẫu lời nhắc và nhiều thành phần khác.
- **Tận dụng Công cụ Cộng tác**: Thiết kế các tác tử với vai trò và tác vụ cụ thể, cho phép chúng kiểm thử và hoàn thiện quy trình làm việc cộng tác.
- **Học theo Thời gian thực**: Triển khai các vòng phản hồi để tác tử học từ các tương tác và điều chỉnh hành vi một cách linh hoạt.

### Sử dụng các Thành phần Mô-đun

Các SDK như Microsoft Agent Framework cung cấp những thành phần được xây dựng sẵn như trình kết nối AI, định nghĩa công cụ và tính năng quản lý tác tử.

**Cách các nhóm có thể sử dụng**: Các nhóm có thể nhanh chóng kết hợp những thành phần này để tạo nguyên mẫu có chức năng mà không cần bắt đầu từ đầu, cho phép thử nghiệm và lặp lại nhanh chóng.

**Cách hoạt động trong thực tế**: Bạn có thể sử dụng trình phân tích cú pháp được xây dựng sẵn để trích xuất thông tin từ dữ liệu đầu vào của người dùng, mô-đun bộ nhớ để lưu trữ và truy xuất dữ liệu, cùng trình tạo lời nhắc để tương tác với người dùng, mà không cần tự xây dựng các thành phần này từ đầu.

**Mã ví dụ**. Hãy xem ví dụ về cách bạn có thể sử dụng Microsoft Agent Framework cùng với `FoundryChatClient` để mô hình phản hồi dữ liệu đầu vào của người dùng bằng cách gọi công cụ:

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

Ví dụ này cho thấy cách bạn có thể tận dụng trình phân tích cú pháp được xây dựng sẵn để trích xuất thông tin quan trọng từ dữ liệu đầu vào của người dùng, chẳng hạn như điểm đi, điểm đến và ngày của yêu cầu đặt chuyến bay. Cách tiếp cận mô-đun này cho phép bạn tập trung vào logic cấp cao.

### Tận dụng Công cụ Cộng tác

Các framework như Microsoft Agent Framework hỗ trợ tạo nhiều tác tử có thể cùng làm việc.

**Cách các nhóm có thể sử dụng**: Các nhóm có thể thiết kế tác tử với vai trò và tác vụ cụ thể, cho phép họ kiểm thử và hoàn thiện quy trình làm việc cộng tác, đồng thời cải thiện hiệu quả tổng thể của hệ thống.

**Cách hoạt động trong thực tế**: Bạn có thể tạo một nhóm tác tử, trong đó mỗi tác tử có một chức năng chuyên biệt, chẳng hạn như truy xuất dữ liệu, phân tích hoặc ra quyết định. Các tác tử này có thể giao tiếp và chia sẻ thông tin để đạt được mục tiêu chung, chẳng hạn như trả lời truy vấn của người dùng hoặc hoàn thành một tác vụ.

**Mã ví dụ (Microsoft Agent Framework)**:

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

Đoạn mã trước cho thấy cách bạn có thể tạo một tác vụ có nhiều tác tử cùng làm việc để phân tích dữ liệu. Mỗi tác tử thực hiện một chức năng cụ thể và tác vụ được thực thi bằng cách điều phối các tác tử để đạt được kết quả mong muốn. Bằng cách tạo các tác tử riêng biệt với vai trò chuyên biệt, bạn có thể cải thiện hiệu quả và hiệu suất của tác vụ.

### Học theo Thời gian thực

Các framework tiên tiến cung cấp khả năng hiểu và thích ứng với ngữ cảnh theo thời gian thực.

**Cách các nhóm có thể sử dụng**: Các nhóm có thể triển khai các vòng phản hồi để tác tử học từ các tương tác và điều chỉnh hành vi một cách linh hoạt, qua đó liên tục cải thiện và hoàn thiện các khả năng.

**Cách hoạt động trong thực tế**: Tác tử có thể phân tích phản hồi của người dùng, dữ liệu môi trường và kết quả tác vụ để cập nhật cơ sở tri thức, điều chỉnh thuật toán ra quyết định và cải thiện hiệu suất theo thời gian. Quá trình học lặp này cho phép tác tử thích ứng với những điều kiện và sở thích thay đổi của người dùng, nâng cao hiệu quả tổng thể của hệ thống.

## Sự khác biệt giữa Microsoft Agent Framework và Microsoft Foundry Agent Service là gì?

Có nhiều cách để so sánh các phương pháp này, nhưng hãy cùng xem một số khác biệt chính về thiết kế, khả năng và trường hợp sử dụng mục tiêu:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework cung cấp SDK để xây dựng tác tử và quy trình làm việc đa tác tử. `FoundryChatClient` kết nối ứng dụng của bạn với một mô hình được triển khai trong dự án Foundry; nó không tạo hoặc xuất bản tác tử do Foundry quản lý. Mã và công cụ chạy trong tiến trình gọi, còn danh tính Azure cung cấp quyền truy cập không cần khóa.

**Trường hợp sử dụng**: Xây dựng các tác tử AI sẵn sàng cho môi trường sản xuất, có sử dụng công cụ, quy trình làm việc nhiều bước và các tình huống tích hợp doanh nghiệp.

Sau đây là một số khái niệm cốt lõi quan trọng của Microsoft Agent Framework:

- **Tác tử**. `FoundryChatClient` là ứng dụng khách mô hình. Việc gọi `provider.as_agent()` tạo một tác tử Agent Framework trong ứng dụng của bạn, được cấu hình bằng tên, chỉ dẫn và công cụ. Tác tử có thể:
  - **Xử lý tin nhắn của người dùng** và tạo phản hồi bằng cách sử dụng mô hình được triển khai trong dự án Foundry của bạn.
  - **Gọi công cụ** tự động dựa trên ngữ cảnh hội thoại.
  - **Tiếp tục hội thoại** khi ứng dụng của bạn sử dụng lại cùng một luồng.

  Sau đây là đoạn mã minh họa cách tạo một tác tử:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Công cụ**. Framework hỗ trợ định nghĩa công cụ dưới dạng các hàm Python mà tác tử có thể tự động gọi. Công cụ được đăng ký khi tạo tác tử:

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

- **Điều phối Đa tác tử**. Bạn có thể tạo nhiều tác tử với các chuyên môn khác nhau và điều phối công việc của chúng:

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

- **Tích hợp Azure Identity**. Framework sử dụng `AzureCliCredential` (hoặc `DefaultAzureCredential`) để xác thực an toàn, không cần khóa, loại bỏ nhu cầu quản lý trực tiếp khóa API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (trước đây là Azure AI Agent Service) là một nền tảng được quản lý để xây dựng, triển khai và mở rộng quy mô tác tử. Dịch vụ này hỗ trợ tác tử lời nhắc, tác tử lời nhắc dựa trên giọng nói và tác tử được lưu trữ, cùng các mô hình và công cụ được Microsoft Foundry hỗ trợ.

Foundry cung cấp danh tính, khả năng mở rộng và khả năng quan sát. Việc bạn chọn loại tác tử nào sẽ quyết định Foundry quản lý khâu điều phối hay chạy mã tác tử của riêng bạn.

Sổ tay Python chính chạy tác tử trong kernel của bạn và gửi yêu cầu đến Responses API của dự án. Để chạy tác tử trong Foundry, hãy tạo tác tử lời nhắc được quản lý hoặc triển khai mã framework của bạn dưới dạng tác tử được lưu trữ.

### Tạo tác tử lời nhắc được quản lý

Không giống `provider.as_agent()`, `project.agents.create_version()` lưu một định nghĩa có phiên bản trong dự án của bạn. Ví dụ này sử dụng cấu hình từ [Thiết lập Khóa học](../00-course-setup/README.md). Ví dụ đặt hai câu hỏi cho trợ lý thực đơn trong cùng một cuộc hội thoại, sau đó xóa cuộc hội thoại và phiên bản đã tạo.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Tạo tác tử lời nhắc bằng Microsoft Copilot harness (bản xem trước)

Harness là môi trường thực thi tùy chọn dành cho **một tác tử lời nhắc mới**, không phải một loại tác tử khác. Chạy [mẫu tạo và gọi harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) từ thư mục gốc của kho lưu trữ sau khi hoàn thành [Thiết lập Khóa học](../00-course-setup/README.md). Mẫu này sử dụng điểm cuối dự án và triển khai mô hình trong `.env`, tạo một tác tử lời nhắc có tên duy nhất, gọi tác tử thông qua ứng dụng khách Responses dành riêng cho tác tử, sau đó xóa cuộc hội thoại và tác tử.

Mẫu yêu cầu harness tạo và đọc một lịch trình hư cấu trong không gian làm việc biệt lập của nó. Các công cụ không gian làm việc tích hợp được bật theo mặc định, nhưng khả năng sử dụng mô hình và công cụ phụ thuộc vào khu vực dự án và chính sách dịch vụ. Dự án cần có vai trò **Foundry User**, còn mô hình phải hỗ trợ suy luận và gọi công cụ trong khu vực hỗ trợ harness. Các tính năng bản xem trước có thể thay đổi và Microsoft không khuyến nghị sử dụng bản xem trước Foundry harness trong môi trường sản xuất. Harness yêu cầu một cuộc hội thoại tường minh và điểm cuối dành riêng cho tác tử; không thay thế nó bằng điểm cuối Responses cấp dự án hoặc `previous_response_id`.

### Triển khai tác tử được lưu trữ

Tác tử được lưu trữ chạy mã framework của bạn trong Foundry. Không giống ví dụ về tác tử lời nhắc ở trên, phương pháp này đóng gói và triển khai mã ứng dụng, đồng thời cần có vai trò **Foundry Project Manager**, dự án/mô hình tương thích và các điều kiện tiên quyết cho tác tử được lưu trữ như Application Insights. Hãy làm theo [hướng dẫn bắt đầu nhanh về tác tử được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) và [mẫu Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) để thực hiện quy trình tạo, triển khai, gọi và dọn dẹp từ đầu đến cuối theo hướng dẫn hiện hành.

[Responses host LangGraph ở Bài học 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) hiện có minh họa cách mã framework có thể phục vụ giao thức Responses tại máy cục bộ; bản thân nó không phải là một triển khai Foundry. Xem [Bài học 16](../16-deploying-scalable-agents/README.md) để biết các mẫu triển khai cho môi trường sản xuất.

### Các khái niệm cốt lõi

- **Phiên bản tác tử**: mô hình, chỉ dẫn và công cụ được lưu trữ trong Foundry. Tham chiếu tác tử theo tên cho phép dịch vụ sử dụng định nghĩa đó trong mỗi lượt.
- **Cuộc hội thoại**: lịch sử phía dịch vụ được chia sẻ giữa cả hai lệnh gọi. Việc sử dụng lại ID của cuộc hội thoại cho phép trợ lý thực đơn hiểu “nó” ám chỉ điều gì.
- **Phản hồi**: kết quả của một lượt, có thể bao gồm văn bản và lệnh gọi công cụ. Đọc `output_text` để nhận câu trả lời dạng văn bản.

Xem [hướng dẫn bắt đầu nhanh về tác tử lời nhắc của Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) để tìm hiểu vòng đời dịch vụ và các ví dụ bằng những ngôn ngữ khác.

**Trường hợp sử dụng**: Microsoft Foundry Agent Service được thiết kế cho các ứng dụng doanh nghiệp cần triển khai tác tử AI an toàn, có khả năng mở rộng và linh hoạt.

## Sự khác biệt giữa các phương pháp này là gì?
 
Có vẻ như hai phương pháp này trùng lặp, nhưng vẫn có một số khác biệt chính về thiết kế, khả năng và trường hợp sử dụng mục tiêu:
 
- **Microsoft Agent Framework (MAF)**: Là SDK sẵn sàng cho môi trường sản xuất để xây dựng tác tử AI. SDK này cung cấp API tinh gọn để tạo tác tử có khả năng gọi công cụ, quản lý hội thoại và tích hợp Azure Identity.
- **Microsoft Foundry Agent Service**: Là nền tảng và dịch vụ triển khai tác tử trong Microsoft Foundry. Dịch vụ này cung cấp khả năng kết nối tích hợp sẵn với các dịch vụ như Azure OpenAI, Azure AI Search, Bing Search và thực thi mã.
 
Vẫn chưa biết nên chọn giải pháp nào?

### Trường hợp sử dụng
 
Hãy cùng xem liệu chúng tôi có thể giúp bạn bằng cách điểm qua một số trường hợp sử dụng phổ biến:
 
> H: Tôi đang xây dựng các ứng dụng tác tử AI cho môi trường sản xuất và muốn bắt đầu nhanh chóng
>

>Đ: Microsoft Agent Framework là một lựa chọn tuyệt vời. Framework này cung cấp API đơn giản theo phong cách Python thông qua `FoundryChatClient`, cho phép bạn định nghĩa tác tử cùng công cụ và chỉ dẫn chỉ bằng vài dòng mã.

>H: Tôi cần triển khai cấp doanh nghiệp với các tích hợp Azure như Search và thực thi mã
>
> A: Microsoft Foundry Agent Service là lựa chọn phù hợp nhất. Đây là dịch vụ nền tảng cung cấp các khả năng tích hợp sẵn cho nhiều mô hình, Azure AI Search, Bing Search và Azure Functions. Dịch vụ này giúp bạn dễ dàng xây dựng tác nhân trong Foundry Portal và triển khai chúng ở quy mô lớn.
 
> Q: Tôi vẫn còn bối rối, chỉ cần cho tôi một lựa chọn thôi
>
> A: Hãy bắt đầu với Microsoft Agent Framework để xây dựng tác nhân, sau đó dùng Microsoft Foundry Agent Service khi bạn cần triển khai và mở rộng quy mô trong môi trường sản xuất. Cách tiếp cận này cho phép bạn nhanh chóng lặp lại logic của tác nhân, đồng thời có lộ trình rõ ràng để triển khai ở quy mô doanh nghiệp.
 
Hãy tóm tắt những điểm khác biệt chính trong bảng:

| Framework | Trọng tâm | Khái niệm cốt lõi | Trường hợp sử dụng |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK tác nhân tinh gọn, hỗ trợ gọi công cụ | Tác nhân, Công cụ, Azure Identity | Xây dựng tác nhân AI, sử dụng công cụ, quy trình làm việc nhiều bước |
| Microsoft Foundry Agent Service | Mô hình linh hoạt, bảo mật doanh nghiệp, tạo mã, gọi công cụ | Tính mô-đun, Cộng tác, Điều phối quy trình | Triển khai tác nhân AI an toàn, có khả năng mở rộng và linh hoạt |

## Tổng quan về các loại tác nhân của Microsoft

Microsoft phân loại tác nhân theo nền tảng, vì vậy cùng một từ có thể mô tả những lựa chọn khác nhau. Hãy bắt đầu với một câu hỏi: **ai chịu trách nhiệm về việc điều phối và môi trường chạy — Microsoft hay bạn?** Điều phối là quyết định việc tiếp theo sẽ diễn ra như thế nào: gọi mô hình, sử dụng công cụ hay giao việc cho bên khác. Môi trường chạy là môi trường thực hiện những bước đó.

Hãy phân biệt câu hỏi đó với các loại tác nhân dựa trên hành vi trong Bài học 01. Một trợ lý du lịch hướng đến mục tiêu có thể sử dụng nhiều nền tảng Microsoft khác nhau. Ở đây, bạn đang chọn cách xây dựng và chạy tác nhân, chứ không thay đổi mục tiêu của nó. Trước tiên, hãy quyết định bạn cần chịu trách nhiệm đến mức nào đối với quá trình thực thi của tác nhân, sau đó so sánh các lựa chọn nền tảng.

### Microsoft 365 Copilot

Nếu người dùng của bạn làm việc trong Microsoft 365 Copilot, hãy chọn giữa việc mở rộng công cụ riêng của Copilot và kết nối một tác nhân có công cụ riêng. Cả hai cách đều có thể đưa tác nhân đến nơi mọi người làm việc; điểm khác biệt quan trọng là ai kiểm soát mô hình và việc điều phối của tác nhân.

| Loại | Mô tả | Ai vận hành | Xây dựng bằng |
| --- | --- | --- | --- |
| Tác nhân khai báo | Bổ sung hướng dẫn, kiến thức và hành động của bạn vào bộ điều phối và các mô hình của Copilot. Kế thừa các yêu cầu về bảo mật, tuân thủ và AI có trách nhiệm của Microsoft 365. | Microsoft vận hành công cụ trong Microsoft 365. Không cần lưu trữ tác nhân bổ sung. | Agent Builder hoặc Copilot Studio; Work IQ Dev Tools hiện là khuyến nghị cho các trường hợp chuyên nghiệp được hỗ trợ. |
| Tác nhân có công cụ tùy chỉnh | Cho phép bạn chọn mô hình, cách điều phối, kiến thức và kỹ năng cho các tình huống phức tạp, tự chủ hoặc giữa các tác nhân. | Công cụ bạn chọn chạy bên ngoài hệ thống điều phối tích hợp sẵn của Copilot. Các giải pháp tùy chỉnh cần được lưu trữ bên ngoài Microsoft 365; Copilot Studio cung cấp một lựa chọn được quản lý. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Đừng chỉ chọn dựa trên ứng dụng nơi tác nhân xuất hiện. Trải nghiệm trong Teams hoặc Outlook không tự động đồng nghĩa với tác nhân khai báo. Nếu bạn cần dùng mô hình và cách điều phối riêng cho trải nghiệm đó, hãy cân nhắc tác nhân có công cụ tùy chỉnh. Với công cụ tùy chỉnh, bạn cũng chịu trách nhiệm bảo đảm giải pháp đáp ứng các yêu cầu về bảo mật, tuân thủ và AI có trách nhiệm.

### Microsoft Foundry Agent Service

Trong Azure, Foundry Agent Service đưa ra lựa chọn tương tự giữa cấu hình và mã. Hãy chọn tác nhân lời nhắc khi hướng dẫn, mô hình và công cụ đáp ứng nhu cầu của bạn. Hãy chọn tác nhân được lưu trữ khi ứng dụng của bạn cần cung cấp framework và cách điều phối.

| Loại | Mô tả | Ai vận hành | Chọn khi |
| --- | --- | --- | --- |
| Tác nhân lời nhắc | Cấu hình có phiên bản gồm mô hình, hướng dẫn và công cụ, được gọi thông qua Responses API. | Foundry vận hành việc điều phối và môi trường chạy. | Bạn muốn có lộ trình nhanh nhất mà không cần triển khai mã điều phối. |
| Tác nhân lời nhắc với Microsoft Copilot harness (bản xem trước) | Cùng loại tác nhân lời nhắc, nhưng có thêm tùy chọn môi trường chạy harness được quản lý. | Foundry vận hành harness và không gian làm việc biệt lập của nó. | Bạn cần khả năng xử lý tệp, công cụ hoặc kỹ năng nhiều bước được hỗ trợ và chấp nhận các giới hạn của bản xem trước. |
| Tác nhân lời nhắc dựa trên giọng nói | Tác nhân giọng nói theo thời gian thực được kết nối thông qua Voice Live. | Foundry quản lý việc điều phối giọng nói. | Bạn cần tương tác bằng lời nói mà không phải lưu trữ phần điều phối giọng nói. |
| Tác nhân được lưu trữ | Mã và framework của bạn, chẳng hạn như Microsoft Agent Framework hoặc LangGraph, chạy trong một vùng chứa. | Bạn sở hữu logic của tác nhân; Foundry cung cấp điểm cuối, danh tính, khả năng mở rộng và khả năng quan sát. | Bạn cần framework, trạng thái, middleware hoặc khả năng điều phối nhiều tác nhân của riêng mình. Đây là lộ trình triển khai dành cho mã Agent Framework trong khóa học. |

Gọi Foundry không yêu cầu phải có tác nhân đã lưu. Hãy gọi trực tiếp Responses API nếu ứng dụng của bạn cung cấp mô hình, hướng dẫn và công cụ trong mỗi yêu cầu. Phân biệt lựa chọn này với tác nhân lời nhắc đã lưu: định nghĩa tác nhân nằm trong ứng dụng của bạn thay vì trong tài nguyên tác nhân có phiên bản của Foundry.

> [!NOTE]
> Các quy trình làm việc khai báo của Foundry (bản xem trước) đã ngừng hoạt động vào ngày 1 tháng 12 năm 2026. Thay vào đó, hãy dùng cách điều phối dựa trên mã với Microsoft Agent Framework. Việc ngừng hoạt động này không ảnh hưởng đến cách điều phối dựa trên mã trong các tác nhân được lưu trữ. Xem [hướng dẫn di chuyển quy trình làm việc](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — một môi trường chạy, không phải loại tác nhân mới

Harness là công cụ bao quanh mô hình và chạy vòng lặp của tác nhân. **Microsoft Copilot harness (bản xem trước)** quyết định bước tiếp theo trong lúc chạy, gọi công cụ, áp dụng kỹ năng, thao tác với tệp trong môi trường sandbox và giao nhiệm vụ cho các tác nhân con. Microsoft vận hành vòng lặp và môi trường sandbox đó; bạn cung cấp kiến thức, kỹ năng và công cụ.

**Trong Foundry (bản xem trước công khai)**, được công bố vào ngày 28 tháng 10 năm 2026, harness là môi trường chạy tùy chọn cho các tác nhân lời nhắc. Tài nguyên của bạn vẫn là tác nhân lời nhắc và bạn vẫn gọi nó thông qua Responses API. Việc chọn môi trường chạy này không biến tác nhân của bạn thành tác nhân được lưu trữ.

Tính năng này bổ sung các công cụ hệ thống tệp, shell, tìm nạp web và tác nhân con được tích hợp sẵn, cùng với các công cụ MCP được hỗ trợ và kỹ năng có thể tái sử dụng, được đóng gói thành thư mục với `SKILL.md`. Mỗi cuộc hội thoại có một không gian làm việc sandbox riêng. Hãy liên hệ ý tưởng này với [kỹ thuật ngữ cảnh trong Bài học 12](../12-context-engineering/README.md): kỹ năng cung cấp cho tác nhân các quy trình có thể tái sử dụng và ngữ cảnh hỗ trợ để thực hiện công việc.

**Trong Copilot Studio (bản xem trước)**, harness là lựa chọn thay thế cho harness tiêu chuẩn. Mô tả tác nhân bằng ngôn ngữ tự nhiên thay vì tạo các chủ đề hội thoại tường minh. Kỹ năng thay thế công cụ lời nhắc, hook thay thế chủ đề và trình thông dịch mã được tích hợp sẵn. Bộ nhớ (bản xem trước) bổ sung ngữ cảnh từ các tương tác trước đó; xem [Bài học 13](../13-agent-memory/README.md) để tìm hiểu các khái niệm cơ bản về bộ nhớ. Việc xây dựng, kiểm thử, đánh giá và sử dụng các tác nhân này có thể tiêu tốn Copilot Credits thông qua hình thức thanh toán theo mức sử dụng.

Hãy kiểm tra các giới hạn của bản xem trước trước khi chọn. Trong Foundry, chỉ chọn harness khi tạo tác nhân; bạn không thể chuyển đổi tác nhân hiện có và tính năng tự mang mô hình của riêng mình không được hỗ trợ. Trong Copilot Studio, bạn cũng chọn khi tạo tác nhân, nhưng tài liệu hiện tại hỗ trợ tạo tác nhân dùng harness từ tác nhân dùng harness tiêu chuẩn; không hỗ trợ chuyển ngược lại. Đừng cho rằng hai nền tảng có các tùy chọn di chuyển giống nhau. Microsoft không khuyến nghị dùng bản xem trước Foundry harness cho khối lượng công việc sản xuất.

### Tôi nên chọn loại nào?

> Q: Tác nhân của tôi hoạt động trong Teams hoặc Outlook và tôi muốn Microsoft vận hành mọi thứ.
>
> A: Hãy chọn tác nhân khai báo sử dụng công cụ của Microsoft 365 Copilot.

> Q: Tôi muốn có tác nhân được quản lý nhanh nhất trong Azure.
>
> A: Hãy bắt đầu với tác nhân lời nhắc của Foundry.

> Q: Tác nhân lời nhắc của tôi cần xử lý nhiều bước với tệp, công cụ và kỹ năng, và tôi chấp nhận dùng bản xem trước.
>
> A: Hãy cân nhắc tác nhân lời nhắc với Microsoft Copilot harness (bản xem trước).

> Q: Tôi cần framework, trạng thái, middleware hoặc khả năng điều phối nhiều tác nhân của riêng mình.
>
> A: Hãy chọn tác nhân được lưu trữ của Foundry.

> Q: Tôi cần mô hình và cách điều phối của riêng mình, nhưng người dùng tương tác với tác nhân trong Microsoft 365 Copilot.
>
> A: Hãy chọn tác nhân có công cụ tùy chỉnh.

Quy tắc chung: **Muốn Microsoft vận hành bộ não? Hãy chọn tác nhân khai báo hoặc tác nhân lời nhắc. Cần sở hữu bộ não? Hãy chọn tác nhân có công cụ tùy chỉnh hoặc tác nhân được lưu trữ.** Ở đây, “bộ não” nghĩa là việc điều phối, không chỉ là lựa chọn mô hình.

### Kiểm tra kiến thức

**1. Microsoft Copilot harness có phải là loại tác nhân mới không?**

<details>
<summary>Đáp án</summary>

Không. Đây là lựa chọn về môi trường chạy; tác nhân lời nhắc của Foundry vẫn là tác nhân lời nhắc.
</details>

**2. Loại tác nhân Foundry nào triển khai mã Microsoft Agent Framework?**

<details>
<summary>Đáp án</summary>

Tác nhân được lưu trữ.
</details>

**3. Loại tác nhân Microsoft 365 nào sử dụng bộ điều phối riêng của Copilot?**

<details>
<summary>Đáp án</summary>

Tác nhân khai báo.
</details>

## Tôi có thể tích hợp trực tiếp các công cụ trong hệ sinh thái Azure hiện có hay cần các giải pháp độc lập?

Câu trả lời là có, bạn có thể tích hợp trực tiếp các công cụ trong hệ sinh thái Azure hiện có, đặc biệt là với Microsoft Foundry Agent Service, vì dịch vụ này được xây dựng để hoạt động liền mạch với các dịch vụ Azure khác. Ví dụ: bạn có thể tích hợp Bing, Azure AI Search và Azure Functions. Dịch vụ này cũng tích hợp sâu với Microsoft Foundry.

Microsoft Agent Framework cũng tích hợp với các dịch vụ Azure thông qua `FoundryChatClient` và Azure identity, cho phép bạn gọi trực tiếp các dịch vụ Azure từ công cụ của tác nhân.

## Mã mẫu

Đối với notebook Foundry, hãy hoàn tất [các bước thiết lập khóa học và kiểm tra đăng nhập](../00-course-setup/README.md#verify-your-setup). Notebook Azure OpenAI riêng biệt gọi trực tiếp một mô hình; chạy thành công notebook đó không kiểm tra quyền truy cập vào dự án Foundry của bạn.

- Bài tập trên cổng thông tin: [Tạo tác nhân trong Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Tạo và gọi tác nhân lời nhắc Foundry với Copilot harness (bản xem trước)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Triển khai tác nhân Agent Framework được lưu trữ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Bạn còn câu hỏi nào về các framework tác nhân AI?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và nhận câu trả lời cho các câu hỏi về Tác nhân AI.

## Tài liệu tham khảo

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Tổng quan về Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">So sánh tác nhân khai báo và tác nhân có công cụ tùy chỉnh của Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Tổng quan về Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Tác nhân lời nhắc trong Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Triển khai tác nhân được lưu trữ</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Ví dụ về tác nhân được lưu trữ bằng Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Sử dụng Microsoft Copilot harness với tác nhân lời nhắc (bản xem trước)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Thông báo về Microsoft Copilot harness trong Foundry (28 tháng 10 năm 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness trong Copilot Studio (bản xem trước)</a>

## Bài học trước

[Giới thiệu về tác nhân AI và các trường hợp sử dụng tác nhân](../01-intro-to-ai-agents/README.md)

## Bài học tiếp theo

[Tìm hiểu các mẫu thiết kế tác tử](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->