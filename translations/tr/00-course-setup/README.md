# Kurs Kurulumu

## Giriş

Bu derste, bu kursun kod örneklerinin nasıl çalıştırılacağını ele alacağız&#46;

## Diğer Öğrencilere Katılın ve Yardım Alın

Deponuzu klonlamaya başlamadan önce [Yeni Başlayanlar İçin AI Agents Discord kanalına](https://aka.ms/ai-agents/discord) katılarak kurulum konusunda yardım alabilir, kursla ilgili sorularınızı sorabilir veya diğer öğrencilerle iletişim kurabilirsiniz&#46;

## Bu Depoyu Klonlayın veya Fork Edin

Başlamak için lütfen GitHub deposunu klonlayın veya fork edin&#46; Böylece kurs materyalinin kodu çalıştırabileceğiniz, test edebileceğiniz ve üzerinde değişiklik yapabileceğiniz kendi sürümünüzü oluşturabilirsiniz!

Bunu, şu bağlantıya tıklayarak yapabilirsiniz&#58; <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">depoyu fork edin</a>

Artık aşağıdaki bağlantıda bu kursun kendi fork edilmiş sürümünüz olmalı&#58;

![Fork Edilmiş Depo](../../../translated_images/tr/forked-repo.33f27ca1901baa6a.webp)

### Sığ Klonlama (atölye için önerilir / Codespaces)

  >Deponun tamamı büyük olabilir (~3 GB) tüm geçmişi ve tüm dosyaları indirdiğinizde&#46; Yalnızca atölyeye katılıyorsanız veya sadece birkaç ders klasörüne ihtiyacınız varsa, sığ klonlama (ya da seyrek klonlama) çok daha az veri indirir&#46;

#### Hızlı sığ klonlama — en az geçmiş, tüm dosyalar

Aşağıdaki komutlarda `<your-username>` yerine fork URL&#39;nizi yazın (veya tercih ederseniz upstream URL&#39;sini).

Yalnızca en son commit geçmişini klonlamak için (küçük indirme):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Belirli bir dalı klonlamak için&#58;

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Kısmi (seyrek) klonlama — en az blob &#43; yalnızca seçilen klasörler

Bu yöntem kısmi klonlama ve sparse&#45;checkout kullanır (Git 2&#46;25&#43; gerektirir; kısmi klonlama desteği olan güncel Git sürümleri önerilir):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Depo klasörüne geçin&#58;

```bash
cd ai-agents-for-beginners
```

Ardından istediğiniz klasörleri belirtin (aşağıdaki örnekte iki klasör gösterilmiştir):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Klonlama yapıp dosyaları doğruladıktan sonra yalnızca dosyalara ihtiyacınız varsa ve disk alanı açmak istiyorsanız (Git geçmişi olmadan), lütfen depo meta verilerini silin (💀geri alınamaz — tüm Git işlevlerini kaybedersiniz):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces Kullanımı (büyük dosyaları yerel olarak indirmekten kaçınmak için önerilir)

- Bu depo için yeni bir Codespace oluşturun&#58; [GitHub kullanıcı arayüzü](https://github.com/codespaces).  

- Yeni oluşturulan Codespace&#39;in terminalinde, ihtiyacınız olan ders klasörlerini Codespace çalışma alanına getirmek için yukarıdaki sığ/veya seyrek klonlama komutlarından birini çalıştırın&#46;
- İsteğe bağlı&#58; Codespaces içinde klonlama yaptıktan sonra ek alan açmak için &#46;git klasörünü kaldırın (kaldırma komutları için yukarıya bakın).
- Not&#58; Depoyu doğrudan Codespaces&#39;te açmayı tercih ederseniz (ek bir klonlama yapmadan), Codespaces&#39;in devcontainer ortamını oluşturacağını ve yine de ihtiyacınızdan fazlasını sağlayabileceğini unutmayın&#46;

#### İpuçları

- Düzenleme yapmak ve commit etmek istiyorsanız klonlama URL&#39;sini her zaman fork&#39;unuzla değiştirin/&#46;
- Daha sonra daha fazla geçmişe veya dosyaya ihtiyaç duyarsanız bunları getirebilir ya da ek klasörleri kapsayacak şekilde sparse&#45;checkout ayarını değiştirebilirsiniz&#46;

## Kodu Çalıştırma

Bu kursta, AI Agent&#39;ları oluşturma konusunda uygulamalı deneyim kazanmak için çalıştırabileceğiniz bir dizi Jupyter Notebook sunulmaktadır&#46;

Foundry notebook&#39;ları **Microsoft Agent Framework (MAF)**. `FoundryChatClient` istekleri Foundry projenizdeki **Responses API&#39;ye gönderir**. Agent ve Python araçları kernel&#39;de çalışır; `as_agent()` çağrısı barındırılan bir agent yayımlamaz&#46;

Aşağıdaki yönergeler `*-python-agent-framework.ipynb` notebook&#39;ları için geçerlidir&#46; Ayrı Azure OpenAI ve yerel model notebook&#39;ları da dahil olmak üzere diğer Python örneklerinin kendi önkoşulları vardır&#46;

## Gereksinimler

- Python 3.12+
  - **NOT**: Python3&#46;12 yüklü değilse yüklediğinizden emin olun&#46; Ardından, requirements&#46;txt dosyasındaki doğru sürümlerin yüklenmesini sağlamak için sanal ortamınızı python3&#46;12 kullanarak oluşturun&#46;
  
    >Örnek

    Python sanal ortamı dizinini oluşturun&#58;

    ```bash
    python -m venv venv
    ```

    Ardından şu ortam için sanal ortamı etkinleştirin&#58;

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- &#46;NET 10&#43;&#58; &#46;NET kullanan örnek kodlar için [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) veya daha yeni bir sürümü yüklediğinizden emin olun&#46; Ardından yüklediğiniz &#46;NET SDK sürümünü kontrol edin&#58;

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Kimlik doğrulaması için gereklidir&#46; Şuradan yükleyin&#58; [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure aboneliği** — Microsoft Foundry ve Microsoft Foundry Agent Service&#39;e erişim için&#46;
- **Microsoft Foundry projesi** — Dağıtılmış bir modeli olan bir proje (ör&#46; `gpt-5-mini`)&#46; Bkz&#46; [1&#46; Adım](#step-1-create-a-microsoft-foundry-project) &#46;

Depomuzun kök dizinine `requirements.txt` kod örneklerini çalıştırmak için gereken tüm Python paketlerini içeren bir dosya ekledik&#46;

Bunları, deponun kök dizinindeki terminalinizde aşağıdaki komutu çalıştırarak yükleyebilirsiniz&#58;

```bash
pip install -r requirements.txt
```

Çakışmaları ve sorunları önlemek için bir Python sanal ortamı oluşturmanızı öneririz&#46;

## VSCode Kurulumu

VSCode&#39;da Python&#39;un doğru sürümünü kullandığınızdan emin olun&#46;

![görsel](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry ve Microsoft Foundry Agent Service&#39;i Kurma

### 1&#46; Adım&#58; Microsoft Foundry Projesi Oluşturma

Notebook&#39;ları çalıştırmak için dağıtılmış bir modeli olan bir Microsoft Foundry **projesine** ihtiyacınız vardır&#46; Zaten bir projeye erişiminiz varsa 2&#46; Adıma geçin&#46; Aksi durumda, projeyi mevcut Microsoft Foundry deneyiminde oluşturun; hub gerekli değildir&#46;

1. Şuraya gidin&#58; [ai.azure.com](https://ai.azure.com) ve Azure hesabınızla oturum açın&#46;
2. Şunu seçin&#58; **Proje oluştur** ve projenizi oluşturmak için yönergeleri izleyin&#46;
3. Projede şuraya gidin&#58; **Oluştur** → **Modeller**, desteklenen bir model seçip dağıtın&#46;

### 2&#46; Adım&#58; Proje Uç Noktanızı ve Model Dağıtım Adınızı Alma

Microsoft Foundry portalındaki projenizden&#58;

- **Proje uç noktası** — **Genel Bakış** sayfasına gidin ve uç nokta URL&#39;sini kopyalayın&#46;

![Proje bağlantı dizesi](../../../translated_images/tr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model dağıtım adı** — Şuraya gidin&#58; **Oluştur** → **Modeller**, dağıttığınız modeli seçin ve dağıtım adını not edin&#46;

### 3&#46; Adım&#58; Azure&#39;da şu komutla oturum açma&#58; `az login`

Bir terminalde `az login` komutunu **Jupyter kernel&#39;inizi çalıştıran makinede veya Codespace&#39;te**. çalıştırın&#46; 1&#46; Adımda oluşturduğunuz projeyi içeren aboneliği seçin&#46;

#### Kişisel Microsoft hesapları

Azure ücretsiz veya kullandıkça öde aboneliği olan kişisel bir Microsoft hesabı (&#40;ör&#46; `@hotmail.com` veya `@outlook.com`) &#41; bu notebook&#39;ları kullanabilir&#46; Bir iş veya okul hesabına ya da yeni bir kiracıya **ihtiyacınız** yoktur&#46; Aboneliğiniz zaten Microsoft Entra kiracısıyla ilişkilidir; bu kiracı genellikle **Varsayılan Dizin**. olarak adlandırılır&#46; Yine de kullanılabilir bir model dağıtımına ve kotaya ihtiyacınız vardır; model çağrıları ücretlendirmeye tabi olabilir&#46;

Azure portalında aboneliğinizi içeren dizine geçin ve **Microsoft Entra ID → Genel Bakış → Kiracı Kimliği**. kopyalayın&#46; CLI&#39;da zaten doğru abonelik seçiliyse, `az account show --query tenantId -o tsv` aynı kimliği verir&#46; Aşağıdaki yer tutucuları değiştirin (köşeli ayraçlar da dahil):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Neden `az login`?** Bu notebook&#39;lar `AzureCliCredential` kullanır; dolayısıyla başka bir hesap yerine seçtiğiniz CLI kimliğini kullanırlar&#46; Model API anahtarı gerekmez&#46; Normalde **şunu** iletmezsiniz&#58; `--scope`&#46; SDK hizmet için bir token ister&#46; CLI, Foundry hedef kitlesi için açıkça yeniden oturum açmanızı isterse `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`kullanın&#46; Şu `https://` öneki koruyun&#46;

#### Öğrenciye projeye erişim izni verme

Bu notebook&#39;ları mevcut bir dağıtımla çalıştırmak için **Foundry Kullanıcısı** (önceden **Azure AI Kullanıcısı**) olarak adlandırılan rolü **Foundry projesinde**, veya üst kaynaklarından devralınan eşdeğer veri düzlemi izinlerini kullanın&#46; Bu rol, proje çıkarımını ve agent oluşturmayı destekler&#46; Azure kaynağını görüntüleme ya da yönetme izni tek başına veri düzlemine erişim sağlamaz&#46; 1&#46; Adımda proje oluşturmak ve model dağıtmak ayrı yönetim görevleridir&#46;

Projenin **Erişim denetimi (&#40;IAM&#41; bölümünde)**, rol eklemeden önce öğrencinin erişimini kontrol edin&#46; Gerekirse, ilgili kapsamda rol atama izni olan birinden (örneğin orada bir **Sahip&#39;ten** yardım isteyin) ve aşağıdaki komutu çalıştırın&#46; Öğrencinin **projenin kiracısındaki kullanıcı nesne kimliğini**, kullanın; e&#45;posta adresini, kiracı kimliğini veya abonelik kimliğini değil&#46; Öğrenci bu kimliği oturum açtıktan sonra `az ad signed-in-user show --query id -o tsv`komutuyla alabilir&#46; Projenin tam Azure **kaynak kimliğini** (portal özelliklerinden kopyalayın; kimlik `/accounts/<account>/projects/<project>`) ile bitmelidir&#46; Bu, **HTTPS uç noktası** değildir&#46;

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Bu, şurada önerilen kararlı rol kimliğidir&#58; [Microsoft Learn&#58; Foundry için rol tabanlı erişim denetimi](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)&#46; Yeni bir rol atamasının etkinleşmesi için birkaç dakika bekleyin&#46;

### 4&#46; Adım&#58; `.env` Dosyanızı

Örnek dosyayı kopyalayın&#58;

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

dosyasını açın `.env` ve şu iki değeri doldurun&#58;

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Değişken | Nerede bulunur |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portalı → projeniz → **Genel Bakış** sayfası |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portalı → **Oluştur** → **Modeller** → dağıttığınız modelin dağıtım adı |
| `AZURE_TENANT_ID` (isteğe bağlı) | Token isteklerini projenin dizinine sabitlemek için 3&#46; Adımdaki kiracı kimliğini ayarlayın&#46; Etkin CLI dizininin kullanılmasını istiyorsanız boş bırakın&#46; |

Çoğu ders için hepsi bu kadar! Notebook&#39;lar, `az login` oturumunuz aracılığıyla otomatik olarak kimlik doğrulaması yapar&#46;

### 5&#46; Adım&#58; Python Bağımlılıklarını Yükleme

```bash
pip install -r requirements.txt
```

Bu komutu daha önce oluşturduğunuz sanal ortamda çalıştırın, ardından notebook&#39;un Jupyter kerneli olarak bu ortamı seçin&#46;

### Kurulumunuzu doğrulayın

- [ ] kernel&#39;in ortamında `az account show` komutunu çalıştırın&#46; Şunları ve aboneliği `tenantId` Azure portalında Foundry projesi için gösterilen dizin ve abonelikle karşılaştırın&#46; `id` Kontrol edin&#46;
- [ ] komutunu çalıştırın&#46; `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`Bir zaman damgası, Entra&#39;nın Foundry token&#39;ı verdiğini gösterir; sorgu token&#39;ın kendisini yazdırmaz&#46; Bu işlem proje izinlerini **test** etmez&#46;
- [ ] Bu aboneliğin Foundry kaynağını ve projesini açın&#46; Şunu **Genel Bakış → Proje uç noktası** karşılaştırın&#58; `AZURE_AI_PROJECT_ENDPOINT` dosyanızdaki `.env`hesap ana bilgisayar adı ve `/api/projects/<project-name>`dahil olmak üzere&#46; Dağıtım adını aynı projede kontrol edin&#46; URL tek başına aboneliği veya kiracıyı belirtmez&#46;
- [ ] bir `az login`, `az account set` veya `.env` değişikliğinden sonra Jupyter kernel&#39;ini yeniden başlatın ve notebook&#39;u ilk hücreden çalıştırın&#46; Ön kontrol, yapılandırmayı ve token alımını denetler; ilk agent çalıştırması ise hizmet erişimini denetler&#46; Yardım isterken token&#39;ları veya hassas bilgileri ayıklanmamış hesap çıktılarını paylaşmayın&#46;

## İsteğe Bağlı Kurulum&#58; Foundry IQ (Azure AI Search; 5&#46; ve 16&#46; Dersler)

5&#46; ve 16&#46; derslerde varsayılan olarak bir **bellek içi bilgi tabanı** kullanılır&#46; 5&#46; Ders hiçbir zaman Search hizmetine bağlanmaz&#46; 16&#46; Ders yalnızca **her ikisi** `AZURE_SEARCH_SERVICE_ENDPOINT` de `AZURE_SEARCH_API_KEY` ayarlanmışsa mevcut bir dizini kullanır&#46; Yalnızca dizini sorguladığından **sorgu anahtarı**, kullanın; yönetici anahtarı kullanmayın&#46; Dizin alanları için [16&#46; Dersin önkoşullarına](../16-deploying-scalable-agents/README.md#prerequisites) bakın&#46;

Aşağıdaki RBAC adımları ayrı dizin oluşturma kılavuzu ve kendi kodunuz içindir&#46; Ders notebook&#39;ları için bunları atlayın; bu adımlar 16&#46; Derste anahtarsız Search kullanımını etkinleştirmez&#46;

1. **Rol tabanlı erişimi** Search hizmetinizde etkinleştirin&#58;

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Gerekli rolleri kendinize atayın** (dizinleri oluşturma/yükleme ve sorgulama):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Uç noktayı** dosyanıza `.env` ekleyin&#58;

| Değişken | Nerede bulunur |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portalı → **Azure AI Search** kaynağınız → **Genel Bakış** → URL |
| `AZURE_SEARCH_API_KEY` | İsteğe bağlı 16&#46; Ders tümleştirmesi için&#58; Azure portalı → Search hizmetiniz → **Ayarlar** → **Anahtarlar** → **Sorgu anahtarlarını yönet** |

> **Neden anahtarsız kullanım??** Yönetici anahtarları Search hizmetinize tam yazma erişimi verir ve `.env` dosyaları aracılığıyla sızabilir&#46; RBAC kullanıldığında bunun yerine `az login` kimliğiniz kullanılır — ders notebook&#39;larının kullandığı aynı anahtarsız Entra ID yaklaşımı (üzerinden `AzureCliCredential` / `DefaultAzureCredential`)&#46; Bkz&#46; [Azure AI Search&#39;e roller kullanarak bağlanma](https://learn.microsoft.com/azure/search/search-security-rbac).

Python ve &#46;NET ile tüm dizin oluşturma örnekleri için [Azure AI Search kurulum kılavuzuna](./AzureSearch.md) bakın&#46;

## Doğrudan Azure OpenAI&#39;yi Çağıran Notebook&#39;lar için Ek Kurulum

2&#46; Dersteki Azure OpenAI çeşidi ve 6&#46; Dersteki sistem mesajı not defteri, **Azure OpenAI** bir Foundry projesi üzerinden geçmek yerine doğrudan çağırır&#46; Aşağıdaki değişkenleri yalnızca bunları kullanan örnekler için ayarlayın; bunlar `*-python-agent-framework.ipynb`.

| Değişken | Nereden bulunur |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portalı → **Azure OpenAI** kaynağınız → **Anahtarlar ve Uç Nokta** → Uç Nokta (ör&#46; `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Dağıtılan modelinizin adı (ör&#46; `gpt-5-mini`) Responses API&#39;yi destekleyen |
| `AZURE_OPENAI_API_KEY` | Yalnızca `az login` / Entra ID |

> Responses API, kararlı `/openai/v1/` uç noktasını kullanır; bu nedenle `api-version` gerekli değildir&#46; Anahtarsız Entra ID kimlik doğrulamasını kullanmak için `az login` ile oturum açın&#46;

## Alternatif Sağlayıcı&#58; MiniMax (OpenAI Uyumlu)

[MiniMax](https://platform.minimaxi.com/) geniş bağlamlı modeller sunar (204K tokene kadar) OpenAI uyumlu bir API üzerinden&#46; Microsoft Agent Framework&#39;ün `OpenAIChatClient` OpenAI uyumlu tüm uç noktalarla çalıştığından, kullanan derslerde MiniMax&#39;i doğrudan alternatif olarak kullanabilirsiniz&#58; `OpenAIChatClient`.

Bu değişkenleri dosyanıza ekleyin&#58; `.env` dosya&#58;

| Değişken | Nereden bulunur |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platformu](https://platform.minimaxi.com/) → API Anahtarları |
| `MINIMAX_BASE_URL` | Şunu kullanın&#58; `https://api.minimax.io/v1` (varsayılan değer) |
| `MINIMAX_MODEL_ID` | Kullanılacak modelin adı (ör&#46; `MiniMax-M3`) |

**Örnek modeller**: `MiniMax-M3` (önerilen), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (daha hızlı yanıtlar)&#46; Model adları ve kullanılabilirlik zamanla değişebilir; belirli bir modele erişim hesabınıza bağlı olabilir&#46;

kullanan kod örnekleri `OpenAIChatClient` (ör&#46; 14&#46; Dersteki otel rezervasyonu iş akışı) ayarlandığında MiniMax yapılandırmanızı otomatik olarak algılar ve kullanır&#46; `MINIMAX_API_KEY` ayarlandığında&#46;

## Alternatif Sağlayıcı&#58; Novita AI (OpenAI Uyumlu)

[Novita AI](https://novita.ai/llm-api) açık kaynaklı ve ileri teknoloji LLM&#39;ler için OpenAI uyumlu bir API sunar (DeepSeek, Llama, Qwen ve daha fazlası)&#46; Microsoft Agent Framework&#39;ün `OpenAIChatClient` OpenAI uyumlu tüm uç noktalarla çalıştığından, Novita AI&#39;ı Azure OpenAI veya OpenAI&#39;ın yerine doğrudan alternatif olarak kullanabilirsiniz&#46;

Bu değişkenleri dosyanıza ekleyin&#58; `.env` dosya&#58;

| Değişken | Nereden bulunur |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Kontrol Paneli](https://novita.ai/settings/key-management) → API Anahtarları |
| `NOVITA_BASE_URL` | Şunu kullanın&#58; `https://api.novita.ai/openai/v1` (varsayılan değer) |
| `NOVITA_MODEL_ID` | Kullanılacak modelin adı (ör&#46; `moonshotai/kimi-k3`) |

**Örnek modeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`&#46; Novita AI ayrıca başka birçok açık kaynaklı model ailesini barındırır (Llama, Qwen, GLM ve daha fazlası) — güncel kullanılabilir model listesi ve model kimlikleri için [Novita AI model kitaplığına](https://novita.ai/llm-api) göz atın&#46;

Mevcut örnekler `NOVITA_*` değişkenlerini otomatik olarak kullanmaz&#46; Novita AI&#39;ı kullanmak için, çalıştırdığınız örnekte `OpenAIChatClient` oluştururken bu değerleri açıkça iletin&#46;

## Alternatif Sağlayıcı&#58; Foundry Local (Modelleri Cihazınızda Çalıştırın)

[Foundry Local](https://foundrylocal.ai) dil modellerini indiren, yöneten ve sunan hafif bir çalışma zamanıdır **tamamen kendi makinenizde** OpenAI uyumlu bir API üzerinden — bulut gerekmez&#46;

Microsoft Agent Framework&#39;ün `OpenAIChatClient` OpenAI uyumlu tüm uç noktalarla çalışması sayesinde Foundry Local, Azure OpenAI&#39;a yerel ve doğrudan bir alternatiftir&#46;

**1&#46; Foundry Local&#39;ı yükleyin**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2&#46; Bir modeli indirin ve çalıştırın** (bu işlem yerel hizmeti de başlatır):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3&#46; Python SDK&#39;sını yükleyin** modeli yüklemek ve yerel uç noktayı başlatmak için kullanılan&#58;

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4&#46; Microsoft Agent Framework&#39;ü yerel modelinize yönlendirin:**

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

> **Not:** Foundry Local, OpenAI uyumlu bir **Chat Completions** uç noktası sunar&#46; Bunu yerel geliştirme ve çevrimdışı senaryolarda kullanın&#46; Tüm **Responses API** özellikleri için (durum bilgili konuşmalar vb&#46;), Azure OpenAI veya bir Microsoft Foundry projesi kullanın&#46;

## 8&#46; Ders İçin Ek Kurulum (Bing Grounding İş Akışı)

8&#46; Dersteki koşullu iş akışı örneği **Bing Search ile Grounding&#39;i**. kullanır&#46; Foundry projenize bağlı, ayrıca ücretlendirilen ayrı bir Bing kaynağına ve aracı destekleyen bir model dağıtımına ihtiyaç duyar&#46; Kaynağı hazırlayıp bağlaması için proje yöneticisinden yardım isteyin; not defterlerini günlük olarak kullananların yalnızca mevcut proje bağlantısını kullanma iznine ihtiyacı vardır&#46; Güncel kurulum adımları için bkz&#46; [Bing Search araçlarıyla grounding ajanları](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) &#46;

Örneği çalıştırmayı planlıyorsanız bu değişkeni `.env` içinde ayarlayın&#58;

| Değişken | Nereden bulunur |
|----------|-----------------|
| `BING_CONNECTION_ID` | Foundry projenizde **Bağlantılar&#39;ı**, açın, Bing Search bağlantısını seçin ve projenin bağlantı kimliğinin tamamını kopyalayın&#46; Bkz&#46; [Bing Search kurulum kılavuzu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Sorun Giderme

### “Kiracıda kimlik doğrulaması başarısız oldu” veya AADSTS hataları

Projenin dizinini kontrol edin, ardından `az login --tenant "<tenant-id>"` komutunu çalıştırıp aboneliğini yeniden seçin&#46; Şunu ayarladıysanız&#58; `AZURE_TENANT_ID`, eşleşmesi gerekir&#46; Etkileşimli MFA veya izin istemlerini tamamlayın&#46; Hata devam ederse tanılamak için ilgili AADSTS kodunu kullanın; yeni bir dizin oluşturmak mevcut projeye erişim sağlamaz&#46;

### 401 veya 403 PermissionDenied

Bir **401** genellikle hizmetin belirteci kabul etmediği anlamına gelir&#58; oturum açma bilgilerini, kiracıyı, proje uç noktasını ve belirteç hedef kitlesini şu bölümde kontrol edin&#58; [Kurulumunuzu doğrulayın](#verify-your-setup)&#46; Başarılı belirteç ediniminin ardından görülen bir **403** genellikle oturum açmış sorumluya bu projede **Foundry User** rolünün atanmadığı anlamına gelir&#46; Yeniden denemeden önce geçerli atamayı, kapsamı ve yayılma süresini kontrol edin&#46; Azure OpenAI modelini doğrudan başarıyla çağırabilmek, Foundry Agent Service&#39;e erişiminiz olduğunu kanıtlamaz&#46;

### Terminal çalışıyor ama not defteri çalışmıyor

VS Code&#39;da **Çekirdek Seç** seçeneğini kullanarak yüklediğiniz Python ortamını seçin&#58; `requirements.txt`&#46; Emin değilseniz not defterinde `import sys; print(sys.executable)` değerini kontrol edin&#46; Yerel terminal, uzak çekirdek ve Codespace&#39;in her biri farklı CLI oturumlarına sahip olabilir&#46; Çekirdeğin çalıştığı yerde oturum açın, eski kabuk değişkenlerinin `.env`değerini geçersiz kılmadığını kontrol edin, çekirdeği yeniden başlatın ve ilk hücreden başlayarak yeniden çalıştırın&#46; VS Code Azure hesabı, `az account show`hesabından farklı olabilir; bu not defterleri özellikle sonuncusunu kullanır&#46;

Farklı bir örnek `DefaultAzureCredential`, [kimlik bilgisi zincirini](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) kullanıyorsa, bu zincir CLI&#39;dan önce ortamda yapılandırılmış bir hizmet sorumlusunu, yönetilen kimliği veya önbelleğe alınmış VS Code kimliğini seçebilir&#46; Proje rolüne hangi kimliğin sahip olduğunu kontrol edin&#46; Yerel CLI tabanlı bir alıştırma için, izinleri yanlış kimliğe atamak yerine `AzureCliCredential` kullanın&#46;

### Windows&#39;ta oturum açma penceresi başarısız oluyor veya uzaktan açılamıyor

Windows Web Account Manager (&#40;WAM&#41;) hatası için tarayıcıyla oturum açmayı deneyin&#58; `az config set core.enable_broker_on_windows=false`komutunu çalıştırın, ardından `az login --tenant "<tenant-id>"`&#46; WAM&#39;e geri dönmek için seçeneği `true` olarak ayarlayın&#46; Codespaces, SSH veya tarayıcı bulunmayan başka bir ortamda `az login --tenant "<tenant-id>" --use-device-code` **komutunu uzak terminalde** çalıştırıp yönergeleri izleyin&#46; Bkz&#46; [etkileşimli Azure CLI ile oturum açma](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS&#39;te SSL Sertifikası Doğrulama Hataları

macOS kullanıyorsanız ve buna benzer bir hatayla karşılaşırsanız&#58;

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Bu, Python&#39;un macOS&#39;te sistem SSL sertifikalarına otomatik olarak güvenmemesinden kaynaklanan bilinen bir sorundur&#46; Aşağıdaki çözümleri sırayla deneyin&#58;

**1&#46; Seçenek&#58; Python&#39;ın Install Certificates betiğini çalıştırın (önerilen)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2&#46; Seçenek&#58; `truststore`**

```bash
pip install truststore
```

yükleyip kullanın&#46; Ardından herhangi bir ağ çağrısı yapmadan önce not defterinizin veya betiğinizin başına şunu ekleyin&#58;

```python
import truststore
truststore.inject_into_ssl()
```

## Bir Yerde Takıldınız mı?

Bu kurulumu çalıştırırken herhangi bir sorun yaşarsanız, <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord sunucumuza</a> katılın veya <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">bir sorun kaydı oluşturun</a>.

## Sonraki Ders

Artık bu kursun kodunu çalıştırmaya hazırsınız&#46; Yapay Zeka Ajanları dünyası hakkında daha fazla şey öğrenirken iyi eğlenceler! 

[Yapay Zeka Ajanlarına ve Ajan Kullanım Örneklerine Giriş](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->