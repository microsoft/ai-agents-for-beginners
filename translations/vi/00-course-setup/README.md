# Thiết lập khóa học

## Giới thiệu

Bài học này sẽ hướng dẫn cách chạy các mẫu mã của khóa học.

## Kết nối với những người học khác và nhận trợ giúp

Trước khi bắt đầu sao chép kho lưu trữ, hãy tham gia [kênh Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) để được trợ giúp thiết lập, giải đáp thắc mắc về khóa học hoặc kết nối với những người học khác.

## Sao chép hoặc tạo nhánh từ kho lưu trữ này

Để bắt đầu, hãy sao chép hoặc tạo nhánh từ kho lưu trữ GitHub. Như vậy, bạn sẽ có phiên bản tài liệu khóa học của riêng mình để chạy, kiểm thử và điều chỉnh mã!

Bạn có thể thực hiện việc này bằng cách nhấp vào liên kết để <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">tạo nhánh từ kho lưu trữ</a>

Bây giờ bạn sẽ có phiên bản được tạo nhánh của khóa học tại liên kết sau:

![Kho lưu trữ đã tạo nhánh](../../../translated_images/vi/forked-repo.33f27ca1901baa6a.webp)

### Sao chép nông (được khuyến nghị cho hội thảo / Codespaces)

  >Kho lưu trữ đầy đủ có thể khá lớn (~3 GB) khi bạn tải xuống toàn bộ lịch sử và tất cả tệp. Nếu bạn chỉ tham dự hội thảo hoặc chỉ cần một vài thư mục bài học, bản sao nông (hoặc bản sao thưa) sẽ tải xuống ít dữ liệu hơn nhiều.

#### Sao chép nông nhanh — lịch sử tối thiểu, tất cả tệp

Thay thế `<your-username>` trong các lệnh bên dưới bằng URL nhánh của bạn (hoặc URL của kho lưu trữ gốc nếu bạn muốn).

Để chỉ sao chép lịch sử của lần xác nhận mới nhất (tải xuống nhỏ):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Để sao chép một nhánh cụ thể:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Sao chép (thưa) một phần — chỉ blob tối thiểu và các thư mục đã chọn

Cách này sử dụng sao chép một phần và sparse-checkout (yêu cầu Git 2.25 trở lên; nên dùng phiên bản Git hiện đại có hỗ trợ sao chép một phần):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Đi tới thư mục kho lưu trữ:

```bash
cd ai-agents-for-beginners
```

Sau đó chỉ định những thư mục bạn muốn (ví dụ bên dưới minh họa hai thư mục):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Sau khi sao chép và xác minh các tệp, nếu bạn chỉ cần các tệp và muốn giải phóng dung lượng (không có lịch sử git), hãy xóa siêu dữ liệu của kho lưu trữ (💀không thể hoàn tác — bạn sẽ mất toàn bộ chức năng Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Sử dụng GitHub Codespaces (được khuyến nghị để tránh tải xuống lượng dữ liệu lớn về máy)

- Tạo Codespace mới cho kho lưu trữ này thông qua [giao diện GitHub](https://github.com/codespaces).  

- Trong terminal của Codespace vừa tạo, hãy chạy một trong các lệnh sao chép nông/hoặc sao chép thưa ở trên để chỉ đưa các thư mục bài học cần thiết vào không gian làm việc Codespace.
- Tùy chọn: sau khi sao chép trong Codespaces, hãy xóa .git để thu hồi thêm dung lượng (xem các lệnh xóa ở trên).
- Lưu ý: Nếu bạn muốn mở kho lưu trữ trực tiếp trong Codespaces (mà không sao chép thêm), hãy lưu ý rằng Codespaces sẽ tạo môi trường devcontainer và có thể vẫn cung cấp nhiều tài nguyên hơn mức bạn cần.

#### Mẹo

- Luôn thay URL sao chép bằng URL nhánh của bạn nếu muốn chỉnh sửa/và xác nhận thay đổi.
- Nếu sau này cần thêm lịch sử hoặc tệp, bạn có thể tải chúng về hoặc điều chỉnh sparse-checkout để thêm các thư mục khác.

## Chạy mã

Khóa học này cung cấp một loạt Jupyter Notebook mà bạn có thể chạy để trải nghiệm thực hành xây dựng AI Agent.

Các notebook Foundry sử dụng **Microsoft Agent Framework (MAF)**. `FoundryChatClient` gửi yêu cầu đến **Responses API trong dự án Foundry của bạn**. Agent và các công cụ Python của nó chạy trong kernel; việc gọi `as_agent()` không phát hành một agent được lưu trữ.

Các hướng dẫn bên dưới áp dụng cho các `*-python-agent-framework.ipynb` notebook. Các mẫu Python khác, bao gồm notebook Azure OpenAI riêng biệt và notebook mô hình cục bộ, có các điều kiện tiên quyết riêng.

## Yêu cầu

- Python 3.12 trở lên
  - **LƯU Ý**: Nếu chưa cài Python3.12, hãy đảm bảo bạn cài đặt phiên bản này. Sau đó tạo venv bằng python3.12 để đảm bảo các phiên bản chính xác được cài đặt từ tệp requirements.txt.
  
    >Ví dụ

    Tạo thư mục venv Python:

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

- .NET 10 trở lên: Với các mẫu mã sử dụng .NET, hãy đảm bảo bạn cài đặt [bộ SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) hoặc phiên bản mới hơn. Sau đó, kiểm tra phiên bản .NET SDK đã cài đặt:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Bắt buộc để xác thực. Cài đặt từ [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Đăng ký Azure** — Cần thiết để truy cập Microsoft Foundry và Microsoft Foundry Agent Service.
- **Dự án Microsoft Foundry** — Một dự án có mô hình đã triển khai (ví dụ: `gpt-5-mini`). Xem [Bước 1](#step-1-create-a-microsoft-foundry-project) bên dưới.

Chúng tôi đã đưa vào một `requirements.txt` tệp ở thư mục gốc của kho lưu trữ này, chứa tất cả các gói Python cần thiết để chạy các mẫu mã.

Bạn có thể cài đặt chúng bằng cách chạy lệnh sau trong terminal tại thư mục gốc của kho lưu trữ:

```bash
pip install -r requirements.txt
```

Chúng tôi khuyến nghị tạo môi trường ảo Python để tránh xung đột và sự cố.

## Thiết lập VSCode

Đảm bảo bạn đang sử dụng đúng phiên bản Python trong VSCode.

![hình ảnh](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Thiết lập Microsoft Foundry và Microsoft Foundry Agent Service

### Bước 1: Tạo dự án Microsoft Foundry

Bạn cần một dự án Microsoft Foundry **dự án** có mô hình đã triển khai để chạy các notebook. Nếu bạn đã có quyền truy cập vào một dự án, hãy chuyển đến Bước 2. Nếu không, hãy tạo dự án trong trải nghiệm Microsoft Foundry hiện tại; không cần hub.

1. Truy cập [ai.azure.com](https://ai.azure.com) và đăng nhập bằng tài khoản Azure của bạn.
2. Chọn **Tạo dự án** và làm theo lời nhắc để tạo dự án.
3. Trong dự án, đi đến **Xây dựng** → **Mô hình**, chọn một mô hình được hỗ trợ rồi triển khai mô hình đó.

### Bước 2: Lấy điểm cuối dự án và tên triển khai mô hình

Trong dự án của bạn trên cổng thông tin Microsoft Foundry:

- **Điểm cuối dự án** — Đi đến trang **Tổng quan** và sao chép URL điểm cuối.

![Chuỗi kết nối dự án](../../../translated_images/vi/project-endpoint.8cf04c9975bbfbf1.webp)

- **Tên triển khai mô hình** — Đi đến **Xây dựng** → **Mô hình**, chọn mô hình đã triển khai và ghi lại tên triển khai.

### Bước 3: Đăng nhập Azure bằng `az login`

Chạy `az login` trong terminal **trên máy hoặc trong Codespace chạy Jupyter kernel của bạn**. Chọn đăng ký chứa dự án ở Bước 1.

#### Tài khoản Microsoft cá nhân

Tài khoản Microsoft cá nhân (chẳng hạn như `@hotmail.com` hoặc `@outlook.com`) có đăng ký Azure miễn phí hoặc trả phí theo mức sử dụng đều có thể dùng các notebook này. Bạn **không** cần tài khoản cơ quan hoặc trường học hay một tenant mới. Đăng ký của bạn đã được liên kết với một tenant Microsoft Entra, thường được gọi là **Thư mục mặc định**. Bạn vẫn cần có triển khai mô hình và hạn mức khả dụng; các lệnh gọi mô hình có thể phát sinh chi phí.

Trong cổng Azure, chuyển sang thư mục chứa đăng ký của bạn và sao chép **Microsoft Entra ID → Tổng quan → Tenant ID**. Nếu CLI đã chọn đúng đăng ký, `az account show --query tenantId -o tsv` sẽ trả về cùng một ID. Thay các phần giữ chỗ bên dưới (bao gồm cả dấu ngoặc nhọn):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Tại sao `az login`?** Các notebook này sử dụng `AzureCliCredential` nên chúng dùng danh tính CLI mà bạn đã chọn, không phải tài khoản khác được lưu trong trình soạn thảo. Không cần khóa API mô hình. Thông thường bạn **không** truyền `--scope`: SDK yêu cầu mã thông báo cho dịch vụ. Nếu CLI yêu cầu bạn đăng nhập lại rõ ràng cho đối tượng Foundry, hãy dùng `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Giữ nguyên `https://` tiền tố.

#### Cấp quyền truy cập dự án cho người học

Để chạy các notebook này với một triển khai hiện có, hãy sử dụng **Foundry User** (trước đây là **Azure AI User**) trên **dự án Foundry**, hoặc các quyền mặt phẳng dữ liệu tương đương được kế thừa từ tài nguyên cha. Vai trò này hỗ trợ suy luận trong dự án và xây dựng agent. Quyền xem hoặc quản lý tài nguyên Azure không tự cấp quyền truy cập mặt phẳng dữ liệu. Việc tạo dự án và triển khai mô hình ở Bước 1 là các tác vụ quản trị riêng biệt.

Trong mục **Kiểm soát truy cập (IAM)**, của dự án, hãy kiểm tra quyền truy cập của người học trước khi thêm vai trò. Nếu cần, hãy nhờ người có quyền gán vai trò ở phạm vi đó (ví dụ: một **Owner** ở đó) chạy lệnh sau. Dùng **ID đối tượng người dùng trong tenant của dự án**, của người học, không dùng email, tenant ID hoặc subscription ID. Người học có thể lấy ID này sau khi đăng nhập bằng `az ad signed-in-user show --query id -o tsv`. Sao chép đầy đủ Azure **ID tài nguyên** (kết thúc bằng `/accounts/<account>/projects/<project>`) từ thuộc tính trên cổng thông tin; đây là **không phải** điểm cuối HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Đây là ID vai trò ổn định được khuyến nghị trong [Microsoft Learn: kiểm soát truy cập dựa trên vai trò cho Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Hãy đợi vài phút để vai trò mới được áp dụng.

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

Mở `.env` và điền hai giá trị này:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Biến | Tìm ở đâu |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Cổng Foundry → dự án của bạn → **Tổng quan** trang |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Cổng Foundry → **Xây dựng** → **Mô hình** → tên triển khai của mô hình đã triển khai |
| `AZURE_TENANT_ID` (tùy chọn) | Đặt thành tenant ID từ Bước 3 để ghim yêu cầu mã thông báo vào thư mục của dự án. Để trống nếu muốn dùng thư mục CLI đang hoạt động. |

Vậy là xong đối với hầu hết bài học! Các notebook sẽ tự động xác thực thông qua phiên `az login` của bạn.

### Bước 5: Cài đặt các phần phụ thuộc Python

```bash
pip install -r requirements.txt
```

Chạy lệnh này trong môi trường ảo đã tạo trước đó, sau đó chọn môi trường đó làm Jupyter kernel của notebook.

### Xác minh thiết lập

- [ ] Chạy `az account show` trong môi trường kernel. Kiểm tra `tenantId` và đăng ký `id` đối chiếu với thư mục và đăng ký hiển thị cho dự án Foundry trong cổng Azure.
- [ ] Chạy `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Dấu thời gian cho biết Entra đã cấp mã thông báo Foundry; truy vấn này tránh in chính mã thông báo. Việc này **không** kiểm tra quyền của dự án.
- [ ] Mở tài nguyên Foundry và dự án thuộc đăng ký đó. So sánh mục **Tổng quan → Điểm cuối dự án** với `AZURE_AI_PROJECT_ENDPOINT` trong `.env`của bạn, bao gồm tên máy chủ tài khoản và `/api/projects/<project-name>`. Kiểm tra tên triển khai trong cùng dự án đó. Chỉ riêng URL không xác định được đăng ký hoặc tenant.
- [ ] Sau khi `az login`, `az account set` hoặc một `.env` chỉnh sửa, hãy khởi động lại Jupyter kernel, rồi chạy notebook từ ô đầu tiên. Các bước kiểm tra trước xác minh cấu hình và việc lấy mã thông báo; lần chạy agent đầu tiên xác minh quyền truy cập dịch vụ. Đừng chia sẻ mã thông báo hoặc thông tin tài khoản chưa được che khi yêu cầu trợ giúp.

## Thiết lập tùy chọn: Foundry IQ (Azure AI Search; Bài học 5 và 16)

Bài học 5 và 16 mặc định sử dụng cơ sở tri thức **trong bộ nhớ** . Bài học 5 không bao giờ kết nối đến dịch vụ Search. Bài học 16 chỉ chuyển sang một chỉ mục hiện có khi cả **hai** `AZURE_SEARCH_SERVICE_ENDPOINT` và `AZURE_SEARCH_API_KEY` đều được thiết lập. Bài học chỉ truy vấn chỉ mục, vì vậy hãy dùng **khóa truy vấn**, không dùng khóa quản trị. Xem [điều kiện tiên quyết của Bài học 16](../16-deploying-scalable-agents/README.md#prerequisites) để biết các trường của chỉ mục.

Các bước RBAC bên dưới áp dụng cho hướng dẫn tạo chỉ mục riêng và mã của bạn. Bỏ qua chúng đối với các notebook bài học; chúng không bật tính năng Search không dùng khóa trong Bài học 16.

1. **Bật quyền truy cập dựa trên vai trò** trên dịch vụ tìm kiếm của bạn:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tự gán cho mình các vai trò cần thiết** (tạo/tải chỉ mục lên và truy vấn):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Thêm điểm cuối** vào `.env` của bạn:

| Biến | Tìm ở đâu |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Cổng Azure → tài nguyên **Azure AI Search** của bạn → **Tổng quan** → URL |
| `AZURE_SEARCH_API_KEY` | Đối với tích hợp tùy chọn của Bài học 16: Cổng Azure → dịch vụ tìm kiếm của bạn → **Cài đặt** → **Khóa** → **Quản lý khóa truy vấn** |

> **Tại sao không dùng khóa?** Khóa quản trị cấp toàn quyền ghi vào dịch vụ tìm kiếm của bạn và có thể bị lộ qua các tệp `.env` . Với RBAC, danh tính `az login` của bạn được dùng thay thế — cùng kiểu Entra ID không dùng khóa như các notebook của khóa học (thông qua `AzureCliCredential` / `DefaultAzureCredential`). Xem [Kết nối với Azure AI Search bằng vai trò](https://learn.microsoft.com/azure/search/search-security-rbac).

Xem [hướng dẫn thiết lập Azure AI Search](./AzureSearch.md) để biết đầy đủ các mẫu tạo chỉ mục bằng Python và .NET.

## Thiết lập bổ sung cho các notebook gọi trực tiếp Azure OpenAI

Biến thể Azure OpenAI trong Bài học 2 và sổ tay thông báo hệ thống trong Bài học 6 gọi **Azure OpenAI** trực tiếp thay vì thông qua một dự án Foundry. Chỉ đặt các biến sau cho những mẫu sử dụng chúng; chúng không bắt buộc đối với `*-python-agent-framework.ipynb`.

| Biến | Tìm ở đâu |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → tài nguyên **Azure OpenAI** → **Keys and Endpoint** → Endpoint (ví dụ: `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Tên của mô hình đã triển khai (ví dụ: `gpt-5-mini`) có hỗ trợ Responses API |
| `AZURE_OPENAI_API_KEY` | Tùy chọn — chỉ khi bạn dùng xác thực bằng khóa thay vì `az login` / Entra ID |

> Responses API sử dụng điểm cuối `/openai/v1/` ổn định, vì vậy không cần `api-version` . Đăng nhập bằng `az login` để sử dụng xác thực Entra ID không cần khóa.

## Nhà cung cấp thay thế: MiniMax (Tương thích với OpenAI)

[MiniMax](https://platform.minimaxi.com/) cung cấp các mô hình có ngữ cảnh lớn (lên đến 204K token) thông qua API tương thích với OpenAI. Vì `OpenAIChatClient` của Microsoft Agent Framework hoạt động với mọi điểm cuối tương thích với OpenAI, bạn có thể dùng MiniMax làm lựa chọn thay thế trực tiếp cho các bài học sử dụng `OpenAIChatClient`.

Thêm các biến này vào tệp `.env` :

| Biến | Tìm ở đâu |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Sử dụng `https://api.minimax.io/v1` (giá trị mặc định) |
| `MINIMAX_MODEL_ID` | Tên mô hình cần sử dụng (ví dụ: `MiniMax-M3`) |

**Các mô hình ví dụ**: `MiniMax-M3` (được khuyến nghị), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (phản hồi nhanh hơn). Tên và khả năng cung cấp mô hình có thể thay đổi theo thời gian, và quyền truy cập vào một mô hình cụ thể có thể phụ thuộc vào tài khoản của bạn.

Các mẫu mã sử dụng `OpenAIChatClient` (ví dụ: quy trình đặt phòng khách sạn ở Bài học 14) sẽ tự động phát hiện và sử dụng cấu hình MiniMax của bạn khi `MINIMAX_API_KEY` được đặt.

## Nhà cung cấp thay thế: Novita AI (Tương thích với OpenAI)

[Novita AI](https://novita.ai/llm-api) cung cấp API tương thích với OpenAI cho các LLM mã nguồn mở và tiên tiến (DeepSeek, Llama, Qwen và nhiều mô hình khác). Vì `OpenAIChatClient` của Microsoft Agent Framework hoạt động với mọi điểm cuối tương thích với OpenAI, bạn có thể dùng Novita AI làm lựa chọn thay thế trực tiếp cho Azure OpenAI hoặc OpenAI.

Thêm các biến này vào tệp `.env` :

| Biến | Tìm ở đâu |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Sử dụng `https://api.novita.ai/openai/v1` (giá trị mặc định) |
| `NOVITA_MODEL_ID` | Tên mô hình cần sử dụng (ví dụ: `moonshotai/kimi-k3`) |

**Các mô hình ví dụ**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI cũng lưu trữ nhiều họ mô hình mã nguồn mở khác (Llama, Qwen, GLM và nhiều mô hình khác) — hãy xem [thư viện mô hình Novita AI](https://novita.ai/llm-api) để biết danh sách mô hình hiện có và ID mô hình tương ứng.

Các mẫu hiện tại không tự động sử dụng các biến `NOVITA_*` . Để dùng Novita AI, hãy truyền các giá trị này một cách tường minh khi khởi tạo `OpenAIChatClient` trong mẫu bạn đang chạy.

## Nhà cung cấp thay thế: Foundry Local (Chạy mô hình trên thiết bị)

[Foundry Local](https://foundrylocal.ai) là một môi trường chạy gọn nhẹ để tải xuống, quản lý và cung cấp mô hình ngôn ngữ **hoàn toàn trên máy của bạn** thông qua API tương thích với OpenAI — không cần dịch vụ đám mây.

Vì `OpenAIChatClient` của Microsoft Agent Framework hoạt động với mọi điểm cuối tương thích với OpenAI, Foundry Local là lựa chọn thay thế cục bộ trực tiếp cho Azure OpenAI.

**1. Cài đặt Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Tải xuống và chạy một mô hình** (thao tác này cũng khởi chạy dịch vụ cục bộ):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Cài đặt Python SDK** được dùng để tải mô hình và khởi chạy điểm cuối cục bộ:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Trỏ Microsoft Agent Framework đến mô hình cục bộ:**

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

> **Lưu ý:** Foundry Local cung cấp điểm cuối **Chat Completions** . Hãy dùng điểm cuối này cho quá trình phát triển cục bộ và các tình huống ngoại tuyến. Để sử dụng đầy đủ các tính năng của **Responses API** đầy đủ (các cuộc hội thoại có trạng thái, v.v.), hãy dùng Azure OpenAI hoặc một dự án Microsoft Foundry.

## Thiết lập bổ sung cho Bài học 8 (Quy trình Bing Grounding)

Mẫu quy trình có điều kiện trong Bài học 8 sử dụng **Grounding with Bing Search**. Tính năng này yêu cầu một tài nguyên Bing riêng có tính phí được kết nối với dự án Foundry của bạn, cũng như một triển khai mô hình hỗ trợ công cụ này. Hãy nhờ quản trị viên dự án cấp phát và kết nối tài nguyên; người dùng sổ tay hằng ngày chỉ cần quyền sử dụng kết nối hiện có của dự án. Xem [Tác tử grounding với công cụ Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) để biết các bước thiết lập hiện hành.

Đặt biến này trong `.env` nếu bạn định chạy mẫu:

| Biến | Tìm ở đâu |
|----------|-----------------|
| `BING_CONNECTION_ID` | Trong dự án Foundry, mở **Connections**, chọn kết nối Bing Search rồi sao chép ID kết nối dự án đầy đủ của kết nối đó. Xem [hướng dẫn thiết lập Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Khắc phục sự cố

### “Xác thực không thành công với tenant” hoặc lỗi AADSTS

Kiểm tra thư mục của dự án, sau đó chạy `az login --tenant "<tenant-id>"` và chọn lại subscription của dự án. Nếu bạn đặt `AZURE_TENANT_ID`, giá trị đó phải khớp. Hoàn tất mọi yêu cầu MFA hoặc cấp quyền tương tác. Nếu lỗi vẫn tiếp diễn, hãy dùng mã AADSTS cụ thể để chẩn đoán; tạo thư mục mới không cấp quyền truy cập vào dự án hiện có.

### Lỗi 401 hoặc 403 PermissionDenied

Lỗi **401** thường có nghĩa là dịch vụ không chấp nhận token: hãy kiểm tra thông tin đăng nhập, tenant, điểm cuối dự án và đối tượng của token trong [Xác minh thiết lập](#verify-your-setup). Lỗi **403** sau khi lấy token thành công thường có nghĩa là principal đã đăng nhập không có vai trò **Foundry User** trên dự án đó. Hãy kiểm tra phân công quyền hiệu lực, phạm vi và thời gian áp dụng trước khi thử lại. Gọi trực tiếp mô hình Azure OpenAI thành công không chứng minh rằng bạn có quyền truy cập Foundry Agent Service.

### Terminal hoạt động nhưng sổ tay thì không

Trong VS Code, dùng **Select Kernel** để chọn môi trường Python nơi bạn đã cài đặt `requirements.txt`. Nếu không chắc chắn, hãy kiểm tra `import sys; print(sys.executable)` trong sổ tay. Terminal cục bộ, kernel từ xa và Codespace có thể dùng các phiên CLI khác nhau. Đăng nhập tại nơi kernel chạy, kiểm tra xem có biến shell cũ nào đang ghi đè `.env`hay không, khởi động lại kernel rồi chạy lại từ ô đầu tiên. Tài khoản Azure trong VS Code có thể khác với `az account show`; các sổ tay này chủ ý dùng tài khoản sau.

Nếu một mẫu khác sử dụng `DefaultAzureCredential`, [chuỗi thông tin xác thực của nó](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) có thể chọn principal dịch vụ được cấu hình trong môi trường, danh tính được quản lý hoặc danh tính VS Code đã lưu trong bộ nhớ đệm trước CLI. Hãy kiểm tra danh tính nào có vai trò trong dự án. Với bài thực hành cục bộ dựa trên CLI, hãy dùng `AzureCliCredential` thay vì cấp quyền cho một danh tính không mong muốn.

### Cửa sổ đăng nhập gặp lỗi trên Windows hoặc không thể mở từ xa

Đối với lỗi Windows Web Account Manager (WAM) hãy thử đăng nhập bằng trình duyệt: chạy `az config set core.enable_broker_on_windows=false`, sau đó `az login --tenant "<tenant-id>"`. Đặt tùy chọn trở lại `true` để khôi phục WAM. Với Codespaces, SSH hoặc môi trường khác không có trình duyệt, hãy chạy `az login --tenant "<tenant-id>" --use-device-code` **trong terminal từ xa** và làm theo hướng dẫn. Xem [đăng nhập Azure CLI tương tác](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Lỗi xác minh chứng chỉ SSL trên macOS

Nếu bạn dùng macOS và gặp lỗi như sau:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Đây là sự cố đã biết với Python trên macOS, trong đó các chứng chỉ SSL của hệ thống không được tin cậy tự động. Hãy lần lượt thử các giải pháp sau:

**Tùy chọn 1: Chạy tập lệnh Install Certificates của Python (được khuyến nghị)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Tùy chọn 2: Cài đặt và sử dụng `truststore`**

```bash
pip install truststore
```

Sau đó thêm nội dung sau vào đầu sổ tay hoặc tập lệnh trước khi thực hiện bất kỳ lệnh gọi mạng nào:

```python
import truststore
truststore.inject_into_ssl()
```

## Bạn đang gặp khó khăn?

Nếu gặp bất kỳ vấn đề nào khi chạy thiết lập này, hãy tham gia <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord cộng đồng Azure AI</a> hoặc <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">tạo một issue</a>.

## Bài học tiếp theo

Giờ bạn đã sẵn sàng chạy mã cho khóa học này. Chúc bạn học hỏi thêm nhiều điều về thế giới của các tác tử AI! 

[Giới thiệu về tác tử AI và các trường hợp sử dụng tác tử](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->