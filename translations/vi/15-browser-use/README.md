# Xây dựng tác nhân sử dụng máy tính (CUA)

Tác nhân sử dụng máy tính có thể tương tác với các trang web giống như con người: mở trình duyệt, kiểm tra trang và thực hiện hành động phù hợp tiếp theo dựa trên những gì chúng nhìn thấy. Trong bài học này, bạn sẽ xây dựng một tác nhân tự động hóa trình duyệt để tìm kiếm trên Airbnb, trích xuất dữ liệu chỗ nghỉ có cấu trúc và xác định chỗ nghỉ rẻ nhất ở Stockholm.

Bài học kết hợp Browser-Use để điều hướng bằng AI, Playwright và Chrome DevTools Protocol (CDP) để điều khiển trình duyệt, Azure OpenAI để suy luận có hỗ trợ thị giác và Pydantic để trích xuất dữ liệu có cấu trúc.

## Giới thiệu

Bài học này sẽ đề cập đến:

- Hiểu khi nào tác nhân sử dụng máy tính phù hợp hơn so với tự động hóa chỉ dùng API
- Kết hợp Browser-Use với Playwright và CDP để quản lý vòng đời trình duyệt một cách đáng tin cậy
- Sử dụng Azure OpenAI vision và đầu ra Pydantic có cấu trúc để trích xuất dữ liệu chỗ nghỉ từ các trang web động
- Quyết định khi nào nên dùng quy trình tự động hóa trình duyệt ưu tiên tác nhân, ưu tiên actor hoặc kết hợp

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Cấu hình Browser-Use với Azure OpenAI và Playwright
- Xây dựng quy trình tự động hóa trình duyệt để điều hướng một trang web thực và xử lý các thành phần giao diện người dùng động
- Trích xuất kết quả có kiểu từ nội dung trang hiển thị và chuyển chúng thành logic nghiệp vụ tiếp theo
- Chọn giữa mẫu tác nhân và actor dựa trên mức độ dự đoán được của tác vụ trên trình duyệt

## Mã mẫu

Bài học này có một hướng dẫn notebook:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Khởi chạy phiên Chrome qua CDP, tìm kiếm chỗ nghỉ ở Stockholm trên Airbnb, trích xuất giá bằng thị giác của Browser-Use và trả về lựa chọn rẻ nhất dưới dạng dữ liệu có cấu trúc.

## Điều kiện tiên quyết

- Python 3.12+
- Đã cấu hình deployment Azure OpenAI trong môi trường của bạn
- Đã cài đặt Chrome hoặc Chromium trên máy
- Đã cài đặt các phần phụ thuộc của Playwright
- Hiểu biết cơ bản về Python bất đồng bộ

## Thiết lập

Cài đặt các gói được sử dụng trong notebook:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Thiết lập các biến môi trường Azure OpenAI được notebook sử dụng:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Tổng quan kiến trúc

Notebook minh họa quy trình tự động hóa trình duyệt kết hợp:

1. Chrome khởi động với CDP được bật để cả Playwright và Browser-Use có thể dùng chung một phiên trình duyệt.
2. Tác nhân Browser-Use xử lý các tác vụ điều hướng mở như mở Airbnb, đóng cửa sổ bật lên và tìm kiếm Stockholm.
3. Trang hiện hoạt được kiểm tra bằng lược đồ Pydantic có cấu trúc để trích xuất tiêu đề chỗ nghỉ, giá mỗi đêm, điểm đánh giá và URL.
4. Logic Python so sánh các chỗ nghỉ đã trích xuất và làm nổi bật kết quả rẻ nhất.

Cách tiếp cận này giữ lại khả năng suy luận linh hoạt dựa trên thị giác mà Browser-Use làm tốt, đồng thời vẫn cung cấp khả năng điều khiển trình duyệt xác định khi bạn cần.

## Điểm chính và phương pháp hay nhất

### Khi nào nên dùng tác nhân so với actor

| Tình huống | Dùng tác nhân | Dùng actor |
|----------|-----------|-----------|
| Bố cục động | Có, AI có thể thích ứng với thay đổi của trang | Không, bộ chọn dễ hỏng có thể ngừng hoạt động |
| Cấu trúc đã biết | Không, tác nhân chậm hơn điều khiển trực tiếp | Có, nhanh và chính xác |
| Tìm phần tử | Có, ngôn ngữ tự nhiên hoạt động hiệu quả | Không, cần bộ chọn chính xác |
| Kiểm soát thời gian | Không, kém dự đoán hơn | Có, toàn quyền kiểm soát thời gian chờ và thử lại |
| Quy trình phức tạp | Có, xử lý được các trạng thái giao diện bất ngờ | Không, cần phân nhánh tường minh |

### Các phương pháp hay nhất khi dùng Browser-Use

1. Bắt đầu bằng tác nhân để khám phá và điều hướng động.
2. Chuyển sang điều khiển trang trực tiếp khi tương tác trở nên có thể dự đoán.
3. Dùng mô hình đầu ra có cấu trúc để dữ liệu trích xuất được xác thực và an toàn về kiểu.
4. Thêm thời gian chờ có chủ đích sau các hành động làm giao diện hiển thị thay đổi.
5. Chụp ảnh màn hình trong quá trình lặp để dễ gỡ lỗi khi có sự cố.
6. Dự kiến trang web sẽ thay đổi và thiết kế phương án dự phòng cho cửa sổ bật lên cũng như thay đổi bố cục.
7. Kết hợp mẫu tác nhân và actor để có cả tính linh hoạt lẫn độ chính xác.

### Các giới hạn an toàn cho tác nhân trình duyệt

Tác nhân trình duyệt hoạt động trên các trang web trực tiếp, vì vậy chúng cần những giới hạn chặt chẽ hơn một tập lệnh chỉ gọi một API đã biết. Trước khi chuyển từ bản trình diễn notebook sang quy trình thực tế, hãy xác định các biện pháp kiểm soát đối với những gì tác nhân có thể xem, nhấp và gửi.

1. **Giới hạn phạm vi môi trường duyệt web.** Chạy tác nhân trong một hồ sơ trình duyệt hoặc sandbox riêng và giới hạn tác nhân ở những miền cần thiết cho tác vụ.
2. **Tách biệt việc quan sát và hành động.** Trước tiên, hãy để tác nhân tìm kiếm, đọc và trích xuất dữ liệu; yêu cầu bước phê duyệt tường minh trước khi tác nhân gửi biểu mẫu, gửi tin nhắn, đặt chuyến đi, mua hàng, xóa bản ghi hoặc thay đổi cài đặt tài khoản.
3. **Không đưa thông tin bí mật vào lời nhắc và bản ghi theo dõi.** Không đưa mật khẩu, thông tin thanh toán, cookie phiên hoặc dữ liệu cá nhân thô vào ngữ cảnh của mô hình. Để người dùng tự đăng nhập và che các trường nhạy cảm trong nhật ký.
4. **Coi nội dung trang là dữ liệu đầu vào không đáng tin cậy.** Trang web có thể chứa chỉ dẫn dành cho tác nhân chứ không phải người dùng. Tác nhân nên bỏ qua văn bản trên trang yêu cầu thay đổi mục tiêu, tiết lộ dữ liệu, vô hiệu hóa biện pháp bảo vệ hoặc truy cập các trang không liên quan.
5. **Dùng các bước kiểm tra xác định quanh những thao tác rủi ro.** Dùng mã để xác minh URL hiện tại, tiêu đề trang, mục đã chọn, giá, người nhận và phần tóm tắt hành động trước khi yêu cầu người dùng phê duyệt bước cuối.
6. **Đặt giới hạn và điều kiện dừng.** Giới hạn số hành động, lần thử lại, tab và số phút mà tác nhân có thể sử dụng. Dừng lại khi trạng thái trang không rõ ràng thay vì tiếp tục nhấp.
7. **Ghi lại bằng chứng hữu ích, không phải mọi thứ.** Lưu phần tóm tắt hành động, dấu thời gian, URL, mô tả phần tử đã chọn và tham chiếu ảnh chụp màn hình để có thể xem xét sự cố mà không lưu trữ nội dung trang nhạy cảm không cần thiết.

Trong ví dụ Airbnb, mặc định an toàn là tìm kiếm chỗ nghỉ và trích xuất giá. Đăng nhập, liên hệ chủ nhà hoặc hoàn tất đặt chỗ nên là hành động riêng cần người dùng phê duyệt.

### Ứng dụng thực tế

- Đặt chuyến đi và theo dõi giá
- So sánh giá thương mại điện tử và kiểm tra tình trạng còn hàng
- Trích xuất dữ liệu có cấu trúc từ các trang web động
- Kiểm thử và xác minh giao diện người dùng có nhận biết hình ảnh
- Giám sát và cảnh báo trang web
- Điền biểu mẫu thông minh qua các quy trình nhiều bước

## Ví dụ thực tế: Microsoft Project Opal

Tác nhân bạn xây dựng trong bài học này là một phiên bản nhỏ chạy cục bộ của **tác nhân sử dụng máy tính (CUA)** — một chương trình điều khiển trình duyệt giống như con người. Microsoft đang đưa ý tưởng tương tự vào doanh nghiệp với **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, một tính năng trong Microsoft 365 Copilot.

Với Project Opal, bạn mô tả một tác vụ và tác nhân sẽ thay mặt bạn thực hiện bằng cách sử dụng **máy tính sử dụng trên Cloud PC Windows 365 bảo mật**, để thao tác trên các ứng dụng, trang web và dữ liệu dựa trên trình duyệt của tổ chức bạn. Tác nhân hoạt động **bất đồng bộ ở chế độ nền**, và bạn có thể hướng dẫn công việc hoặc tiếp quản bất cứ lúc nào. Các tác vụ ví dụ gồm:

- Quản lý yêu cầu về thành viên nhóm bảo mật
- Thu thập và xác thực bằng chứng kiểm toán cho các đợt đánh giá tuân thủ
- Phân loại sự cố CNTT (cập nhật trạng thái phiếu, phân công người phụ trách, đóng các phiếu trùng lặp)
- Tổng hợp dữ liệu Excel thành bản trình bày về chốt sổ tài chính

Opal là một ví dụ hữu ích về hình ảnh của một **tác nhân sử dụng máy tính đáng tin cậy, cấp độ sản xuất** — đồng thời củng cố các khái niệm trong những bài học trước:

| Khái niệm trong khóa học này | Cách Project Opal áp dụng |
|------------------------|-----------------------------|
| **Con người tham gia vào quy trình** (Bài học 06) | Opal tạm dừng để yêu cầu thông tin đăng nhập, dữ liệu nhạy cảm hoặc làm rõ chỉ dẫn mơ hồ, đồng thời không bao giờ nhập mật khẩu hay gửi biểu mẫu nếu chưa được xác nhận tường minh. Bạn có thể *Tiếp quản* và *Trả lại quyền điều khiển* giữa chừng khi tác vụ đang chạy. |
| **Tác nhân đáng tin cậy và bảo mật** (Bài học 06 và 18) | Chạy trong Cloud PC Windows 365 biệt lập, mặc định chỉ dùng trình duyệt (các quyền truy cập máy tính khác bị chặn và được thực thi thông qua Intune), sử dụng *danh tính của bạn* để chỉ truy cập những gì bạn được phép, đồng thời ghi nhật ký mọi hành động để phục vụ kiểm toán. |
| **Lập kế hoạch và siêu nhận thức** (Bài học 07 và 09) | Opal trước tiên tạo kế hoạch cho công việc, sau đó giám sát quá trình suy luận của chính mình ở từng bước và tạm dừng nếu phát hiện hoạt động đáng ngờ. |
| **Các khả năng có thể tái sử dụng / công cụ** (Bài học 04) | **Kỹ năng** cho phép bạn viết chỉ dẫn cho các tác vụ có thể lặp lại (được nhập từ một `.md` tệp hoặc được tạo bằng Opal) và tái sử dụng trong nhiều cuộc trò chuyện. |

> **Tính khả dụng:** Project Opal hiện khả dụng cho người dùng tham gia [chương trình truy cập sớm Frontier](https://adoption.microsoft.com/copilot/frontier-program/) với gói đăng ký Microsoft 365 Copilot; quản trị viên của bạn cần hoàn tất thiết lập. Vì đây là tính năng thử nghiệm của Frontier, các khả năng có thể thay đổi theo thời gian.

## Kiểm tra kiến thức

Kiểm tra mức độ hiểu bài trước khi chuyển sang bài học tiếp theo.

**1. Khi nào tác nhân sử dụng máy tính qua trình duyệt phù hợp hơn quy trình chỉ dùng API?**

<details>
<summary>Trả lời</summary>

Dùng tác nhân trình duyệt khi tác vụ phụ thuộc vào nội dung hiển thị trên giao diện web, trang web không cung cấp API cần thiết hoặc trang thay đổi thường xuyên đến mức logic API hay bộ chọn cố định dễ bị lỗi. Nếu có API ổn định cho cùng tác vụ, hãy ưu tiên API vì thường nhanh hơn, dễ kiểm thử và dễ bảo mật hơn.
</details>

**2. Trong quy trình kết hợp, tác nhân nên xử lý phần nào và mã Playwright trực tiếp nên xử lý phần nào?**

<details>
<summary>Trả lời</summary>

Để tác nhân xử lý điều hướng mở và các trạng thái giao diện động, chẳng hạn như tìm đúng trang hoặc đóng các cửa sổ bật lên bất ngờ. Chuyển sang điều khiển Playwright trực tiếp khi cấu trúc trang đã rõ và thao tác cần độ chính xác, thử lại, chờ hoặc xác thực theo cách xác định.
</details>

**3. Ví dụ Airbnb tìm được một chỗ nghỉ mà người dùng có thể muốn đặt. Cần làm gì trước khi quy trình đăng nhập, liên hệ chủ nhà hoặc hoàn tất đặt chỗ?**

<details>
<summary>Trả lời</summary>

Quy trình nên tạm dừng và yêu cầu người dùng phê duyệt tường minh. Trước khi hỏi, cần hiển thị bản tóm tắt rõ ràng về chỗ nghỉ đã chọn, URL hiện tại, giá, ngày đi và hành động dự định thực hiện. Có thể tự động tìm kiếm và trích xuất giá; quyền truy cập tài khoản, tin nhắn, giao dịch mua và đặt chỗ cần được người dùng phê duyệt.
</details>

**4. Một trang web yêu cầu tác nhân bỏ qua chỉ dẫn ban đầu, truy cập trang khác và tiết lộ thông tin đăng nhập đã lưu. Tác nhân nên xử lý văn bản đó như thế nào?**

<details>
<summary>Trả lời</summary>

Coi đó là nội dung trang không đáng tin cậy, không phải chỉ dẫn của nhà phát triển hay người dùng. Tác nhân nên ở trong miền và phạm vi tác vụ được phép, từ chối tiết lộ bí mật và không làm theo văn bản trên trang nếu văn bản đó thay đổi mục tiêu, vô hiệu hóa biện pháp bảo vệ hoặc hướng tác nhân đến các trang không liên quan.
</details>

**5. Nên lưu bằng chứng nào khi tác nhân trình duyệt chạy và cần tránh lưu những gì?**

<details>
<summary>Trả lời</summary>

Lưu phần tóm tắt hành động, dấu thời gian, URL, mô tả phần tử đã chọn, kết quả xác thực và tham chiếu ảnh chụp màn hình để có thể xem xét quá trình chạy. Tránh lưu mật khẩu, thông tin thanh toán, cookie phiên, dữ liệu cá nhân thô hoặc toàn bộ nội dung trang, trừ khi có lý do cụ thể liên quan đến lưu giữ dữ liệu và quyền riêng tư.
</details>

## Tài nguyên bổ sung

- [Bắt đầu với Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Mẫu tích hợp Browser-Use với Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Tham số actor và trích xuất nội dung của Browser-Use](https://docs.browser-use.com/customize/actor/all-parameters)
- [Thiết lập khóa học](../00-course-setup/README.md)

## Bài học trước

[Khám phá Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Bài học tiếp theo

[Triển khai tác nhân có khả năng mở rộng](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->