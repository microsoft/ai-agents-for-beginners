# Ders Kurulumu

## Giriş

Bu derste, bu kursun kod örneklerini nasıl çalıştıracağınız ele alınacaktır&#46;

## Diğer Katılımcılara Katılın ve Yardım Alın

Deponuzu klonlamaya başlamadan önce [AI Agents For Beginners Discord kanalı](https://aka.ms/ai-agents/discord) kurulumla ilgili yardım almak, kursla ilgili sorularınızı sormak veya diğer katılımcılarla iletişim kurmak için kanala katılın&#46;

## Bu Depoyu Klonlayın veya Çatallayın

Başlamak için lütfen GitHub deposunu klonlayın veya çatallayın&#46; Böylece kodu çalıştırabileceğiniz, test edebileceğiniz ve üzerinde değişiklik yapabileceğiniz kurs materyalinin kendi sürümünü oluşturursunuz!

Bunu şu bağlantıya tıklayarak yapabilirsiniz&#58; <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">depoyu çatallayın</a>

Artık bu kursun çatallanmış kendi sürümünüz şu bağlantıda bulunuyor olmalı&#58;

![Çatallanmış Depo](../../../translated_images/tr/forked-repo.33f27ca1901baa6a.webp)

### Sığ Klonlama (atölye için önerilir / Codespaces)

  >Deponun tamamı büyük olabilir (~3 GB) tam geçmişi ve tüm dosyaları indirdiğinizde&#46; Yalnızca atölyeye katılıyorsanız veya sadece birkaç ders klasörüne ihtiyacınız varsa, sığ klonlama (ya da seyrek klonlama) çok daha az veri indirir&#46;

#### Hızlı sığ klonlama — en az geçmiş, tüm dosyalar

Aşağıdaki komutlarda `<your-username>` yerine kendi deponuzun URL&#39;sini (veya tercih ederseniz ana deponun URL&#39;sini kullanın).

Yalnızca en son işlem geçmişini klonlamak için (küçük indirme):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Belirli bir dalı klonlamak için&#58;

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Kısmi (seyrek) klonlama — en az blob &#43; yalnızca seçili klasörler

Bu işlem kısmi klonlama ve sparse&#45;checkout kullanır (Git 2&#46;25&#43; gerekir; kısmi klonlama desteği olan güncel Git sürümleri önerilir):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Depo klasörüne geçin&#58;

```bash
cd ai-agents-for-beginners
```

Ardından istediğiniz klasörleri belirtin (aşağıdaki örnekte iki klasör gösterilmektedir):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Klonlama ve dosyaları doğrulama işlemlerinden sonra, yalnızca dosyalara ihtiyacınız varsa ve yer açmak istiyorsanız (git geçmişi yok), depo meta verilerini silin (💀geri alınamaz — tüm Git işlevlerini kaybedersiniz):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces kullanımı (büyük indirmeleri yerel makinede önlemek için önerilir)

- Bu depo için yeni bir Codespace oluşturun&#58; [GitHub kullanıcı arayüzü](https://github.com/codespaces).  

- Yeni oluşturulan Codespace&#39;in terminalinde, ihtiyacınız olan ders klasörlerini Codespace çalışma alanına getirmek için yukarıdaki sığ klonlama/veya seyrek klonlama komutlarından birini çalıştırın&#46;
- İsteğe bağlı&#58; Codespaces içinde klonladıktan sonra ek alan kazanmak için &#46;git klasörünü kaldırın (kaldırma komutları için yukarıya bakın).
- Not&#58; Depoyu doğrudan Codespaces&#39;te açmayı tercih ederseniz (ek bir klonlama yapmadan), Codespaces&#39;in devcontainer ortamını oluşturacağını ve yine de ihtiyacınız olandan fazlasını sağlayabileceğini unutmayın&#46;

#### İpuçları

- Düzenleme ve/işlemi yapmak istiyorsanız klonlama URL&#39;sini mutlaka kendi deponuzun URL&#39;siyle değiştirin&#46;
- Daha sonra daha fazla geçmişe veya dosyaya ihtiyacınız olursa bunları getirebilir ya da ek klasörleri içerecek şekilde sparse&#45;checkout ayarını değiştirebilirsiniz&#46;

## Kodu Çalıştırma

Bu kursta, yapay zekâ aracıları geliştirme konusunda uygulamalı deneyim kazanmak için çalıştırabileceğiniz bir dizi Jupyter Notebook sunulmaktadır&#46;

Foundry notebook&#39;ları **Microsoft Agent Framework (MAF)**. `FoundryChatClient` Foundry projenizdeki **Responses API&#39;ye**. Aracı ve Python araçları çekirdekte çalışır; çağrılması `as_agent()` barındırılan bir aracı yayımlamaz&#46;

Aşağıdaki talimatlar `*-python-agent-framework.ipynb` notebook&#39;ları için geçerlidir&#46; Ayrı Azure OpenAI ve yerel model notebook&#39;ları da dahil olmak üzere diğer Python örneklerinin kendi önkoşulları vardır&#46;

## Gereksinimler

- Python 3.12+
  - **NOT**: Python3&#46;12 kurulu değilse yüklediğinizden emin olun&#46; Ardından requirements&#46;txt dosyasındaki doğru sürümlerin yüklenmesi için sanal ortamınızı python3&#46;12 kullanarak oluşturun&#46;
  
    >Örnek

    Python sanal ortamı dizinini oluşturun&#58;

    ```bash
    python -m venv venv
    ```

    Ardından aşağıdakiler için sanal ortamı etkinleştirin&#58;

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- &#46;NET 10&#43;&#58; &#46;NET kullanan örnek kodlar için yüklediğinizden emin olun&#58; [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) veya daha yeni bir sürüm&#46; Ardından, yüklü &#46;NET SDK sürümünüzü kontrol edin&#58;

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Kimlik doğrulama için gereklidir&#46; Şuradan yükleyin&#58; [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure Aboneliği** — Microsoft Foundry ve Microsoft Foundry Agent Service&#39;e erişim için&#46;
- **Microsoft Foundry Projesi** — Dağıtılmış bir modeli olan proje (ör&#46; `gpt-5-mini`)&#46; Bkz&#46; [1&#46; Adım](#step-1-create-a-microsoft-foundry-project) aşağıda&#46;

Bu deponun kök dizinine, kod örneklerini çalıştırmak için gerekli tüm Python paketlerini içeren bir `requirements.txt` dosyası ekledik&#46;

Bunları deponun kök dizinindeki terminalinizde aşağıdaki komutu çalıştırarak yükleyebilirsiniz&#58;

```bash
pip install -r requirements.txt
```

Çakışma ve sorunları önlemek için bir Python sanal ortamı oluşturmanızı öneririz&#46;

## VSCode&#39;u Ayarlama

VSCode&#39;da doğru Python sürümünü kullandığınızdan emin olun&#46;

![görsel](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry ve Microsoft Foundry Agent Service&#39;i Ayarlama

### 1&#46; Adım&#58; Microsoft Foundry Projesi Oluşturma

Notebook&#39;ları çalıştırmak için dağıtılmış bir modeli olan bir Microsoft Foundry **projesine** ihtiyacınız var&#46; Zaten bir projeye erişiminiz varsa 2&#46; Adıma geçin&#46; Yoksa projeyi mevcut Microsoft Foundry deneyiminde oluşturun; hub gerekmez&#46;

1. Şuraya gidin&#58; [ai.azure.com](https://ai.azure.com) ve Azure hesabınızla oturum açın&#46;
2. Şunu seçin&#58; **Proje oluştur** ve projenizi oluşturmak için yönergeleri izleyin&#46;
3. Projede şuraya gidin&#58; **Oluştur** → **Modeller**, desteklenen bir model seçip dağıtın&#46;

### 2&#46; Adım&#58; Proje Uç Noktanızı ve Model Dağıtım Adınızı Alma

Microsoft Foundry portalındaki projenizden&#58;

- **Proje Uç Noktası** — Şuraya gidin&#58; **Genel Bakış** sayfasına gidin ve uç nokta URL&#39;sini kopyalayın&#46;

![Proje Bağlantı Dizesi](../../../translated_images/tr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Dağıtım Adı** — Şuraya gidin&#58; **Oluştur** → **Modeller**, dağıttığınız modeli seçin ve dağıtım adını not edin&#46;

### 3&#46; Adım&#58; Azure&#39;da şu komutla oturum açma&#58; `az login`

Bir terminalde `az login` komutunu çalıştırın **Jupyter çekirdeğinizi çalıştıran makinede veya Codespace&#39;te**. 1&#46; Adım&#39;daki projeyi içeren aboneliği seçin&#46;

#### Kişisel Microsoft hesapları

Kişisel bir Microsoft hesabı (&#40;örneğin `@hotmail.com` veya `@outlook.com`) gibi&#41; Azure ücretsiz ya da kullandıkça öde aboneliğiyle bu notebook&#39;ları kullanabilir&#46; Bir iş veya okul hesabına ya da yeni bir kiracıya **ihtiyacınız** yoktur&#46; Aboneliğiniz zaten genellikle **Varsayılan Dizin**. olarak adlandırılan bir Microsoft Entra kiracısıyla ilişkilendirilmiştir&#46; Yine de kullanılabilir bir model dağıtımına ve kotaya ihtiyacınız vardır; model çağrıları ücretlendirmeye tabi olabilir&#46;

Azure portalında aboneliğinizi içeren dizine geçin ve şunu kopyalayın&#58; **Microsoft Entra ID → Genel Bakış → Kiracı Kimliği**. CLI&#39;da zaten doğru abonelik seçiliyse, `az account show --query tenantId -o tsv` aynı kimliği verir&#46; Aşağıdaki yer tutucuları değiştirin (açılı ayraçlar dahil):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Neden `az login`?** Bu notebook&#39;lar `AzureCliCredential` kullanır; böylece düzenleyicinizde önbelleğe alınmış başka bir hesap yerine seçtiğiniz CLI kimliğini kullanırlar&#46; Model API anahtarı gerekmez&#46; Normalde **bir** iletmezsiniz `--scope`&#58; SDK, hizmet için bir belirteç ister&#46; CLI, Foundry hedef kitlesi için yeniden oturum açmanızı açıkça isterse şunu kullanın&#58; `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`&#46; `https://` önekini koruyun&#46;

#### Öğrenciye projeye erişim izni verme

Bu notebook&#39;ları mevcut bir dağıtıma karşı çalıştırmak için **Foundry User** (önceden **Azure AI User**) rolünü **Foundry projesine**, veya üst kaynağından devralınan eşdeğer veri düzlemi izinlerini kullanın&#46; Bu rol, projede çıkarım yapmayı ve aracı oluşturmayı destekler&#46; Azure kaynağını görüntüleme veya yönetme izni tek başına veri düzlemi erişimi sağlamaz&#46; 1&#46; Adım&#39;da proje oluşturma ve model dağıtma ayrı yönetim görevleridir&#46;

Projenin **Erişim denetimi (IAM bölümünde)**, rol eklemeden önce öğrencinin erişimini kontrol edin&#46; Gerekirse bu kapsamda rol atama izni olan birinden isteyin (örneğin burada **Sahip** rolüne sahip olan birinden) aşağıdaki komutu çalıştırmasını isteyin&#46; Öğrencinin **projenin kiracısındaki kullanıcı nesnesi kimliğini**, kullanın; e&#45;posta adresini, kiracı kimliğini veya abonelik kimliğini değil&#46; Öğrenci oturum açtıktan sonra bu kimliği `az ad signed-in-user show --query id -o tsv`komutuyla alabilir&#46; Projenin tam Azure **kaynak kimliğini** (ile biten `/accounts/<account>/projects/<project>`) şeklinde portal özelliklerinden kopyalayın; bu **değildir** HTTPS uç noktası&#46;

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Bu, şu kaynakta önerilen kararlı rol kimliğidir&#58; [Microsoft Learn&#58; Foundry için rol tabanlı erişim denetimi](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)&#46; Yeni bir atamanın etkili olması için birkaç dakika bekleyin&#46;

### 4&#46; Adım&#58; `.env` Dosyanızı Oluşturma

Örnek dosyayı kopyalayın&#58;

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Dosyasını açın `.env` ve şu iki değeri doldurun&#58;

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Değişken | Nerede bulunur |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portalı → projeniz → **Genel Bakış** sayfası |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portalı → **Oluştur** → **Modeller** → dağıttığınız modelin dağıtım adı |
| `AZURE_TENANT_ID` (isteğe bağlı) | Belirteç isteklerini projenin dizinine sabitlemek için 3&#46; Adım&#39;daki kiracı kimliğini ayarlayın&#46; Etkin CLI dizinini kullanmak için boş bırakın&#46; |

Çoğu ders için hepsi bu kadar! Notebook&#39;lar, `az login` oturumunuz aracılığıyla otomatik olarak kimlik doğrulaması yapar&#46;

### 5&#46; Adım&#58; Python Bağımlılıklarını Yükleme

```bash
pip install -r requirements.txt
```

Bunu daha önce oluşturduğunuz sanal ortamda çalıştırın, ardından bu ortamı notebook&#39;un Jupyter çekirdeği olarak seçin&#46;

### Kurulumunuzu doğrulayın

- [ ] Komutunu `az account show` çekirdek ortamında çalıştırın&#46; Şunları kontrol edin&#58; `tenantId` ve aboneliğin `id` Azure portalında Foundry projesi için gösterilen dizin ve abonelikle eşleştiğini doğrulayın&#46;
- [ ] Komutunu çalıştırın `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`&#46; Zaman damgası, Entra&#39;nın bir Foundry belirteci verdiği anlamına gelir; sorgu, belirtecin kendisini yazdırmaktan kaçınır&#46; Bu işlem **proje izinlerini** test etmez&#46;
- [ ] Bu aboneliğin Foundry kaynağını ve projesini açın&#46; Şunu karşılaştırın&#58; **Genel Bakış → Proje uç noktası** ile `AZURE_AI_PROJECT_ENDPOINT` dosyanızdaki `.env`hesap ana bilgisayar adı ve `/api/projects/<project-name>`değerini&#46; Aynı projedeki dağıtım adını kontrol edin&#46; URL tek başına aboneliği veya kiracıyı tanımlamaz&#46;
- [ ] Bir `az login`, `az account set` veya `.env` düzenlemesinden sonra Jupyter çekirdeğini yeniden başlatın ve notebook&#39;u ilk hücreden çalıştırın&#46; Ön kontrol, yapılandırmayı ve belirteç edinimini denetler; ilk aracı çalıştırma ise hizmet erişimini kontrol eder&#46; Yardım isterken belirteçleri veya sansürlenmemiş hesap çıktılarını paylaşmayın&#46;

## İsteğe Bağlı Kurulum&#58; Foundry IQ (Azure AI Search; 5&#46; ve 16&#46; Dersler)

5&#46; ve 16&#46; Derslerde varsayılan olarak **bellek içi bilgi tabanı** kullanılır&#46; 5&#46; Ders hiçbir zaman bir Search hizmetine bağlanmaz&#46; 16&#46; Ders, yalnızca **her ikisi de** `AZURE_SEARCH_SERVICE_ENDPOINT` ve `AZURE_SEARCH_API_KEY` ayarlanmışsa mevcut bir dizine geçiş yapar&#46; Yalnızca dizini sorgular; bu nedenle bir **sorgu anahtarı**, kullanın, yönetici anahtarı değil&#46; Dizin alanları için bkz&#46; [16&#46; Dersin önkoşulları](../16-deploying-scalable-agents/README.md#prerequisites) &#46;

Aşağıdaki RBAC adımları ayrı dizin oluşturma kılavuzu ve kendi kodunuz içindir&#46; Ders notebook&#39;ları için bunları atlayın; bunlar 16&#46; Derste anahtarsız Search kullanımını etkinleştirmez&#46;

1. **Rol tabanlı erişimi etkinleştirin** Search hizmetinizde&#58;

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Gerekli rolleri kendinize atayın** (oluşturma/dizinleri yükleme ve sorgulama):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Uç noktayı ekleyin** dosyanıza `.env` &#58;

| Değişken | Nerede bulunur |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portalı → **Azure AI Search** kaynağınız → **Genel Bakış** → URL |
| `AZURE_SEARCH_API_KEY` | İsteğe bağlı 16&#46; Ders tümleştirmesi için&#58; Azure portalı → Search hizmetiniz → **Ayarlar** → **Anahtarlar** → **Sorgu anahtarlarını yönet** |

> **Neden anahtarsız?** Yönetici anahtarları Search hizmetinize tam yazma erişimi verir ve `.env` dosyaları aracılığıyla sızabilir&#46; RBAC ile bunun yerine `az login` kimliğiniz kullanılır; bu, kurs notebook&#39;larının kullandığı anahtarsız Entra ID düzeninin aynısıdır (aracılığıyla `AzureCliCredential` / `DefaultAzureCredential`)&#46; Bkz&#46; [Azure AI Search&#39;e rolleri kullanarak bağlanma](https://learn.microsoft.com/azure/search/search-security-rbac).

Python ve &#46;NET&#39;te tam dizin oluşturma örnekleri için [Azure AI Search kurulum kılavuzuna](./AzureSearch.md) bakın&#46;

## Doğrudan Azure OpenAI Çağıran Notebook&#39;lar için Ek Kurulum

Lesson 2'deki Azure OpenAI varyantı ve Lesson 6'daki sistem mesajı not defteri çağrı yapar **Azure OpenAI'yi** bir Foundry projesi üzerinden geçmek yerine doğrudan. Yalnızca kullanan örnekler için aşağıdaki değişkenleri ayarlayın; bunlar `*-python-agent-framework.ipynb`.

| Değişken | Nereden bulunur |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portalı → **Azure OpenAI** kaynağınız → **Anahtarlar ve Uç Nokta** → Uç Nokta (ör. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Dağıtılan modelinizin adı (ör. `gpt-5-mini`) Responses API'yi destekleyen |
| `AZURE_OPENAI_API_KEY` | İsteğe bağlı — yalnızca anahtar tabanlı kimlik doğrulamayı `az login` / Entra ID |

> Responses API, kararlı `/openai/v1/` uç noktasını kullanır; bu nedenle `api-version` gerekli değildir. Anahtarsız Entra ID kimlik doğrulamasını kullanmak için `az login` ile oturum açın.

## Alternatif Sağlayıcı: MiniMax (OpenAI Uyumlu)

[MiniMax](https://platform.minimaxi.com/) geniş bağlamlı modeller sunar (204K tokene kadar) OpenAI uyumlu bir API üzerinden. Microsoft Agent Framework'ün `OpenAIChatClient` herhangi bir OpenAI uyumlu uç noktayla çalıştığından, kullanan derslerde MiniMax'i doğrudan yerine kullanabilirsiniz `OpenAIChatClient`.

Bu değişkenleri `.env` dosyanıza ekleyin:

| Değişken | Nereden bulunur |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platformu](https://platform.minimaxi.com/) → API Anahtarları |
| `MINIMAX_BASE_URL` | Kullanın `https://api.minimax.io/v1` (varsayılan değer) |
| `MINIMAX_MODEL_ID` | Kullanılacak model adı (ör. `MiniMax-M3`) |

**Örnek modeller**: `MiniMax-M3` (önerilen), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (daha hızlı yanıtlar). Model adları ve kullanılabilirlik zaman içinde değişebilir; belirli bir modele erişim hesabınıza bağlı olabilir.

Kullanan kod örnekleri `OpenAIChatClient` (ör. Ders 14 otel rezervasyonu iş akışı) ayarlandığında MiniMax yapılandırmanızı otomatik olarak algılar ve kullanır `MINIMAX_API_KEY` .

## Alternatif Sağlayıcı: Novita AI (OpenAI Uyumlu)

[Novita AI](https://novita.ai/llm-api) açık kaynaklı ve son teknoloji LLM'ler için OpenAI uyumlu bir API sunar (DeepSeek, Llama, Qwen ve daha fazlası). Microsoft Agent Framework'ün `OpenAIChatClient` herhangi bir OpenAI uyumlu uç noktayla çalışması sayesinde, Novita AI'ı Azure OpenAI veya OpenAI yerine doğrudan kullanabilirsiniz.

Bu değişkenleri `.env` dosyanıza ekleyin:

| Değişken | Nereden bulunur |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Panosu](https://novita.ai/settings/key-management) → API Anahtarları |
| `NOVITA_BASE_URL` | Kullanın `https://api.novita.ai/openai/v1` (varsayılan değer) |
| `NOVITA_MODEL_ID` | Kullanılacak model adı (ör. `moonshotai/kimi-k3`) |

**Örnek modeller**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI ayrıca birçok başka açık kaynaklı model ailesini de barındırır (Llama, Qwen, GLM ve daha fazlası) — güncel kullanılabilir modeller ve model kimlikleri listesi için [Novita AI model kitaplığına](https://novita.ai/llm-api) göz atın.

Mevcut örnekler, `NOVITA_*` değişkenlerini otomatik olarak kullanmaz. Novita AI'ı kullanmak için, çalıştırdığınız örnekte `OpenAIChatClient` oluştururken bu değerleri açıkça iletin.

## Alternatif Sağlayıcı: Foundry Local (Modelleri Cihazınızda Çalıştırın)

[Foundry Local](https://foundrylocal.ai) dil modellerini indirip yöneten ve sunan hafif bir çalışma zamanıdır **tamamen kendi makinenizde** OpenAI uyumlu bir API üzerinden — bulut gerekmez.

Microsoft Agent Framework'ün `OpenAIChatClient` herhangi bir OpenAI uyumlu uç noktayla çalışması sayesinde Foundry Local, Azure OpenAI'ın yerine kullanılabilecek yerel bir alternatiftir.

**1. Foundry Local'ı yükleyin**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Bir modeli indirip çalıştırın** (bu işlem yerel hizmeti de başlatır):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK'sını yükleyin** modeli yüklemek ve yerel uç noktayı başlatmak için kullanılır:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework'ü yerel modelinize yönlendirin:**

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

> **Not:** Foundry Local, OpenAI uyumlu bir **Chat Completions** uç noktası sunar. Bunu yerel geliştirme ve çevrimdışı senaryolar için kullanın. Tam **Responses API** özellik kümesi için (durum bilgisi olan konuşmalar vb.), Azure OpenAI'ı veya bir Microsoft Foundry projesini kullanın.

## Ders 8 için Ek Kurulum (Bing Grounding İş Akışı)

Ders 8'deki koşullu iş akışı örneği **Bing Search ile Grounding'i**. kullanır. Bunun için Foundry projenize bağlı, ücretli ayrı bir Bing kaynağı ve aracı destekleyen bir model dağıtımı gerekir. Kaynağı sağlamak ve bağlamak için bir proje yöneticisinden yardım isteyin; günlük not defteri kullanıcılarının yalnızca mevcut proje bağlantısını kullanma iznine sahip olması yeterlidir. Bkz. [Bing Search araçlarıyla grounding ajanları](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) güncel kurulum adımları için.

Örneği çalıştırmayı planlıyorsanız bu değişkeni `.env` içinde ayarlayın:

| Değişken | Nereden bulunur |
|----------|-----------------|
| `BING_CONNECTION_ID` | Foundry projenizde **Bağlantılar'ı**, açın, Bing Search bağlantısını seçin ve proje bağlantısı kimliğinin tamamını kopyalayın. Bkz. [Bing Search kurulum kılavuzu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Sorun Giderme

### “Kiracıda kimlik doğrulama başarısız oldu” veya AADSTS hataları

Projenin dizinini kontrol edin, ardından `az login --tenant "<tenant-id>"` çalıştırıp aboneliğini yeniden seçin. Ayarladıysanız `AZURE_TENANT_ID`, bunun eşleşmesi gerekir. Etkileşimli MFA veya izin istemlerini tamamlayın. Hata devam ederse tanılama için belirli AADSTS kodunu kullanın; yeni bir dizin oluşturmak mevcut projeye erişim sağlamaz.

### 401 veya 403 PermissionDenied

Bir **401** genellikle hizmetin belirteci kabul etmediği anlamına gelir: oturum açma bilgilerini, kiracıyı, proje uç noktasını ve belirteç hedef kitlesini kontrol edin: [Kurulumunuzu doğrulayın](#verify-your-setup). Başarılı belirteç alımının ardından görülen bir **403** genellikle oturum açmış sorumlunun projede **Foundry Kullanıcısı** rolüne sahip olmadığı anlamına gelir. Yeniden denemeden önce etkin atamayı, kapsamı ve yayılma süresini kontrol edin. Azure OpenAI modeline doğrudan yapılan başarılı bir çağrı, Foundry Agent Service'e erişimin olduğunu kanıtlamaz.

### Terminal çalışıyor ancak not defteri çalışmıyor

VS Code'da **Çekirdeği Seç** seçeneğini kullanarak yüklediğiniz Python ortamını seçin `requirements.txt`. Emin değilseniz not defterinde `import sys; print(sys.executable)` kontrol edin. Yerel terminal, uzak çekirdek ve Codespace'in her birinde farklı CLI oturumları olabilir. Çekirdeğin çalıştığı yerde oturum açın, eski kabuk değişkenlerinin üzerine yazmadığını kontrol edin `.env`, çekirdeği yeniden başlatın ve ilk hücreden itibaren yeniden çalıştırın. VS Code Azure hesabı, `az account show`değerinden farklı olabilir; bu not defterleri özellikle ikincisini kullanır.

Farklı bir örnek `DefaultAzureCredential`, [kimlik bilgisi zincirini](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) kullanıyorsa bu zincir CLI'dan önce ortamda yapılandırılmış bir hizmet sorumlusunu, yönetilen kimliği veya önbelleğe alınmış VS Code kimliğini seçebilir. Proje rolüne hangi kimliğin sahip olduğunu kontrol edin. Yerel CLI tabanlı bir alıştırma için `AzureCliCredential` yanlışlıkla seçilen bir kimliğe izin atamak yerine bunu kullanın.

### Windows'ta oturum açma penceresi başarısız oluyor veya uzaktan açılamıyor

Windows Web Account Manager (WAM) hatası için tarayıcıyla oturum açmayı deneyin: `az config set core.enable_broker_on_windows=false`çalıştırın, ardından `az login --tenant "<tenant-id>"`çalıştırın. WAM'i geri yüklemek için seçeneği `true` olarak ayarlayın. Codespaces, SSH veya tarayıcısı olmayan başka bir ortamda `az login --tenant "<tenant-id>" --use-device-code` **uzak terminalde** çalıştırın ve yönergelerini izleyin. Bkz. [etkileşimli Azure CLI oturum açma](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS'te SSL Sertifikası Doğrulama Hataları

macOS kullanıyorsanız ve şöyle bir hatayla karşılaşırsanız:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Bu, macOS'te Python ile ilgili bilinen bir sorundur; sistemin SSL sertifikaları otomatik olarak güvenilir kabul edilmez. Aşağıdaki çözümleri sırasıyla deneyin:

**Seçenek 1: Python'ın Sertifikaları Yükle betiğini çalıştırın (önerilen)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Seçenek 2: `truststore`**

```bash
pip install truststore
```

yükleyip kullanın. Ardından herhangi bir ağ çağrısı yapmadan önce not defterinizin veya betiğinizin başına şunu ekleyin:

```python
import truststore
truststore.inject_into_ssl()
```

## Bir Yerde Takıldınız mı?

Bu kurulumu çalıştırırken herhangi bir sorunla karşılaşırsanız <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord sunucumuza</a> katılın veya <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">bir sorun kaydı oluşturun</a>.

## Sonraki Ders

Artık bu kursun kodunu çalıştırmaya hazırsınız. Yapay Zekâ Ajanları dünyası hakkında daha fazla şey öğrenirken iyi eğlenceler! 

[Yapay Zekâ Ajanlarına ve Ajan Kullanım Örneklerine Giriş](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->