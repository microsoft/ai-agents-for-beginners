# AGENTS.md

## Projeye Genel Bakış

Bu depoda, AI Agents for Beginners adlı kapsamlı bir eğitim kursu bulunur; kurs, AI aracıları oluşturmak için gereken her şeyi öğretir. Kurs 18 dersten oluşur (00-18 olarak numaralandırılmıştır) temelleri, tasarım kalıplarını, çerçeveleri, üretime dağıtımı, yerel/cihaz üzerinde çalışan aracıları ve AI aracıları güvenliğini kapsar.

**Temel Teknolojiler:**
- Python 3.12+
- Etkileşimli öğrenme için Jupyter Notebooks
- AI çerçeveleri: Microsoft Agent Framework (MAF)
- Bulut platformu: Microsoft Foundry ve Microsoft Foundry Agent Service

**Mimari:**
- Ders tabanlı yapı (00-18 dizinleri)
- Her ders şunları içerir: README belgeleri, kod örnekleri (Jupyter not defterleri)ve görseller
- Otomatik çeviri sistemi aracılığıyla çok dilli destek
- Derslerdeki Python not defterleri; bulut örneklerinde ağırlıklı olarak Microsoft Agent Framework kullanır, ancak sağlayıcıya özgü ve yerel çalışma zamanı istisnaları da vardır

## Kurulum Komutları

### Ön Koşullar
- Python 3.12 veya üzeri
- Azure aboneliği (Microsoft Foundry için)
- Azure CLI kurulu ve kimlik doğrulaması yapılmış olmalıdır (`az login`)

### İlk Kurulum

1. **Depoyu klonlayın veya forklayın:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python sanal ortamı oluşturup etkinleştirin:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Bağımlılıkları yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ortam değişkenlerini ayarlayın:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Gerekli Ortam Değişkenleri

Şunun için **Microsoft Foundry** (Gerekli):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry proje uç noktası
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Model dağıtım adı (ör. gpt-5-mini)

Ders 16'daki isteğe bağlı arama tümleştirmesi **için**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) hizmet uç noktası
- `AZURE_SEARCH_API_KEY` - Mevcut bir dizin için sorgu anahtarı. Ders 05'teki Python not defteri bellek içi veriler kullanır.

Kimlik doğrulama: Çalıştırın `az login` not defterlerini çalıştırmadan önce (kullanır `AzureCliCredential`).

## Geliştirme İş Akışı

### Jupyter Not Defterlerini Çalıştırma

Her derste farklı çerçeveler için birden fazla Jupyter not defteri bulunur:

1. **Jupyter'ı başlatın:**
   ```bash
   jupyter notebook
   ```

2. **Bir ders dizinine gidin** (ör. `01-intro-to-ai-agents/code_samples/`)

3. **Not defterlerini açıp çalıştırın:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework kullanarak (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework kullanarak (.NET)

### Microsoft Agent Framework ile Çalışma

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure aboneliği gerektirir
- Proje Responses API'si için `FoundryChatClient` kullanır; `as_agent()` portalda bir kaynak değil, işlem içi bir aracı oluşturur.
- Yerleşik gözlemlenebilirlik özellikleriyle üretime hazır
- Dosya adı kalıbı: `*-python-agent-framework.ipynb`

## Test Talimatları

Bu, otomatik testleri olan üretim kodları yerine örnek kodlar içeren bir eğitim deposudur. Kurulumunuzu ve değişikliklerinizi doğrulamak için:

### Elle Test Etme

1. **Python ortamını test edin:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Not defterlerinin çalıştırılmasını test edin:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Ortam değişkenlerini doğrulayın:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Tek Tek Not Defterlerini Çalıştırma

Not defterlerini Jupyter'da açıp hücreleri sırayla çalıştırın. Her not defteri kendi içinde bağımsızdır ve şunları içerir:
- İçe aktarma ifadeleri
- Yapılandırma yükleme
- Örnek aracı uygulamaları
- Markdown hücrelerinde beklenen çıktılar

### Dağıtılan Ajanları Duman Testine Tabi Tutma

Bir aracının Microsoft Foundry'de barındırılan bir ajan olarak dağıtıldığı derslerde (01, 04, 05, 16)depo, duman testi kataloglarını şu konumda içerir: `tests/` bu kataloglar, `.github/workflows/smoke-test.yml` iş akışının [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) eylemi aracılığıyla çalıştırılır. Bunlar dağıtım sonrası hafif bir denetimdir (ajan erişilebilir mi ve temel istem beklentilerine uyuyor mu?)ve Ders 10 ile 16'daki değerlendirme işlem hattını tamamlar. Bkz. [tests/README.md](./tests/README.md) katalog-ders-ajan eşlemesi için. Ders 17, Foundry Local ile yerel olarak çalışır ve barındırılan bir uç noktası yoktur; bu nedenle doğrudan not defteri çalıştırılarak doğrulanır.

## Kod Stili

### Python Kuralları

- **Python Sürümü**: 3.12+
- **Kod Stili**: Standart Python PEP 8 kurallarına uyun
- **Not defterleri**: Kavramları açıklamak için anlaşılır Markdown hücreleri kullanın
- **İçe aktarmalar**: Standart kitaplık, üçüncü taraf ve yerel içe aktarmaları gruplandırın

### Jupyter Not Defteri Kuralları

- Kod hücrelerinden önce açıklayıcı Markdown hücreleri ekleyin
- Referans olması için not defterlerine örnek çıktılar ekleyin
- Ders kavramlarıyla uyumlu, anlaşılır değişken adları kullanın
- Not defterindeki çalıştırma sırasını doğrusal tutun (hücre 1 → 2 → 3...)

### Dosya Düzeni

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Derleme ve Dağıtım

### Belgeleri Derleme

Bu depo belgeler için Markdown kullanır:
- Her ders klasöründeki README.md dosyaları
- Depo kökündeki ana README.md
- GitHub Actions aracılığıyla otomatik çeviri sistemi

### CI/CD İş Akışı

Şurada bulunur: `.github/workflows/`:

1. **co-op-translator.yml** - 50'den fazla dile otomatik çeviri
2. **welcome-issue.yml** - Yeni sorun bildirenleri karşılar
3. **welcome-pr.yml** - Yeni pull request katkıda bulunanlarını karşılar

### Dağıtım

Bu bir eğitim deposudur; dağıtım süreci yoktur. Kullanıcılar:
1. Depoyu forklayın veya klonlayın
2. Not defterlerini yerel olarak ya da GitHub Codespaces'te çalıştırın
3. Örnekleri değiştirip deneyerek öğrenin

## Pull Request Kuralları

### Göndermeden Önce

1. **Değişikliklerinizi test edin:**
   - Etkilenen not defterlerini baştan sona çalıştırın
   - Tüm hücrelerin hatasız çalıştığını doğrulayın
   - Çıktıların uygun olduğunu kontrol edin

2. **Belge güncellemeleri:**
   - Yeni kavramlar ekliyorsanız README.md dosyasını güncelleyin
   - Karmaşık kodlar için not defterlerine açıklamalar ekleyin
   - Markdown hücrelerinin amacı açıkladığından emin olun

3. **Dosya değişiklikleri:**
   - Şunları işlemeye dahil etmeyin: `.env` dosyaları (kullanın `.env.example`)
   - Şunları işleme dahil etmeyin: `venv/` veya `__pycache__/` dizinleri
   - Kavramları gösterdikleri durumlarda not defteri çıktılarını koruyun
   - Geçici dosyaları ve yedek not defterlerini kaldırın (`*-backup.ipynb`)

### PR Başlık Biçimi

Açıklayıcı başlıklar kullanın:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Gerekli Kontroller

- Not defterleri hatasız çalışmalıdır
- README dosyaları açık ve doğru olmalıdır
- Depodaki mevcut kod kalıplarına uyun
- Diğer derslerle tutarlılığı koruyun

## Ek Notlar

### Sık Karşılaşılan Sorunlar

1. **Python sürüm uyuşmazlığı:**
   - Python 3.12+ kullanıldığından emin olun
   - Bazı paketler eski sürümlerde çalışmayabilir
   - Python sürümünü açıkça belirtmek için `python3 -m venv` kullanın

2. **Ortam değişkenleri:**
   - Her zaman oluşturun `.env` şuradan `.env.example`
   - İşleme dahil etmeyin: `.env` dosyasını (dosya, şurada yer alıyor: `.gitignore`)
   - Anahtarsız Entra ID kimlik doğrulaması için `az login` ile oturum açın

3. **Paket çakışmaları:**
   - Yeni bir sanal ortam kullanın
   - Şuradan yükleyin: `requirements.txt` tek tek paketler yerine
   - Bazı not defterleri, Markdown hücrelerinde belirtilen ek paketleri gerektirebilir

4. **Azure hizmetleri:**
   - Azure AI hizmetleri etkin bir abonelik gerektirir
   - Bazı özellikler bölgeye özgüdür
   - Azure OpenAI model dağıtımınızın Responses API'sini desteklediğinden emin olun

### Öğrenme Yolu

Dersleri şu sırayla ilerlemeniz önerilir:
1. **00-course-setup** - Ortam kurulumu için buradan başlayın
2. **01-intro-to-ai-agents** - AI aracılarının temel kavramlarını öğrenin
3. **02-explore-agentic-frameworks** - Farklı çerçeveler hakkında bilgi edinin
4. **03-agentic-design-patterns** - Temel tasarım kalıpları
5. Numaralandırılmış derslere sırayla devam edin

### Çerçeve Seçimi

Hedeflerinize göre çerçeveyi ve çalışma zamanını seçin:
- **Buluttaki Python örneklerinin çoğu**: Microsoft Agent Framework (MAF) ile `FoundryChatClient`; `as_agent()` işlem içi bir aracı oluşturur.
- **İstisnalar**: Bazı örnekler Azure OpenAI'ı doğrudan çağırır, Ders 17 ise Foundry Local kullanır. Ön koşullar için ilgili dersin README dosyasını kontrol edin.
- **Sunucu tarafındaki istem ajanları** açık bir ajan sürümü oluşturma çağrısı gerektirir. Çerçeve kodunu barındırmak ayrı bir dağıtım adımıdır; bkz. Ders 02 ve 16.

### Yardım Alma

- Katılın: [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Ayrıntılı yönlendirme için derslerin README dosyalarını inceleyin
- Ana [README.md](./README.md) dosyasına bakarak kursa genel bir bakış edinin
- Ayrıntılı kurulum talimatları için [Kurs Kurulumu](./00-course-setup/README.md) bölümüne bakın

### Katkıda Bulunma

Bu, katkılara açık bir eğitim projesidir. Katkılarınızı bekliyoruz:
- Kod örneklerini iyileştirin
- Yazım veya hata yanlışlarını düzeltin
- Açıklayıcı yorumlar ekleyin
- Yeni ders konuları önerin
- Başka dillere çevirin

Güncel ihtiyaçlar için [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) bölümüne bakın.

## Projeye Özgü Bağlam

### Çok Dilli Destek

Bu depoda otomatik bir çeviri sistemi kullanılır:
- 50'den fazla dil desteklenir
- Çeviriler `/translations/<lang-code>/` dizinlerinde bulunur
- GitHub Actions iş akışı çeviri güncellemelerini yönetir
- Kaynak dosyalar depo kökünde İngilizcedir

### Ders Yapısı

Her ders tutarlı bir düzen izler:
1. Bağlantı içeren video küçük resmi
2. Yazılı ders içeriği (README.md)
3. Birden fazla çerçevede kod örnekleri
4. Öğrenme hedefleri ve ön koşullar
5. Bağlantılı ek öğrenme kaynakları

### Kod Örneği Adlandırma

Biçim: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Ders 1, MAF Python
- `14-sequential.ipynb` - Ders 14, MAF gelişmiş kalıplar
- `16-python-agent-framework.ipynb` - Ders 16, üretim ortamında müşteri destek ajanı
- `17-local-agent-foundry-local.ipynb` - Ders 17, Foundry Local + Qwen kullanan yerel ajan

### Özel Dizinler

- `translated_images/` - Çeviriler için yerelleştirilmiş görseller
- `images/` - İngilizce içerik için özgün görseller
- `.devcontainer/` - VS Code geliştirme kapsayıcısı yapılandırması
- `.github/` - GitHub Actions iş akışları ve şablonları

### Bağımlılıklar

Şu kaynaktaki temel paketler: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ve kurs tümleştirmeleri
- `azure-ai-projects` - Microsoft Foundry projeleri ve ajan sürümleri
- `azure-identity` - Azure kimlik doğrulaması (AzureCliCredential)
- `azure-search-documents` - Azure AI Search tümleştirmesi
- `mcp[cli]` - Model Context Protocol desteği

İsteğe bağlı uzak A2A istemcileri şunları kullanır: `agent-framework-a2a` ve `a2a-sdk`, ayrı olarak sabitlenmiştir. `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->