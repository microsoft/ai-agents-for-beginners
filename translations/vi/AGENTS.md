# AGENTS.md

## Tổng quan dự án

Kho lưu trữ này chứa “AI Agents for Beginners” — một khóa học toàn diện hướng dẫn mọi kiến thức cần thiết để xây dựng AI Agent. Khóa học gồm 18 bài học (được đánh số từ 00 đến 18) cục bộ/trên thiết bị và bảo mật AI agent.

**Công nghệ chính:**
- Python 3.12 trở lên
- Jupyter Notebook để học tương tác
- Các framework AI: Microsoft Agent Framework (MAF)
- Nền tảng đám mây: Microsoft Foundry và Microsoft Foundry Agent Service

**Kiến trúc:**
- Cấu trúc theo bài học (các thư mục 00-18)
- Mỗi bài học bao gồm: tài liệu README, mã mẫu (Jupyter Notebook)và hình ảnh
- Hỗ trợ nhiều ngôn ngữ thông qua hệ thống dịch tự động
- Các notebook Python trong các bài học chủ yếu sử dụng Microsoft Agent Framework cho ví dụ trên nền tảng đám mây, với các ngoại lệ dành riêng cho nhà cung cấp và môi trường chạy cục bộ

## Lệnh thiết lập

### Điều kiện tiên quyết
- Python 3.12 trở lên
- Đăng ký Azure (cho Microsoft Foundry)
- Đã cài đặt và xác thực Azure CLI (`az login`)

### Thiết lập ban đầu

1. **Sao chép hoặc tạo fork kho lưu trữ:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Tạo và kích hoạt môi trường ảo Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Cài đặt các phần phụ thuộc:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Thiết lập biến môi trường:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Các biến môi trường bắt buộc

Đối với **Microsoft Foundry** (Bắt buộc):
- `AZURE_AI_PROJECT_ENDPOINT` Endpoint dự án Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` Tên triển khai mô hình (ví dụ: gpt-5-mini)

Đối với **tích hợp tìm kiếm tùy chọn trong Bài học 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) endpoint dịch vụ
- `AZURE_SEARCH_API_KEY` Khóa truy vấn cho một chỉ mục hiện có. Notebook Python của Bài học 05 sử dụng dữ liệu trong bộ nhớ.

Xác thực: Chạy `az login` trước khi chạy notebook (sử dụng `AzureCliCredential`).

## Quy trình phát triển

### Chạy Jupyter Notebook

Mỗi bài học có nhiều notebook Jupyter dành cho các framework khác nhau:

1. **Khởi động Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Điều hướng đến thư mục bài học** (ví dụ: `01-intro-to-ai-agents/code_samples/`)

3. **Mở và chạy notebook:**
   - `*-python-agent-framework.ipynb` - Sử dụng Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Sử dụng Microsoft Agent Framework (.NET)

### Làm việc với Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Yêu cầu đăng ký Azure
- Sử dụng `FoundryChatClient` cho Responses API của dự án; `as_agent()` tạo agent trong tiến trình, không phải tài nguyên trên cổng thông tin.
- Sẵn sàng cho môi trường sản xuất với khả năng quan sát tích hợp
- Mẫu tên tệp: `*-python-agent-framework.ipynb`

## Hướng dẫn kiểm thử

Đây là kho lưu trữ giáo dục với mã ví dụ, không phải mã sản xuất có các bài kiểm thử tự động. Để xác minh thiết lập và thay đổi của bạn:

### Kiểm thử thủ công

1. **Kiểm tra môi trường Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Kiểm tra việc thực thi notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Xác minh các biến môi trường:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Chạy từng notebook riêng lẻ

Mở notebook trong Jupyter và thực thi các ô tuần tự. Mỗi notebook độc lập và bao gồm:
- Các câu lệnh import
- Tải cấu hình
- Các phần triển khai agent mẫu
- Đầu ra dự kiến trong các ô markdown

### Kiểm tra nhanh các agent đã triển khai

Đối với những bài học triển khai agent dưới dạng agent được lưu trữ trên Microsoft Foundry (01, 04, 05, 16), kho lưu trữ cung cấp các danh mục kiểm tra nhanh trong `tests/` được chạy bởi `.github/workflows/smoke-test.yml` quy trình làm việc thông qua [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) action. Đây là bước kiểm tra nhẹ sau khi triển khai (agent có thể truy cập được và làm theo các yêu cầu cơ bản trong prompt không?), bổ trợ cho quy trình đánh giá trong Bài học 10 và 16. Xem [các bài kiểm thử/README.md](./tests/README.md) để biết ánh xạ giữa danh mục kiểm thử, bài học và agent. Bài học 17 chạy cục bộ với Foundry Local và không có endpoint được lưu trữ, vì vậy hãy xác thực bằng cách chạy trực tiếp notebook của bài học.

## Quy cách mã

### Quy ước Python

- **Phiên bản Python**: 3.12+
- **Quy cách mã**: Tuân theo các quy ước Python PEP 8 tiêu chuẩn
- **Notebook**: Dùng các ô markdown rõ ràng để giải thích khái niệm
- **Các lệnh import**: Nhóm theo thư viện chuẩn, thư viện bên thứ ba và import cục bộ

### Quy ước Jupyter Notebook

- Thêm các ô markdown mô tả trước những ô mã
- Thêm ví dụ đầu ra vào notebook để tham khảo
- Dùng tên biến rõ ràng phù hợp với các khái niệm trong bài học
- Giữ thứ tự thực thi notebook tuyến tính (ô 1 → 2 → 3...)

### Tổ chức tệp

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Xây dựng và triển khai

### Xây dựng tài liệu

Kho lưu trữ này sử dụng Markdown cho tài liệu:
- Các tệp README.md trong mỗi thư mục bài học
- README.md chính ở thư mục gốc của kho lưu trữ
- Hệ thống dịch tự động thông qua GitHub Actions

### CI/Quy trình CI/CD

Nằm trong `.github/workflows/`:

1. **co-op-translator.yml** - Tự động dịch sang hơn 50 ngôn ngữ
2. **welcome-issue.yml** - Chào mừng người tạo issue mới
3. **welcome-pr.yml** - Chào mừng người đóng góp pull request mới

### Triển khai

Đây là kho lưu trữ giáo dục — không có quy trình triển khai. Người dùng có thể:
1. Tạo fork hoặc sao chép kho lưu trữ
2. Chạy notebook cục bộ hoặc trong GitHub Codespaces
3. Học bằng cách chỉnh sửa và thử nghiệm với các ví dụ

## Hướng dẫn pull request

### Trước khi gửi

1. **Kiểm thử các thay đổi của bạn:**
   - Chạy hoàn chỉnh các notebook bị ảnh hưởng
   - Xác minh tất cả ô chạy không có lỗi
   - Kiểm tra đầu ra có phù hợp không

2. **Cập nhật tài liệu:**
   - Cập nhật README.md nếu thêm khái niệm mới
   - Thêm chú thích vào notebook cho mã phức tạp
   - Đảm bảo các ô markdown giải thích mục đích

3. **Thay đổi tệp:**
   - Tránh đưa vào commit các tệp `.env` tệp (hãy dùng `.env.example`)
   - Không đưa vào commit `venv/` hoặc `__pycache__/` thư mục
   - Giữ lại đầu ra notebook khi chúng minh họa các khái niệm
   - Xóa các tệp tạm và notebook sao lưu (`*-backup.ipynb`)

### Định dạng tiêu đề PR

Dùng tiêu đề mô tả rõ ràng:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Các kiểm tra bắt buộc

- Notebook phải chạy không có lỗi
- Các tệp README phải rõ ràng và chính xác
- Tuân theo các mẫu mã hiện có trong kho lưu trữ
- Duy trì tính nhất quán với các bài học khác

## Ghi chú bổ sung

### Các vấn đề thường gặp

1. **Không khớp phiên bản Python:**
   - Đảm bảo sử dụng Python 3.12 trở lên
   - Một số gói có thể không hoạt động với phiên bản cũ hơn
   - Dùng `python3 -m venv` để chỉ định phiên bản Python một cách tường minh

2. **Biến môi trường:**
   - Luôn tạo `.env` từ `.env.example`
   - Không đưa vào commit `.env` tệp (nằm trong `.gitignore`)
   - Đăng nhập bằng `az login` để xác thực Entra ID không cần khóa

3. **Xung đột gói:**
   - Dùng môi trường ảo mới
   - Cài đặt từ `requirements.txt` thay vì cài từng gói riêng lẻ
   - Một số notebook có thể yêu cầu các gói bổ sung được đề cập trong ô markdown của chúng

4. **Các dịch vụ Azure:**
   - Các dịch vụ Azure AI yêu cầu đăng ký đang hoạt động
   - Một số tính năng chỉ khả dụng ở một số khu vực
   - Đảm bảo việc triển khai mô hình Azure OpenAI của bạn hỗ trợ Responses API

### Lộ trình học tập

Lộ trình học các bài học được đề xuất:
1. **00-course-setup** - Bắt đầu tại đây để thiết lập môi trường
2. **01-intro-to-ai-agents** - Tìm hiểu các kiến thức nền tảng về AI agent
3. **02-explore-agentic-frameworks** - Tìm hiểu các framework khác nhau
4. **03-agentic-design-patterns** - Các mẫu thiết kế cốt lõi
5. Tiếp tục lần lượt qua các bài học được đánh số

### Lựa chọn framework

Chọn framework và môi trường chạy dựa trên mục tiêu của bạn:
- **Hầu hết ví dụ Python trên nền tảng đám mây**: Microsoft Agent Framework (MAF) với `FoundryChatClient`; `as_agent()` tạo agent trong tiến trình.
- **Ngoại lệ**: Một số mẫu gọi trực tiếp Azure OpenAI, còn Bài học 17 sử dụng Foundry Local. Xem README của bài học để biết các điều kiện tiên quyết.
- **Các agent prompt phía máy chủ** yêu cầu gọi tạo phiên bản agent một cách tường minh. Lưu trữ mã framework là bước triển khai riêng; xem Bài học 02 và 16.

### Nhận trợ giúp

- Tham gia [Discord cộng đồng Microsoft Foundry](https://aka.ms/ai-agents/discord)
- Xem các tệp README của bài học để biết hướng dẫn cụ thể
- Kiểm tra [README.md chính](./README.md) để xem tổng quan khóa học
- Tham khảo [Thiết lập khóa học](./00-course-setup/README.md) để biết hướng dẫn thiết lập chi tiết

### Đóng góp

Đây là dự án giáo dục mở. Hoan nghênh mọi đóng góp:
- Cải thiện các ví dụ mã
- Sửa lỗi chính tả hoặc lỗi khác
- Thêm chú thích giúp làm rõ
- Đề xuất chủ đề bài học mới
- Dịch sang các ngôn ngữ khác

Xem [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) để biết các nhu cầu hiện tại.

## Thông tin riêng của dự án

### Hỗ trợ nhiều ngôn ngữ

Kho lưu trữ này sử dụng hệ thống dịch tự động:
- Hỗ trợ hơn 50 ngôn ngữ
- Các bản dịch trong `/translations/<lang-code>/` thư mục
- Quy trình GitHub Actions xử lý các bản cập nhật bản dịch
- Các tệp nguồn bằng tiếng Anh nằm ở thư mục gốc của kho lưu trữ

### Cấu trúc bài học

Mỗi bài học tuân theo một mẫu nhất quán:
1. Hình thu nhỏ video có liên kết
2. Nội dung bài học dạng văn bản (README.md)
3. Mẫu mã trong nhiều framework
4. Mục tiêu học tập và điều kiện tiên quyết
5. Liên kết đến tài nguyên học tập bổ sung

### Quy tắc đặt tên mẫu mã

Định dạng: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Bài học 1, MAF Python
- `14-sequential.ipynb` - Bài học 14, các mẫu nâng cao của MAF
- `16-python-agent-framework.ipynb` - Bài học 16, agent hỗ trợ khách hàng dùng trong môi trường sản xuất
- `17-local-agent-foundry-local.ipynb` - Bài học 17, agent cục bộ với Foundry Local + Qwen

### Các thư mục đặc biệt

- `translated_images/` - Hình ảnh đã bản địa hóa cho các bản dịch
- `images/` - Hình ảnh gốc cho nội dung tiếng Anh
- `.devcontainer/` - Cấu hình container phát triển VS Code
- `.github/` - Quy trình và mẫu GitHub Actions

### Các phần phụ thuộc

Các gói chính từ `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework và các tích hợp của khóa học
- `azure-ai-projects` - Dự án Microsoft Foundry và các phiên bản agent
- `azure-identity` - Xác thực Azure (AzureCliCredential)
- `azure-search-documents` - Tích hợp Azure AI Search
- `mcp[cli]` - Hỗ trợ Model Context Protocol

Các client A2A từ xa tùy chọn sử dụng `agent-framework-a2a` và `a2a-sdk`, được ghim phiên bản riêng trong `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->