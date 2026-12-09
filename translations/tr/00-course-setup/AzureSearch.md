# Foundry IQ (Azure AI Search) Kurulum Kılavuzu

Bu kılavuz, kursun doğrudan arama örnekleri için bir Azure AI Search hizmeti ve dizini yapılandırır. Güncel ürün adı **Foundry IQ (Azure AI Search)**'tür. Bir dizini yönetilen Foundry aracı aracı olarak bağlamak ayrı bir tümleştirmedir; [Foundry IQ aracı kılavuzuna](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) bakın.

## Önkoşullar

Başlamadan önce aşağıdakilere sahip olduğunuzdan emin olun:

- Bir Azure aboneliği. Azure aboneliğiniz yoksa [Azure Ücretsiz Hesabı](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) üzerinden ücretsiz hesap oluşturabilirsiniz.

## 1. Adım: Azure Depolama Hesabı oluşturma

1. Yeni bir Azure Depolama Hesabı oluşturmak için [Azure depolama hesabı oluşturma](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) yönergelerini izleyin.
   **NOT**: Depolama Hesabı türünün Standard General Purpose V2 olduğundan emin olun.

## 2. Adım: Foundry IQ (Azure AI Search) hizmeti oluşturma

1. [Azure portalında](https://portal.azure.com/?wt.mc_id=studentamb_258691) oturum açın.
2. Soldaki gezinme bölmesinde **Kaynak oluştur**'a tıklayın.
3. Arama kutusuna "Azure AI Search" yazın ve sonuç listesinden **Azure AI Search**'ü seçin.
4. **Oluştur** düğmesine tıklayın.
5. **Temel Bilgiler** sekmesinde aşağıdaki bilgileri girin:
   - **Abonelik**: Azure aboneliğinizi seçin.
   - **Kaynak grubu**: Yeni bir kaynak grubu oluşturun veya mevcut bir grubu seçin.
   - **Kaynak adı**: Arama hizmetiniz için benzersiz bir ad girin.
   - **Bölge**: Kullanıcılarınıza en yakın bölgeyi seçin.
   - **Fiyatlandırma katmanı**: Gereksinimlerinize uygun bir fiyatlandırma katmanı seçin. Test için Ücretsiz katmanla başlayabilirsiniz.
6. **Gözden geçir + oluştur**'a tıklayın.
7. Ayarları gözden geçirin ve arama hizmetini oluşturmak için **Oluştur**'a tıklayın.

## 3. Adım: Foundry IQ (Azure AI Search) ile çalışmaya başlama

1. Dağıtım tamamlandıktan sonra Azure portalında arama hizmetinize gidin.
2. Arama hizmetine genel bakış bölmesinde URL'yi kopyalayın. Şuna benzer görünmelidir: `https://<service-name>.search.windows.net`.
3. **(Önerilen)** Aşağıdaki 4. Adımda gösterildiği gibi Microsoft Entra ID (RBAC) ile anahtarsız erişimi etkinleştirin — anahtar gerekmez. Bu kılavuzdaki örnekler dizinleri oluşturur/günceller ve belgeleri yükler; bunlar için **Search Service Contributor** ve **Search Index Data Contributor** rolleri (veya anahtar tabanlı kimlik doğrulaması için **birincil yönetici anahtarı** — sorgu anahtarı değil) gerekir. Yalnızca RBAC kullanamıyorsanız **Ayarlar > Anahtarlar** bölmesini açın ve **birincil yönetici anahtarını** kopyalayın.
4. Dizin oluşturmak, veri yüklemek ve arama yapmak için [Hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) sayfasındaki adımları izleyin.

## 4. Adım: Azure AI Search araçlarını kullanma

Azure AI Search, arama özelliklerinizi geliştirmek için çeşitli araçlarla tümleşir. Gelişmiş yapılandırmalar ve işlemler için Azure CLI, Python SDK, .NET SDK ve diğer araçları kullanabilirsiniz.

### Azure CLI kullanımı

1. [Azure CLI'yi yükleme](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) bölümündeki yönergeleri izleyerek Azure CLI'yi yükleyin.
2. Aşağıdaki komutu kullanarak Azure CLI'de oturum açın:

   ```bash
   az login
   ```
3. **(Önerilen) Microsoft Entra ID (RBAC) ile anahtarsız erişimi etkinleştirin:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC etkinleştirildiğinde, aşağıdaki Python ve .NET SDK örnekleri `DefaultAzureCredential` ile kimlik doğrulaması yapar; bu, yerel geliştirme sırasında `az login` oturumunuzu kullanır — yönetici anahtarı gerekmez. Bkz. [Rolleri kullanarak Azure AI Search'e bağlanma](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Yedek seçenek) Anahtar tabanlı kimlik doğrulaması** — yalnızca RBAC kullanamıyorsanız yönetici anahtarını da saklayın:

#### Azure AI Search örneğinin uç noktasını ve API anahtarını ortam değişkenlerinde saklama.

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

### Python SDK kullanımı

1. Azure Cognitive Search istemci kitaplığını ve Python için Azure Identity'yi yükleyin:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Dizin oluşturmak ve belgeleri yüklemek için aşağıdaki Python kodunu kullanın:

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

### .NET SDK kullanımı

1. .NET 10 SDK ile dizin oluşturmak ve belgeleri yüklemek için aşağıdaki komutu çalıştırın:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET örneği `DefaultAzureCredential` kullanır; bu, yerel geliştirme sırasında `az login` üzerinden Azure CLI oturum açma bilgilerinizi kullanabilir.

2. Sabitlenmiş paketler, dizin şeması, belge yükleme ve isteğe bağlı anahtar tabanlı kimlik doğrulaması için [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) dosyasına bakın.

Daha ayrıntılı bilgi için aşağıdaki belgelere bakın:

- [Foundry IQ (Azure AI Search) hizmeti oluşturma](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) ile çalışmaya başlama](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Aracılar için Foundry IQ (Azure AI Search) aracı](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Sonuç

Azure portalını ve tümleşik araçları kullanarak Azure AI Search'ü başarıyla kurdunuz. Arama çözümlerinizi geliştirmek için artık Azure AI Search'ün daha gelişmiş özelliklerini ve yeteneklerini keşfedebilirsiniz.

Daha fazla yardım için [Foundry IQ (Azure AI Search) belgelerini](https://learn.microsoft.com/azure/search/) ziyaret edin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->