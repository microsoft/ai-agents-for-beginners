[![Thiết kế đa tác nhân](../../../translated_images/vi/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Nhấp vào hình ảnh ở trên để xem video của bài học này)_
# Siêu nhận thức trong các tác tử AI

## Giới thiệu

[Sổ tay Python](./code_samples/09-python-agent-framework.ipynb) chạy trong một dự án Foundry bằng thông tin đăng nhập CLI của bạn. Hãy làm theo [hướng dẫn thiết lập khóa học](../00-course-setup/README.md#verify-your-setup); không cần dùng khóa API được hiển thị trong ví dụ riêng bên dưới cho sổ tay này.

Chào mừng bạn đến với bài học về siêu nhận thức trong các tác tử AI! Chương này dành cho người mới bắt đầu muốn tìm hiểu cách các tác tử AI có thể suy nghĩ về chính quá trình tư duy của mình. Khi kết thúc bài học, bạn sẽ hiểu các khái niệm chính và có những ví dụ thực tế để áp dụng siêu nhận thức vào thiết kế tác tử AI.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

1. Hiểu những hệ quả của các vòng lặp suy luận trong định nghĩa tác tử.
2. Sử dụng các kỹ thuật lập kế hoạch và đánh giá để hỗ trợ các tác tử có khả năng tự sửa lỗi.
3. Tạo các tác tử của riêng bạn có khả năng thao tác với mã để hoàn thành nhiệm vụ.

## Giới thiệu về siêu nhận thức

Siêu nhận thức là các quá trình nhận thức bậc cao liên quan đến việc suy nghĩ về chính tư duy của mình. Đối với các tác tử AI, điều này có nghĩa là chúng có thể đánh giá và điều chỉnh hành động dựa trên sự tự nhận thức và kinh nghiệm trong quá khứ. Siêu nhận thức, hay “suy nghĩ về tư duy”, là một khái niệm quan trọng trong quá trình phát triển các hệ thống AI tác tử. Khái niệm này bao gồm việc các hệ thống AI nhận biết được những quá trình nội tại của chính mình, đồng thời có thể theo dõi, điều chỉnh và thích nghi hành vi tương ứng. Tương tự như khi chúng ta đọc tình huống xung quanh hoặc quan sát một vấn đề. Sự tự nhận thức này có thể giúp các hệ thống AI đưa ra quyết định tốt hơn, xác định lỗi và cải thiện hiệu suất theo thời gian — một lần nữa liên hệ trở lại với bài kiểm tra Turing và cuộc tranh luận về việc liệu AI có chiếm lĩnh thế giới hay không.

Trong bối cảnh các hệ thống AI tác tử, siêu nhận thức có thể giúp giải quyết một số thách thức, chẳng hạn như:
- Tính minh bạch: Đảm bảo các hệ thống AI có thể giải thích lập luận và quyết định của mình.
- Lập luận: Nâng cao khả năng tổng hợp thông tin và đưa ra quyết định sáng suốt của các hệ thống AI.
- Khả năng thích nghi: Cho phép các hệ thống AI điều chỉnh để phù hợp với môi trường mới và các điều kiện thay đổi.
- Nhận thức: Cải thiện độ chính xác của các hệ thống AI trong việc nhận diện và diễn giải dữ liệu từ môi trường xung quanh.

### Siêu nhận thức là gì?

Siêu nhận thức, hay “suy nghĩ về tư duy”, là một quá trình nhận thức bậc cao liên quan đến sự tự nhận thức và khả năng tự điều chỉnh các quá trình nhận thức của một người. Trong lĩnh vực AI, siêu nhận thức giúp các tác tử đánh giá và điều chỉnh chiến lược cũng như hành động của mình, từ đó nâng cao năng lực giải quyết vấn đề và ra quyết định. Bằng cách hiểu về siêu nhận thức, bạn có thể thiết kế các tác tử AI không chỉ thông minh hơn mà còn thích nghi tốt hơn và hiệu quả hơn. Với siêu nhận thức thực sự, bạn sẽ thấy AI chủ động suy luận về chính quá trình suy luận của mình.

Ví dụ: “Tôi ưu tiên các chuyến bay rẻ hơn vì… Có thể tôi đang bỏ lỡ các chuyến bay thẳng, vậy hãy để tôi kiểm tra lại.”.
Theo dõi cách thức hoặc lý do khiến nó chọn một tuyến đường nhất định.
- Ghi nhận rằng nó mắc lỗi vì quá dựa vào sở thích của người dùng từ lần trước, nên nó điều chỉnh chiến lược ra quyết định chứ không chỉ thay đổi đề xuất cuối cùng.
- Chẩn đoán các khuôn mẫu như: “Mỗi khi thấy người dùng nói ‘quá đông’, tôi không chỉ nên loại bỏ một số điểm tham quan mà còn phải nhận ra phương pháp chọn ‘điểm tham quan hàng đầu’ của mình có vấn đề nếu lúc nào tôi cũng xếp hạng dựa trên mức độ phổ biến.”

### Tầm quan trọng của siêu nhận thức trong các tác tử AI

Siêu nhận thức đóng vai trò then chốt trong thiết kế tác tử AI vì một số lý do:

![Tầm quan trọng của siêu nhận thức](../../../translated_images/vi/importance-of-metacognition.b381afe9aae352f7.webp)

- Tự phản tư: Các tác tử có thể đánh giá hiệu suất của chính mình và xác định những điểm cần cải thiện.
- Khả năng thích nghi: Các tác tử có thể điều chỉnh chiến lược dựa trên kinh nghiệm trong quá khứ và môi trường thay đổi.
- Sửa lỗi: Các tác tử có thể tự phát hiện và sửa lỗi, từ đó cho ra kết quả chính xác hơn.
- Quản lý tài nguyên: Các tác tử có thể tối ưu hóa việc sử dụng tài nguyên như thời gian và năng lực tính toán bằng cách lập kế hoạch và đánh giá hành động của mình.

## Các thành phần của một tác tử AI

Trước khi tìm hiểu sâu về các quá trình siêu nhận thức, điều cần thiết là phải hiểu các thành phần cơ bản của một tác tử AI. Một tác tử AI thường bao gồm:

- Tính cách: Tính cách và đặc điểm của tác tử, quyết định cách tác tử tương tác với người dùng.
- Công cụ: Các khả năng và chức năng mà tác tử có thể thực hiện.
- Kỹ năng: Kiến thức và chuyên môn mà tác tử sở hữu.

Các thành phần này phối hợp với nhau để tạo nên một “đơn vị chuyên môn” có thể thực hiện những nhiệm vụ cụ thể.

**Ví dụ**:
Hãy xem xét một dịch vụ đại lý du lịch — một dịch vụ tác tử không chỉ lên kế hoạch cho kỳ nghỉ của bạn mà còn điều chỉnh lộ trình dựa trên dữ liệu thời gian thực và trải nghiệm của khách hàng trong các hành trình trước đây.

### Ví dụ: Siêu nhận thức trong dịch vụ đại lý du lịch

Hãy tưởng tượng bạn đang thiết kế một dịch vụ đại lý du lịch được vận hành bằng AI. Tác tử này, “Travel Agent”, hỗ trợ người dùng lên kế hoạch cho kỳ nghỉ. Để tích hợp siêu nhận thức, Travel Agent cần đánh giá và điều chỉnh hành động dựa trên sự tự nhận thức và kinh nghiệm trong quá khứ. Sau đây là cách siêu nhận thức có thể phát huy tác dụng:

#### Nhiệm vụ hiện tại

Nhiệm vụ hiện tại là giúp người dùng lên kế hoạch cho chuyến đi đến Paris.

#### Các bước hoàn thành nhiệm vụ

1. **Thu thập sở thích của người dùng**: Hỏi người dùng về ngày đi, ngân sách, sở thích (ví dụ: bảo tàng, ẩm thực, mua sắm) và mọi yêu cầu cụ thể.
2. **Tra cứu thông tin**: Tìm kiếm các chuyến bay, chỗ lưu trú, điểm tham quan và nhà hàng phù hợp với sở thích của người dùng.
3. **Tạo đề xuất**: Cung cấp lịch trình cá nhân hóa với thông tin chuyến bay, đặt phòng khách sạn và các hoạt động gợi ý.
4. **Điều chỉnh dựa trên phản hồi**: Hỏi ý kiến người dùng về các đề xuất và thực hiện những điều chỉnh cần thiết.

#### Tài nguyên cần thiết

- Quyền truy cập vào cơ sở dữ liệu đặt vé máy bay và khách sạn.
- Thông tin về các điểm tham quan và nhà hàng ở Paris.
- Dữ liệu phản hồi của người dùng từ các lần tương tác trước.

#### Kinh nghiệm và tự phản tư

Travel Agent sử dụng siêu nhận thức để đánh giá hiệu suất và học hỏi từ kinh nghiệm trong quá khứ. Ví dụ:

1. **Phân tích phản hồi của người dùng**: Travel Agent xem xét phản hồi của người dùng để xác định đề xuất nào được đón nhận tích cực và đề xuất nào thì không. Tác tử điều chỉnh các gợi ý trong tương lai cho phù hợp.
2. **Khả năng thích nghi**: Nếu trước đây người dùng từng nói rằng họ không thích nơi đông đúc, trong tương lai Travel Agent sẽ tránh đề xuất các điểm du lịch nổi tiếng vào giờ cao điểm.
3. **Sửa lỗi**: Nếu Travel Agent từng mắc lỗi khi đặt chỗ, chẳng hạn như đề xuất một khách sạn đã kín phòng, tác tử sẽ học cách kiểm tra tình trạng phòng kỹ lưỡng hơn trước khi đưa ra đề xuất.

#### Ví dụ thực tế dành cho nhà phát triển

Sau đây là ví dụ đơn giản về cách mã của Travel Agent có thể trông như thế nào khi tích hợp siêu nhận thức:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Vì sao siêu nhận thức quan trọng

- **Tự phản tư**: Các tác tử có thể phân tích hiệu suất và xác định những điểm cần cải thiện.
- **Khả năng thích nghi**: Các tác tử có thể điều chỉnh chiến lược dựa trên phản hồi và các điều kiện thay đổi.
- **Sửa lỗi**: Các tác tử có thể tự phát hiện và sửa lỗi.
- **Quản lý tài nguyên**: Các tác tử có thể tối ưu hóa việc sử dụng tài nguyên như thời gian và năng lực tính toán.

Bằng cách tích hợp siêu nhận thức, Travel Agent có thể đưa ra các đề xuất du lịch chính xác và phù hợp với từng cá nhân hơn, nâng cao trải nghiệm tổng thể của người dùng.

---

## 2. Lập kế hoạch trong các tác tử

Lập kế hoạch là một thành phần quan trọng trong hành vi của tác tử AI. Việc này bao gồm xác định các bước cần thiết để đạt được mục tiêu, đồng thời xem xét trạng thái hiện tại, tài nguyên và những trở ngại có thể xảy ra.

### Các yếu tố của việc lập kế hoạch

- **Nhiệm vụ hiện tại**: Xác định rõ nhiệm vụ.
- **Các bước hoàn thành nhiệm vụ**: Chia nhiệm vụ thành các bước có thể quản lý được.
- **Tài nguyên cần thiết**: Xác định các tài nguyên cần thiết.
- **Kinh nghiệm**: Tận dụng kinh nghiệm trong quá khứ để định hướng việc lập kế hoạch.

**Ví dụ**:
Sau đây là các bước Travel Agent cần thực hiện để hỗ trợ người dùng lên kế hoạch chuyến đi hiệu quả:

### Các bước dành cho Travel Agent

1. **Thu thập sở thích của người dùng**
   - Hỏi người dùng thông tin chi tiết về ngày đi, ngân sách, sở thích và mọi yêu cầu cụ thể.
   - Ví dụ: “Bạn dự định đi du lịch khi nào?” “Khoảng ngân sách của bạn là bao nhiêu?” “Bạn thích những hoạt động nào trong kỳ nghỉ?”

2. **Tra cứu thông tin**
   - Tìm kiếm các lựa chọn du lịch phù hợp dựa trên sở thích của người dùng.
   - **Chuyến bay**: Tìm các chuyến bay còn chỗ, phù hợp với ngân sách và ngày đi mà người dùng mong muốn.
   - **Chỗ lưu trú**: Tìm khách sạn hoặc nhà cho thuê phù hợp với sở thích của người dùng về địa điểm, giá cả và tiện nghi.
   - **Điểm tham quan và nhà hàng**: Xác định các điểm tham quan, hoạt động và lựa chọn ăn uống phổ biến phù hợp với sở thích của người dùng.

3. **Tạo đề xuất**
   - Tổng hợp thông tin đã tra cứu thành một lịch trình cá nhân hóa.
   - Cung cấp các thông tin như lựa chọn chuyến bay, đặt phòng khách sạn và hoạt động gợi ý; đảm bảo điều chỉnh đề xuất phù hợp với sở thích của người dùng.

4. **Trình bày lịch trình cho người dùng**
   - Chia sẻ lịch trình dự kiến với người dùng để họ xem xét.
   - Ví dụ: “Đây là lịch trình gợi ý cho chuyến đi Paris của bạn. Lịch trình bao gồm thông tin chuyến bay, đặt phòng khách sạn và danh sách các hoạt động cũng như nhà hàng được đề xuất. Hãy cho tôi biết ý kiến của bạn nhé!”

5. **Thu thập phản hồi**
   - Hỏi người dùng ý kiến về lịch trình dự kiến.
   - Ví dụ: “Bạn có thích các lựa chọn chuyến bay không?” “Khách sạn có phù hợp với nhu cầu của bạn không?” “Bạn có muốn thêm hoặc bỏ hoạt động nào không?”

6. **Điều chỉnh dựa trên phản hồi**
   - Sửa đổi lịch trình dựa trên phản hồi của người dùng.
   - Thực hiện những thay đổi cần thiết đối với đề xuất chuyến bay, chỗ lưu trú và hoạt động để phù hợp hơn với sở thích của người dùng.

7. **Xác nhận lần cuối**
   - Trình bày lịch trình đã cập nhật cho người dùng để xác nhận lần cuối.
   - Ví dụ: “Tôi đã điều chỉnh dựa trên phản hồi của bạn. Đây là lịch trình đã cập nhật. Mọi thứ trông ổn chứ?”

8. **Đặt chỗ và xác nhận đặt chỗ**
   - Sau khi người dùng phê duyệt lịch trình, tiến hành đặt vé máy bay, chỗ lưu trú và mọi hoạt động đã lên kế hoạch trước.
   - Gửi thông tin xác nhận cho người dùng.

9. **Hỗ trợ liên tục**
   - Luôn sẵn sàng hỗ trợ người dùng khi có thay đổi hoặc yêu cầu bổ sung trước và trong chuyến đi.
   - Ví dụ: “Nếu bạn cần hỗ trợ thêm trong chuyến đi, hãy liên hệ với tôi bất cứ lúc nào nhé!”

### Ví dụ tương tác

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Hệ thống RAG hiệu chỉnh

Trước tiên, hãy bắt đầu bằng cách tìm hiểu sự khác nhau giữa Công cụ RAG và Nạp ngữ cảnh chủ động

![RAG so với nạp ngữ cảnh](../../../translated_images/vi/rag-vs-context.9eae588520c00921.webp)

### Tạo sinh tăng cường truy xuất (RAG)

RAG kết hợp một hệ thống truy xuất với một mô hình tạo sinh. Khi có truy vấn, hệ thống truy xuất lấy các tài liệu hoặc dữ liệu liên quan từ một nguồn bên ngoài, rồi dùng thông tin đã truy xuất này để bổ sung đầu vào cho mô hình tạo sinh. Điều này giúp mô hình tạo ra các phản hồi chính xác hơn và phù hợp hơn với ngữ cảnh.

Trong hệ thống RAG, tác tử truy xuất thông tin liên quan từ cơ sở tri thức và sử dụng thông tin đó để tạo ra các phản hồi hoặc hành động phù hợp.

### Phương pháp RAG hiệu chỉnh

Phương pháp RAG hiệu chỉnh tập trung vào việc sử dụng các kỹ thuật RAG để sửa lỗi và cải thiện độ chính xác của các tác tử AI. Phương pháp này bao gồm:

1. **Kỹ thuật tạo câu lệnh**: Sử dụng các câu lệnh cụ thể để hướng dẫn tác tử truy xuất thông tin liên quan.
2. **Công cụ**: Triển khai các thuật toán và cơ chế cho phép tác tử đánh giá mức độ liên quan của thông tin đã truy xuất và tạo ra phản hồi chính xác.
3. **Đánh giá**: Liên tục đánh giá hiệu suất của tác tử và điều chỉnh để cải thiện độ chính xác cũng như hiệu quả.

#### Ví dụ: RAG hiệu chỉnh trong tác tử tìm kiếm

Hãy xem xét một tác tử tìm kiếm truy xuất thông tin trên web để trả lời truy vấn của người dùng. Phương pháp RAG hiệu chỉnh có thể bao gồm:

1. **Kỹ thuật tạo câu lệnh**: Xây dựng truy vấn tìm kiếm dựa trên nội dung người dùng nhập.
2. **Công cụ**: Sử dụng các thuật toán xử lý ngôn ngữ tự nhiên và học máy để xếp hạng và lọc kết quả tìm kiếm.
3. **Đánh giá**: Phân tích phản hồi của người dùng để xác định và sửa những thông tin không chính xác trong kết quả truy xuất.

### RAG hiệu chỉnh trong Travel Agent

RAG hiệu chỉnh (Tạo sinh tăng cường truy xuất) nâng cao khả năng truy xuất và tạo thông tin của AI, đồng thời sửa mọi điểm không chính xác. Hãy cùng xem cách Travel Agent có thể sử dụng phương pháp RAG hiệu chỉnh để đưa ra các đề xuất du lịch chính xác và phù hợp hơn.

Phương pháp này bao gồm:

- **Kỹ thuật tạo câu lệnh:** Sử dụng các câu lệnh cụ thể để hướng dẫn tác tử truy xuất thông tin liên quan.
- **Công cụ:** Triển khai các thuật toán và cơ chế cho phép tác tử đánh giá mức độ liên quan của thông tin đã truy xuất và tạo ra phản hồi chính xác.
- **Đánh giá:** Liên tục đánh giá hiệu suất của tác tử và điều chỉnh để cải thiện độ chính xác cũng như hiệu quả.

#### Các bước triển khai RAG hiệu chỉnh trong Travel Agent

1. **Tương tác ban đầu với người dùng**
   - Travel Agent thu thập những sở thích ban đầu của người dùng, chẳng hạn như điểm đến, ngày đi, ngân sách và sở thích.
   - Ví dụ:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Truy xuất thông tin**
   - Travel Agent truy xuất thông tin về chuyến bay, chỗ lưu trú, điểm tham quan và nhà hàng dựa trên sở thích của người dùng.
   - Ví dụ:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Tạo đề xuất ban đầu**
   - Travel Agent sử dụng thông tin đã truy xuất để tạo một lịch trình cá nhân hóa.
   - Ví dụ:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Thu thập phản hồi của người dùng**
   - Travel Agent hỏi người dùng ý kiến về các đề xuất ban đầu.
   - Ví dụ:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Quy trình RAG hiệu chỉnh**
   - **Kỹ thuật tạo câu lệnh**: Travel Agent xây dựng các truy vấn tìm kiếm mới dựa trên phản hồi của người dùng.
     - Ví dụ:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Công cụ**: Travel Agent sử dụng các thuật toán để xếp hạng và lọc kết quả tìm kiếm mới, chú trọng mức độ liên quan dựa trên phản hồi của người dùng.
     - Ví dụ:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Đánh giá**: Travel Agent liên tục đánh giá mức độ phù hợp và độ chính xác của các đề xuất bằng cách phân tích phản hồi của người dùng và thực hiện những điều chỉnh cần thiết.
     - Ví dụ:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Ví dụ thực tế

Sau đây là ví dụ mã Python đơn giản về việc tích hợp phương pháp RAG hiệu chỉnh vào Travel Agent:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Tải ngữ cảnh chủ động

Tải ngữ cảnh chủ động là việc nạp ngữ cảnh hoặc thông tin nền có liên quan vào mô hình trước khi xử lý truy vấn. Điều này có nghĩa là mô hình có thể truy cập thông tin này ngay từ đầu, giúp tạo ra câu trả lời đầy đủ thông tin hơn mà không cần truy xuất thêm dữ liệu trong quá trình xử lý.

Dưới đây là ví dụ đơn giản hóa về cách tải ngữ cảnh chủ động có thể được thực hiện trong ứng dụng đại lý du lịch bằng Python:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Giải thích

1. **Khởi tạo (phương thức `__init__`)**: Lớp `TravelAgent` tải trước một từ điển chứa thông tin về các điểm đến phổ biến như Paris, Tokyo, New York và Sydney. Từ điển này bao gồm các chi tiết như quốc gia, tiền tệ, ngôn ngữ và điểm tham quan chính của mỗi điểm đến.

2. **Truy xuất thông tin (phương thức `get_destination_info`)**: Khi người dùng hỏi về một điểm đến cụ thể, phương thức `get_destination_info` lấy thông tin liên quan từ từ điển ngữ cảnh đã được tải trước.

Bằng cách tải trước ngữ cảnh, ứng dụng đại lý du lịch có thể nhanh chóng trả lời các truy vấn của người dùng mà không cần truy xuất thông tin này từ nguồn bên ngoài theo thời gian thực. Điều này giúp ứng dụng hoạt động hiệu quả và phản hồi nhanh hơn.

### Khởi tạo kế hoạch với mục tiêu trước khi lặp

Khởi tạo kế hoạch với mục tiêu là bắt đầu bằng một mục tiêu rõ ràng hoặc kết quả mong muốn. Bằng cách xác định mục tiêu này ngay từ đầu, mô hình có thể dùng nó làm nguyên tắc định hướng trong suốt quá trình lặp. Điều này giúp đảm bảo mỗi lần lặp đều tiến gần hơn đến kết quả mong muốn, khiến quy trình hiệu quả và tập trung hơn.

Dưới đây là ví dụ về cách bạn có thể khởi tạo một kế hoạch du lịch với mục tiêu trước khi lặp cho đại lý du lịch bằng Python:

### Tình huống

Một đại lý du lịch muốn lập kế hoạch kỳ nghỉ được cá nhân hóa cho khách hàng. Mục tiêu là tạo lịch trình du lịch tối đa hóa sự hài lòng của khách hàng dựa trên sở thích và ngân sách của họ.

### Các bước

1. Xác định sở thích và ngân sách của khách hàng.
2. Khởi tạo kế hoạch ban đầu dựa trên những sở thích này.
3. Lặp lại để tinh chỉnh kế hoạch, tối ưu hóa mức độ hài lòng của khách hàng.

#### Mã Python

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Giải thích mã

1. **Khởi tạo (phương thức `__init__`)**: Lớp `TravelAgent` được khởi tạo với một danh sách các điểm đến tiềm năng, mỗi điểm đến có các thuộc tính như tên, chi phí và loại hoạt động.

2. **Khởi tạo kế hoạch (phương thức `bootstrap_plan`)**: Phương thức này tạo kế hoạch du lịch ban đầu dựa trên sở thích và ngân sách của khách hàng. Phương thức lặp qua danh sách điểm đến và thêm những điểm phù hợp với sở thích của khách hàng cũng như nằm trong ngân sách vào kế hoạch.

3. **Đối chiếu sở thích (phương thức `match_preferences`)**: Phương thức này kiểm tra xem một điểm đến có phù hợp với sở thích của khách hàng hay không.

4. **Lặp kế hoạch (phương thức `iterate_plan`)**: Phương thức này tinh chỉnh kế hoạch ban đầu bằng cách thử thay thế từng điểm đến trong kế hoạch bằng một lựa chọn phù hợp hơn, dựa trên sở thích và giới hạn ngân sách của khách hàng.

5. **Tính chi phí (phương thức `calculate_cost`)**: Phương thức này tính tổng chi phí của kế hoạch hiện tại, bao gồm cả một điểm đến mới có thể được thêm vào.

#### Ví dụ sử dụng

- **Kế hoạch ban đầu**: Đại lý du lịch tạo kế hoạch ban đầu dựa trên sở thích tham quan và ngân sách 2000 đô la của khách hàng.
- **Kế hoạch được tinh chỉnh**: Đại lý du lịch lặp kế hoạch, tối ưu hóa theo sở thích và ngân sách của khách hàng.

Bằng cách khởi tạo kế hoạch với một mục tiêu rõ ràng (ví dụ: tối đa hóa sự hài lòng của khách hàng) và lặp lại để tinh chỉnh kế hoạch, đại lý du lịch có thể tạo lịch trình du lịch được cá nhân hóa và tối ưu hóa cho khách hàng. Cách tiếp cận này đảm bảo kế hoạch du lịch phù hợp với sở thích và ngân sách của khách hàng ngay từ đầu, đồng thời được cải thiện qua mỗi lần lặp.

### Tận dụng LLM để xếp hạng lại và chấm điểm

Các Mô hình Ngôn ngữ Lớn (LLM) có thể được dùng để xếp hạng lại và chấm điểm bằng cách đánh giá mức độ liên quan và chất lượng của tài liệu được truy xuất hoặc câu trả lời được tạo ra. Cách thức hoạt động như sau:

**Truy xuất:** Bước truy xuất ban đầu lấy một tập hợp tài liệu hoặc câu trả lời ứng viên dựa trên truy vấn.

**Xếp hạng lại:** LLM đánh giá các ứng viên này và xếp hạng lại dựa trên mức độ liên quan và chất lượng. Bước này đảm bảo thông tin phù hợp và chất lượng cao nhất được hiển thị trước.

**Chấm điểm:** LLM gán điểm cho từng ứng viên, thể hiện mức độ liên quan và chất lượng của chúng. Điều này giúp chọn ra câu trả lời hoặc tài liệu phù hợp nhất cho người dùng.

Bằng cách tận dụng LLM để xếp hạng lại và chấm điểm, hệ thống có thể cung cấp thông tin chính xác và phù hợp với ngữ cảnh hơn, cải thiện trải nghiệm tổng thể của người dùng.

Dưới đây là ví dụ về cách đại lý du lịch có thể dùng Mô hình Ngôn ngữ Lớn (LLM) để xếp hạng lại và chấm điểm các điểm đến dựa trên sở thích của người dùng bằng Python:

#### Tình huống - Du lịch dựa trên sở thích

Một đại lý du lịch muốn đề xuất những điểm đến du lịch tốt nhất cho khách hàng dựa trên sở thích của họ. LLM sẽ giúp xếp hạng lại và chấm điểm các điểm đến để đảm bảo những lựa chọn phù hợp nhất được giới thiệu.

#### Các bước:

1. Thu thập sở thích của người dùng.
2. Truy xuất danh sách các điểm đến du lịch tiềm năng.
3. Dùng LLM để xếp hạng lại và chấm điểm các điểm đến dựa trên sở thích của người dùng.

Dưới đây là cách bạn có thể cập nhật ví dụ trước đó để dùng Azure OpenAI Services:

#### Yêu cầu

1. Bạn cần có gói đăng ký Azure.
2. Tạo tài nguyên Azure OpenAI và lấy khóa API.

#### Mã Python ví dụ

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Giải thích mã - Bộ chọn sở thích

1. **Khởi tạo**: Lớp `TravelAgent` được khởi tạo với danh sách các điểm đến du lịch tiềm năng, mỗi điểm đến có các thuộc tính như tên và mô tả.

2. **Lấy đề xuất (phương thức `get_recommendations`)**: Phương thức này tạo lời nhắc cho dịch vụ Azure OpenAI dựa trên sở thích của người dùng và gửi yêu cầu HTTP POST đến API Azure OpenAI để lấy danh sách điểm đến đã được xếp hạng lại và chấm điểm.

3. **Tạo lời nhắc (phương thức `generate_prompt`)**: Phương thức này xây dựng lời nhắc cho Azure OpenAI, bao gồm sở thích của người dùng và danh sách điểm đến. Lời nhắc hướng dẫn mô hình xếp hạng lại và chấm điểm các điểm đến dựa trên những sở thích đã cung cấp.

4. **Lời gọi API**: Thư viện `requests` được dùng để gửi yêu cầu HTTP POST đến điểm cuối API Azure OpenAI. Phản hồi chứa danh sách điểm đến đã được xếp hạng lại và chấm điểm.

5. **Ví dụ sử dụng**: Đại lý du lịch thu thập sở thích của người dùng (ví dụ: quan tâm đến việc tham quan và văn hóa đa dạng) rồi dùng dịch vụ Azure OpenAI để nhận đề xuất các điểm đến đã được xếp hạng lại và chấm điểm.

Hãy nhớ thay `your_azure_openai_api_key` bằng khóa API Azure OpenAI thực tế của bạn và `https://your-endpoint.com/...` bằng URL điểm cuối thực tế của bản triển khai Azure OpenAI.

Bằng cách tận dụng LLM để xếp hạng lại và chấm điểm, đại lý du lịch có thể cung cấp cho khách hàng các đề xuất du lịch phù hợp với từng người và liên quan hơn, nâng cao trải nghiệm tổng thể của họ.

### RAG: Kỹ thuật tạo lời nhắc hay công cụ

Sinh tăng cường truy xuất (RAG) có thể vừa là một kỹ thuật tạo lời nhắc, vừa là một công cụ trong quá trình phát triển tác tử AI. Hiểu được sự khác biệt giữa hai cách dùng này có thể giúp bạn tận dụng RAG hiệu quả hơn trong các dự án của mình.

#### RAG như một kỹ thuật tạo lời nhắc

**Là gì?**

- Với vai trò là một kỹ thuật tạo lời nhắc, RAG liên quan đến việc xây dựng các truy vấn hoặc lời nhắc cụ thể để hướng dẫn quá trình truy xuất thông tin phù hợp từ kho dữ liệu lớn hoặc cơ sở dữ liệu. Thông tin này sau đó được dùng để tạo câu trả lời hoặc hành động.

**Cách thức hoạt động:**

1. **Xây dựng lời nhắc**: Tạo lời nhắc hoặc truy vấn có cấu trúc tốt dựa trên nhiệm vụ cần thực hiện hoặc nội dung người dùng nhập.
2. **Truy xuất thông tin**: Dùng lời nhắc để tìm kiếm dữ liệu liên quan từ cơ sở tri thức hoặc tập dữ liệu có sẵn.
3. **Tạo câu trả lời**: Kết hợp thông tin đã truy xuất với các mô hình AI tạo sinh để tạo ra câu trả lời toàn diện và mạch lạc.

**Ví dụ về đại lý du lịch**:

- Nội dung người dùng nhập: "Tôi muốn tham quan các viện bảo tàng ở Paris."
- Lời nhắc: "Tìm các viện bảo tàng hàng đầu ở Paris."
- Thông tin đã truy xuất: Chi tiết về Bảo tàng Louvre, Musée d'Orsay, v.v.
- Câu trả lời được tạo: "Dưới đây là một số viện bảo tàng hàng đầu ở Paris: Bảo tàng Louvre, Musée d'Orsay và Centre Pompidou."

#### RAG như một công cụ

**Là gì?**

- Với vai trò là một công cụ, RAG là một hệ thống tích hợp tự động hóa quá trình truy xuất và tạo nội dung, giúp nhà phát triển dễ dàng triển khai các chức năng AI phức tạp mà không cần tự tạo lời nhắc cho từng truy vấn.

**Cách thức hoạt động:**

1. **Tích hợp**: Nhúng RAG vào kiến trúc của tác tử AI, cho phép hệ thống tự động xử lý các tác vụ truy xuất và tạo nội dung.
2. **Tự động hóa**: Công cụ quản lý toàn bộ quy trình, từ lúc nhận nội dung người dùng nhập cho đến khi tạo câu trả lời cuối cùng, mà không cần lời nhắc cụ thể cho từng bước.
3. **Hiệu quả**: Nâng cao hiệu suất của tác tử bằng cách tinh giản quy trình truy xuất và tạo nội dung, giúp phản hồi nhanh và chính xác hơn.

**Ví dụ về đại lý du lịch**:

- Nội dung người dùng nhập: "Tôi muốn tham quan các viện bảo tàng ở Paris."
- Công cụ RAG: Tự động truy xuất thông tin về các viện bảo tàng và tạo câu trả lời.
- Câu trả lời được tạo: "Dưới đây là một số viện bảo tàng hàng đầu ở Paris: Bảo tàng Louvre, Musée d'Orsay và Centre Pompidou."

### So sánh

| Khía cạnh              | Kỹ thuật tạo lời nhắc                                      | Công cụ                                               |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Thủ công so với tự động**| Tự tạo lời nhắc cho từng truy vấn.               | Tự động hóa quy trình truy xuất và tạo nội dung.       |
| **Mức độ kiểm soát**            | Kiểm soát quy trình truy xuất tốt hơn.             | Tinh giản và tự động hóa quy trình truy xuất và tạo nội dung.|
| **Tính linh hoạt**        | Cho phép tùy chỉnh lời nhắc theo nhu cầu cụ thể.      | Hiệu quả hơn khi triển khai trên quy mô lớn.       |
| **Độ phức tạp**         | Cần xây dựng và điều chỉnh lời nhắc.                  | Dễ tích hợp hơn vào kiến trúc của tác tử AI. |

### Ví dụ thực tế

**Ví dụ về kỹ thuật tạo lời nhắc:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Ví dụ về công cụ:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### Đánh giá mức độ phù hợp

Đánh giá mức độ phù hợp là một khía cạnh quan trọng trong hiệu suất của tác tử AI. Việc này đảm bảo thông tin mà tác tử truy xuất và tạo ra là phù hợp, chính xác và hữu ích với người dùng. Hãy cùng tìm hiểu cách đánh giá mức độ phù hợp ở các tác tử AI, bao gồm ví dụ thực tế và kỹ thuật.

#### Các khái niệm chính trong đánh giá mức độ phù hợp

1. **Nhận biết ngữ cảnh**:
   - Tác tử phải hiểu ngữ cảnh truy vấn của người dùng để truy xuất và tạo thông tin phù hợp.
   - Ví dụ: Nếu người dùng hỏi "nhà hàng tốt nhất ở Paris", tác tử nên xem xét sở thích của người dùng, chẳng hạn như loại ẩm thực và ngân sách.

2. **Độ chính xác**:
   - Thông tin do tác tử cung cấp cần chính xác về mặt thực tế và được cập nhật.
   - Ví dụ: Đề xuất những nhà hàng hiện đang mở cửa và có đánh giá tốt thay vì các lựa chọn đã lỗi thời hoặc đóng cửa.

3. **Ý định của người dùng**:
   - Tác tử nên suy luận ý định đằng sau truy vấn của người dùng để cung cấp thông tin phù hợp nhất.
   - Ví dụ: Nếu người dùng hỏi về "khách sạn giá cả phải chăng", tác tử nên ưu tiên các lựa chọn tiết kiệm.

4. **Vòng lặp phản hồi**:
   - Việc liên tục thu thập và phân tích phản hồi của người dùng giúp tác tử tinh chỉnh quy trình đánh giá mức độ phù hợp.
   - Ví dụ: Tích hợp xếp hạng và phản hồi của người dùng về các đề xuất trước đây để cải thiện câu trả lời trong tương lai.

#### Các kỹ thuật thực tế để đánh giá mức độ phù hợp

1. **Chấm điểm mức độ liên quan**:
   - Gán điểm mức độ liên quan cho mỗi mục được truy xuất dựa trên mức độ phù hợp với truy vấn và sở thích của người dùng.
   - Ví dụ:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Lọc và xếp hạng**:
   - Loại bỏ các mục không liên quan và xếp hạng những mục còn lại dựa trên điểm mức độ liên quan.
   - Ví dụ:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Xử lý ngôn ngữ tự nhiên (NLP)**:
   - Dùng các kỹ thuật NLP để hiểu truy vấn của người dùng và truy xuất thông tin liên quan.
   - Ví dụ:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Tích hợp phản hồi của người dùng**:
   - Thu thập phản hồi của người dùng về các đề xuất đã cung cấp và dùng phản hồi đó để điều chỉnh những lần đánh giá mức độ liên quan sau này.
   - Ví dụ:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Ví dụ: Đánh giá mức độ phù hợp trong đại lý du lịch

Dưới đây là ví dụ thực tế về cách Đại lý Du lịch có thể đánh giá mức độ phù hợp của các đề xuất du lịch:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Tìm kiếm dựa trên ý định

Tìm kiếm dựa trên ý định là việc hiểu và diễn giải mục đích hoặc mục tiêu tiềm ẩn đằng sau truy vấn của người dùng để truy xuất và tạo ra thông tin hữu ích và phù hợp nhất. Cách tiếp cận này vượt xa việc chỉ đơn giản đối chiếu từ khóa, tập trung vào việc nắm bắt nhu cầu và ngữ cảnh thực sự của người dùng.

#### Các khái niệm chính trong tìm kiếm dựa trên ý định

1. **Hiểu ý định của người dùng**:
   - Ý định của người dùng có thể được chia thành ba loại chính: tìm kiếm thông tin, điều hướng và giao dịch.
     - **Ý định tìm kiếm thông tin**: Người dùng muốn tìm thông tin về một chủ đề (ví dụ: "Những viện bảo tàng tốt nhất ở Paris là gì?").
     - **Ý định điều hướng**: Người dùng muốn truy cập một trang web hoặc trang cụ thể (ví dụ: "Trang web chính thức của Bảo tàng Louvre").
     - **Ý định giao dịch**: Người dùng muốn thực hiện một giao dịch, chẳng hạn như đặt vé máy bay hoặc mua hàng (ví dụ: "Đặt vé máy bay đến Paris").

2. **Nhận biết ngữ cảnh**:
   - Phân tích ngữ cảnh truy vấn của người dùng giúp xác định chính xác ý định của họ. Việc này bao gồm xem xét các tương tác trước đây, sở thích của người dùng và các chi tiết cụ thể trong truy vấn hiện tại.

3. **Xử lý ngôn ngữ tự nhiên (NLP)**:
   - Các kỹ thuật NLP được sử dụng để hiểu và diễn giải những truy vấn bằng ngôn ngữ tự nhiên do người dùng cung cấp. Việc này bao gồm các tác vụ như nhận dạng thực thể, phân tích cảm xúc và phân tích cú pháp truy vấn.

4. **Cá nhân hóa**:
   - Cá nhân hóa kết quả tìm kiếm dựa trên lịch sử, sở thích và phản hồi của người dùng giúp tăng mức độ phù hợp của thông tin được truy xuất.

#### Ví dụ thực tế: Tìm kiếm dựa trên ý định trong đại lý du lịch

Hãy lấy Đại lý Du lịch làm ví dụ để xem cách triển khai tìm kiếm dựa trên ý định.

1. **Thu thập tùy chọn của người dùng**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Hiểu ý định của người dùng**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Nhận thức ngữ cảnh**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Tìm kiếm và cá nhân hóa kết quả**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Ví dụ sử dụng**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Tạo mã dưới dạng công cụ

Các tác nhân tạo mã sử dụng mô hình AI để viết và thực thi mã, giải quyết các vấn đề phức tạp và tự động hóa tác vụ.

### Tác nhân tạo mã

Các tác nhân tạo mã sử dụng mô hình AI tạo sinh để viết và thực thi mã. Những tác nhân này có thể giải quyết các vấn đề phức tạp, tự động hóa tác vụ và cung cấp thông tin chuyên sâu có giá trị bằng cách tạo và chạy mã bằng nhiều ngôn ngữ lập trình khác nhau.

#### Ứng dụng thực tiễn

1. **Tạo mã tự động**: Tạo các đoạn mã cho những tác vụ cụ thể, chẳng hạn như phân tích dữ liệu, thu thập dữ liệu trên web hoặc học máy.
2. **SQL dưới dạng RAG**: Sử dụng truy vấn SQL để truy xuất và thao tác dữ liệu từ cơ sở dữ liệu.
3. **Giải quyết vấn đề**: Tạo và thực thi mã để giải quyết các vấn đề cụ thể, chẳng hạn như tối ưu hóa thuật toán hoặc phân tích dữ liệu.

#### Ví dụ: Tác nhân tạo mã dùng để phân tích dữ liệu

Hãy tưởng tượng bạn đang thiết kế một tác nhân tạo mã. Sau đây là cách tác nhân này có thể hoạt động:

1. **Tác vụ**: Phân tích tập dữ liệu để xác định xu hướng và quy luật.
2. **Các bước**:
   - Tải tập dữ liệu vào công cụ phân tích dữ liệu.
   - Tạo truy vấn SQL để lọc và tổng hợp dữ liệu.
   - Thực thi các truy vấn và truy xuất kết quả.
   - Sử dụng kết quả để tạo hình ảnh trực quan và thông tin chuyên sâu.
3. **Tài nguyên cần thiết**: Quyền truy cập tập dữ liệu, công cụ phân tích dữ liệu và khả năng sử dụng SQL.
4. **Kinh nghiệm**: Sử dụng kết quả phân tích trước đây để cải thiện độ chính xác và mức độ phù hợp của các phân tích trong tương lai.

### Ví dụ: Tác nhân tạo mã dành cho đại lý du lịch

Trong ví dụ này, chúng ta sẽ thiết kế một tác nhân tạo mã có tên Travel Agent để hỗ trợ người dùng lập kế hoạch du lịch bằng cách tạo và thực thi mã. Tác nhân này có thể xử lý các tác vụ như tìm lựa chọn du lịch, lọc kết quả và lập lịch trình bằng AI tạo sinh.

#### Tổng quan về tác nhân tạo mã

1. **Thu thập tùy chọn của người dùng**: Thu thập thông tin đầu vào của người dùng, chẳng hạn như điểm đến, ngày đi, ngân sách và sở thích.
2. **Tạo mã để tìm nạp dữ liệu**: Tạo các đoạn mã để truy xuất dữ liệu về chuyến bay, khách sạn và điểm tham quan.
3. **Thực thi mã đã tạo**: Chạy mã đã tạo để tìm nạp thông tin theo thời gian thực.
4. **Tạo lịch trình**: Tổng hợp dữ liệu đã tìm nạp thành kế hoạch du lịch được cá nhân hóa.
5. **Điều chỉnh dựa trên phản hồi**: Nhận phản hồi của người dùng và tạo lại mã nếu cần để tinh chỉnh kết quả.

#### Triển khai từng bước

1. **Thu thập tùy chọn của người dùng**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Tạo mã để tìm nạp dữ liệu**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Thực thi mã đã tạo**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Tạo lịch trình**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Điều chỉnh dựa trên phản hồi**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Tận dụng nhận thức về môi trường và khả năng suy luận

Dựa trên lược đồ của bảng, việc tạo truy vấn thực sự có thể được cải thiện bằng cách tận dụng nhận thức về môi trường và khả năng suy luận.

Sau đây là ví dụ về cách thực hiện:

1. **Hiểu lược đồ**: Hệ thống sẽ hiểu lược đồ của bảng và sử dụng thông tin này làm cơ sở cho việc tạo truy vấn.
2. **Điều chỉnh dựa trên phản hồi**: Hệ thống sẽ điều chỉnh tùy chọn của người dùng dựa trên phản hồi và suy luận về những trường nào trong lược đồ cần được cập nhật.
3. **Tạo và thực thi truy vấn**: Hệ thống sẽ tạo và thực thi truy vấn để tìm nạp dữ liệu chuyến bay và khách sạn đã cập nhật dựa trên các tùy chọn mới.

Dưới đây là ví dụ mã Python đã cập nhật, tích hợp các khái niệm này:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Giải thích - Đặt chỗ dựa trên phản hồi

1. **Nhận biết lược đồ**: Từ điển `schema` xác định cách điều chỉnh tùy chọn dựa trên phản hồi. Từ điển này bao gồm các trường như `favorites` và `avoid`, cùng với các điều chỉnh tương ứng.
2. **Điều chỉnh tùy chọn (phương thức `adjust_based_on_feedback`)**: Phương thức này điều chỉnh tùy chọn dựa trên phản hồi của người dùng và lược đồ.
3. **Điều chỉnh dựa trên môi trường (phương thức `adjust_based_on_environment`)**: Phương thức này tùy chỉnh các điều chỉnh dựa trên lược đồ và phản hồi.
4. **Tạo và thực thi truy vấn**: Hệ thống tạo mã để tìm nạp dữ liệu chuyến bay và khách sạn đã cập nhật dựa trên các tùy chọn đã điều chỉnh, đồng thời mô phỏng việc thực thi các truy vấn này.
5. **Tạo lịch trình**: Hệ thống tạo lịch trình đã cập nhật dựa trên dữ liệu mới về chuyến bay, khách sạn và điểm tham quan.

Bằng cách giúp hệ thống nhận biết môi trường và suy luận dựa trên lược đồ, hệ thống có thể tạo ra các truy vấn chính xác và phù hợp hơn, từ đó đưa ra đề xuất du lịch tốt hơn và mang lại trải nghiệm cá nhân hóa hơn cho người dùng.

### Sử dụng SQL như một kỹ thuật Tạo sinh tăng cường truy xuất (RAG)

SQL (Ngôn ngữ truy vấn có cấu trúc) là công cụ mạnh mẽ để tương tác với cơ sở dữ liệu. Khi được sử dụng như một phần của phương pháp Tạo sinh tăng cường truy xuất (RAG), SQL có thể truy xuất dữ liệu phù hợp từ cơ sở dữ liệu để cung cấp thông tin làm cơ sở cho việc tạo phản hồi hoặc hành động trong các tác nhân AI. Hãy cùng tìm hiểu cách sử dụng SQL như một kỹ thuật RAG trong bối cảnh của Travel Agent.

#### Các khái niệm chính

1. **Tương tác với cơ sở dữ liệu**:
   - SQL được sử dụng để truy vấn cơ sở dữ liệu, truy xuất thông tin phù hợp và thao tác dữ liệu.
   - Ví dụ: Tìm nạp thông tin chi tiết về chuyến bay, thông tin khách sạn và điểm tham quan từ cơ sở dữ liệu du lịch.

2. **Tích hợp với RAG**:
   - Truy vấn SQL được tạo dựa trên thông tin đầu vào và tùy chọn của người dùng.
   - Sau đó, dữ liệu truy xuất được dùng để tạo đề xuất hoặc hành động được cá nhân hóa.

3. **Tạo truy vấn động**:
   - Tác nhân AI tạo truy vấn SQL động dựa trên ngữ cảnh và nhu cầu của người dùng.
   - Ví dụ: Tùy chỉnh truy vấn SQL để lọc kết quả dựa trên ngân sách, ngày đi và sở thích.

#### Ứng dụng

- **Tạo mã tự động**: Tạo các đoạn mã cho những tác vụ cụ thể.
- **SQL dưới dạng RAG**: Sử dụng truy vấn SQL để thao tác dữ liệu.
- **Giải quyết vấn đề**: Tạo và thực thi mã để giải quyết vấn đề.

**Ví dụ**:
Một tác nhân phân tích dữ liệu:

1. **Tác vụ**: Phân tích tập dữ liệu để tìm xu hướng.
2. **Các bước**:
   - Tải tập dữ liệu.
   - Tạo truy vấn SQL để lọc dữ liệu.
   - Thực thi truy vấn và truy xuất kết quả.
   - Tạo hình ảnh trực quan và thông tin chuyên sâu.
3. **Tài nguyên**: Quyền truy cập tập dữ liệu, khả năng sử dụng SQL.
4. **Kinh nghiệm**: Sử dụng kết quả trước đây để cải thiện các phân tích trong tương lai.

#### Ví dụ thực tiễn: Sử dụng SQL trong Travel Agent

1. **Thu thập tùy chọn của người dùng**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Tạo truy vấn SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Thực thi truy vấn SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Tạo đề xuất**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Ví dụ truy vấn SQL

1. **Truy vấn chuyến bay**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Truy vấn khách sạn**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Truy vấn điểm tham quan**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Bằng cách tận dụng SQL như một phần của kỹ thuật Tạo sinh tăng cường truy xuất (RAG), các tác nhân AI như Travel Agent có thể truy xuất và sử dụng dữ liệu phù hợp một cách linh hoạt để đưa ra các đề xuất chính xác và được cá nhân hóa.

### Ví dụ về siêu nhận thức

Để minh họa cách triển khai siêu nhận thức, hãy tạo một tác nhân đơn giản *tự suy ngẫm về quá trình ra quyết định của mình* trong khi giải quyết một vấn đề. Trong ví dụ này, chúng ta sẽ xây dựng một hệ thống mà tác nhân cố gắng tối ưu hóa lựa chọn khách sạn, sau đó đánh giá quá trình suy luận của chính mình và điều chỉnh chiến lược khi mắc lỗi hoặc đưa ra lựa chọn chưa tối ưu.

Chúng ta sẽ mô phỏng điều này bằng một ví dụ cơ bản, trong đó tác nhân chọn khách sạn dựa trên sự kết hợp giữa giá cả và chất lượng, nhưng sẽ “suy ngẫm” về các quyết định của mình và điều chỉnh cho phù hợp.

#### Cách minh họa này thể hiện siêu nhận thức:

1. **Quyết định ban đầu**: Tác nhân sẽ chọn khách sạn rẻ nhất mà không hiểu ảnh hưởng của chất lượng.
2. **Suy ngẫm và đánh giá**: Sau lựa chọn ban đầu, tác nhân sẽ dùng phản hồi của người dùng để kiểm tra xem khách sạn có phải là lựa chọn “tệ” hay không. Nếu phát hiện chất lượng khách sạn quá thấp, tác nhân sẽ suy ngẫm về quá trình suy luận của mình.
3. **Điều chỉnh chiến lược**: Dựa trên sự suy ngẫm, tác nhân điều chỉnh chiến lược, chuyển từ “rẻ nhất” sang “chất lượng cao nhất”, qua đó cải thiện quá trình ra quyết định trong những lần lặp tiếp theo.

Sau đây là một ví dụ:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Khả năng siêu nhận thức của tác nhân

Điểm mấu chốt ở đây là khả năng của tác nhân trong việc:
- Đánh giá các lựa chọn trước đây và quá trình ra quyết định của mình.
- Điều chỉnh chiến lược dựa trên sự suy ngẫm đó, tức là thực hành siêu nhận thức.

Đây là một hình thức siêu nhận thức đơn giản, trong đó hệ thống có khả năng điều chỉnh quá trình suy luận dựa trên phản hồi nội bộ.

### Kết luận

Siêu nhận thức là một công cụ mạnh mẽ có thể cải thiện đáng kể năng lực của các tác nhân AI. Bằng cách tích hợp các quy trình siêu nhận thức, bạn có thể thiết kế các tác nhân thông minh, linh hoạt và hiệu quả hơn. Hãy sử dụng các tài nguyên bổ sung để khám phá sâu hơn thế giới siêu nhận thức đầy hấp dẫn trong các tác nhân AI.

### Bạn còn câu hỏi nào về mẫu thiết kế siêu nhận thức không?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ hỗ trợ và nhận giải đáp cho các câu hỏi về Tác nhân AI.

## Bài học trước

[Mẫu thiết kế đa tác nhân](../08-multi-agent/README.md)

## Bài học tiếp theo

[Tác nhân AI trong môi trường sản xuất](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->