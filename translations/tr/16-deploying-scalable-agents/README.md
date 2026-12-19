# Microsoft Foundry ile Ölçeklenebilir Aracıları Dağıtma

![Ölçeklenebilir Aracıları Dağıtma](../../../translated_images/tr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Kursun bu noktasına kadar dizüstü bilgisayarınızda, bir not defterinde çalışan ve şu araçla yönlendirilen aracılar oluşturdunuz: `az login` ve birkaç ortam değişkeni. Öğrenmek için bu tam da doğru yöntem. Ancak sabah 3'te binlerce müşterinin güvendiği bir aracıyı çalıştırmak için doğru yöntem değil.

Bu ders, "benim makinemde çalışıyor" ile "üretimde güvenilir ve uygun maliyetli çalışıyor" arasındaki farkı ele alıyor. Bu farkı şu araçları kullanarak kapatıyoruz: **Microsoft Foundry** ve **Microsoft Foundry Agent Service**, bunu da araçları, bilgi getirme, belleği, değerlendirmesi ve izlemesi olan gerçek bir müşteri destek aracısı oluşturarak yapıyoruz.

## Giriş

Bu derste şunlar ele alınacak:

- Şunlar arasındaki fark: **prototip aracı** ve **dağıtılmış aracı**, ve geçişin neden çoğunlukla modelin *çevresindeki* her şeyle ilgili olduğu.
- **Aracılar için dağıtım kalıpları** : istemci barındırmalı, hizmet barındırmalı (Barındırılan Aracılar), ve iş akışıyla düzenlenen.
- Microsoft Foundry üzerinde **aracı yaşam döngüsü** — oluşturma, sürümleme, dağıtma, değerlendirme, gözlemleme, kullanımdan kaldırma.
- **Ölçeklendirme stratejileri**: model yönlendirme, önbelleğe alma, eşzamanlılık ve durumsuz tasarım.
- **Gözlemlenebilirlik** OpenTelemetry ve Foundry izleme ile.
- **Maliyet optimizasyonu** model seçimi, yönlendirme ve değerlendirme kapıları aracılığıyla.
- **Kurumsal hususlar**: idare, insan onayı ve MCP sunucularını üretimde güvenli bir şekilde çalıştırma.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Belirli bir aracı iş yükü için doğru dağıtım kalıbını seçmek.
- Aracıyı Microsoft Foundry Agent Service'e dağıtarak sürümlenmesini, yönetilmesini ve gözlemlenebilir olmasını sağlamak.
- İzleme için aracıya enstrümantasyon eklemek ve her sürümden önce çalışan bir değerlendirme işlem hattı oluşturmak.
- Ölçek büyüdükçe gecikme ve maliyetleri denetim altında tutmak için model yönlendirme ve önbelleğe alma uygulamak.
- Yüksek riskli eylemler için insan onayı kapısı eklemek ve bir MCP sunucusunu üretimde güvenli olacak şekilde tümleştirmek.

## Ön Koşullar

Bu ders, önceki dersleri tamamladığınızı ve aşağıdakilere aşina olduğunuzu varsayar:

- Şunları kullanarak aracı oluşturma: [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Ders 14).
- [Araç Kullanımı](../04-tool-use/README.md) (Ders 4) ve [Agentic RAG](../05-agentic-rag/README.md) (Ders 5).
- [Aracı Belleği](../13-agent-memory/README.md) (Ders 13) ve [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Ders 11).
- [Gözlemlenebilirlik ve Değerlendirme](../10-ai-agents-production/README.md) (Ders 10) — bu ders doğrudan bunun üzerine kuruludur.

Ayrıca şunlara ihtiyacınız olacak:

- Bir **Azure aboneliği** ve bir **Microsoft Foundry projesi** en az bir dağıtılmış sohbet modeliyle.
- Proje dizininde oturum açmış **Azure CLI** , proje üzerinde **Foundry User** rolüne sahip olmalı. Şu adımları izleyin: [kurs kurulumu ve oturum açma denetimleri](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ve depodaki paketler [`requirements.txt`](../../../requirements.txt).

Tüm not defteri için tek bir dağıtım ve bellek içi ilke verileri yeterlidir. İki yönlendirme katmanını denemek için şunları `AZURE_AI_SMALL_MODEL` ve `AZURE_AI_LARGE_MODEL` aynı projedeki gerçek dağıtım adları olarak ayarlayın; örneğin `gpt-6-luna` küçük katman için, `gpt-5-mini` büyük katman için. Seçiminizi yapmadan önce [Foundry model kullanım dışı bırakma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kontrol edin. İsteğe bağlı Azure AI Search için her ikisini de sağlayın: `AZURE_SEARCH_SERVICE_ENDPOINT` ve salt okunur bir sorgu anahtarını `AZURE_SEARCH_API_KEY`içinde. Mevcut dizin (`contoso-policies`veya `AZURE_SEARCH_INDEX_NAME`) aranabilir ilke metni içermeli ve bu metni alınabilir bir `content` alanında döndürmelidir. Not defteri dizini sorgular; oluşturmaz veya doldurmaz.

## Prototipten Üretime: Gerçekte Neler Değişiyor?

Prototip aracı ve üretim aracısı aynı temel döngüyü paylaşır — akıl yürütme, araçları çağırma, yanıt verme. Değişen, bu döngünün etrafına sarılan her şeydir. Model, üretim aracısının belki %20'sidir; diğer %80'i operasyonel iskele oluşturur.

| Husus | Prototip | Üretim |
| --- | --- | --- |
| **Barındırma** | Not defterinizde çalışır | Sürümü belirlenmiş ve dağıtımı aşamalı olarak yapılan barındırılan bir hizmet olarak çalışır |
| **Kimlik** | Sizin `az login` belirteciniz | Kapsamı belirlenmiş RBAC ile yönetilen kimlik |
| **Durum** | Bellekte tutulur, yeniden başlatıldığında kaybolur | Harici sisteme aktarılır (iş parçacığı deposu, bellek hizmeti) |
| **Hata** | Yığın izlemesini görürsünüz | Yeniden denemeler, geri dönüşler, ölü mektup kuyruğu, uyarılar |
| **Maliyet** | "Birkaç kuruş tutuyor" | İstek başına izlenir, yönlendirilir, önbelleğe alınır ve bütçelendirilir |
| **Kalite** | Çıktıyı gözünüzle değerlendirirsiniz | Her sürümden önce otomatik olarak değerlendirilir |
| **Güven** | Her eylemi siz onaylarsınız | Riskli eylemler için ilke + insan denetimi |

Bu tabloyu aklınızda tutun. Aşağıdaki her bölüm bu satırlardan biriyle eşleşir.

## Aracı Dağıtım Kalıpları

Genellikle bir arada kullanacağınız üç kalıp vardır.

Üretim çalışma zamanı seçmeden önce şunu karşılaştırın: [Ders 02'de Microsoft aracı türlerine genel bakış](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Model, yönergeler ve araçlar yeterliyse Foundry istem aracısını; kendi çerçevenize, durumunuza, ara yazılımınıza veya çok aracılı düzenlemeye ihtiyacınız varsa barındırılan aracıyı seçin. Microsoft Copilot harness kullanan bir istem aracısı (önizlemesi) yönetilen çok adımlı dosya, araç ve beceri işlemleri ekler; ancak Microsoft bu önizlemeyi üretim iş yükleri için önermez. Harness, istem aracısı için bir çalışma zamanı seçimidir; ayrı bir aracı türü değildir.

### 1. İstemci Barındırmalı Aracılar

Aracı nesnesi, *uygulamanızın* işlemi içinde bulunur. Kodunuz model sağlayıcısını doğrudan çağırır; akıl yürütme döngüsü hizmetinizde çalışır. Önceki her derste yapılan budur.

- **Şu durumlarda kullanın:** döngü üzerinde tam denetime, özel ara yazılıma ihtiyacınız varsa veya aracıyı mevcut bir arka uca gömüyorsanız.
- **Ödünleşim**: ölçeklendirme, durum ve dayanıklılık size aittir.

### 2. Barındırılan Aracılar (Foundry Agent Service)

Kendi aracı kodunuzu ve çerçevenizi bir kapsayıcıya paketleyin. Akıl yürütme döngüsü ve düzenleme kodunuzun sorumluluğundadır; Foundry kapsayıcıyı çalıştırır, uç noktayı, kimliği, ölçeklendirmeyi ve gözlemlenebilirliği sağlar. Bu, Foundry'nin düzenlemeyi de üstlendiği bir istem aracısından farklıdır.

- **Şu durumlarda kullanın:** Foundry tarafından yönetilen barındırmayla kendi çerçevenize, durumunuza, ara yazılımınıza veya çok aracılı düzenlemeye ihtiyacınız varsa.
- **Ödünleşim**: Foundry barındırmayı yönetse de aracı mantığınızı ve bağımlılıklarınızı yine siz sürdürürsünüz.

### 3. Aracı İş Akışları

Birden çok aracı (ve araç) açık denetim akışıyla bir grafikte birleştirilir — sıralı adımlar, dallanma, insan onayı düğümleri ve duraklatılıp sürdürülebilen kalıcı denetim noktaları. Bu, dağıtım ölçeğinde uygulanan Microsoft Agent Framework **Workflows** özelliğidir.

- **Şu durumlarda kullanın:** tek bir görev birkaç uzmanlaşmış aracı kapsıyorsa veya arada bir onay adımı gerektiriyorsa.
- **Ödünleşim**: daha fazla hareketli parça; düzenleme düzeyinde gözlemlenebilirlik gerekir.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Microsoft Foundry'de Aracı Yaşam Döngüsü

Bir aracıyı dağıtmak tek seferlik bir işlem `push`değildir. Bu bir döngüdür ve bir yazılım sürüm döngüsüne çok benzer; çünkü tam olarak öyledir.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Ders 10'dan aktarılan temel fikir: [Ders 10](../10-ai-agents-production/README.md): **çevrimdışı değerlendirme sonradan akla gelen bir şey değil, bir kapıdır.** Yeni bir aracı sürümü, değerlendirme eşiklerinizi geçmeden yayımlanmaz. Çevrimiçi gözlemlenebilirlik daha sonra gerçek dünya hatalarını çevrimdışı test kümenize geri aktarır. Döngünün tamamı budur.

## Ölçeklendirme Stratejileri

Aracıyı ölçeklendirmek, durumsuz bir web API'sini ölçeklendirmekten farklıdır; çünkü her istek birden çok pahalı model ve araç çağrısını tetikleyebilir. Yükün çoğunu dört teknik karşılar.

**Durumsuz istek işleme.** İşlem belleğinizde kullanıcı başına durum tutmayın. Konuşma iş parçacıklarını Foundry iş parçacığı deposunda veya bir bellek hizmetinde kalıcı olarak saklayın; böylece her örnek her isteği işleyebilir. Yatay ölçeklendirmeyi sağlayan budur — örnek ekleyin, oturumları belirli örneklere sabitlemeyin.

**Model yönlendirme.** Her istek en yetenekli (ve en pahalı) modelinizi gerektirmez. Niyet sınıflandırması ve kısa, olgusal yanıtlar gibi basit istekleri küçük ve hızlı bir modele yönlendirin; büyük modeli gerçek akıl yürütme gerektiren istekler için ayırın. Foundry'nin **Model Router** özelliği bunu sizin yerinize yapabilir veya hafif bir sınıflandırıcıyı kendiniz uygulayabilirsiniz. Laboratuvarda kendin yap sürümünü oluşturacaksınız.

**Yanıt önbelleğe alma.** Birçok destek sorgusu birbirine çok benzer: ("parolamı nasıl sıfırlarım?"). Sık sorulan soruların yanıtlarını önbelleğe alın ve modele hiç başvurmadan sunun. Mütevazı bir önbellek isabet oranı bile maliyet ve gecikmeyi anlamlı ölçüde düşürür.

**Eşzamanlılık ve geri basınç.** Model sağlayıcılarının hız sınırları vardır. Eşzamanlılık sınırınızı belirleyin, üstel geri çekilmeyle yeniden denemeler kullanın ve zarifçe başarısız olun: (kuyruğa alınmış bir "ilgileniyoruz" yanıtı, 500 hatasından iyidir).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Üretimde Gözlemlenebilirlik

Göremediğiniz bir sistemi işletemezsiniz. Ders 10'da ele alındığı gibi, Microsoft Agent Framework yerel olarak **OpenTelemetry** izleri üretir — her model çağrısı, araç çağrısı ve düzenleme adımı bir aralık hâline gelir. Üretimde bu aralıkları Microsoft Foundry'ye (veya OTel uyumlu herhangi bir arka uca) aktararak şunları yapabilirsiniz:

- Tek bir müşteri şikâyetini tüm model ve araç çağrıları boyunca baştan sona izlemek.
- Zaman içinde p50/p95 gecikmesini ve istek başına maliyeti izlemek.
- Kullanıcılarınız (veya finans ekibiniz) fark etmeden önce hata oranındaki ani artışlar ve maliyet anormallikleri için uyarı almak.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Şu tür nitelikler: `customer.tier` ve `routed.model` bir iz duvarını yanıtlanabilir sorulara dönüştürür: ("kurumsal müşteriler çok sık küçük modele mi yönlendiriliyor?").

## Maliyet Optimizasyonu

Üretim aracıları için maliyeti belirleyen en önemli etken belirteçlerdir. Etki sırasına göre üç kaldıraç:

1. **Modeli doğru boyutlandırın.** Değerlendirme kapınızı geçen küçük bir model, genellikle aynı kapıyı geçen büyük bir modelden daha ucuzdur. Şunlar için değerlendirmeyi kullanın: *kanıtlamak* ihtiyat gereği varsayılan olarak en büyük modeli seçmek yerine küçük modelin yeterince iyi olduğunu kanıtlayın.
2. **Karmaşıklığa göre yönlendirin.** Yukarıda belirtildiği gibi, büyük model akıl yürütmesi gereken istekler için büyük model fiyatı ödeyin.
3. **Agresif biçimde önbelleğe alın.** En ucuz model çağrısı, hiç yapmadığınız çağrıdır.

Değerlendirme kapıları ve maliyet denetimi, aynı disipline iki açıdan bakar: değerlendirme size *kalite tabanını*, söyler; yönlendirme ve önbelleğe alma da sizi bu tabanın *maliyetine* mümkün olduğunca yaklaştırır.

## Kurumsal Dağıtım Hususları

**İdare.** Barındırılan Aracılar Foundry'nin RBAC, içerik güvenliği ve denetim günlüğü özelliklerini devralır. Her aracıya yalnızca ihtiyaç duyduğu en düşük ayrıcalıklara sahip yönetilen bir kimlik verin — bilgi tabanına salt okunur erişim, bilet API'sine kapsamı belirlenmiş erişim, fazlası değil.

**İnsan denetimi.** Bazı eylemler tümüyle otomatikleştirilemeyecek kadar önemli sonuçlar doğurur — para iadesi yapmak, hesabı silmek, hukuk ekibine aktarmak. Microsoft Agent Framework, **onay gerektiren** araçları destekler: aracı eylemi önerir, yürütme duraklatılır, bir insan onaylar veya reddeder ve iş akışı sürdürülür. Bu temel özelliği [Ders 6'da](../06-building-trustworthy-agents/README.md)gördünüz; burada dağıtacaksınız.

**Üretimde MCP.** [MCP](../11-agentic-protocols/README.md) aracınızın standart bir arayüz üzerinden harici araçları kullanmasını sağlar. Üretimde her MCP sunucusunu güvenilmeyen bir sınır olarak ele alın: sunucu sürümünü sabitleyin, kapsamı belirlenmiş bir kimlikle çalıştırın, çıktılarını doğrulayın ve hiçbir zaman sırları sunucuya açmayın. MCP sunucusu bir bağımlılıktır; bağımlılıklar güncellenir, denetlenir ve hız sınırına tabi tutulur.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Bu üç şema — geliştirme, dağıtım, çalışma zamanı — yaşamının üç aşamasındaki aynı aracıyı gösterir. Sonraki laboratuvarda onu oluşturma adımları anlatılır.

## Uygulamalı Laboratuvar: Üretime Hazır Müşteri Destek Aracısı

Açın [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ve baştan sona uygulayın. Şunları içeren bir **Contoso müşteri destek aracısı** oluşturacaksınız; tüm üretim gereksinimleri buna bağlanmıştır:

1. **Araç çağırma** — sipariş durumunu sorgulama ve destek biletleri açma.
2. **RAG** — bilgi tabanından ilke sorularını yanıtlama (Azure AI Search; not defterinin bir Search kaynağı olmadan çalışabilmesi için bellek içi geri dönüş seçeneği bulunur).
3. **Bellek** — konuşmanın farklı turlarında müşteriyi hatırlama.
4. **Model yönlendirme** — karmaşıklık sınıflandırıcısı her isteği küçük veya büyük bir modele yönlendirir.
5. **Yanıt önbelleğe alma** — yinelenen sorular önbellekten yanıtlanır.
6. **İnsan onayı** — her para iadesi bir karar için duraklatılır ve bir eşiği aşan iadeler imzalı onay için bir kişiye gönderilir.
7. **Değerlendirme işlem hattı** — küçük bir çevrimdışı test kümesi aracıyı puanlar ve sürüm kapısı görevi görür.
8. **Gözlemlenebilirlik** — her isteğin çevresinde OpenTelemetry izlemesi.

### Adım Adım İnceleme

Not defteri, üretimle ilgili her konu kendi başına çalışan, bağımsız bir bölüm olacak şekilde düzenlenmiştir. Temelinde yönlendirme ve önbelleğe alma istek işleyicisi bulunur:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Bir sürümü koruyan değerlendirme kapısı şöyle görünür:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Her satırı okuyun — not defteri temel yapı taşlarını kasıtlı olarak küçük tutar, böylece hiçbir şey bir çerçeve çağrısının arkasında gizlenmez.

## Dağıtılmış Bir Aracıyı Duman Testleriyle Doğrulama

Yukarıdaki değerlendirme kapısı *çevrimdışı* aracı nesneniz üzerinde çalışır. Aracı Hosted Agent olarak dağıttıktan sonra bir kontrol daha gerekir; bu kontrol daha da ucuzdur: **dağıtılan uç nokta gerçekten yanıt veriyor mu?**

Dağıtımın "başarılı" olması yalnızca kontrol düzleminin tanımı kabul ettiğini kanıtlar; aracının yanıt verdiğini kanıtlamaz. Eksik bir bağımlılık, hatalı model yönlendirmesi veya süresi dolmuş bir bağlantı, yeşil görünen ancak hiçbir şey döndürmeyen bir dağıtıma yol açabilir. Bir **duman testi** bunu her dağıtımda saniyeler içinde, tam bir değerlendirmenin maliyetine katlanmadan yakalar.

Bu depoda, [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action temel alınarak oluşturulmuş, kullanıma hazır bir duman testi işlem hattı bulunur:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) Contoso destek aracısına yönelik istemleri ve doğrulamaları içerir (ilkelere dayalı yanıtlar, sipariş sorgulama, konu dışına çıkmama ve çok turlu ileti dizisi sürekliliği). Diğer derslerin aracı katalogları da yanında bulunur; bkz. [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) Azure OIDC ile oturum açar ve her istemi aracının Responses uç noktasına POST eder; doğrulamalardan herhangi biri başarısız olursa işi başarısız kılar.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Aracınızı dağıttıktan sonra **Actions** sekmesinden çalıştırın; Foundry proje uç noktanızı ve aracı adını sağlayın. Federasyon kimliği, aracıyı değiştirmeden uç noktayı çağırır: aracıya **Foundry Agent Consumer** rolünü verin veya birden fazla aracıyı sınamak için projeye verin. Katmanları bir piramit gibi düşünün: duman testleri (erişilebilir ve yanıt veriyor mu?) her dağıtımda çalışır, çevrimdışı değerlendirme (yayına çıkacak kadar iyi mi?) yayımlamadan önce çalışır ve çevrimiçi değerlendirme (gerçek kullanımda nasıl performans gösteriyor?) sürekli çalışır.

## Bilgi Kontrolü

Ödeve geçmeden önce anladıklarınızı sınayın.

**1. Üretim ortamındaki bir aracının yaklaşık ne kadarı "model"dir ve geri kalanı nedir?**

<details>
<summary>Yanıt</summary>

Model, sistemin azınlıkta kalan bir parçasıdır; genellikle yaklaşık %20 olduğu söylenir. Geri kalanı operasyonel iskelettir: barındırma ve sürüm oluşturma, kimlik ve RBAC, harici durum yönetimi, hata işleme, maliyet takibi, değerlendirme ve insanın döngüye dahil olduğu denetimler. Üretime geçiş, büyük ölçüde akıl yürütme döngüsünün *çevresinde* yer alan her şeyi oluşturmaktan ibarettir.
</details>

**2. Ne zaman istemci tarafından barındırılan bir aracı yerine Hosted Agent tercih edersiniz?**

<details>
<summary>Yanıt</summary>

Kendi çerçevenizi ve akıl yürütme döngünüzü korurken Foundry'nin kapsayıcı barındırma, uç nokta, ölçeklendirme, kimlik ve gözlemlenebilirlik işlerini yönetmesini istiyorsanız Hosted Agent seçin. Kodunuzun ve bağımlılıklarınızın bakımını yine siz yaparsınız. Kodun kendi uygulama sürecinizde kalması gerekiyorsa istemci tarafından barındırılanı; düzenlemeyi de Foundry'nin üstlenmesini istiyorsanız istem aracısını seçin.
</details>

**3. Ölçeklenebilir bir aracının kendi işlem belleğinde durum bilgisi tutmaması neden gerekir?**

<details>
<summary>Yanıt</summary>

Böylece herhangi bir örnek herhangi bir isteği işleyebilir; bu da sabit oturumlar olmadan yatay ölçeklendirmeyi mümkün kılar. Kullanıcı başına konuşma durumu bir iş parçacığı deposuna veya bellek hizmetine aktarılır. Durum işlem belleğinde tutulsa yeniden başlatmada kaybolur ve yükü serbestçe dağıtamazdınız.
</details>

**4. Model yönlendirmesi hangi sorunu çözer ve değerlendirmeyle nasıl ilişkilidir?**

<details>
<summary>Yanıt</summary>

Yönlendirme, basit istekleri küçük, ucuz ve hızlı bir modele gönderir; büyük modeli ise gerçek akıl yürütme gerektiren durumlara ayırarak hem gecikmeyi hem maliyeti kontrol eder. Değerlendirmeyle ilişkilidir; çünkü küçük modelin bir istek sınıfı için yeterince iyi olduğunu *kanıtlayan* değerlendirmedir; değerlendirme olmadan yönlendirme yapmak tahminde bulunmaktır.
</details>

**5. "Değerlendirme kapısı" nedir ve yaşam döngüsünün neresinde yer alır?**

<details>
<summary>Yanıt</summary>

Değerlendirme kapısı, yeni bir aracı sürümünü çevrimdışı bir test kümesine karşı çalıştırır ve geçme oranı belirlenen eşiği aşmadıkça dağıtımı engeller. Yaşam döngüsünde "sürüm" ile "dağıtım" arasında yer alır; böylece kalite, dağıtımdan sonra denetlenen bir unsur değil, yayımlamanın ön koşulu olur.
</details>

**6. Üretimde bir MCP sunucusu neden güvenilmeyen bir sınır olarak ele alınmalıdır?**

<details>
<summary>Yanıt</summary>

Çünkü aracınızın çağırdığı harici bir bağımlılıktır. Sürümünü sabitlemeli, kapsamı sınırlandırılmış bir kimlikle çalıştırmalı, çıktılarını doğrulamalı, hızını sınırlamalı ve sırları ona asla açmamalısınız; herhangi bir üçüncü taraf bağımlılığına uyguladığınız disiplinin aynısı. Çıktıları aracınızın akıl yürütmesine dahil olur; dolayısıyla doğrulanmamış güvenlik bir güvenlik riskidir.
</details>

**7. Üretimdeki aracı maliyetini genellikle en çok etkileyen tek değişiklik nedir ve neden?**

<details>
<summary>Yanıt</summary>

Modeli doğru boyutlandırmak, yani değerlendirme kapınızı hâlâ geçen en küçük modeli kullanmak. Maliyeti belirleyen esas unsur belirteçlerdir ve kalite eşiğini karşılayan küçük bir model neredeyse her zaman büyük bir modelden daha ucuzdur. Önbelleğe alma ve yönlendirme maliyeti daha da azaltır; ancak doğru temel modeli seçmek en büyük ilk etkiyi yaratır.
</details>

**Aralık öznitelikleri gibi `customer.tier` ve `routed.model` gözlemlenebilirlikte nasıl bir rol oynar?**

<details>
<summary>Yanıt</summary>

Ham izleri, yanıtlanabilir iş sorularına dönüştürürler. Öznitelikler olmadan elinizde bir yığın aralık olur; özniteliklerle "kurumsal müşteriler küçük modele gereğinden sık mı yönlendiriliyor?" veya "en yavaş isteklerimizi hangi model işliyor?" diye sorabilirsiniz. Öznitelikler, telemetriyi operasyonunuz için önemli boyutlara göre dilimlemenizi sağlar.
</details>

## Ödev

Laboratuvardaki müşteri destek aracısını alın ve belirli bir senaryo için sağlamlaştırın: **bir SaaS şirketi için abonelik faturalandırma destek aracısı.**

Tesliminiz şunları içermelidir:

1. **Araçları** faturalandırmayla ilgili olanlarla değiştirin: `get_subscription_status`, `get_invoice`, ve `issue_credit` (50'nin üzerindeki krediler $insan onayı gerektirsin).
2. **Üç RAG belgesi ekleyin** şirketin iade politikasını, faturalandırma döngüsünü ve iptal politikasını kapsayan.
3. **Değerlendirme kümesini** en az sekiz duruma genişletin; bunların en az ikisi *onay* için insan sürecini tetiklemeli; değerlendirme kapınızın doğru şekilde geçip geçmediğini veya başarısız olup olmadığını doğrulayın.
4. **Bir maliyet raporu ekleyin**: aracı üzerinden karışık on sorgu çalıştırdıktan sonra, kaçının küçük modele, kaçının büyük modele yönlendirildiğini ve kaçının önbellekten sunulduğunu yazdırın.

Kısa bir paragraf yazın (bir Markdown hücresinde) seçtiğiniz model yönlendirme kuralını ve bunu gerçek trafikle nasıl doğrulayacağınızı açıklayan. Tek bir doğru yanıt yoktur; üretimle ilgili unsurları tutarlı bir şekilde bir araya getirip getirmediğiniz değerlendirilecektir.

## Özet

Bu derste Microsoft Foundry ile bir aracıyı prototipten üretime taşıdınız:

- Üretime geçişin büyük bölümü **operasyonel iskeleyi** modelin çevresinde kurmaktan ibarettir: barındırma, kimlik, durum, hata işleme, maliyet, kalite ve güven.
- Üç **dağıtım modelini** öğrendiniz: istemci tarafından barındırılan, Hosted Agents ve Agent Workflows; ayrıca her birinin hangi durumlara uygun olduğunu gördünüz.
- Aracı **yaşam döngüsünü**, çevrimdışı **değerlendirmenin bir yayın kapısı görevi gördüğü** ve çevrimiçi gözlemlenebilirliğin hataları test kümesine geri beslediği şekilde ele aldınız.
- Ölçeklendirme **stratejilerini** uyguladınız: durum bilgisiz tasarım, model yönlendirmesi, önbelleğe alma ve sınırlandırılmış eşzamanlılık; bunları **maliyet optimizasyonuyla**.
- ilişkilendirdiniz. Ayrıca **kurumsal denetimleri**: RBAC, insan onayı ve üretim için güvenli MCP entegrasyonunu devreye aldınız.
- Tüm bu unsurları çalıştırılabilir kodda bir araya getiren **üretime hazır bir müşteri destek aracısı** oluşturdunuz.

Bir sonraki derste tam tersi yönde ilerleyeceksiniz: aracıları bulutta ölçeklendirmek yerine onları *indirip* tek bir geliştirici makinesine getirecek ve tamamen yerel olarak çalıştıracaksınız.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry belgeleri</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'a genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry'de Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Yayımlamaya hazır mısınız?

Üretim aracısının çevresindeki operasyonel iskeleyi gördünüz: dağıtım modelleri, değerlendirme kapıları, gözlemlenebilirlik, maliyet denetimleri ve kurumsal korumalar. 17. ve 18. derslerde yerel aracılar ve aracı güvenliğiyle devam edeceksiniz. Bu uygulamaları tek bir aracı üzerinde uçtan uca bir araya getiren ayrı bir üretim yolculuğu için şunu inceleyin:

**[Yapay Zeka Aracılarını Sıfırdan Üretime Oluşturma](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** sırasıyla izlenmek üzere tek bir örnek kullanılarak tasarlanmıştır: bir **Geliştirici Oryantasyon aracısı**. Bu aracı tüm yaşam döngüsü boyunca ele alır:

- **Tasarlayın**, ve ardından **oluşturun** Microsoft Agent Framework ile.
- **Değerlendirin** bu derste kullandığınız aynı yayın kapısı yaklaşımıyla Microsoft Foundry'de.
- **Dağıtın** barındırılan bir aracı olarak ve üretime hazırlayın: idare, bellek, MCP üzerinden bir araç kutusu ve A2A.

Kurs, burada ele alınan üretim konularını tek bir aracının tüm yaşam döngüsü boyunca bir araya getirir.

## Önceki Ders

[Bilgisayar Kullanım Aracıları Oluşturma (CUA)](../15-browser-use/README.md)

## Sonraki Ders

[Yerel Yapay Zeka Aracıları Oluşturma](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->