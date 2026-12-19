[![Tác tử AI đáng tin cậy](../../../translated_images/vi/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Nhấp vào hình ảnh phía trên để xem video bài học này)_

# Xây dựng tác tử AI đáng tin cậy

## Giới thiệu

Bài học này sẽ đề cập đến:

- Cách xây dựng và triển khai các tác tử AI an toàn, hiệu quả
- Những cân nhắc quan trọng về bảo mật khi phát triển tác tử AI.
- Cách bảo vệ dữ liệu và quyền riêng tư của người dùng khi phát triển tác tử AI.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Xác định và giảm thiểu rủi ro khi tạo tác tử AI.
- Triển khai các biện pháp bảo mật để đảm bảo dữ liệu và quyền truy cập được quản lý phù hợp.
- Tạo tác tử AI bảo vệ quyền riêng tư dữ liệu và mang lại trải nghiệm người dùng chất lượng.

## An toàn

Trước tiên, hãy tìm hiểu cách xây dựng các ứng dụng tác tử an toàn. An toàn có nghĩa là tác tử AI hoạt động đúng như thiết kế. Với vai trò là người xây dựng ứng dụng tác tử, chúng ta có các phương pháp và công cụ để tối đa hóa mức độ an toàn:

### Xây dựng khung thông điệp hệ thống

Nếu bạn từng xây dựng ứng dụng AI bằng Mô hình ngôn ngữ lớn (LLM), bạn sẽ hiểu tầm quan trọng của việc thiết kế lời nhắc hệ thống hoặc thông điệp hệ thống vững chắc. Những lời nhắc này thiết lập các quy tắc siêu cấp, chỉ dẫn và hướng dẫn về cách LLM tương tác với người dùng và dữ liệu.

Đối với tác tử AI, lời nhắc hệ thống còn quan trọng hơn vì tác tử AI cần những chỉ dẫn rất cụ thể để hoàn thành các tác vụ mà chúng ta đã thiết kế.

Để tạo lời nhắc hệ thống có khả năng mở rộng, chúng ta có thể sử dụng khung thông điệp hệ thống để xây dựng một hoặc nhiều tác tử trong ứng dụng:

![Xây dựng khung thông điệp hệ thống](../../../translated_images/vi/system-message-framework.3a97368c92d11d68.webp)

#### Bước 1: Tạo thông điệp hệ thống siêu cấp 

Lời nhắc siêu cấp sẽ được LLM sử dụng để tạo lời nhắc hệ thống cho các tác tử mà chúng ta tạo. Chúng ta thiết kế lời nhắc này dưới dạng mẫu để có thể tạo nhiều tác tử một cách hiệu quả khi cần.

Dưới đây là ví dụ về thông điệp hệ thống siêu cấp mà chúng ta sẽ cung cấp cho LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Bước 2: Tạo lời nhắc cơ bản

Bước tiếp theo là tạo lời nhắc cơ bản để mô tả tác tử AI. Bạn nên nêu vai trò của tác tử, các tác vụ mà tác tử sẽ hoàn thành và mọi trách nhiệm khác của tác tử.

Dưới đây là ví dụ:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Bước 3: Cung cấp thông điệp hệ thống cơ bản cho LLM

Giờ đây, chúng ta có thể tối ưu hóa thông điệp hệ thống này bằng cách cung cấp thông điệp hệ thống siêu cấp làm thông điệp hệ thống, cùng với thông điệp hệ thống cơ bản của mình.

Quy trình này sẽ tạo ra một thông điệp hệ thống được thiết kế tốt hơn để hướng dẫn các tác tử AI của chúng ta:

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

Giá trị của khung thông điệp hệ thống này là giúp mở rộng quy mô tạo thông điệp hệ thống cho nhiều tác tử dễ dàng hơn, đồng thời cải thiện thông điệp hệ thống theo thời gian. Hiếm khi bạn có được một thông điệp hệ thống hoạt động hiệu quả ngay từ lần đầu cho toàn bộ trường hợp sử dụng. Khả năng thực hiện những điều chỉnh và cải tiến nhỏ bằng cách thay đổi thông điệp hệ thống cơ bản rồi chạy qua hệ thống sẽ cho phép bạn so sánh và đánh giá kết quả.

## Tìm hiểu về các mối đe dọa

Để xây dựng tác tử AI đáng tin cậy, điều quan trọng là phải hiểu và giảm thiểu các rủi ro, mối đe dọa đối với tác tử AI. Hãy cùng tìm hiểu một số mối đe dọa khác nhau đối với tác tử AI và cách bạn có thể lập kế hoạch, chuẩn bị tốt hơn để ứng phó.

![Tìm hiểu về các mối đe dọa](../../../translated_images/vi/understanding-threats.89edeada8a97fc0f.webp)

### Tác vụ và chỉ dẫn

**Mô tả:** Kẻ tấn công tìm cách thay đổi chỉ dẫn hoặc mục tiêu của tác tử AI thông qua lời nhắc hoặc thao túng dữ liệu đầu vào.

**Biện pháp giảm thiểu**: Thực hiện kiểm tra xác thực và lọc dữ liệu đầu vào để phát hiện các lời nhắc tiềm ẩn nguy hiểm trước khi tác tử AI xử lý chúng. Vì những cuộc tấn công này thường đòi hỏi tương tác thường xuyên với tác tử, việc giới hạn số lượt trao đổi trong một cuộc hội thoại cũng là cách ngăn chặn những kiểu tấn công này.

### Quyền truy cập vào các hệ thống trọng yếu

**Mô tả**: Nếu tác tử AI có quyền truy cập vào các hệ thống và dịch vụ lưu trữ dữ liệu nhạy cảm, kẻ tấn công có thể xâm phạm hoạt động giao tiếp giữa tác tử và các dịch vụ này. Đây có thể là các cuộc tấn công trực tiếp hoặc những nỗ lực gián tiếp nhằm thu thập thông tin về các hệ thống này thông qua tác tử.

**Biện pháp giảm thiểu**: Tác tử AI chỉ nên được cấp quyền truy cập vào các hệ thống khi thực sự cần thiết để ngăn chặn những kiểu tấn công này. Hoạt động giao tiếp giữa tác tử và hệ thống cũng cần được bảo mật. Triển khai xác thực và kiểm soát quyền truy cập là một cách khác để bảo vệ thông tin này.

### Quá tải tài nguyên và dịch vụ

**Mô tả:** Tác tử AI có thể truy cập nhiều công cụ và dịch vụ khác nhau để hoàn thành tác vụ. Kẻ tấn công có thể lợi dụng khả năng này để tấn công các dịch vụ bằng cách gửi số lượng lớn yêu cầu thông qua tác tử AI, dẫn đến lỗi hệ thống hoặc chi phí cao.

**Biện pháp giảm thiểu:** Triển khai chính sách giới hạn số lượng yêu cầu mà tác tử AI có thể gửi đến một dịch vụ. Giới hạn số lượt trao đổi và số yêu cầu gửi đến tác tử AI cũng là một cách ngăn chặn những kiểu tấn công này.

### Đầu độc cơ sở tri thức

**Mô tả:** Kiểu tấn công này không nhắm trực tiếp vào tác tử AI mà nhắm vào cơ sở tri thức và các dịch vụ khác mà tác tử AI sẽ sử dụng. Việc này có thể bao gồm làm sai lệch dữ liệu hoặc thông tin mà tác tử AI dùng để hoàn thành tác vụ, khiến câu trả lời cho người dùng bị thiên lệch hoặc không như mong muốn.

**Biện pháp giảm thiểu:** Thường xuyên xác minh dữ liệu mà tác tử AI sẽ sử dụng trong quy trình làm việc. Đảm bảo quyền truy cập vào dữ liệu này được bảo mật và chỉ những cá nhân đáng tin cậy mới có thể thay đổi dữ liệu, nhằm tránh kiểu tấn công này.

### Lỗi dây chuyền

**Mô tả:** Tác tử AI truy cập nhiều công cụ và dịch vụ khác nhau để hoàn thành tác vụ. Lỗi do kẻ tấn công gây ra có thể khiến các hệ thống khác kết nối với tác tử AI bị lỗi, làm cho cuộc tấn công lan rộng hơn và khó khắc phục hơn.

**Biện pháp giảm thiểu**: Một cách để tránh tình trạng này là cho tác tử AI hoạt động trong môi trường hạn chế, chẳng hạn như thực hiện tác vụ trong vùng chứa Docker, nhằm ngăn chặn các cuộc tấn công trực tiếp vào hệ thống. Tạo cơ chế dự phòng và logic thử lại khi một số hệ thống phản hồi lỗi cũng là cách ngăn ngừa các sự cố hệ thống nghiêm trọng hơn.

## Con người tham gia vào quy trình

Một cách hiệu quả khác để xây dựng hệ thống tác tử AI đáng tin cậy là áp dụng mô hình có con người tham gia vào quy trình. Cách này tạo ra luồng công việc cho phép người dùng gửi phản hồi cho các tác tử trong khi chúng đang chạy. Về cơ bản, người dùng đóng vai trò như các tác tử trong hệ thống đa tác tử bằng cách phê duyệt hoặc chấm dứt quy trình đang chạy.

![Con người tham gia vào quy trình](../../../translated_images/vi/human-in-the-loop.5f0068a678f62f4f.webp)

Dưới đây là đoạn mã sử dụng Microsoft Agent Framework để minh họa cách triển khai khái niệm này:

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

Xây dựng tác tử AI đáng tin cậy đòi hỏi thiết kế cẩn trọng, các biện pháp bảo mật vững chắc và quá trình cải tiến liên tục. Bằng cách triển khai hệ thống lời nhắc siêu cấp có cấu trúc, tìm hiểu các mối đe dọa tiềm ẩn và áp dụng chiến lược giảm thiểu, nhà phát triển có thể tạo ra các tác tử AI vừa an toàn vừa hiệu quả. Ngoài ra, việc áp dụng phương pháp có con người tham gia vào quy trình đảm bảo các tác tử AI luôn đáp ứng nhu cầu của người dùng đồng thời giảm thiểu rủi ro. Khi AI tiếp tục phát triển, chủ động duy trì bảo mật, quyền riêng tư và các cân nhắc về đạo đức sẽ là yếu tố then chốt để thúc đẩy niềm tin và độ tin cậy trong các hệ thống ứng dụng AI.

## Mẫu mã

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Minh họa từng bước về khung thông điệp hệ thống bằng lời nhắc siêu cấp.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Các cổng phê duyệt trước hành động, phân loại mức độ rủi ro và ghi nhật ký kiểm tra cho các tác tử đáng tin cậy.

### Bạn còn thắc mắc về cách xây dựng tác tử AI đáng tin cậy?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về tác tử AI.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI có trách nhiệm cho Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Đánh giá và khả năng quan sát trong Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Thông điệp hệ thống về an toàn</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Mẫu đánh giá rủi ro</a>

## Bài học trước

[RAG tác tử](../05-agentic-rag/README.md)

## Bài học tiếp theo

[Mẫu thiết kế lập kế hoạch](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->