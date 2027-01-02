[![Yapay Zekâ Ajanlarına Giriş](../../../translated_images/tr/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Yapay Zekâ Ajanlarına ve Kullanım Alanlarına Giriş

Hoş geldiniz **Yeni Başlayanlar İçin Yapay Zekâ Ajanları** kursuna! Bu kurs, Yapay Zekâ Ajanlarını sıfırdan oluşturmaya başlamanız için gereken temel bilgileri ve çalışan gerçek kodları sunar.

Merhaba demek için <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Topluluğu</a> — soruları yanıtlamaktan mutluluk duyan öğrenenlerle ve yapay zekâ geliştiricileriyle dolu.

Geliştirmeye geçmeden önce, Yapay Zekâ Ajanının ne olduğunu ve *ne zaman* kullanmanın anlamlı olduğunu gerçekten anladığımızdan emin olalım.

---

## Giriş

Bu derste şunları ele alacağız:

- Yapay Zekâ Ajanlarının ne olduğunu ve hangi türlerinin bulunduğunu
- Yapay Zekâ Ajanlarının en uygun olduğu görev türlerini
- Ajan tabanlı bir çözüm tasarlarken kullanacağınız temel yapı taşlarını

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabiliyor olmalısınız:

- Yapay Zekâ Ajanının ne olduğunu ve sıradan bir yapay zekâ çözümünden farkını açıklamak
- Yapay Zekâ Ajanına ne zaman başvurmanız gerektiğini (ve ne zaman başvurmamanız gerektiğini bilmek)
- Gerçek dünyadaki bir sorun için temel bir ajan tabanlı çözüm taslağı hazırlamak

---

## Yapay Zekâ Ajanlarını ve Türlerini Tanımlama

### Yapay Zekâ Ajanları nedir?

Şöyle basitçe düşünebilirsiniz:

> **Yapay Zekâ Ajanları, Büyük Dil Modellerinin (BDM'lerin) gerçekten *bir şeyler yapmasını* sağlayan sistemlerdir; onlara yalnızca istemlere yanıt vermek yerine dünyada eyleme geçmeleri için araçlar ve bilgi sunarlar.**

Biraz açalım:

- **Sistem** — Yapay Zekâ Ajanı tek bir şeyden ibaret değildir. Birlikte çalışan parçalardan oluşur. Her ajanın temelinde üç bileşen bulunur:
  - **Ortam** — Ajanın çalıştığı alan. Seyahat rezervasyonu ajanı için bu, rezervasyon platformunun kendisidir.
  - **Algılayıcılar** — Ajanın ortamının mevcut durumunu nasıl okuduğu. Seyahat ajanımız otel müsaitliğini veya uçak fiyatlarını kontrol edebilir.
  - **Eyleyiciler** — Ajanın nasıl eyleme geçtiği. Seyahat ajanı oda rezervasyonu yapabilir, onay gönderebilir veya rezervasyonu iptal edebilir.

![Yapay Zekâ Ajanları Nedir?](../../../translated_images/tr/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Büyük Dil Modelleri** — Ajanlar BDM'lerden önce de vardı, ancak modern ajanları bu kadar güçlü kılan BDM'lerdir. Doğal dili anlayabilir, bağlam üzerine akıl yürütebilir ve belirsiz bir kullanıcı isteğini somut bir eylem planına dönüştürebilirler.

- **Eylemleri Gerçekleştirme** — Bir ajan sistemi olmadan BDM yalnızca metin üretir. Bir ajan sisteminin içinde BDM gerçekten *yürütebilir* adımları: bir veritabanında arama yapabilir, API çağırabilir, mesaj gönderebilir.

- **Araçlara Erişim** — Ajanın kullanabileceği araçlar, (1) çalıştığı ortama ve (2) geliştiricinin ona neler vermeyi seçtiğine bağlıdır. Bir seyahat ajanı uçuş arayabilir ancak müşteri kayıtlarını düzenleyemeyebilir; her şey sizin sisteme neler bağladığınıza bağlıdır.

- **Bellek + Bilgi** — Ajanların kısa süreli belleği (mevcut konuşma) ve uzun süreli belleği (müşteri veritabanı, geçmiş etkileşimler)olabilir. Seyahat ajanı, pencere kenarı koltukları tercih ettiğinizi “hatırlayabilir”.

---

### Farklı Yapay Zekâ Ajanı Türleri

Tüm ajanlar aynı şekilde oluşturulmaz. Sürekli örnek olarak bir seyahat rezervasyonu ajanını kullanarak başlıca türleri inceleyelim:

| **Ajan Türü** | **Ne Yapar?** | **Seyahat Ajanı Örneği** |
|---|---|---|
| **Basit Refleks Ajanları** | Sabit kodlanmış kuralları izler; belleği veya planlaması yoktur. | Bir şikâyet e-postası görür → müşteri hizmetlerine iletir. Hepsi bu. |
| **Model Tabanlı Refleks Ajanları** | Dünyanın dahili bir modelini tutar ve değişiklikler oldukça günceller. | Geçmiş uçuş fiyatlarını izler ve aniden pahalılaşan rotaları işaretler. |
| **Hedef Tabanlı Ajanlar** | Aklında bir hedef vardır ve ona adım adım nasıl ulaşacağını belirler. | Bulunduğunuz konumdan başlayarak sizi varış noktanıza ulaştıracak tam bir seyahat (uçuş, araç, otel) rezervasyonu yapar. |
| **Fayda Tabanlı Ajanlar** | Yalnızca *bir* çözüm bulmaz; ödünleşimleri değerlendirerek *en iyi* çözümü bulur. | Tercihlerinize göre en yüksek puanı alan seyahati bulmak için maliyet ve kolaylık arasında denge kurar. |
| **Öğrenen Ajanlar** | Geri bildirimlerden öğrenerek zamanla daha iyi hâle gelir. | Seyahat sonrası anket sonuçlarına göre gelecekteki rezervasyon önerilerini düzenler. |
| **Hiyerarşik Ajanlar** | Üst düzey bir ajan işi alt görevlere böler ve alt düzey ajanlara devreder. | “Seyahati iptal et” isteği; uçuşu, oteli ve araç kiralamayı iptal etme şeklinde alt görevlere ayrılır ve her biri bir alt ajan tarafından ele alınır. |
| **Çoklu Ajan Sistemleri (ÇAS)** | Birlikte çalışan (veya rekabet eden). | birden çok bağımsız ajan. İş birliğine dayalı yaklaşımda ayrı ajanlar otelleri, uçuşları ve eğlenceyi ele alır. Rekabetçi yaklaşımda birden çok ajan otel odalarını en iyi fiyata ayarlamak için yarışır. |

Microsoft platformları, ajanları orkestre eden mantığı, yani sıradaki adımı belirleyen mantığı kimin çalıştırdığına göre de sınıflandırır. Bu platform seçenekleri yukarıdaki davranış temelli türlerden ayrıdır: seyahat asistanınız Microsoft'un orkestrasyonunu veya kendi kodunuzu kullanabilir. Seçenekleri şurada karşılaştırın: [02. Derste Microsoft ajan türlerine genel bakış](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Yapay Zekâ Ajanları Ne Zaman Kullanılır?

Yapay Zekâ Ajanı *kullanabiliyor* olmanız, onu her zaman *kullanmanız gerektiği*. anlamına gelmez. Ajanların gerçekten öne çıktığı durumlar şunlardır:

![Yapay Zekâ Ajanları ne zaman kullanılmalı?](../../../translated_images/tr/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Ucu Açık Sorunlar** — Bir sorunu çözme adımları önceden programlanamadığında. Yolu dinamik olarak belirlemesi için BDM'ye ihtiyaç duyarsınız.
- **Çok Adımlı Süreçler** — Tek bir arama veya içerik üretimi yerine, birden fazla tur boyunca araçların kullanılmasını gerektiren görevler.
- **Zaman İçinde İyileşme** — Sistemin kullanıcı geri bildirimlerine veya ortamdan gelen sinyallere göre daha akıllı hâle gelmesini istediğinizde.

Yapay Zekâ Ajanlarının ne zaman kullanılacağını (ve ne zaman *kullanılmayacağını*) kursun ilerleyen bölümlerindeki **Güvenilir Yapay Zekâ Ajanları Oluşturma** dersinde daha ayrıntılı inceleyeceğiz.

---

## Ajan Tabanlı Çözümlerin Temelleri

### Ajan Geliştirme

Bir ajan oluştururken yapacağınız ilk şey, *neler yapabileceğini* — araçlarını, eylemlerini ve davranışlarını — tanımlamaktır.

Bu kursta ana platformumuz olarak **Microsoft Foundry Agent Service** kullanıyoruz. Bu hizmet şunları destekler:

- OpenAI, Mistral ve Meta gibi sağlayıcıların modelleri (Llama)
- Tripadvisor gibi sağlayıcıların lisanslı verileri
- Standartlaştırılmış OpenAPI 3.0 araç tanımları

### Ajan Tabanlı Kalıplar

BDM'lerle istemler aracılığıyla iletişim kurarsınız. Ajanlarda her istemi elle yazmanız her zaman mümkün değildir; ajanın birçok adımda eyleme geçmesi gerekir. İşte burada **Ajan Tabanlı Kalıplar** devreye girer. Bunlar, BDM'leri daha ölçeklenebilir ve güvenilir bir şekilde istemek ve orkestre etmek için yeniden kullanılabilir stratejilerdir.

Bu kurs, en yaygın ve kullanışlı ajan tabanlı kalıplar etrafında yapılandırılmıştır.

### Ajan Tabanlı Çerçeveler

Ajan Tabanlı Çerçeveler, geliştiricilere ajan oluşturmak için kullanıma hazır şablonlar, araçlar ve altyapı sunar. Şunları kolaylaştırır:

- Araçları ve yetenekleri bağlamak
- Ajanın neler yaptığını gözlemlemek (ve sorun çıktığında hata ayıklamak)
- Birden çok ajan arasında iş birliği yapmak

Bu kursta üretime hazır ajanlar oluşturmak için **Microsoft Agent Framework (MAF)** üzerinde duruyoruz.

---

## Kod Örnekleri

Python not defterini çalıştırmadan önce [kurs kurulumu ve oturum açma kontrollerini](../00-course-setup/README.md#verify-your-setup)tamamlayın. Foundry projesine erişimi olan kişisel bir Microsoft hesabı yeterlidir.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Sorularınız mı var?

Katılın: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) diğer öğrenenlerle bağlantı kurmak, çalışma saatlerine katılmak ve Yapay Zekâ Ajanları hakkındaki sorularınızı topluluğa yanıtlatmak için.


---

## Bu Ajanı Duman Testine Tabi Tutma (İsteğe Bağlı)

Ajanları dağıtmayı [16. Derste](../16-deploying-scalable-agents/README.md)öğrendikten sonra, bu dersin `TravelAgent` için hazır katalogla hızlı bir dağıtım sonrası sağlık kontrolü ekleyebilirsiniz [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Nasıl çalıştırılacağını öğrenmek için bkz. [`tests/README.md`](../tests/README.md) buraya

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