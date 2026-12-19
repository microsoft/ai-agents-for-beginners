[![Thiết kế đa tác nhân](../../../translated_images/vi/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

# Các mẫu thiết kế đa tác nhân

Ngay khi bắt đầu làm việc trên một dự án có nhiều tác nhân, bạn sẽ cần cân nhắc mẫu thiết kế đa tác nhân. Tuy nhiên, có thể chưa rõ ngay khi nào nên chuyển sang dùng nhiều tác nhân và những lợi ích là gì.

## Giới thiệu

Sổ tay [đa tác nhân](./code_samples/08-python-agent-framework.ipynb) sử dụng một triển khai Foundry cho tất cả tác nhân. Hãy hoàn thành [thiết lập khóa học](../00-course-setup/README.md#verify-your-setup); không cần kết nối Bing cho sổ tay này.

Trong bài học này, chúng ta sẽ tìm câu trả lời cho các câu hỏi sau:

- Những tình huống nào phù hợp để áp dụng nhiều tác nhân?
- Sử dụng nhiều tác nhân có những lợi ích gì so với việc chỉ dùng một tác nhân duy nhất để thực hiện nhiều nhiệm vụ?
- Các khối cấu thành để triển khai mẫu thiết kế đa tác nhân là gì?
- Làm thế nào để theo dõi cách các tác nhân tương tác với nhau?

## Mục tiêu học tập

Sau bài học này, bạn sẽ có thể:

- Xác định những tình huống phù hợp để áp dụng nhiều tác nhân
- Nhận biết lợi ích của việc sử dụng nhiều tác nhân so với một tác nhân duy nhất.
- Hiểu các khối cấu thành để triển khai mẫu thiết kế đa tác nhân.

Bức tranh tổng thể là gì?

*Đa tác nhân là một mẫu thiết kế cho phép nhiều tác nhân cùng làm việc để đạt được mục tiêu chung*.

Mẫu này được sử dụng rộng rãi trong nhiều lĩnh vực, bao gồm robot học, hệ thống tự hành và điện toán phân tán.

## Các tình huống phù hợp để áp dụng nhiều tác nhân

Vậy những tình huống nào phù hợp để sử dụng nhiều tác nhân? Có rất nhiều tình huống mà việc sử dụng nhiều tác nhân mang lại lợi ích, đặc biệt là trong các trường hợp sau:

- **Khối lượng công việc lớn**: Có thể chia khối lượng công việc lớn thành các nhiệm vụ nhỏ hơn và giao cho những tác nhân khác nhau, nhờ đó xử lý song song và hoàn thành nhanh hơn. Một ví dụ là nhiệm vụ xử lý dữ liệu quy mô lớn.
- **Nhiệm vụ phức tạp**: Tương tự như khối lượng công việc lớn, các nhiệm vụ phức tạp có thể được chia thành những nhiệm vụ con nhỏ hơn và giao cho các tác nhân khác nhau, mỗi tác nhân chuyên về một khía cạnh cụ thể của nhiệm vụ. Một ví dụ điển hình là xe tự hành, trong đó các tác nhân khác nhau đảm nhiệm việc điều hướng, phát hiện chướng ngại vật và giao tiếp với các phương tiện khác.
- **Chuyên môn đa dạng**: Các tác nhân khác nhau có thể có chuyên môn đa dạng, cho phép chúng xử lý những khía cạnh khác nhau của một nhiệm vụ hiệu quả hơn một tác nhân duy nhất. Một ví dụ điển hình là lĩnh vực chăm sóc sức khỏe, nơi các tác nhân có thể đảm nhiệm việc chẩn đoán, lập kế hoạch điều trị và theo dõi bệnh nhân.

## Lợi ích của việc sử dụng nhiều tác nhân so với một tác nhân duy nhất

Một hệ thống chỉ có một tác nhân có thể hoạt động tốt với các nhiệm vụ đơn giản, nhưng với những nhiệm vụ phức tạp hơn, việc sử dụng nhiều tác nhân có thể mang lại một số lợi ích:

- **Chuyên môn hóa**: Mỗi tác nhân có thể được chuyên môn hóa cho một nhiệm vụ cụ thể. Khi một tác nhân duy nhất không được chuyên môn hóa, nó có thể làm được mọi việc nhưng lại bối rối không biết phải làm gì khi gặp một nhiệm vụ phức tạp. Chẳng hạn, nó có thể nhận làm một nhiệm vụ không phù hợp nhất với mình.
- **Khả năng mở rộng**: Việc mở rộng hệ thống bằng cách bổ sung thêm tác nhân sẽ dễ dàng hơn là khiến một tác nhân duy nhất phải xử lý quá tải.
- **Khả năng chịu lỗi**: Nếu một tác nhân gặp sự cố, các tác nhân khác vẫn có thể tiếp tục hoạt động, đảm bảo độ tin cậy của hệ thống.

Hãy lấy ví dụ về việc đặt một chuyến đi cho người dùng. Một hệ thống chỉ có một tác nhân sẽ phải xử lý mọi khía cạnh của quy trình đặt chuyến đi, từ tìm chuyến bay đến đặt khách sạn và xe cho thuê. Để thực hiện việc này, tác nhân đó cần có các công cụ xử lý tất cả những nhiệm vụ này. Điều đó có thể dẫn đến một hệ thống phức tạp, nguyên khối, khó bảo trì và mở rộng. Ngược lại, hệ thống đa tác nhân có thể có các tác nhân khác nhau chuyên tìm chuyến bay, đặt khách sạn và xe cho thuê. Nhờ vậy, hệ thống sẽ có tính mô-đun cao hơn, dễ bảo trì và dễ mở rộng hơn.

Hãy so sánh với một công ty du lịch do gia đình điều hành và một công ty du lịch hoạt động theo mô hình nhượng quyền. Công ty gia đình sẽ có một tác nhân xử lý mọi khía cạnh của quy trình đặt chuyến đi, trong khi công ty nhượng quyền sẽ có các tác nhân khác nhau xử lý từng khía cạnh của quy trình này.

## Các khối cấu thành để triển khai mẫu thiết kế đa tác nhân

Trước khi có thể triển khai mẫu thiết kế đa tác nhân, bạn cần hiểu những khối cấu thành nên mẫu này.

Hãy làm rõ hơn bằng cách xem lại ví dụ đặt chuyến đi cho người dùng. Trong trường hợp này, các khối cấu thành sẽ bao gồm:

- **Giao tiếp giữa các tác nhân**: Các tác nhân tìm chuyến bay, đặt khách sạn và xe cho thuê cần giao tiếp, chia sẻ thông tin về sở thích và các ràng buộc của người dùng. Bạn cần quyết định các giao thức và phương thức giao tiếp. Cụ thể, tác nhân tìm chuyến bay cần giao tiếp với tác nhân đặt khách sạn để đảm bảo khách sạn được đặt cho cùng ngày với chuyến bay. Điều đó có nghĩa là các tác nhân cần chia sẻ thông tin về ngày đi của người dùng, tức là bạn cần quyết định *những tác nhân nào chia sẻ thông tin và cách chúng chia sẻ thông tin*.
- **Cơ chế phối hợp**: Các tác nhân cần phối hợp hành động để đảm bảo đáp ứng sở thích và các ràng buộc của người dùng. Người dùng có thể muốn khách sạn gần sân bay, còn một ràng buộc có thể là xe cho thuê chỉ có tại sân bay. Điều này có nghĩa là tác nhân đặt khách sạn cần phối hợp với tác nhân đặt xe cho thuê để đảm bảo đáp ứng sở thích và các ràng buộc của người dùng. Điều đó có nghĩa là bạn cần quyết định *cách các tác nhân phối hợp hành động*.
- **Kiến trúc tác nhân**: Các tác nhân cần có cấu trúc nội tại để đưa ra quyết định và học hỏi từ những tương tác với người dùng. Điều này có nghĩa là tác nhân tìm chuyến bay cần có cấu trúc nội tại để quyết định nên đề xuất chuyến bay nào cho người dùng. Điều đó có nghĩa là bạn cần quyết định *cách các tác nhân đưa ra quyết định và học hỏi từ những tương tác với người dùng*. Một ví dụ về cách tác nhân học hỏi và cải thiện là tác nhân tìm chuyến bay có thể sử dụng mô hình học máy để đề xuất chuyến bay cho người dùng dựa trên sở thích trước đây của họ.
- **Khả năng theo dõi tương tác giữa các tác nhân**: Bạn cần theo dõi cách các tác nhân tương tác với nhau. Điều này có nghĩa là bạn cần có công cụ và kỹ thuật để theo dõi hoạt động và tương tác của các tác nhân. Có thể sử dụng công cụ ghi nhật ký và giám sát, công cụ trực quan hóa và các chỉ số hiệu suất.
- **Các mẫu đa tác nhân**: Có nhiều mẫu triển khai hệ thống đa tác nhân, chẳng hạn như kiến trúc tập trung, phi tập trung và kết hợp. Bạn cần quyết định mẫu nào phù hợp nhất với trường hợp sử dụng của mình.
- **Con người tham gia vào quy trình**: Trong hầu hết trường hợp, sẽ có con người tham gia vào quy trình và bạn cần hướng dẫn các tác nhân khi nào cần yêu cầu con người can thiệp. Chẳng hạn, người dùng có thể yêu cầu một khách sạn hoặc chuyến bay cụ thể mà các tác nhân chưa đề xuất, hoặc yêu cầu xác nhận trước khi đặt chuyến bay hay khách sạn.

## Khả năng theo dõi tương tác giữa các tác nhân

Điều quan trọng là bạn có thể theo dõi cách các tác nhân tương tác với nhau. Khả năng theo dõi này rất cần thiết để gỡ lỗi, tối ưu hóa và đảm bảo hiệu quả tổng thể của hệ thống. Để thực hiện việc này, bạn cần có công cụ và kỹ thuật theo dõi hoạt động cũng như tương tác của các tác nhân. Có thể sử dụng công cụ ghi nhật ký và giám sát, công cụ trực quan hóa và các chỉ số hiệu suất.

Ví dụ, khi đặt chuyến đi cho người dùng, bạn có thể có một bảng điều khiển hiển thị trạng thái của từng tác nhân, sở thích và các ràng buộc của người dùng, cũng như các tương tác giữa những tác nhân. Bảng điều khiển này có thể hiển thị ngày đi của người dùng, các chuyến bay do tác nhân phụ trách chuyến bay đề xuất, khách sạn do tác nhân phụ trách khách sạn đề xuất và xe cho thuê do tác nhân phụ trách xe cho thuê đề xuất. Nhờ đó, bạn sẽ thấy rõ cách các tác nhân tương tác với nhau và liệu sở thích cũng như các ràng buộc của người dùng có được đáp ứng hay không.

Hãy cùng tìm hiểu chi tiết hơn từng khía cạnh này.

- **Công cụ ghi nhật ký và giám sát**: Bạn nên ghi nhật ký cho từng hành động mà một tác nhân thực hiện. Một mục nhật ký có thể lưu thông tin về tác nhân thực hiện hành động, hành động đã thực hiện, thời điểm thực hiện và kết quả của hành động đó. Thông tin này có thể được dùng để gỡ lỗi, tối ưu hóa và nhiều mục đích khác.

- **Công cụ trực quan hóa**: Công cụ trực quan hóa có thể giúp bạn xem các tương tác giữa các tác nhân theo cách trực quan hơn. Ví dụ, bạn có thể dùng biểu đồ thể hiện luồng thông tin giữa các tác nhân. Điều này có thể giúp bạn xác định các nút thắt, điểm kém hiệu quả và những vấn đề khác trong hệ thống.

- **Chỉ số hiệu suất**: Các chỉ số hiệu suất có thể giúp bạn theo dõi hiệu quả của hệ thống đa tác nhân. Ví dụ, bạn có thể theo dõi thời gian hoàn thành một nhiệm vụ, số nhiệm vụ hoàn thành trong một đơn vị thời gian và độ chính xác của các đề xuất do tác nhân đưa ra. Thông tin này có thể giúp bạn xác định những lĩnh vực cần cải thiện và tối ưu hóa hệ thống.

## Các mẫu đa tác nhân

Hãy cùng tìm hiểu một số mẫu cụ thể có thể dùng để tạo ứng dụng đa tác nhân. Sau đây là một vài mẫu đáng cân nhắc:

### Trò chuyện nhóm

Mẫu này hữu ích khi bạn muốn tạo một ứng dụng trò chuyện nhóm, nơi nhiều tác nhân có thể giao tiếp với nhau. Các trường hợp sử dụng điển hình của mẫu này bao gồm cộng tác nhóm, hỗ trợ khách hàng và mạng xã hội.

Trong mẫu này, mỗi tác nhân đại diện cho một người dùng trong nhóm trò chuyện và các thông điệp được trao đổi giữa các tác nhân bằng giao thức nhắn tin. Các tác nhân có thể gửi thông điệp đến nhóm trò chuyện, nhận thông điệp từ nhóm và trả lời thông điệp từ các tác nhân khác.

Có thể triển khai mẫu này bằng kiến trúc tập trung, trong đó mọi thông điệp đều được định tuyến qua một máy chủ trung tâm, hoặc bằng kiến trúc phi tập trung, trong đó các thông điệp được trao đổi trực tiếp.

![Trò chuyện nhóm](../../../translated_images/vi/multi-agent-group-chat.ec10f4cde556babd.webp)

### Chuyển giao

Mẫu này hữu ích khi bạn muốn tạo một ứng dụng cho phép nhiều tác nhân chuyển giao nhiệm vụ cho nhau.

Các trường hợp sử dụng điển hình của mẫu này bao gồm hỗ trợ khách hàng, quản lý nhiệm vụ và tự động hóa quy trình làm việc.

Trong mẫu này, mỗi tác nhân đại diện cho một nhiệm vụ hoặc một bước trong quy trình làm việc, và các tác nhân có thể chuyển giao nhiệm vụ cho những tác nhân khác dựa trên các quy tắc được xác định trước.

![Chuyển giao](../../../translated_images/vi/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Lọc cộng tác

Mẫu này hữu ích khi bạn muốn tạo một ứng dụng trong đó nhiều tác nhân có thể cộng tác để đưa ra đề xuất cho người dùng.

Lý do bạn nên để nhiều tác nhân cộng tác là vì mỗi tác nhân có thể có chuyên môn khác nhau và đóng góp vào quá trình đề xuất theo những cách khác nhau.

Hãy lấy ví dụ về một người dùng muốn được đề xuất cổ phiếu tốt nhất để mua trên thị trường chứng khoán.

- **Chuyên gia ngành**:. Một tác nhân có thể là chuyên gia trong một ngành cụ thể.
- **Phân tích kỹ thuật**: Một tác nhân khác có thể là chuyên gia về phân tích kỹ thuật.
- **Phân tích cơ bản**: và một tác nhân khác có thể là chuyên gia về phân tích cơ bản. Bằng cách cộng tác, các tác nhân này có thể đưa ra đề xuất toàn diện hơn cho người dùng.

![Đề xuất](../../../translated_images/vi/multi-agent-filtering.d959cb129dc9f608.webp)

## Tình huống: Quy trình hoàn tiền

Hãy xem xét tình huống khách hàng muốn được hoàn tiền cho một sản phẩm. Có thể có khá nhiều tác nhân tham gia vào quy trình này, nhưng hãy chia thành các tác nhân chuyên biệt cho quy trình và các tác nhân tổng quát có thể dùng trong những quy trình khác.

**Các tác nhân chuyên biệt cho quy trình hoàn tiền**:

Sau đây là một số tác nhân có thể tham gia vào quy trình hoàn tiền:

- **Tác nhân khách hàng**: Tác nhân này đại diện cho khách hàng và chịu trách nhiệm bắt đầu quy trình hoàn tiền.
- **Tác nhân người bán**: Tác nhân này đại diện cho người bán và chịu trách nhiệm xử lý việc hoàn tiền.
- **Tác nhân thanh toán**: Tác nhân này đại diện cho quy trình thanh toán và chịu trách nhiệm hoàn lại khoản thanh toán của khách hàng.
- **Tác nhân giải quyết**: Tác nhân này đại diện cho quy trình giải quyết và chịu trách nhiệm xử lý mọi vấn đề phát sinh trong quá trình hoàn tiền.
- **Tác nhân tuân thủ**: Tác nhân này đại diện cho quy trình tuân thủ và chịu trách nhiệm đảm bảo quy trình hoàn tiền tuân thủ các quy định và chính sách.

**Các tác nhân tổng quát**:

Các tác nhân này có thể được những bộ phận khác trong doanh nghiệp của bạn sử dụng.

- **Tác nhân vận chuyển**: Tác nhân này đại diện cho quy trình vận chuyển và chịu trách nhiệm gửi sản phẩm trả lại cho người bán. Tác nhân này có thể được sử dụng cho cả quy trình hoàn tiền lẫn hoạt động vận chuyển sản phẩm nói chung, chẳng hạn như khi mua hàng.
- **Tác nhân phản hồi**: Tác nhân này đại diện cho quy trình thu thập phản hồi và chịu trách nhiệm thu thập phản hồi từ khách hàng. Có thể thu thập phản hồi vào bất kỳ lúc nào, không chỉ trong quy trình hoàn tiền.
- **Tác nhân chuyển cấp**: Tác nhân này đại diện cho quy trình chuyển cấp và chịu trách nhiệm chuyển các vấn đề lên cấp hỗ trợ cao hơn. Bạn có thể sử dụng loại tác nhân này cho bất kỳ quy trình nào cần chuyển cấp vấn đề.
- **Tác nhân thông báo**: Tác nhân này đại diện cho quy trình thông báo và chịu trách nhiệm gửi thông báo cho khách hàng ở nhiều giai đoạn khác nhau của quy trình hoàn tiền.
- **Tác nhân phân tích**: Tác nhân này đại diện cho quy trình phân tích và chịu trách nhiệm phân tích dữ liệu liên quan đến quy trình hoàn tiền.
- **Tác nhân kiểm toán**: Tác nhân này đại diện cho quy trình kiểm toán và chịu trách nhiệm kiểm toán quy trình hoàn tiền để đảm bảo quy trình được thực hiện đúng cách.
- **Tác nhân báo cáo**: Tác nhân này đại diện cho quy trình báo cáo và chịu trách nhiệm tạo báo cáo về quy trình hoàn tiền.
- **Tác nhân tri thức**: Tác nhân này đại diện cho quy trình quản lý tri thức và chịu trách nhiệm duy trì cơ sở tri thức chứa thông tin liên quan đến quy trình hoàn tiền. Tác nhân này có thể có kiến thức về cả việc hoàn tiền lẫn các bộ phận khác trong doanh nghiệp của bạn.
- **Tác nhân bảo mật**: Tác nhân này đại diện cho quy trình bảo mật và chịu trách nhiệm đảm bảo an toàn cho quy trình hoàn tiền.
- **Tác nhân chất lượng**: Tác nhân này đại diện cho quy trình chất lượng và chịu trách nhiệm đảm bảo chất lượng của quy trình hoàn tiền.

Ở trên có khá nhiều tác nhân được liệt kê, gồm cả những tác nhân chuyên biệt cho quy trình hoàn tiền và các tác nhân tổng quát có thể dùng ở những bộ phận khác trong doanh nghiệp. Hy vọng điều này giúp bạn hình dung cách quyết định nên sử dụng những tác nhân nào trong hệ thống đa tác nhân của mình.

## Bài tập

Thiết kế một hệ thống đa tác tử cho quy trình hỗ trợ khách hàng. Xác định các tác tử tham gia quy trình, vai trò và trách nhiệm của họ, cũng như cách họ tương tác với nhau. Hãy cân nhắc cả những tác tử dành riêng cho quy trình hỗ trợ khách hàng lẫn những tác tử tổng quát có thể được sử dụng ở các bộ phận khác trong doanh nghiệp của bạn.

> Hãy suy nghĩ trước khi đọc lời giải sau đây; có thể bạn sẽ cần nhiều tác tử hơn bạn nghĩ.

> MẸO: Hãy nghĩ về các giai đoạn khác nhau trong quy trình hỗ trợ khách hàng, đồng thời cân nhắc những tác tử cần thiết cho bất kỳ hệ thống nào.

## Lời giải

[Lời giải](./solution/solution.md)

## Kiểm tra kiến thức

### Câu hỏi 1

Kịch bản nào phù hợp nhất với hệ thống đa tác tử?

- [ ] A1: Một bot hỗ trợ trả lời các câu hỏi thường gặp bằng cách sử dụng một cơ sở tri thức và một nhóm nhỏ công cụ.
- [ ] A2: Quy trình hoàn tiền cần các vai trò riêng biệt về gian lận, thanh toán và tuân thủ, mỗi vai trò có công cụ riêng, đồng thời kết quả của họ cần được điều phối.
- [ ] A3: Cùng một yêu cầu phân loại đơn giản được gửi đến hàng nghìn lần mỗi giờ.

### Câu hỏi 2

Khi nào thường nên chọn một tác tử duy nhất?

- [ ] A1: Có thể xử lý tác vụ bằng một bộ hướng dẫn và công cụ, không cần bàn giao cho chuyên gia.
- [ ] A2: Tác tử có quyền truy cập vào nhiều hơn một công cụ.
- [ ] A3: Quy trình cần các vai trò riêng biệt với quyền hạn khác nhau và nhật ký kiểm tra độc lập.

[Lời giải câu đố](./solution/solution-quiz.md)

## Tóm tắt

Trong bài học này, chúng ta đã tìm hiểu mẫu thiết kế đa tác tử, bao gồm các tình huống phù hợp để áp dụng đa tác tử, những ưu điểm của việc sử dụng đa tác tử so với một tác tử đơn lẻ, các khối cấu thành để triển khai mẫu thiết kế đa tác tử và cách theo dõi tương tác giữa nhiều tác tử.

### Bạn còn câu hỏi nào về mẫu thiết kế đa tác tử không?

Tham gia [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và nhận câu trả lời cho các câu hỏi về Tác tử AI.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Tài liệu về Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Các mẫu thiết kế tác tử</a>


## Bài học trước

[Thiết kế lập kế hoạch](../07-planning-design/README.md)

## Bài học tiếp theo

[Siêu nhận thức trong Tác tử AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->