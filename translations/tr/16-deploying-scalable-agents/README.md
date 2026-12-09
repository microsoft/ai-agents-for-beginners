# Microsoft Foundry ile Ölçeklenebilir Aracıları Dağıtma

![Ölçeklenebilir Aracıları Dağıtma](../../../translated_images/tr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Kursun bu noktasına kadar dizüstü bilgisayarınızda, bir not defterinin içinde, `az login` ve bir avuç ortam değişkeniyle çalışan aracılar oluşturdunuz. Öğrenmek için bu tam da doğru yöntemdir. Ancak sabah 3'te binlerce müşterinin güvendiği bir aracıyı çalıştırmak için doğru yöntem değildir.

Bu ders, "makinemde çalışıyor" ile "üretimde güvenilir ve uygun maliyetli şekilde çalışıyor" arasındaki farkı ele alıyor. Bu farkı **Microsoft Foundry** ve **Microsoft Foundry Agent Service** kullanarak kapatacağız ve bunu araçlara, getirmeye, belleğe, değerlendirmeye ve izlemeye sahip gerçek bir müşteri destek aracısı oluşturarak yapacağız.

## Giriş

Bu derste şunları ele alacağız:

- **Prototip aracısı** ile **dağıtılmış aracı** arasındaki farkı ve geçişin neden çoğunlukla modelin *çevresindeki* her şeyle ilgili olduğunu.
- Aracılar için **dağıtım kalıplarını**: istemcide barındırılan, hizmette barındırılan (Hosted Agents) ve iş akışıyla düzenlenen.
- Microsoft Foundry'deki **aracı yaşam döngüsünü** — oluşturma, sürümleme, dağıtma, değerlendirme, gözlemleme, kullanımdan kaldırma.
- **Ölçeklendirme stratejilerini**: model yönlendirme, önbelleğe alma, eşzamanlılık ve durum bilgisi tutmayan tasarım.
- OpenTelemetry ve Foundry izleme ile **gözlemlenebilirliği**.
- Model seçimi, yönlendirme ve değerlendirme kapıları aracılığıyla **maliyet optimizasyonunu**.
- **Kurumsal konuları**: yönetişim, insan onayı ve MCP sunucularını üretimde güvenli şekilde çalıştırma.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Belirli bir aracı iş yükü için doğru dağıtım kalıbını seçmek.
- Sürümlenmiş, yönetilen ve gözlemlenebilir olması için bir aracıyı Microsoft Foundry Agent Service'e dağıtmak.
- Bir aracıyı izleme için yapılandırmak ve her sürümden önce çalışan bir değerlendirme hattını devreye almak.
- Ölçek büyüdükçe gecikme ve maliyeti denetim altında tutmak için model yönlendirme ve önbelleğe alma uygulamak.
- Yüksek riskli eylemler için insan onayı kapısı eklemek ve bir MCP sunucusunu üretimde güvenli bir şekilde tümleştirmek.

## Önkoşullar

Bu ders, önceki dersleri tamamladığınızı ve şu konularda rahat olduğunuzu varsayar:

- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) ile aracı oluşturma (Ders 14).
- [Araç Kullanımı](../04-tool-use/README.md) (Ders 4) ve [Agentic RAG](../05-agentic-rag/README.md) (Ders 5).
- [Aracı Belleği](../13-agent-memory/README.md) (Ders 13) ve [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Ders 11).
- [Gözlemlenebilirlik ve Değerlendirme](../10-ai-agents-production/README.md) (Ders 10) — bu ders doğrudan bunların üzerine kuruludur.

Ayrıca şunlara ihtiyacınız olacak:

- En az bir dağıtılmış sohbet modelinin bulunduğu bir **Azure aboneliği** ve bir **Microsoft Foundry projesi**.
- Projenin dizininde oturum açmış **Azure CLI** ve projede **Foundry User** rolü. [Kurs kurulumu ve oturum açma denetimlerini](../00-course-setup/README.md#verify-your-setup) izleyin.
- Python 3.12+ ve depodaki [`requirements.txt`](../../../requirements.txt) paketleri.

Not defterinin tamamı için tek bir dağıtım ve bellekteki ilke verileri yeterlidir. İki yönlendirme katmanını denemek için `AZURE_AI_SMALL_MODEL` ve `AZURE_AI_LARGE_MODEL` değişkenlerini aynı projedeki gerçek dağıtım adlarına ayarlayın. İsteğe bağlı Azure AI Search için hem `AZURE_SEARCH_SERVICE_ENDPOINT` hem de `AZURE_SEARCH_API_KEY` içinde salt okunur bir sorgu anahtarı sağlayın. Mevcut dizin (`contoso-policies` veya `AZURE_SEARCH_INDEX_NAME`), aranabilir ilke metni içermeli ve bunu alınabilir bir `content` alanında döndürmelidir. Not defteri dizinde sorgu çalıştırır; dizini oluşturmaz veya doldurmaz.

## Prototipten Üretime: Gerçekte Neler Değişir?

Bir prototip aracısı ile üretim aracısı aynı temel döngüyü paylaşır — akıl yürütme, araçları çağırma, yanıt verme. Değişen, bu döngünün etrafındaki her şeydir. Model, üretim aracısının belki %20'sidir; diğer %80'lik kısmı operasyonel iskelettir.

| Konu | Prototip | Üretim |
| --- | --- | --- |
| **Barındırma** | Not defterinizde çalışır | Barındırılan bir hizmet olarak çalışır, sürümlenir ve kullanıma sunulur |
| **Kimlik** | `az login` belirteciniz | Kapsamı belirlenmiş RBAC'ye sahip yönetilen kimlik |
| **Durum** | Bellekte, yeniden başlatıldığında kaybolur | Harici olarak saklanır (iş parçacığı deposu, bellek hizmeti) |
| **Hata** | Hata izini görürsünüz | Yeniden denemeler, geri dönüş seçenekleri, başarısız ileti kuyruğu, uyarılar |
| **Maliyet** | "Birkaç kuruş tutuyor" | İstek başına izlenir, yönlendirilir, önbelleğe alınır, bütçelenir |
| **Kalite** | Çıktıyı gözden geçirirsiniz | Her sürümden önce otomatik olarak değerlendirilir |
| **Güven** | Her eylemi siz onaylarsınız | Riskli eylemler için ilke + insan denetimi |

Bu tabloyu aklınızda tutun. Aşağıdaki her bölüm bu satırlardan biriyle eşleşir.

## Aracı Dağıtım Kalıpları

Sıklıkla birlikte kullanacağınız üç kalıp vardır.

Bir üretim çalışma zamanı seçmeden önce [Ders 02'de Microsoft aracı türlerine genel bakış](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) bölümünü karşılaştırın. Model, talimatlar ve araçlar yeterliyse Foundry prompt agent'ı; kendi çerçevenize, durumunuza, ara katman yazılımınıza veya çoklu aracı düzenlemesine ihtiyacınız varsa barındırılan bir aracı seçin. Microsoft Copilot harness (önizleme) kullanan bir prompt agent, yönetilen çok adımlı dosya, araç ve beceri işlemleri ekler; ancak Microsoft bu önizlemeyi üretim iş yükleri için önermez. Harness, prompt agent için bir çalışma zamanı tercihidir; ayrı bir aracı türü değildir.

### 1. İstemcide Barındırılan Aracılar

Aracı nesnesi *sizin* uygulama sürecinizde bulunur. Kodunuz doğrudan model sağlayıcısını çağırır; akıl yürütme döngüsü hizmetinizde çalışır. Önceki derslerin tamamında yaptığımız budur.

- **Şu durumlarda kullanın:** Döngü üzerinde tam denetime, özel ara katman yazılımına ihtiyacınız varsa veya aracıyı mevcut bir arka uca yerleştiriyorsanız.
- **Ödünleşim**: Ölçeklendirme, durum ve dayanıklılığın sorumluluğu size aittir.

### 2. Barındırılan Aracılar (Foundry Agent Service)

Kendi aracı kodunuzu ve çerçevenizi bir kapsayıcıya paketleyin. Akıl yürütme döngüsünün ve düzenlemenin sahibi kodunuzdur; Foundry kapsayıcıyı çalıştırır ve uç nokta, kimlik, ölçeklendirme ve gözlemlenebilirlik sağlar. Bu, düzenlemeyi Foundry'nin de üstlendiği bir prompt agent'tan farklıdır.

- **Şu durumlarda kullanın:** Foundry tarafından yönetilen barındırma ile kendi çerçevenize, durumunuza, ara katman yazılımınıza veya çoklu aracı düzenlemesine ihtiyacınız varsa.
- **Ödünleşim**: Barındırmayı Foundry yönetse de aracı mantığınızı ve bağımlılıklarınızı yine siz sürdürürsünüz.

### 3. Aracı İş Akışları

Birden çok aracı (ve araç), açık bir kontrol akışıyla bir grafikte birleştirilir — sıralı adımlar, dallanma, insan onayı düğümleri ve duraklatılıp sürdürülebilen kalıcı denetim noktaları. Bu, Microsoft Agent Framework **Workflows** özelliğinin dağıtım ölçeğinde uygulanmasıdır.

- **Şu durumlarda kullanın:** Tek bir görev birkaç uzmanlaşmış aracı kapsıyorsa veya ortada bir onay adımı gerektiriyorsa.
- **Ödünleşim**: Daha fazla hareketli parça vardır; düzenleme düzeyinde gözlemlenebilirlik gerekir.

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

Bir aracıyı dağıtmak tek seferlik bir `push` değildir. Bu bir döngüdür ve yazılım sürüm döngüsüne çok benzer; çünkü tam olarak öyledir.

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

[Ders 10](../10-ai-agents-production/README.md) konusundan aktarılan temel fikir şudur: **çevrimdışı değerlendirme sonradan akla gelen bir şey değil, bir geçittir.** Yeni bir aracı sürümü, değerlendirme eşiklerinizi aşmadığı sürece yayımlanmaz. Çevrimiçi gözlemlenebilirlik de gerçek dünyadaki hataları çevrimdışı test kümenize geri taşır. Döngünün tamamı budur.

## Ölçeklendirme Stratejileri

Bir aracıyı ölçeklendirmek, durum bilgisi tutmayan bir web API'sini ölçeklendirmekten farklıdır; çünkü her istek birden çok maliyetli model ve araç çağrısını tetikleyebilir. Yükün büyük bölümünü dört teknik karşılar.

**Durum bilgisi tutmayan istek işleme.** Süreç belleğinizde kullanıcı başına durum tutmayın. Konuşma iş parçacıklarını Foundry iş parçacığı deposunda veya bir bellek hizmetinde kalıcı hâle getirin; böylece her örnek her isteği işleyebilir. Yatay ölçeklendirmeyi sağlayan şey budur — örnek ekleyin, yapışkan oturumlara gerek kalmasın.

**Model yönlendirme.** Her istek en yetenekli (ve en pahalı) modelinizi gerektirmez. Basit istekleri — amaç sınıflandırması, kısa ve olgusal yanıtlar — küçük ve hızlı bir modele yönlendirin; büyük modeli gerçek akıl yürütme gerektiren durumlar için ayırın. Foundry'nin **Model Router** özelliği bunu sizin için yapabilir veya kendiniz hafif bir sınıflandırıcı uygulayabilirsiniz. Laboratuvarda kendin yap sürümünü oluşturacaksınız.

**Yanıtları önbelleğe alma.** Birçok destek sorgusu birbirine çok benzer ("parolamı nasıl sıfırlarım?"). Sık sorulan soruların yanıtlarını önbelleğe alın ve modele hiç gitmeden sunun. Mütevazı bir önbellek isabet oranı bile maliyeti ve gecikmeyi anlamlı ölçüde azaltır.

**Eşzamanlılık ve geri basınç.** Model sağlayıcılarının hız sınırları vardır. Eşzamanlılığınızı sınırlayın, üstel geri çekilmeyle yeniden denemeler kullanın ve hataları zarifçe yönetin (sıraya alınmış bir "üzerinde çalışıyoruz" yanıtı, 500 hatasından iyidir).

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

Göremediğiniz bir şeyi işletemezsiniz. Ders 10'da ele alındığı gibi Microsoft Agent Framework, **OpenTelemetry** izlerini yerel olarak oluşturur — her model çağrısı, araç çağrısı ve düzenleme adımı bir span hâline gelir. Üretimde bu span'leri Microsoft Foundry'ye (veya OTel uyumlu başka bir arka uca) aktarırsınız; böylece şunları yapabilirsiniz:

- Tek bir müşteri şikâyetini tüm model ve araç çağrıları boyunca baştan sona izlemek.
- p50/p95 gecikmesini ve istek başına maliyeti zaman içinde izlemek.
- Kullanıcılarınız (veya finans ekibiniz) fark etmeden önce hata oranındaki ani artışlar ve anormal maliyetler için uyarı oluşturmak.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

`customer.tier` ve `routed.model` gibi öznitelikler, izlerle dolu bir yığını yanıtlanabilir sorulara ("kurumsal müşteriler küçük modele çok sık mı yönlendiriliyor?") dönüştüren şeydir.

## Maliyet Optimizasyonu

Üretim aracıları için maliyeti belirleyen başlıca unsur belirteçlerdir. Etki sırasına göre üç kaldıraç:

1. **Modeli doğru boyutlandırın.** Değerlendirme kapınızı geçen küçük bir model, neredeyse her zaman kapıyı geçen büyük bir modelden daha ucuzdur. Tedbiren en büyük modeli varsayılan olarak kullanmak yerine, küçük modelin yeterince iyi olduğunu *kanıtlamak* için değerlendirmeyi kullanın.
2. **Karmaşıklığa göre yönlendirin.** Yukarıda belirtildiği gibi — büyük modelin akıl yürütmesini gerektiren isteklerde yalnızca büyük model fiyatını ödeyin.
3. **Yoğun biçimde önbelleğe alın.** En ucuz model çağrısı, hiç yapmadığınız çağrıdır.

Değerlendirme kapıları ve maliyet denetimi, aynı disiplini iki farklı açıdan ele alır: değerlendirme size *kalite tabanını* söyler; yönlendirme ve önbelleğe alma ise bu tabanın *maliyetine* olabildiğince yaklaşmanızı sağlar.

## Kurumsal Dağıtım Konuları

**Yönetişim.** Barındırılan Aracılar Foundry'nin RBAC, içerik güvenliği ve denetim günlüğü özelliklerini devralır. Her aracıya yalnızca ihtiyaç duyduğu en düşük ayrıcalığa sahip bir yönetilen kimlik verin — bilgi tabanına salt okunur erişim, bilet API'sine kapsamı belirlenmiş erişim, fazlası değil.

**İnsan denetimi.** Bazı eylemler doğrudan otomatikleştirilemeyecek kadar ciddi sonuçlar doğurur — para iadesi yapmak, hesabı silmek, hukuk ekibine iletmek. Microsoft Agent Framework, **onay gerektiren** araçları destekler: aracı eylemi önerir, yürütme duraklatılır, bir insan onaylar veya reddeder ve iş akışı sürdürülür. Bu temel bileşeni [Ders 6](../06-building-trustworthy-agents/README.md) içinde gördünüz; burada onu dağıtacaksınız.

**Üretimde MCP.** [MCP](../11-agentic-protocols/README.md), aracınızın standart bir arayüz üzerinden harici araçları kullanmasına olanak tanır. Üretimde her MCP sunucusunu güvenilmeyen bir sınır olarak ele alın: sunucu sürümünü sabitleyin, kapsamı belirlenmiş bir kimlikle çalıştırın, çıktılarını doğrulayın ve ona asla sırlarınızı açmayın. MCP sunucusu bir bağımlılıktır; bağımlılıklara yama uygulanır, bağımlılıklar denetlenir ve hız sınırları belirlenir.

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

Bu üç diyagram — geliştirme, dağıtım, çalışma zamanı — bir aracının yaşamının üç aşamasındaki aynı aracıyı gösterir. Sonraki laboratuvar, onu oluşturma sürecinde size yol gösterecek.

## Uygulamalı Laboratuvar: Üretime Hazır Bir Müşteri Destek Aracısı

[`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) dosyasını açın ve baştan sona uygulayın. Üretimle ilgili tüm konuların devreye alındığı bir **Contoso müşteri destek aracısı** oluşturacaksınız:

1. **Araç çağırma** — sipariş durumunu sorgulama ve destek bileti açma.
2. **RAG** — bir bilgi tabanındaki ilkelerle ilgili soruları yanıtlama (Azure AI Search; not defterinin Search kaynağı olmadan da çalışabilmesi için bellek içi yedek seçenek).
3. **Bellek** — konuşma turları boyunca müşteriyi hatırlama.
4. **Model yönlendirme** — bir karmaşıklık sınıflandırıcısı her isteği küçük veya büyük bir modele yönlendirir.
5. **Yanıtları önbelleğe alma** — yinelenen sorular önbellekten yanıtlanır.
6. **İnsan onayı** — eşiğin üzerindeki para iadeleri, insan onayı için duraklatılır.
7. **Değerlendirme hattı** — küçük bir çevrimdışı test kümesi aracıyı puanlar ve sürüm kapısı görevi görür.
8. **Gözlemlenebilirlik** — her isteğin çevresinde OpenTelemetry izleme.

### Uygulama Adımları

Not defteri, üretimle ilgili her konunun kendi başına çalışan bir bölüm olacağı şekilde düzenlenmiştir. İşin merkezinde yönlendirme ve önbelleğe alma kullanan istek işleyicisi bulunur:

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

Sürümü koruyan değerlendirme kapısı şu şekilde görünür:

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

Her satırı okuyun — not defterindeki temel bileşenler kasıtlı olarak küçük tutulmuştur; böylece hiçbir şey bir çerçeve çağrısının ardına gizlenmez.

## Dağıtılmış Bir Aracıyı Duman Testleriyle Doğrulama

Yukarıdaki değerlendirme kapısı, aracı nesnenize karşı *çevrimdışı* çalışır. Aracı bir Hosted Agent olarak dağıtıldığında, bir kontrol daha gerekir; bu kontrol daha da ucuzdur: **dağıtılmış uç nokta gerçekten yanıt veriyor mu?**

“Başarıyla” dağıtım yapmak, yalnızca kontrol düzleminin tanımı kabul ettiğini kanıtlar; aracının yanıt verdiğini kanıtlamaz. Eksik bir bağımlılık, hatalı bir model yönlendirmesi veya süresi dolmuş bir bağlantı, yeşil görünen ama hiçbir şey döndürmeyen bir dağıtımla sonuçlanabilir. Her dağıtımda, tam bir değerlendirmenin maliyetine katlanmadan bunu saniyeler içinde yakalayan bir **duman testi** bu sorunu yakalar.

Bu depoda, şu temele dayanan, kullanıma hazır bir duman testi işlem hattı bulunur: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) Contoso destek aracısı için istemleri ve doğrulamaları içerir (politika yanıtlarının kaynaklara dayanması, sipariş sorgulama, konudan sapmama ve çok turlu konuşma sürekliliği). Diğer derslerdeki araçlar için kataloglar da yanında bulunur; bkz. [`tests/README.md`](../tests/README.md).
- **İş akışı** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) Azure OIDC ile oturum açar ve her istemi aracının Responses uç noktasına POST eder; herhangi bir doğrulama başarısız olursa işi başarısız sayar.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Aracınızı dağıttıktan sonra bunu **Actions** sekmesinden çalıştırın; Foundry proje uç noktanızı ve aracının adını girin. Birleşik kimlik, aracıyı değiştirmeden uç noktayı çağırır: aracıya **Foundry Agent Consumer** rolünü verin ya da birden fazla aracı test etmek için bu rolü projeye verin. Katmanları bir piramit gibi düşünün: duman testleri (erişilebilir ve yanıt veriyor mu?) her dağıtımda çalışır; çevrimdışı değerlendirme (yayına almaya yetecek kadar iyi mi?) yükseltmeden önce çalışır; çevrimiçi değerlendirme ise (gerçek kullanımda nasıl performans gösteriyor?) sürekli çalışır.

## Bilgi Kontrolü

Ödeve geçmeden önce anladıklarınızı sınayın.

**1. Üretim ortamındaki bir aracının yaklaşık ne kadarı “model”dir, geri kalanı nedir?**

<details>
<summary>Yanıt</summary>

Model, sistemin küçük bir bölümünü oluşturur; genellikle yaklaşık %20 olduğu belirtilir. Geri kalanı operasyonel iskelettir: barındırma ve sürüm oluşturma, kimlik ve RBAC, harici duruma aktarma, hata yönetimi, maliyet takibi, değerlendirme ve insan denetimli kontroller. Üretime geçmek, çoğunlukla akıl yürütme döngüsünün *çevresinde* geri kalan her şeyi oluşturmaktır.
</details>

**2. İstemci tarafından barındırılan bir aracı yerine hangi durumlarda Hosted Agent tercih edersiniz?**

<details>
<summary>Yanıt</summary>

Kendi çerçevenizi ve akıl yürütme döngünüzü korurken kapsayıcı barındırma, uç nokta, ölçeklendirme, kimlik ve gözlemlenebilirliği Foundry'nin yönetmesini istiyorsanız Hosted Agent'ı tercih edin. Kodunuzun ve bağımlılıklarınızın bakımını yine siz yaparsınız. Kodun kendi uygulama sürecinizde kalması gerekiyorsa istemci tarafından barındırılanı; orkestrasyonu da Foundry'nin üstlenmesini istiyorsanız istem aracısını tercih edin.
</details>

**3. Ölçeklenebilir bir aracının kendi süreç belleğinde durumsuz olması neden gerekir?**

<details>
<summary>Yanıt</summary>

Böylece her örnek her isteği işleyebilir ve yapışkan oturumlara ihtiyaç duymadan yatay ölçeklendirme yapılabilir. Kullanıcı başına konuşma durumu, bir iş parçacığı deposuna veya bellek hizmetine harici olarak aktarılır. Durum süreç belleğinde olsaydı, yeniden başlatmada kaybolur ve yükü serbestçe dağıtamazdınız.
</details>

**4. Model yönlendirme hangi sorunu çözer ve değerlendirmeyle nasıl ilişkilidir?**

<details>
<summary>Yanıt</summary>

Yönlendirme, basit istekleri küçük, ucuz ve hızlı bir modele gönderirken büyük modeli gerçek akıl yürütme gerektiren durumlara ayırarak hem gecikmeyi hem maliyeti kontrol eder. Değerlendirmeyle bağlantılıdır; çünkü küçük modelin bir istek sınıfı için yeterince iyi olduğunu *kanıtlayan* şey değerlendirmedir; değerlendirme olmadan yönlendirme yapmak tahminde bulunmaktır.
</details>

**5. “Değerlendirme kapısı” nedir ve yaşam döngüsünün neresinde yer alır?**

<details>
<summary>Yanıt</summary>

Değerlendirme kapısı, yeni bir aracı sürümüne karşı çevrimdışı bir test kümesi çalıştırır ve geçme oranı belirlenen eşiği aşmadıkça dağıtımı engeller. Yaşam döngüsünde “sürüm” ile “dağıtım” arasında yer alır; böylece kalite, dağıtımdan sonra kontrol edilecek bir şey değil, sürümün yayımlanması için ön koşul olur.
</details>

**6. Bir MCP sunucusu üretimde neden güvenilmeyen bir sınır olarak ele alınmalıdır?**

<details>
<summary>Yanıt</summary>

Çünkü aracınızın çağırdığı harici bir bağımlılıktır. Sürümünü sabitlemeli, kapsamı sınırlandırılmış bir kimlikle çalıştırmalı, çıktılarının doğruluğunu denetlemeli, hızını sınırlamalı ve ona asla gizli bilgileri açmamalısınız; üçüncü taraf herhangi bir bağımlılığa uyguladığınız disiplinin aynısı. Çıktıları aracınızın akıl yürütme sürecine dahil olduğundan, doğrulamadan güvenmek bir güvenlik riskidir.
</details>

**7. Üretimde aracının maliyetini genellikle en çok etkileyen tek değişiklik nedir ve neden?**

<details>
<summary>Yanıt</summary>

Model boyutunu doğru seçmek; yani değerlendirme kapınızı hâlâ geçebilen en küçük modeli kullanmak. Maliyeti belirleyen esas unsur belirteçlerdir ve kalite eşiğini karşılayan küçük bir model, neredeyse her zaman büyük bir modelden daha ucuzdur. Önbelleğe alma ve yönlendirme maliyeti daha da düşürür; ancak en büyük ilk etkiyi doğru temel modeli seçmek yaratır.
</details>

**8. Gözlemlenebilirlikte aşağıdakiler gibi aralık öznitelikleri ne işe yarar: `customer.tier` ve `routed.model` ??**

<details>
<summary>Yanıt</summary>

Ham izleri, yanıtlanabilir iş sorularına dönüştürürler. Öznitelikler olmadan elinizde yalnızca bir yığın aralık olur; onlarla “Kurumsal müşteriler çok sık küçük modele mi yönlendiriliyor?” veya “En yavaş isteklerimizi hangi model işliyor?” diye sorabilirsiniz. Öznitelikler, telemetriyi operasyonunuz için önemli boyutlara göre ayırmanızı sağlar.
</details>

## Ödev

Laboratuvardaki müşteri destek aracısını alın ve belirli bir senaryo için sağlamlaştırın: **bir SaaS şirketinin abonelik faturalandırma destek aracısı.**

Gönderiniz şunları içermelidir:

1. **Araçları** faturalandırmayla ilgili araçlarla değiştirin: `get_subscription_status`, `get_invoice`, ve `issue_credit` (üzerindeki krediler $50 insan onayı gerektirsin).
2. **Üç RAG belgesi ekleyin** şirketin iade politikasını, faturalandırma dönemini ve iptal politikasını kapsayan.
3. **Değerlendirme kümesini** en az sekiz örneğe çıkarın; bunlardan en az ikisi *tetiklemesi* gereken insan onayı akışını içersin ve değerlendirme kapınızın doğru biçimde geçme ya da kalma kararı verdiğini doğrulayın.
4. **Bir maliyet raporu ekleyin**: aracı üzerinden karma on sorgu çalıştırdıktan sonra küçük modele giden, büyük modele giden ve önbellekten karşılanan sorgu sayılarını yazdırın.

Kısa bir paragraf yazın (bir Markdown hücresinde) seçtiğiniz model yönlendirme kuralını ve bunu gerçek trafikle nasıl doğrulayacağınızı açıklayan. Tek bir doğru yanıt yoktur; üretimle ilgili unsurların tutarlı biçimde bir araya getirilip getirilmediğine göre değerlendirileceksiniz.

## Özet

Bu derste, Microsoft Foundry'yi kullanarak bir aracıyı prototipten üretime taşıdınız:

- Üretime geçiş, çoğunlukla modelin çevresindeki **operasyonel iskeleyi** — barındırma, kimlik, durum, hata yönetimi, maliyet, kalite ve güven — kurmakla ilgilidir.
- Üç **dağıtım modelini** — istemci tarafından barındırılan, Hosted Agents ve Agent Workflows — ve her birinin ne zaman uygun olduğunu öğrendiniz.
- Aracı **yaşam döngüsünü**, incelediniz; çevrimdışı **değerlendirmenin bir sürüm yayımlama kapısı işlevi gördüğü** ve çevrimiçi gözlemlenebilirliğin hataları test kümesine geri beslediği bu süreci ele aldınız.
- Şunları uyguladınız: **ölçeklendirme stratejilerini** — durumsuz tasarım, model yönlendirme, önbelleğe alma ve sınırlı eşzamanlılık — ve bunları **maliyet optimizasyonuyla**.
- ilişkilendirdiniz. Ayrıca şu kontrolleri **devreye aldınız:**: RBAC, insan denetimli onay ve üretim için güvenli MCP tümleştirmesi.
- Şunları oluşturdunuz: **üretime hazır bir müşteri destek aracısı** ve tüm bu unsurları çalıştırılabilir kodda bir araya getirdiniz.

Sonraki derste bunun tam tersi yönde ilerleyeceksiniz: aracıları buluta ölçeklendirmek yerine onları *indirip* tek bir geliştirici makinesine taşıyacak ve tamamen yerel olarak çalıştıracaksınız.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry belgeleri</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'e genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry'de Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Önceki Ders

[Bilgisayar Kullanım Aracıları Oluşturma (CUA)](../15-browser-use/README.md)

## Sonraki Ders

[Yerel Yapay Zekâ Aracıları Oluşturma](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->