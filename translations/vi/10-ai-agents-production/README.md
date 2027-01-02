# Tác nhân AI trong môi trường sản xuất: Khả năng quan sát và đánh giá

[![Tác nhân AI trong môi trường sản xuất](../../../translated_images/vi/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Khi các tác nhân AI chuyển từ nguyên mẫu thử nghiệm sang ứng dụng thực tế, khả năng hiểu hành vi, theo dõi hiệu suất và đánh giá đầu ra một cách có hệ thống trở nên quan trọng.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách/hiểu:
- Các khái niệm cốt lõi về khả năng quan sát và đánh giá tác nhân
- Các kỹ thuật cải thiện hiệu suất, chi phí và hiệu quả của tác nhân
- Cách đánh giá tác nhân AI một cách có hệ thống và những yếu tố cần đánh giá
- Cách kiểm soát chi phí khi triển khai tác nhân AI vào môi trường sản xuất
- Cách tích hợp khả năng quan sát cho các tác nhân được xây dựng bằng Microsoft Agent Framework

Mục tiêu là trang bị cho bạn kiến thức để biến các tác nhân “hộp đen” thành hệ thống minh bạch, dễ quản lý và đáng tin cậy.

_**Lưu ý:** Điều quan trọng là triển khai các tác nhân AI an toàn và đáng tin cậy. Hãy xem bài học [Xây dựng tác nhân AI đáng tin cậy](../06-building-trustworthy-agents/README.md) nữa._

## Trace và span

Các công cụ về khả năng quan sát như [Langfuse](https://langfuse.com/) hoặc [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) thường biểu diễn các lần chạy tác nhân dưới dạng trace và span.

- **Trace** biểu thị toàn bộ tác vụ của tác nhân từ đầu đến cuối (chẳng hạn như xử lý truy vấn của người dùng).
- **Span** là các bước riêng lẻ trong trace (chẳng hạn như gọi mô hình ngôn ngữ hoặc truy xuất dữ liệu).

![Cây trace trong Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Nếu không có khả năng quan sát, tác nhân AI có thể giống như một “hộp đen” — trạng thái bên trong và quá trình suy luận của nó không minh bạch, khiến việc chẩn đoán sự cố hoặc tối ưu hóa hiệu suất trở nên khó khăn. Khi có khả năng quan sát, tác nhân trở thành “hộp kính”, mang lại sự minh bạch thiết yếu để xây dựng lòng tin và đảm bảo chúng hoạt động đúng như dự kiến. 

## Vì sao khả năng quan sát quan trọng trong môi trường sản xuất

Việc chuyển tác nhân AI sang môi trường sản xuất đặt ra nhiều thách thức và yêu cầu mới. Khả năng quan sát không còn là thứ “có thì tốt” mà đã trở thành năng lực thiết yếu:

*   **Gỡ lỗi và phân tích nguyên nhân gốc rễ**: Khi tác nhân gặp lỗi hoặc tạo ra đầu ra ngoài dự kiến, các công cụ về khả năng quan sát cung cấp trace cần thiết để xác định nguồn gốc lỗi. Điều này đặc biệt quan trọng với các tác nhân phức tạp có thể bao gồm nhiều lần gọi LLM, tương tác với công cụ và logic điều kiện.
*   **Quản lý độ trễ và chi phí**: Tác nhân AI thường dựa vào LLM và các API bên ngoài khác, được tính phí theo token hoặc theo lần gọi. Khả năng quan sát cho phép theo dõi chính xác các lần gọi này, giúp xác định những thao tác quá chậm hoặc tốn kém. Nhờ đó, nhóm có thể tối ưu hóa prompt, chọn mô hình hiệu quả hơn hoặc thiết kế lại quy trình để quản lý chi phí vận hành và đảm bảo trải nghiệm tốt cho người dùng.
*   **Lòng tin, an toàn và tuân thủ**: Trong nhiều ứng dụng, điều quan trọng là phải đảm bảo tác nhân hoạt động an toàn và có đạo đức. Khả năng quan sát cung cấp nhật ký kiểm tra về các hành động và quyết định của tác nhân. Nhật ký này có thể được dùng để phát hiện và giảm thiểu các vấn đề như chèn prompt, tạo nội dung có hại hoặc xử lý sai thông tin nhận dạng cá nhân (PII). Ví dụ: bạn có thể xem lại trace để hiểu vì sao tác nhân đưa ra một phản hồi nhất định hoặc sử dụng một công cụ cụ thể.
*   **Vòng lặp cải tiến liên tục**: Dữ liệu về khả năng quan sát là nền tảng của quy trình phát triển lặp. Bằng cách theo dõi hiệu suất của tác nhân trong thực tế, các nhóm có thể xác định những điểm cần cải thiện, thu thập dữ liệu để tinh chỉnh mô hình và xác thực tác động của các thay đổi. Điều này tạo ra vòng phản hồi trong đó thông tin từ đánh giá trực tuyến trong môi trường sản xuất giúp định hướng thử nghiệm và tinh chỉnh ngoại tuyến, qua đó liên tục cải thiện hiệu suất của tác nhân.

## Các chỉ số chính cần theo dõi

Để theo dõi và hiểu hành vi của tác nhân, cần theo dõi nhiều chỉ số và tín hiệu. Các chỉ số cụ thể có thể khác nhau tùy theo mục đích của tác nhân, nhưng một số chỉ số quan trọng trong mọi trường hợp.

Sau đây là một số chỉ số phổ biến nhất mà các công cụ về khả năng quan sát theo dõi:

**Độ trễ:** Tác nhân phản hồi nhanh đến mức nào? Thời gian chờ lâu ảnh hưởng tiêu cực đến trải nghiệm người dùng. Bạn nên đo độ trễ của các tác vụ và từng bước riêng lẻ bằng cách theo dõi các lần chạy của tác nhân. Ví dụ: có thể tăng tốc một tác nhân mất 20 giây cho tất cả các lần gọi mô hình bằng cách dùng mô hình nhanh hơn hoặc chạy các lần gọi mô hình song song.

**Chi phí:** Chi phí cho mỗi lần chạy tác nhân là bao nhiêu? Tác nhân AI dựa vào các lần gọi LLM tính phí theo token hoặc các API bên ngoài. Việc sử dụng công cụ thường xuyên hoặc gửi nhiều prompt có thể nhanh chóng làm tăng chi phí. Ví dụ: nếu tác nhân gọi LLM năm lần để cải thiện chất lượng không đáng kể, bạn cần đánh giá xem chi phí có hợp lý không, hay có thể giảm số lần gọi hoặc dùng mô hình rẻ hơn. Việc theo dõi theo thời gian thực cũng có thể giúp xác định các mức tăng đột biến bất thường (ví dụ: lỗi khiến API bị gọi lặp quá nhiều).

**Lỗi yêu cầu:** Có bao nhiêu yêu cầu của tác nhân bị thất bại? Điều này có thể bao gồm lỗi API hoặc lỗi gọi công cụ. Để giúp tác nhân chống chịu tốt hơn với những lỗi này trong môi trường sản xuất, bạn có thể thiết lập phương án dự phòng hoặc thử lại. Ví dụ: nếu nhà cung cấp LLM A ngừng hoạt động, bạn chuyển sang nhà cung cấp LLM B làm phương án dự phòng.

**Phản hồi của người dùng:** Việc triển khai đánh giá trực tiếp từ người dùng mang lại thông tin hữu ích. Có thể bao gồm các đánh giá rõ ràng (👍 thích/👎 không thích, ⭐ từ 1–5 sao) hoặc nhận xét bằng văn bản. Phản hồi tiêu cực lặp lại cần khiến bạn chú ý, vì đây là dấu hiệu cho thấy tác nhân không hoạt động như mong đợi. 

**Phản hồi ngầm từ người dùng:** Hành vi của người dùng cung cấp phản hồi gián tiếp ngay cả khi không có đánh giá rõ ràng. Chẳng hạn, người dùng diễn đạt lại câu hỏi ngay lập tức, hỏi đi hỏi lại hoặc nhấn nút thử lại. Ví dụ: nếu thấy người dùng liên tục hỏi cùng một câu hỏi, đó là dấu hiệu cho thấy tác nhân không hoạt động như mong đợi.

**Độ chính xác:** Tác nhân tạo ra đầu ra chính xác hoặc mong muốn thường xuyên đến mức nào? Cách định nghĩa độ chính xác có thể khác nhau (ví dụ: mức độ chính xác khi giải quyết vấn đề, độ chính xác khi truy xuất thông tin, mức độ hài lòng của người dùng). Bước đầu tiên là xác định thành công đối với tác nhân của bạn có nghĩa là gì. Bạn có thể theo dõi độ chính xác thông qua các bước kiểm tra tự động, điểm đánh giá hoặc nhãn hoàn thành tác vụ. Ví dụ: đánh dấu trace là “thành công” hoặc “thất bại”. 

**Chỉ số đánh giá tự động:** Bạn cũng có thể thiết lập các bước đánh giá tự động. Chẳng hạn, bạn có thể dùng LLM để chấm điểm đầu ra của tác nhân, ví dụ đánh giá đầu ra có hữu ích, chính xác hay không. Ngoài ra còn có một số thư viện mã nguồn mở giúp chấm điểm các khía cạnh khác nhau của tác nhân. Ví dụ: [RAGAS](https://docs.ragas.io/) dành cho tác nhân RAG hoặc [LLM Guard](https://github.com/protectai/llm-guard) để phát hiện ngôn ngữ có hại hoặc hành vi chèn prompt. 

Trên thực tế, kết hợp các chỉ số này sẽ giúp đánh giá toàn diện nhất tình trạng của tác nhân AI. Trong các chương này [sổ tay ví dụ](./code_samples/10-expense_claim-demo.ipynb), chúng tôi sẽ cho bạn thấy các chỉ số này trông như thế nào qua những ví dụ thực tế, nhưng trước tiên, hãy tìm hiểu quy trình đánh giá thường diễn ra ra sao.

## Tích hợp khả năng quan sát cho tác nhân

Để thu thập dữ liệu truy vết, bạn cần tích hợp khả năng quan sát vào mã của mình. Mục tiêu là điều chỉnh mã của tác nhân để phát ra trace và chỉ số, từ đó nền tảng quan sát có thể thu thập, xử lý và trực quan hóa.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) đã trở thành tiêu chuẩn của ngành về khả năng quan sát LLM. Tiêu chuẩn này cung cấp một bộ API, SDK và công cụ để tạo, thu thập và xuất dữ liệu telemetry. 

Có nhiều thư viện tích hợp khả năng quan sát bọc các framework tác nhân hiện có và giúp dễ dàng xuất span OpenTelemetry sang công cụ quan sát. Microsoft Agent Framework tích hợp OpenTelemetry sẵn. Dưới đây là ví dụ về cách tích hợp khả năng quan sát cho tác nhân MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Sổ tay [ví dụ](./code_samples/10-expense_claim-demo.ipynb) trong chương này sẽ minh họa cách tích hợp khả năng quan sát cho tác nhân MAF của bạn.

**Tạo span thủ công:** Mặc dù các thư viện tích hợp khả năng quan sát cung cấp nền tảng tốt, đôi khi cần thông tin chi tiết hơn hoặc tùy chỉnh. Bạn có thể tạo span thủ công để bổ sung logic ứng dụng tùy chỉnh. Quan trọng hơn, bạn có thể bổ sung thuộc tính tùy chỉnh vào các span được tạo tự động hoặc thủ công (còn gọi là thẻ hoặc siêu dữ liệu). Các thuộc tính này có thể bao gồm dữ liệu đặc thù của doanh nghiệp, các phép tính trung gian hoặc bất kỳ ngữ cảnh nào hữu ích cho việc gỡ lỗi hoặc phân tích, chẳng hạn như `user_id`, `session_id`, hoặc `model_version`.

Ví dụ về cách tạo trace và span thủ công bằng [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Đánh giá tác nhân

Khả năng quan sát cung cấp cho chúng ta các chỉ số, còn đánh giá là quá trình phân tích dữ liệu đó (và tiến hành kiểm thử) để xác định tác nhân AI hoạt động tốt đến mức nào và có thể cải thiện ra sao. Nói cách khác, khi đã có trace và chỉ số, bạn sẽ sử dụng chúng như thế nào để đánh giá tác nhân và đưa ra quyết định? 

Việc đánh giá thường xuyên rất quan trọng vì các tác nhân AI thường không mang tính xác định và có thể thay đổi (do các bản cập nhật hoặc hành vi mô hình biến đổi) — nếu không đánh giá, bạn sẽ không biết liệu “tác nhân thông minh” có thực sự làm tốt nhiệm vụ hay đã bị suy giảm hiệu suất.

Có hai loại đánh giá dành cho tác nhân AI: **đánh giá trực tuyến** và **đánh giá ngoại tuyến**. Cả hai đều có giá trị và bổ trợ cho nhau. Thông thường, chúng ta bắt đầu bằng đánh giá ngoại tuyến, vì đây là bước tối thiểu cần thiết trước khi triển khai bất kỳ tác nhân nào.

### Đánh giá ngoại tuyến

![Các mục trong tập dữ liệu của Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Phương pháp này đánh giá tác nhân trong môi trường được kiểm soát, thường sử dụng tập dữ liệu kiểm thử thay vì truy vấn thực tế của người dùng. Bạn sử dụng các tập dữ liệu được tuyển chọn, trong đó đã biết đầu ra mong đợi hoặc hành vi đúng, rồi chạy tác nhân trên những dữ liệu đó. 

Ví dụ: nếu bạn xây dựng một tác nhân giải bài toán có lời văn, bạn có thể có một [tập dữ liệu kiểm thử](https://huggingface.co/datasets/openai/gsm8k) gồm 100 bài toán với đáp án đã biết. Đánh giá ngoại tuyến thường được thực hiện trong quá trình phát triển (và có thể là một phần của quy trình CI/CD) để kiểm tra cải tiến hoặc ngăn ngừa suy giảm. Lợi ích là phương pháp này **có thể lặp lại và cho phép thu được các chỉ số độ chính xác rõ ràng vì bạn có dữ liệu chuẩn**. Bạn cũng có thể mô phỏng truy vấn của người dùng và đo lường phản hồi của tác nhân so với câu trả lời lý tưởng, hoặc sử dụng các chỉ số tự động như đã mô tả ở trên. 

Thách thức chính của đánh giá ngoại tuyến là đảm bảo tập dữ liệu kiểm thử toàn diện và luôn phù hợp — tác nhân có thể hoạt động tốt trên một tập kiểm thử cố định nhưng lại gặp những truy vấn rất khác trong môi trường sản xuất. Vì vậy, bạn nên cập nhật tập kiểm thử bằng các trường hợp biên và ví dụ mới phản ánh tình huống thực tế. Kết hợp các trường hợp “kiểm thử nhanh” nhỏ với các tập đánh giá lớn hơn sẽ rất hữu ích: tập nhỏ để kiểm tra nhanh và tập lớn hơn để đánh giá hiệu suất toàn diện.

### Đánh giá trực tuyến 

![Tổng quan về các chỉ số quan sát](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Đây là việc đánh giá tác nhân trong môi trường thực tế, tức là trong quá trình sử dụng thật ở môi trường sản xuất. Đánh giá trực tuyến bao gồm việc theo dõi hiệu suất của tác nhân trong các tương tác thực với người dùng và liên tục phân tích kết quả. 

Ví dụ: bạn có thể theo dõi tỷ lệ thành công, điểm hài lòng của người dùng hoặc các chỉ số khác trên lưu lượng truy cập thực tế. Ưu điểm của đánh giá trực tuyến là phương pháp này **ghi nhận được những điều bạn có thể không lường trước trong môi trường thử nghiệm** — bạn có thể quan sát hiện tượng trôi dạt của mô hình theo thời gian (nếu hiệu quả của tác nhân suy giảm khi các kiểu đầu vào thay đổi) và phát hiện những truy vấn hoặc tình huống bất ngờ không có trong dữ liệu kiểm thử. Phương pháp này cho thấy chính xác cách tác nhân hoạt động trong thực tế. 

Đánh giá trực tuyến thường bao gồm việc thu thập phản hồi ngầm và rõ ràng của người dùng như đã đề cập, đồng thời có thể chạy thử nghiệm bóng hoặc thử nghiệm A/B (trong đó phiên bản mới của tác nhân chạy song song để so sánh với phiên bản cũ). Thách thức là việc lấy nhãn hoặc điểm số đáng tin cậy cho các tương tác thực tế có thể khó khăn — bạn có thể phải dựa vào phản hồi của người dùng hoặc các chỉ số ở bước tiếp theo (chẳng hạn như người dùng có nhấp vào kết quả hay không). 

### Kết hợp cả hai

Đánh giá trực tuyến và ngoại tuyến không loại trừ lẫn nhau; chúng bổ trợ cho nhau rất hiệu quả. Thông tin thu được từ hoạt động giám sát trực tuyến (ví dụ: các dạng truy vấn mới của người dùng mà tác nhân xử lý kém) có thể được dùng để bổ sung và cải thiện tập dữ liệu kiểm thử ngoại tuyến. Ngược lại, các tác nhân hoạt động tốt trong kiểm thử ngoại tuyến có thể được triển khai tự tin hơn và tiếp tục theo dõi trực tuyến. 

Trên thực tế, nhiều nhóm áp dụng một vòng lặp: 

_đánh giá ngoại tuyến -> triển khai -> giám sát trực tuyến -> thu thập các trường hợp lỗi mới -> bổ sung vào tập dữ liệu ngoại tuyến -> tinh chỉnh tác nhân -> lặp lại_.

## Các vấn đề thường gặp

Khi triển khai tác nhân AI vào môi trường sản xuất, bạn có thể gặp nhiều thách thức. Sau đây là một số vấn đề thường gặp và giải pháp tiềm năng:

| **Vấn đề**    | **Giải pháp tiềm năng**   |
| ------------- | ------------------ |
| Tác nhân AI không thực hiện nhiệm vụ nhất quán | - Tinh chỉnh prompt đưa cho tác nhân AI; nêu rõ mục tiêu.<br>- Xác định xem việc chia nhiệm vụ thành các nhiệm vụ con và giao cho nhiều tác nhân xử lý có hữu ích hay không. |
| Tác nhân AI rơi vào vòng lặp liên tục  | - Đảm bảo có điều kiện kết thúc rõ ràng để tác nhân biết khi nào cần dừng quy trình.<br>- Với các nhiệm vụ phức tạp đòi hỏi suy luận và lập kế hoạch, hãy dùng mô hình lớn hơn được chuyên biệt hóa cho các tác vụ suy luận. |
| Các lệnh gọi công cụ của tác nhân AI hoạt động kém   | - Kiểm thử và xác thực đầu ra của công cụ bên ngoài hệ thống tác nhân.<br>- Tinh chỉnh các tham số, prompt và tên công cụ đã xác định.  |
| Hệ thống đa tác nhân hoạt động không nhất quán | - Tinh chỉnh prompt dành cho từng tác nhân để đảm bảo chúng cụ thể và khác biệt với nhau.<br>- Xây dựng hệ thống phân cấp bằng cách sử dụng tác nhân “định tuyến” hoặc tác nhân điều khiển để xác định tác nhân nào phù hợp. |

Có thể xác định nhiều vấn đề trong số này hiệu quả hơn khi đã có khả năng quan sát. Các trace và chỉ số đã thảo luận giúp xác định chính xác vị trí phát sinh vấn đề trong quy trình làm việc của tác nhân, nhờ đó việc gỡ lỗi và tối ưu hóa hiệu quả hơn nhiều.

## Quản lý chi phí

Sau đây là một số chiến lược quản lý chi phí khi triển khai tác nhân AI vào môi trường sản xuất:

**Sử dụng các mô hình nhỏ hơn:** Mô hình ngôn ngữ nhỏ (SLM) có thể hoạt động hiệu quả trong một số trường hợp sử dụng tác tử nhất định và giúp giảm đáng kể chi phí. Như đã đề cập trước đó, xây dựng một hệ thống đánh giá để xác định và so sánh hiệu suất với các mô hình lớn hơn là cách tốt nhất để hiểu SLM sẽ hoạt động tốt như thế nào trong trường hợp sử dụng của bạn. Hãy cân nhắc dùng SLM cho các tác vụ đơn giản hơn như phân loại ý định hoặc trích xuất tham số, đồng thời dành các mô hình lớn hơn cho những tác vụ suy luận phức tạp.

**Sử dụng mô hình định tuyến:** Một chiến lược tương tự là sử dụng nhiều loại mô hình với các kích cỡ khác nhau. Bạn có thể dùng một LLM/SLM hoặc hàm serverless để định tuyến yêu cầu dựa trên độ phức tạp đến mô hình phù hợp nhất. Cách này cũng giúp giảm chi phí đồng thời đảm bảo hiệu suất cho đúng tác vụ. Ví dụ: định tuyến các truy vấn đơn giản đến mô hình nhỏ hơn, nhanh hơn và chỉ dùng các mô hình lớn, tốn kém cho những tác vụ suy luận phức tạp.

**Lưu vào bộ nhớ đệm các phản hồi:** Xác định những yêu cầu và tác vụ thường gặp, rồi cung cấp phản hồi trước khi chúng đi qua hệ thống tác tử là một cách hiệu quả để giảm số lượng yêu cầu tương tự. Bạn thậm chí có thể triển khai quy trình dùng các mô hình AI cơ bản hơn để xác định mức độ tương đồng giữa một yêu cầu với những yêu cầu đã lưu trong bộ nhớ đệm. Chiến lược này có thể giúp giảm đáng kể chi phí đối với các câu hỏi thường gặp hoặc quy trình làm việc phổ biến.

## Hãy xem cách hoạt động trong thực tế

Để chạy [sổ tay đánh giá Foundry](./code_samples/10-python-agent-framework.ipynb), hãy hoàn tất [quy trình thiết lập khóa học](../00-course-setup/README.md#verify-your-setup). Trình đánh giá của sổ tay sử dụng cùng một lượt triển khai mô hình và không yêu cầu dịch vụ đo từ xa bên ngoài.

Trong [sổ tay ví dụ của phần này](./code_samples/10-expense_claim-demo.ipynb), chúng ta sẽ xem các ví dụ về cách dùng công cụ khả năng quan sát để giám sát và đánh giá tác tử.


### Bạn còn câu hỏi nào về tác tử AI trong môi trường sản xuất?

Hãy tham gia [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về tác tử AI.

## Sẵn sàng triển khai chưa?

Giờ đây, bạn đã biết cách quan sát một tác tử bằng dấu vết, khoảng thời gian và chỉ số, cũng như cách đánh giá tác tử ngoại tuyến và trực tuyến. Những ý tưởng này sẽ được phát triển thêm trong các bài học sau, bao gồm Bài học 16 về triển khai ở quy mô lớn. Nếu muốn tìm hiểu một khóa học riêng biệt, từ đầu đến cuối, kết hợp các phương pháp thực tiễn trong môi trường sản xuất trên một tác tử duy nhất, hãy khám phá:

**[Xây dựng tác tử AI từ con số không đến môi trường sản xuất](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** được thiết kế để học theo trình tự, dựa trên một ví dụ duy nhất: một **tác tử tiếp nhận nhân viên lập trình mới**. Khóa học hướng dẫn tác tử đó xuyên suốt toàn bộ vòng đời:

- **Thiết kế**, sau đó **xây dựng** bằng Microsoft Agent Framework.
- **Đánh giá** trong Microsoft Foundry, áp dụng các ý tưởng đánh giá ngoại tuyến và trực tuyến trong bài học này.
- **Triển khai** dưới dạng tác tử được lưu trữ và chuẩn bị sẵn sàng cho môi trường sản xuất: quản trị, bộ nhớ, bộ công cụ thông qua MCP và A2A.

Khóa học này giới thiệu các khái niệm về môi trường sản xuất trong nhiều bài học, còn Zero To Production kết hợp chúng thành một hành trình xuyên suốt từ đầu đến cuối với một tác tử duy nhất.

## Bài học trước

[Mẫu thiết kế siêu nhận thức](../09-metacognition/README.md)

## Bài học tiếp theo

[Các giao thức tác tử](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->