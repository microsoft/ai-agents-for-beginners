# Microsoft Foundry ile Ölçeklenebilir Ajanları Dağıtma

![Ölçeklenebilir Ajanları Dağıtma](../../../translated_images/tr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Bu noktaya kadar kursta dizüstü bilgisayarınızda, bir not defterinde çalışan ve şu araçla yönettiğiniz ajanlar oluşturdunuz: `az login` ve birkaç ortam değişkeni. Öğrenmek için tam da doğru yöntem budur. Ancak saat sabahın üçünde binlerce müşterinin güvendiği bir ajanı çalıştırmak için doğru yöntem değildir.

Bu ders, "benim makinemde çalışıyor" ile "üretimde güvenilir ve uygun maliyetli çalışıyor" arasındaki farkı ele alıyor. Bu farkı şu araçları kullanarak kapatıyoruz: **Microsoft Foundry** ve **Microsoft Foundry Agent Service**, ve bunu araçları, bilgi getirme, belleği, değerlendirmesi ve izlemesi olan gerçek bir müşteri destek ajanı oluşturarak yapıyoruz.

## Giriş

Bu derste şunlar ele alınacak:

- Şu iki kavram arasındaki fark: **prototip ajan** ve **dağıtılmış ajan**, ve geçişin neden büyük ölçüde modelin *çevresindeki* her şeyle ilgili olduğu.
- **Ajan dağıtım örüntüleri** ajanlar için: istemci tarafından barındırılan, hizmet tarafından barındırılan (Barındırılan Ajanlar)ve iş akışı tarafından düzenlenen.
- Microsoft Foundry'deki **ajan yaşam döngüsü** — oluşturma, sürümleme, dağıtma, değerlendirme, gözlemleme, kullanımdan kaldırma.
- **Ölçeklendirme stratejileri**: model yönlendirme, önbelleğe alma, eşzamanlılık ve durumsuz tasarım.
- **Gözlemlenebilirlik** OpenTelemetry ve Foundry izlemeleriyle.
- **Maliyet optimizasyonu** model seçimi, yönlendirme ve değerlendirme kapıları aracılığıyla.
- **Kurumsal konular**: yönetişim, insan onayı ve MCP sunucularını üretimde güvenli şekilde çalıştırma.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Belirli bir ajan iş yükü için doğru dağıtım örüntüsünü seçmek.
- Sürümü yönetilen, yönetişime tabi ve gözlemlenebilir olması için bir ajanı Microsoft Foundry Agent Service'e dağıtmak.
- Bir ajanı izleme için donatmak ve her sürümden önce çalışan bir değerlendirme hattı kurmak.
- Büyük ölçekte gecikme ve maliyetleri kontrol altında tutmak için model yönlendirme ve önbelleğe alma uygulamak.
- Yüksek riskli eylemler için insan onayı kapısı eklemek ve MCP sunucusunu üretimde güvenli bir şekilde tümleştirmek.

## Ön Koşullar

Bu derste önceki dersleri tamamladığınız ve aşağıdakilere aşina olduğunuz varsayılır:

- Şunlarla ajan oluşturma: [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Ders 14).
- [Araç Kullanımı](../04-tool-use/README.md) (Ders 4) ve [Ajan tabanlı RAG](../05-agentic-rag/README.md) (Ders 5).
- [Ajan Belleği](../13-agent-memory/README.md) (Ders 13) ve [Ajan Protokolleri / MCP](../11-agentic-protocols/README.md) (Ders 11).
- [Gözlemlenebilirlik ve Değerlendirme](../10-ai-agents-production/README.md) (Ders 10) — bu ders doğrudan bunun üzerine kuruludur.

Ayrıca şunlara da ihtiyacınız olacak:

- Bir **Azure aboneliği** ve bir **Microsoft Foundry projesi** içinde dağıtılmış en az bir sohbet modeliyle.
- Azure **CLI** projenin dizininde oturum açılmış ve projede **Foundry User** rolüne sahip olmalı. Şu yönergeleri izleyin: [kurs kurulumu ve oturum açma kontrolleri](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ ve depodaki paketler [`requirements.txt`](../../../requirements.txt).

Tüm not defteri için tek bir dağıtım ve bellek içi ilke verileri yeterlidir. İki yönlendirme katmanını denemek için şunları ayarlayın: `AZURE_AI_SMALL_MODEL` ve `AZURE_AI_LARGE_MODEL` aynı projedeki gerçek dağıtım adlarına. İsteğe bağlı Azure AI Search için ikisini de sağlayın: `AZURE_SEARCH_SERVICE_ENDPOINT` ve salt okunur bir sorgu anahtarını şu konuma: `AZURE_SEARCH_API_KEY`Mevcut dizin (`contoso-policies`ya da `AZURE_SEARCH_INDEX_NAME`) aranabilir ilke metni içermeli ve bu metni alınabilir bir `content` alanında döndürmelidir. Not defteri dizini sorgular; dizin oluşturmaz veya doldurmaz.

## Prototipten Üretime: Gerçekte Neler Değişir?

Bir prototip ajanla üretim ajanı aynı temel döngüyü paylaşır: akıl yürütme, araçları çağırma, yanıt verme. Değişen, bu döngünün çevresindeki her şeydir. Üretim ajanında model belki de işin yalnızca %20'sidir; geri kalan %80 operasyonel iskeletten oluşur.

| Konu | Prototip | Üretim |
| --- | --- | --- |
| **Barındırma** | Not defterinizde çalışır | Sürümü yönetilen ve kullanıma sunulan barındırılan bir hizmet olarak çalışır |
| **Kimlik** | Sizin `az login` belirteciniz | Kapsamı belirlenmiş RBAC ile yönetilen kimlik |
| **Durum** | Bellek içindedir, yeniden başlatıldığında kaybolur | Harici depolama (iş parçacığı deposu, bellek hizmeti) |
| **Hata** | Yığın izini görürsünüz | Yeniden denemeler, yedekler, hata kuyruğu, uyarılar |
| **Maliyet** | "Birkaç kuruş tutuyor" | İstek başına izlenir, yönlendirilir, önbelleğe alınır, bütçelenir |
| **Kalite** | Çıktıya gözle bakarsınız | Her sürümden önce otomatik olarak değerlendirilir |
| **Güven** | Her eylemi siz onaylarsınız | Riskli eylemler için ilke + insan denetimi |

Bu tabloyu aklınızda tutun. Aşağıdaki her bölüm bu satırlardan biriyle eşleşir.

## Ajan Dağıtım Örüntüleri

Genellikle birlikte kullanacağınız üç örüntü vardır.

Üretim çalışma zamanı seçmeden önce şunları karşılaştırın: [Ders 02'de Microsoft ajan türlerine genel bakış](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Model, yönergeler ve araçlar yeterliyse Foundry istem ajanını; kendi çerçevenize, durumunuza, ara katman yazılımınıza veya çoklu ajan düzenlemenize ihtiyacınız varsa barındırılan ajanı seçin. Microsoft Copilot düzenleyicisini kullanan bir istem ajanı (önizlemesi) dosya, araç ve becerilerle ilgili yönetilen çok adımlı işler ekler; ancak Microsoft bu önizlemeyi üretim iş yükleri için önermemektedir. Düzenleyici, ayrı bir ajan türü değil, istem ajanı için bir çalışma zamanı tercihidir.

### 1. İstemci Tarafından Barındırılan Ajanlar

Ajan nesnesi, *kendi* uygulama sürecinizin içinde bulunur. Kodunuz model sağlayıcısını doğrudan çağırır; akıl yürütme döngüsü hizmetinizde çalışır. Önceki derslerin her birinde yaptığımız buydu.

- **Şu durumlarda kullanın:** döngü üzerinde tam kontrole, özel ara katman yazılımına ihtiyacınız varsa veya ajanı mevcut bir arka uç içine yerleştiriyorsanız.
- **Ödünleşim:**: ölçeklendirme, durum ve dayanıklılık yönetimini kendiniz üstlenirsiniz.

### 2. Barındırılan Ajanlar (Foundry Agent Service)

Kendi ajan kodunuzu ve çerçevenizi bir kapsayıcıya paketleyin. Akıl yürütme döngüsü ve düzenleme sizin kodunuzun sorumluluğundadır; Foundry ise kapsayıcıyı çalıştırır ve uç nokta, kimlik, ölçeklendirme ve gözlemlenebilirlik sağlar. Bu, düzenlemeyi Foundry'nin de üstlendiği bir istem ajanından farklıdır.

- **Şu durumlarda kullanın:** Foundry tarafından yönetilen barındırma ile kendi çerçevenize, durumunuza, ara katman yazılımınıza veya çoklu ajan düzenlemenize ihtiyacınız varsa.
- **Ödünleşim:**: Foundry barındırmayı yönetse bile ajan mantığınızı ve bağımlılıklarınızı yine siz yönetirsiniz.

### 3. Ajan İş Akışları

Birden çok ajan (ve araç) açık bir denetim akışıyla bir grafikte birleştirilir: sıralı adımlar, dallanma, insan onayı düğümleri ve duraklatılıp sürdürülebilen kalıcı kontrol noktaları. Bu, Microsoft Agent Framework'ün **İş Akışları** özelliğinin dağıtım ölçeğinde uygulanmasıdır.

- **Şu durumlarda kullanın:** tek bir görev birkaç uzman ajana yayılıyorsa veya ortada bir onay adımı gerekiyorsa.
- **Ödünleşim:**: daha fazla hareketli parça; düzenleme düzeyinde gözlemlenebilirlik gerektirir.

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

## Microsoft Foundry'de Ajan Yaşam Döngüsü

Ajan dağıtmak tek seferlik bir `push`işlem değildir. Bu bir döngüdür ve bir yazılım sürüm döngüsüne çok benzer; çünkü tam olarak öyledir.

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

Şu bilgiden devralınan temel fikir: [Ders 10](../10-ai-agents-production/README.md): **çevrimdışı değerlendirme sonradan akla gelen bir düşünce değil, bir geçiş kapısıdır.** Yeni bir ajan sürümü, değerlendirme eşiklerinizi geçmedikçe yayımlanmaz. Çevrimiçi gözlemlenebilirlik, gerçek dünyadaki hataları çevrimdışı test kümenize geri taşır. Döngünün tamamı budur.

## Ölçeklendirme Stratejileri

Ajanı ölçeklendirmek, durumsuz bir web API'sini ölçeklendirmekten farklıdır; çünkü her istek birden çok maliyetli model ve araç çağrısını tetikleyebilir. Yükün büyük kısmını dört teknik karşılar.

**Durumsuz istek işleme.** Sürecinizin belleğinde kullanıcı başına durum tutmayın. Görüşme iş parçacıklarını Foundry iş parçacığı deposunda veya bir bellek hizmetinde kalıcı hâle getirin; böylece her istek herhangi bir örnek tarafından işlenebilir. Yatay olarak ölçeklenmenizi sağlayan şey budur: örnek ekleyin, yapışkan oturumlara gerek kalmasın.

**Model yönlendirme.** Her istek, en yetenekli ve (en pahalı) modelinizi gerektirmez. Basit istekleri (niyet sınıflandırması, kısa ve olgusal yanıtlar) küçük ve hızlı bir modele yönlendirin; büyük modeli gerçek akıl yürütme gerektiren durumlara ayırın. Foundry'nin **Model Router** özelliği bunu sizin için yapabilir; dilerseniz basit bir sınıflandırıcıyı kendiniz de uygulayabilirsiniz. Laboratuvarda kendin yap sürümünü oluşturacaksınız.

**Yanıt önbelleğe alma.** Birçok destek sorgusu birbirine çok benzer: ("parolamı nasıl sıfırlarım?"). Yaygın soruların yanıtlarını önbelleğe alın ve modele hiç başvurmadan sunun. Önbellek isabet oranı mütevazı olsa bile maliyet ve gecikme anlamlı ölçüde azalır.

**Eşzamanlılık ve geri basınç.** Model sağlayıcılarının hız sınırları vardır. Eşzamanlılığı sınırlayın, üstel geri çekilmeyle yeniden denemeler kullanın ve hataları sorunsuzca yönetin: (kuyruğa alınmış bir "üzerinde çalışıyoruz" yanıtı, 500 hatasından iyidir).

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

Göremediğiniz bir şeyi işletebilmeniz mümkün değildir. Ders 10'da ele alındığı gibi Microsoft Agent Framework yerel olarak **OpenTelemetry** izleri üretir; her model çağrısı, araç çağrısı ve düzenleme adımı bir aralığa dönüşür. Üretimde bu aralıkları Microsoft Foundry'ye (veya OTel uyumlu herhangi bir arka uca) aktararak şunları yapabilirsiniz:

- Tek bir müşteri şikâyetini tüm model ve araç çağrıları boyunca baştan sona izleyin.
- Zaman içinde p50/p95 gecikmesini ve istek başına maliyeti izleyin.
- Hata oranındaki ani artışlar ve maliyet anormallikleri için kullanıcılarınız (veya finans ekibiniz) fark etmeden önce uyarı alın.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Şunun gibi öznitelikler: `customer.tier` ve `routed.model` bir izler yığınını yanıtlanabilir sorulara dönüştürür: ("Kurumsal müşteriler çok sık küçük modele mi yönlendiriliyor?").

## Maliyet Optimizasyonu

Üretim ajanlarında maliyeti belirleyen en önemli unsur belirteçlerdir. Etki sırasına göre üç kaldıraç:

1. **Modeli ihtiyaca göre seçin.** Değerlendirme kapınızı geçen küçük bir model, bunu başaran büyük bir modelden neredeyse her zaman daha ucuzdur. Şunları yapmak için değerlendirmeyi kullanın: *kanıtlamak* ihtiyat olsun diye en büyük modeli varsayılan seçmek yerine küçük modelin yeterince iyi olduğunu kanıtlayın.
2. **Karmaşıklığa göre yönlendirin.** Yukarıda belirtildiği gibi, büyük model fiyatlarını yalnızca büyük model düzeyinde akıl yürütme gerektiren istekler için ödeyin.
3. **Önbelleği yoğun kullanın.** En ucuz model çağrısı, hiç yapmadığınız çağrıdır.

Değerlendirme kapıları ve maliyet kontrolü, aynı disiplini iki farklı açıdan ele alır: değerlendirme size *kalite tabanını*, söyler; yönlendirme ve önbelleğe alma ise bu tabanın *maliyetine* olabildiğince yakın kalmanızı sağlar.

## Kurumsal Dağıtım Konuları

**Yönetişim.** Barındırılan ajanlar Foundry'nin RBAC, içerik güvenliği ve denetim günlüğü özelliklerinden yararlanır. Her ajana yalnızca gereksinim duyduğu en düşük ayrıcalık düzeyine sahip bir yönetilen kimlik verin: bilgi tabanına salt okunur erişim, bilet API'sine kapsamı belirlenmiş erişim ve başka hiçbir şey.

**İnsan denetimi.** Bazı eylemler doğrudan otomatikleştirilemeyecek kadar önemli sonuçlar doğurur: geri ödeme yapmak, hesabı silmek, bir hukuk ekibine aktarmak. Microsoft Agent Framework şu özelliği destekler: **onay gerektiren** araçlar: ajan eylemi önerir, yürütme duraklatılır, bir insan onaylar veya reddeder ve iş akışı sürdürülür. Temel yapıyı şurada gördünüz: [Ders 6](../06-building-trustworthy-agents/README.md); burada ise bunu dağıtıyorsunuz.

**Üretimde MCP.** [MCP](../11-agentic-protocols/README.md) ajanınızın harici araçları standart bir arayüz üzerinden kullanmasını sağlar. Üretimde her MCP sunucusunu güvenilmeyen bir sınır olarak değerlendirin: sunucu sürümünü sabitleyin, kapsamı belirlenmiş bir kimlikle çalıştırın, çıktılarını doğrulayın ve ona asla sırları açmayın. Bir MCP sunucusu bir bağımlılıktır; bağımlılıklar güncellenir, denetlenir ve hız sınırlarına tabi tutulur.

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

Bu üç diyagram (geliştirme, dağıtım, çalışma zamanı), yaşamının üç aşamasındaki aynı ajanı gösterir. Ardından gelen laboratuvar, bu ajanı oluşturma sürecinde size rehberlik eder.

## Uygulamalı Laboratuvar: Üretime Hazır Bir Müşteri Destek Ajanı

Şunu açın: [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) ve baştan sona uygulayın. Şunları içeren bir **Contoso müşteri destek ajanı** oluşturacak ve tüm üretim gereksinimlerini bağlayacaksınız:

1. **Araç çağırma** — sipariş durumunu sorgulama ve destek bileti açma.
2. **RAG** — bilgi tabanından ilke sorularını yanıtlama (Azure AI Search; not defterinin Search kaynağı olmadan da çalışabilmesi için bellek içi geri dönüş seçeneğiyle).
3. **Bellek** — müşteriyi konuşmanın farklı turları boyunca hatırlama.
4. **Model yönlendirme** — karmaşıklık sınıflandırıcısı her isteği küçük veya büyük bir modele yönlendirir.
5. **Yanıt önbelleğe alma** — yinelenen sorular önbellekten yanıtlanır.
6. **İnsan onayı** — belirli bir eşiği aşan geri ödemeler, insan onayı için duraklatılır.
7. **Değerlendirme hattı** — küçük bir çevrimdışı test kümesi ajanı puanlar ve sürüm geçiş kapısı görevi görür.
8. **Gözlemlenebilirlik** — her isteğin çevresinde OpenTelemetry izlemesi.

### Adım Adım İnceleme

Not defteri, her üretim konusunun kendi içinde tamamlanmış ve çalıştırılabilir bir bölüm olacağı şekilde düzenlenmiştir. Temelinde yönlendirme ile önbelleğe almayı birleştiren istek işleyicisi bulunur:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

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

Her satırı okuyun: çerçeve çağrılarının arkasında hiçbir şey gizlenmesin diye not defterindeki temel yapı taşları özellikle küçük tutulmuştur.

## Dağıtılmış Bir Ajanı Duman Testleriyle Doğrulama

Yukarıdaki değerlendirme kapısı *çevrimdışı olarak* ajan nesnenizde çalışır. Ajanı Barındırılan Ajan olarak dağıttıktan sonra, bir kontrol daha gerekir; bu kontrol daha da ucuzdur: **dağıtılmış uç nokta gerçekten yanıt veriyor mu??**

Bir dağıtımın “başarılı” olması yalnızca kontrol düzleminin tanımı kabul ettiğini kanıtlar; aracının yanıt verdiğini kanıtlamaz. Eksik bir bağımlılık, hatalı model yönlendirmesi veya süresi dolmuş bir bağlantı, hiçbir şey döndürmeyen yeşil durumdaki bir dağıtıma yol açabilir. Bir **duman testi** bunu her dağıtımda, tam değerlendirme maliyetine katlanmadan, saniyeler içinde yakalar.

Bu depoda, şu temeli kullanan ve kullanıma hazır bir duman testi işlem hattı bulunur: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) Contoso destek aracısı için istemleri ve doğrulamaları içerir (politika yanıtlarının kaynaklara dayanması, sipariş sorgulama, konu dışına çıkmama ve çok turlu konuşma sürekliliği). Diğer derslerdeki aracılar için kataloglar da bu dosyanın yanında bulunur; bkz. [`tests/README.md`](../tests/README.md).
- **İş akışı** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) Azure OIDC ile oturum açar ve her istemi aracının Responses uç noktasına POST eder; herhangi bir doğrulama başarısız olursa işi başarısız kılar.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Aracınız dağıtıldıktan sonra **Eylemler** sekmesinden çalıştırın; Foundry proje uç noktanızı ve aracı adını sağlayın. Birleşik kimlik aracıyı değiştirmeden uç noktayı çağırır: bu kimliğe aracıda veya birden fazla aracı test etmek için projede **Foundry Agent Consumer** rolünü verin. Katmanları bir piramit olarak düşünün: duman testleri (erişilebilir mi ve yanıt veriyor mu?) her dağıtımda çalışır; çevrimdışı değerlendirme (yayına hazır mı?) yükseltmeden önce çalışır; çevrimiçi değerlendirme ise (gerçek kullanımda nasıl performans gösteriyor?) sürekli çalışır.

## Bilgi Kontrolü

Ödeve geçmeden önce anladıklarınızı sınayın.

**1. Üretimdeki bir aracının yaklaşık ne kadarı “model”dir, geri kalanı nedir?**

<details>
<summary>Yanıt</summary>

Model, sistemin azınlık kısmıdır; genellikle yaklaşık %20 olduğu belirtilir. Geri kalanı operasyonel iskele oluşturur: barındırma ve sürüm oluşturma, kimlik ve RBAC, harici duruma alma, hata yönetimi, maliyet takibi, değerlendirme ve insan denetimli kontroller. Üretime geçiş çoğunlukla, akıl yürütme döngüsünün *çevresinde* yer alan her şeyi oluşturmaktan ibarettir.
</details>

**2. İstemci tarafından barındırılan bir aracı yerine Hosted Agent'ı ne zaman seçersiniz?**

<details>
<summary>Yanıt</summary>

Kendi çerçevenizi ve akıl yürütme döngünüzü korurken Foundry'nin kapsayıcı barındırmayı, uç noktayı, ölçeklendirmeyi, kimliği ve gözlemlenebilirliği yönetmesini istiyorsanız Hosted Agent'ı seçin. Kodunuzun ve bağımlılıklarınızın bakımını yine siz yaparsınız. Kodun kendi uygulama sürecinizde kalması gerekiyorsa istemci tarafından barındırılanı; orkestrasyonu da Foundry'nin üstlenmesini istiyorsanız istem aracısını seçin.
</details>

**3. Ölçeklenebilir bir aracı neden kendi süreç belleğinde durumsuz olmalıdır?**

<details>
<summary>Yanıt</summary>

Böylece her örnek her isteği işleyebilir ve oturum bağlılığı olmadan yatay ölçeklendirme mümkün olur. Kullanıcı başına konuşma durumu, bir iş parçacığı deposuna veya bellek hizmetine aktarılır. Durum süreç belleğinde tutulursa yeniden başlatmada kaybolur ve yükü serbestçe dağıtamazsınız.
</details>

**4. Model yönlendirme hangi sorunu çözer ve değerlendirmeyle nasıl ilişkilidir?**

<details>
<summary>Yanıt</summary>

Yönlendirme, basit istekleri küçük, ucuz ve hızlı bir modele gönderir; büyük modeli ise gerçek akıl yürütme gerektiren istekler için ayırarak hem gecikmeyi hem maliyeti kontrol eder. Değerlendirmeyle ilişkilidir; çünkü değerlendirme, küçük modelin bir istek sınıfı için yeterince iyi olduğunu *kanıtlar* — değerlendirme olmadan yönlendirme yapmak tahminde bulunmaktır.
</details>

**5. “Değerlendirme kapısı” nedir ve yaşam döngüsünün neresinde bulunur?**

<details>
<summary>Yanıt</summary>

Bir değerlendirme kapısı, yeni bir aracı sürümüne karşı çevrimdışı bir test kümesi çalıştırır ve geçme oranı belirlenen eşiği aşmadıkça dağıtımı engeller. Yaşam döngüsünde “sürüm” ile “dağıtım” arasında yer alır; böylece kalite, dağıtımdan sonra kontrol edilen bir şey değil, sürümün ön koşulu olur.
</details>

**6. MCP sunucusu üretimde neden güvenilmeyen bir sınır olarak ele alınmalıdır?**

<details>
<summary>Yanıt</summary>

Çünkü aracınızın çağırdığı harici bir bağımlılıktır. Sürümünü sabitlemeli, kapsamı sınırlı bir kimlikle çalıştırmalı, çıktılarını doğrulamalı, hızını sınırlamalı ve sırları ona asla açmamalısınız; herhangi bir üçüncü taraf bağımlılığına uyguladığınız disiplinin aynısını uygulayın. Çıktıları aracınızın akıl yürütmesine dahil olduğundan, doğrulamadan güvenmek bir güvenlik riskidir.
</details>

**7. Üretimdeki aracı maliyetini genellikle en çok etkileyen tek değişiklik hangisidir ve neden?**

<details>
<summary>Yanıt</summary>

Modeli doğru boyutlandırmak, yani değerlendirme kapınızı hâlâ geçen en küçük modeli kullanmak. Maliyet ağırlıklı olarak belirteçlere bağlıdır ve kalite eşiğini karşılayan daha küçük bir model, neredeyse her zaman daha büyük bir modelden daha ucuzdur. Önbelleğe alma ve yönlendirme maliyeti daha da azaltır; ancak doğru temel modeli seçmek, ilk aşamada en büyük etkiyi yaratır.
</details>

**8. Gözlemlenebilirlikte `customer.tier` ve `routed.model` gibi span öznitelikleri nasıl bir rol oynar?**

<details>
<summary>Yanıt</summary>

Ham izleri yanıtlanabilir iş sorularına dönüştürürler. Öznitelikler olmadan elinizde bir span yığını olur; özniteliklerle “kurumsal müşteriler çok sık küçük modele mi yönlendiriliyor?” veya “en yavaş isteklerimizi hangi model işliyor?” diye sorabilirsiniz. Öznitelikler, telemetriyi operasyonunuz için önemli boyutlara göre incelemenizi sağlar.
</details>

## Ödev

Laboratuvardaki müşteri destek aracısını alın ve belirli bir senaryo için güçlendirin: **bir SaaS şirketi için abonelik faturalandırma destek aracısı.**

Gönderiminiz şunları içermelidir:

1. **Araçları** faturalandırmayla ilgili olanlarla değiştirin: `get_subscription_status`, `get_invoice`, ve `issue_credit` (krediler için onay eşiği: $50).
2. **üç RAG belgesi ekleyin** şirketin iade politikasını, faturalandırma döngüsünü ve iptal politikasını kapsayan.
3. **Değerlendirme kümesini** en az sekiz duruma çıkarın; en az ikisi *tetiklemesi* gereken insan onayı akışını içersin ve değerlendirme kapınızın doğru şekilde başarılı veya başarısız olduğunu doğrulayın.
4. **Bir maliyet raporu ekleyin**: aracı üzerinden karışık on sorgu çalıştırdıktan sonra küçük modele kaçının, büyük modele kaçının yönlendirildiğini ve kaçının önbellekten sunulduğunu yazdırın.

Kısa bir paragraf yazın (bir Markdown hücresinde) hangi model yönlendirme kuralını seçtiğinizi ve bunu gerçek trafikle nasıl doğrulayacağınızı açıklayın. Tek bir doğru yanıt yoktur; üretimle ilgili konuları tutarlı biçimde bir araya getirip getirmediğiniz değerlendirilecektir.

## Özet

Bu derste Microsoft Foundry ile bir aracıyı prototipten üretime taşıdınız:

- Üretime geçiş, çoğunlukla modelin çevresindeki **operasyonel iskeleyi** — barındırma, kimlik, durum, hata yönetimi, maliyet, kalite ve güven — oluşturmaktan ibarettir.
- Üç **dağıtım modelini** — istemci tarafından barındırılan, Hosted Agents ve Agent Workflows — ve her birinin ne zaman uygun olduğunu öğrendiniz.
- Aracı **yaşam döngüsünü**, çevrimdışı **değerlendirmenin sürüm kapısı işlevi gördüğü** ve çevrimiçi gözlemlenebilirliğin hataları test kümesine geri taşıdığı şekilde ele aldınız.
- Şunları uyguladınız: **ölçeklendirme stratejileri** — durumsuz tasarım, model yönlendirme, önbelleğe alma ve sınırlandırılmış eşzamanlılık — ve bunları **maliyet optimizasyonuna**.
- bağladınız. Şunları entegre ettiniz: **kurumsal denetimleri**: RBAC, insan denetimli onay ve üretim için güvenli MCP entegrasyonu.
- Şunları oluşturdunuz: **üretime hazır bir müşteri destek aracısı** ve tüm bu konuları çalıştırılabilir kodda bir araya getirdiniz.

Bir sonraki ders ters yönde ilerliyor: aracıları bulutta ölçeklendirmek yerine onları *indirip* tek bir geliştirici makinesine taşıyacak ve tamamen yerel olarak çalıştıracaksınız.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry belgeleri</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'e genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry'de Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Yayımlamaya hazır mısınız?

Üretim aracısının çevresindeki operasyonel iskeleyi gördünüz: dağıtım modelleri, değerlendirme kapıları, gözlemlenebilirlik, maliyet denetimleri ve kurumsal güvenlik önlemleri. 17. ve 18. derslerde bu kursa yerel aracılar ve aracı güvenliğiyle devam ediliyor. Bu uygulamaları tek bir aracı üzerinde bir araya getiren, uçtan uca ve ayrı bir üretim yolculuğu için şunu keşfedin:

**[Yapay Zekâ Aracılarını Sıfırdan Üretime Oluşturma](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** tek bir örnek kullanarak sırayla izlenecek şekilde tasarlanmıştır: bir **Geliştirici Oryantasyon aracısı**. Bu aracı tüm yaşam döngüsü boyunca ilerletir:

- **Tasarlayın**, ve ardından **oluşturun** (Microsoft Agent Framework ile).
- **Microsoft Foundry'de** değerlendirin; bu, bu derste kullandığınız aynı sürüm kapısı yaklaşımıdır.
- **Bir barındırılan aracı olarak** dağıtın ve üretime hazırlayın: yönetişim, bellek, MCP tabanlı araç kutusu ve A2A.

Kurs, burada ele alınan üretim konularını tek bir aracının tüm yaşam döngüsü üzerinden birbirine bağlar.

## Önceki Ders

[Bilgisayar Kullanım Aracıları Oluşturma (CUA)](../15-browser-use/README.md)

## Sonraki Ders

[Yerel Yapay Zekâ Aracıları Oluşturma](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->