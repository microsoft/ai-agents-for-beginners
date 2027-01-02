[![Agentic RAG](../../../translated_images/tr/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Bu dersin videosunu görüntülemek için yukarıdaki resme tıklayın)_

# Agentic RAG

Bu ders, Agentic Retrieval-Augmented Generation hakkında kapsamlı bir genel bakış sunar (Agentic RAG), büyük dil modellerinin (LLM'lerin) dış kaynaklardan bilgi alırken sonraki adımlarını otonom olarak planladığı, gelişmekte olan bir yapay zekâ paradigmasıdır. Statik erişim-sonra-okuma kalıplarından farklı olarak Agentic RAG; araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş, LLM'ye yinelenen çağrılar yapılmasını içerir. Sistem sonuçları değerlendirir, sorguları iyileştirir, gerekirse ek araçlar çağırır ve tatmin edici bir çözüme ulaşana kadar bu döngüyü sürdürür.

## Giriş

Python [not defteri](./code_samples/05-python-agent-framework.ipynb)için [Foundry not defteri kurulumunu](../00-course-setup/README.md#verify-your-setup)tamamlayın. Bilgi tabanı bellektedir: Azure AI Search hizmetine, dizinine veya anahtarına gerek yoktur.

Bu derste ele alınacaklar

- **Agentic RAG'ı Anlamak:**  Büyük dil modellerinin (LLM'lerin) harici veri kaynaklarından bilgi alırken sonraki adımlarını otonom olarak planladığı, yapay zekâdaki gelişmekte olan paradigma hakkında bilgi edinin.
- **Yinelemeli Maker-Checker Yaklaşımını Kavramak:** Doğruluğu artırmak ve hatalı biçimlendirilmiş sorguları işlemek için tasarlanmış, araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş LLM'ye yinelemeli çağrı döngüsünü kavrayın.
- **Pratik Uygulamaları Keşfetmek:** Doğruluğun öncelikli olduğu ortamlar, karmaşık veritabanı etkileşimleri ve uzun iş akışları gibi Agentic RAG'ın öne çıktığı senaryoları belirleyin.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları/anlayabileceksiniz:

- **Agentic RAG'ı Anlamak:** Büyük dil modellerinin (LLM'lerin) harici veri kaynaklarından bilgi alırken sonraki adımlarını otonom olarak planladığı, yapay zekâdaki gelişmekte olan paradigma hakkında bilgi edinin.
- **Yinelemeli Maker-Checker Yaklaşımı:** Doğruluğu artırmak ve hatalı biçimlendirilmiş sorguları işlemek için tasarlanmış, araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş LLM'ye yinelenen çağrı döngüsü kavramını kavrayın.
- **Akıl Yürütme Sürecinin Kontrolünü Elinde Tutmak:** Sistemin, önceden tanımlanmış yollara bağlı kalmadan sorunlara nasıl yaklaşacağına karar vererek kendi akıl yürütme sürecini yönetme becerisini kavrayın.
- **İş Akışı:** Ajan tabanlı bir modelin pazar eğilimi raporlarını almayı, rakip verilerini belirlemeyi, kurum içi satış ölçümlerini ilişkilendirmeyi, bulguları sentezlemeyi ve stratejiyi değerlendirmeyi bağımsız olarak nasıl kararlaştırdığını anlayın.
- **Yinelemeli Döngüler, Araç Entegrasyonu ve Bellek:** Tekrarlayan döngülerden kaçınmak ve bilinçli kararlar almak için sistemin adımlar boyunca durumu ve belleği koruyarak döngüsel bir etkileşim düzenine nasıl dayandığını öğrenin.
- **Hata Durumlarını Ele Alma ve Kendini Düzeltme:** Yineleme ve yeniden sorgulama, tanılama araçlarını kullanma ve gerektiğinde insan gözetimine başvurma gibi sistemin sağlam kendini düzeltme mekanizmalarını keşfedin.
- **Özerkliğin Sınırları:** Alan odaklı özerkliğe, altyapıya bağımlılığa ve güvenlik kurallarına uymaya odaklanarak Agentic RAG'ın sınırlamalarını anlayın.
- **Pratik Kullanım Alanları ve Değer:** Doğruluğun öncelikli olduğu ortamlar, karmaşık veritabanı etkileşimleri ve uzun iş akışları gibi Agentic RAG'ın öne çıktığı senaryoları belirleyin.
- **Yönetişim, Şeffaflık ve Güven:** Açıklanabilir akıl yürütme, önyargı denetimi ve insan gözetimi dâhil olmak üzere yönetişim ve şeffaflığın önemini öğrenin.

## Agentic RAG Nedir?

Ajan Tabanlı Bilgi Getirimli Üretim (Agentic RAG) büyük dil modellerinin (LLM'lerin) dış kaynaklardan bilgi alırken sonraki adımlarını otonom olarak planladığı, gelişmekte olan bir yapay zekâ paradigmasıdır. Statik erişim-sonra-okuma kalıplarından farklı olarak Agentic RAG; araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş, LLM'ye yinelenen çağrılar yapılmasını içerir. Sistem sonuçları değerlendirir, sorguları iyileştirir, gerekirse ek araçlar çağırır ve tatmin edici bir çözüme ulaşana kadar bu döngüyü sürdürür. Bu yinelemeli “üretici-denetleyici” yaklaşım doğruluğu artırır, hatalı biçimlendirilmiş sorguları ele alır ve yüksek kaliteli sonuçlar sağlar.

Sistem, başarısız sorguları yeniden yazarak, farklı bilgi getirme yöntemleri seçerek ve yanıtını kesinleştirmeden önce Azure AI Search'te vektör arama, SQL veritabanları veya özel API'ler gibi birden fazla aracı bir araya getirerek akıl yürütme sürecinin kontrolünü etkin biçimde elinde tutar. Ajan tabanlı bir sistemi ayırt eden özellik, akıl yürütme sürecini yönetebilmesidir. Geleneksel RAG uygulamaları önceden tanımlanmış yollara dayanırken ajan tabanlı bir sistem, bulduğu bilgilerin kalitesine göre adımların sırasını otonom olarak belirler.

## Ajan Tabanlı Bilgi Getirimli Üretimi Tanımlama (Agentic RAG)

Ajan Tabanlı Bilgi Getirimli Üretim (Agentic RAG) LLM'lerin yalnızca harici veri kaynaklarından bilgi almakla kalmayıp sonraki adımlarını da otonom olarak planladığı, yapay zekâ geliştirme alanında ortaya çıkan bir paradigmadır. Statik erişim-sonra-okuma kalıplarından veya dikkatle yazılmış istem dizilerinden farklı olarak Agentic RAG; araç ya da işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş, LLM'ye yinelenen çağrılar yapılmasını içeren bir döngüden oluşur. Sistem her adımda elde ettiği sonuçları değerlendirir, sorgularını iyileştirip iyileştirmeyeceğine karar verir, gerekirse ek araçlar çağırır ve tatmin edici bir çözüme ulaşana kadar bu döngüyü sürdürür.

Bu yinelemeli “üretici-denetleyici” çalışma tarzı, doğruluğu artırmak, yapılandırılmış veritabanlarına yönelik hatalı biçimlendirilmiş sorguları ele almak (ör. NL2SQL)ve dengeli, yüksek kaliteli sonuçlar sağlamak üzere tasarlanmıştır. Sistem, yalnızca dikkatle tasarlanmış istem zincirlerine dayanmak yerine akıl yürütme sürecinin kontrolünü etkin biçimde elinde tutar. Başarısız olan sorguları yeniden yazabilir, farklı bilgi getirme yöntemleri seçebilir ve yanıtını kesinleştirmeden önce Azure AI Search'te vektör arama, SQL veritabanları veya özel API'ler gibi birden fazla aracı bir araya getirebilir. Böylece aşırı karmaşık orkestrasyon çerçevelerine duyulan ihtiyaç ortadan kalkar. Bunun yerine, görece basit bir “LLM çağrısı → araç kullanımı → LLM çağrısı → …” döngüsü, gelişmiş ve sağlam temellere dayanan çıktılar sağlayabilir.

![Agentic RAG Temel Döngüsü](../../../translated_images/tr/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Akıl Yürütme Sürecinin Kontrolünü Elinde Tutmak

Bir sistemi “ajan tabanlı” yapan ayırt edici özellik, akıl yürütme sürecini yönetebilmesidir. Geleneksel RAG uygulamaları çoğu zaman model için bir yolun insanlar tarafından önceden tanımlanmasına dayanır: neyin ve ne zaman alınacağını belirten bir düşünce zinciri.
Ancak bir sistem gerçekten ajan tabanlı olduğunda, soruna nasıl yaklaşacağına kendi içinde karar verir. Yalnızca bir betiği çalıştırmaz; bulduğu bilgilerin kalitesine göre adımların sırasını otonom olarak belirler.
Örneğin, bir ürün lansmanı stratejisi oluşturması istendiğinde tüm araştırma ve karar verme iş akışını açıklayan bir isteme bağlı kalmaz. Bunun yerine ajan tabanlı model, bağımsız olarak şunları yapmaya karar verir:

1. Bing Web Grounding'i kullanarak güncel pazar eğilimi raporlarını alma
2. Azure AI Search'ü kullanarak ilgili rakip verilerini belirleme.
3.	Azure SQL Database'i kullanarak geçmiş kurum içi satış ölçümlerini ilişkilendirme.
4. Bulguları Azure OpenAI Service aracılığıyla orkestre edilen tutarlı bir stratejide sentezleme.
5.	Stratejiyi eksik veya tutarsız yönler açısından değerlendirme ve gerekirse yeni bir bilgi getirme turu başlatma.
Sorguları iyileştirmek, kaynakları seçmek ve yanıttan “memnun” olana kadar yinelemek gibi tüm bu adımlara insan tarafından önceden yazılmış bir betik değil, model karar verir.

## Yinelemeli Döngüler, Araç Entegrasyonu ve Bellek

![Araç Entegrasyonu Mimarisi](../../../translated_images/tr/tool-integration.0f569710b5c17c10.webp)

Ajan tabanlı bir sistem, döngüsel bir etkileşim düzenine dayanır:

- **İlk Çağrı:** Kullanıcının hedefi (yani kullanıcı istemi) LLM'ye sunulur.
- **Araç Çağrısı:** Model eksik bilgi veya belirsiz talimatlar belirlerse, daha fazla bağlam toplamak için bir araç ya da bilgi getirme yöntemi seçer; örneğin bir vektör veritabanı sorgusu (ör. özel veriler üzerinde Azure AI Search Hybrid Search) veya yapılandırılmış bir SQL çağrısı.
- **Değerlendirme ve İyileştirme:** Döndürülen verileri inceledikten sonra model, bilgilerin yeterli olup olmadığına karar verir. Yeterli değilse sorguyu iyileştirir, farklı bir araç dener veya yaklaşımını değiştirir.
- **Memnun Olana Kadar Yineleme:** Model, nihai ve sağlam temellere dayanan bir yanıt sunmak için yeterli açıklığa ve kanıta sahip olduğuna karar verene kadar bu döngü devam eder.
- **Bellek ve Durum:** Sistem adımlar boyunca durumu ve belleği koruduğundan, önceki denemeleri ve sonuçlarını hatırlayabilir; böylece tekrarlayan döngülerden kaçınır ve ilerledikçe daha bilinçli kararlar verir.

Zamanla bu durum, gelişen bir anlayış izlenimi yaratır ve modelin insanın sürekli müdahale etmesine veya istemi yeniden şekillendirmesine gerek kalmadan karmaşık, çok adımlı görevleri yerine getirmesini sağlar.

## Hata Durumlarını Ele Alma ve Kendini Düzeltme

Agentic RAG'ın özerkliği, güçlü kendini düzeltme mekanizmalarını da içerir. Sistem ilgisiz belgeleri alma veya hatalı biçimlendirilmiş sorgularla karşılaşma gibi çıkmazlara girdiğinde şunları yapabilir:

- **Yineleme ve Yeniden Sorgulama:** Düşük değerli yanıtlar vermek yerine model yeni arama stratejileri dener, veritabanı sorgularını yeniden yazar veya alternatif veri kümelerine bakar.
- **Tanılama Araçlarını Kullanma:** Sistem, akıl yürütme adımlarında hata ayıklamaya veya alınan verilerin doğruluğunu teyit etmeye yardımcı olacak ek işlevleri çağırabilir. Azure AI Tracing gibi araçlar, güçlü gözlemlenebilirlik ve izlemeyi mümkün kılmada önemli olacaktır.
- **İnsan Gözetimine Başvurma:** Yüksek riskli veya tekrar tekrar başarısız olan senaryolarda model belirsizliği belirtebilir ve insan yönlendirmesi isteyebilir. İnsan düzeltici geri bildirim sağladıktan sonra model, ileride bu geri bildirimden edindiği dersi uygulayabilir.

Bu yinelemeli ve dinamik yaklaşım, modelin sürekli gelişmesini sağlar; böylece model tek seferlik bir sistem olmak yerine belirli bir oturum sırasında yaptığı hatalardan öğrenebilir.

![Kendini Düzeltme Mekanizması](../../../translated_images/tr/self-correction.da87f3783b7f174b.webp)

## Özerkliğin Sınırları

Agentic RAG, bir görev kapsamındaki özerkliğine rağmen Yapay Genel Zekâ ile aynı şey değildir. “Ajan tabanlı” becerileri, insan geliştiricilerin sağladığı araçlar, veri kaynakları ve ilkelerle sınırlıdır. Kendi araçlarını icat edemez veya belirlenen alan sınırlarının dışına çıkamaz. Bunun yerine, elindeki kaynakları dinamik biçimde orkestre etme konusunda başarılıdır.
Daha gelişmiş yapay zekâ türlerinden temel farkları şunlardır:

1. **Alana Özgü Özerklik:** Agentic RAG sistemleri, sonuçları iyileştirmek için sorgu yeniden yazma veya araç seçimi gibi stratejiler kullanarak, bilinen bir alan içinde kullanıcı tarafından belirlenen hedeflere ulaşmaya odaklanır.
2. **Altyapıya Bağımlılık:** Sistemin becerileri, geliştiricilerin entegre ettiği araçlara ve verilere bağlıdır. İnsan müdahalesi olmadan bu sınırları aşamaz.
3. **Güvenlik Kurallarına Uyma:** Etik ilkeler, uyumluluk kuralları ve iş politikaları önemini korur. Ajanın özgürlüğü her zaman güvenlik önlemleri ve gözetim mekanizmalarıyla kısıtlanır (umarız?)

## Pratik Kullanım Alanları ve Değer

Agentic RAG, yinelemeli iyileştirme ve hassasiyet gerektiren senaryolarda öne çıkar:

1. **Doğruluğun Öncelikli Olduğu Ortamlar:** Uyumluluk kontrollerinde, mevzuat analizinde veya hukuki araştırmalarda ajan tabanlı model; kapsamlı biçimde doğrulanmış bir yanıt üretinceye kadar gerçekleri tekrar tekrar doğrulayabilir, birden fazla kaynağa başvurabilir ve sorguları yeniden yazabilir.
2. **Karmaşık Veritabanı Etkileşimleri:** Sorguların sık sık başarısız olabildiği veya ayarlanması gerektiği yapılandırılmış verilerle çalışırken sistem, Azure SQL veya Microsoft Fabric OneLake kullanarak sorgularını otonom biçimde iyileştirebilir ve nihai bilgi getirme işleminin kullanıcının amacıyla örtüşmesini sağlayabilir.
3. **Uzun İş Akışları:** Yeni bilgiler ortaya çıktıkça uzun süreli oturumlar gelişebilir. Agentic RAG, sorun alanı hakkında daha fazla bilgi edindikçe stratejisini değiştirerek yeni verileri sürekli olarak işleyebilir.

## Yönetişim, Şeffaflık ve Güven

Bu sistemler akıl yürütme konusunda daha otonom hâle geldikçe yönetişim ve şeffaflık kritik önem taşır:

- **Açıklanabilir Akıl Yürütme:** Model; yaptığı sorguların, başvurduğu kaynakların ve sonuca ulaşmak için izlediği akıl yürütme adımlarının denetim izini sunabilir. Azure AI Content Safety ve Azure AI Tracing gibi araçlar / GenAIOps şeffaflığın korunmasına ve risklerin azaltılmasına yardımcı olabilir.
- **Önyargı Denetimi ve Dengeli Bilgi Getirme:** Geliştiriciler, dengeli ve temsili veri kaynaklarının dikkate alınmasını sağlamak için bilgi getirme stratejilerini ayarlayabilir ve Azure Machine Learning kullanan ileri düzey veri bilimi kuruluşlarına yönelik özel modellerle önyargıyı veya çarpık örüntüleri tespit etmek için çıktıları düzenli olarak denetleyebilir.
- **İnsan Gözetimi ve Uyumluluk:** Hassas görevlerde insan incelemesi önemini korur. Agentic RAG, yüksek riskli kararlarda insan yargısının yerini almaz; daha kapsamlı biçimde incelenmiş seçenekler sunarak onu destekler.

Eylemlerin açık bir kaydını sağlayan araçlara sahip olmak çok önemlidir. Bu araçlar olmadan çok adımlı bir süreçte hata ayıklamak son derece zor olabilir. Bir Agent çalıştırmasına ilişkin aşağıdaki Literal AI örneğine bakın (Chainlit'in arkasındaki şirket) örneği için:

![Agent Çalıştırma Örneği](../../../translated_images/tr/AgentRunExample.471a94bc40cbdc0c.webp)

## Sonuç

Agentic RAG, yapay zekâ sistemlerinin karmaşık ve yoğun veri içeren görevleri ele alış biçiminde doğal bir gelişimi temsil eder. Döngüsel bir etkileşim düzeni benimseyerek, araçları otonom biçimde seçerek ve yüksek kaliteli bir sonuca ulaşana kadar sorguları iyileştirerek sistem, statik istem izleme yaklaşımını aşar ve daha uyarlanabilir, bağlamı dikkate alan bir karar vericiye dönüşür. İnsanlar tarafından tanımlanan altyapılar ve etik ilkelerle sınırlı olsa da bu ajan tabanlı beceriler, hem kurumlar hem de son kullanıcılar için daha zengin, dinamik ve sonuçta daha faydalı yapay zekâ etkileşimleri sağlar.

### Agentic RAG Hakkında Başka Sorularınız mı Var?

Diğer öğrencilerle tanışmak, danışma saatlerine katılmak ve Yapay Zekâ Ajanlarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) sunucusuna katılın.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Bilgi Getirimli Üretimi Uygulama (RAG) Azure OpenAI Service ile: Azure OpenAI Service ile kendi verilerinizi nasıl kullanacağınızı öğrenin. Bu Microsoft Learn modülü, RAG uygulamasına yönelik kapsamlı bir kılavuz sunar</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry'de değerlendirme ve gözlemlenebilirlik</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Agentic RAG Nedir? | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Ajan Tabanlı Bilgi Getirimli Üretim için Kapsamlı Kılavuz – Generation RAG'den Haberler</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: sorgu yeniden formülasyonu ve kendi kendine sorgulama ile RAG'inizi güçlendirin! Hugging Face Açık Kaynaklı Yapay Zekâ Yemek Kitabı</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">RAG'e Agentic Katmanlar Ekleme</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Bilgi Asistanlarının Geleceği: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Agentic RAG Sistemleri Nasıl Oluşturulur</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Yapay zekâ ajanlarınızı ölçeklendirmek için Microsoft Foundry Agent Service'i kullanma</a>

### Akademik Makaleler

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Kendi Kendine Geri Bildirimle Yinelemeli İyileştirme</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Sözel Pekiştirmeli Öğrenme ile Dil Ajanları</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Büyük Dil Modelleri Araçlarla Etkileşimli Eleştiri Yoluyla Kendi Kendilerini Düzeltebilir</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: Agentic RAG Üzerine Bir İnceleme</a>

## Bu Ajanı Duman Testine Tabi Tutma (İsteğe bağlı)

Ajanları dağıtmayı öğrendikten sonra [16. Ders](../16-deploying-scalable-agents/README.md), bu dersin `TravelRAGAgent` — yanıtlarının bilgi tabanına dayalı kaldığını kontrol ederek — [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Nasıl çalıştırılacağını öğrenmek için bkz. [`tests/README.md`](../tests/README.md) .

## Önceki Ders

[Araç Kullanımı Tasarım Kalıbı](../04-tool-use/README.md)

## Sonraki Ders

[Güvenilir Yapay Zekâ Ajanları Oluşturma](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->