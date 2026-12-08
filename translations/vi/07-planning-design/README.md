[![Mẫu thiết kế lập kế hoạch](../../../translated_images/vi/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Nhấp vào hình ảnh ở trên để xem video của bài học này)_

# Thiết kế lập kế hoạch

## Giới thiệu

Bài học này sẽ đề cập đến

* Xác định mục tiêu tổng thể rõ ràng và chia một nhiệm vụ phức tạp thành các nhiệm vụ có thể quản lý được.
* Tận dụng đầu ra có cấu trúc để tạo ra các phản hồi đáng tin cậy hơn và máy có thể đọc được.
* Áp dụng phương pháp tiếp cận dựa trên sự kiện để xử lý các nhiệm vụ năng động và đầu vào bất ngờ.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ hiểu về:

* Xác định và đặt mục tiêu tổng thể cho một tác nhân AI, đảm bảo tác nhân biết rõ cần đạt được điều gì.
* Phân rã một nhiệm vụ phức tạp thành các nhiệm vụ con có thể quản lý được và sắp xếp chúng theo trình tự hợp lý.
* Trang bị cho tác nhân các công cụ phù hợp (ví dụ: công cụ tìm kiếm hoặc công cụ phân tích dữ liệu), quyết định thời điểm và cách sử dụng chúng, đồng thời xử lý các tình huống bất ngờ phát sinh.
* Đánh giá kết quả của các nhiệm vụ con, đo lường hiệu suất và lặp lại các hành động để cải thiện đầu ra cuối cùng.

## Xác định mục tiêu tổng thể và phân rã nhiệm vụ

![Xác định mục tiêu và nhiệm vụ](../../../translated_images/vi/defining-goals-tasks.d70439e19e37c47a.webp)

Hầu hết các nhiệm vụ trong thế giới thực đều quá phức tạp để giải quyết chỉ trong một bước. Tác nhân AI cần một mục tiêu ngắn gọn để định hướng việc lập kế hoạch và hành động. Ví dụ, hãy xem xét mục tiêu sau:

    "Generate a 3-day travel itinerary."

Dù cách diễn đạt khá đơn giản, mục tiêu vẫn cần được tinh chỉnh. Mục tiêu càng rõ ràng thì tác nhân (và bất kỳ cộng tác viên là con người nào) càng có thể tập trung tốt hơn vào việc đạt được kết quả phù hợp, chẳng hạn như tạo một lịch trình du lịch toàn diện với các lựa chọn chuyến bay, đề xuất khách sạn và gợi ý hoạt động.

### Phân rã nhiệm vụ

Các nhiệm vụ lớn hoặc phức tạp sẽ dễ quản lý hơn khi được chia thành những nhiệm vụ con nhỏ hơn, hướng đến mục tiêu.
Với ví dụ về lịch trình du lịch, bạn có thể phân rã mục tiêu thành:

* Đặt vé máy bay
* Đặt khách sạn
* Thuê xe
* Cá nhân hóa

Sau đó, có thể giao từng nhiệm vụ con cho các tác nhân hoặc quy trình chuyên biệt xử lý. Một tác nhân có thể chuyên tìm kiếm các ưu đãi vé máy bay tốt nhất, một tác nhân khác tập trung vào việc đặt khách sạn, v.v. Sau đó, một tác nhân điều phối hoặc “hạ nguồn” có thể tổng hợp các kết quả này thành một lịch trình thống nhất cho người dùng cuối.

Phương pháp mô-đun này cũng cho phép cải tiến từng bước. Chẳng hạn, bạn có thể thêm các tác nhân chuyên biệt để Đề xuất món ăn hoặc Gợi ý hoạt động tại địa phương và tinh chỉnh lịch trình theo thời gian.

### Đầu ra có cấu trúc

Các Mô hình Ngôn ngữ Lớn (LLM) có thể tạo đầu ra có cấu trúc (ví dụ: JSON), giúp các tác nhân hoặc dịch vụ hạ nguồn dễ dàng phân tích cú pháp và xử lý hơn. Điều này đặc biệt hữu ích trong bối cảnh đa tác nhân, khi chúng ta có thể thực hiện các nhiệm vụ này sau khi nhận được đầu ra lập kế hoạch.

Đoạn mã Python sau minh họa một tác nhân lập kế hoạch đơn giản, phân rã mục tiêu thành các nhiệm vụ con và tạo ra một kế hoạch có cấu trúc:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### Tác nhân lập kế hoạch với điều phối đa tác nhân

Trong ví dụ này, một Tác nhân Bộ định tuyến Ngữ nghĩa nhận được yêu cầu của người dùng (ví dụ: "Tôi cần lập kế hoạch khách sạn cho chuyến đi của mình.").

Sau đó, bộ lập kế hoạch:

* Nhận kế hoạch khách sạn: Bộ lập kế hoạch tiếp nhận thông điệp của người dùng và dựa trên lời nhắc hệ thống (bao gồm thông tin chi tiết về các tác nhân hiện có) để tạo ra một kế hoạch du lịch có cấu trúc.
* Liệt kê các tác nhân và công cụ của chúng: Danh mục tác nhân lưu trữ danh sách các tác nhân (ví dụ: phụ trách chuyến bay, khách sạn, thuê xe và hoạt động) cùng với các hàm hoặc công cụ mà chúng cung cấp.
* Định tuyến kế hoạch đến các tác nhân tương ứng: Tùy thuộc vào số lượng nhiệm vụ con, bộ lập kế hoạch sẽ gửi thông điệp trực tiếp đến một tác nhân chuyên biệt (trong trường hợp chỉ có một nhiệm vụ) hoặc điều phối thông qua một trình quản lý trò chuyện nhóm để cộng tác đa tác nhân.
* Tóm tắt kết quả: Cuối cùng, bộ lập kế hoạch tóm tắt kế hoạch đã tạo để làm rõ nội dung.
Mẫu mã Python sau minh họa các bước này:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

Tiếp theo là đầu ra từ đoạn mã trước, sau đó bạn có thể sử dụng đầu ra có cấu trúc này để định tuyến đến `assigned_agent` và tóm tắt kế hoạch du lịch cho người dùng cuối.

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

Hoàn tất [thiết lập notebook Foundry](../00-course-setup/README.md#verify-your-setup), sau đó chạy [notebook lập kế hoạch](./code_samples/07-python-agent-framework.ipynb). Các công cụ đặt chỗ trong đó được mô phỏng; không cần thông tin xác thực của dịch vụ du lịch.

### Lập kế hoạch lặp

Một số nhiệm vụ đòi hỏi phải trao đổi qua lại hoặc lập kế hoạch lại, trong đó kết quả của một nhiệm vụ con ảnh hưởng đến nhiệm vụ tiếp theo. Ví dụ: nếu tác nhân phát hiện một định dạng dữ liệu không mong muốn khi đặt vé máy bay, tác nhân có thể cần điều chỉnh chiến lược trước khi chuyển sang đặt khách sạn.

Ngoài ra, phản hồi của người dùng (ví dụ: một người quyết định rằng họ thích chuyến bay sớm hơn) có thể kích hoạt việc lập kế hoạch lại một phần. Phương pháp năng động, lặp đi lặp lại này đảm bảo giải pháp cuối cùng phù hợp với các ràng buộc trong thế giới thực và sở thích đang thay đổi của người dùng.

ví dụ về mã mẫu

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

Để lập kế hoạch toàn diện hơn, hãy xem <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">bài đăng trên blog</a> về Magnetic One để giải quyết các nhiệm vụ phức tạp.

## Tóm tắt

Trong bài viết này, chúng ta đã xem xét một ví dụ về cách tạo bộ lập kế hoạch có thể tự động chọn các tác nhân hiện có đã được xác định. Đầu ra của bộ lập kế hoạch phân rã các nhiệm vụ và chỉ định tác nhân để thực thi chúng. Giả định rằng các tác nhân có quyền truy cập vào những hàm/công cụ cần thiết để thực hiện nhiệm vụ. Ngoài các tác nhân, bạn có thể thêm các mẫu khác như tự phản tư, tóm tắt và trò chuyện vòng tròn để tùy chỉnh thêm.

## Tài nguyên bổ sung

Magentic One - Một hệ thống đa tác nhân đa năng để giải quyết các nhiệm vụ phức tạp, đạt được kết quả ấn tượng trên nhiều bài đánh giá chuẩn đầy thách thức dành cho tác nhân. Tài liệu tham khảo: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Trong cách triển khai này, bộ điều phối tạo các kế hoạch cụ thể cho từng nhiệm vụ và giao các nhiệm vụ đó cho những tác nhân hiện có. Ngoài việc lập kế hoạch, bộ điều phối còn sử dụng cơ chế theo dõi để giám sát tiến độ của nhiệm vụ và lập kế hoạch lại khi cần.

### Bạn còn câu hỏi nào về Mẫu thiết kế lập kế hoạch?

Tham gia [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về Tác nhân AI.

## Bài học trước

[Xây dựng các tác nhân AI đáng tin cậy](../06-building-trustworthy-agents/README.md)

## Bài học tiếp theo

[Mẫu thiết kế đa tác nhân](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->