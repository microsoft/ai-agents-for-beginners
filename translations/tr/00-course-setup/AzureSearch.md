# Foundry IQ (Azure AI Search) Kurulum Kılavuzu

Bu kılavuz, kursun doğrudan arama örnekleri için bir Azure AI Search hizmeti ve dizini yapılandırır. Ürünün güncel adı **Foundry IQ (Azure AI Search)**. Bir dizini yönetilen Foundry aracısı aracı olarak bağlamak ayrı bir tümleştirmedir; bunun için [Foundry IQ aracı kılavuzuna](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Ön koşullar

Başlamadan önce aşağıdakilere sahip olduğunuzdan emin olun:

- Bir Azure aboneliği. Azure aboneliğiniz yoksa şu adresten ücretsiz bir hesap oluşturabilirsiniz: [Azure Ücretsiz Hesabı](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1. Adım: Azure Depolama Hesabı Oluşturma

1. Yeni bir Azure Depolama Hesabı oluşturmak için şu yönergeleri izleyin: [Azure depolama hesabı oluşturma](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **NOT**: Depolama Hesabı türünün Standart Genel Amaçlı V2 olduğundan emin olun.

## 2. Adım: Foundry IQ (Azure AI Search) hizmeti oluşturma

1. Şu adreste oturum açın: [Azure portalı](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Soldaki gezinme bölmesinde **Kaynak oluştur**.
3. Arama kutusuna "Azure AI Search" yazın ve sonuçlar listesinden **Azure AI Search** öğesini seçin.
4. Şuna tıklayın: **Oluştur** düğmesine.
5. Temel Bilgiler **sekmesinde aşağıdaki bilgileri girin:** sekmesinde aşağıdaki bilgileri girin:
   - **Abonelik**: Azure aboneliğinizi seçin.
   - **Kaynak grubu**: Yeni bir kaynak grubu oluşturun veya var olan bir grubu seçin.
   - **Kaynak adı**: Arama hizmetiniz için benzersiz bir ad girin.
   - **Bölge**: Kullanıcılarınıza en yakın bölgeyi seçin.
   - **Fiyatlandırma katmanı**: Gereksinimlerinize uygun bir fiyatlandırma katmanı seçin. Test için Ücretsiz katmanıyla başlayabilirsiniz.
6. Şuna tıklayın: **Gözden geçir + oluştur**.
7. Ayarları gözden geçirin ve **Oluştur** öğesine tıklayarak arama hizmetini oluşturun.

## 3. Adım: Foundry IQ'yu Kullanmayı Başlatma (Azure AI Search)

1. Dağıtım tamamlandığında Azure portalında arama hizmetinize gidin.
2. Arama hizmeti genel bakış bölmesinde URL'yi kopyalayın. Şuna benzer görünmelidir: `https://<service-name>.search.windows.net`.
3. **(Önerilen)** Microsoft Entra ID ile anahtarsız erişimi etkinleştirin (RBAC) aşağıdaki 4. adımda gösterildiği gibi — anahtara gerek yok. Bu kılavuzdaki örnekler/dizinler oluşturur, dizinleri günceller ve belgeleri yükler; bunlar için **Arama Hizmeti Katkıda Bulunanı** ve **Arama Dizini Verileri Katkıda Bulunanı** rolleri gerekir (ya da anahtar tabanlı kimlik doğrulama için **birincil yönetici anahtarı** — sorgu anahtarı değil). Yalnızca RBAC kullanamıyorsanız **Ayarlar > Anahtarlar** bölmesini açın ve **birincil yönetici anahtarını**.
4. Bir dizin oluşturmak, veri yüklemek ve arama yapmak için [Hızlı Başlangıç kılavuzu](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) sayfasındaki adımları izleyin.

## 4. Adım: Azure AI Search Araçlarını Kullanma

Azure AI Search, arama özelliklerinizi geliştirmek için çeşitli araçlarla tümleşir. Gelişmiş yapılandırmalar ve işlemler için Azure CLI, Python SDK, .NET SDK ve diğer araçları kullanabilirsiniz.

### Azure CLI'yi Kullanma

1. Şu adresteki yönergeleri izleyerek Azure CLI'yi yükleyin: [Azure CLI'yi yükleme](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Şu komutu kullanarak Azure CLI'de oturum açın:

   ```bash
   az login
   ```
3. **(Önerilen) Microsoft Entra ID ile anahtarsız erişimi etkinleştirin (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC etkinleştirildiğinde aşağıdaki Python ve .NET SDK örnekleri kimlik doğrulamasını şu araçla yapar: `DefaultAzureCredential`, bu araç yerel geliştirme sırasında `az login` oturumunuzu kullanır — yönetici anahtarı gerekmez. Bkz. [Rolleri kullanarak Azure AI Search'e bağlanma](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Yedek seçenek) Anahtar tabanlı kimlik doğrulama** — yalnızca RBAC kullanamıyorsanız yönetici anahtarını da saklayın:

#### Azure AI Search örneğinizin hem uç noktasını hem de API anahtarını ortam değişkenlerinde saklayın.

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

### Python SDK'yi Kullanma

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

### .NET SDK'yi Kullanma

1. .NET 10 SDK ile dizin oluşturmak ve belgeleri yüklemek için şu komutu çalıştırın:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET örneği şunu kullanır: `DefaultAzureCredential`, bu araç yerel geliştirme sırasında `az login` aracılığıyla Azure CLI oturum açmanızı kullanabilir.

2. Bkz. [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) sabitlenmiş paketler, dizin şeması, belge yükleme ve isteğe bağlı anahtar tabanlı kimlik doğrulaması için.

Daha ayrıntılı bilgi için aşağıdaki belgelere bakın:

- [Foundry IQ (Azure AI Search) hizmeti oluşturma](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ'yu kullanmaya başlama (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) aracılar için aracı](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Sonuç

Azure portalını kullanarak Azure AI Search'i başarıyla kurdunuz ve araçları tümleştirdiniz. Artık arama çözümlerinizi geliştirmek için Azure AI Search'in daha gelişmiş özelliklerini ve yeteneklerini keşfedebilirsiniz.

Daha fazla yardım için şu adresi ziyaret edin: [Foundry IQ (Azure AI Search) belgeleri](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->