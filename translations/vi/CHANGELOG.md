# Nhật ký thay đổi

Mọi thay đổi đáng chú ý đối với khóa học **AI Agents for Beginners** đều được ghi lại trong tệp này.

## [Đã phát hành] — 2026-12-07

### Đã thêm

- **Hướng dẫn đăng nhập Azure bằng tài khoản cá nhân** trong [Thiết lập khóa học](./00-course-setup/README.md), bao gồm chọn tenant, tùy chọn ghim tenant, truy cập dự án Foundry, xác minh thiết lập và khắc phục sự cố xác thực.
- **Các ví dụ có thể chạy về prompt agent và Copilot harness của Foundry** trong Bài học 02, cùng với hướng dẫn so sánh prompt agent, hosted agent và các loại agent khác của Microsoft.
- **Các phần phụ thuộc A2A từ xa tùy chọn** trong [Bài học 11](./11-agentic-protocols/README.md), được tách khỏi cài đặt khóa học mặc định vì notebook quy trình làm việc minh họa sự cộng tác trong cùng tiến trình.
- **Đã sửa ví dụ du lịch đồng thời của Bài học 08** để planner hoạt động độc lập, mỗi câu trả lời được truyền theo luồng đều được gắn nhãn bằng ID executor, đồng thời hướng dẫn khớp với đồ thị fan-out của notebook và giải thích khi nào nên dùng một phần phụ thuộc tuần tự.

### Đã thay đổi

- **Làm mới phần tổng quan khóa học và hướng dẫn học tập** trong README chính và [Hướng dẫn học tập](./STUDY_GUIDE.md), làm rõ các lộ trình Foundry, Azure OpenAI trực tiếp và nhà cung cấp cục bộ, đồng thời liên kết đến các điều kiện tiên quyết của bài học.
- **Chuẩn hóa xác thực cho các notebook Python Agent Framework dùng Foundry** bằng thông tin xác thực Azure CLI, hỗ trợ tùy chọn chỉ định tenant và các bước kiểm tra trước có thể thực hiện. Không bao gồm thiết lập Azure trực tiếp hay thông tin xác thực.
- **Cập nhật các phiên bản ghim phụ thuộc SDK mặc định** và ghi lại riêng adapter A2A tùy chọn cùng SDK trong `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Chuyển máy chủ MCP của Bài học 11 sang API MCP SDK 2.x `MCPServer`**, làm mới client trực tiếp cho `streamable_http_client` và cô lập nhóm phụ thuộc MCP 1.x của bản demo Chainlit. Mẫu giao thức minh họa tiến trình và yêu cầu cung cấp thông tin mà không dùng các thông báo lấy mẫu hoặc ghi nhật ký do máy chủ khởi tạo đã lỗi thời.
- **Đã sửa hướng dẫn cấp quyền cho smoke test** để dùng Foundry Agent Consumer cho danh tính workload thay vì vai trò Foundry User của nhà phát triển.

### Xác thực và hạn chế

- Các nhóm phụ thuộc hiện tại ở thư mục gốc và nhóm phụ thuộc Chainlit được cô lập đã phân giải thành công với `pip install --dry-run`; các chỉ mục gói đã phát hành xác nhận các phiên bản Agent Framework, Azure và MCP được ghim là mới nhất.
- Sáu bài kiểm thử kho sự kiện MCP đã vượt qua. Một lần chạy tích hợp loopback trên MCP SDK 2.3.0 đã liệt kê các công cụ, chấp nhận yêu cầu cung cấp thông tin, chạy cả ba công cụ máy chủ và nhận callback tiến trình; đồ thị du lịch đồng thời cũng đã vượt qua trên Agent Framework Core 1.26.0 bằng các agent kiểm thử cục bộ.
- Các lần xác thực trực tiếp trước đó bao gồm mười notebook Python Agent Framework cốt lõi cùng các ví dụ prompt-agent và harness của Bài học 02, với năm bài kiểm thử xác thực tập trung đã vượt qua. Các lần này diễn ra trước đợt làm mới phụ thuộc hiện tại và không chứng minh rằng mọi notebook đều chạy được với các phiên bản ghim hiện tại.
- Cặp gói A2A tùy chọn đã vượt qua kiểm tra phụ thuộc và tạo client cục bộ. Khả năng tương tác A2A từ xa chưa được kiểm thử.
- Đăng nhập bằng tài khoản cá nhân, thực thi Foundry được lưu trữ, chạy notebook có Azure hỗ trợ, quy trình kết nối Bing của Bài học 08 và triển khai agent được lưu trữ chưa được kiểm thử trực tiếp; quy trình của Bài học 08 đã được chạy thử với các agent kiểm thử cục bộ.
- Không thêm thiết lập dự án trực tiếp hay thông tin xác thực, và không thay đổi các tệp bản dịch.

## [Đã phát hành] — 2026-12-02

### Đã thêm

- **Tổng quan về các loại agent của Microsoft** trong [Bài học 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): bảng so sánh các agent khai báo/tùy chỉnh công cụ của Microsoft 365 Copilot và prompt agent, voice-based prompt agent, hosted agent của Microsoft Foundry; hướng dẫn runtime Microsoft Copilot harness (bản xem trước); hướng dẫn lựa chọn và ba câu hỏi kiểm tra kiến thức.
- **Các liên kết chéo** từ [Bài học 01](./01-intro-to-ai-agents/README.md), [Bài học 14](./14-microsoft-agent-framework/README.md) và [Bài học 16](./16-deploying-scalable-agents/README.md), cùng các liên kết đến kỹ thuật ngữ cảnh và bộ nhớ trong Bài học 12 và 13.

### Đã thay đổi

- **Hướng dẫn dịch vụ trong Bài học 02** hiện sử dụng Microsoft Foundry Agent Service (trước đây là Azure AI Agent Service), bỏ tuyên bố chung rằng dịch vụ đang ở giai đoạn xem trước công khai, phân biệt ngăn xếp V2 của khóa học với các ví dụ SDK thread/run cũ và liên kết đến tài liệu hiện hành.
- **Hướng dẫn lưu trữ trong Bài học 16** hiện phân biệt việc tự quản lý điều phối trong hosted agent với điều phối do Foundry quản lý trong prompt agent. Không khuyến nghị dùng bản xem trước Microsoft Copilot harness cho workload production.
- **Các chỉnh sửa dựa trên nguồn hiện hành** gồm Work IQ Dev Tools là lộ trình pro-code được khuyến nghị cho các tình huống agent khai báo của Microsoft 365 được hỗ trợ, cùng tùy chọn của Copilot Studio để tạo agent dùng harness từ một agent dùng harness tiêu chuẩn.

### Ghi chú và hạn chế đã biết

- Foundry declarative workflows (bản xem trước) đã ngừng hoạt động vào **1 December 2026**; phần tổng quan dẫn đến hướng dẫn điều phối dựa trên mã của Microsoft Agent Framework và hướng dẫn di trú.
- Đã kiểm tra nguồn vào **2 December 2026**. Các mẫu mã, notebook, phụ thuộc và CI không thay đổi. Bản dịch và hình ảnh đã dịch sẽ do Co-op Translator xử lý sau khi hợp nhất.

## [Đã phát hành] — 2026-07-14

Bản phát hành này chuyển khóa học khỏi hai mô hình mới bị đánh dấu lỗi thời, di chuyển các notebook Bài học còn lại sang API Microsoft Agent Framework ổn định và xác thực các notebook Python với một bản triển khai Microsoft Foundry trực tiếp.

### Đã thay đổi

- **Chuyển khỏi các mô hình lỗi thời (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Cả `gpt-4.1` và `gpt-4.1-mini` hiện đều lỗi thời (ngày ngừng hỗ trợ được công bố là **14 October 2026**). Đã thay mọi tham chiếu trong khóa học (tài liệu, `.env.example`, notebook và mẫu Python/.NET) bằng `gpt-5-mini` không bị đánh dấu lỗi thời. Ví dụ định tuyến mô hình của Bài học 16 giữ lại sự tương phản giữa mô hình nhỏ/lớn bằng `gpt-5-nano` (nhỏ) và `gpt-5-mini` (lớn). Các tệp bên thứ ba được đưa vào nguyên trạng ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), nội dung lịch sử về GitHub Models và ghi chú về khả năng của kỹ năng `azure-openai-to-responses` được cố ý giữ nguyên.
- **Notebook chuyển giao của Bài học 14 đã được di chuyển sang API ổn định.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) hiện dùng `agent_framework.orchestrations.HandoffBuilder` với `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, luồng dựa trên `event.type` và `FoundryChatClient` (thay thế các ký hiệu `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` trước phiên bản 1.0 đã bị loại bỏ).
- **Notebook human-in-the-loop của Bài học 14 đã được di chuyển sang API ổn định.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) hiện tạm dừng bằng `ctx.request_info(...)` + `@response_handler` (thay thế `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` đã bị loại bỏ), tạo bằng `WorkflowBuilder(start_executor=..., output_executors=[...])`, điều khiển đầu ra có cấu trúc thông qua `default_options={"response_format": ...}` và dùng câu trả lời theo kịch bản để notebook chạy không cần giám sát (không có `input()` chặn).
- **Cấu hình môi trường** ([.env.example](../../.env.example)): đổi tên các bản triển khai mô hình thành `gpt-5-mini`; thêm `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (định tuyến của Bài học 16) và `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` trước đây còn thiếu (browser-use của Bài học 15).
- **Các phần phụ thuộc** ([requirements.txt](../../requirements.txt)): ghim `agent-framework`, `agent-framework-foundry` và `agent-framework-openai` ở phiên bản `~=1.10.0` để tạo một bộ nhất quán, đã được xác thực (1.11.0 có các thay đổi đột phá thử nghiệm đối với những bề mặt API mà các bài học này sử dụng).

### Ghi chú và hạn chế đã biết

- **Đã xác thực với Microsoft Foundry trực tiếp.** Các notebook Python được thực thi ở chế độ không giao diện bằng `nbconvert` trên một dự án Microsoft Foundry sử dụng `gpt-5-mini` (và `gpt-5-nano` cho định tuyến của Bài học 16). Hãy triển khai các mô hình tương đương không bị đánh dấu lỗi thời trong dự án của riêng bạn; notebook đọc tên bản triển khai từ `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Một số bài học vẫn cần thêm tài nguyên.** Bài học 05 cần Azure AI Search; quy trình Bing-grounding của Bài học 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) cần một kết nối Bing và các công cụ được lưu trữ của Microsoft Foundry Agent Service; Bài học 13 (Cognee) và Bài học 17 (Foundry Local) cần runtime riêng.

## [Đã phát hành] — 2026-07-13

Bản phát hành này bổ sung hai bài học mới hoàn thiện lộ trình triển khai — mở rộng agent lên Microsoft Foundry và thu gọn xuống một máy trạm duy nhất — cùng với quy trình smoke test, điều hướng khóa học được làm mới, các kỹ năng mới cho người học và nhận diện thương hiệu được cập nhật.

### Đã thêm

- **Bài học 16 — Triển khai agent có khả năng mở rộng với Microsoft Foundry.** Bài học mới [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) và notebook có thể chạy [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) xây dựng một agent hỗ trợ khách hàng production (công cụ, RAG, bộ nhớ, định tuyến mô hình, bộ nhớ đệm phản hồi, phê duyệt của con người, cổng đánh giá và theo dõi OpenTelemetry), kèm sơ đồ Mermaid về phát triển/triển khai/runtime, phần kiểm tra kiến thức, bài tập và thử thách.
- **Bài học 17 — Tạo agent AI cục bộ với Foundry Local và Qwen.** Bài học mới [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) và notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) xây dựng một trợ lý kỹ thuật chạy hoàn toàn trên thiết bị (gọi hàm Qwen qua Foundry Local, công cụ tệp được sandbox, RAG cục bộ với Chroma, MCP cục bộ tùy chọn), kèm sơ đồ chỉ dùng cục bộ / RAG cục bộ / gọi công cụ, phần kiểm tra kiến thức, bài tập và thử thách.
- **Quy trình smoke test.** Quy trình [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) mới [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) cùng các danh mục riêng cho từng bài học trong [tests/](./tests/README.md) dành cho agent có thể triển khai trong Bài học 01, 04, 05 và 16, kèm README chỉ mục liên kết từng danh mục với bài học và tên agent được lưu trữ tương ứng. Bài học 16 có thêm phần "Xác thực agent đã triển khai bằng smoke test"; Bài học 01/04/05 có thêm liên kết tùy chọn đến smoke test.
- **Kỹ năng dành cho người học.** Các Agent Skills mới trong `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (tổng hợp hướng dẫn của Bài học 16 và 17) và [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (cách xác thực các mẫu notebook với thiết lập Microsoft Foundry / Azure OpenAI trực tiếp).
- **Trình chạy xác thực notebook.** Tệp [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) mới thực thi mọi notebook Python ở chế độ không giao diện bằng `nbconvert` và in ra ma trận PASS/FAIL (cùng với `results.json`). Trình chạy tự phát hiện thư mục gốc repo và Python, mặc định loại trừ các notebook không thuộc khóa học (`.venv`, `site-packages`, `translations`, tài nguyên mẫu kỹ năng) và các notebook `.NET`, đồng thời hỗ trợ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` và `-Python`.
- **Điều hướng khóa học.** Đã thêm liên kết đến bài học Trước/Tiếp theo cho Bài học 11–15 (trước đây còn thiếu) để toàn bộ khóa học được liên kết theo cả hai chiều từ 00 → 18.
- **Ảnh thu nhỏ mới.** Ảnh thu nhỏ cho Bài học 16 và 17, cùng ảnh mạng xã hội của kho lưu trữ được làm mới [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (hiện quảng bá hai bài học mới và URL `aka.ms/ai-agents-beginners`).
- **Các phần phụ thuộc** ([requirements.txt](../../requirements.txt)): đã thêm `foundry-local-sdk` và `chromadb` cho Bài học 17.

### Đã thay đổi

- **Bảng bài học trong [README.md](./README.md) chính:** Bài học 16 và 17 hiện liên kết đến nội dung của chúng (trước đây ghi "Sắp ra mắt"); ảnh kho lưu trữ được nâng lên phiên bản `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: đã thêm Bài học 16 và 17 vào hướng dẫn theo từng bài học và các lộ trình học tập, cùng phần "Xác thực agent đã triển khai bằng smoke test".
- **[AGENTS.md](./AGENTS.md)**: đã cập nhật số lượng/mô tả bài học (00–18), thêm phần xác thực bằng smoke test và thêm các ví dụ đặt tên mẫu cho Bài học 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Bài học trước" hiện trỏ đến Bài học 17 (trước đây là Bài học 15), hoàn tất chuỗi liên kết.
- **Chuẩn hóa tham chiếu đến các mô hình không bị ngừng hỗ trợ.** Đã thay thế tất cả tham chiếu đến `gpt-4o` / `gpt-4o-mini` trong toàn bộ khóa học (tài liệu, `.env.example`, Python/sổ tay và mẫu .NET) bằng `gpt-4.1-mini` — `gpt-4o` (mọi phiên bản) sẽ ngừng hoạt động vào năm 2026. Ví dụ định tuyến mô hình trong Bài 16 vẫn giữ phép đối chiếu nhỏ/lớn bằng cách dùng `gpt-4.1-mini` (nhỏ) và `gpt-4.1` (lớn). Các sổ tay Python hiện chọn mô hình từ biến môi trường (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) thay vì mã hóa cứng tên mô hình.

### Ghi chú và hạn chế đã biết

- **Cấp quyền kiểm thử nhanh.** Cấu hình các bí mật Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) và gán cho danh tính khối lượng công việc vai trò **Foundry Agent Consumer** trên từng tác tử đích, hoặc ở phạm vi dự án khi kiểm thử nhiều tác tử. Danh tính của quy trình không cần vai trò **Foundry User** của nhà phát triển. Xem [tests/README.md](./tests/README.md).
- **Bài 17 chỉ chạy cục bộ.** Bài này không có điểm cuối Foundry Responses nên hành động kiểm thử nhanh không áp dụng; hãy xác thực bằng cách chạy sổ tay trên máy trạm của bạn.

## [Released] — 2026-07-06

Bản phát hành này chuyển khóa học sang **Azure OpenAI Responses API**, chuẩn hóa tên sản phẩm thành **Microsoft Foundry** và **Microsoft Agent Framework (MAF)**, ngừng sử dụng GitHub Models, cập nhật phiên bản SDK và bổ sung nội dung mới về mô hình cục bộ cũng như lưu trữ các framework khác trên Foundry.

### Đã thêm

- **Kỹ năng chuyển đổi** — Đã cài đặt [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (từ [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) vào `.agents/skills/`, bao gồm các tài liệu tham khảo và tập lệnh quét.
- **Foundry Local (chạy mô hình trên thiết bị)** — Mục mới "Nhà cung cấp thay thế: Foundry Local" trong [00-course-setup/README.md](./00-course-setup/README.md) đề cập đến việc cài đặt (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`và kết nối `FoundryLocalManager` với Microsoft Agent Framework thông qua `OpenAIChatClient`.
- **Lưu trữ LangChain / các tác tử LangGraph trên Microsoft Foundry** — Mục mới trong [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) cùng một mẫu có thể chạy [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) sử dụng `langchain-azure-ai[hosting]` và `ResponsesHostServer` (giao thức `/responses` này), dựa trên [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Mục mới "Ví dụ thực tế: Microsoft Project Opal" trong [15-browser-use/README.md](./15-browser-use/README.md) giới thiệu Opal như một tác tử sử dụng máy tính cho doanh nghiệp và liên hệ nó với các khái niệm của khóa học (con người tham gia vào quy trình, độ tin cậy/bảo mật, lập kế hoạch, Skills).
- **Mẫu Python thứ hai của Bài 02** — Đã thêm [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (xem "Đã thay đổi" — chuyển đổi từ sổ tay Semantic Kernel trước đây) và liên kết đến tệp này trong README của bài học.
- **Mô hình và nhà cung cấp** mục được thêm vào [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Đã thay đổi

- **Chat Completions → Responses API (Python).** Các mẫu gọi trực tiếp mô hình đã được chuyển từ Chat Completions sang Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), sử dụng ứng dụng khách `OpenAI` với điểm cuối Azure OpenAI `/openai/v1/` ổn định (không có `api_version`). Các mẫu bị ảnh hưởng bao gồm:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — toàn bộ phần hướng dẫn gọi hàm (lược đồ công cụ được làm phẳng theo định dạng Responses, kết quả công cụ được trả về dưới dạng `function_call_output`, `max_output_tokens`, v.v.).
- **GitHub Models → Azure OpenAI.** GitHub Models đã bị ngừng hỗ trợ (ngừng hoạt động vào **tháng 7 năm 2026**) và không hỗ trợ Responses API. Mọi luồng mã GitHub Models đã được chuyển sang Azure OpenAI / Microsoft Foundry trong các mẫu Python và .NET:
  - Python: Các sổ tay quy trình của Bài 08 (`01`–`03`), Bài 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + tài liệu đi kèm `.md` và các sổ tay quy trình dotNET của Bài 08/`.md` (`01`–`03`) hiện sử dụng `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` với `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Tệp trước đây `02-semantic-kernel.ipynb` đã được viết lại để sử dụng Microsoft Agent Framework với Azure OpenAI (Responses API) và đổi tên thành `02-python-agent-framework-azure-openai.ipynb`.
- **Chuẩn hóa theo `FoundryChatClient` + `as_agent`.** Mã trong README và sổ tay có tham chiếu đến `AzureAIProjectAgentProvider` đã được chuẩn hóa theo mẫu chuẩn được sử dụng trong Bài 01 và các mẫu của chính framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` với `provider.as_agent(...)`. Đã cập nhật trong README và sổ tay của Bài 02–14 (ví dụ: bộ nhớ của Bài 13, tất cả sổ tay Bài 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Tên sản phẩm.** Đã đổi tên trong toàn bộ nội dung tiếng Anh:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Không thay đổi: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" và tên các biến môi trường.)
- **Phụ thuộc** ([requirements.txt](../../requirements.txt)):
  - Đã cố định phiên bản `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Đã cố định phiên bản `openai>=1.108.1` (phiên bản tối thiểu cho Responses API).
  - Đã xóa `azure-ai-inference` (chỉ được dùng bởi các mẫu GitHub Models đã chuyển đổi).
- **Cấu hình môi trường** ([.env.example](../../.env.example)): đã xóa các biến GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); đã thêm `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, và biến tùy chọn `AZURE_OPENAI_API_KEY`; đã cập nhật tên thành Microsoft Foundry.
- **Tài liệu** — Đã cập nhật [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), và [STUDY_GUIDE.md](./STUDY_GUIDE.md) theo các thay đổi trên (biến môi trường thiết lập, đoạn mã xác minh, hướng dẫn về nhà cung cấp, tên gọi).

### Đã xóa

- Các bước thiết lập GitHub Models và biến môi trường khỏi tài liệu thiết lập (được thay thế bằng Azure OpenAI / Microsoft Foundry).

### Bảo mật / Quyền riêng tư (dọn dẹp trước khi chia sẻ công khai)

- Đã xóa đầu ra thực thi của sổ tay Jupyter làm lộ **ID gói đăng ký Azure**, tên nhóm tài nguyên / tên tài nguyên và ID kết nối Bing thực, cùng **đường dẫn tệp cục bộ và tên người dùng của nhà phát triển**, trong:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Đã xác minh không còn khóa API, token, ID gói đăng ký hay đường dẫn cá nhân trong nội dung tiếng Anh được theo dõi (các tham chiếu đến `GITHUB_TOKEN` còn lại là token GitHub Actions trong các quy trình và PAT của máy chủ GitHub MCP trong phần thiết lập Bài 11 — cả hai đều hợp lệ và không liên quan đến GitHub Models).

### Ghi chú và hạn chế đã biết

- **Chưa chạy/biên dịch.** Đây là các mẫu giáo dục đã được cập nhật để đảm bảo tính chính xác của API/tên gọi; chúng chưa được chạy với tài nguyên Azure thực và các mẫu .NET chưa được biên dịch trong môi trường này. Hãy xác thực với bản triển khai Microsoft Foundry / Azure OpenAI của riêng bạn.
- **Bản triển khai mô hình phải hỗ trợ Responses API.** Sử dụng bản triển khai như `gpt-4.1-mini`, `gpt-4.1`, hoặc một mô hình `gpt-5.x` . Các mô hình cũ hơn hỗ trợ chức năng cốt lõi của Responses nhưng không hỗ trợ mọi tính năng.
- **Phiên bản agent-framework.** Các mẫu hướng tới MAF mới nhất (`>=1.10.0`). Lệnh gọi tạo tác tử chuẩn là `client.as_agent(...)`; các API đã được xác thực theo tài liệu được công bố và bản dựng đã cài đặt của framework. Nếu bạn cố định một phiên bản khác, hãy kiểm tra tính khả dụng của phương thức (`as_agent` so với `create_agent`).
- **Sổ tay quy trình 04 của Bài 08** cố ý giữ `AzureAIAgentClient` (từ `agent-framework-azure-ai`) vì sổ tay này sử dụng các công cụ do Microsoft Foundry Agent Service lưu trữ (đối chiếu với Bing, trình thông dịch mã); sổ tay này đã dựa trên Responses.
- **.NET bản triển khai mặc định.** Trước đây, hai mẫu quy trình dotNET của Bài 08 mã hóa cứng một mô hình cụ thể; giờ đây chúng mặc định dùng `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Nếu một mẫu dựa vào đầu vào đa phương thức/hình ảnh, hãy đặt `AZURE_OPENAI_DEPLOYMENT` thành một mô hình phù hợp.
- **Foundry Local** cung cấp điểm cuối **Chat Completions** tương thích với OpenAI và dành cho phát triển cục bộ; hãy dùng Azure OpenAI / Microsoft Foundry để có đầy đủ tính năng của Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->