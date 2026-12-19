# AGENTS.md

## Projeye Genel Bakış

Bu depo, AI Agent'ları oluşturmak için gereken her şeyi öğreten kapsamlı bir eğitim kursu olan "Yeni Başlayanlar İçin AI Agent'ları"nı içerir. Kurs 18 dersten oluşur (00-18 olarak numaralandırılmış) temelleri, tasarım kalıplarını, çerçeveleri, üretime dağıtımı, yerel/cihaz üzerindeki agent'ları ve AI agent'larının güvenliğini kapsar.

**Temel Teknolojiler:**
- Python 3.12+
- Etkileşimli öğrenme için Jupyter Notebooks
- AI çerçeveleri: Microsoft Agent Framework (MAF)
- Bulut platformu: Microsoft Foundry ve Microsoft Foundry Agent Service

**Mimari:**
- Ders tabanlı yapı (00-18 dizinleri)
- Her ders şunları içerir: README belgeleri, kod örnekleri (Jupyter notebook'ları)ve görseller
- Otomatik çeviri sistemi aracılığıyla çok dilli destek
- Dersler boyunca Python notebook'ları; bulut örneklerinde çoğunlukla Microsoft Agent Framework kullanılır, sağlayıcıya özgü ve yerel çalışma zamanı istisnaları bulunur

## Kurulum Komutları

### Ön Koşullar
- Python 3.12 veya üzeri
- Azure aboneliği (Microsoft Foundry için)
- Azure CLI yüklü ve kimlik doğrulaması yapılmış olmalı (`az login`)

### İlk Kurulum

1. **Depoyu klonlayın veya çatallayın:**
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

Şunlar için **Microsoft Foundry** (Gerekli):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry proje uç noktası
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Model dağıtım adı (ör. gpt-5-mini)

Şunlar için **Ders 16'daki isteğe bağlı arama entegrasyonu**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) hizmet uç noktası
- `AZURE_SEARCH_API_KEY` - Mevcut bir dizine ait sorgu anahtarı. Ders 05 Python notebook'u bellek içi verileri kullanır.

Kimlik doğrulama: Çalıştırın `az login` notebook'ları çalıştırmadan önce (şunu kullanır `AzureCliCredential`).

## Geliştirme İş Akışı

### Jupyter Notebook'larını Çalıştırma

Her ders, farklı çerçevelere yönelik birden çok Jupyter notebook'u içerir:

1. **Jupyter'ı başlatın:**
   ```bash
   jupyter notebook
   ```

2. **Bir ders dizinine gidin** (ör. `01-intro-to-ai-agents/code_samples/`)

3. **Notebook'ları açın ve çalıştırın:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework kullanarak (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework kullanarak (.NET)

### Microsoft Agent Framework ile Çalışma

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure aboneliği gerektirir
- Şunu kullanır `FoundryChatClient` proje Responses API'si için; `as_agent()` portal kaynağı değil, işlem içi bir agent oluşturur.
- Yerleşik gözlemlenebilirlik özellikleriyle üretime hazır
- Dosya kalıbı: `*-python-agent-framework.ipynb`

## Test Talimatları

Bu, otomatik testlere sahip üretim kodu yerine örnek kodlar içeren bir eğitim deposudur. Kurulumunuzu ve değişikliklerinizi doğrulamak için:

### Elle Test Etme

1. **Python ortamını test edin:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Notebook'un çalıştırılmasını test edin:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Ortam değişkenlerini doğrulayın:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Tekil Notebook'ları Çalıştırma

Notebook'ları Jupyter'da açın ve hücreleri sırayla çalıştırın. Her notebook kendi içinde tamamlanmıştır ve şunları içerir:
- İçe aktarma ifadeleri
- Yapılandırma yükleme
- Örnek agent uygulamaları
- Markdown hücrelerinde beklenen çıktılar

### Dağıtılmış Agent'ları Duman Testine Tabi Tutma

Bir agent'ın Microsoft Foundry tarafından barındırılan agent olarak dağıtıldığı derslerde (01, 04, 05, 16), depo şu konumda duman testi katalogları sunar: `tests/` bu kataloglar `.github/workflows/smoke-test.yml` iş akışı tarafından [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) eylemi aracılığıyla çalıştırılır. Bunlar dağıtım sonrası hafif bir kontrol adımıdır: (agent'a erişilebiliyor mu ve temel istem beklentilerini karşılıyor mu?), Ders 10 ve 16'daki değerlendirme hattını tamamlar. Bkz. [testler/README.md](./tests/README.md) katalog-ders-agent eşlemesi için. Ders 17, Foundry Local ile yerel olarak çalışır ve barındırılan bir uç noktası yoktur; bu nedenle doğrudan notebook'u çalıştırılarak doğrulanır.

## Kodlama Stili

### Python Kuralları

- **Python Sürümü**: 3.12+
- **Kodlama Stili**: Standart Python PEP 8 kurallarına uyun
- **Notebook'lar**: Kavramları açıklamak için anlaşılır markdown hücreleri kullanın
- **İçe Aktarmalar**: Standart kitaplık, üçüncü taraf ve yerel içe aktarmaları gruplandırın

### Jupyter Notebook Kuralları

- Kod hücrelerinden önce açıklayıcı markdown hücreleri ekleyin
- Başvuru amacıyla notebook'lara örnek çıktılar ekleyin
- Derslerdeki kavramlarla uyumlu, anlaşılır değişken adları kullanın
- Notebook çalıştırma sırasını doğrusal tutun (hücre 1 → 2 → 3...)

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

### CI/CD Hattı

Şurada bulunur: `.github/workflows/`:

1. **co-op-translator.yml** - 50'den fazla dile otomatik çeviri
2. **welcome-issue.yml** - Yeni sorun oluşturanlara hoş geldiniz der
3. **welcome-pr.yml** - Yeni pull request katkıda bulunanlarına hoş geldiniz der

### Dağıtım

Bu bir eğitim deposudur; dağıtım süreci yoktur. Kullanıcılar:
1. Depoyu çatallayın veya klonlayın
2. Notebook'ları yerel olarak ya da GitHub Codespaces'te çalıştırın
3. Örnekleri değiştirip deneyerek öğrenin

## Pull Request Kuralları

### Göndermeden Önce

1. **Değişikliklerinizi test edin:**
   - Etkilenen notebook'ları baştan sona çalıştırın
   - Tüm hücrelerin hatasız çalıştığını doğrulayın
   - Çıktıların uygun olduğunu kontrol edin

2. **Belge güncellemeleri:**
   - Yeni kavramlar ekliyorsanız README.md dosyasını güncelleyin
   - Karmaşık kodlar için notebook'lara yorum ekleyin
   - Markdown hücrelerinin amacı açıkladığından emin olun

3. **Dosya değişiklikleri:**
   - Şunları işlemekten kaçının: `.env` dosyaları (kullanın `.env.example`)
   - Şunları işlemeyin: `venv/` veya `__pycache__/` dizinleri
   - Kavramları gösterdiklerinde notebook çıktıları kalsın
   - Geçici dosyaları ve yedek notebook'ları kaldırın (`*-backup.ipynb`)

### PR Başlık Biçimi

Açıklayıcı başlıklar kullanın:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Gerekli Kontroller

- Notebook'lar hatasız çalışmalıdır
- README dosyaları anlaşılır ve doğru olmalıdır
- Depodaki mevcut kod kalıplarına uyun
- Diğer derslerle tutarlılığı koruyun

## Ek Notlar

### Sık Karşılaşılan Sorunlar

1. **Python sürümü uyuşmazlığı:**
   - Python 3.12+ kullanıldığından emin olun
   - Bazı paketler eski sürümlerde çalışmayabilir
   - Python sürümünü açıkça belirtmek için `python3 -m venv` kullanın

2. **Ortam değişkenleri:**
   - Her zaman şunu oluşturun: `.env` şuradan `.env.example`
   - Şunu işlemeyin: `.env` dosya (şurada bulunduğundan `.gitignore`)
   - Şununla oturum açın: `az login` anahtarsız Entra ID kimlik doğrulaması için

3. **Paket çakışmaları:**
   - Yeni bir sanal ortam kullanın
   - Şuradan yükleyin: `requirements.txt` paketleri tek tek yüklemek yerine
   - Bazı notebook'lar, markdown hücrelerinde belirtilen ek paketleri gerektirebilir

4. **Azure hizmetleri:**
   - Azure AI hizmetleri etkin bir abonelik gerektirir
   - Bazı özellikler bölgeye özeldir
   - Azure OpenAI model dağıtımınızın Responses API'sini desteklediğinden emin olun

### Öğrenme Yolu

Dersler için önerilen ilerleme sırası:
1. **00-course-setup** - Ortam kurulumu için buradan başlayın
2. **01-intro-to-ai-agents** - AI agent'larının temellerini öğrenin
3. **02-explore-agentic-frameworks** - Farklı çerçeveler hakkında bilgi edinin
4. **03-agentic-design-patterns** - Temel tasarım kalıpları
5. Numaralandırılmış derslerde sırasıyla ilerleyin

### Çerçeve Seçimi

Hedeflerinize göre çerçeve ve çalışma zamanı seçin:
- **Bulut için Python örneklerinin çoğu**: Microsoft Agent Framework (MAF) ile birlikte `FoundryChatClient`; `as_agent()` işlem içi bir agent oluşturur.
- **İstisnalar**: Bazı örnekler Azure OpenAI'ı doğrudan çağırır ve Ders 17 Foundry Local'ı kullanır. Ön koşullar için ilgili dersin README dosyasını kontrol edin.
- **Sunucu tarafındaki istem agent'ları** açıkça bir agent sürümü oluşturma çağrısı gerektirir. Çerçeve kodunu barındırmak ayrı bir dağıtım adımıdır; bkz. Ders 02 ve 16.

### Yardım Alma

- Şuraya katılın: [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Belirli yönergeler için ders README dosyalarını inceleyin
- Ana [README.md](./README.md) dosyasına bakarak kursa genel bakış edinin
- Ayrıntılı kurulum talimatları için [Kurs Kurulumu](./00-course-setup/README.md) bölümüne bakın

### Katkıda Bulunma

Bu, eğitime yönelik açık bir projedir. Katkılarınızı bekliyoruz:
- Kod örneklerini iyileştirin
- Yazım veya hataları düzeltin
- Açıklayıcı yorumlar ekleyin
- Yeni ders konuları önerin
- Başka dillere çeviri yapın

Güncel ihtiyaçlar için [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) bölümüne bakın.

## Projeye Özgü Bağlam

### Çok Dilli Destek

Bu depo otomatik bir çeviri sistemi kullanır:
- 50'den fazla dil desteklenir
- Çeviriler şu dizinlerdedir: `/translations/<lang-code>/` dizinleri
- GitHub Actions iş akışı çeviri güncellemelerini yönetir
- Kaynak dosyalar, depo kökünde İngilizcedir

### Ders Yapısı

Her ders tutarlı bir düzen izler:
1. Bağlantı içeren video küçük resmi
2. Yazılı ders içeriği (README.md)
3. Birden çok çerçevede kod örnekleri
4. Öğrenme hedefleri ve ön koşullar
5. Bağlantı verilen ek öğrenme kaynakları

### Kod Örneği Adlandırma

Biçim: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Ders 1, MAF Python
- `14-sequential.ipynb` - Ders 14, MAF gelişmiş kalıpları
- `16-python-agent-framework.ipynb` - Ders 16, üretim ortamına yönelik müşteri destek agent'ı
- `17-local-agent-foundry-local.ipynb` - Ders 17, Foundry Local + Qwen kullanan yerel agent

### Özel Dizinler

- `translated_images/` - Çeviriler için yerelleştirilmiş görseller
- `images/` - İngilizce içerik için orijinal görseller
- `.devcontainer/` - VS Code geliştirme kapsayıcısı yapılandırması
- `.github/` - GitHub Actions iş akışları ve şablonları

### Bağımlılıklar

Şu temel paketler: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ve kurs entegrasyonları
- `azure-ai-projects` - Microsoft Foundry projeleri ve agent sürümleri
- `azure-identity` - Azure kimlik doğrulaması (AzureCliCredential)
- `azure-search-documents` - Azure AI Search entegrasyonu
- `mcp[cli]` - Model Context Protocol desteği

İsteğe bağlı uzak A2A istemcileri şunları kullanır: `agent-framework-a2a` ve `a2a-sdk`; bunlar ayrı ayrı sabitlenmiştir `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->