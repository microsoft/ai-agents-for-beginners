# Foundry IQ (Azure AI Search) Hướng dẫn thiết lập

Hướng dẫn này cấu hình dịch vụ và chỉ mục Azure AI Search cho các ví dụ tìm kiếm trực tiếp trong khóa học. Tên sản phẩm hiện tại là **Foundry IQ (Azure AI Search)**. Việc kết nối một chỉ mục dưới dạng công cụ tác tử Foundry được quản lý là một tích hợp riêng; xem [hướng dẫn về công cụ Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Điều kiện tiên quyết

Trước khi bắt đầu, hãy đảm bảo bạn có những thứ sau:

- Một gói đăng ký Azure. Nếu chưa có gói đăng ký Azure, bạn có thể tạo tài khoản miễn phí tại [Tài khoản Azure miễn phí](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Bước 1: Tạo tài khoản Azure Storage

1. Làm theo hướng dẫn này, [Tạo tài khoản Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), để tạo một tài khoản Azure Storage mới.
   **LƯU Ý**: Đảm bảo loại tài khoản Storage là Standard General Purpose V2.

## Bước 2: Tạo dịch vụ (Azure AI Search) Foundry IQ

1. Đăng nhập vào [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Trong ngăn dẫn hướng bên trái, hãy nhấp vào **Tạo tài nguyên**.
3. Trong hộp tìm kiếm, nhập "Azure AI Search" rồi chọn **Azure AI Search** trong danh sách kết quả.
4. Nhấp vào nút **Tạo** .
5. Trong thẻ **Thông tin cơ bản** , hãy cung cấp thông tin sau:
   - **Gói đăng ký**: Chọn gói đăng ký Azure của bạn.
   - **Nhóm tài nguyên**: Tạo nhóm tài nguyên mới hoặc chọn nhóm hiện có.
   - **Tên tài nguyên**: Nhập tên duy nhất cho dịch vụ tìm kiếm của bạn.
   - **Khu vực**: Chọn khu vực gần người dùng của bạn nhất.
   - **Bậc giá**: Chọn bậc giá phù hợp với yêu cầu của bạn. Bạn có thể bắt đầu bằng bậc Miễn phí để thử nghiệm.
6. Nhấp vào **Xem lại + tạo**.
7. Xem lại các cài đặt rồi nhấp vào **Tạo** để tạo dịch vụ tìm kiếm.

## Bước 3: Bắt đầu với Foundry IQ (Azure AI Search)

1. Sau khi triển khai hoàn tất, hãy truy cập dịch vụ tìm kiếm của bạn trong Azure portal.
2. Trong ngăn tổng quan của dịch vụ tìm kiếm, hãy sao chép URL. URL sẽ có dạng như `https://<service-name>.search.windows.net`.
3. **(Khuyến nghị)** Bật quyền truy cập không dùng khóa bằng Microsoft Entra ID (RBAC) như được trình bày ở Bước 4 bên dưới — không cần khóa. Các mẫu trong hướng dẫn này tạo/cập nhật chỉ mục và tải tài liệu lên, những thao tác này yêu cầu các vai trò **Search Service Contributor** và **Search Index Data Contributor** hoặc, nếu dùng xác thực bằng khóa, vai trò (hoặc **khóa quản trị chính** — không phải khóa truy vấn). Chỉ khi bạn không thể sử dụng RBAC, hãy mở ngăn **Cài đặt > Khóa** và sao chép **khóa quản trị chính**.
4. Làm theo các bước trong trang [Hướng dẫn bắt đầu nhanh](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) để tạo chỉ mục, tải dữ liệu lên và thực hiện tìm kiếm.

## Bước 4: Sử dụng công cụ Azure AI Search

Azure AI Search tích hợp với nhiều công cụ để nâng cao khả năng tìm kiếm của bạn. Bạn có thể sử dụng Azure CLI, Python SDK, .NET SDK và các công cụ khác để cấu hình và thực hiện các thao tác nâng cao.

### Sử dụng Azure CLI

1. Cài đặt Azure CLI theo hướng dẫn tại [Cài đặt Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Đăng nhập vào Azure CLI bằng lệnh:

   ```bash
   az login
   ```
3. **(Khuyến nghị) Bật quyền truy cập không dùng khóa bằng Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Khi bật RBAC, các mẫu Python và .NET bên dưới xác thực bằng `DefaultAzureCredential`, sử dụng `az login` phiên của bạn trong quá trình phát triển cục bộ — không cần khóa quản trị. Xem [Kết nối với Azure AI Search bằng các vai trò](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Phương án dự phòng) Xác thực bằng khóa** — chỉ khi bạn không thể sử dụng RBAC, hãy lưu cả khóa quản trị:

#### Lưu cả điểm cuối và khóa API của phiên bản Azure AI Search vào các biến môi trường.

   * **zsh / bash**
     ```bash
     # az search service show has no "endpoint" field; build the URL from the service name.
     export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
     export AZURE_SEARCH_API_KEY=$(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

   * **PowerShell**
     ```powershell
     # az search service show has no "endpoint" field; build the URL from the service name.
     $env:AZURE_SEARCH_SERVICE_ENDPOINT = "https://<service-name>.search.windows.net"
     $env:AZURE_SEARCH_API_KEY = $(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

### Sử dụng Python SDK

1. Cài đặt thư viện máy khách Azure Cognitive Search và Azure Identity cho Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Dùng mã Python sau để tạo chỉ mục và tải tài liệu lên:

    ```python
    import os
    from azure.identity import DefaultAzureCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient
    from azure.search.documents.indexes.models import SearchIndex, SimpleField, edm

    service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
    index_name = "sample-index"

    # Keyless (recommended): uses your `az login` identity via Entra ID RBAC.
    # Requires the "Search Service Contributor" and "Search Index Data Contributor" roles.
    credential = DefaultAzureCredential()
    # Fallback (key-based auth):
    # from azure.core.credentials import AzureKeyCredential
    # credential = AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
    index_client = SearchIndexClient(service_endpoint, credential)

    fields = [
        SimpleField(name="id", type=edm.String, key=True),
        SimpleField(name="content", type=edm.String, searchable=True),
    ]

    index = SearchIndex(name=index_name, fields=fields)

    index_client.create_index(index)

    search_client = SearchClient(service_endpoint, index_name, credential)

    documents = [
        {"id": "1", "content": "Hello world"},
        {"id": "2", "content": "Azure Cognitive Search"}
    ]

    search_client.upload_documents(documents)
    ```

### Sử dụng .NET SDK

1. Với .NET 10 SDK, chạy lệnh sau để tạo chỉ mục và tải tài liệu lên:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Mẫu .NET sử dụng `DefaultAzureCredential`, có thể dùng thông tin đăng nhập Azure CLI của bạn từ `az login` trong quá trình phát triển cục bộ.

2. Xem [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) để biết các gói được ghim phiên bản, lược đồ chỉ mục, cách tải tài liệu lên và tùy chọn xác thực bằng khóa.

Để biết thông tin chi tiết hơn, hãy tham khảo tài liệu sau:

- [Tạo dịch vụ Foundry IQ (Azure AI Search) dịch vụ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Bắt đầu với Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Công cụ Foundry IQ (Azure AI Search) cho tác tử](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Kết luận

Bạn đã thiết lập thành công Azure AI Search bằng Azure portal và tích hợp các công cụ. Giờ đây, bạn có thể khám phá thêm các tính năng và khả năng nâng cao của Azure AI Search để cải thiện giải pháp tìm kiếm của mình.

Để được hỗ trợ thêm, hãy truy cập [Foundry IQ (Azure AI Search) tài liệu](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->