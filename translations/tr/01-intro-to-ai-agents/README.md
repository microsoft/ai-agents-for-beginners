[![Yapay Zeka Ajanlarına Giriş](../../../translated_images/tr/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Yapay Zeka Ajanlarına ve Kullanım Alanlarına Giriş

... kursuna hoş geldiniz: **Yeni Başlayanlar İçin Yapay Zeka Ajanları** kursu! Bu kurs, Yapay Zeka Ajanlarını sıfırdan oluşturmaya başlamanız için gereken temel bilgileri ve çalışan gerçek kodları sunar.

Şuraya uğrayın: <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Topluluğu</a> — soruları yanıtlamaktan mutluluk duyan öğrenciler ve yapay zeka geliştiricileriyle dolu.

Uygulamaları oluşturmaya geçmeden önce, bir Yapay Zeka Ajanının ne *olduğunu* ve ne zaman kullanmanın mantıklı olduğunu gerçekten anladığımızdan emin olalım.

---

## Giriş

Bu derste ele alınacaklar:

- Yapay Zeka Ajanlarının ne olduğu ve hangi türlerinin bulunduğu
- Yapay Zeka Ajanlarının en uygun olduğu görev türleri
- Ajan tabanlı bir çözüm tasarlarken kullanacağınız temel yapı taşları

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabiliyor olmalısınız:

- Bir Yapay Zeka Ajanının ne olduğunu ve sıradan bir yapay zeka çözümünden nasıl farklılaştığını açıklamak
- Yapay Zeka Ajanını ne zaman kullanacağınızı bilmek (ve ne zaman kullanmayacağınızı)
- Gerçek dünyadaki bir sorun için temel bir ajan tabanlı çözüm taslağı hazırlamak

---

## Yapay Zeka Ajanlarını ve Türlerini Tanımlama

### Yapay Zeka Ajanları Nedir?

Bunu basitçe şöyle düşünebilirsiniz:

> **Yapay Zeka Ajanları, Büyük Dil Modellerinin (BDM'lerin) gerçekten *iş yapmasını* sağlayan sistemlerdir — onlara yalnızca istemlere yanıt vermek yerine dünyada eyleme geçmeleri için araçlar ve bilgi sunarlar.**

Bunu biraz açalım:

- **Sistem** — Yapay Zeka Ajanı tek bir şeyden ibaret değildir. Birlikte çalışan parçalardan oluşur. Her ajanın temelinde üç bileşen bulunur:
  - **Ortam** — Ajanın çalıştığı alan. Bir seyahat rezervasyonu ajanı için bu, rezervasyon platformunun kendisidir.
  - **Sensörler** — Ajanın ortamının mevcut durumunu nasıl okuduğu. Seyahat ajanımız otel müsaitliğini veya uçak bileti fiyatlarını kontrol edebilir.
  - **Eyleyiciler** — Ajanın nasıl eyleme geçtiği. Seyahat ajanı oda rezervasyonu yapabilir, onay gönderebilir veya rezervasyonu iptal edebilir.

![Yapay Zeka Ajanları Nedir?](../../../translated_images/tr/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Büyük Dil Modelleri** — Ajanlar BDM'lerden önce de vardı, ancak modern ajanları bu kadar güçlü kılan BDM'lerdir. Doğal dili anlayabilir, bağlam üzerinde akıl yürütebilir ve belirsiz bir kullanıcı isteğini somut bir eylem planına dönüştürebilirler.

- **Eylemleri Gerçekleştirme** — Bir ajan sistemi olmadan BDM yalnızca metin üretir. Bir ajan sisteminin içindeyse BDM gerçekten *uygulayabilir* adımları — veritabanında arama yapmak, API çağırmak veya ileti göndermek gibi.

- **Araçlara Erişim** — Ajanın kullanabileceği araçlar, (1) çalıştığı ortama ve (2) geliştiricinin ona vermeyi seçtiği araçlara bağlıdır. Bir seyahat ajanı uçuş arayabilir ancak müşteri kayıtlarını düzenleyemeyebilir — her şey sizin sisteme neleri bağladığınıza bağlıdır.

- **Bellek + Bilgi** — Ajanlar kısa süreli belleğe (mevcut konuşma) ve uzun süreli belleğe (bir müşteri veritabanı, geçmiş etkileşimler)sahip olabilir. Seyahat ajanı, pencere kenarı koltuklarını tercih ettiğinizi “hatırlayabilir”.

---

### Yapay Zeka Ajanlarının Farklı Türleri

Tüm ajanlar aynı şekilde oluşturulmaz. Örnek olarak bir seyahat rezervasyonu ajanını kullanarak başlıca türleri inceleyelim:

| **Ajan Türü** | **Ne Yapar** | **Seyahat Ajanı Örneği** |
|---|---|---|
| **Basit Refleks Ajanları** | Sabit kodlanmış kuralları izler — belleği ve planlaması yoktur. | Bir şikâyet e-postası görür → müşteri hizmetlerine iletir. Hepsi bu. |
| **Model Tabanlı Refleks Ajanları** | Dünyanın dahili bir modelini tutar ve koşullar değiştikçe bunu günceller. | Geçmiş uçuş fiyatlarını izler ve aniden pahalılaşan rotaları işaretler. |
| **Hedef Tabanlı Ajanlar** | Bir hedef belirler ve ona adım adım nasıl ulaşacağını bulur. | Bulunduğunuz yerden hedefinize ulaşmanız için (uçuş, araç, otel içeren) tam bir seyahat planı oluşturur. |
| **Fayda Tabanlı Ajanlar** | Yalnızca *bir* çözüm bulmakla kalmaz — ödünleşimleri değerlendirerek *en iyi* çözümü bulur. | Tercihlerinize göre en yüksek puanı alan seyahati bulmak için maliyet ile kolaylık arasında denge kurar. |
| **Öğrenen Ajanlar** | Geri bildirimlerden öğrenerek zamanla daha iyi hâle gelir. | Seyahat sonrası anket sonuçlarına göre gelecekteki rezervasyon önerilerini ayarlar. |
| **Hiyerarşik Ajanlar** | Üst düzey bir ajan işi alt görevlere böler ve bunları daha alt düzeydeki ajanlara devreder. | “Seyahati iptal et” isteği; uçuşu, oteli ve araç kiralamayı iptal etme görevlerine bölünür ve her biri bir alt ajan tarafından ele alınır. |
| **Çoklu Ajan Sistemleri (MAS)** | Birlikte çalışan birden fazla bağımsız ajan (ya da rekabet eden). | İş birliğine dayalı: Ayrı ajanlar otelleri, uçuşları ve eğlence seçeneklerini ele alır. Rekabete dayalı: Birden fazla ajan, otel odalarını en iyi fiyata ayarlamak için yarışır. |

Microsoft platformları, ajanları orkestre eden sistemi — bir sonraki adımın hangisi olacağına karar veren mantığı — kimin çalıştırdığına göre de sınıflandırır. Bu platform seçenekleri, yukarıdaki davranış temelli türlerden ayrıdır: Seyahat asistanınız Microsoft'un orkestrasyonunu ya da kendi kodunuzu kullanabilir. Seçenekleri [02. Derste Microsoft ajan türlerine genel bakış](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Yapay Zeka Ajanları Ne Zaman Kullanılmalı?

Bir Yapay Zeka Ajanı *kullanabiliyor* olmanız, onu her zaman *kullanmanız*. gerektiği anlamına gelmez. Ajanların gerçekten öne çıktığı durumlar şunlardır:

![Yapay Zeka Ajanları ne zaman kullanılmalı?](../../../translated_images/tr/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Ucu Açık Sorunlar** — Bir sorunu çözme adımları önceden programlanamıyorsa. İzlenecek yolu dinamik olarak belirlemesi için BDM'ye ihtiyaç duyarsınız.
- **Çok Adımlı Süreçler** — Tek bir sorgulama veya içerik üretiminin ötesinde, birkaç tur boyunca araçların kullanılmasını gerektiren görevler.
- **Zaman İçinde İyileşme** — Sistemin kullanıcı geri bildirimlerine veya çevresel sinyallere göre daha akıllı hâle gelmesini istediğinizde.

Yapay Zeka Ajanlarının ne zaman kullanılacağını (ve ne zaman *kullanılmayacağını*) daha ayrıntılı olarak kursun ilerleyen bölümlerindeki **Güvenilir Yapay Zeka Ajanları Oluşturma** dersinde ele alacağız.

---

## Ajan Tabanlı Çözümlerin Temelleri

### Ajan Geliştirme

Bir ajan oluştururken yapacağınız ilk şey, onun *neler yapabileceğini* — araçlarını, eylemlerini ve davranışlarını — tanımlamaktır.

Bu kursta ana platformumuz olarak **Microsoft Foundry Agent Service'i** kullanıyoruz. Bu platform şunları destekler:

- OpenAI, Mistral ve Meta gibi sağlayıcıların modelleri (Llama)
- Tripadvisor gibi sağlayıcıların lisanslı verileri
- Standartlaştırılmış OpenAPI 3.0 araç tanımları

### Ajan Tabanlı Örüntüler

BDM'lerle istemler aracılığıyla iletişim kurarsınız. Ajanlarda her istemi elle hazırlamanız her zaman mümkün değildir — ajanın birçok adım boyunca eyleme geçmesi gerekir. İşte bu noktada **Ajan Tabanlı Örüntüler** devreye girer. Bunlar, BDM'leri daha ölçeklenebilir ve güvenilir bir şekilde istemek ve orkestre etmek için kullanılabilecek, yeniden kullanılabilir stratejilerdir.

Bu kurs, en yaygın ve yararlı ajan tabanlı örüntüler etrafında yapılandırılmıştır.

### Ajan Tabanlı Çerçeveler

Ajan tabanlı çerçeveler, geliştiricilere ajan oluşturmak için kullanıma hazır şablonlar, araçlar ve altyapı sunar. Şunları kolaylaştırırlar:

- Araçları ve yetenekleri bağlamayı
- Ajanın ne yaptığını gözlemlemeyi (ve işler ters gittiğinde hata ayıklamayı)
- Birden fazla ajan arasında iş birliği kurmayı

Bu kursta, üretime hazır ajanlar oluşturmak için **Microsoft Agent Framework ((MAF))** üzerinde duruyoruz.

---

## Kod Örnekleri

Python not defterini çalıştırmadan önce [kurs kurulumunu tamamlayın ve oturum açma kontrollerini yapın](../00-course-setup/README.md#verify-your-setup). Foundry projesine erişimi olan kişisel bir Microsoft hesabı yeterlidir.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Sorularınız mı var?

Diğer öğrencilerle bağlantı kurmak, çalışma saatlerine katılmak ve Yapay Zeka Ajanlarıyla ilgili sorularınıza topluluktan yanıt almak için [Microsoft Foundry Discord'a](https://discord.com/invite/ATgtXmAS5D) katılın.


---

## Bu Ajanı Hızlıca Test Etme (İsteğe bağlı)

Ajanları dağıtmayı öğrendikten sonra [16. Derste](../16-deploying-scalable-agents/README.md), bu derse ait `TravelAgent` hazır kataloğu kullanarak dağıtım sonrası hızlı bir sağlık kontrolü ekleyebilirsiniz [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)Nasıl yapılacağını öğrenmek için şu kaynağa bakın: [`tests/README.md`](../tests/README.md) çalıştırma yönergeleri.

---

## Önceki Ders

[Kurs Kurulumu](../00-course-setup/README.md)

## Sonraki Ders

[Ajan Tabanlı Çerçeveleri Keşfetme](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->