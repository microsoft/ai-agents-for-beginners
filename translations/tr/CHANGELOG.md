# Değişiklik Günlüğü

Şu belgede **AI Agents for Beginners** kursundaki kayda değer tüm değişiklikler belgelenmiştir.

## [Released] — 2026-12-07

### Eklenenler

- **Kişisel hesapla Azure'da oturum açma yönergeleri** şu bölüme [Kurs Kurulumu](./00-course-setup/README.md), kiracı seçimi, isteğe bağlı kiracı sabitleme, Foundry projesine erişim, kurulum doğrulaması ve kimlik doğrulama sorunlarını giderme adımları eklendi.
- **Çalıştırılabilir Foundry istem ajanı ve Copilot harness örnekleri** Ders 02'ye eklendi; istem, barındırılan ve diğer Microsoft ajan türlerini karşılaştıran yönergeler de sunuldu.
- **İsteğe bağlı uzak A2A bağımlılıkları** şu bölüme [Ders 11](./11-agentic-protocols/README.md)eklendi; iş akışı not defteri süreç içi iş birliğini gösterdiğinden bu bağımlılıklar varsayılan kurs kurulumundan ayrı tutuldu.
- **Ders 08'deki eşzamanlı seyahat örneği düzeltildi** böylece planlayıcı bağımsız çalışıyor, akışla iletilen her yanıt yürütücü kimliğiyle etiketleniyor ve kılavuz not defterinin fan-out grafiğiyle tutarlı olup sıralı bağımlılığın ne zaman kullanılacağını açıklıyor.

### Değiştirilenler

- **Kurs genel bakışı ve öğrenme yönergeleri yenilendi** ana README'de ve [Çalışma Kılavuzu'nda](./STUDY_GUIDE.md)Foundry, doğrudan Azure OpenAI ve yerel sağlayıcı yolları netleştirildi, ayrıca ders ön koşullarına bağlantılar eklendi.
- **Foundry destekli Python Agent Framework not defterlerinde kimlik doğrulama standartlaştırıldı** isteğe bağlı kiracı hedefleme ve işe yarar ön kontrol adımlarıyla Azure CLI kimlik bilgileri kullanılacak şekilde. Canlı Azure ayarları veya kimlik bilgileri eklenmedi.
- **Varsayılan SDK bağımlılık sabitlemeleri güncellendi** ve isteğe bağlı A2A bağdaştırıcısı ile SDK ayrı olarak belgelendi `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Ders 11 MCP sunucusu MCP SDK 2.x'e geçirildi `MCPServer` API'sine**, doğrudan istemcisi de yenilendi `streamable_http_client`ve Chainlit demosunun MCP 1.x bağımlılık kümesi yalıtıldı. Protokol örneği, kullanımdan kaldırılmış sunucu tarafından başlatılan örnekleme veya günlük kaydı bildirimleri olmadan ilerleme ve bilgi isteme özelliklerini gösteriyor.
- **Duman testi yetkilendirme yönergeleri düzeltildi** iş yükü kimliği için geliştiricinin Foundry User rolü yerine Foundry Agent Consumer kullanılacak şekilde.

### Doğrulama ve sınırlamalar

- Geçerli kök ve yalıtılmış Chainlit bağımlılık kümeleri başarıyla çözümlendi; `pip install --dry-run`yayımlanmış paket dizinleri, sabitlenmiş Agent Framework, Azure ve MCP sürümlerinin güncel olduğunu doğruladı.
- Altı MCP olay deposu testi geçti. MCP SDK 2.3.0 üzerinde yapılan loopback entegrasyon çalıştırmasında araçlar listelendi, bilgi isteme kabul edildi, sunucudaki üç aracın tümü çalıştırıldı ve ilerleme geri çağrıları alındı; eşzamanlı seyahat grafiği de yerel test ajanları kullanılarak Agent Framework Core 1.26.0 üzerinde başarıyla çalıştı.
- Daha önceki canlı doğrulamada, on temel Python Agent Framework not defteri ile Ders 02 istem ajanı ve harness örnekleri incelendi; odaklı beş kimlik doğrulama testi de geçti. Bu doğrulama mevcut bağımlılık yenilemesinden önce yapılmıştır ve her not defterinin mevcut sabitlemelerle geçtiğini göstermez.
- İsteğe bağlı A2A paket çifti bağımlılık denetimlerinden ve yerel istemci oluşturma testinden geçti. Uzak A2A birlikte çalışabilirliği test edilmedi.
- Kişisel hesapla oturum açma, barındırılan Foundry yürütmesi, Azure destekli not defteri çalıştırmaları, Ders 08 Bing bağlantı iş akışı ve barındırılan ajan dağıtımı canlı olarak test edilmedi; Ders 08 iş akışı yerel test ajanlarıyla denendi.
- Canlı proje ayarları veya kimlik bilgileri eklenmedi ve çeviri dosyaları değiştirilmedi.

## [Released] — 2026-12-02

### Eklenenler

- **Microsoft ajan türlerine genel bakış** şu bölüme [Ders 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot bildirim temelli ajanları/özel motor ajanlarıyla Microsoft Foundry istem, ses tabanlı istem ve barındırılan ajanlarını karşılaştıran tablolar; Microsoft Copilot harness (önizleme) çalışma zamanı yönergeleri; seçim kılavuzu ve üç bilgi kontrolü sorusu.
- **Çapraz bağlantılar** şu bölümlerden [Ders 01](./01-intro-to-ai-agents/README.md), [Ders 14](./14-microsoft-agent-framework/README.md)ve [Ders 16](./16-deploying-scalable-agents/README.md)bölümlerine; ayrıca Ders 12 ve 13'teki bağlam mühendisliği ve belleğe bağlantılar eklendi.

### Değiştirilenler

- **Ders 02 hizmet yönergelerinde** artık Microsoft Foundry Agent Service kullanılıyor (eski adı Azure AI Agent Service); genel önizleme ifadesi kaldırıldı, kursun V2 yığını eski iş parçacığı/çalıştırma SDK'sı örneklerinden ayrıldı ve güncel belgelere bağlantı eklendi.
- **Ders 16 barındırma yönergelerinde** barındırılan ajanda orkestrasyonu sahiplenmek ile istem ajanda Foundry tarafından yönetilen orkestrasyon arasındaki fark artık açıklanıyor. Microsoft Copilot harness önizlemesi üretim iş yükleri için önerilmez.
- **Güncel kaynaklara göre yapılan düzeltmeler** desteklenen Microsoft 365 bildirim temelli ajan senaryoları için önerilen profesyonel kod geliştirme yolu olarak Work IQ Dev Tools'u ve Copilot Studio'nun standart harness ajanından harness destekli ajan oluşturma seçeneğini içeriyor.

### Notlar ve bilinen sınırlamalar

- Foundry bildirim temelli iş akışlarının (önizlemesi) şu tarihte kullanımdan kaldırıldı: **1 Aralık 2026**; genel bakışta Microsoft Agent Framework kod tabanlı orkestrasyonuna ve geçiş yönergelerine yer veriliyor.
- Kaynaklar şu tarihte kontrol edildi: **2 Aralık 2026**. Kod örnekleri, not defterleri, bağımlılıklar ve CI değişmedi. Çeviriler ve çevrilmiş görseller, birleştirme sonrasında Co-op Translator'a bırakıldı.

## [Released] — 2026-07-14

Bu sürüm, kursu kullanımdan kaldırılacağı yeni duyurulan iki modelden uzaklaştırıyor, kalan Ders not defterlerini kararlı Microsoft Agent Framework API'sine geçiriyor ve Python not defterlerini canlı bir Microsoft Foundry dağıtımına karşı doğruluyor.

### Değiştirilenler

- **Kullanımdan kaldırılan modellerden geçiş yapıldı (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Hem `gpt-4.1` hem de `gpt-4.1-mini` artık kullanımdan kaldırılıyor (yayımlanmış kullanımdan kaldırılma tarihi **14 Ekim 2026**). Kursun tüm başvuruları (belgeler, `.env.example`, Python/.NET not defterleri ve örnekleri) kullanımdan kaldırılmamış olanla değiştirildi `gpt-5-mini`. Ders 16'daki model yönlendirme örneği,/küçük `gpt-5-nano` (küçük) ve `gpt-5-mini` (büyük)kullanarak küçük/büyük karşıtlığını koruyor. Satıcı tarafından eklenmiş üçüncü taraf dosyaları ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), geçmiş GitHub Models metni ve `azure-openai-to-responses` becerisinin yetenek notları bilerek değiştirilmedi.
- **Ders 14 devir not defteri kararlı API'ye geçirildi.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) artık şunu kullanıyor: `agent_framework.orchestrations.HandoffBuilder` şununla `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`tabanlı akış ve kaldırılan, 1.0 öncesi `FoundryChatClient` (sembollerin yerine `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` sembolleri).
- **Ders 14 insan döngüsünde etkileşim not defteri kararlı API'ye geçirildi.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) artık şu aracılığıyla bekliyor: `ctx.request_info(...)` + `@response_handler` (kaldırılanın yerine `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), şu araçla derleniyor: `WorkflowBuilder(start_executor=..., output_executors=[...])`, yapılandırılmış çıktıyı şu aracılığıyla işliyor: `default_options={"response_format": ...}`ve not defterinin gözetimsiz çalışması için komut dosyasıyla sağlanan bir yanıt kullanıyor (engelleyici olmayan `input()`).
- **Ortam yapılandırması** ([.env.example](../../.env.example)): model dağıtım adları şuna geçirildi: `gpt-5-mini`; şunlar eklendi: `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Ders 16 yönlendirmesi) ve daha önce eksik olan `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Ders 15 tarayıcı kullanımı).
- **Bağımlılıklar** ([requirements.txt](../../requirements.txt)): sabitlendi `agent-framework`, `agent-framework-foundry`, ve `agent-framework-openai` şuna `~=1.10.0` tutarlı ve doğrulanmış bir küme için (1.11.0, bu derslerin kullandığı yüzeylerde deneysel ve geriye dönük uyumsuz değişiklikler içeriyor).

### Notlar ve bilinen sınırlamalar

- **Canlı Microsoft Foundry üzerinde doğrulandı.** Python not defterleri başsız olarak şu kullanılarak çalıştırıldı: `nbconvert` şunu kullanan bir Microsoft Foundry projesine karşı: `gpt-5-mini` (ve `gpt-5-nano` Ders 16 yönlendirmesi için). Kendi projenizde eşdeğer, kullanımdan kaldırılmamış modeller dağıtın; not defterleri dağıtım adını şuradan okur: `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Bazı dersler için hâlâ ek kaynaklar gerekiyor.** Ders 05 için Azure AI Search gerekiyor; Ders 08'deki Bing temellendirme iş akışı (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) bir Bing bağlantısı ve Microsoft Foundry Agent Service barındırılan araçlarını gerektiriyor; Ders 13 ise (Cognee) ve Ders 17 (Foundry Local) kendi çalışma zamanlarını gerektiriyor.

## [Released] — 2026-07-13

Bu sürüm, dağıtım aşamasını tamamlayan iki yeni ders ekliyor: ajanları Microsoft Foundry ile ölçeklendirmek ve tek bir iş istasyonuna indirmek. Ayrıca duman testi işlem hattı, yenilenmiş kurs gezintisi, yeni öğrenci becerileri ve güncellenmiş markalama sunuyor.

### Eklenenler

- **Ders 16 — Microsoft Foundry ile Ölçeklenebilir Ajanları Dağıtma.** Yeni ders [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ve çalıştırılabilir not defteri [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) üretim ortamına yönelik bir müşteri destek ajanı oluşturma (araçlar, RAG, bellek, model yönlendirme, yanıt önbelleğe alma, insan onayı, değerlendirme kapısı ve OpenTelemetry izleme)ile geliştirme/dağıtım/çalışma zamanı Mermaid diyagramları, bilgi kontrolü, ödev ve görev.
- **Ders 17 — Foundry Local ve Qwen ile Yerel Yapay Zekâ Ajanları Oluşturma.** Yeni ders [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ve not defteri [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) tamamen cihaz üzerinde çalışan bir mühendislik asistanı oluşturma (Foundry Local aracılığıyla Qwen işlev çağırma, korumalı dosya araçları, Chroma ile yerel RAG, isteğe bağlı yerel MCP)ile yalnızca yerel / yerel-RAG / araç çağırma diyagramları, bilgi kontrolü, ödev ve görev.
- **Duman testi işlem hattı.** Yeni [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) iş akışı [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ve Dağıtılabilir Ajanlar için ders başına kataloglar [tests/](./tests/README.md) Ders 01, 04, 05 ve 16'dakiler için; her kataloğu ilgili ders ve barındırılan ajan adıyla eşleştiren bir dizin README'si eklendi. Ders 16'ya "Dağıtılmış Bir Ajanı Duman Testleriyle Doğrulama" bölümü eklendi; Ders 01/04/ve 05'e isteğe bağlı duman testi bağlantısı eklendi.
- **Öğrenci becerileri.** şu konumda yeni Agent Skills: `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (Ders 16 ve 17 yönergelerini paketliyor)ve [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (not defteri örneklerini canlı bir Microsoft Foundry'ye karşı doğrulama / Azure OpenAI kurulumu).
- **Not defteri doğrulama çalıştırıcısı.** Yeni [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) her Python not defterini başsız olarak şu kullanarak çalıştıran: `nbconvert` ve bir PASS/FAIL matrisi yazdıran (ve `results.json`). Depo kök dizinini ve Python'ı otomatik algılar, kurs dışı not defterlerini dışarıda bırakır (`.venv`, `site-packages`, `translations`, beceri şablonu varlıklarını) ve `.NET` not defterlerini varsayılan olarak hariç tutar, ayrıca şunları destekler: `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`ve `-Python`.
- **Kurs gezintisi.** Önceki/Ders 11–15'e sonraki ders bağlantıları eklendi (önceden eksikti) böylece kursun tamamı her iki yönde de 00 → 18 biçiminde birbirine bağlanıyor.
- **Yeni küçük resimler.** Ders 16 ve 17 için ders küçük resimleri ve yenilenmiş bir depo sosyal medya görseli [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (artık iki yeni dersi ve `aka.ms/ai-agents-beginners` URL'sini tanıtıyor).
- **Bağımlılıklar** ([requirements.txt](../../requirements.txt)): eklendi `foundry-local-sdk` ve `chromadb` Ders 17 için.

### Değiştirilenler

- **Ana [README.md](./README.md)** ders tablosu: Ders 16 ve 17 artık içeriklerine bağlanıyor (önceden "Yakında" idi); depo görseli şu sürüme yükseltildi: `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Ders 16 ve 17, ders bazındaki kılavuza ve öğrenme yollarına eklendi; ayrıca "Dağıtılmış Ajanları Duman Testleriyle Doğrulama" bölümü eklendi.
- **[AGENTS.md](./AGENTS.md)**: ders sayısı güncellendi/açıklaması (00–18), duman testi doğrulama bölümü eklendi ve Ders 16/17 örnek adlandırma örnekleri eklendi.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Önceki Ders" artık Ders 17'ye yönlendiriyor (önceden Ders 15'ti), böylece ders zinciri tamamlanıyor.
- **Kullanımdan kaldırılmamış modellerde model referansları standartlaştırıldı.** Tüm `gpt-4o` / `gpt-4o-mini` referansları kurs genelinde (belgelerdeki, `.env.example`Python/.NET not defterleri ve örneklerindeki) ile `gpt-4.1-mini` — `gpt-4o` (tüm sürümlerdeki) 2026'da kullanımdan kaldırılacak. 16. Ders'in model yönlendirme örneğinde küçük bir/büyük karşılaştırması kullanılıyor `gpt-4.1-mini` (küçük) ve `gpt-4.1` (büyük). Python not defterleri artık model adını sabit kodlamak yerine ortam değişkenlerinden seçiyor (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) .

### Notlar ve bilinen sınırlamalar

- **Yetkilendirme için duman testi.** Azure OIDC sırlarını yapılandırın (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ve iş yükü kimliğine **Foundry Agent Consumer** rolünü her hedef aracıda veya birden çok aracıyı test ederken proje kapsamında atayın. İş akışı kimliğinin geliştiricinin **Foundry User** rolüne ihtiyacı yoktur. Bkz. [testler/README.md](./tests/README.md).
- **17. Ders yalnızca yerel kullanım içindir.** Foundry Responses uç noktası yoktur; bu nedenle duman testi eylemi uygulanamaz. İş istasyonunuzda not defterini çalıştırarak doğrulayın.

## [Released] — 2026-07-06

Bu sürüm kursu şu API'ye geçiriyor: **Azure OpenAI Responses API**, ürün adlandırmasını şu şekilde standartlaştırıyor: **Microsoft Foundry** ve **Microsoft Agent Framework (MAF)**, GitHub Models'ı kullanımdan kaldırıyor, SDK sürümlerini güncelliyor ve yerel modeller ile diğer çerçeveleri Foundry'de barındırma hakkında yeni içerikler ekliyor.

### Eklenenler

- **Taşıma becerisi** — [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (şuradan yüklendi: [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) altına `.agents/skills/`, referansları ve tarayıcı betiği dâhil.
- **Foundry Local (modelleri cihazda çalıştırır)** — [00-course-setup/README.md](./00-course-setup/README.md) içinde yeni "Alternatif sağlayıcı: Foundry Local" bölümü eklendi; kurulum (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`ve `FoundryLocalManager` aracılığıyla Microsoft Agent Framework'e bağlama konularını kapsıyor: `OpenAIChatClient`.
- **LangChain'i barındırma / Microsoft Foundry'de LangGraph aracıları** — [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) içinde yeni bölüm ve çalıştırılabilir bir örnek [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) kullanılarak `langchain-azure-ai[hosting]` ve `ResponsesHostServer` (protokolü; temel alınan kaynak: `/responses` Microsoft Learn)Microsoft Project Opal [—](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal'ın Gerçek Dünya Örneği** bölümü eklendi: [15-browser-use/README.md](./15-browser-use/README.md) Opal'ı kurumsal bir bilgisayar kullanım aracısı olarak ele alıyor ve kurs kavramlarıyla ilişkilendiriyor (insan denetimi, güven/güvenlik, planlama, Skills).
- **İkinci Ders 02 Python örneği** — Eklendi [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (bkz. "Değiştirilenler" — önceki Semantic Kernel not defterinden taşındı) ve dersin README dosyasına bağlantısı eklendi.
- **Modeller ve Sağlayıcılar** bölümü eklendi: [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Değiştirilenler

- **Chat Completions → Responses API'ye geçiş (Python).** Modeli doğrudan çağıran örnekler Chat Completions'tan Responses API'ye taşındı (`client.responses.create(input=..., store=False)`, `resp.output_text`), kararlı Azure OpenAI uç noktasına karşı `OpenAI` istemcisi kullanılarak `/openai/v1/` uç noktası (yok `api_version`). Etkilenen örnekler:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — eksiksiz işlev çağırma kılavuzu (araç şeması Responses biçimine dönüştürüldü, araç sonuçları şu şekilde döndürüldü: `function_call_output`, `max_output_tokens`vb.).
- **GitHub Models → Azure OpenAI.** GitHub Models kullanımdan kaldırılıyor (Temmuz 2026'da **kullanımdan kaldırılacak**) ve Responses API'yi desteklemiyor. GitHub Models kullanan tüm kod yolları Azure OpenAI'ye dönüştürüldü / Python ve .NET örneklerinde Microsoft Foundry kullanılarak:
  - Python: Ders 08 iş akışı not defterleri (`01`–`03`), Ders 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` ve eşlik eden `.md` belgeler ile Ders 08 dotNET iş akışı not defterleri/`.md` (`01`–`03`) artık kullanıyor `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ile `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Önceki `02-semantic-kernel.ipynb` Azure OpenAI ile Microsoft Agent Framework kullanacak şekilde yeniden yazıldı (Responses API'si) ve adı değiştirildi: `02-python-agent-framework-azure-openai.ipynb`.
- **Şu kullanıma standartlaştırıldı: `FoundryChatClient` + `as_agent`.** başvuran README dosyaları ve not defteri kodları `AzureAIProjectAgentProvider` Ders 01'de ve çerçevenin kendi örneklerinde kullanılan kanonik düzene göre standartlaştırıldı: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` ile `provider.as_agent(...)`. Ders 02–14 README dosyaları ve not defterleri genelinde güncellendi ((ör. Ders 13 bellek, Ders 14'teki tüm not defterleri, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Ürün adlandırması.** İngilizce içerik genelinde yeniden adlandırıldı:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Değişmedi: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" ve ortam değişkeni adları.)
- **Bağımlılıklar** ([requirements.txt](../../requirements.txt)):
  - sürümü sabitlendi `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - sürümü sabitlendi `openai>=1.108.1` (Responses API için gereken asgari sürüm).
  - Kaldırıldı `azure-ai-inference` (yalnızca taşınan GitHub Models örneklerinde kullanılıyordu).
- **Ortam yapılandırması** ([.env.example](../../.env.example)): GitHub Models değişkenleri kaldırıldı (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); eklendi `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`ve isteğe bağlı `AZURE_OPENAI_API_KEY`; adlandırma Microsoft Foundry olarak güncellendi.
- **Belgeler** — Güncellendi [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)ve [STUDY_GUIDE.md](./STUDY_GUIDE.md) yukarıdakiler için (kurulum ortam değişkenleri, doğrulama kod parçacığı, sağlayıcı yönergeleri, adlandırma).

### Kaldırılanlar

- Kurulum belgelerindeki GitHub Models başlangıç adımları ve ortam değişkenleri (Azure OpenAI tarafından geçersiz kılındı / Microsoft Foundry).

### Güvenlik / Gizlilik (herkese açık paylaşım temizliği)

- Gerçek bir **Azure abonelik kimliğini**, kaynak grubu / kaynak adlarını ve Bing bağlantı kimliğini, ayrıca geliştiriciye ait **yerel dosya yollarını ve kullanıcı adlarını açığa çıkaran Jupyter not defteri yürütme çıktılarını temizledi**, şu konumlardaki:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- İzlenen İngilizce içerikte API anahtarı, belirteç, abonelik kimliği veya kişisel yol kalmadığı doğrulandı (Geriye kalan `GITHUB_TOKEN` referanslar iş akışlarındaki GitHub Actions belirteci ve Ders 11 kurulumundaki GitHub MCP sunucusu PAT'idir; ikisi de geçerlidir ve GitHub Models ile ilgisizdir).

### Notlar ve bilinen sınırlamalar

- **Çalıştırılmadı/derlenmedi.** Bunlar API ve adlandırma doğruluğu için güncellenmiş eğitim amaçlı örneklerdir/; canlı Azure kaynaklarında çalıştırılmadılar ve .NET örnekleri bu ortamda derlenmedi. Kendi Microsoft Foundry'nizle doğrulayın / Azure OpenAI dağıtımı.
- **Model dağıtımı Responses API'yi desteklemelidir.** Şunun gibi bir dağıtım kullanın: `gpt-4.1-mini`, `gpt-4.1`veya bir `gpt-5.x` modeli. Daha eski modeller temel Responses işlevlerini destekler ancak tüm özellikleri desteklemez.
- **Aracı çerçevesi sürümü.** Örnekler en son MAF sürümünü hedefliyor (`>=1.10.0`). Kanonik aracı oluşturma çağrısı `client.as_agent(...)`şeklindedir; API'ler, çerçevenin yayımlanmış belgeleri ve yüklü bir derleme temel alınarak doğrulandı. Farklı bir sürüme sabitlerseniz yöntemlerin kullanılabilirliğini doğrulayın (`as_agent` ile karşılaştırarak `create_agent`).
- **Ders 08 iş akışı not defteri 04** bilerek koruyor `AzureAIAgentClient` (şuradan `agent-framework-azure-ai`) çünkü Microsoft Foundry Agent Service tarafından barındırılan araçları kullanıyor (Bing grounding, code interpreter); zaten Responses tabanlıdır.
- **..NET varsayılan dağıtımı.** Ders 08'deki iki dotNET iş akışı örneği daha önce belirli bir modeli sabit kodluyordu; artık varsayılan olarak `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)kullanıyor. Bir örnek çok modlu/görüntü girdisine bağlıysa `AZURE_OPENAI_DEPLOYMENT` uygun bir modele ayarlayın.
- **Foundry Local** OpenAI uyumlu bir **Chat Completions** uç noktası sunar ve yerel geliştirme için tasarlanmıştır; tam Responses API özellik kümesi için Azure OpenAI'yi / Microsoft Foundry'yi kullanın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->