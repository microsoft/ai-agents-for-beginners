# Tác nhân AI trong môi trường thực tế: Khả năng quan sát & Đánh giá

[![Tác nhân AI trong môi trường thực tế](../../../translated_images/vi/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Khi các tác nhân AI chuyển từ nguyên mẫu thử nghiệm sang ứng dụng trong thế giới thực, khả năng hiểu hành vi, theo dõi hiệu suất và đánh giá có hệ thống đầu ra của chúng trở nên quan trọng.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách/hiểu:
- Các khái niệm cốt lõi về khả năng quan sát và đánh giá tác nhân
- Các kỹ thuật cải thiện hiệu suất, chi phí và tính hiệu quả của tác nhân
- Những gì cần đánh giá và cách đánh giá có hệ thống các tác nhân AI của bạn
- Cách kiểm soát chi phí khi triển khai tác nhân AI vào môi trường thực tế
- Cách thêm khả năng đo lường cho các tác nhân được xây dựng bằng Microsoft Agent Framework

Mục tiêu là trang bị cho bạn kiến thức để biến các tác nhân "hộp đen" thành những hệ thống minh bạch, dễ quản lý và đáng tin cậy.

_**Lưu ý:** Điều quan trọng là triển khai các tác nhân AI an toàn và đáng tin cậy. Hãy xem thêm bài học [Xây dựng tác nhân AI đáng tin cậy](../06-building-trustworthy-agents/README.md)._

## Dấu vết và khoảng đo

Các công cụ quan sát như [Langfuse](https://langfuse.com/) hoặc [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) thường biểu diễn các lần chạy của tác nhân dưới dạng dấu vết và khoảng đo.

- **Dấu vết** biểu thị toàn bộ tác vụ của tác nhân từ đầu đến cuối (chẳng hạn như xử lý truy vấn của người dùng).
- **Khoảng đo** là các bước riêng lẻ trong dấu vết (chẳng hạn như gọi mô hình ngôn ngữ hoặc truy xuất dữ liệu).

![Cây dấu vết trong Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Nếu không có khả năng quan sát, tác nhân AI có thể giống như một "hộp đen" - trạng thái nội bộ và quá trình suy luận của nó không rõ ràng, khiến việc chẩn đoán vấn đề hoặc tối ưu hóa hiệu suất trở nên khó khăn. Khi có khả năng quan sát, tác nhân trở thành "hộp kính", mang lại sự minh bạch thiết yếu để xây dựng lòng tin và đảm bảo chúng hoạt động như dự kiến.

## Vì sao khả năng quan sát quan trọng trong môi trường thực tế

Việc chuyển các tác nhân AI sang môi trường thực tế đặt ra một loạt thách thức và yêu cầu mới. Khả năng quan sát không còn là điều "nên có" mà đã trở thành một năng lực quan trọng:

*   **Gỡ lỗi và phân tích nguyên nhân gốc rễ**: Khi tác nhân gặp lỗi hoặc tạo ra đầu ra không như mong đợi, các công cụ quan sát cung cấp dấu vết cần thiết để xác định chính xác nguồn gốc của lỗi. Điều này đặc biệt quan trọng với các tác nhân phức tạp có thể liên quan đến nhiều lệnh gọi LLM, tương tác với công cụ và logic điều kiện.
*   **Quản lý độ trễ và chi phí**: Tác nhân AI thường phụ thuộc vào LLM và các API bên ngoài khác được tính phí theo token hoặc theo lệnh gọi. Khả năng quan sát cho phép theo dõi chính xác các lệnh gọi này, giúp xác định những hoạt động quá chậm hoặc tốn kém. Nhờ đó, các nhóm có thể tối ưu hóa prompt, chọn mô hình hiệu quả hơn hoặc thiết kế lại quy trình để quản lý chi phí vận hành và đảm bảo trải nghiệm tốt cho người dùng.
*   **Lòng tin, an toàn và tuân thủ**: Trong nhiều ứng dụng, điều quan trọng là đảm bảo tác nhân hoạt động an toàn và có đạo đức. Khả năng quan sát cung cấp dấu vết kiểm tra về hành động và quyết định của tác nhân. Dấu vết này có thể được dùng để phát hiện và giảm thiểu các vấn đề như tiêm prompt, tạo nội dung có hại hoặc xử lý sai thông tin nhận dạng cá nhân (PII). Ví dụ: bạn có thể xem lại dấu vết để hiểu vì sao tác nhân đưa ra một câu trả lời nhất định hoặc sử dụng một công cụ cụ thể.
*   **Vòng lặp cải tiến liên tục**: Dữ liệu quan sát là nền tảng cho quy trình phát triển lặp đi lặp lại. Bằng cách theo dõi hiệu suất của tác nhân trong thực tế, các nhóm có thể xác định những lĩnh vực cần cải thiện, thu thập dữ liệu để tinh chỉnh mô hình và xác thực tác động của các thay đổi. Điều này tạo ra một vòng phản hồi trong đó thông tin chuyên sâu từ đánh giá trực tuyến trong môi trường thực tế cung cấp dữ liệu cho thử nghiệm và tinh chỉnh ngoại tuyến, giúp hiệu suất tác nhân ngày càng tốt hơn.

## Các chỉ số chính cần theo dõi

Để theo dõi và hiểu hành vi của tác nhân, cần theo dõi nhiều chỉ số và tín hiệu. Dù các chỉ số cụ thể có thể khác nhau tùy theo mục đích của tác nhân, một số chỉ số có tầm quan trọng phổ quát.

Dưới đây là một số chỉ số phổ biến nhất mà các công cụ quan sát theo dõi:

**Độ trễ:** Tác nhân phản hồi nhanh đến mức nào? Thời gian chờ lâu ảnh hưởng tiêu cực đến trải nghiệm người dùng. Bạn nên đo độ trễ của các tác vụ và từng bước riêng lẻ bằng cách theo dõi dấu vết các lần chạy của tác nhân. Ví dụ: một tác nhân mất 20 giây cho tất cả các lệnh gọi mô hình có thể được tăng tốc bằng cách dùng mô hình nhanh hơn hoặc chạy các lệnh gọi mô hình song song.

**Chi phí:** Mỗi lần chạy tác nhân tốn bao nhiêu? Tác nhân AI phụ thuộc vào các lệnh gọi LLM được tính phí theo token hoặc các API bên ngoài. Việc sử dụng công cụ thường xuyên hoặc nhiều prompt có thể nhanh chóng làm tăng chi phí. Chẳng hạn, nếu một tác nhân gọi LLM năm lần để cải thiện chất lượng không đáng kể, bạn cần đánh giá xem chi phí đó có hợp lý không, hoặc liệu có thể giảm số lệnh gọi hay dùng mô hình rẻ hơn. Việc theo dõi theo thời gian thực cũng có thể giúp xác định các đợt tăng đột biến bất ngờ (ví dụ: lỗi khiến API bị gọi lặp quá nhiều).

**Lỗi yêu cầu:** Tác nhân không xử lý được bao nhiêu yêu cầu? Điều này có thể bao gồm lỗi API hoặc lệnh gọi công cụ thất bại. Để giúp tác nhân hoạt động ổn định hơn trước các lỗi này trong môi trường thực tế, bạn có thể thiết lập cơ chế dự phòng hoặc thử lại. Ví dụ: nếu nhà cung cấp LLM A gặp sự cố, bạn chuyển sang nhà cung cấp LLM B làm phương án dự phòng.

**Phản hồi của người dùng:** Việc triển khai đánh giá trực tiếp từ người dùng cung cấp thông tin chuyên sâu có giá trị. Phản hồi có thể bao gồm đánh giá rõ ràng (👍thích/👎không thích, ⭐1-5 sao) hoặc nhận xét bằng văn bản. Phản hồi tiêu cực lặp đi lặp lại cần cảnh báo bạn vì đây là dấu hiệu cho thấy tác nhân không hoạt động như mong đợi.

**Phản hồi ngầm từ người dùng:** Hành vi của người dùng cung cấp phản hồi gián tiếp ngay cả khi không có đánh giá rõ ràng. Có thể kể đến việc diễn đạt lại câu hỏi ngay lập tức, truy vấn lặp lại hoặc nhấp vào nút thử lại. Ví dụ: nếu bạn thấy người dùng liên tục hỏi cùng một câu hỏi, đây là dấu hiệu cho thấy tác nhân không hoạt động như mong đợi.

**Độ chính xác:** Tác nhân tạo ra đầu ra chính xác hoặc mong muốn thường xuyên đến mức nào? Định nghĩa về độ chính xác khác nhau tùy trường hợp (ví dụ: tính đúng đắn khi giải quyết vấn đề, độ chính xác khi truy xuất thông tin, mức độ hài lòng của người dùng). Bước đầu tiên là xác định thành công có ý nghĩa gì đối với tác nhân của bạn. Bạn có thể theo dõi độ chính xác thông qua các kiểm tra tự động, điểm đánh giá hoặc nhãn hoàn thành tác vụ. Ví dụ: đánh dấu dấu vết là "thành công" hoặc "thất bại".

**Chỉ số đánh giá tự động:** Bạn cũng có thể thiết lập các bài đánh giá tự động. Chẳng hạn, bạn có thể dùng LLM để chấm điểm đầu ra của tác nhân, ví dụ như đánh giá đầu ra có hữu ích, chính xác hay không. Ngoài ra còn có một số thư viện mã nguồn mở giúp chấm điểm các khía cạnh khác nhau của tác nhân. Ví dụ: [RAGAS](https://docs.ragas.io/) dành cho tác nhân RAG hoặc [LLM Guard](https://github.com/protectai/llm-guard) để phát hiện ngôn từ có hại hoặc hành vi tiêm prompt.

Trên thực tế, kết hợp các chỉ số này sẽ giúp đánh giá toàn diện nhất tình trạng của một tác nhân AI. Trong [sổ tay ví dụ](./code_samples/10-expense_claim-demo.ipynb) của chương này, chúng tôi sẽ cho bạn thấy các chỉ số này trông như thế nào qua những ví dụ thực tế, nhưng trước tiên, chúng ta sẽ tìm hiểu quy trình đánh giá điển hình.

## Thêm khả năng đo lường cho tác nhân

Để thu thập dữ liệu theo dõi dấu vết, bạn cần thêm khả năng đo lường vào mã của mình. Mục tiêu là điều chỉnh mã tác nhân để phát ra dấu vết và chỉ số mà nền tảng quan sát có thể thu thập, xử lý và trực quan hóa.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) đã trở thành tiêu chuẩn ngành về khả năng quan sát LLM. Nền tảng này cung cấp một tập hợp API, SDK và công cụ để tạo, thu thập và xuất dữ liệu đo lường từ xa.

Có nhiều thư viện đo lường bao bọc các khung tác nhân hiện có và giúp dễ dàng xuất các khoảng đo OpenTelemetry sang công cụ quan sát. Microsoft Agent Framework tích hợp sẵn OpenTelemetry. Dưới đây là ví dụ về cách thêm khả năng đo lường cho một tác nhân MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Sổ tay ví dụ](./code_samples/10-expense_claim-demo.ipynb) trong chương này sẽ minh họa cách thêm khả năng đo lường cho tác nhân MAF của bạn.

**Tạo khoảng đo thủ công:** Mặc dù các thư viện đo lường cung cấp nền tảng tốt, thường có những trường hợp cần thông tin chi tiết hoặc tùy chỉnh hơn. Bạn có thể tạo khoảng đo thủ công để thêm logic ứng dụng tùy chỉnh. Quan trọng hơn, chúng có thể bổ sung các thuộc tính tùy chỉnh (còn gọi là thẻ hoặc siêu dữ liệu) vào các khoảng đo được tạo tự động hoặc thủ công. Các thuộc tính này có thể bao gồm dữ liệu đặc thù theo nghiệp vụ, phép tính trung gian hoặc bất kỳ ngữ cảnh nào hữu ích cho việc gỡ lỗi hoặc phân tích, chẳng hạn như `user_id`, `session_id` hoặc `model_version`.

Ví dụ về cách tạo dấu vết và khoảng đo thủ công bằng [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Đánh giá tác nhân

Khả năng quan sát cung cấp cho chúng ta các chỉ số, còn đánh giá là quá trình phân tích dữ liệu đó (và thực hiện kiểm thử) để xác định tác nhân AI hoạt động tốt đến đâu và có thể cải thiện như thế nào. Nói cách khác, khi đã có các dấu vết và chỉ số, bạn sẽ sử dụng chúng ra sao để đánh giá tác nhân và đưa ra quyết định?

Đánh giá thường xuyên rất quan trọng vì tác nhân AI thường không mang tính xác định và có thể thay đổi (thông qua các bản cập nhật hoặc hành vi mô hình bị sai lệch) – nếu không đánh giá, bạn sẽ không biết liệu "tác nhân thông minh" của mình có thực sự hoàn thành tốt nhiệm vụ hay đang bị suy giảm hiệu suất.

Có hai loại đánh giá dành cho tác nhân AI: **đánh giá trực tuyến** và **đánh giá ngoại tuyến**. Cả hai đều có giá trị và bổ trợ cho nhau. Chúng ta thường bắt đầu bằng đánh giá ngoại tuyến, vì đây là bước tối thiểu cần thiết trước khi triển khai bất kỳ tác nhân nào.

### Đánh giá ngoại tuyến

![Các mục trong tập dữ liệu trên Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Quá trình này bao gồm đánh giá tác nhân trong một môi trường được kiểm soát, thường sử dụng tập dữ liệu kiểm thử thay vì truy vấn trực tiếp từ người dùng. Bạn sử dụng các tập dữ liệu được tuyển chọn, trong đó bạn biết đầu ra dự kiến hoặc hành vi đúng là gì, rồi chạy tác nhân trên các tập dữ liệu đó.

Chẳng hạn, nếu xây dựng một tác nhân giải toán có lời văn, bạn có thể có một [tập dữ liệu kiểm thử](https://huggingface.co/datasets/openai/gsm8k) gồm 100 bài toán với đáp án đã biết. Đánh giá ngoại tuyến thường được thực hiện trong quá trình phát triển (và có thể là một phần của quy trình CI/CD) để kiểm tra các cải tiến hoặc ngăn ngừa suy giảm. Lợi ích là quá trình này **có thể lặp lại và cung cấp các chỉ số độ chính xác rõ ràng vì bạn có dữ liệu chuẩn để đối chiếu**. Bạn cũng có thể mô phỏng truy vấn của người dùng và so sánh phản hồi của tác nhân với câu trả lời lý tưởng, hoặc sử dụng các chỉ số tự động như đã mô tả ở trên.

Thách thức chính của đánh giá ngoại tuyến là đảm bảo tập dữ liệu kiểm thử toàn diện và luôn phù hợp – tác nhân có thể hoạt động tốt trên một tập kiểm thử cố định nhưng gặp những truy vấn rất khác trong môi trường thực tế. Vì vậy, bạn nên cập nhật các tập kiểm thử bằng những trường hợp biên và ví dụ mới phản ánh các tình huống trong thế giới thực​. Sử dụng kết hợp các trường hợp “kiểm tra nhanh” nhỏ và các tập đánh giá lớn hơn sẽ hữu ích: tập nhỏ để kiểm tra nhanh, tập lớn hơn để đo lường hiệu suất toàn diện​.

### Đánh giá trực tuyến

![Tổng quan về các chỉ số quan sát](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Đây là việc đánh giá tác nhân trong môi trường thực tế, tức là trong quá trình sử dụng thực tế ở môi trường triển khai. Đánh giá trực tuyến bao gồm việc theo dõi hiệu suất của tác nhân trong các tương tác thực với người dùng và liên tục phân tích kết quả.

Ví dụ: bạn có thể theo dõi tỷ lệ thành công, điểm hài lòng của người dùng hoặc các chỉ số khác trên lưu lượng truy cập trực tiếp. Ưu điểm của đánh giá trực tuyến là **nắm bắt được những điều bạn có thể không dự đoán trước trong môi trường thử nghiệm** – bạn có thể quan sát sự trôi dạt của mô hình theo thời gian (nếu hiệu quả của tác nhân giảm khi các mẫu đầu vào thay đổi) và phát hiện các truy vấn hoặc tình huống bất ngờ không có trong dữ liệu kiểm thử​. Phương pháp này cung cấp bức tranh chân thực về cách tác nhân hoạt động trong thực tế.

Đánh giá trực tuyến thường bao gồm việc thu thập phản hồi ngầm và rõ ràng từ người dùng như đã đề cập, đồng thời có thể chạy thử nghiệm bóng hoặc thử nghiệm A/B (trong đó phiên bản mới của tác nhân chạy song song để so sánh với phiên bản cũ). Thách thức là việc lấy nhãn hoặc điểm số đáng tin cậy cho các tương tác thực có thể khó khăn – bạn có thể phải dựa vào phản hồi của người dùng hoặc các chỉ số ở bước sau (chẳng hạn như người dùng có nhấp vào kết quả hay không).

### Kết hợp cả hai

Đánh giá trực tuyến và ngoại tuyến không loại trừ lẫn nhau; chúng bổ trợ cho nhau rất tốt. Thông tin chuyên sâu từ hoạt động theo dõi trực tuyến (ví dụ: các loại truy vấn mới của người dùng mà tác nhân xử lý kém) có thể được dùng để bổ sung và cải thiện các tập dữ liệu kiểm thử ngoại tuyến. Ngược lại, các tác nhân hoạt động tốt trong kiểm thử ngoại tuyến có thể được triển khai và theo dõi trực tuyến với độ tin cậy cao hơn.

Trên thực tế, nhiều nhóm áp dụng một vòng lặp:

_đánh giá ngoại tuyến -> triển khai -> theo dõi trực tuyến -> thu thập các trường hợp lỗi mới -> thêm vào tập dữ liệu ngoại tuyến -> tinh chỉnh tác nhân -> lặp lại_.

## Các vấn đề thường gặp

Khi triển khai tác nhân AI vào môi trường thực tế, bạn có thể gặp nhiều thách thức. Dưới đây là một số vấn đề thường gặp và giải pháp tiềm năng:

| **Vấn đề**    | **Giải pháp tiềm năng**   |
| ------------- | ------------------ |
| Tác nhân AI không thực hiện nhiệm vụ một cách nhất quán | - Tinh chỉnh prompt cung cấp cho tác nhân AI; làm rõ các mục tiêu.<br>- Xác định những trường hợp có thể chia nhiệm vụ thành các nhiệm vụ con và giao cho nhiều tác nhân xử lý. |
| Tác nhân AI rơi vào vòng lặp liên tục  | - Đảm bảo có các điều kiện và tiêu chí kết thúc rõ ràng để tác nhân biết khi nào cần dừng quy trình.<br>- Với các tác vụ phức tạp đòi hỏi suy luận và lập kế hoạch, hãy dùng mô hình lớn hơn chuyên về các tác vụ suy luận. |
| Lệnh gọi công cụ của tác nhân AI hoạt động kém   | - Kiểm thử và xác thực đầu ra của công cụ bên ngoài hệ thống tác nhân.<br>- Tinh chỉnh các tham số, prompt và cách đặt tên công cụ đã xác định.  |
| Hệ thống đa tác nhân hoạt động không nhất quán | - Tinh chỉnh prompt dành cho từng tác nhân để đảm bảo chúng cụ thể và khác biệt với nhau.<br>- Xây dựng hệ thống phân cấp bằng cách sử dụng tác nhân "định tuyến" hoặc tác nhân điều khiển để xác định tác nhân phù hợp. |

Khả năng quan sát có thể giúp xác định hiệu quả hơn nhiều vấn đề trong số này. Các dấu vết và chỉ số đã thảo luận trước đó giúp xác định chính xác vấn đề xảy ra ở đâu trong quy trình của tác nhân, nhờ đó việc gỡ lỗi và tối ưu hóa hiệu quả hơn nhiều.

## Quản lý chi phí

Dưới đây là một số chiến lược quản lý chi phí triển khai tác nhân AI vào môi trường thực tế:

**Sử dụng các mô hình nhỏ hơn:** Các Mô hình Ngôn ngữ Nhỏ (SLM) có thể hoạt động hiệu quả trong một số trường hợp sử dụng tác tử nhất định và sẽ giảm đáng kể chi phí. Như đã đề cập trước đó, xây dựng một hệ thống đánh giá để xác định và so sánh hiệu suất với các mô hình lớn hơn là cách tốt nhất để hiểu SLM sẽ hoạt động tốt như thế nào trong trường hợp sử dụng của bạn. Hãy cân nhắc sử dụng SLM cho các tác vụ đơn giản hơn như phân loại ý định hoặc trích xuất tham số, đồng thời dành các mô hình lớn hơn cho việc suy luận phức tạp.

**Sử dụng mô hình định tuyến:** Một chiến lược tương tự là sử dụng nhiều mô hình với các kích cỡ khác nhau. Bạn có thể dùng LLM/SLM hoặc hàm serverless để định tuyến yêu cầu dựa trên độ phức tạp đến các mô hình phù hợp nhất. Điều này cũng sẽ giúp giảm chi phí đồng thời đảm bảo hiệu suất cho các tác vụ phù hợp. Ví dụ: định tuyến các truy vấn đơn giản đến những mô hình nhỏ hơn, nhanh hơn và chỉ sử dụng các mô hình lớn, đắt tiền cho những tác vụ suy luận phức tạp.

**Lưu vào bộ nhớ đệm các phản hồi:** Xác định các yêu cầu và tác vụ phổ biến, rồi cung cấp phản hồi trước khi chúng đi qua hệ thống tác tử của bạn là một cách tốt để giảm số lượng các yêu cầu tương tự. Bạn thậm chí có thể triển khai một luồng để xác định mức độ tương đồng giữa một yêu cầu với các yêu cầu đã lưu trong bộ nhớ đệm bằng cách sử dụng các mô hình AI cơ bản hơn. Chiến lược này có thể giảm đáng kể chi phí cho các câu hỏi thường gặp hoặc quy trình làm việc phổ biến.

## Hãy xem cách thức hoạt động trong thực tế

Để chạy [sổ tay đánh giá Foundry](./code_samples/10-python-agent-framework.ipynb), hãy hoàn tất [thiết lập khóa học](../00-course-setup/README.md#verify-your-setup). Bộ đánh giá của sổ tay này sử dụng cùng một triển khai mô hình và không yêu cầu dịch vụ đo từ xa bên ngoài.

Trong [sổ tay ví dụ của phần này](./code_samples/10-expense_claim-demo.ipynb), chúng ta sẽ xem các ví dụ về cách sử dụng công cụ quan sát để theo dõi và đánh giá tác tử của mình.


### Bạn còn câu hỏi nào về tác tử AI trong môi trường thực tế không?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những học viên khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về tác tử AI của bạn.

## Bài học trước

[Mẫu thiết kế siêu nhận thức](../09-metacognition/README.md)

## Bài học tiếp theo

[Các giao thức tác tử](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->