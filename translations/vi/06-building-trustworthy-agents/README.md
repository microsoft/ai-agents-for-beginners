[![Các tác nhân AI đáng tin cậy](../../../translated_images/vi/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Nhấp vào hình ảnh phía trên để xem video về bài học này)_

# Xây dựng các tác nhân AI đáng tin cậy

## Giới thiệu

Bài học này sẽ đề cập đến:

- Cách xây dựng và triển khai các tác nhân AI an toàn và hiệu quả
- Những cân nhắc quan trọng về bảo mật khi phát triển tác nhân AI.
- Cách bảo vệ dữ liệu và quyền riêng tư của người dùng khi phát triển tác nhân AI.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Xác định và giảm thiểu rủi ro khi tạo tác nhân AI.
- Triển khai các biện pháp bảo mật để đảm bảo dữ liệu và quyền truy cập được quản lý phù hợp.
- Tạo các tác nhân AI bảo vệ quyền riêng tư dữ liệu và mang lại trải nghiệm người dùng chất lượng.

## An toàn

Trước tiên, hãy cùng tìm hiểu cách xây dựng các ứng dụng tác nhân an toàn. An toàn có nghĩa là tác nhân AI hoạt động đúng như thiết kế. Với vai trò là những người xây dựng ứng dụng tác nhân, chúng ta có các phương pháp và công cụ để tối đa hóa độ an toàn:

### Xây dựng khung thông điệp hệ thống

Nếu đã từng xây dựng ứng dụng AI bằng Mô hình Ngôn ngữ Lớn (LLM), bạn sẽ biết tầm quan trọng của việc thiết kế lời nhắc hệ thống hoặc thông điệp hệ thống vững chắc. Những lời nhắc này thiết lập các quy tắc siêu dữ liệu, hướng dẫn và chỉ dẫn về cách LLM tương tác với người dùng và dữ liệu.

Đối với các tác nhân AI, lời nhắc hệ thống còn quan trọng hơn vì các tác nhân AI cần những hướng dẫn rất cụ thể để hoàn thành các nhiệm vụ mà chúng ta thiết kế cho chúng.

Để tạo lời nhắc hệ thống có khả năng mở rộng, chúng ta có thể sử dụng một khung thông điệp hệ thống để xây dựng một hoặc nhiều tác nhân trong ứng dụng:

![Xây dựng khung thông điệp hệ thống](../../../translated_images/vi/system-message-framework.3a97368c92d11d68.webp)

#### Bước 1: Tạo thông điệp hệ thống siêu cấp 

Lời nhắc siêu cấp sẽ được LLM sử dụng để tạo lời nhắc hệ thống cho các tác nhân mà chúng ta xây dựng. Chúng ta thiết kế lời nhắc này dưới dạng mẫu để có thể tạo nhiều tác nhân một cách hiệu quả khi cần.

Dưới đây là ví dụ về thông điệp hệ thống siêu cấp mà chúng ta sẽ cung cấp cho LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Bước 2: Tạo lời nhắc cơ bản

Bước tiếp theo là tạo một lời nhắc cơ bản để mô tả tác nhân AI. Bạn nên nêu vai trò của tác nhân, các nhiệm vụ tác nhân sẽ hoàn thành và mọi trách nhiệm khác của tác nhân.

Dưới đây là ví dụ:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Bước 3: Cung cấp thông điệp hệ thống cơ bản cho LLM

Giờ đây, chúng ta có thể tối ưu hóa thông điệp hệ thống này bằng cách cung cấp thông điệp hệ thống siêu cấp làm thông điệp hệ thống cùng với thông điệp hệ thống cơ bản của mình.

Thao tác này sẽ tạo ra một thông điệp hệ thống được thiết kế tốt hơn để hướng dẫn các tác nhân AI của chúng ta:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Bước 4: Lặp lại và cải thiện

Giá trị của khung thông điệp hệ thống này là giúp mở rộng quy mô việc tạo thông điệp hệ thống cho nhiều tác nhân dễ dàng hơn, đồng thời cải thiện thông điệp hệ thống theo thời gian. Hiếm khi một thông điệp hệ thống đáp ứng được toàn bộ trường hợp sử dụng của bạn ngay từ lần đầu. Khả năng thực hiện những điều chỉnh nhỏ và cải tiến bằng cách thay đổi thông điệp hệ thống cơ bản rồi chạy thông qua hệ thống sẽ giúp bạn so sánh và đánh giá kết quả.

## Tìm hiểu các mối đe dọa

Để xây dựng các tác nhân AI đáng tin cậy, việc hiểu và giảm thiểu rủi ro cũng như mối đe dọa đối với tác nhân AI của bạn là rất quan trọng. Hãy cùng tìm hiểu một số mối đe dọa khác nhau đối với tác nhân AI và cách bạn có thể lập kế hoạch, chuẩn bị tốt hơn để đối phó với chúng.

![Tìm hiểu các mối đe dọa](../../../translated_images/vi/understanding-threats.89edeada8a97fc0f.webp)

### Nhiệm vụ và chỉ dẫn

**Mô tả:** Kẻ tấn công tìm cách thay đổi chỉ dẫn hoặc mục tiêu của tác nhân AI thông qua lời nhắc hoặc thao túng đầu vào.

**Biện pháp giảm thiểu**: Thực hiện các bước kiểm tra xác thực và bộ lọc đầu vào để phát hiện lời nhắc có khả năng nguy hiểm trước khi tác nhân AI xử lý chúng. Vì những cuộc tấn công này thường đòi hỏi phải tương tác thường xuyên với tác nhân, việc giới hạn số lượt trong một cuộc hội thoại cũng là một cách để ngăn chặn các kiểu tấn công này.

### Quyền truy cập vào các hệ thống trọng yếu

**Mô tả**: Nếu tác nhân AI có quyền truy cập vào các hệ thống và dịch vụ lưu trữ dữ liệu nhạy cảm, kẻ tấn công có thể xâm phạm kênh giao tiếp giữa tác nhân và các dịch vụ này. Đây có thể là các cuộc tấn công trực tiếp hoặc những nỗ lực gián tiếp nhằm thu thập thông tin về các hệ thống này thông qua tác nhân.

**Biện pháp giảm thiểu**: Tác nhân AI chỉ nên được cấp quyền truy cập vào các hệ thống khi thực sự cần thiết để ngăn chặn những kiểu tấn công này. Kênh giao tiếp giữa tác nhân và hệ thống cũng cần được bảo mật. Triển khai xác thực và kiểm soát quyền truy cập là một cách khác để bảo vệ thông tin này.

### Quá tải tài nguyên và dịch vụ

**Mô tả:** Tác nhân AI có thể truy cập nhiều công cụ và dịch vụ khác nhau để hoàn thành nhiệm vụ. Kẻ tấn công có thể lợi dụng khả năng này để tấn công các dịch vụ đó bằng cách gửi lượng lớn yêu cầu thông qua tác nhân AI, điều này có thể dẫn đến lỗi hệ thống hoặc chi phí cao.

**Biện pháp giảm thiểu:** Triển khai các chính sách giới hạn số lượng yêu cầu mà tác nhân AI có thể gửi đến một dịch vụ. Giới hạn số lượt hội thoại và số yêu cầu gửi đến tác nhân AI của bạn cũng là một cách để ngăn chặn các kiểu tấn công này.

### Đầu độc cơ sở tri thức

**Mô tả:** Kiểu tấn công này không nhắm mục tiêu trực tiếp vào tác nhân AI mà nhắm vào cơ sở tri thức và các dịch vụ khác mà tác nhân AI sẽ sử dụng. Việc này có thể bao gồm làm sai lệch dữ liệu hoặc thông tin mà tác nhân AI sẽ sử dụng để hoàn thành nhiệm vụ, dẫn đến những phản hồi thiên lệch hoặc ngoài ý muốn cho người dùng.

**Biện pháp giảm thiểu:** Thường xuyên xác minh dữ liệu mà tác nhân AI sẽ sử dụng trong quy trình làm việc. Đảm bảo quyền truy cập vào dữ liệu này được bảo mật và chỉ những cá nhân đáng tin cậy mới có thể thay đổi dữ liệu nhằm tránh kiểu tấn công này.

### Lỗi dây chuyền

**Mô tả:** Tác nhân AI truy cập nhiều công cụ và dịch vụ khác nhau để hoàn thành nhiệm vụ. Lỗi do kẻ tấn công gây ra có thể dẫn đến sự cố ở các hệ thống khác mà tác nhân AI kết nối, khiến cuộc tấn công lan rộng hơn và khó khắc phục hơn.

**Biện pháp giảm thiểu**: Một cách để tránh điều này là cho tác nhân AI hoạt động trong một môi trường giới hạn, chẳng hạn như thực hiện nhiệm vụ trong một vùng chứa Docker, nhằm ngăn chặn các cuộc tấn công trực tiếp vào hệ thống. Tạo cơ chế dự phòng và logic thử lại khi một số hệ thống phản hồi lỗi cũng là một cách để ngăn chặn sự cố hệ thống nghiêm trọng hơn.

## Con người tham gia vòng lặp

Một cách hiệu quả khác để xây dựng các hệ thống tác nhân AI đáng tin cậy là sử dụng cơ chế con người tham gia vòng lặp. Cơ chế này tạo ra một luồng trong đó người dùng có thể phản hồi cho các tác nhân trong khi chúng hoạt động. Về cơ bản, người dùng đóng vai trò là tác nhân trong hệ thống đa tác nhân bằng cách phê duyệt hoặc chấm dứt quy trình đang chạy.

![Con người tham gia vòng lặp](../../../translated_images/vi/human-in-the-loop.5f0068a678f62f4f.webp)

Dưới đây là đoạn mã minh họa cách triển khai khái niệm này bằng Microsoft Agent Framework:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Kết luận

Xây dựng các tác nhân AI đáng tin cậy đòi hỏi thiết kế cẩn thận, các biện pháp bảo mật vững chắc và cải tiến liên tục. Bằng cách triển khai các hệ thống nhắc siêu cấp có cấu trúc, tìm hiểu các mối đe dọa tiềm ẩn và áp dụng các chiến lược giảm thiểu, nhà phát triển có thể tạo ra các tác nhân AI vừa an toàn vừa hiệu quả. Ngoài ra, việc áp dụng phương pháp con người tham gia vòng lặp đảm bảo các tác nhân AI luôn phù hợp với nhu cầu của người dùng đồng thời giảm thiểu rủi ro. Khi AI tiếp tục phát triển, duy trì lập trường chủ động về bảo mật, quyền riêng tư và các cân nhắc về đạo đức sẽ là yếu tố then chốt để thúc đẩy niềm tin và độ tin cậy trong các hệ thống ứng dụng AI.

## Mẫu mã

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Minh họa từng bước về khung thông điệp hệ thống sử dụng lời nhắc siêu cấp.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Các bước phê duyệt trước khi thực hiện, phân loại mức độ rủi ro và ghi nhật ký kiểm tra dành cho các tác nhân đáng tin cậy.

### Bạn còn câu hỏi nào về cách xây dựng các tác nhân AI đáng tin cậy?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và nhận câu trả lời cho các câu hỏi về tác nhân AI của bạn.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI có trách nhiệm cho Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Đánh giá và khả năng quan sát trong Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Thông điệp hệ thống an toàn</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Mẫu đánh giá rủi ro</a>

## Bài học trước

[RAG tác nhân](../05-agentic-rag/README.md)

## Bài học tiếp theo

[Mẫu thiết kế lập kế hoạch](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->