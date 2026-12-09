# Thiết lập khóa học

## Giới thiệu

Bài học này sẽ hướng dẫn cách chạy các mẫu mã của khóa học.

## Tham gia cùng những người học khác và nhận trợ giúp

Trước khi bắt đầu sao chép repo, hãy tham gia [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) để được trợ giúp về thiết lập, giải đáp thắc mắc về khóa học hoặc kết nối với những người học khác.

## Sao chép hoặc tạo bản fork của repo này

Để bắt đầu, hãy sao chép hoặc tạo bản fork của GitHub Repository. Việc này sẽ tạo phiên bản tài liệu khóa học của riêng bạn để bạn có thể chạy, kiểm tra và điều chỉnh mã!

Bạn có thể thực hiện việc này bằng cách nhấp vào liên kết để <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">tạo bản fork của repo</a>

Bây giờ bạn sẽ có phiên bản fork của khóa học tại liên kết sau:

![Repo đã tạo fork](../../../translated_images/vi/forked-repo.33f27ca1901baa6a.webp)

### Sao chép nông (được khuyến nghị cho workshop / Codespaces)

  >Toàn bộ repo có thể có dung lượng lớn (~3 GB) khi tải toàn bộ lịch sử và tất cả các tệp. Nếu bạn chỉ tham gia workshop hoặc chỉ cần một vài thư mục bài học, sao chép nông (hoặc sao chép thưa) sẽ tải ít dữ liệu hơn nhiều.

#### Sao chép nông nhanh — lịch sử tối thiểu, tất cả các tệp

Thay `<your-username>` trong các lệnh bên dưới bằng URL fork của bạn (hoặc URL upstream nếu bạn muốn).

Để chỉ sao chép lịch sử commit mới nhất (tải xuống ít dữ liệu):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Để sao chép một nhánh cụ thể:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Sao chép (thưa) — blob tối thiểu + chỉ các thư mục được chọn

Cách này sử dụng partial clone và sparse-checkout (yêu cầu Git 2.25+; nên dùng Git hiện đại có hỗ trợ partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Chuyển vào thư mục repo:

```bash
cd ai-agents-for-beginners
```

Sau đó chỉ định những thư mục bạn muốn (ví dụ bên dưới minh họa hai thư mục):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Sau khi sao chép và xác minh các tệp, nếu bạn chỉ cần các tệp và muốn giải phóng dung lượng (không có lịch sử Git), hãy xóa siêu dữ liệu của repo (💀không thể hoàn tác — bạn sẽ mất toàn bộ chức năng Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Sử dụng GitHub Codespaces (được khuyến nghị để tránh tải xuống lượng dữ liệu lớn về máy)

- Tạo Codespace mới cho repo này thông qua [giao diện GitHub](https://github.com/codespaces).  

- Trong terminal của Codespace vừa tạo, chạy một trong các lệnh sao chép nông hoặc sao chép/thưa ở trên để chỉ đưa các thư mục bài học bạn cần vào không gian làm việc của Codespace.
- Tùy chọn: sau khi sao chép trong Codespaces, xóa .git để giải phóng thêm dung lượng (xem các lệnh xóa ở trên).
- Lưu ý: Nếu bạn muốn mở repo trực tiếp trong Codespaces (mà không sao chép thêm), hãy lưu ý Codespaces sẽ dựng môi trường devcontainer và có thể vẫn cấp phát nhiều tài nguyên hơn mức bạn cần.

#### Mẹo

- Luôn thay URL sao chép bằng URL fork của bạn nếu muốn chỉnh sửa/và commit.
- Nếu sau này cần thêm lịch sử hoặc tệp, bạn có thể tải chúng về hoặc điều chỉnh sparse-checkout để bao gồm các thư mục bổ sung.

## Chạy mã

Khóa học này cung cấp một loạt Jupyter Notebook để bạn thực hành xây dựng AI Agent.

Các notebook Foundry sử dụng **Microsoft Agent Framework (MAF)**. `FoundryChatClient` gửi yêu cầu đến **Responses API trên dự án Foundry của bạn**. Agent và các công cụ Python của nó chạy trong kernel; việc gọi `as_agent()` không xuất bản một agent được lưu trữ.

Các hướng dẫn bên dưới áp dụng cho các `*-python-agent-framework.ipynb` notebook. Những mẫu Python khác, bao gồm các notebook Azure OpenAI và mô hình cục bộ riêng biệt, có các điều kiện tiên quyết riêng.

## Yêu cầu

- Python 3.12+
  - **LƯU Ý**: Nếu chưa cài Python3.12, hãy cài đặt phiên bản này. Sau đó tạo venv bằng python3.12 để đảm bảo các phiên bản chính xác được cài đặt từ tệp requirements.txt.
  
    >Ví dụ

    Tạo thư mục môi trường ảo Python:

    ```bash
    python -m venv venv
    ```

    Sau đó kích hoạt môi trường venv cho:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Đối với các mẫu mã sử dụng .NET, hãy đảm bảo bạn cài đặt [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) hoặc phiên bản mới hơn. Sau đó, kiểm tra phiên bản .NET SDK đã cài đặt:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Bắt buộc để xác thực. Cài đặt từ [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Đăng ký Azure** — Cần thiết để truy cập Microsoft Foundry và Microsoft Foundry Agent Service.
- **Dự án Microsoft Foundry** — Một dự án có mô hình đã triển khai (ví dụ: `gpt-5-mini`). Xem [Bước 1](#step-1-create-a-microsoft-foundry-project) bên dưới.

Chúng tôi đã thêm một tệp `requirements.txt` ở thư mục gốc của repo này, chứa tất cả các gói Python cần thiết để chạy các mẫu mã.

Bạn có thể cài đặt chúng bằng cách chạy lệnh sau trong terminal tại thư mục gốc của repo:

```bash
pip install -r requirements.txt
```

Chúng tôi khuyên bạn nên tạo môi trường ảo Python để tránh xung đột và sự cố.

## Thiết lập VSCode

Hãy đảm bảo bạn đang sử dụng đúng phiên bản Python trong VSCode.

![hình ảnh](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Thiết lập Microsoft Foundry và Microsoft Foundry Agent Service

### Bước 1: Tạo dự án Microsoft Foundry

Bạn cần một **dự án Microsoft Foundry** có mô hình đã triển khai để chạy các notebook. Nếu bạn đã có quyền truy cập vào một dự án, hãy chuyển đến Bước 2. Nếu chưa, hãy tạo dự án trong trải nghiệm Microsoft Foundry hiện tại; không cần hub.

1. Truy cập [ai.azure.com](https://ai.azure.com) và đăng nhập bằng tài khoản Azure của bạn.
2. Chọn **Tạo dự án** và làm theo hướng dẫn để tạo dự án.
3. Trong dự án, đi đến **Build** → **Models**, chọn một mô hình được hỗ trợ và triển khai mô hình đó.

### Bước 2: Lấy endpoint của dự án và tên triển khai mô hình

Trong dự án trên cổng thông tin Microsoft Foundry:

- **Endpoint dự án** — Đi đến trang **Overview** và sao chép URL endpoint.

![Chuỗi kết nối dự án](../../../translated_images/vi/project-endpoint.8cf04c9975bbfbf1.webp)

- **Tên triển khai mô hình** — Đi đến **Build** → **Models**, chọn mô hình đã triển khai và ghi lại tên triển khai của mô hình.

### Bước 3: Đăng nhập Azure bằng `az login`

Chạy `az login` trong terminal **trên máy hoặc trong Codespace chạy Jupyter kernel của bạn**. Chọn đăng ký chứa dự án ở Bước 1.

#### Tài khoản Microsoft cá nhân

Tài khoản Microsoft cá nhân (chẳng hạn như `@hotmail.com` hoặc `@outlook.com`) có thể sử dụng các notebook này với đăng ký Azure miễn phí hoặc trả theo mức sử dụng. Bạn **không** cần tài khoản cơ quan hoặc trường học hay một tenant mới. Đăng ký của bạn đã được liên kết với tenant Microsoft Entra, thường được gọi là **Default Directory**. Bạn vẫn cần có mô hình đã triển khai và hạn mức khả dụng; các lệnh gọi mô hình có thể phát sinh phí.

Trong cổng thông tin Azure, chuyển sang thư mục chứa đăng ký của bạn rồi sao chép **Microsoft Entra ID → Overview → Tenant ID**. Nếu CLI đã chọn đúng đăng ký, `az account show --query tenantId -o tsv` sẽ trả về cùng ID. Thay các giá trị giữ chỗ bên dưới (bao gồm cả dấu ngoặc nhọn):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Tại sao `az login`?** Các notebook này sử dụng `AzureCliCredential` nên chúng dùng danh tính CLI mà bạn đã chọn, chứ không phải một tài khoản khác được lưu trong trình soạn thảo. Không cần khóa API mô hình. Thông thường, bạn **không** truyền `--scope`: SDK yêu cầu một token cho dịch vụ. Nếu CLI yêu cầu bạn đăng nhập lại một cách rõ ràng cho đối tượng Foundry, hãy dùng `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Giữ nguyên tiền tố `https://` .

#### Cấp quyền truy cập dự án cho người học

Để chạy các notebook này với một triển khai hiện có, hãy sử dụng vai trò **Foundry User** (trước đây gọi là **Azure AI User**) trên **dự án Foundry**, hoặc quyền data-plane tương đương được kế thừa từ tài nguyên cha. Vai trò này hỗ trợ suy luận trong dự án và tạo agent. Quyền xem hoặc quản lý tài nguyên Azure không tự cấp quyền truy cập data-plane. Việc tạo dự án và triển khai mô hình ở Bước 1 là các tác vụ quản trị riêng biệt.

Trong phần **Access control (IAM)**, của dự án, hãy kiểm tra quyền truy cập của người học trước khi thêm vai trò. Nếu cần, hãy nhờ người có quyền gán vai trò ở phạm vi đó (ví dụ như một **Owner** tại đó) chạy lệnh sau. Sử dụng **object ID người dùng của người học trong tenant của dự án**, không phải email, tenant ID hay subscription ID của họ. Người học có thể lấy ID này sau khi đăng nhập bằng `az ad signed-in-user show --query id -o tsv`. Sao chép Azure **resource ID** (đầy đủ của dự án, kết thúc bằng `/accounts/<account>/projects/<project>`) trong phần thuộc tính của dự án trên cổng thông tin; đây **không** phải là endpoint HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Đây là role ID ổn định được đề xuất trong [Microsoft Learn: kiểm soát truy cập dựa trên vai trò cho Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Hãy chờ vài phút để vai trò mới được áp dụng.

### Bước 4: Tạo tệp `.env` của bạn

Sao chép tệp mẫu:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Mở `.env` và điền hai giá trị sau:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Biến | Tìm ở đâu |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Cổng thông tin Foundry → dự án của bạn → **Overview** trang |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Cổng thông tin Foundry → **Build** → **Models** → tên triển khai của mô hình đã triển khai |
| `AZURE_TENANT_ID` (không bắt buộc) | Đặt thành tenant ID ở Bước 3 để cố định các yêu cầu token vào thư mục của dự án. Để trống để sử dụng thư mục CLI hiện hành. |

Vậy là xong với hầu hết các bài học! Các notebook sẽ tự động xác thực thông qua phiên `az login` của bạn.

### Bước 5: Cài đặt các phần phụ thuộc Python

```bash
pip install -r requirements.txt
```

Chạy lệnh này trong môi trường ảo bạn đã tạo trước đó, sau đó chọn môi trường đó làm Jupyter kernel của notebook.

### Xác minh thiết lập

- [ ] Chạy `az account show` trong môi trường của kernel. Kiểm tra `tenantId` và đăng ký `id` để đảm bảo chúng khớp với thư mục và đăng ký hiển thị cho dự án Foundry trên cổng thông tin Azure.
- [ ] Chạy `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Dấu thời gian cho biết Entra đã cấp token Foundry; truy vấn này tránh in chính token ra. Việc này **không** kiểm tra quyền dự án.
- [ ] Mở tài nguyên Foundry và dự án thuộc đăng ký đó. So sánh **Overview → Project endpoint** với `AZURE_AI_PROJECT_ENDPOINT` trong `.env`của bạn, bao gồm tên máy chủ của tài khoản và `/api/projects/<project-name>`. Kiểm tra tên triển khai trong cùng dự án đó. Chỉ nhìn URL thì không thể xác định đăng ký hoặc tenant.
- [ ] Sau khi `az login`, `az account set` hoặc `.env` chỉnh sửa, hãy khởi động lại Jupyter kernel rồi chạy notebook từ ô đầu tiên. Các bước kiểm tra sơ bộ xác minh cấu hình và việc lấy token; lần chạy agent đầu tiên sẽ kiểm tra quyền truy cập dịch vụ. Đừng chia sẻ token hoặc thông tin tài khoản chưa được che khi yêu cầu trợ giúp.

## Thiết lập tùy chọn: Foundry IQ (Azure AI Search; Bài học 5 và 16)

Bài học 5 và 16 mặc định sử dụng **cơ sở tri thức trong bộ nhớ** . Bài học 5 không bao giờ kết nối với dịch vụ Search. Bài học 16 chỉ chuyển sang dùng một chỉ mục hiện có khi **cả hai** `AZURE_SEARCH_SERVICE_ENDPOINT` và `AZURE_SEARCH_API_KEY` được thiết lập. Bài học chỉ truy vấn chỉ mục, vì vậy hãy sử dụng **khóa truy vấn**, chứ không phải khóa quản trị. Xem [các điều kiện tiên quyết của Bài học 16](../16-deploying-scalable-agents/README.md#prerequisites) để biết các trường của chỉ mục.

Các bước RBAC bên dưới áp dụng cho hướng dẫn tạo chỉ mục riêng và mã của bạn. Bỏ qua các bước này đối với notebook của bài học; chúng không bật tính năng Search không cần khóa trong Bài học 16.

1. **Bật quyền truy cập dựa trên vai trò** trên dịch vụ tìm kiếm của bạn:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Gán cho bạn các vai trò cần thiết** (tạo/và tải chỉ mục lên, truy vấn chỉ mục):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Thêm endpoint** vào tệp `.env` của bạn:

| Biến | Tìm ở đâu |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Cổng thông tin Azure → **tài nguyên Azure AI Search** của bạn → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Để tích hợp Bài học 16 tùy chọn: Cổng thông tin Azure → dịch vụ tìm kiếm của bạn → **Settings** → **Keys** → **Manage query keys** |

> **Tại sao không dùng khóa?** Khóa quản trị cấp toàn quyền ghi vào dịch vụ tìm kiếm của bạn và có thể bị lộ qua các tệp `.env` . Với RBAC, danh tính `az login` của bạn sẽ được sử dụng thay thế — theo cùng cách dùng Entra ID không cần khóa mà các notebook của khóa học sử dụng (thông qua `AzureCliCredential` / `DefaultAzureCredential`). Xem [Kết nối Azure AI Search bằng vai trò](https://learn.microsoft.com/azure/search/search-security-rbac).

Xem [hướng dẫn thiết lập Azure AI Search](./AzureSearch.md) để xem đầy đủ các mẫu tạo chỉ mục bằng Python và .NET.

## Thiết lập bổ sung cho các notebook gọi trực tiếp Azure OpenAI

Biến thể Azure OpenAI trong Bài học 2 và sổ tay về system-message trong Bài học 6 gọi trực tiếp **Azure OpenAI** thay vì thông qua một dự án Foundry. Chỉ đặt các biến sau cho những mẫu sử dụng chúng; chúng không bắt buộc đối với `*-python-agent-framework.ipynb`.

| Biến | Tìm ở đâu |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Cổng Azure → tài nguyên **Azure OpenAI** của bạn → **Keys and Endpoint** → Endpoint (ví dụ: `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Tên mô hình đã triển khai của bạn (ví dụ: `gpt-5-mini`) hỗ trợ Responses API |
| `AZURE_OPENAI_API_KEY` | Không bắt buộc — chỉ dùng nếu bạn sử dụng xác thực bằng khóa thay vì `az login` / Entra ID |

> Responses API sử dụng endpoint ổn định `/openai/v1/`, do đó không cần `api-version`. Đăng nhập bằng `az login` để sử dụng xác thực Entra ID không cần khóa.

## Nhà cung cấp thay thế: MiniMax (tương thích với OpenAI)

[MiniMax](https://platform.minimaxi.com/) cung cấp các mô hình có ngữ cảnh lớn (lên đến 204K token) thông qua API tương thích với OpenAI. Vì `OpenAIChatClient` của Microsoft Agent Framework hoạt động với mọi endpoint tương thích với OpenAI, bạn có thể dùng MiniMax như một giải pháp thay thế trực tiếp cho các bài học sử dụng `OpenAIChatClient`.

Thêm các biến này vào tệp `.env` của bạn:

| Biến | Tìm ở đâu |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Nền tảng MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Dùng `https://api.minimax.io/v1` (giá trị mặc định) |
| `MINIMAX_MODEL_ID` | Tên mô hình cần dùng (ví dụ: `MiniMax-M3`) |

**Các mô hình ví dụ**: `MiniMax-M3` (được khuyến nghị), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (phản hồi nhanh hơn). Tên và khả năng cung cấp mô hình có thể thay đổi theo thời gian, và quyền truy cập vào một mô hình cụ thể có thể phụ thuộc vào tài khoản của bạn.

Các mẫu mã sử dụng `OpenAIChatClient` (ví dụ: quy trình đặt phòng khách sạn trong Bài học 14) sẽ tự động phát hiện và dùng cấu hình MiniMax của bạn khi `MINIMAX_API_KEY` được đặt.

## Nhà cung cấp thay thế: Novita AI (tương thích với OpenAI)

[Novita AI](https://novita.ai/llm-api) cung cấp API tương thích với OpenAI cho các LLM mã nguồn mở và tiên tiến (DeepSeek, Llama, Qwen và nhiều mô hình khác). Vì `OpenAIChatClient` của Microsoft Agent Framework hoạt động với mọi endpoint tương thích với OpenAI, bạn có thể dùng Novita AI như một giải pháp thay thế trực tiếp cho Azure OpenAI hoặc OpenAI.

Thêm các biến này vào tệp `.env` của bạn:

| Biến | Tìm ở đâu |
|----------|-----------------|
| `NOVITA_API_KEY` | [Bảng điều khiển Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Dùng `https://api.novita.ai/openai/v1` (giá trị mặc định) |
| `NOVITA_MODEL_ID` | Tên mô hình cần dùng (ví dụ: `moonshotai/kimi-k3`) |

**Các mô hình ví dụ**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI cũng lưu trữ nhiều dòng mô hình mã nguồn mở khác (Llama, Qwen, GLM và nhiều mô hình khác) — xem [thư viện mô hình Novita AI](https://novita.ai/llm-api) để biết danh sách các mô hình hiện có và ID mô hình tương ứng.

Các mẫu hiện tại không tự động sử dụng các biến `NOVITA_*`. Để dùng Novita AI, hãy truyền các giá trị này một cách tường minh khi khởi tạo `OpenAIChatClient` trong mẫu bạn đang chạy.

## Nhà cung cấp thay thế: Foundry Local (Chạy mô hình trên thiết bị)

[Foundry Local](https://foundrylocal.ai) là một môi trường chạy nhẹ, tải xuống, quản lý và cung cấp các mô hình ngôn ngữ **hoàn toàn trên máy của bạn** thông qua API tương thích với OpenAI — không cần đám mây.

Vì `OpenAIChatClient` của Microsoft Agent Framework hoạt động với mọi endpoint tương thích với OpenAI, Foundry Local là một giải pháp thay thế cục bộ trực tiếp cho Azure OpenAI.

**1. Cài đặt Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Tải xuống và chạy một mô hình** (thao tác này cũng khởi động dịch vụ cục bộ):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Cài đặt SDK Python** dùng để tải mô hình và khởi động endpoint cục bộ:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Trỏ Microsoft Agent Framework đến mô hình cục bộ của bạn:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Lưu ý:** Foundry Local cung cấp endpoint **Chat Completions** tương thích với OpenAI. Hãy dùng endpoint này cho quá trình phát triển cục bộ và các tình huống ngoại tuyến. Để sử dụng đầy đủ các tính năng của **Responses API** (hội thoại có trạng thái, v.v.), hãy dùng Azure OpenAI hoặc một dự án Microsoft Foundry.

## Thiết lập bổ sung cho Bài học 8 (Quy trình Bing Grounding)

Mẫu quy trình có điều kiện trong Bài học 8 sử dụng **Grounding với Bing Search**. Tính năng này yêu cầu một tài nguyên Bing riêng có tính phí được kết nối với dự án Foundry của bạn, cũng như một bản triển khai mô hình hỗ trợ công cụ này. Hãy nhờ quản trị viên dự án cấp phát và kết nối tài nguyên; người dùng sổ tay hằng ngày chỉ cần có quyền sử dụng kết nối hiện có của dự án. Xem [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) để biết các bước thiết lập hiện tại.

Đặt biến này trong `.env` nếu bạn định chạy mẫu:

| Biến | Tìm ở đâu |
|----------|-----------------|
| `BING_CONNECTION_ID` | Trong dự án Foundry của bạn, mở **Connections**, chọn kết nối Bing Search và sao chép ID kết nối dự án đầy đủ. Xem [hướng dẫn thiết lập Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Khắc phục sự cố

### “Xác thực không thành công với tenant” hoặc lỗi AADSTS

Kiểm tra thư mục của dự án, sau đó chạy `az login --tenant "<tenant-id>"` và chọn lại subscription của dự án. Nếu bạn đặt `AZURE_TENANT_ID`, giá trị đó phải khớp. Hoàn tất mọi yêu cầu MFA hoặc chấp thuận tương tác. Nếu lỗi vẫn tiếp diễn, hãy dùng mã AADSTS cụ thể để chẩn đoán; tạo thư mục mới không cấp quyền truy cập vào dự án hiện có.

### PermissionDenied 401 hoặc 403

**401** thường có nghĩa là dịch vụ không chấp nhận token: hãy kiểm tra đăng nhập, tenant, endpoint dự án và đối tượng của token trong [Xác minh thiết lập của bạn](#verify-your-setup). **403** sau khi lấy token thành công thường có nghĩa là principal đã đăng nhập không có vai trò **Foundry User** trên dự án đó. Hãy kiểm tra quyền được gán có hiệu lực, phạm vi và thời gian áp dụng trước khi thử lại. Gọi mô hình Azure OpenAI trực tiếp thành công không chứng minh rằng bạn có quyền truy cập Foundry Agent Service.

### Terminal hoạt động nhưng sổ tay thì không

Trong VS Code, dùng **Select Kernel** để chọn môi trường Python mà bạn đã cài `requirements.txt`. Nếu không chắc chắn, hãy kiểm tra `import sys; print(sys.executable)` trong sổ tay. Terminal cục bộ, kernel từ xa và Codespace có thể dùng các phiên CLI khác nhau. Đăng nhập tại nơi kernel chạy, kiểm tra xem có biến shell cũ nào ghi đè `.env` hay không, khởi động lại kernel và chạy lại từ ô đầu tiên. Tài khoản Azure trong VS Code có thể khác `az account show`; các sổ tay này cố ý dùng tài khoản sau.

Nếu một mẫu khác sử dụng `DefaultAzureCredential`, [chuỗi thông tin xác thực của nó](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) có thể chọn principal dịch vụ được cấu hình trong môi trường, danh tính được quản lý hoặc danh tính VS Code đã lưu trong bộ nhớ đệm trước CLI. Hãy kiểm tra danh tính nào có vai trò trong dự án. Với bài tập cục bộ dựa trên CLI, hãy dùng `AzureCliCredential` thay vì cấp quyền cho một danh tính không mong muốn.

### Cửa sổ đăng nhập gặp lỗi trên Windows hoặc không thể mở từ xa

Nếu gặp lỗi Windows Web Account Manager (WAM), hãy thử đăng nhập bằng trình duyệt: chạy `az config set core.enable_broker_on_windows=false`, sau đó chạy `az login --tenant "<tenant-id>"`. Đặt lại tùy chọn thành `true` để khôi phục WAM. Với Codespaces, SSH hoặc môi trường khác không có trình duyệt, hãy chạy `az login --tenant "<tenant-id>" --use-device-code` **trong terminal từ xa** và làm theo hướng dẫn. Xem [đăng nhập Azure CLI tương tác](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Lỗi xác minh chứng chỉ SSL trên macOS

Nếu bạn đang dùng macOS và gặp lỗi như sau:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Đây là sự cố đã biết của Python trên macOS, khi chứng chỉ SSL của hệ thống không được tin cậy tự động. Hãy thử lần lượt các giải pháp sau:

**Tùy chọn 1: Chạy tập lệnh Install Certificates của Python (được khuyến nghị)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Tùy chọn 2: Cài đặt và sử dụng `truststore`**

```bash
pip install truststore
```

Sau đó thêm dòng sau ở đầu sổ tay hoặc tập lệnh của bạn trước khi thực hiện bất kỳ lệnh gọi mạng nào:

```python
import truststore
truststore.inject_into_ssl()
```

## Gặp khó khăn ở đâu đó?

Nếu gặp vấn đề khi chạy thiết lập này, hãy tham gia <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord cộng đồng Azure AI</a> của chúng tôi hoặc <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">tạo issue</a>.

## Bài học tiếp theo

Giờ đây bạn đã sẵn sàng chạy mã của khóa học này. Chúc bạn khám phá thế giới AI Agents thật vui!

[Giới thiệu về AI Agents và các trường hợp sử dụng Agent](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->