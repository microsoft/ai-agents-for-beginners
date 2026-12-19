# Nhật ký thay đổi

Mọi thay đổi đáng chú ý đối với **AI Agents for Beginners** được ghi lại trong tệp này.

## [Released] — 2026-12-07

### Đã thêm

- **Hướng dẫn đăng nhập Azure bằng tài khoản cá nhân** trong [Thiết lập khóa học](./00-course-setup/README.md), bao gồm chọn tenant, tùy chọn cố định tenant, truy cập dự án Foundry, xác minh thiết lập và khắc phục sự cố xác thực.
- **Ví dụ có thể chạy về prompt agent của Foundry và harness của Copilot** trong Bài học 02, cùng với hướng dẫn so sánh prompt agent, hosted agent và các loại agent khác của Microsoft.
- **Các phần phụ thuộc A2A từ xa tùy chọn** trong [Bài học 11](./11-agentic-protocols/README.md), được tách khỏi cài đặt khóa học mặc định vì sổ tay quy trình làm việc minh họa hoạt động cộng tác trong cùng tiến trình.
- **Đã sửa ví dụ du lịch đồng thời trong Bài học 08** để planner hoạt động độc lập, mỗi câu trả lời được truyền trực tuyến được gắn nhãn bằng ID executor, đồng thời hướng dẫn khớp với đồ thị fan-out trong sổ tay và giải thích khi nào nên dùng phần phụ thuộc tuần tự.

### Đã thay đổi

- **Làm mới tổng quan khóa học và hướng dẫn học tập** trong README chính và [Hướng dẫn học tập](./STUDY_GUIDE.md), làm rõ các lộ trình Foundry, Azure OpenAI trực tiếp và nhà cung cấp cục bộ, đồng thời liên kết đến các điều kiện tiên quyết của bài học.
- **Chuẩn hóa xác thực cho các sổ tay Python Agent Framework sử dụng Foundry** bằng thông tin xác thực Azure CLI, có tùy chọn chỉ định tenant và các bước kiểm tra trước hữu ích. Không bao gồm cài đặt Azure trực tiếp hoặc thông tin xác thực.
- **Cập nhật các phiên bản ghim mặc định của SDK** và ghi lại riêng bộ chuyển đổi A2A tùy chọn cùng SDK trong `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Chuyển máy chủ MCP của Bài học 11 sang MCP SDK 2.x `MCPServer` API**, làm mới client trực tiếp để dùng `streamable_http_client`, đồng thời tách riêng bộ phần phụ thuộc MCP 1.x của bản demo Chainlit. Mẫu giao thức minh họa tiến trình và yêu cầu cung cấp thông tin mà không dùng các thông báo lấy mẫu hoặc ghi nhật ký do máy chủ khởi tạo đã lỗi thời.
- **Đã sửa hướng dẫn cấp quyền cho kiểm tra khói** để dùng Foundry Agent Consumer cho danh tính khối lượng công việc thay vì vai trò Foundry User của nhà phát triển.

### Xác thực và giới hạn

- Các bộ phần phụ thuộc gốc và Chainlit được cô lập hiện tại đã phân giải thành công bằng `pip install --dry-run`; các chỉ mục gói đã xuất bản xác nhận phiên bản Agent Framework, Azure và MCP được ghim là mới nhất.
- Sáu bài kiểm tra kho sự kiện MCP đã đạt. Lần chạy tích hợp loopback trên MCP SDK 2.3.0 đã liệt kê các công cụ, chấp nhận yêu cầu cung cấp thông tin, chạy cả ba công cụ máy chủ và nhận các lệnh gọi lại tiến trình; đồ thị du lịch đồng thời cũng đạt trên Agent Framework Core 1.26.0 khi dùng các agent kiểm thử cục bộ.
- Lần xác thực trực tiếp trước đó đã bao quát mười sổ tay Python Agent Framework cốt lõi cùng các ví dụ prompt agent và harness của Bài học 02, với năm bài kiểm tra xác thực chuyên biệt đạt yêu cầu. Lần xác thực đó có trước đợt làm mới phần phụ thuộc hiện tại và không xác nhận rằng mọi sổ tay đều chạy được với các phiên bản được ghim hiện nay.
- Cặp gói A2A tùy chọn đã vượt qua kiểm tra phần phụ thuộc và khởi tạo client cục bộ. Chưa kiểm tra khả năng tương tác A2A từ xa.
- Chưa kiểm thử trực tiếp việc đăng nhập bằng tài khoản cá nhân, thực thi Foundry được lưu trữ, chạy sổ tay dựa trên Azure, quy trình kết nối Bing của Bài học 08 và triển khai hosted agent; quy trình của Bài học 08 đã được thử nghiệm bằng các agent kiểm thử cục bộ.
- Không thêm cài đặt dự án trực tiếp hoặc thông tin xác thực, và không thay đổi các tệp bản dịch.

## [Released] — 2026-12-02

### Đã thêm

- **Tổng quan về các loại agent của Microsoft** trong [Bài học 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): các bảng so sánh declarative agent của Microsoft 365 Copilot/custom engine agent và prompt agent, voice-based prompt agent cùng hosted agent của Microsoft Foundry; harness của Microsoft Copilot (bản xem trước) hướng dẫn về môi trường chạy; hướng dẫn lựa chọn và ba câu hỏi kiểm tra kiến thức.
- **Liên kết chéo** từ [Bài học 01](./01-intro-to-ai-agents/README.md), [Bài học 14](./14-microsoft-agent-framework/README.md), và [Bài học 16](./16-deploying-scalable-agents/README.md), cùng các liên kết đến kỹ thuật ngữ cảnh và bộ nhớ trong Bài học 12 và 13.

### Đã thay đổi

- **Hướng dẫn dịch vụ trong Bài học 02** giờ sử dụng Microsoft Foundry Agent Service (trước đây là Azure AI Agent Service), bỏ tuyên bố chung rằng dịch vụ đang ở giai đoạn xem trước công khai, phân biệt ngăn xếp V2 của khóa học với các ví dụ SDK thread/run đời cũ và liên kết đến tài liệu hiện hành.
- **Hướng dẫn lưu trữ trong Bài học 16** giờ phân biệt việc tự quản lý điều phối trong hosted agent với điều phối do Foundry quản lý trong prompt agent. Không khuyến nghị dùng bản xem trước harness của Microsoft Copilot cho khối lượng công việc sản xuất.
- **Các nội dung chỉnh sửa theo nguồn hiện hành** bao gồm Work IQ Dev Tools là lộ trình pro-code được khuyến nghị cho các tình huống declarative agent của Microsoft 365 được hỗ trợ và tùy chọn của Copilot Studio để tạo agent dùng harness từ agent tiêu chuẩn.

### Ghi chú và giới hạn đã biết

- Quy trình làm việc declarative của Foundry (bản xem trước) đã ngừng hoạt động vào **ngày 1 tháng 12 năm 2026**; phần tổng quan chuyển sang hướng dẫn về điều phối dựa trên mã bằng Microsoft Agent Framework và di trú.
- Các nguồn được kiểm tra vào **ngày 2 tháng 12 năm 2026**. Mẫu mã, sổ tay, phần phụ thuộc và CI không thay đổi. Sau khi hợp nhất, Co-op Translator sẽ xử lý các bản dịch và hình ảnh đã dịch.

## [Released] — 2026-07-14

Bản phát hành này chuyển khóa học khỏi hai mô hình mới bị đánh dấu ngừng sử dụng, di trú các sổ tay Bài học còn lại sang API Microsoft Agent Framework ổn định và xác thực các sổ tay Python với một bản triển khai Microsoft Foundry trực tiếp.

### Đã thay đổi

- **Chuyển khỏi các mô hình đã bị đánh dấu ngừng sử dụng (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Cả hai mô hình `gpt-4.1` và `gpt-4.1-mini` hiện đã bị đánh dấu ngừng sử dụng (ngày ngừng hoạt động được công bố **14 tháng 10 năm 2026**). Đã thay thế mọi tham chiếu trong khóa học (tài liệu, `.env.example`, sổ tay Python/sổ tay và mẫu .NET) bằng mô hình không bị đánh dấu ngừng sử dụng `gpt-5-mini`. Ví dụ định tuyến mô hình của Bài học 16 vẫn giữ sự tương phản nhỏ/lớn bằng cách dùng `gpt-5-nano` (nhỏ) và `gpt-5-mini` (lớn). Các tệp bên thứ ba được đưa vào nguyên trạng ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), văn bản GitHub Models lịch sử và `azure-openai-to-responses` ghi chú về khả năng của skill được giữ nguyên có chủ ý.
- **Đã di trú sổ tay bàn giao của Bài học 14 sang API ổn định.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) hiện sử dụng `agent_framework.orchestrations.HandoffBuilder` với tính năng truyền trực tuyến dựa trên `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`, và `FoundryChatClient` (thay thế các `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` ký hiệu trước phiên bản 1.0 đã bị loại bỏ).
- **Đã di trú sổ tay human-in-the-loop của Bài học 14 sang API ổn định.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) hiện tạm dừng thông qua `ctx.request_info(...)` + `@response_handler` (thay thế `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), dựng bản dựng bằng `WorkflowBuilder(start_executor=..., output_executors=[...])`, xử lý đầu ra có cấu trúc thông qua `default_options={"response_format": ...}`, và dùng câu trả lời được viết sẵn để sổ tay chạy mà không cần giám sát (không chặn `input()`).
- **Cấu hình môi trường** ([.env.example](../../.env.example)): đổi tên các bản triển khai mô hình thành `gpt-5-mini`; thêm `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (định tuyến của Bài học 16) và phần còn thiếu trước đây của `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Bài học 15 browser-use).
- **Phần phụ thuộc** ([requirements.txt](../../requirements.txt)): ghim phiên bản `agent-framework`, `agent-framework-foundry`, và `agent-framework-openai` thành `~=1.10.0` để tạo thành một bộ nhất quán đã được xác thực (1.11.0 phát hành các thay đổi đột phá mang tính thử nghiệm đối với những bề mặt API mà các bài học này sử dụng).

### Ghi chú và giới hạn đã biết

- **Đã xác thực với Microsoft Foundry trực tiếp.** Các sổ tay Python được chạy ở chế độ không giao diện bằng `nbconvert` trên một dự án Microsoft Foundry, sử dụng `gpt-5-mini` (và `gpt-5-nano` cho định tuyến trong Bài học 16). Hãy triển khai các mô hình tương đương không bị đánh dấu ngừng sử dụng trong dự án của riêng bạn; sổ tay đọc tên bản triển khai từ `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Một số bài học vẫn cần thêm tài nguyên.** Bài học 05 cần Azure AI Search; quy trình Bing grounding của Bài học 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) cần kết nối Bing và các công cụ được lưu trữ của Microsoft Foundry Agent Service; Bài học 13 (Cognee) và Bài học 17 (Foundry Local) cần môi trường chạy riêng.

## [Released] — 2026-07-13

Bản phát hành này bổ sung hai bài học mới hoàn tất lộ trình triển khai — mở rộng quy mô agent lên Microsoft Foundry và thu gọn xuống một máy trạm duy nhất — cùng với quy trình kiểm tra khói, điều hướng khóa học được làm mới, kỹ năng mới cho người học và nhận diện thương hiệu được cập nhật.

### Đã thêm

- **Bài học 16 — Triển khai agent có khả năng mở rộng bằng Microsoft Foundry.** Bài học mới [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) và sổ tay có thể chạy [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) xây dựng agent hỗ trợ khách hàng dùng trong môi trường sản xuất (công cụ, RAG, bộ nhớ, định tuyến mô hình, bộ nhớ đệm phản hồi, phê duyệt của con người, cổng đánh giá và theo dõi OpenTelemetry), cùng các sơ đồ Mermaid về môi trường phát triển/triển khai/môi trường chạy, bài kiểm tra kiến thức, bài tập và thử thách.
- **Bài học 17 — Tạo agent AI cục bộ với Foundry Local và Qwen.** Bài học mới [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) và sổ tay [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) xây dựng trợ lý kỹ thuật chạy hoàn toàn trên thiết bị (gọi hàm Qwen qua Foundry Local, công cụ tệp trong môi trường cô lập, RAG cục bộ với Chroma, MCP cục bộ tùy chọn), cùng các sơ đồ chỉ dùng cục bộ về / RAG cục bộ / gọi công cụ, bài kiểm tra kiến thức, bài tập và thử thách.
- **Quy trình kiểm tra khói.** Mới [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) quy trình làm việc [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) cùng các danh mục theo từng bài học trong [tests/](./tests/README.md) dành cho các agent có thể triển khai trong Bài học 01, 04, 05 và 16, cùng README chỉ mục ánh xạ từng danh mục với bài học và tên hosted agent. Bài học 16 có thêm mục "Xác thực agent đã triển khai bằng kiểm tra khói"; Bài học 01/04/và 05 có thêm liên kết tùy chọn đến kiểm tra khói.
- **Kỹ năng cho người học.** Các Agent Skill mới trong `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (đóng gói hướng dẫn ở Bài học 16 và 17), và [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (cách xác thực các mẫu sổ tay với Microsoft Foundry trực tiếp / thiết lập Azure OpenAI).
- **Trình chạy xác thực sổ tay.** Mới [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) chạy mọi sổ tay Python ở chế độ không giao diện bằng `nbconvert` và in ma trận ĐẠT/KHÔNG ĐẠT (cùng với `results.json`). Tự động phát hiện thư mục gốc của kho lưu trữ và Python, loại trừ các sổ tay không thuộc khóa học (`.venv`, `site-packages`, `translations`, tài nguyên mẫu skill) và `.NET` sổ tay theo mặc định, đồng thời hỗ trợ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, và `-Python`.
- **Điều hướng khóa học.** Đã thêm liên kết Bài trước/Bài tiếp theo cho Bài học 11–15 (trước đây bị thiếu) để toàn bộ khóa học được liên kết theo chuỗi 00 → 18 theo cả hai chiều.
- **Hình thu nhỏ mới.** Hình thu nhỏ cho Bài học 16 và 17, cùng hình ảnh mạng xã hội của kho lưu trữ được làm mới [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (hiện quảng bá hai bài học mới và `aka.ms/ai-agents-beginners` URL).
- **Phần phụ thuộc** ([requirements.txt](../../requirements.txt)): đã thêm `foundry-local-sdk` và `chromadb` cho Bài học 17.

### Đã thay đổi

- **README [.md chính](./README.md)** bảng bài học: Bài học 16 và 17 hiện liên kết đến nội dung của chúng (trước đây là "Sắp ra mắt"); hình ảnh kho lưu trữ được nâng lên phiên bản `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: đã thêm Bài học 16 và 17 vào hướng dẫn theo từng bài học và các lộ trình học tập, cùng mục "Xác thực agent đã triển khai bằng kiểm tra khói".
- **[AGENTS.md](./AGENTS.md)**: đã cập nhật số lượng bài học/mô tả (00–18), thêm mục xác thực bằng kiểm tra khói và thêm ví dụ đặt tên mẫu của Bài học 16/và 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Bài học trước" hiện trỏ đến Bài học 17 (trước đây là Bài học 15), hoàn tất chuỗi liên kết.
- **Chuẩn hóa các tham chiếu mô hình để dùng những mô hình không bị khai tử.** Đã thay thế tất cả `gpt-4o` / `gpt-4o-mini` tham chiếu trong toàn khóa học (tài liệu, `.env.example`, sổ tay và mẫu Python/cho .NET) bằng `gpt-4.1-mini` — `gpt-4o` (tất cả phiên bản) sẽ ngừng hoạt động vào năm 2026. Ví dụ định tuyến mô hình trong Bài 16 vẫn giữ một đối chiếu nhỏ/với đối chiếu lớn bằng cách dùng `gpt-4.1-mini` (mô hình nhỏ) và `gpt-4.1` (mô hình lớn). Các sổ tay Python hiện chọn mô hình từ biến môi trường (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) thay vì ghi cứng tên mô hình.

### Ghi chú và hạn chế đã biết

- **Kiểm tra nhanh việc cấp quyền.** Cấu hình các bí mật Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) và gán danh tính khối lượng công việc **Foundry Agent Consumer** cho từng tác tử đích hoặc ở phạm vi dự án khi kiểm tra nhiều tác tử. Danh tính quy trình làm việc không cần vai trò **Foundry User** . Xem [README.md của các bài kiểm tra/README.md](./tests/README.md).
- **Bài 17 chỉ chạy cục bộ.** Bài này không có điểm cuối Foundry Responses, vì vậy tác vụ kiểm tra nhanh không áp dụng; hãy xác thực bằng cách chạy sổ tay trên máy trạm của bạn.

## [Released] — 2026-07-06

Bản phát hành này chuyển khóa học sang **Azure OpenAI Responses API**, chuẩn hóa tên sản phẩm thành **Microsoft Foundry** và **Microsoft Agent Framework (MAF)**, ngừng GitHub Models, cập nhật phiên bản SDK và bổ sung nội dung mới về mô hình cục bộ cũng như lưu trữ các framework khác trên Foundry.

### Đã bổ sung

- **Kỹ năng di chuyển** — Đã cài đặt [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (từ [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) trong `.agents/skills/`, bao gồm các tài liệu tham khảo và tập lệnh quét.
- **Foundry Local (chạy mô hình trên thiết bị)** — Phần "Nhà cung cấp thay thế: Foundry Local" mới trong [README.md của 00-course-setup/README.md](./00-course-setup/README.md) bao gồm hướng dẫn cài đặt (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`và kết nối `FoundryLocalManager` với Microsoft Agent Framework thông qua `OpenAIChatClient`.
- **Lưu trữ LangChain / các tác tử LangGraph trên Microsoft Foundry** — Phần mới trong [README.md của 14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) cùng một mẫu có thể chạy được [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) sử dụng `langchain-azure-ai[hosting]` và `ResponsesHostServer` (giao thức `/responses` của), dựa trên [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Phần "Ví dụ thực tế: Microsoft Project Opal" mới trong [README.md của 15-browser-use/README.md](./15-browser-use/README.md) giới thiệu Opal như một tác tử sử dụng máy tính dành cho doanh nghiệp và liên hệ với các khái niệm trong khóa học (có con người tham gia vào quy trình, độ tin cậy/bảo mật, lập kế hoạch, Skills).
- **Mẫu Python thứ hai cho Bài 02** — Đã thêm [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (xem mục "Đã thay đổi" — được chuyển đổi từ sổ tay Semantic Kernel trước đây) và liên kết trong README của bài học.
- **Mô hình và Nhà cung cấp** đã thêm vào phần [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Đã thay đổi

- **Chat Completions → Responses API (Python).** Các mẫu gọi trực tiếp mô hình đã được chuyển từ Chat Completions sang Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), sử dụng `OpenAI` máy khách với điểm cuối Azure OpenAI ổn định `/openai/v1/` endpoint (không dùng `api_version`). Các mẫu bị ảnh hưởng gồm:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — hướng dẫn đầy đủ về gọi hàm (lược đồ công cụ được chuyển phẳng sang định dạng Responses, kết quả công cụ được trả về dưới dạng `function_call_output`, `max_output_tokens`, v.v.).
- **GitHub Models → Azure OpenAI.** GitHub Models đã bị khai tử (và sẽ ngừng hoạt động vào **tháng 7 năm 2026**) và không hỗ trợ Responses API. Tất cả đường dẫn mã GitHub Models đã được chuyển sang Azure OpenAI / Microsoft Foundry trong các mẫu Python và .NET:
  - Python: sổ tay quy trình làm việc Bài 08 (`01`–`03`), Bài 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` và tài liệu đi kèm `.md` cùng các sổ tay quy trình làm việc dotNET của Bài 08/`.md` (`01`–`03`) hiện sử dụng `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` với `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Mẫu trước đây dùng `02-semantic-kernel.ipynb` đã được viết lại để dùng Microsoft Agent Framework với Azure OpenAI (Responses API) và đổi tên thành `02-python-agent-framework-azure-openai.ipynb`.
- **Chuẩn hóa theo `FoundryChatClient` + `as_agent`.** README và mã trong sổ tay có tham chiếu đến `AzureAIProjectAgentProvider` đã được chuẩn hóa theo mẫu chính tắc được dùng trong Bài 01 và các mẫu của chính framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` với `provider.as_agent(...)`. Đã cập nhật trong README và sổ tay của các Bài 02–14 (ví dụ: bộ nhớ ở Bài 13, tất cả sổ tay của Bài 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Tên sản phẩm.** Đã đổi tên trong toàn bộ nội dung tiếng Anh:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Giữ nguyên: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" và tên biến môi trường.)
- **Các phần phụ thuộc** ([requirements.txt](../../requirements.txt)):
  - Đã ghim phiên bản `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Đã ghim phiên bản `openai>=1.108.1` (tối thiểu để dùng Responses API).
  - Đã xóa `azure-ai-inference` (chỉ được dùng trong các mẫu GitHub Models đã chuyển đổi).
- **Cấu hình môi trường** ([.env.example](../../.env.example)): đã xóa các biến GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); đã thêm `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`và tùy chọn `AZURE_OPENAI_API_KEY`; đã cập nhật cách đặt tên thành Microsoft Foundry.
- **Tài liệu** — Đã cập nhật [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)và [STUDY_GUIDE.md](./STUDY_GUIDE.md) cho các nội dung trên (biến môi trường thiết lập, đoạn mã xác minh, hướng dẫn nhà cung cấp, cách đặt tên).

### Đã xóa

- các bước hướng dẫn bắt đầu và biến môi trường GitHub Models khỏi tài liệu thiết lập (được thay thế bằng Azure OpenAI / và Microsoft Foundry).

### Bảo mật / Quyền riêng tư (dọn dẹp nội dung chia sẻ công khai)

- Đã xóa đầu ra khi thực thi trong sổ tay Jupyter làm lộ **ID gói đăng ký Azure thực**, tên nhóm tài nguyên / tên tài nguyên và ID kết nối Bing, cùng với **đường dẫn tệp cục bộ và tên người dùng của nhà phát triển**, trong:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Đã xác minh không còn khóa API, mã thông báo, ID gói đăng ký hoặc đường dẫn cá nhân trong nội dung tiếng Anh được theo dõi (các `GITHUB_TOKEN` tham chiếu còn lại là mã thông báo GitHub Actions trong quy trình và PAT của máy chủ GitHub MCP trong phần thiết lập Bài 11 — cả hai đều hợp lệ và không liên quan đến GitHub Models).

### Ghi chú và hạn chế đã biết

- **Chưa thực thi/chưa biên dịch.** Đây là các mẫu hướng dẫn đã được cập nhật để đảm bảo tính chính xác của API/và tên gọi; chúng chưa được chạy với tài nguyên Azure thực tế, và các mẫu .NET chưa được biên dịch trong môi trường này. Hãy xác thực với triển khai Microsoft Foundry / Azure OpenAI của riêng bạn.
- **Triển khai mô hình phải hỗ trợ Responses API.** Hãy dùng một triển khai như `gpt-4.1-mini`, `gpt-4.1`, hoặc một `gpt-5.x` mô hình. Các mô hình cũ hỗ trợ chức năng Responses cốt lõi nhưng không hỗ trợ mọi tính năng.
- **Phiên bản agent-framework.** Các mẫu nhắm đến phiên bản MAF mới nhất (`>=1.10.0`). Lệnh tạo tác tử chính tắc là `client.as_agent(...)`; các API đã được xác thực dựa trên tài liệu đã công bố của framework và một bản dựng đã cài đặt. Nếu bạn ghim phiên bản khác, hãy xác nhận phương thức có sẵn (`as_agent` so với `create_agent`).
- **Sổ tay quy trình làm việc 04 của Bài 08** cố ý giữ nguyên `AzureAIAgentClient` (từ `agent-framework-azure-ai`) vì sổ tay này sử dụng các công cụ được lưu trữ của Microsoft Foundry Agent Service (Bing grounding, trình thông dịch mã); sổ tay này đã dùng Responses API.
- **.Triển khai mặc định của .NET.** Hai mẫu quy trình làm việc dotNET của Bài 08 trước đây ghi cứng một mô hình cụ thể; hiện chúng mặc định dùng `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Nếu một mẫu cần đầu vào/hình ảnh đa phương thức, hãy đặt `AZURE_OPENAI_DEPLOYMENT` thành một mô hình phù hợp.
- **Foundry Local** cung cấp điểm cuối tương thích với OpenAI **Chat Completions** và dành cho phát triển cục bộ; hãy dùng Azure OpenAI / Microsoft Foundry để có đầy đủ bộ tính năng của Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->