---
name: microsoft-docs
description: Tra cứu tài liệu chính thức của Microsoft để tìm các khái niệm, hướng
  dẫn và ví dụ mã trên Azure, .NET, Agent Framework, Aspire, VS Code, GitHub và nhiều
  nội dung khác. Mặc định sử dụng Microsoft Learn MCP, cùng với Context7 và Aspire
  MCP cho nội dung nằm ngoài learn.microsoft.com.
---
# Microsoft Docs

Kỹ năng nghiên cứu cho hệ sinh thái công nghệ Microsoft. Bao gồm learn.microsoft.com và tài liệu nằm ngoài trang này (VS Code, GitHub, Aspire, các kho lưu trữ Agent Framework).

---

## Mặc định: Microsoft Learn MCP

Dùng các công cụ này cho **mọi nội dung trên learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows và nhiều nội dung khác. Đây là công cụ chính cho phần lớn truy vấn về tài liệu Microsoft.

| Công cụ | Mục đích |
|------|---------|
| `microsoft_docs_search` | Tìm kiếm trên learn.microsoft.com — khái niệm, hướng dẫn, bài hướng dẫn, cấu hình |
| `microsoft_code_sample_search` | Tìm các đoạn mã hoạt động trong tài liệu Learn. Truyền `language` (`python`, `csharp`, v.v.) để có kết quả tốt nhất |
| `microsoft_docs_fetch` | Lấy toàn bộ nội dung trang từ một URL cụ thể (khi trích đoạn tìm kiếm không đủ) |

Dùng `microsoft_docs_fetch` sau khi tìm kiếm khi bạn cần bài hướng dẫn đầy đủ, mọi tùy chọn cấu hình hoặc khi trích đoạn tìm kiếm bị cắt bớt.

---

## Ngoại lệ: Khi nào nên dùng công cụ khác

Các danh mục sau đây nằm **ngoài** learn.microsoft.com. Thay vào đó, hãy dùng công cụ được chỉ định.

### Aspire — Dùng Aspire MCP Server (được ưu tiên) hoặc Context7

Tài liệu Aspire nằm trên **aspire.dev**, chứ không phải Learn. Công cụ tốt nhất phụ thuộc vào phiên bản Aspire CLI của bạn:

**CLI 13.2+** (được khuyến nghị) — Máy chủ Aspire MCP có sẵn các công cụ tìm kiếm tài liệu:

| Công cụ MCP | Mô tả |
|----------|-------------|
| `list_docs` | Liệt kê toàn bộ tài liệu có sẵn trên aspire.dev |
| `search_docs` | Tìm kiếm từ vựng có trọng số trên nội dung aspire.dev |
| `get_doc` | Truy xuất một tài liệu cụ thể theo slug |

Các công cụ này có trong Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Để cập nhật: `aspire update --self --channel daily`.

**CLI 13.1** — Máy chủ MCP cung cấp chức năng tra cứu tích hợp (`list_integrations`, `get_integration_docs`) nhưng **không có** tìm kiếm tài liệu. Hãy dùng Context7 thay thế:

| ID thư viện | Dùng cho |
|---|---|
| `/microsoft/aspire.dev` | Chính — hướng dẫn, tích hợp, tài liệu tham khảo CLI, triển khai |
| `/microsoft/aspire` | Mã nguồn runtime — nội bộ API, chi tiết triển khai |
| `/communitytoolkit/aspire` | Tích hợp cộng đồng — Go, Java, Node.js, Ollama |

### VS Code — Dùng Context7

Tài liệu VS Code nằm trên **code.visualstudio.com**, chứ không phải Learn.

| ID thư viện | Dùng cho |
|---|---|
| `/websites/code_visualstudio` | Tài liệu người dùng — cài đặt, tính năng, gỡ lỗi, phát triển từ xa |
| `/websites/code_visualstudio_api` | Extension API — webview, TreeView, lệnh, điểm mở rộng |

### GitHub — Dùng Context7

Tài liệu GitHub nằm trên **docs.github.com** và **cli.github.com**.

| ID thư viện | Dùng cho |
|---|---|
| `/websites/github_en` | Actions, API, kho lưu trữ, bảo mật, quản trị, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) lệnh và cờ |

### Agent Framework — Dùng Learn MCP + Context7

Các bài hướng dẫn về Agent Framework nằm trên learn.microsoft.com (hãy dùng `microsoft_docs_search`), nhưng **kho lưu trữ GitHub** có thông tin chi tiết ở cấp API thường cập nhật hơn tài liệu đã xuất bản — đặc biệt là tài liệu tham khảo DevUI REST API, tùy chọn CLI và tích hợp .NET.

| ID thư viện | Dùng cho |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Bài hướng dẫn — hướng dẫn DevUI, theo dõi, điều phối quy trình làm việc |
| `/microsoft/agent-framework` | Chi tiết API — điểm cuối DevUI REST, cờ CLI, xác thực, .NET `AddDevUI`/`MapDevUI` |

**Mẹo về DevUI:** Truy vấn nguồn trang Learn để tìm hướng dẫn cách thực hiện, sau đó truy vấn nguồn kho lưu trữ để tìm chi tiết cụ thể ở cấp API (lược đồ điểm cuối, cấu hình proxy, mã thông báo xác thực).

---

## Thiết lập Context7

Với mọi truy vấn Context7, trước tiên hãy phân giải ID thư viện (một lần cho mỗi phiên):

1. Gọi `mcp_context7_resolve-library-id` với tên công nghệ
2. Gọi `mcp_context7_query-docs` với ID thư viện nhận được và một truy vấn cụ thể

---

## Viết truy vấn hiệu quả

Hãy nêu cụ thể — bao gồm phiên bản, mục đích và ngôn ngữ:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Thêm ngữ cảnh:
- **Phiên bản** khi cần (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Mục đích tác vụ** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Ngôn ngữ** đối với tài liệu đa ngôn ngữ (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->