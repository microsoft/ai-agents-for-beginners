[![Agentic RAG](../../../translated_images/vi/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Nhấp vào hình ảnh phía trên để xem video bài học này)_

# Agentic RAG

Bài học này cung cấp cái nhìn tổng quan toàn diện về Tạo sinh tăng cường truy xuất có tính tác tử (Agentic RAG), một mô hình AI mới nổi trong đó các mô hình ngôn ngữ lớn (LLM) tự chủ lập kế hoạch cho các bước tiếp theo trong khi truy xuất thông tin từ các nguồn bên ngoài. Khác với các mô hình truy xuất rồi đọc tĩnh, Agentic RAG bao gồm các lần gọi LLM lặp đi lặp lại, xen kẽ với các lệnh gọi công cụ hoặc hàm và đầu ra có cấu trúc. Hệ thống đánh giá kết quả, tinh chỉnh truy vấn, gọi thêm công cụ nếu cần và tiếp tục chu trình này cho đến khi đạt được giải pháp thỏa đáng.

## Giới thiệu

Đối với [sổ tay Python](./code_samples/05-python-agent-framework.ipynb), hãy hoàn tất phần [thiết lập sổ tay Foundry](../00-course-setup/README.md#verify-your-setup). Cơ sở tri thức nằm trong bộ nhớ: không cần dịch vụ, chỉ mục hay khóa Azure AI Search.

Bài học này sẽ đề cập đến

- **Tìm hiểu về Agentic RAG:**  Tìm hiểu về mô hình AI mới nổi trong đó các mô hình ngôn ngữ lớn (LLM) tự chủ lập kế hoạch cho các bước tiếp theo trong khi truy xuất thông tin từ các nguồn dữ liệu bên ngoài.
- **Nắm bắt phương pháp lặp kiểu người tạo-người kiểm tra:** Hiểu vòng lặp gồm các lần gọi LLM lặp đi lặp lại, xen kẽ với các lệnh gọi công cụ hoặc hàm và đầu ra có cấu trúc, được thiết kế để cải thiện độ chính xác và xử lý các truy vấn sai định dạng.
- **Khám phá các ứng dụng thực tiễn:** Xác định các tình huống mà Agentic RAG phát huy hiệu quả, chẳng hạn như môi trường ưu tiên tính chính xác, tương tác cơ sở dữ liệu phức tạp và quy trình làm việc kéo dài.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách/hiểu về:

- **Tìm hiểu về Agentic RAG:** Tìm hiểu về mô hình AI mới nổi trong đó các mô hình ngôn ngữ lớn (LLM) tự chủ lập kế hoạch cho các bước tiếp theo trong khi truy xuất thông tin từ các nguồn dữ liệu bên ngoài.
- **Phương pháp lặp kiểu người tạo-người kiểm tra:** Nắm bắt khái niệm vòng lặp gồm các lần gọi LLM lặp đi lặp lại, xen kẽ với các lệnh gọi công cụ hoặc hàm và đầu ra có cấu trúc, được thiết kế để cải thiện độ chính xác và xử lý các truy vấn sai định dạng.
- **Làm chủ quá trình suy luận:** Hiểu khả năng làm chủ quá trình suy luận của hệ thống, đưa ra quyết định về cách tiếp cận vấn đề mà không phụ thuộc vào các lộ trình được xác định trước.
- **Quy trình làm việc:** Hiểu cách một mô hình tác tử tự quyết định truy xuất báo cáo xu hướng thị trường, xác định dữ liệu đối thủ cạnh tranh, đối chiếu các chỉ số bán hàng nội bộ, tổng hợp phát hiện và đánh giá chiến lược.
- **Vòng lặp lặp lại, tích hợp công cụ và bộ nhớ:** Tìm hiểu sự phụ thuộc của hệ thống vào mô hình tương tác theo vòng lặp, duy trì trạng thái và bộ nhớ qua các bước để tránh lặp đi lặp lại và đưa ra quyết định sáng suốt.
- **Xử lý các chế độ lỗi và tự sửa lỗi:** Khám phá các cơ chế tự sửa lỗi mạnh mẽ của hệ thống, bao gồm lặp lại và truy vấn lại, sử dụng công cụ chẩn đoán và chuyển sang nhờ con người giám sát khi cần.
- **Giới hạn của tính tự chủ:** Hiểu các hạn chế của Agentic RAG, tập trung vào tính tự chủ theo từng lĩnh vực, sự phụ thuộc vào hạ tầng và việc tuân thủ các rào chắn an toàn.
- **Trường hợp sử dụng và giá trị thực tiễn:** Xác định các tình huống mà Agentic RAG phát huy hiệu quả, chẳng hạn như môi trường ưu tiên tính chính xác, tương tác cơ sở dữ liệu phức tạp và quy trình làm việc kéo dài.
- **Quản trị, minh bạch và độ tin cậy:** Tìm hiểu tầm quan trọng của quản trị và tính minh bạch, bao gồm khả năng giải thích suy luận, kiểm soát thiên lệch và sự giám sát của con người.

## Agentic RAG là gì?

Tạo sinh tăng cường truy xuất có tính tác tử (Agentic RAG) là một mô hình AI mới nổi trong đó các mô hình ngôn ngữ lớn (LLM) tự chủ lập kế hoạch cho các bước tiếp theo trong khi truy xuất thông tin từ các nguồn bên ngoài. Khác với các mô hình truy xuất rồi đọc tĩnh, Agentic RAG bao gồm các lần gọi LLM lặp đi lặp lại, xen kẽ với các lệnh gọi công cụ hoặc hàm và đầu ra có cấu trúc. Hệ thống đánh giá kết quả, tinh chỉnh truy vấn, gọi thêm công cụ nếu cần và tiếp tục chu trình này cho đến khi đạt được giải pháp thỏa đáng. Phương pháp lặp kiểu “người tạo-người kiểm tra” này cải thiện độ chính xác, xử lý các truy vấn sai định dạng và đảm bảo kết quả chất lượng cao.

Hệ thống chủ động làm chủ quá trình suy luận của mình, viết lại các truy vấn thất bại, chọn phương thức truy xuất khác và tích hợp nhiều công cụ—chẳng hạn như tìm kiếm vector trong Azure AI Search, cơ sở dữ liệu SQL hoặc API tùy chỉnh—trước khi hoàn thiện câu trả lời. Đặc điểm làm nên sự khác biệt của một hệ thống tác tử là khả năng làm chủ quá trình suy luận. Các triển khai RAG truyền thống dựa vào những lộ trình được xác định trước, nhưng hệ thống tác tử tự chủ quyết định trình tự các bước dựa trên chất lượng thông tin tìm được.

## Định nghĩa Tạo sinh tăng cường truy xuất có tính tác tử (Agentic RAG)

Tạo sinh tăng cường truy xuất có tính tác tử (Agentic RAG) là một mô hình mới nổi trong quá trình phát triển AI, trong đó LLM không chỉ truy xuất thông tin từ các nguồn dữ liệu bên ngoài mà còn tự chủ lập kế hoạch cho các bước tiếp theo. Khác với các mô hình truy xuất rồi đọc tĩnh hoặc các chuỗi câu lệnh được viết kịch bản cẩn thận, Agentic RAG bao gồm một vòng lặp gọi LLM nhiều lần, xen kẽ với các lệnh gọi công cụ hoặc hàm và đầu ra có cấu trúc. Ở mỗi lượt, hệ thống đánh giá kết quả thu được, quyết định có cần tinh chỉnh truy vấn hay không, gọi thêm công cụ nếu cần và tiếp tục chu trình này cho đến khi đạt được giải pháp thỏa đáng.

Phương thức hoạt động lặp kiểu “người tạo-người kiểm tra” này được thiết kế để cải thiện độ chính xác và xử lý các truy vấn sai định dạng đối với cơ sở dữ liệu có cấu trúc (ví dụ: NL2SQL), đồng thời đảm bảo kết quả cân bằng, chất lượng cao. Thay vì chỉ dựa vào các chuỗi câu lệnh được thiết kế cẩn thận, hệ thống chủ động làm chủ quá trình suy luận của mình. Hệ thống có thể viết lại các truy vấn thất bại, chọn phương thức truy xuất khác và tích hợp nhiều công cụ—chẳng hạn như tìm kiếm vector trong Azure AI Search, cơ sở dữ liệu SQL hoặc API tùy chỉnh—trước khi hoàn thiện câu trả lời. Nhờ đó không cần các khung điều phối quá phức tạp. Thay vào đó, một vòng lặp tương đối đơn giản gồm “gọi LLM → dùng công cụ → gọi LLM → …” có thể tạo ra đầu ra tinh vi và có căn cứ vững chắc.

![Vòng lặp cốt lõi của Agentic RAG](../../../translated_images/vi/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Làm chủ quá trình suy luận

Đặc điểm nổi bật khiến một hệ thống có tính “tác tử” là khả năng làm chủ quá trình suy luận. Các triển khai RAG truyền thống thường dựa vào việc con người xác định trước lộ trình cho mô hình: một chuỗi suy nghĩ phác thảo cần truy xuất thông tin gì và khi nào.
Nhưng khi một hệ thống thực sự có tính tác tử, nó sẽ tự quyết định cách tiếp cận vấn đề. Nó không chỉ thực thi một tập lệnh mà còn tự chủ xác định trình tự các bước dựa trên chất lượng thông tin tìm được.
Ví dụ, nếu được yêu cầu xây dựng chiến lược ra mắt sản phẩm, mô hình không chỉ dựa vào một câu lệnh mô tả toàn bộ quy trình nghiên cứu và ra quyết định. Thay vào đó, mô hình tác tử tự quyết định:

1. Truy xuất các báo cáo xu hướng thị trường hiện tại bằng Bing Web Grounding
2. Xác định dữ liệu đối thủ cạnh tranh phù hợp bằng Azure AI Search.
3.	Đối chiếu các chỉ số bán hàng nội bộ trong quá khứ bằng Azure SQL Database.
4. Tổng hợp các phát hiện thành một chiến lược thống nhất được điều phối thông qua Azure OpenAI Service.
5.	Đánh giá chiến lược để tìm các thiếu sót hoặc điểm mâu thuẫn, rồi yêu cầu truy xuất thêm một lượt nếu cần.
Tất cả các bước này—tinh chỉnh truy vấn, chọn nguồn và lặp lại cho đến khi “hài lòng” với câu trả lời—đều do mô hình quyết định, chứ không phải do con người viết sẵn kịch bản.

## Vòng lặp lặp lại, tích hợp công cụ và bộ nhớ

![Kiến trúc tích hợp công cụ](../../../translated_images/vi/tool-integration.0f569710b5c17c10.webp)

Hệ thống tác tử dựa vào mô hình tương tác theo vòng lặp:

- **Lệnh gọi ban đầu:** Mục tiêu của người dùng (tức là lời nhắc của người dùng) được đưa vào LLM.
- **Gọi công cụ:** Nếu mô hình nhận thấy thiếu thông tin hoặc chỉ dẫn còn mơ hồ, mô hình sẽ chọn một công cụ hoặc phương thức truy xuất—chẳng hạn như truy vấn cơ sở dữ liệu vector (ví dụ: Azure AI Search Hybrid search trên dữ liệu riêng tư) hoặc lệnh gọi SQL có cấu trúc—để thu thập thêm ngữ cảnh.
- **Đánh giá và tinh chỉnh:** Sau khi xem xét dữ liệu trả về, mô hình quyết định liệu thông tin đã đủ hay chưa. Nếu chưa, mô hình sẽ tinh chỉnh truy vấn, thử một công cụ khác hoặc điều chỉnh cách tiếp cận.
- **Lặp lại cho đến khi đạt yêu cầu:** Chu trình này tiếp tục cho đến khi mô hình xác định rằng đã có đủ thông tin rõ ràng và bằng chứng để đưa ra câu trả lời cuối cùng có lập luận chặt chẽ.
- **Bộ nhớ và trạng thái:** Vì hệ thống duy trì trạng thái và bộ nhớ qua các bước, hệ thống có thể nhớ lại những lần thử trước và kết quả của chúng, tránh lặp lại và đưa ra quyết định sáng suốt hơn trong quá trình thực hiện.

Theo thời gian, điều này tạo nên cảm giác hiểu biết ngày càng sâu sắc, giúp mô hình xử lý các tác vụ phức tạp gồm nhiều bước mà không cần con người liên tục can thiệp hoặc định hình lại lời nhắc.

## Xử lý các chế độ lỗi và tự sửa lỗi

Tính tự chủ của Agentic RAG cũng bao gồm các cơ chế tự sửa lỗi mạnh mẽ. Khi gặp ngõ cụt—chẳng hạn như truy xuất tài liệu không liên quan hoặc gặp truy vấn sai định dạng—hệ thống có thể:

- **Lặp lại và truy vấn lại:** Thay vì trả về câu trả lời ít giá trị, mô hình thử các chiến lược tìm kiếm mới, viết lại truy vấn cơ sở dữ liệu hoặc xem xét các tập dữ liệu thay thế.
- **Sử dụng công cụ chẩn đoán:** Hệ thống có thể gọi thêm các hàm được thiết kế để hỗ trợ gỡ lỗi các bước suy luận hoặc xác nhận độ chính xác của dữ liệu truy xuất. Các công cụ như Azure AI Tracing sẽ đóng vai trò quan trọng trong việc hỗ trợ khả năng quan sát và giám sát mạnh mẽ.
- **Chuyển sang nhờ con người giám sát:** Trong các tình huống có rủi ro cao hoặc liên tục thất bại, mô hình có thể báo hiệu sự không chắc chắn và yêu cầu con người hướng dẫn. Sau khi con người đưa ra phản hồi điều chỉnh, mô hình có thể áp dụng kinh nghiệm đó trong những lần tiếp theo.

Cách tiếp cận lặp và linh hoạt này giúp mô hình liên tục cải thiện, đảm bảo đây không chỉ là hệ thống thực hiện một lần duy nhất mà còn có thể học hỏi từ những sai sót trong một phiên làm việc.

![Cơ chế tự sửa lỗi](../../../translated_images/vi/self-correction.da87f3783b7f174b.webp)

## Giới hạn của tính tự chủ

Dù có tính tự chủ trong phạm vi một tác vụ, Agentic RAG không tương đương với Trí tuệ nhân tạo tổng quát. Các khả năng “tác tử” của hệ thống bị giới hạn bởi những công cụ, nguồn dữ liệu và chính sách do nhà phát triển xác định. Hệ thống không thể tự tạo ra công cụ hoặc vượt ra ngoài ranh giới lĩnh vực đã thiết lập. Thay vào đó, hệ thống phát huy hiệu quả trong việc điều phối linh hoạt các tài nguyên sẵn có.
Những khác biệt chính so với các dạng AI tiên tiến hơn gồm:

1. **Tính tự chủ theo từng lĩnh vực:** Các hệ thống Agentic RAG tập trung vào việc đạt được mục tiêu do người dùng xác định trong một lĩnh vực đã biết, áp dụng các chiến lược như viết lại truy vấn hoặc chọn công cụ để cải thiện kết quả.
2. **Phụ thuộc vào hạ tầng:** Khả năng của hệ thống phụ thuộc vào các công cụ và dữ liệu do nhà phát triển tích hợp. Hệ thống không thể vượt qua những giới hạn này nếu không có sự can thiệp của con người.
3. **Tuân thủ các rào chắn an toàn:** Các hướng dẫn đạo đức, quy tắc tuân thủ và chính sách kinh doanh vẫn rất quan trọng. Quyền tự do của tác tử luôn bị giới hạn bởi các biện pháp an toàn và cơ chế giám sát (hy vọng là vậy?)

## Trường hợp sử dụng và giá trị thực tiễn

Agentic RAG phát huy hiệu quả trong các tình huống đòi hỏi tinh chỉnh lặp lại và độ chính xác cao:

1. **Môi trường ưu tiên tính chính xác:** Trong các hoạt động kiểm tra tuân thủ, phân tích quy định hoặc nghiên cứu pháp lý, mô hình tác tử có thể liên tục xác minh dữ kiện, tham khảo nhiều nguồn và viết lại truy vấn cho đến khi đưa ra câu trả lời được kiểm chứng kỹ lưỡng.
2. **Tương tác cơ sở dữ liệu phức tạp:** Khi xử lý dữ liệu có cấu trúc, nơi truy vấn thường có thể thất bại hoặc cần điều chỉnh, hệ thống có thể tự chủ tinh chỉnh truy vấn bằng Azure SQL hoặc Microsoft Fabric OneLake, đảm bảo kết quả truy xuất cuối cùng phù hợp với ý định của người dùng.
3. **Quy trình làm việc kéo dài:** Các phiên làm việc kéo dài có thể phát triển khi thông tin mới xuất hiện. Agentic RAG có thể liên tục kết hợp dữ liệu mới và thay đổi chiến lược khi hiểu thêm về lĩnh vực vấn đề.

## Quản trị, minh bạch và độ tin cậy

Khi các hệ thống này ngày càng tự chủ hơn trong suy luận, quản trị và minh bạch trở nên thiết yếu:

- **Suy luận có thể giải thích:** Mô hình có thể cung cấp nhật ký kiểm tra các truy vấn đã thực hiện, nguồn đã tham khảo và các bước suy luận để đưa ra kết luận. Các công cụ như Azure AI Content Safety và Azure AI Tracing / GenAIOps có thể giúp duy trì tính minh bạch và giảm thiểu rủi ro.
- **Kiểm soát thiên lệch và truy xuất cân bằng:** Nhà phát triển có thể điều chỉnh chiến lược truy xuất để đảm bảo xem xét các nguồn dữ liệu cân bằng, có tính đại diện, đồng thời thường xuyên kiểm tra đầu ra nhằm phát hiện thiên lệch hoặc các xu hướng sai lệch bằng những mô hình tùy chỉnh dành cho các tổ chức khoa học dữ liệu tiên tiến sử dụng Azure Machine Learning.
- **Sự giám sát của con người và tuân thủ:** Đối với các tác vụ nhạy cảm, việc con người xem xét vẫn rất cần thiết. Agentic RAG không thay thế phán đoán của con người trong các quyết định có rủi ro cao—mà hỗ trợ bằng cách đưa ra những phương án đã được kiểm chứng kỹ lưỡng hơn.

Điều thiết yếu là phải có các công cụ cung cấp hồ sơ hành động rõ ràng. Nếu không có chúng, việc gỡ lỗi một quy trình nhiều bước có thể rất khó khăn. Hãy xem ví dụ sau về một lượt chạy Agent từ Literal AI (công ty đứng sau Chainlit) :

![Ví dụ về lượt chạy Agent](../../../translated_images/vi/AgentRunExample.471a94bc40cbdc0c.webp)

## Kết luận

Agentic RAG thể hiện bước phát triển tự nhiên trong cách các hệ thống AI xử lý những tác vụ phức tạp, đòi hỏi nhiều dữ liệu. Bằng cách áp dụng mô hình tương tác theo vòng lặp, tự chủ lựa chọn công cụ và tinh chỉnh truy vấn cho đến khi đạt kết quả chất lượng cao, hệ thống vượt khỏi việc chỉ làm theo lời nhắc tĩnh để trở thành một bộ máy ra quyết định linh hoạt và nhận biết ngữ cảnh hơn. Dù vẫn bị giới hạn bởi hạ tầng và hướng dẫn đạo đức do con người xác định, các khả năng tác tử này giúp tạo nên những tương tác AI phong phú, năng động và hữu ích hơn cho cả doanh nghiệp lẫn người dùng cuối.

### Bạn còn câu hỏi nào về Agentic RAG?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về AI Agents.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Triển khai Tạo sinh tăng cường truy xuất (RAG) với Azure OpenAI Service: Tìm hiểu cách sử dụng dữ liệu của riêng bạn với Azure OpenAI Service. Mô-đun Microsoft Learn này cung cấp hướng dẫn toàn diện về triển khai RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Đánh giá và khả năng quan sát trong Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Agentic RAG là gì | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Hướng dẫn đầy đủ về Tạo sinh tăng cường truy xuất dựa trên tác tử – Tin tức từ generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG tác tử: tăng tốc RAG bằng cách diễn đạt lại truy vấn và tự truy vấn! Sổ tay AI mã nguồn mở của Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Bổ sung các lớp tác tử vào RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Tương lai của trợ lý tri thức: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Cách xây dựng hệ thống RAG tác tử</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Sử dụng Microsoft Foundry Agent Service để mở rộng quy mô tác tử AI</a>

### Bài báo học thuật

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Tinh chỉnh lặp lại bằng phản hồi tự thân</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Tác tử ngôn ngữ với học tăng cường bằng ngôn ngữ</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Mô hình ngôn ngữ lớn có thể tự sửa lỗi bằng cách phê bình tương tác với công cụ</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Sinh tăng cường truy xuất tác tử: Khảo sát về RAG tác tử</a>

## Kiểm tra nhanh tác tử này (Không bắt buộc)

Sau khi học cách triển khai tác tử trong [Bài học 16](../16-deploying-scalable-agents/README.md), bạn có thể kiểm tra nhanh tác tử của bài học này `TravelRAGAgent` — kiểm tra xem các câu trả lời có luôn dựa trên cơ sở tri thức hay không — bằng cách sử dụng [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Xem [`tests/README.md`](../tests/README.md) để biết cách chạy.

## Bài học trước

[Mẫu thiết kế sử dụng công cụ](../04-tool-use/README.md)

## Bài học tiếp theo

[Xây dựng tác tử AI đáng tin cậy](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->