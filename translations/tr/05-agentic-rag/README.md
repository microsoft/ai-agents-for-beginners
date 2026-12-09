[![Ajan Tabanlı RAG](../../../translated_images/tr/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Bu dersin videosunu görüntülemek için yukarıdaki resme tıklayın)_

# Ajan Tabanlı RAG

Bu ders, büyük dil modellerinin (LLM'ler) dış kaynaklardan bilgi alırken sonraki adımlarını özerk olarak planladığı, gelişmekte olan bir yapay zekâ paradigması olan Ajan Tabanlı Getirimle Güçlendirilmiş Üretim'e (Ajan Tabanlı RAG) kapsamlı bir genel bakış sunar. Statik getir-sonra-oku kalıplarından farklı olarak Ajan Tabanlı RAG, araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş, LLM'ye yinelenen çağrıları içerir. Sistem sonuçları değerlendirir, sorguları iyileştirir, gerekirse ek araçları çağırır ve tatmin edici bir çözüme ulaşılana kadar bu döngüyü sürdürür.

## Giriş

[Python not defteri](./code_samples/05-python-agent-framework.ipynb) için [Foundry not defteri kurulumunu](../00-course-setup/README.md#verify-your-setup) tamamlayın. Bilgi tabanı bellektedir: Azure AI Search hizmetine, dizinine veya anahtarına gerek yoktur.

Bu derste şunlar ele alınacaktır

- **Ajan Tabanlı RAG'i Anlama:**  Büyük dil modellerinin (LLM'ler) dış veri kaynaklarından bilgi alırken sonraki adımlarını özerk olarak planladığı, yapay zekâ alanındaki gelişmekte olan paradigma hakkında bilgi edinin.
- **Yinelemeli Yapıcı-Denetleyici Tarzını Kavrama:** Doğruluğu artırmak ve hatalı biçimlendirilmiş sorguları ele almak için tasarlanmış, araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş LLM'ye yinelenen çağrıların döngüsünü kavrayın.
- **Pratik Uygulamaları Keşfetme:** Doğruluğun öncelikli olduğu ortamlar, karmaşık veritabanı etkileşimleri ve uzun süreli iş akışları gibi Ajan Tabanlı RAG'in öne çıktığı senaryoları belirleyin.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları bilecek/anlayacaksınız:

- **Ajan Tabanlı RAG'i Anlama:** Büyük dil modellerinin (LLM'ler) dış veri kaynaklarından bilgi alırken sonraki adımlarını özerk olarak planladığı, yapay zekâ alanındaki gelişmekte olan paradigma hakkında bilgi edinin.
- **Yinelemeli Yapıcı-Denetleyici Tarzı:** Doğruluğu artırmak ve hatalı biçimlendirilmiş sorguları ele almak için tasarlanmış, araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş LLM'ye yinelenen çağrılar döngüsü kavramını kavrayın.
- **Akıl Yürütme Sürecini Üstlenme:** Sistemin, önceden tanımlanmış yollara bağlı kalmadan sorunlara nasıl yaklaşacağına karar vererek kendi akıl yürütme sürecini üstlenme becerisini kavrayın.
- **İş Akışı:** Ajan tabanlı bir modelin pazar eğilimi raporlarını getirmeye, rakip verilerini belirlemeye, şirket içi satış ölçümlerini ilişkilendirmeye, bulguları sentezlemeye ve stratejiyi değerlendirmeye nasıl bağımsız olarak karar verdiğini anlayın.
- **Yinelemeli Döngüler, Araç Entegrasyonu ve Bellek:** Tekrarlayan döngülerden kaçınmak ve bilinçli kararlar almak için sistemin döngülü etkileşim düzenine bağlılığını, adımlar arasında durum ve belleği korumasını öğrenin.
- **Hata Durumlarını Ele Alma ve Öz Düzeltme:** Yineleme ve yeniden sorgulama, tanılama araçlarını kullanma ve gerektiğinde insan denetimine başvurma dahil, sistemin sağlam öz düzeltme mekanizmalarını keşfedin.
- **Özerkliğin Sınırları:** Alana özgü özerkliğe, altyapı bağımlılığına ve koruyucu önlemlere uyuma odaklanarak Ajan Tabanlı RAG'in sınırlamalarını anlayın.
- **Pratik Kullanım Örnekleri ve Değer:** Doğruluğun öncelikli olduğu ortamlar, karmaşık veritabanı etkileşimleri ve uzun süreli iş akışları gibi Ajan Tabanlı RAG'in öne çıktığı senaryoları belirleyin.
- **Yönetişim, Şeffaflık ve Güven:** Açıklanabilir akıl yürütme, önyargı kontrolü ve insan denetimi dahil, yönetişim ve şeffaflığın önemini öğrenin.

## Ajan Tabanlı RAG Nedir?

Ajan Tabanlı Getirimle Güçlendirilmiş Üretim (Ajan Tabanlı RAG), büyük dil modellerinin (LLM'ler) dış kaynaklardan bilgi alırken sonraki adımlarını özerk olarak planladığı, gelişmekte olan bir yapay zekâ paradigmasıdır. Statik getir-sonra-oku kalıplarından farklı olarak Ajan Tabanlı RAG, araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş, LLM'ye yinelenen çağrıları içerir. Sistem sonuçları değerlendirir, sorguları iyileştirir, gerekirse ek araçları çağırır ve tatmin edici bir çözüme ulaşılana kadar bu döngüyü sürdürür. Bu yinelemeli “yapıcı-denetleyici” tarzı, doğruluğu artırır, hatalı biçimlendirilmiş sorguları ele alır ve yüksek kaliteli sonuçlar elde edilmesini sağlar.

Sistem, başarısız sorguları yeniden yazarak, farklı getirim yöntemleri seçerek ve yanıtını kesinleştirmeden önce Azure AI Search'te vektör arama, SQL veritabanları veya özel API'ler gibi birden fazla aracı entegre ederek akıl yürütme sürecini etkin biçimde üstlenir. Ajan tabanlı bir sistemi ayırt eden özellik, kendi akıl yürütme sürecini üstlenebilmesidir. Geleneksel RAG uygulamaları önceden tanımlanmış yollara dayanırken, ajan tabanlı bir sistem bulduğu bilgilerin kalitesine göre adımların sırasını özerk olarak belirler.

## Ajan Tabanlı Getirimle Güçlendirilmiş Üretimi (Ajan Tabanlı RAG) Tanımlama

Ajan Tabanlı Getirimle Güçlendirilmiş Üretim (Ajan Tabanlı RAG), LLM'lerin yalnızca dış veri kaynaklarından bilgi almakla kalmayıp sonraki adımlarını da özerk olarak planladığı, yapay zekâ geliştirme alanında gelişmekte olan bir paradigmadır. Statik getir-sonra-oku kalıplarından veya dikkatle yazılmış istem dizilerinden farklı olarak Ajan Tabanlı RAG, araç veya işlev çağrıları ve yapılandırılmış çıktılarla iç içe geçmiş, LLM'ye yinelenen çağrılar döngüsünü içerir. Sistem her turda elde ettiği sonuçları değerlendirir, sorgularını iyileştirip iyileştirmeyeceğine karar verir, gerekirse ek araçları çağırır ve tatmin edici bir çözüme ulaşana kadar bu döngüyü sürdürür.

Bu yinelemeli “yapıcı-denetleyici” çalışma tarzı, doğruluğu artırmak, yapılandırılmış veritabanlarına yönelik hatalı biçimlendirilmiş sorguları (ör. NL2SQL) ele almak ve dengeli, yüksek kaliteli sonuçlar sağlamak üzere tasarlanmıştır. Sistem, yalnızca dikkatle tasarlanmış istem zincirlerine dayanmak yerine akıl yürütme sürecini etkin biçimde üstlenir. Başarısız olan sorguları yeniden yazabilir, farklı getirim yöntemleri seçebilir ve yanıtını kesinleştirmeden önce Azure AI Search'te vektör arama, SQL veritabanları veya özel API'ler gibi birden fazla aracı entegre edebilir. Böylece aşırı karmaşık orkestrasyon çerçevelerine duyulan ihtiyaç ortadan kalkar. Bunun yerine, görece basit bir “LLM çağrısı → araç kullanımı → LLM çağrısı → …” döngüsü, gelişmiş ve sağlam temellere dayanan çıktılar üretebilir.

![Ajan Tabanlı RAG Temel Döngüsü](../../../translated_images/tr/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Akıl Yürütme Sürecini Üstlenme

Bir sistemi “ajan tabanlı” kılan ayırt edici özellik, kendi akıl yürütme sürecini üstlenebilmesidir. Geleneksel RAG uygulamaları, genellikle model için bir yolu insanların önceden tanımlamasına dayanır: neyin ne zaman getirileceğini belirten bir düşünce zinciri.
Ancak bir sistem gerçekten ajan tabanlı olduğunda, soruna nasıl yaklaşacağına kendi içinde karar verir. Yalnızca bir betiği yürütmez; bulduğu bilgilerin kalitesine göre adımların sırasını özerk olarak belirler.
Örneğin, bir ürün lansman stratejisi oluşturması istendiğinde, araştırma ve karar alma iş akışının tamamını açıklayan tek bir isteme dayanmaz. Bunun yerine ajan tabanlı model bağımsız olarak şunlara karar verir:

1. Bing Web Grounding'i kullanarak güncel pazar eğilimi raporlarını getirmeye
2. Azure AI Search'ü kullanarak ilgili rakip verilerini belirlemeye.
3.	Azure SQL Database'i kullanarak geçmiş dönemlere ait şirket içi satış ölçümlerini ilişkilendirmeye.
4. Azure OpenAI Service aracılığıyla orkestre edilen bulguları tutarlı bir stratejide sentezlemeye.
5.	Gerekirse yeni bir getirim turu başlatarak stratejideki boşlukları veya tutarsızlıkları değerlendirmeye.
Sorguları iyileştirmek, kaynakları seçmek ve yanıttan “memnun” olana kadar yinelemek gibi bu adımların tümüne model karar verir; bunlar bir insan tarafından önceden betiklenmez.

## Yinelemeli Döngüler, Araç Entegrasyonu ve Bellek

![Araç Entegrasyonu Mimarisi](../../../translated_images/tr/tool-integration.0f569710b5c17c10.webp)

Ajan tabanlı bir sistem, döngülü bir etkileşim düzenine dayanır:

- **İlk Çağrı:** Kullanıcının hedefi (yani kullanıcı istemi) LLM'ye sunulur.
- **Araç Çağırma:** Model eksik bilgi veya belirsiz talimatlar belirlerse daha fazla bağlam toplamak için bir vektör veritabanı sorgusu (ör. özel veriler üzerinde Azure AI Search Hibrit araması) veya yapılandırılmış bir SQL çağrısı gibi bir araç ya da getirim yöntemi seçer.
- **Değerlendirme ve İyileştirme:** Döndürülen verileri inceledikten sonra model, bilgilerin yeterli olup olmadığına karar verir. Yeterli değilse sorguyu iyileştirir, farklı bir araç dener veya yaklaşımını ayarlar.
- **Tatmin Olana Kadar Yineleme:** Model, gerekçeleri sağlam, nihai bir yanıt sunmak için yeterli açıklığa ve kanıta sahip olduğuna karar verene kadar bu döngü sürer.
- **Bellek ve Durum:** Sistem adımlar arasında durumu ve belleği koruduğundan önceki denemeleri ve sonuçlarını hatırlayabilir; böylece tekrarlayan döngülerden kaçınır ve ilerledikçe daha bilinçli kararlar alır.

Zamanla bu, gelişen bir anlayış izlenimi yaratır ve modelin bir insanın sürekli müdahale etmesi veya istemi yeniden şekillendirmesi gerekmeden karmaşık, çok adımlı görevleri yerine getirmesini sağlar.

## Hata Durumlarını Ele Alma ve Öz Düzeltme

Ajan Tabanlı RAG'in özerkliği, sağlam öz düzeltme mekanizmalarını da içerir. Sistem, alakasız belgeleri getirmek veya hatalı biçimlendirilmiş sorgularla karşılaşmak gibi çıkmazlara girdiğinde şunları yapabilir:

- **Yineleme ve Yeniden Sorgulama:** Model, düşük değerli yanıtlar döndürmek yerine yeni arama stratejileri dener, veritabanı sorgularını yeniden yazar veya alternatif veri kümelerine bakar.
- **Tanılama Araçlarını Kullanma:** Sistem, akıl yürütme adımlarında hata ayıklamasına veya getirilen verilerin doğruluğunu teyit etmesine yardımcı olmak üzere tasarlanmış ek işlevleri çağırabilir. Azure AI Tracing gibi araçlar, sağlam gözlemlenebilirlik ve izleme sağlamak için önemli olacaktır.
- **İnsan Denetimine Başvurma:** Yüksek riskli veya tekrar tekrar başarısız olan senaryolarda model belirsizliği işaretleyebilir ve bir insandan rehberlik isteyebilir. İnsan düzeltici geri bildirim sağladıktan sonra model, bu dersi sonraki adımlarında kullanabilir.

Bu yinelemeli ve dinamik yaklaşım, modelin sürekli gelişmesini sağlayarak onun tek seferlik bir sistem olmasının önüne geçer ve belirli bir oturum sırasında yaptığı hatalardan öğrenmesini sağlar.

![Öz Düzeltme Mekanizması](../../../translated_images/tr/self-correction.da87f3783b7f174b.webp)

## Özerkliğin Sınırları

Bir görev içindeki özerkliğine rağmen Ajan Tabanlı RAG, Yapay Genel Zekâ ile aynı şey değildir. “Ajan tabanlı” yetenekleri, insan geliştiricilerin sağladığı araçlar, veri kaynakları ve ilkelerle sınırlıdır. Kendi araçlarını icat edemez veya belirlenmiş alan sınırlarının dışına çıkamaz. Bunun yerine, mevcut kaynakları dinamik biçimde orkestre etme konusunda başarılıdır.
Daha gelişmiş yapay zekâ türlerinden temel farkları şunlardır:

1. **Alana Özgü Özerklik:** Ajan Tabanlı RAG sistemleri, sonuçları iyileştirmek için sorgu yeniden yazma veya araç seçimi gibi stratejiler kullanarak bilinen bir alanda kullanıcı tarafından tanımlanan hedeflere ulaşmaya odaklanır.
2. **Altyapıya Bağımlılık:** Sistemin yetenekleri, geliştiricilerin entegre ettiği araçlara ve verilere bağlıdır. İnsan müdahalesi olmadan bu sınırları aşamaz.
3. **Koruyucu Önlemlere Uyma:** Etik kurallar, uyumluluk gereklilikleri ve iş ilkeleri önemini korur. Ajanın özgürlüğü her zaman güvenlik önlemleri ve denetim mekanizmalarıyla sınırlandırılır (umarız?)

## Pratik Kullanım Örnekleri ve Değer

Ajan Tabanlı RAG, yinelemeli iyileştirme ve kesinlik gerektiren senaryolarda öne çıkar:

1. **Doğruluğun Öncelikli Olduğu Ortamlar:** Uyumluluk kontrollerinde, mevzuat analizlerinde veya hukuki araştırmalarda ajan tabanlı model olguları tekrar tekrar doğrulayabilir, birden fazla kaynağa başvurabilir ve kapsamlı biçimde doğrulanmış bir yanıt üretene kadar sorguları yeniden yazabilir.
2. **Karmaşık Veritabanı Etkileşimleri:** Sorguların sıklıkla başarısız olabildiği veya ayarlanması gerektiği yapılandırılmış verilerle çalışırken sistem, Azure SQL veya Microsoft Fabric OneLake kullanarak sorgularını özerk biçimde iyileştirebilir ve nihai getirimin kullanıcının amacıyla örtüşmesini sağlayabilir.
3. **Uzun Süreli İş Akışları:** Yeni bilgiler ortaya çıktıkça uzun süren oturumlar gelişebilir. Ajan Tabanlı RAG, yeni verileri sürekli olarak dahil edebilir ve sorun alanı hakkında daha fazla bilgi edindikçe stratejilerini değiştirebilir.

## Yönetişim, Şeffaflık ve Güven

Bu sistemlerin akıl yürütme özerkliği arttıkça yönetişim ve şeffaflık kritik önem taşır:

- **Açıklanabilir Akıl Yürütme:** Model, yaptığı sorguların, başvurduğu kaynakların ve sonuca ulaşmak için izlediği akıl yürütme adımlarının denetim kaydını sunabilir. Azure AI Content Safety ve Azure AI Tracing / GenAIOps gibi araçlar şeffaflığın korunmasına ve risklerin azaltılmasına yardımcı olabilir.
- **Önyargı Kontrolü ve Dengeli Getirim:** Geliştiriciler, dengeli ve temsil gücü yüksek veri kaynaklarının dikkate alınmasını sağlamak için getirim stratejilerini ayarlayabilir ve Azure Machine Learning kullanan gelişmiş veri bilimi kuruluşları için özel modellerden yararlanarak önyargı veya çarpık örüntüleri tespit etmek üzere çıktıları düzenli olarak denetleyebilir.
- **İnsan Denetimi ve Uyumluluk:** Hassas görevlerde insan incelemesi önemini korur. Ajan Tabanlı RAG, yüksek riskli kararlarda insan yargısının yerini almaz; daha kapsamlı biçimde doğrulanmış seçenekler sunarak onu destekler.

Eylemlerin açık bir kaydını sağlayan araçlara sahip olmak çok önemlidir. Bu araçlar olmadan çok adımlı bir süreçte hata ayıklamak oldukça zor olabilir. Ajan çalıştırmasına ilişkin Chainlit'in arkasındaki şirket Literal AI'dan aşağıdaki örneğe bakın:

![Ajan Çalıştırma Örneği](../../../translated_images/tr/AgentRunExample.471a94bc40cbdc0c.webp)

## Sonuç

Ajan Tabanlı RAG, yapay zekâ sistemlerinin karmaşık ve veri yoğun görevleri ele alma biçiminde doğal bir gelişimi temsil eder. Döngülü bir etkileşim düzenini benimseyerek, araçları özerk biçimde seçerek ve yüksek kaliteli bir sonuca ulaşana kadar sorguları iyileştirerek sistem, statik istem izleme yaklaşımının ötesine geçip daha uyarlanabilir ve bağlamı dikkate alan bir karar vericiye dönüşür. İnsanlar tarafından tanımlanan altyapılar ve etik ilkelerle hâlâ sınırlı olsa da bu ajan tabanlı yetenekler, hem kuruluşlar hem de son kullanıcılar için daha zengin, dinamik ve nihayetinde daha faydalı yapay zekâ etkileşimleri sağlar.

### Ajan Tabanlı RAG Hakkında Başka Sorularınız mı Var?

Diğer öğrenenlerle tanışmak, çalışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kanalına katılın.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Azure OpenAI Service ile Getirimle Güçlendirilmiş Üretimi (RAG) uygulama: Azure OpenAI Service ile kendi verilerinizi nasıl kullanacağınızı öğrenin. Bu Microsoft Learn modülü, RAG uygulama konusunda kapsamlı bir rehber sunar</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry'de değerlendirme ve gözlemlenebilirlik</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Ajan Tabanlı RAG Nedir | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Ajan Tabanlı RAG: Ajan Tabanlı Getirimle Güçlendirilmiş Üretim İçin Eksiksiz Bir Kılavuz – RAG üretiminden haberler</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: sorgu yeniden formüle etme ve self-query ile RAG'nizi turbocharge edin! Hugging Face Açık Kaynaklı Yapay Zekâ Yemek Kitabı</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">RAG'e Agentic Katmanlar Ekleme</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Bilgi Asistanlarının Geleceği: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Agentic RAG Sistemleri Nasıl Oluşturulur</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Yapay zekâ ajanlarınızı ölçeklendirmek için Microsoft Foundry Agent Service'i kullanma</a>

### Akademik Makaleler

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Öz Geri Bildirimle Yinelemeli İyileştirme</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Sözel Pekiştirmeli Öğrenme Kullanan Dil Ajanları</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Büyük Dil Modelleri, Araçlarla Etkileşimli Eleştiriyle Kendi Kendini Düzeltebilir</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: Agentic RAG Üzerine Bir İnceleme</a>

## Bu Ajanı Duman Testine Tabi Tutma (İsteğe Bağlı)

[Ders 16](../16-deploying-scalable-agents/README.md) kapsamında ajanları dağıtmayı öğrendikten sonra, yanıtlarının bilgi tabanına dayandığını doğrulamak için bu dersteki `TravelRAGAgent` öğesini [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) ile duman testine tabi tutabilirsiniz. Nasıl çalıştıracağınızı öğrenmek için [`tests/README.md`](../tests/README.md) sayfasına bakın.

## Önceki Ders

[Araç Kullanımı Tasarım Deseni](../04-tool-use/README.md)

## Sonraki Ders

[Güvenilir Yapay Zekâ Ajanları Oluşturma](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->