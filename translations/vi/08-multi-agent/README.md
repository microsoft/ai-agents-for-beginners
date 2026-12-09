[![Thiết kế đa tác tử](../../../translated_images/vi/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

# Các mẫu thiết kế đa tác tử

Ngay khi bắt đầu làm việc trên một dự án có nhiều tác tử, bạn sẽ cần cân nhắc mẫu thiết kế đa tác tử. Tuy nhiên, có thể chưa rõ ngay khi nào nên chuyển sang dùng nhiều tác tử và ưu điểm của cách này là gì.

## Giới thiệu

[Sổ tay đa tác tử](./code_samples/08-python-agent-framework.ipynb) sử dụng một triển khai Foundry cho tất cả các tác tử. Hãy hoàn tất [thiết lập khóa học](../00-course-setup/README.md#verify-your-setup); không cần kết nối Bing cho sổ tay này.

Trong bài học này, chúng ta sẽ tìm câu trả lời cho các câu hỏi sau:

- Những tình huống nào phù hợp để áp dụng nhiều tác tử?
- Sử dụng nhiều tác tử có ưu điểm gì so với việc chỉ dùng một tác tử duy nhất để thực hiện nhiều tác vụ?
- Những khối cấu thành để triển khai mẫu thiết kế đa tác tử là gì?
- Làm thế nào để theo dõi cách các tác tử tương tác với nhau?

## Mục tiêu học tập

Sau bài học này, bạn sẽ có thể:

- Xác định các tình huống phù hợp để áp dụng nhiều tác tử
- Nhận biết ưu điểm của việc sử dụng nhiều tác tử so với một tác tử duy nhất.
- Hiểu các khối cấu thành để triển khai mẫu thiết kế đa tác tử.

Bức tranh toàn cảnh là gì?

*Đa tác tử là một mẫu thiết kế cho phép nhiều tác tử cùng làm việc để đạt được một mục tiêu chung*.

Mẫu này được sử dụng rộng rãi trong nhiều lĩnh vực, bao gồm robot học, hệ thống tự hành và điện toán phân tán.

## Các tình huống phù hợp để áp dụng nhiều tác tử

Vậy những tình huống nào phù hợp để sử dụng nhiều tác tử? Có rất nhiều tình huống mà việc triển khai nhiều tác tử mang lại lợi ích, đặc biệt là trong các trường hợp sau:

- **Khối lượng công việc lớn**: Khối lượng công việc lớn có thể được chia thành các tác vụ nhỏ hơn và giao cho những tác tử khác nhau, cho phép xử lý song song và hoàn thành nhanh hơn. Một ví dụ là khi xử lý một lượng dữ liệu lớn.
- **Tác vụ phức tạp**: Tương tự như khối lượng công việc lớn, các tác vụ phức tạp có thể được chia thành những tác vụ con nhỏ hơn và giao cho các tác tử khác nhau, mỗi tác tử chuyên về một khía cạnh cụ thể của tác vụ. Một ví dụ điển hình là xe tự hành, trong đó các tác tử khác nhau quản lý việc điều hướng, phát hiện chướng ngại vật và giao tiếp với các phương tiện khác.
- **Chuyên môn đa dạng**: Các tác tử khác nhau có thể có chuyên môn đa dạng, giúp họ xử lý các khía cạnh khác nhau của một tác vụ hiệu quả hơn một tác tử duy nhất. Một ví dụ điển hình là lĩnh vực chăm sóc sức khỏe, nơi các tác tử có thể quản lý việc chẩn đoán, kế hoạch điều trị và theo dõi bệnh nhân.

## Ưu điểm của việc sử dụng nhiều tác tử thay vì một tác tử duy nhất

Một hệ thống chỉ có một tác tử có thể hoạt động tốt với các tác vụ đơn giản, nhưng với những tác vụ phức tạp hơn, việc sử dụng nhiều tác tử có thể mang lại một số ưu điểm:

- **Chuyên môn hóa**: Mỗi tác tử có thể được chuyên môn hóa cho một tác vụ cụ thể. Khi một tác tử duy nhất không được chuyên môn hóa, bạn sẽ có một tác tử có thể làm mọi việc nhưng có thể bối rối không biết nên làm gì khi gặp một tác vụ phức tạp. Ví dụ, tác tử có thể kết thúc bằng việc thực hiện một tác vụ mà nó không phù hợp nhất để đảm nhiệm.
- **Khả năng mở rộng**: Mở rộng hệ thống bằng cách bổ sung thêm tác tử dễ dàng hơn là khiến một tác tử duy nhất phải quá tải.
- **Khả năng chịu lỗi**: Nếu một tác tử gặp lỗi, các tác tử khác vẫn có thể tiếp tục hoạt động, đảm bảo độ tin cậy của hệ thống.

Hãy lấy ví dụ về việc đặt chuyến đi cho người dùng. Một hệ thống chỉ có một tác tử sẽ phải xử lý mọi khía cạnh của quá trình đặt chuyến đi, từ tìm chuyến bay đến đặt khách sạn và xe thuê. Để thực hiện việc này, tác tử duy nhất đó cần có các công cụ xử lý tất cả những tác vụ này. Điều này có thể dẫn đến một hệ thống phức tạp và nguyên khối, khó bảo trì và mở rộng. Ngược lại, một hệ thống đa tác tử có thể có các tác tử khác nhau chuyên về tìm chuyến bay, đặt khách sạn và xe thuê. Nhờ đó, hệ thống sẽ có cấu trúc mô-đun hơn, dễ bảo trì và dễ mở rộng hơn.

Hãy so sánh điều này với một công ty du lịch do gia đình điều hành so với một công ty du lịch hoạt động theo mô hình nhượng quyền. Cửa hàng gia đình sẽ có một tác tử duy nhất xử lý mọi khía cạnh của quá trình đặt chuyến đi, trong khi công ty nhượng quyền sẽ có các tác tử khác nhau xử lý những khía cạnh khác nhau của quá trình này.

## Các khối cấu thành để triển khai mẫu thiết kế đa tác tử

Trước khi triển khai mẫu thiết kế đa tác tử, bạn cần hiểu các khối cấu thành nên mẫu này.

Hãy làm rõ hơn bằng cách xem lại ví dụ đặt chuyến đi cho người dùng. Trong trường hợp này, các khối cấu thành sẽ bao gồm:

- **Giao tiếp giữa các tác tử**: Các tác tử tìm chuyến bay, đặt khách sạn và xe thuê cần giao tiếp, chia sẻ thông tin về sở thích và các ràng buộc của người dùng. Bạn cần quyết định các giao thức và phương thức giao tiếp này. Cụ thể, tác tử tìm chuyến bay cần giao tiếp với tác tử đặt khách sạn để đảm bảo khách sạn được đặt cho đúng ngày bay. Điều đó có nghĩa là các tác tử cần chia sẻ thông tin về ngày đi của người dùng; tức là bạn cần quyết định *những tác tử nào chia sẻ thông tin và họ chia sẻ thông tin như thế nào*.
- **Cơ chế phối hợp**: Các tác tử cần phối hợp hành động để đảm bảo đáp ứng sở thích và các ràng buộc của người dùng. Sở thích của người dùng có thể là muốn khách sạn gần sân bay, trong khi một ràng buộc có thể là xe thuê chỉ có ở sân bay. Điều này có nghĩa là tác tử đặt khách sạn cần phối hợp với tác tử đặt xe thuê để đảm bảo đáp ứng sở thích và các ràng buộc của người dùng. Vì vậy, bạn cần quyết định *các tác tử phối hợp hành động như thế nào*.
- **Kiến trúc tác tử**: Các tác tử cần có cấu trúc bên trong để đưa ra quyết định và học hỏi từ những tương tác với người dùng. Điều này có nghĩa là tác tử tìm chuyến bay cần có cấu trúc bên trong để quyết định nên đề xuất chuyến bay nào cho người dùng. Vì vậy, bạn cần quyết định *các tác tử đưa ra quyết định và học hỏi từ những tương tác với người dùng như thế nào*. Ví dụ về cách một tác tử học hỏi và cải thiện là tác tử tìm chuyến bay có thể sử dụng mô hình học máy để đề xuất chuyến bay cho người dùng dựa trên sở thích trước đây của họ.
- **Khả năng theo dõi các tương tác đa tác tử**: Bạn cần theo dõi cách các tác tử tương tác với nhau. Điều này có nghĩa là bạn cần có các công cụ và kỹ thuật để theo dõi hoạt động và tương tác của tác tử. Việc này có thể được thực hiện bằng các công cụ ghi nhật ký và giám sát, công cụ trực quan hóa và các chỉ số hiệu suất.
- **Các mẫu đa tác tử**: Có nhiều mẫu khác nhau để triển khai hệ thống đa tác tử, chẳng hạn như kiến trúc tập trung, phi tập trung và lai. Bạn cần chọn mẫu phù hợp nhất với trường hợp sử dụng của mình.
- **Con người tham gia vào quy trình**: Trong hầu hết các trường hợp, con người sẽ tham gia vào quy trình và bạn cần hướng dẫn các tác tử khi nào nên yêu cầu sự can thiệp của con người. Ví dụ, người dùng có thể yêu cầu một khách sạn hoặc chuyến bay cụ thể mà các tác tử chưa đề xuất, hoặc yêu cầu xác nhận trước khi đặt chuyến bay hay khách sạn.

## Khả năng theo dõi các tương tác đa tác tử

Điều quan trọng là bạn có thể theo dõi cách các tác tử tương tác với nhau. Khả năng theo dõi này rất cần thiết để gỡ lỗi, tối ưu hóa và đảm bảo hiệu quả tổng thể của hệ thống. Để làm được điều đó, bạn cần có các công cụ và kỹ thuật theo dõi hoạt động và tương tác của tác tử. Việc này có thể được thực hiện bằng các công cụ ghi nhật ký và giám sát, công cụ trực quan hóa và các chỉ số hiệu suất.

Ví dụ, khi đặt chuyến đi cho người dùng, bạn có thể tạo một bảng điều khiển hiển thị trạng thái của từng tác tử, sở thích và các ràng buộc của người dùng, cũng như những tương tác giữa các tác tử. Bảng điều khiển này có thể hiển thị ngày đi của người dùng, các chuyến bay do tác tử chuyến bay đề xuất, các khách sạn do tác tử khách sạn đề xuất và các xe thuê do tác tử xe thuê đề xuất. Nhờ đó, bạn có thể thấy rõ cách các tác tử tương tác với nhau và liệu sở thích cũng như các ràng buộc của người dùng có được đáp ứng hay không.

Hãy cùng xem xét chi tiết hơn từng khía cạnh sau.

- **Công cụ ghi nhật ký và giám sát**: Bạn nên ghi nhật ký cho từng hành động mà một tác tử thực hiện. Một mục nhật ký có thể lưu thông tin về tác tử đã thực hiện hành động, hành động đó là gì, thời điểm hành động được thực hiện và kết quả của hành động. Sau đó, thông tin này có thể được dùng để gỡ lỗi, tối ưu hóa và nhiều việc khác.

- **Công cụ trực quan hóa**: Công cụ trực quan hóa có thể giúp bạn xem tương tác giữa các tác tử theo cách trực quan hơn. Ví dụ, bạn có thể có một biểu đồ thể hiện luồng thông tin giữa các tác tử. Điều này có thể giúp bạn xác định các nút thắt cổ chai, sự kém hiệu quả và những vấn đề khác trong hệ thống.

- **Chỉ số hiệu suất**: Các chỉ số hiệu suất có thể giúp bạn theo dõi hiệu quả của hệ thống đa tác tử. Ví dụ, bạn có thể theo dõi thời gian hoàn thành một tác vụ, số lượng tác vụ hoàn thành trong một đơn vị thời gian và độ chính xác của các đề xuất do tác tử đưa ra. Thông tin này có thể giúp bạn xác định những điểm cần cải thiện và tối ưu hóa hệ thống.

## Các mẫu đa tác tử

Hãy cùng tìm hiểu một số mẫu cụ thể có thể dùng để tạo ứng dụng đa tác tử. Sau đây là một số mẫu thú vị đáng cân nhắc:

### Trò chuyện nhóm

Mẫu này hữu ích khi bạn muốn tạo một ứng dụng trò chuyện nhóm, nơi nhiều tác tử có thể giao tiếp với nhau. Các trường hợp sử dụng điển hình của mẫu này bao gồm cộng tác nhóm, hỗ trợ khách hàng và mạng xã hội.

Trong mẫu này, mỗi tác tử đại diện cho một người dùng trong cuộc trò chuyện nhóm và các tác tử trao đổi tin nhắn bằng giao thức nhắn tin. Các tác tử có thể gửi tin nhắn đến cuộc trò chuyện nhóm, nhận tin nhắn từ cuộc trò chuyện nhóm và trả lời tin nhắn từ các tác tử khác.

Có thể triển khai mẫu này bằng kiến trúc tập trung, trong đó mọi tin nhắn đều được định tuyến qua máy chủ trung tâm, hoặc kiến trúc phi tập trung, trong đó các tin nhắn được trao đổi trực tiếp.

![Trò chuyện nhóm](../../../translated_images/vi/multi-agent-group-chat.ec10f4cde556babd.webp)

### Bàn giao

Mẫu này hữu ích khi bạn muốn tạo một ứng dụng cho phép nhiều tác tử bàn giao tác vụ cho nhau.

Các trường hợp sử dụng điển hình của mẫu này bao gồm hỗ trợ khách hàng, quản lý tác vụ và tự động hóa quy trình làm việc.

Trong mẫu này, mỗi tác tử đại diện cho một tác vụ hoặc một bước trong quy trình làm việc, và các tác tử có thể bàn giao tác vụ cho những tác tử khác dựa trên các quy tắc được xác định trước.

![Bàn giao](../../../translated_images/vi/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Lọc cộng tác

Mẫu này hữu ích khi bạn muốn tạo một ứng dụng cho phép nhiều tác tử cộng tác để đưa ra đề xuất cho người dùng.

Lý do bạn muốn nhiều tác tử cộng tác là vì mỗi tác tử có thể có chuyên môn khác nhau và đóng góp theo những cách khác nhau vào quá trình đưa ra đề xuất.

Hãy lấy ví dụ về một người dùng muốn được đề xuất cổ phiếu tốt nhất để mua trên thị trường chứng khoán.

- **Chuyên gia ngành**:. Một tác tử có thể là chuyên gia trong một ngành cụ thể.
- **Phân tích kỹ thuật**: Một tác tử khác có thể là chuyên gia về phân tích kỹ thuật.
- **Phân tích cơ bản**: và một tác tử khác có thể là chuyên gia về phân tích cơ bản. Bằng cách cộng tác, các tác tử này có thể đưa ra đề xuất toàn diện hơn cho người dùng.

![Đề xuất](../../../translated_images/vi/multi-agent-filtering.d959cb129dc9f608.webp)

## Tình huống: Quy trình hoàn tiền

Hãy xem xét tình huống khách hàng muốn được hoàn tiền cho một sản phẩm. Quy trình này có thể liên quan đến khá nhiều tác tử, nhưng hãy chia thành các tác tử dành riêng cho quy trình này và các tác tử tổng quát có thể được sử dụng trong những quy trình khác.

**Các tác tử dành riêng cho quy trình hoàn tiền**:

Sau đây là một số tác tử có thể tham gia vào quy trình hoàn tiền:

- **Tác tử khách hàng**: Tác tử này đại diện cho khách hàng và chịu trách nhiệm khởi tạo quy trình hoàn tiền.
- **Tác tử người bán**: Tác tử này đại diện cho người bán và chịu trách nhiệm xử lý việc hoàn tiền.
- **Tác tử thanh toán**: Tác tử này đại diện cho quy trình thanh toán và chịu trách nhiệm hoàn lại khoản thanh toán của khách hàng.
- **Tác tử giải quyết vấn đề**: Tác tử này đại diện cho quy trình giải quyết vấn đề và chịu trách nhiệm xử lý mọi vấn đề phát sinh trong quá trình hoàn tiền.
- **Tác tử tuân thủ**: Tác tử này đại diện cho quy trình tuân thủ và chịu trách nhiệm đảm bảo quy trình hoàn tiền tuân thủ các quy định và chính sách.

**Các tác tử tổng quát**:

Các tác tử này có thể được những bộ phận khác trong doanh nghiệp của bạn sử dụng.

- **Tác tử vận chuyển**: Tác tử này đại diện cho quy trình vận chuyển và chịu trách nhiệm vận chuyển sản phẩm trả lại cho người bán. Tác tử này có thể được sử dụng cho cả quy trình hoàn tiền lẫn việc vận chuyển sản phẩm nói chung, chẳng hạn như khi mua hàng.
- **Tác tử phản hồi**: Tác tử này đại diện cho quy trình thu thập phản hồi và chịu trách nhiệm thu thập phản hồi từ khách hàng. Có thể thu thập phản hồi bất cứ lúc nào, không chỉ trong quá trình hoàn tiền.
- **Tác tử chuyển cấp**: Tác tử này đại diện cho quy trình chuyển cấp và chịu trách nhiệm chuyển các vấn đề lên cấp hỗ trợ cao hơn. Bạn có thể sử dụng loại tác tử này cho bất kỳ quy trình nào cần chuyển cấp một vấn đề.
- **Tác tử thông báo**: Tác tử này đại diện cho quy trình thông báo và chịu trách nhiệm gửi thông báo cho khách hàng ở các giai đoạn khác nhau của quy trình hoàn tiền.
- **Tác tử phân tích**: Tác tử này đại diện cho quy trình phân tích và chịu trách nhiệm phân tích dữ liệu liên quan đến quy trình hoàn tiền.
- **Tác tử kiểm toán**: Tác tử này đại diện cho quy trình kiểm toán và chịu trách nhiệm kiểm toán quy trình hoàn tiền để đảm bảo quy trình được thực hiện chính xác.
- **Tác tử báo cáo**: Tác tử này đại diện cho quy trình báo cáo và chịu trách nhiệm tạo báo cáo về quy trình hoàn tiền.
- **Tác tử tri thức**: Tác tử này đại diện cho quy trình quản lý tri thức và chịu trách nhiệm duy trì cơ sở tri thức chứa thông tin liên quan đến quy trình hoàn tiền. Tác tử này có thể am hiểu cả về hoàn tiền lẫn các bộ phận khác trong doanh nghiệp của bạn.
- **Tác tử bảo mật**: Tác tử này đại diện cho quy trình bảo mật và chịu trách nhiệm đảm bảo tính bảo mật của quy trình hoàn tiền.
- **Tác tử chất lượng**: Tác tử này đại diện cho quy trình chất lượng và chịu trách nhiệm đảm bảo chất lượng của quy trình hoàn tiền.

Danh sách trên có khá nhiều tác tử, bao gồm cả những tác tử dành riêng cho quy trình hoàn tiền lẫn các tác tử tổng quát có thể được sử dụng trong những bộ phận khác của doanh nghiệp. Hy vọng điều này giúp bạn hình dung cách quyết định nên sử dụng những tác tử nào trong hệ thống đa tác tử của mình.

## Bài tập

Thiết kế một hệ thống đa tác tử cho quy trình hỗ trợ khách hàng. Xác định các tác tử tham gia vào quy trình, vai trò và trách nhiệm của chúng, cũng như cách chúng tương tác với nhau. Hãy cân nhắc cả các tác tử dành riêng cho quy trình hỗ trợ khách hàng và các tác tử tổng quát có thể được sử dụng ở những bộ phận khác trong doanh nghiệp của bạn.

> Hãy suy nghĩ trước khi đọc lời giải sau đây, có thể bạn sẽ cần nhiều tác tử hơn bạn nghĩ.

> MẸO: Hãy nghĩ về các giai đoạn khác nhau của quy trình hỗ trợ khách hàng, đồng thời cân nhắc cả những tác tử cần thiết cho bất kỳ hệ thống nào.

## Lời giải

[Lời giải](./solution/solution.md)

## Kiểm tra kiến thức

### Câu hỏi 1

Tình huống nào phù hợp nhất với hệ thống đa tác tử?

- [ ] A1: Một bot hỗ trợ trả lời các câu hỏi thường gặp bằng cách sử dụng một cơ sở kiến thức và một bộ công cụ nhỏ.
- [ ] A2: Một quy trình hoàn tiền cần các vai trò riêng biệt về gian lận, thanh toán và tuân thủ, mỗi vai trò có bộ công cụ riêng, và kết quả của họ cần được điều phối.
- [ ] A3: Cùng một yêu cầu phân loại đơn giản xuất hiện hàng nghìn lần mỗi giờ.

### Câu hỏi 2

Khi nào một tác tử đơn lẻ thường là lựa chọn tốt hơn?

- [ ] A1: Tác vụ có thể được xử lý bằng một bộ hướng dẫn và công cụ, mà không cần bàn giao cho chuyên gia.
- [ ] A2: Tác tử có quyền truy cập vào nhiều hơn một công cụ.
- [ ] A3: Quy trình làm việc yêu cầu các vai trò riêng biệt với quyền hạn khác nhau và nhật ký kiểm tra độc lập.

[Bài kiểm tra lời giải](./solution/solution-quiz.md)

## Tóm tắt

Trong bài học này, chúng ta đã tìm hiểu về mẫu thiết kế đa tác tử, bao gồm các tình huống phù hợp để áp dụng đa tác tử, những ưu điểm của việc sử dụng đa tác tử so với một tác tử đơn lẻ, các khối cấu thành để triển khai mẫu thiết kế đa tác tử và cách theo dõi tương tác giữa nhiều tác tử.

### Bạn còn câu hỏi nào về mẫu thiết kế đa tác tử?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và nhận câu trả lời cho các câu hỏi về tác tử AI.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Tài liệu về Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Các mẫu thiết kế tác tử</a>


## Bài học trước

[Thiết kế lập kế hoạch](../07-planning-design/README.md)

## Bài học tiếp theo

[Siêu nhận thức trong tác tử AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->