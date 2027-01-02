[![Khám phá các framework tác tử AI](../../../translated_images/vi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

# Khám phá các framework tác tử AI

Framework tác tử AI là các nền tảng phần mềm được thiết kế để đơn giản hóa việc tạo, triển khai và quản lý tác tử AI. Những framework này cung cấp các thành phần, lớp trừu tượng và công cụ dựng sẵn giúp hợp lý hóa quá trình phát triển các hệ thống AI phức tạp.

Những framework này giúp nhà phát triển tập trung vào các khía cạnh riêng của ứng dụng bằng cách cung cấp những phương pháp tiêu chuẩn cho các thách thức thường gặp trong quá trình phát triển tác tử AI. Chúng nâng cao khả năng mở rộng, tính dễ tiếp cận và hiệu quả khi xây dựng hệ thống AI.

## Giới thiệu 

Bài học này sẽ đề cập đến:

- Framework tác tử AI là gì và giúp nhà phát triển thực hiện được những gì?
- Các nhóm có thể sử dụng chúng như thế nào để nhanh chóng tạo nguyên mẫu, lặp lại và cải thiện các khả năng của tác tử?
- Sự khác biệt giữa các framework và công cụ do Microsoft tạo ra là gì (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> và <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Tôi có thể tích hợp trực tiếp các công cụ trong hệ sinh thái Azure hiện có của mình không, hay cần các giải pháp độc lập?
- Microsoft Foundry Agent Service là gì và dịch vụ này giúp ích cho tôi như thế nào?
- Những loại tác tử Microsoft nào phù hợp với nhu cầu của bạn và Microsoft Copilot harness (bản xem trước) thay đổi thời gian chạy như thế nào?

## Mục tiêu học tập

Mục tiêu của bài học này là giúp bạn hiểu:

- Vai trò của framework tác tử AI trong quá trình phát triển AI.
- Cách tận dụng framework tác tử AI để xây dựng các tác tử thông minh.
- Các khả năng chính mà framework tác tử AI mang lại.
- Sự khác biệt giữa Microsoft Agent Framework và Microsoft Foundry Agent Service.
- Cách chọn loại tác tử Microsoft dựa trên bên sở hữu khả năng điều phối và thời gian chạy, đồng thời phân biệt loại tác tử với Microsoft Copilot harness (bản xem trước).

## Framework tác tử AI là gì và giúp nhà phát triển thực hiện được những gì?

Các framework AI truyền thống có thể giúp bạn tích hợp AI vào ứng dụng và cải thiện những ứng dụng này theo các cách sau:

- **Cá nhân hóa**: AI có thể phân tích hành vi và sở thích của người dùng để đưa ra các đề xuất, nội dung và trải nghiệm được cá nhân hóa.
Ví dụ: Các dịch vụ phát trực tuyến như Netflix sử dụng AI để đề xuất phim điện ảnh và chương trình dựa trên lịch sử xem, giúp tăng mức độ tương tác và sự hài lòng của người dùng.
- **Tự động hóa và hiệu quả**: AI có thể tự động hóa các tác vụ lặp đi lặp lại, hợp lý hóa quy trình làm việc và cải thiện hiệu quả vận hành.
Ví dụ: Các ứng dụng dịch vụ khách hàng sử dụng chatbot hỗ trợ AI để xử lý những câu hỏi thường gặp, giảm thời gian phản hồi và giúp nhân viên hỗ trợ khách hàng tập trung vào các vấn đề phức tạp hơn.
- **Nâng cao trải nghiệm người dùng**: AI có thể cải thiện trải nghiệm tổng thể của người dùng bằng cách cung cấp các tính năng thông minh như nhận dạng giọng nói, xử lý ngôn ngữ tự nhiên và văn bản dự đoán.
Ví dụ: Các trợ lý ảo như Siri và Google Assistant sử dụng AI để hiểu và phản hồi lệnh thoại, giúp người dùng tương tác với thiết bị dễ dàng hơn.

### Nghe có vẻ tuyệt vời, vậy tại sao chúng ta cần framework tác tử AI?

Framework tác tử AI không chỉ đơn thuần là framework AI. Chúng được thiết kế để tạo ra các tác tử thông minh có thể tương tác với người dùng, các tác tử khác và môi trường nhằm đạt được những mục tiêu cụ thể. Các tác tử này có thể thể hiện hành vi tự chủ, đưa ra quyết định và thích ứng với những điều kiện thay đổi. Hãy cùng xem một số khả năng chính mà framework tác tử AI mang lại:

- **Cộng tác và điều phối tác tử**: Cho phép tạo nhiều tác tử AI có thể cùng làm việc, giao tiếp và phối hợp để giải quyết các tác vụ phức tạp.
- **Tự động hóa và quản lý tác vụ**: Cung cấp cơ chế tự động hóa quy trình làm việc nhiều bước, ủy quyền tác vụ và quản lý tác vụ linh hoạt giữa các tác tử.
- **Hiểu ngữ cảnh và thích ứng**: Trang bị cho tác tử khả năng hiểu ngữ cảnh, thích ứng với môi trường thay đổi và đưa ra quyết định dựa trên thông tin theo thời gian thực.

Tóm lại, tác tử giúp bạn làm được nhiều việc hơn, đưa tự động hóa lên một tầm cao mới và tạo ra các hệ thống thông minh hơn có thể thích ứng cũng như học hỏi từ môi trường.

## Làm thế nào để nhanh chóng tạo nguyên mẫu, lặp lại và cải thiện các khả năng của tác tử?

Đây là một lĩnh vực phát triển nhanh, nhưng hầu hết các framework tác tử AI đều có một số điểm chung giúp bạn nhanh chóng tạo nguyên mẫu và lặp lại, cụ thể là các thành phần mô-đun, công cụ cộng tác và khả năng học theo thời gian thực. Hãy cùng tìm hiểu:

- **Sử dụng các thành phần mô-đun**: SDK AI cung cấp các thành phần dựng sẵn như trình kết nối AI và bộ nhớ, gọi hàm bằng ngôn ngữ tự nhiên hoặc plugin mã, mẫu lời nhắc, v.v.
- **Tận dụng công cụ cộng tác**: Thiết kế tác tử với các vai trò và tác vụ cụ thể, cho phép chúng kiểm thử và hoàn thiện quy trình làm việc cộng tác.
- **Học theo thời gian thực**: Triển khai các vòng phản hồi để tác tử học hỏi từ tương tác và điều chỉnh hành vi một cách linh hoạt.

### Sử dụng các thành phần mô-đun

Các SDK như Microsoft Agent Framework cung cấp những thành phần dựng sẵn như trình kết nối AI, định nghĩa công cụ và tính năng quản lý tác tử.

**Cách các nhóm có thể sử dụng những thành phần này**: Các nhóm có thể nhanh chóng kết hợp những thành phần này để tạo nguyên mẫu hoạt động mà không cần bắt đầu từ đầu, nhờ đó thử nghiệm và lặp lại nhanh chóng.

**Cách hoạt động trên thực tế**: Bạn có thể sử dụng trình phân tích cú pháp dựng sẵn để trích xuất thông tin từ dữ liệu đầu vào của người dùng, mô-đun bộ nhớ để lưu trữ và truy xuất dữ liệu, cũng như trình tạo lời nhắc để tương tác với người dùng mà không cần tự xây dựng các thành phần này từ đầu.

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

Ví dụ này cho thấy cách bạn có thể tận dụng trình phân tích cú pháp dựng sẵn để trích xuất thông tin quan trọng từ dữ liệu đầu vào của người dùng, chẳng hạn như điểm đi, điểm đến và ngày bay trong yêu cầu đặt vé máy bay. Cách tiếp cận mô-đun này cho phép bạn tập trung vào logic cấp cao.

### Tận dụng công cụ cộng tác

Các framework như Microsoft Agent Framework hỗ trợ tạo nhiều tác tử có thể cùng làm việc với nhau.

**Cách các nhóm có thể sử dụng những công cụ này**: Các nhóm có thể thiết kế tác tử với các vai trò và tác vụ cụ thể, cho phép họ kiểm thử và hoàn thiện quy trình làm việc cộng tác, đồng thời nâng cao hiệu quả tổng thể của hệ thống.

**Cách hoạt động trên thực tế**: Bạn có thể tạo một nhóm tác tử, trong đó mỗi tác tử đảm nhiệm một chức năng chuyên biệt như truy xuất dữ liệu, phân tích hoặc ra quyết định. Các tác tử này có thể giao tiếp và chia sẻ thông tin để đạt được mục tiêu chung, chẳng hạn như trả lời câu hỏi của người dùng hoặc hoàn thành một tác vụ.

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

Đoạn mã trước đó cho thấy cách bạn có thể tạo một tác vụ có nhiều tác tử cùng làm việc để phân tích dữ liệu. Mỗi tác tử thực hiện một chức năng cụ thể và tác vụ được thực thi bằng cách điều phối các tác tử để đạt được kết quả mong muốn. Bằng cách tạo các tác tử chuyên biệt với những vai trò riêng, bạn có thể nâng cao hiệu quả và hiệu suất thực hiện tác vụ.

### Học theo thời gian thực

Các framework nâng cao cung cấp khả năng hiểu ngữ cảnh và thích ứng theo thời gian thực.

**Cách các nhóm có thể sử dụng những công cụ này**: Các nhóm có thể triển khai các vòng phản hồi để tác tử học hỏi từ tương tác và điều chỉnh hành vi một cách linh hoạt, từ đó liên tục cải thiện và hoàn thiện các khả năng.

**Cách hoạt động trên thực tế**: Tác tử có thể phân tích phản hồi của người dùng, dữ liệu môi trường và kết quả tác vụ để cập nhật cơ sở tri thức, điều chỉnh thuật toán ra quyết định và cải thiện hiệu suất theo thời gian. Quá trình học tập lặp đi lặp lại này cho phép tác tử thích ứng với các điều kiện thay đổi và sở thích của người dùng, qua đó nâng cao hiệu quả tổng thể của hệ thống.

## Sự khác biệt giữa Microsoft Agent Framework và Microsoft Foundry Agent Service là gì?

Có nhiều cách để so sánh những phương pháp này, nhưng hãy cùng xem một số khác biệt chính về thiết kế, khả năng và trường hợp sử dụng mục tiêu:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework cung cấp SDK để xây dựng tác tử và quy trình làm việc đa tác tử. `FoundryChatClient` kết nối ứng dụng của bạn với một triển khai mô hình trong dự án Foundry; công cụ này không tạo hoặc phát hành tác tử do Foundry quản lý. Mã và công cụ chạy trong tiến trình gọi, còn danh tính Azure cung cấp quyền truy cập không cần khóa.

**Trường hợp sử dụng**: Xây dựng tác tử AI sẵn sàng cho môi trường sản xuất, có khả năng sử dụng công cụ, thực hiện quy trình nhiều bước và tích hợp với doanh nghiệp.

Sau đây là một số khái niệm cốt lõi quan trọng của Microsoft Agent Framework:

- **Tác tử**. `FoundryChatClient` là ứng dụng khách mô hình. Việc gọi `provider.as_agent()` sẽ tạo một tác tử Agent Framework trong ứng dụng của bạn, được cấu hình bằng tên, chỉ dẫn và công cụ. Tác tử có thể:
  - **Xử lý tin nhắn của người dùng** và tạo câu trả lời bằng cách sử dụng một triển khai mô hình trong dự án Foundry của bạn.
  - **Gọi công cụ** tự động dựa trên ngữ cảnh cuộc hội thoại.
  - **Tiếp tục cuộc hội thoại** khi ứng dụng của bạn sử dụng lại cùng một luồng.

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

- **Công cụ**. Framework hỗ trợ định nghĩa công cụ dưới dạng hàm Python mà tác tử có thể tự động gọi. Công cụ được đăng ký khi tạo tác tử:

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

- **Điều phối đa tác tử**. Bạn có thể tạo nhiều tác tử với các chuyên môn khác nhau và điều phối công việc của chúng:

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

- **Tích hợp danh tính Azure**. Framework sử dụng `AzureCliCredential` (hoặc `DefaultAzureCredential`) để xác thực an toàn mà không cần khóa, loại bỏ nhu cầu quản lý trực tiếp khóa API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (trước đây là Azure AI Agent Service) là một nền tảng được quản lý để xây dựng, triển khai và mở rộng quy mô tác tử. Nền tảng hỗ trợ tác tử lời nhắc, tác tử lời nhắc dựa trên giọng nói và tác tử được lưu trữ, cùng các mô hình và công cụ được Microsoft Foundry hỗ trợ.

Foundry cung cấp danh tính, khả năng mở rộng quy mô và khả năng quan sát. Việc bạn chọn loại tác tử nào sẽ quyết định Foundry quản lý khả năng điều phối hay chạy mã tác tử của riêng bạn.

Notebook Python chính chạy tác tử trong kernel của bạn và gửi yêu cầu đến Responses API của dự án. Để thay vào đó chạy tác tử trong Foundry, hãy tạo tác tử lời nhắc được quản lý hoặc triển khai mã framework của bạn dưới dạng tác tử được lưu trữ.

### Tạo tác tử lời nhắc được quản lý

Khác với `provider.as_agent()`, `project.agents.create_version()` cách này lưu một định nghĩa có phiên bản trong dự án của bạn. Ví dụ này sử dụng cấu hình từ [Thiết lập khóa học](../00-course-setup/README.md). Ví dụ đặt hai câu hỏi cho trợ lý thực đơn trong cùng một cuộc hội thoại, sau đó xóa cuộc hội thoại và phiên bản đã tạo.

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

Harness là một môi trường chạy tùy chọn dành cho **tác tử lời nhắc mới**, chứ không phải một loại tác tử khác. Chạy [mẫu tạo và gọi harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) từ thư mục gốc của kho lưu trữ sau khi hoàn tất [Thiết lập khóa học](../00-course-setup/README.md). Mẫu này sử dụng điểm cuối dự án và triển khai mô hình trong `.env`, tạo một tác tử lời nhắc có tên riêng biệt, gọi tác tử thông qua ứng dụng khách Responses theo phạm vi tác tử, sau đó xóa cuộc hội thoại và tác tử.

Mẫu yêu cầu harness tạo và đọc một lịch trình giả định trong không gian làm việc biệt lập của nó. Các công cụ không gian làm việc tích hợp được bật theo mặc định, nhưng khả năng cung cấp mô hình và công cụ phụ thuộc vào khu vực dự án và chính sách dịch vụ. Dự án cần có **Foundry User**, và mô hình phải hỗ trợ khả năng suy luận và gọi công cụ tại một khu vực hỗ trợ harness. Các tính năng xem trước có thể thay đổi và Microsoft không khuyến nghị sử dụng bản xem trước Foundry harness trong môi trường sản xuất. Harness yêu cầu một cuộc hội thoại rõ ràng và điểm cuối trong phạm vi tác tử; không thay thế bằng điểm cuối Responses cấp dự án hoặc `previous_response_id`.

### Triển khai tác tử được lưu trữ

Tác tử được lưu trữ chạy mã framework của bạn trong Foundry. Khác với ví dụ về tác tử lời nhắc ở trên, phương thức này đóng gói và triển khai mã ứng dụng, đồng thời yêu cầu vai trò **Foundry Project Manager** một dự án có mô hình tương thích/và các điều kiện tiên quyết cho tác tử được lưu trữ như Application Insights. Hãy làm theo [hướng dẫn nhanh về tác tử được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) và [mẫu Responses của Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) để thực hiện quy trình tạo, triển khai, gọi và dọn dẹp toàn diện, cập nhật.

Mục hiện có [máy chủ Responses LangGraph của Bài học 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) minh họa cách mã framework có thể phục vụ giao thức Responses cục bộ; bản thân mục này không phải là một triển khai Foundry. Xem [Bài học 16](../16-deploying-scalable-agents/README.md) để biết các mẫu triển khai trong môi trường sản xuất.

### Các khái niệm cốt lõi

- **Phiên bản tác tử**: mô hình, chỉ dẫn và công cụ được lưu trữ trong Foundry. Tham chiếu tác tử theo tên cho phép dịch vụ sử dụng định nghĩa đó trong mỗi lượt tương tác.
- **Cuộc hội thoại**: lịch sử phía dịch vụ được chia sẻ giữa cả hai lần gọi. Dùng lại ID của lịch sử này giúp trợ lý thực đơn hiểu “nó” đề cập đến điều gì.
- **Phản hồi**: kết quả của một lượt tương tác, có thể bao gồm văn bản và lệnh gọi công cụ. Đọc `output_text` để lấy câu trả lời dạng văn bản.

Xem [hướng dẫn nhanh về tác tử lời nhắc Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) để tìm hiểu vòng đời dịch vụ và các ví dụ bằng ngôn ngữ khác.

**Trường hợp sử dụng**: Microsoft Foundry Agent Service được thiết kế cho các ứng dụng doanh nghiệp cần triển khai tác tử AI an toàn, có khả năng mở rộng và linh hoạt.

## Sự khác biệt giữa các phương pháp này là gì?
 
Có vẻ như hai phương pháp này có phần trùng lặp, nhưng vẫn có một số khác biệt chính về thiết kế, khả năng và trường hợp sử dụng mục tiêu:
 
- **Microsoft Agent Framework (MAF)**: Là SDK sẵn sàng cho môi trường sản xuất để xây dựng tác tử AI. SDK này cung cấp API tinh gọn để tạo tác tử với khả năng gọi công cụ, quản lý cuộc hội thoại và tích hợp danh tính Azure.
- **Microsoft Foundry Agent Service**: Là một nền tảng và dịch vụ triển khai tác tử trong Microsoft Foundry. Dịch vụ này cung cấp khả năng kết nối tích hợp với các dịch vụ như Azure OpenAI, Azure AI Search, Bing Search và thực thi mã.
 
Vẫn chưa biết nên chọn phương án nào?

### Trường hợp sử dụng
 
Hãy cùng xem qua một số trường hợp sử dụng phổ biến để tìm ra lựa chọn phù hợp:
 
> Hỏi: Tôi đang xây dựng các ứng dụng tác tử AI cho môi trường sản xuất và muốn bắt đầu nhanh chóng
>

>Đáp: Microsoft Agent Framework là lựa chọn tuyệt vời. Framework này cung cấp API Pythonic đơn giản thông qua `FoundryChatClient` giúp bạn định nghĩa tác tử bằng công cụ và chỉ dẫn chỉ với vài dòng mã.

>Hỏi: Tôi cần triển khai cấp doanh nghiệp với các tích hợp Azure như Search và thực thi mã
>
> A: Microsoft Foundry Agent Service là lựa chọn phù hợp nhất. Đây là dịch vụ nền tảng cung cấp các khả năng tích hợp sẵn cho nhiều mô hình, Azure AI Search, Bing Search và Azure Functions. Dịch vụ giúp bạn dễ dàng xây dựng tác tử trong Foundry Portal và triển khai chúng ở quy mô lớn.
 
> Q: Tôi vẫn còn bối rối, cứ cho tôi một lựa chọn thôi
>
> A: Hãy bắt đầu bằng Microsoft Agent Framework để xây dựng tác tử, sau đó dùng Microsoft Foundry Agent Service khi cần triển khai và mở rộng quy mô trong môi trường production. Cách tiếp cận này cho phép bạn nhanh chóng lặp lại logic tác tử, đồng thời có lộ trình rõ ràng để triển khai ở cấp doanh nghiệp.
 
Hãy tóm tắt những điểm khác biệt chính trong bảng:

| Framework | Trọng tâm | Khái niệm cốt lõi | Trường hợp sử dụng |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK tác tử tinh gọn với khả năng gọi công cụ | Tác tử, Công cụ, Azure Identity | Xây dựng tác tử AI, sử dụng công cụ, quy trình nhiều bước |
| Microsoft Foundry Agent Service | Mô hình linh hoạt, bảo mật cấp doanh nghiệp, tạo mã, gọi công cụ | Tính mô-đun, cộng tác, điều phối quy trình | Triển khai tác tử AI an toàn, có khả năng mở rộng và linh hoạt |

## Tổng quan về các loại tác tử của Microsoft

Microsoft phân loại tác tử theo nền tảng, vì vậy cùng một thuật ngữ có thể chỉ những lựa chọn khác nhau. Hãy bắt đầu bằng một câu hỏi: **ai kiểm soát việc điều phối và môi trường chạy — Microsoft hay bạn?** Điều phối nghĩa là quyết định bước tiếp theo sẽ là gì: gọi mô hình, sử dụng công cụ hay giao việc. Môi trường chạy là nơi thực hiện các bước đó.

Hãy phân biệt câu hỏi này với các loại tác tử dựa trên hành vi trong Bài học 01. Một trợ lý du lịch định hướng mục tiêu có thể sử dụng nhiều nền tảng Microsoft khác nhau. Ở đây, bạn đang chọn cách xây dựng và chạy tác tử, chứ không thay đổi mục tiêu của nó. Trước tiên, hãy quyết định bạn cần tự kiểm soát đến mức nào việc thực thi tác tử, rồi so sánh các lựa chọn nền tảng.

### Microsoft 365 Copilot

Nếu người dùng của bạn làm việc trong Microsoft 365 Copilot, hãy chọn giữa việc mở rộng công cụ riêng của Copilot và kết nối một tác tử có công cụ riêng. Cả hai cách đều có thể đưa tác tử đến nơi mọi người làm việc; điểm khác biệt quan trọng là ai kiểm soát mô hình và việc điều phối của tác tử.

| Loại | Đó là gì | Ai vận hành | Xây dựng bằng |
| --- | --- | --- | --- |
| Tác tử khai báo | Bổ sung chỉ dẫn, kiến thức và hành động của bạn vào bộ điều phối và các mô hình của Copilot. Kế thừa các yêu cầu về bảo mật, tuân thủ và AI có trách nhiệm của Microsoft 365. | Microsoft vận hành công cụ trong Microsoft 365. Không cần lưu trữ tác tử riêng. | Agent Builder hoặc Copilot Studio; Work IQ Dev Tools hiện là đề xuất cho các tình huống được hỗ trợ cần viết mã chuyên nghiệp. |
| Tác tử công cụ tùy chỉnh | Cho phép bạn chọn mô hình, cách điều phối, kiến thức và kỹ năng cho các tình huống phức tạp, tự chủ hoặc giữa các tác tử. | Công cụ bạn chọn chạy bên ngoài cơ chế điều phối tích hợp của Copilot. Giải pháp tùy chỉnh cần được lưu trữ bên ngoài Microsoft 365; Copilot Studio cung cấp tùy chọn được quản lý. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Đừng chỉ chọn dựa trên ứng dụng nơi tác tử xuất hiện. Trải nghiệm trong Teams hoặc Outlook không tự động có nghĩa đó là tác tử khai báo. Nếu bạn cần dùng mô hình và cơ chế điều phối riêng phía sau trải nghiệm đó, hãy cân nhắc tác tử công cụ tùy chỉnh. Với tác tử công cụ tùy chỉnh, bạn cũng chịu trách nhiệm đảm bảo giải pháp đáp ứng các yêu cầu về bảo mật, tuân thủ và AI có trách nhiệm.

### Microsoft Foundry Agent Service

Trong Azure, Foundry Agent Service cung cấp lựa chọn tương tự giữa cấu hình và mã. Hãy chọn tác tử prompt khi chỉ dẫn, mô hình và công cụ mô tả được nhu cầu của bạn. Hãy chọn tác tử được lưu trữ khi ứng dụng của bạn cần cung cấp framework và cơ chế điều phối.

| Loại | Đó là gì | Ai vận hành | Chọn loại này khi |
| --- | --- | --- | --- |
| Tác tử prompt | Cấu hình có phiên bản gồm mô hình, chỉ dẫn và công cụ, được gọi thông qua Responses API. | Foundry vận hành việc điều phối và môi trường chạy. | Bạn muốn có lộ trình nhanh nhất mà không cần triển khai mã điều phối. |
| Tác tử prompt với Microsoft Copilot harness (bản xem trước) | Cùng loại tác tử prompt, có thêm tùy chọn môi trường chạy harness được quản lý. | Foundry vận hành harness và không gian làm việc biệt lập của nó. | Bạn cần hỗ trợ các tác vụ nhiều bước về tệp, công cụ hoặc kỹ năng và chấp nhận những hạn chế của bản xem trước. |
| Tác tử prompt điều khiển bằng giọng nói | Tác tử giọng nói thời gian thực được kết nối qua Voice Live. | Foundry quản lý việc điều phối giọng nói. | Bạn cần tương tác bằng lời nói mà không phải lưu trữ cơ chế điều phối giọng nói. |
| Tác tử được lưu trữ | Mã và framework của bạn, chẳng hạn Microsoft Agent Framework hoặc LangGraph, chạy trong vùng chứa. | Bạn sở hữu logic tác tử; Foundry cung cấp điểm cuối, danh tính, khả năng mở rộng và khả năng quan sát. | Bạn cần framework, trạng thái, middleware hoặc cơ chế điều phối nhiều tác tử của riêng mình. Đây là lộ trình triển khai mã Agent Framework trong khóa học. |

Gọi Foundry không yêu cầu phải có tác tử đã lưu. Hãy gọi trực tiếp Responses API nếu ứng dụng của bạn cung cấp mô hình, chỉ dẫn và công cụ trong mỗi yêu cầu. Phân biệt lựa chọn này với tác tử prompt đã lưu: định nghĩa tác tử nằm trong ứng dụng của bạn thay vì trong tài nguyên tác tử có phiên bản của Foundry.

> [!NOTE]
> Quy trình khai báo của Foundry (bản xem trước) đã ngừng hoạt động vào ngày 1 tháng 12 năm 2026. Thay vào đó, hãy dùng cơ chế điều phối dựa trên mã với Microsoft Agent Framework. Việc ngừng hoạt động này không ảnh hưởng đến cơ chế điều phối dựa trên mã trong các tác tử được lưu trữ. Xem [hướng dẫn di chuyển quy trình](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — môi trường chạy, không phải loại tác tử mới

Harness là công cụ bao quanh mô hình để chạy vòng lặp tác tử. **Microsoft Copilot harness (bản xem trước)** quyết định bước tiếp theo trong lúc chạy, gọi công cụ, áp dụng kỹ năng, làm việc với tệp trong môi trường sandbox và giao nhiệm vụ cho các tác tử con. Microsoft vận hành vòng lặp và môi trường sandbox đó; bạn cung cấp kiến thức, kỹ năng và công cụ.

**Trong Foundry (bản xem trước công khai)**, được công bố vào ngày 28 tháng 10 năm 2026, harness là môi trường chạy tùy chọn dành cho tác tử prompt. Tài nguyên của bạn vẫn là tác tử prompt và bạn vẫn gọi nó thông qua Responses API. Chọn môi trường chạy này không biến tác tử của bạn thành tác tử được lưu trữ.

Nó bổ sung các công cụ tích hợp sẵn cho hệ thống tệp, shell, tìm nạp web và tác tử con, cùng với các công cụ MCP được hỗ trợ và các kỹ năng có thể tái sử dụng được đóng gói dưới dạng thư mục với `SKILL.md`. Mỗi cuộc trò chuyện có một không gian làm việc sandbox riêng. Hãy liên hệ ý tưởng này với [kỹ thuật ngữ cảnh trong Bài học 12](../12-context-engineering/README.md): kỹ năng cung cấp cho tác tử các quy trình có thể tái sử dụng và ngữ cảnh hỗ trợ cho công việc.

**Trong Copilot Studio (bản xem trước)**, harness là một lựa chọn thay thế cho harness tiêu chuẩn. Hãy mô tả tác tử bằng ngôn ngữ tự nhiên thay vì tự tạo các chủ đề hội thoại rõ ràng. Kỹ năng thay thế công cụ prompt, hook thay thế chủ đề và trình thông dịch mã được tích hợp sẵn. Bộ nhớ (bản xem trước) bổ sung ngữ cảnh từ các tương tác trước đó; xem [Bài học 13](../13-agent-memory/README.md) để tìm hiểu các khái niệm nền tảng về bộ nhớ. Việc xây dựng, kiểm thử, đánh giá và sử dụng các tác tử này có thể tiêu tốn Copilot Credits theo hình thức thanh toán dựa trên mức sử dụng.

Hãy kiểm tra các giới hạn của bản xem trước trước khi lựa chọn. Trong Foundry, chỉ chọn harness khi tạo tác tử; bạn không thể chuyển đổi tác tử hiện có và không hỗ trợ mô hình do bạn tự cung cấp. Trong Copilot Studio, bạn cũng chọn khi tạo, nhưng tài liệu hiện tại hỗ trợ tạo tác tử dùng harness từ tác tử dùng harness tiêu chuẩn; không hỗ trợ chuyển ngược lại. Đừng cho rằng hai nền tảng có các tùy chọn di chuyển giống nhau. Microsoft không khuyến nghị sử dụng bản xem trước harness của Foundry cho khối lượng công việc production.

### Tôi nên chọn loại nào?

> Q: Tác tử của tôi hoạt động trong Teams hoặc Outlook và tôi muốn Microsoft vận hành mọi thứ.
>
> A: Chọn tác tử khai báo sử dụng công cụ của Microsoft 365 Copilot.

> Q: Tôi muốn có tác tử được quản lý nhanh nhất trong Azure.
>
> A: Hãy bắt đầu với tác tử prompt của Foundry.

> Q: Tác tử prompt của tôi cần xử lý nhiều bước với tệp, công cụ và kỹ năng, và tôi chấp nhận dùng bản xem trước.
>
> A: Hãy cân nhắc tác tử prompt với Microsoft Copilot harness (bản xem trước).

> Q: Tôi cần framework, trạng thái, middleware hoặc cơ chế điều phối nhiều tác tử của riêng mình.
>
> A: Chọn tác tử được lưu trữ của Foundry.

> Q: Tôi cần mô hình và cơ chế điều phối riêng, nhưng người dùng tương tác với tác tử trong Microsoft 365 Copilot.
>
> A: Chọn tác tử công cụ tùy chỉnh.

Quy tắc kinh nghiệm: **Muốn Microsoft vận hành bộ não? Hãy chọn tác tử khai báo hoặc tác tử prompt. Cần tự kiểm soát bộ não? Hãy chọn tác tử công cụ tùy chỉnh hoặc tác tử được lưu trữ.** Ở đây, “bộ não” nghĩa là cơ chế điều phối, không chỉ là lựa chọn mô hình.

### Kiểm tra kiến thức

**1. Microsoft Copilot harness có phải là một loại tác tử mới không?**

<details>
<summary>Đáp án</summary>

Không. Đây là lựa chọn về môi trường chạy; tác tử prompt của Foundry vẫn là tác tử prompt.
</details>

**2. Loại tác tử Foundry nào triển khai mã Microsoft Agent Framework?**

<details>
<summary>Đáp án</summary>

Tác tử được lưu trữ.
</details>

**3. Loại tác tử Microsoft 365 nào sử dụng bộ điều phối riêng của Copilot?**

<details>
<summary>Đáp án</summary>

Tác tử khai báo.
</details>

## Tôi có thể tích hợp trực tiếp các công cụ trong hệ sinh thái Azure hiện có hay cần các giải pháp độc lập?

Câu trả lời là có; bạn có thể tích hợp trực tiếp các công cụ trong hệ sinh thái Azure hiện có, đặc biệt là với Microsoft Foundry Agent Service, vì dịch vụ này được xây dựng để hoạt động liền mạch với các dịch vụ Azure khác. Ví dụ, bạn có thể tích hợp Bing, Azure AI Search và Azure Functions. Dịch vụ này cũng tích hợp sâu với Microsoft Foundry.

Microsoft Agent Framework cũng tích hợp với các dịch vụ Azure thông qua `FoundryChatClient` và Azure identity, cho phép bạn gọi trực tiếp các dịch vụ Azure từ công cụ của tác tử.

## Mã mẫu

Đối với notebook Foundry, hãy hoàn tất [các bước thiết lập khóa học và kiểm tra đăng nhập](../00-course-setup/README.md#verify-your-setup). Notebook Azure OpenAI riêng biệt gọi trực tiếp một mô hình; chạy thành công ở đó không xác nhận quyền truy cập vào dự án Foundry của bạn.

- Bài tập trên cổng thông tin: [Tạo tác tử trong Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Tạo và gọi tác tử prompt Foundry với Copilot harness (bản xem trước)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Triển khai tác tử Agent Framework được lưu trữ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Bạn còn câu hỏi về các framework tác tử AI?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những học viên khác, tham dự giờ tư vấn và nhận giải đáp cho các câu hỏi về Tác tử AI.

## Tài liệu tham khảo

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Tổng quan về Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">So sánh tác tử khai báo và tác tử công cụ tùy chỉnh của Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Tổng quan về Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Tác tử prompt trong Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Triển khai tác tử được lưu trữ</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Mẫu tác tử được lưu trữ của Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Sử dụng Microsoft Copilot harness với tác tử prompt (bản xem trước)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Thông báo về Microsoft Copilot harness trong Foundry (28 tháng 10 năm 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness trong Copilot Studio (bản xem trước)</a>

## Bài học trước

[Giới thiệu về tác tử AI và các trường hợp sử dụng tác tử](../01-intro-to-ai-agents/README.md)

## Bài học tiếp theo

[Tìm hiểu các mẫu thiết kế tác tử](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->