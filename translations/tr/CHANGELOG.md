# Değişiklik Günlüğü

Şu konudaki kayda değer tüm değişiklikler **Yeni Başlayanlar için Yapay Zekâ Aracıları** kursu bu dosyada belgelenmiştir.

## [Released] — 2026-12-07

### Eklendi

- **Kişisel hesapla Azure'da oturum açma yönergeleri** şuraya [Kurs Kurulumu](./00-course-setup/README.md), kiracı seçimi, isteğe bağlı kiracı sabitleme, Foundry projesine erişim, kurulum doğrulaması ve kimlik doğrulama sorunlarını giderme dahil.
- **Çalıştırılabilir Foundry istem aracısı ve Copilot harness örnekleri** Ders 02'ye; istem, barındırılan ve diğer Microsoft aracı türlerini karşılaştıran yönergelerle birlikte eklendi.
- **İsteğe bağlı uzak A2A bağımlılıkları** şuraya [Ders 11](./11-agentic-protocols/README.md)'e eklendi; iş akışı not defteri süreç içi iş birliğini gösterdiği için varsayılan kurs kurulumundan ayrı tutuldu.
- **Ders 08'deki eşzamanlı seyahat örneği düzeltildi** böylece planlayıcı bağımsız çalışıyor, akışla gelen her yanıt yürütücü kimliğiyle etiketleniyor ve kılavuz not defterinin fan-out grafiğiyle eşleşerek sıralı bağımlılığın ne zaman kullanılacağını açıklıyor.

### Değiştirildi

- **Kursun genel bakışı ve öğrenme yönergeleri yenilendi** ana README'de ve [Çalışma Kılavuzu'nda](./STUDY_GUIDE.md)Foundry, doğrudan Azure OpenAI ve yerel sağlayıcı yolları açıklığa kavuşturuldu ve ders ön koşullarına bağlantılar eklendi.
- **Foundry destekli Python Agent Framework not defterlerinin kimlik doğrulaması standartlaştırıldı** isteğe bağlı kiracı hedefleme ve uygulanabilir ön kontrollerle Azure CLI kimlik bilgileri kullanılacak şekilde. Canlı Azure ayarları veya kimlik bilgileri eklenmedi.
- **Varsayılan SDK bağımlılık sabitlemeleri güncellendi** ve isteğe bağlı A2A bağdaştırıcısı ile SDK ayrı olarak belgelendi `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Ders 11 MCP sunucusu MCP SDK 2.x'e taşındı `MCPServer` API'sine**, doğrudan istemcisi yenilendi `streamable_http_client`ve Chainlit demosunun MCP 1.x bağımlılık kümesi yalıtıldı. Protokol örneği, kullanımdan kaldırılmış sunucu tarafından başlatılan örnekleme veya günlük kaydı bildirimleri olmadan ilerleme ve bilgi isteme işlemlerini gösteriyor.
- **Duman testindeki yetkilendirme yönergeleri düzeltildi** iş yükü kimliği için geliştiricinin Foundry User rolü yerine Foundry Agent Consumer kullanılacak şekilde.

### Doğrulama ve sınırlamalar

- Mevcut kök ve yalıtılmış Chainlit bağımlılık kümeleri başarıyla çözümlendi `pip install --dry-run`; yayımlanan paket dizinleri, sabitlenmiş Agent Framework, Azure ve MCP sürümlerinin güncel olduğunu doğruladı.
- Altı MCP olay deposu testi geçti. MCP SDK 2.3.0 üzerinde yapılan döngü geri adresi entegrasyon çalıştırmasında araçlar listelendi, bilgi isteme kabul edildi, sunucudaki üç aracın tümü çalıştırıldı ve ilerleme geri çağrıları alındı; eşzamanlı seyahat grafiği de yerel test aracıları kullanılarak Agent Framework Core 1.26.0 üzerinde geçti.
- Önceki canlı doğrulamada on temel Python Agent Framework not defteri ile Ders 02 istem aracısı ve harness örnekleri incelendi ve beş odaklı kimlik doğrulama testi geçti. Bu doğrulama mevcut bağımlılık yenilemesinden önce yapıldı ve tüm not defterlerinin mevcut sabitlemelerle geçtiğini göstermez.
- İsteğe bağlı A2A paket çifti bağımlılık denetimlerinden ve yerel istemci oluşturma işleminden geçti. Uzak A2A birlikte çalışabilirliği test edilmedi.
- Kişisel hesapla oturum açma, barındırılan Foundry yürütmesi, Azure destekli not defteri çalıştırmaları, Ders 08 Bing bağlantısı iş akışı ve barındırılan aracı dağıtımı canlı olarak test edilmedi; Ders 08'in iş akışı yerel test aracılarıyla çalıştırıldı.
- Canlı proje ayarları veya kimlik bilgileri eklenmedi ve çeviri dosyaları değiştirilmedi.

## [Released] — 2026-12-02

### Eklendi

- **Microsoft aracı türlerine genel bakış** şuraya [Ders 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot bildirime dayalı/özel altyapı aracıları ile Microsoft Foundry istem, ses tabanlı istem ve barındırılan aracıları için karşılaştırma tabloları; Microsoft Copilot harness (önizleme) çalışma zamanı yönergeleri; seçim kılavuzu ve üç bilgi kontrolü sorusu.
- **Çapraz bağlantılar** şuradan [Ders 01](./01-intro-to-ai-agents/README.md), [Ders 14](./14-microsoft-agent-framework/README.md)ve [Ders 16](./16-deploying-scalable-agents/README.md)ile Ders 12 ve 13'teki bağlam mühendisliği ve belleğe bağlantılar eklendi.

### Değiştirildi

- **Ders 02'deki hizmet yönergeleri** artık Microsoft Foundry Agent Service'i kullanıyor (eski adıyla Azure AI Agent Service); genel önizleme ifadesi kaldırıldı, kursun V2 yığını eski thread/run SDK örneklerinden ayrıştırıldı ve güncel belgelere bağlantı verildi.
- **Ders 16 barındırma yönergeleri** barındırılan bir aracıda orkestrasyonun sahibi olmayı, bir istem aracısında Foundry tarafından yönetilen orkestrasyondan artık ayırıyor. Microsoft Copilot harness önizlemesi üretim iş yükleri için önerilmez.
- **Güncel kaynaklardaki düzeltmeler** desteklenen Microsoft 365 bildirime dayalı aracı senaryoları için önerilen profesyonel kod yolunun Work IQ Dev Tools olduğunu ve Copilot Studio'nun standart harness aracısından harness destekli aracı oluşturma seçeneğini içeriyor.

### Notlar ve bilinen sınırlamalar

- Foundry bildirime dayalı iş akışları (önizlemesi) şu tarihte kullanımdan kaldırıldı: **1 Aralık 2026**; ; genel bakış, Microsoft Agent Framework kod tabanlı orkestrasyonuna ve geçiş yönergelerine yönlendiriyor.
- Kaynaklar şu tarihte kontrol edildi: **2 Aralık 2026**. Kod örnekleri, not defterleri, bağımlılıklar ve CI değişmedi. Çeviriler ve çevrilmiş görseller, birleştirme sonrasında Co-op Translator'a bırakıldı.

## [Released] — 2026-07-14

Bu sürüm, kursu yeni kullanımdan kaldırılmış iki modelden uzaklaştırıyor, kalan not defteri derslerini kararlı Microsoft Agent Framework API'sine taşıyor ve Python not defterlerini canlı bir Microsoft Foundry dağıtımına karşı doğruluyor.

### Değiştirildi

- **Kullanımdan kaldırılmış modellerden geçiş yapıldı (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Hem `gpt-4.1` hem de `gpt-4.1-mini` artık kullanımdan kaldırıldı (yayımlanan kullanımdan kaldırılma tarihi **14 Ekim 2026**). Kursun tüm başvuruları (belgeler, `.env.example`Python/.NET not defterleri ve örnekler) kullanımdan kaldırılmamış olanla değiştirildi `gpt-5-mini`. Ders 16'daki model yönlendirme örneği,/büyük karşıtlığını küçük `gpt-5-nano` (ve) küçük `gpt-5-mini` (ile)olarak koruyor. Üçüncü taraflardan alınan dosyalar ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), tarihsel GitHub Models metni ve `azure-openai-to-responses` becerisinin yetenek notları kasıtlı olarak değiştirilmedi.
- **Ders 14 devir not defteri kararlı API'ye taşındı.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) artık şunu kullanıyor: `agent_framework.orchestrations.HandoffBuilder` kullanan `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`tabanlı akış ve `FoundryChatClient` (kaldırılan 1.0 öncesi öğelerin yerine `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simgelerini).
- **Ders 14 insan döngüsünde not defteri kararlı API'ye taşındı.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) artık şu yolla duraklıyor: `ctx.request_info(...)` + `@response_handler` (kaldırılan `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)yerine, şununla derleniyor: `WorkflowBuilder(start_executor=..., output_executors=[...])`, yapılandırılmış çıktıyı şu yolla işliyor: `default_options={"response_format": ...}`ve not defterinin gözetimsiz çalışması için betiklenmiş bir yanıt kullanıyor (engelleme yok `input()`).
- **Ortam yapılandırması** ([.env.example](../../.env.example)): model dağıtım adları şuna geçirildi: `gpt-5-mini`; eklendi `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Ders 16 yönlendirmesi) ve daha önce eksik olan `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Ders 15 tarayıcı kullanımı).
- **Bağımlılıklar** ([requirements.txt](../../requirements.txt)): sabitlendi `agent-framework`, `agent-framework-foundry`ve `agent-framework-openai` şuna `~=1.10.0` tutarlı ve doğrulanmış bir küme için (1.11.0, bu derslerin kullandığı arayüzlerde deneysel ve geriye dönük uyumsuz değişiklikler içeriyor).

### Notlar ve bilinen sınırlamalar

- **Canlı Microsoft Foundry'ye karşı doğrulandı.** Python not defterleri, başsız olarak şu kullanılarak çalıştırıldı: `nbconvert` şunu kullanan bir Microsoft Foundry projesine karşı: `gpt-5-mini` (ve `gpt-5-nano` Ders 16 yönlendirmesi için). Kendi projenizde eşdeğer, kullanımdan kaldırılmamış modeller dağıtın; not defterleri dağıtım adını şuradan okur: `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Bazı dersler için hâlâ ek kaynaklar gerekiyor.** Ders 05, Azure AI Search gerektiriyor; Ders 08 Bing bağlamlandırma iş akışı (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) bir Bing bağlantısı ve Microsoft Foundry Agent Service barındırılan araçlarını gerektiriyor; Ders 13 (Cognee) ve Ders 17 (Foundry Local) kendi çalışma zamanlarını gerektiriyor.

## [Released] — 2026-07-13

Bu sürüm, dağıtım sürecini tamamlayan iki yeni ders ekliyor — aracıları Microsoft Foundry ile ölçeklendirmek ve tek bir iş istasyonuna sığdırmak — ayrıca bir duman testi işlem hattı, yenilenmiş kurs gezintisi, yeni öğrenen becerileri ve güncellenmiş marka tasarımı sunuyor.

### Eklendi

- **Ders 16 — Microsoft Foundry ile Ölçeklenebilir Aracıları Dağıtma.** Yeni ders [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ve çalıştırılabilir not defteri [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) üretim ortamına uygun bir müşteri destek aracısı oluşturma (araçlar, RAG, bellek, model yönlendirme, yanıt önbelleğe alma, insan onayı, değerlendirme kapısı ve OpenTelemetry izleme), geliştirme/dağıtım/çalışma zamanı Mermaid diyagramları, bir bilgi kontrolü, bir ödev ve bir görevle birlikte.
- **Ders 17 — Foundry Local ve Qwen ile Yerel Yapay Zekâ Aracıları Oluşturma.** Yeni ders [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ve not defteri [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) tamamen cihaz üzerinde çalışan bir mühendislik asistanı oluşturma (Foundry Local üzerinden Qwen işlev çağırma, korumalı dosya araçları, Chroma ile yerel RAG, isteğe bağlı yerel MCP)ve yalnızca yerel / yerel RAG / araç çağırma diyagramları, bir bilgi kontrolü, bir ödev ve bir görevle birlikte.
- **Duman testi işlem hattı.** Yeni [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) iş akışı [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ve altındaki her ders için kataloglar [tests/](./tests/README.md) Ders 01, 04, 05 ve 16'daki dağıtılabilir aracıları içeriyor; her kataloğu ilgili ders ve barındırılan aracı adıyla eşleyen bir dizin README'si de var. Ders 16'ya "Dağıtılmış Bir Aracıyı Duman Testleriyle Doğrulama" bölümü eklendi; Ders 01/04/ve 05'e isteğe bağlı bir duman testi yönlendirmesi eklendi.
- **Öğrenen becerileri.** şuraya yeni Agent Skills eklendi: `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (Ders 16 ve 17 yönergelerini paketliyor)ve [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (not defteri örneklerinin canlı bir Microsoft Foundry'ye karşı nasıl doğrulanacağını anlatıyor / Azure OpenAI kurulumu).
- **Not defteri doğrulama çalıştırıcısı.** Yeni [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) her Python not defterini başsız olarak şu kullanılarak çalıştırıyor: `nbconvert` ve bir BAŞARILI/BAŞARISIZ matrisi yazdırıyor (ve `results.json`). Depo kök dizinini ve Python'ı otomatik olarak algılıyor, kurs dışındaki not defterlerini hariç tutuyor (`.venv`, `site-packages`, `translations`, beceri şablonu varlıklarını) ve `.NET` not defterlerini varsayılan olarak hariç tutuyor ve şunları destekliyor: `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`ve `-Python`.
- **Kurs gezintisi.** Önceki eklendi/Ders 11–15'e sonraki ders bağlantıları (daha önce eksikti) böylece kursun tamamı her iki yönde de 00 → 18 şeklinde birbirine bağlanıyor.
- **Yeni küçük resimler.** Ders 16 ve 17 için ders küçük resimleri ve yenilenmiş bir depo sosyal görseli [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (artık iki yeni dersi ve `aka.ms/ai-agents-beginners` URL'sini tanıtıyor).
- **Bağımlılıklar** ([requirements.txt](../../requirements.txt)): eklendi `foundry-local-sdk` ve `chromadb` Ders 17 için.

### Değiştirildi

- **Ana [README.md](./README.md)** ders tablosu: Ders 16 ve 17 artık içeriklerine bağlantı veriyor (önceden "Yakında" yazıyordu); depo görseli şu sürüme yükseltildi: `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: ders ders kılavuza ve öğrenme yollarına Ders 16 ve 17 eklendi; ayrıca "Dağıtılmış Aracıları Duman Testleriyle Doğrulama" bölümü eklendi.
- **[AGENTS.md](./AGENTS.md)**: ders sayısı güncellendi/açıklama (00–18), duman testi doğrulama bölümü ve Ders 16 için/ve 17 örnek adlandırma örnekleri eklendi.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Önceki Ders" artık Ders 17'ye işaret ediyor (önceden Ders 15'ti), böylece zincir tamamlanıyor.
- **Kullanımdan kaldırılmamış modellerde model başvuruları standartlaştırıldı.** Tüm `gpt-4o` / `gpt-4o-mini` başvuruları ders genelinde (belgelerde, `.env.example`Python/.NET not defterleri ve örneklerinde) ile `gpt-4.1-mini` — `gpt-4o` (tüm sürümler) 2026'da kullanımdan kaldırılıyor. 16. Ders'in model yönlendirme örneği küçük bir/büyük karşılaştırması için `gpt-4.1-mini` (küçük) ve `gpt-4.1` (büyük)değerlerini kullanıyor. Python not defterleri artık model adını sabit kodlamak yerine ortam değişkenlerinden seçiyor (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) .

### Notlar ve bilinen sınırlamalar

- **Yetkilendirme duman testi.** Azure OIDC gizli değerlerini yapılandırın (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ve iş yükü kimliğine **Foundry Agent Consumer** rolünü her hedef aracıda veya birden çok aracı test ederken proje kapsamında atayın. İş akışı kimliğinin geliştiricinin **Foundry User** rolüne ihtiyacı yoktur. Bkz. [testlerin/README.md dosyası](./tests/README.md).
- **17. Ders yalnızca yereldir.** Foundry Responses uç noktası yoktur; bu nedenle duman testi eylemi uygulanmaz. Not defterini iş istasyonunuzda çalıştırarak doğrulayın.

## [Released] — 2026-07-06

Bu sürüm, kursu **Azure OpenAI Responses API'sine**, taşıyor, ürün adlandırmasını **Microsoft Foundry** ve **Microsoft Agent Framework (MAF)**, olarak standartlaştırıyor, GitHub Models'ı kullanımdan kaldırıyor, SDK sürümlerini güncelliyor ve yerel modeller ile diğer çerçeveleri Foundry'de barındırma hakkında yeni içerikler ekliyor.

### Eklenenler

- **Geçiş becerisi** — [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill'i (şuradan yükledi: [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) altına `.agents/skills/`, başvuruları ve tarayıcı betiği de dahil.
- **Foundry Local (modelleri cihazda çalıştırır)** — [00-course-setup/README.md dosyasına](./00-course-setup/README.md) kurulumu kapsayan yeni bir "Alternatif sağlayıcı: Foundry Local" bölümü eklendi (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`ve `FoundryLocalManager` aracılığıyla Microsoft Agent Framework'e bağlanmayı da kapsıyor `OpenAIChatClient`.
- **LangChain'i barındırma / Microsoft Foundry'de LangGraph aracıları** — [14-microsoft-agent-framework/README.md dosyasına](./14-microsoft-agent-framework/README.md) çalıştırılabilir bir örnek ve [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) kullanılarak yeni bir bölüm eklendi; bu örnek `langchain-azure-ai[hosting]` ve `ResponsesHostServer` (protokolünü kullanıyor `/responses` protokolünü), şu kaynağı temel alıyor: [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — [15-browser-use/README.md dosyasına](./15-browser-use/README.md) Opal'ı kurumsal bir bilgisayar kullanımı aracısı olarak ele alan ve bunu kurs kavramlarıyla ilişkilendiren yeni bir "Gerçek dünya örneği: Microsoft Project Opal" bölümü eklendi (insan denetimli iş akışı, güven/güvenlik, planlama ve Skills).
- **İkinci Ders 02 Python örneği** — Eklendi [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (bkz. "Değiştirilenler" — önceki Semantic Kernel not defterinden geçirildi) ve dersin README dosyasına bağlantısı eklendi.
- **Modeller ve Sağlayıcılar** bölümü eklendi: [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Değiştirilenler

- **Chat Completions → Responses API (Python).** Modeli doğrudan çağıran örnekler Chat Completions'tan Responses API'ye geçirildi (`client.responses.create(input=..., store=False)`, `resp.output_text`), kararlı Azure OpenAI uç noktasına yönelik `OpenAI` istemcisi kullanılarak `/openai/v1/` uç noktasına (yok `api_version`). Etkilenen örnekler:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — tam işlev çağırma adım adım açıklaması (araç şeması Responses biçimine dönüştürüldü, araç sonuçları şu şekilde döndürüldü: `function_call_output`, `max_output_tokens`vb.).
- **GitHub Models → Azure OpenAI.** GitHub Models kullanımdan kaldırılıyor (ve **Temmuz 2026'da**) kullanımdan kaldırılacak ve Responses API'yi desteklemiyor. GitHub Models kullanan tüm kod yolları Azure OpenAI'ye dönüştürüldü / Python ve .NET örneklerinde Microsoft Foundry'ye:
  - Python: Ders 08 iş akışı not defterleri (`01`–`03`), Ders 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + eşlik eden `.md` belgeler ve Ders 08 dotNET iş akışı not defterleri/`.md` (`01`–`03`) artık `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ile kullanılıyor `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Önceki `02-semantic-kernel.ipynb` Azure OpenAI ile Microsoft Agent Framework'ü kullanacak şekilde yeniden yazıldı (Responses API'si) ve adı değiştirildi `02-python-agent-framework-azure-openai.ipynb`.
- **Standartlaştırma `FoundryChatClient` + `as_agent`.** başvurulan README ve not defteri kodlarında `AzureAIProjectAgentProvider` Ders 01'de ve çerçevenin kendi örneklerinde kullanılan standart kalıp benimsendi: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` ile `provider.as_agent(...)`Ders 02–14'ün README dosyaları ve not defterlerinde güncellendi (ör. Ders 13 bellek, Ders 14'ün tüm not defterleri, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Ürün adlandırması.** İngilizce içerik genelinde yeniden adlandırıldı:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Değiştirilmedi: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" ve ortam değişkenlerinin adları.)
- **Bağımlılıklar** ([requirements.txt](../../requirements.txt)):
  - Sabit sürüme bağlandı: `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Sabit sürüme bağlandı: `openai>=1.108.1` (Responses API için gereken en düşük sürüm).
  - Kaldırıldı: `azure-ai-inference` (yalnızca GitHub Models'tan geçirilen örneklerde kullanılıyordu).
- **Ortam yapılandırması** ([.env.example](../../.env.example)): GitHub Models değişkenleri kaldırıldı (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); eklendi `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`ve isteğe bağlı `AZURE_OPENAI_API_KEY`; adlandırma Microsoft Foundry olarak güncellendi.
- **Belgeler** — Güncellendi [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)ve [STUDY_GUIDE.md](./STUDY_GUIDE.md) yukarıdakiler için (kurulum ortam değişkenleri, doğrulama kod parçacığı, sağlayıcı yönergeleri ve adlandırma).

### Kaldırılanlar

- Kurulum belgelerinden GitHub Models'a başlama adımları ve ortam değişkenleri kaldırıldı (yerine Azure OpenAI kullanıldığından / Microsoft Foundry).

### Güvenlik / Gizlilik (genel paylaşıma yönelik temizlik)

- Gerçek bir **Azure abonelik kimliğini**, kaynak grubu / kaynak adlarını ve Bing bağlantı kimliğini, ayrıca geliştiriciye ait **yerel dosya yollarını ve kullanıcı adlarını**, açığa çıkaran Jupyter not defteri yürütme çıktılarını temizledi:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- İzlenen İngilizce içerikte API anahtarı, belirteç, abonelik kimliği veya kişisel yol kalmadığı doğrulandı (yalnızca `GITHUB_TOKEN` iş akışlarındaki GitHub Actions belirteci ile Ders 11 kurulumundaki GitHub MCP sunucusu PAT'si kaldı; ikisi de geçerli ve GitHub Models ile ilgisiz).

### Notlar ve bilinen sınırlamalar

- **Çalıştırılmadı/derlenmedi.** Bunlar API ve adlandırma doğruluğu için güncellenmiş eğitim amaçlı örneklerdir/; canlı Azure kaynaklarında çalıştırılmadılar ve bu ortamda .NET örnekleri derlenmedi. Kendi Microsoft Foundry ortamınızda doğrulayın / Azure OpenAI dağıtımınızda.
- **Model dağıtımı Responses API'yi desteklemelidir.** Şu tür bir dağıtım kullanın: `gpt-4.1-mini`, `gpt-4.1`veya `gpt-5.x` modeli. Daha eski modeller temel Responses işlevlerini destekler, ancak tüm özellikleri desteklemeyebilir.
- **Aracı çerçevesi sürümü.** Örnekler en son MAF'ı hedefliyor (`>=1.10.0`). Standart aracı oluşturma çağrısı `client.as_agent(...)`şeklindedir; API'ler, çerçevenin yayımlanmış belgelerine ve kurulu bir derlemeye göre doğrulandı. Farklı bir sürümü sabitlerseniz yöntemlerin kullanılabilirliğini doğrulayın (`as_agent` ile karşılaştırarak `create_agent`).
- **Ders 08 iş akışı not defteri 04** bilerek `AzureAIAgentClient` (şunu koruyor: `agent-framework-azure-ai`) çünkü Microsoft Foundry Agent Service tarafından barındırılan araçları kullanıyor (Bing grounding, kod yorumlayıcısı); zaten Responses tabanlıdır.
- **..NET varsayılan dağıtımı.** Ders 08'in iki dotNET iş akışı örneğinde önceden belirli bir model sabit kodlanmıştı; artık varsayılan olarak `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)kullanılıyor. Bir örnek çok modlu/görsel girdisine dayanıyorsa `AZURE_OPENAI_DEPLOYMENT` uygun bir modele ayarlayın.
- **Foundry Local** OpenAI ile uyumlu bir **Chat Completions** uç noktası sunar ve yerel geliştirme için tasarlanmıştır; Azure OpenAI'yi kullanın / tam Responses API özellik kümesi için Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->