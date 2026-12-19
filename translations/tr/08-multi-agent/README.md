[![Çok Etmenli Tasarım](../../../translated_images/tr/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Bu dersin videosunu görüntülemek için yukarıdaki görsele tıklayın)_

# Çok etmenli tasarım kalıpları

Birden fazla etmen içeren bir proje üzerinde çalışmaya başladığınızda, çok etmenli tasarım kalıbını değerlendirmeniz gerekir. Ancak çok etmenli yapıya ne zaman geçmeniz gerektiği ve bunun avantajlarının neler olduğu hemen anlaşılmayabilir.

## Giriş

Bu [çok etmenli not defteri](./code_samples/08-python-agent-framework.ipynb) tüm etmenler için tek bir Foundry dağıtımı kullanır. [kurs kurulumunu tamamlayın](../00-course-setup/README.md#verify-your-setup); bu not defteri için Bing bağlantısı gerekmez.

Bu derste şu soruları yanıtlamaya çalışacağız:

- Çok etmenli yapı hangi senaryolarda kullanılabilir?
- Birden fazla görevi yerine getiren tek bir etmen yerine çok etmenli bir yapı kullanmanın avantajları nelerdir?
- Çok etmenli tasarım kalıbını uygulamanın yapı taşları nelerdir?
- Birden fazla etmenin birbiriyle nasıl etkileşim kurduğunu nasıl görebiliriz?

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabilmelisiniz:

- Çok etmenli yapının kullanılabileceği senaryoları belirlemek
- Tek bir etmen yerine çok etmenli bir yapı kullanmanın avantajlarını fark etmek.
- Çok etmenli tasarım kalıbını uygulamanın yapı taşlarını kavramak.

Büyük resim nedir?

*Çok etmenli yapılar, ortak bir hedefe ulaşmak için birden fazla etmenin birlikte çalışmasını sağlayan bir tasarım kalıbıdır*.

Bu kalıp; robotik, otonom sistemler ve dağıtık bilişim dâhil olmak üzere çeşitli alanlarda yaygın olarak kullanılır.

## Çok Etmenli Yapının Kullanılabileceği Senaryolar

Peki, çok etmenli yapıyı kullanmak hangi senaryolarda işe yarar? Birçok senaryoda birden fazla etmen kullanmak faydalıdır; özellikle şu durumlarda:

- **Büyük iş yükleri**: Büyük iş yükleri daha küçük görevlere bölünüp farklı etmenlere atanabilir; böylece paralel işleme yapılabilir ve görevler daha hızlı tamamlanabilir. Büyük bir veri işleme görevi buna örnektir.
- **Karmaşık görevler**: Büyük iş yüklerinde olduğu gibi karmaşık görevler de daha küçük alt görevlere bölünüp her biri görevin belirli bir yönünde uzmanlaşmış farklı etmenlere atanabilir. Farklı etmenlerin navigasyonu, engel algılamayı ve diğer araçlarla iletişimi yönettiği otonom araçlar buna iyi bir örnektir.
- **Farklı uzmanlıklar**: Farklı etmenler, bir görevin çeşitli yönlerini tek bir etmenden daha etkili biçimde ele almalarını sağlayan farklı uzmanlıklara sahip olabilir. Sağlık hizmetlerinde etmenlerin teşhisleri, tedavi planlarını ve hasta takibini yönetmesi buna iyi bir örnektir.

## Tek Bir Etmen Yerine Çok Etmenli Yapı Kullanmanın Avantajları

Tek etmenli bir sistem basit görevlerde iyi çalışabilir; ancak daha karmaşık görevlerde birden fazla etmen kullanmak çeşitli avantajlar sağlayabilir:

- **Uzmanlaşma**: Her etmen belirli bir görevde uzmanlaşabilir. Tek bir etmenin uzmanlaşmamış olması, her şeyi yapabilen ancak karmaşık bir görevle karşılaştığında ne yapacağı konusunda kafası karışabilen bir etmeniniz olduğu anlamına gelir. Örneğin, kendisine en uygun olmayan bir görevi yerine getirmeye çalışabilir.
- **Ölçeklenebilirlik**: Tek bir etmeni aşırı yüklemek yerine daha fazla etmen ekleyerek sistemleri ölçeklendirmek daha kolaydır.
- **Hata toleransı**: Bir etmen başarısız olursa diğerleri çalışmaya devam edebilir ve böylece sistemin güvenilirliği sağlanır.

Bir kullanıcı için seyahat rezervasyonu yaptığımızı düşünelim. Tek etmenli bir sistemin uçuş bulmaktan otel ve kiralık araç rezervasyonu yapmaya kadar seyahat rezervasyonu sürecinin tüm yönlerini ele alması gerekir. Bunu tek bir etmenle gerçekleştirmek için etmenin tüm bu görevleri yerine getirecek araçlara sahip olması gerekir. Bu durum, bakımı ve ölçeklendirilmesi zor, karmaşık ve monolitik bir sisteme yol açabilir. Öte yandan çok etmenli bir sistemde farklı etmenler uçuş bulma, otel rezervasyonu yapma ve kiralık araç ayarlama konularında uzmanlaşabilir. Böylece sistem daha modüler, bakımı daha kolay ve ölçeklenebilir olur.

Bunu, aile işletmesi olarak yönetilen bir seyahat acentesiyle franchise olarak işletilen bir seyahat acentesini karşılaştırmaya benzetebiliriz. Aile işletmesinde tek bir etmen seyahat rezervasyonu sürecinin tüm yönlerini ele alırken, franchise acentesinde farklı etmenler sürecin farklı yönlerini ele alır.

## Çok Etmenli Tasarım Kalıbını Uygulamanın Yapı Taşları

Çok etmenli tasarım kalıbını uygulamadan önce, bu kalıbı oluşturan yapı taşlarını anlamanız gerekir.

Bunu somutlaştırmak için bir kullanıcıya seyahat rezervasyonu yapma örneğine yeniden bakalım. Bu durumda yapı taşları şunları içerir:

- **Etmenler Arası İletişim**: Uçuş bulma, otel rezervasyonu yapma ve kiralık araç ayarlama etmenlerinin kullanıcının tercihleri ve kısıtlamaları hakkındaki bilgileri paylaşması ve iletişim kurması gerekir. Bu iletişim için kullanılacak protokollere ve yöntemlere karar vermeniz gerekir. Somut olarak bu, otel rezervasyonu yapan etmenin, otelin uçuşla aynı tarihler için rezerve edildiğinden emin olmak üzere uçuş bulma etmeniyle iletişim kurması gerektiği anlamına gelir. Bu da etmenlerin kullanıcının seyahat tarihleri hakkındaki bilgileri paylaşması gerektiği anlamına gelir; yani şu konulara karar vermeniz gerekir: *hangi etmenlerin bilgileri paylaştığına ve bunları nasıl paylaştığına*.
- **Koordinasyon Mekanizmaları**: Kullanıcının tercih ve kısıtlamalarının karşılandığından emin olmak için etmenlerin eylemlerini koordine etmesi gerekir. Kullanıcının tercihi havaalanına yakın bir otel istemesi olabilirken, kısıtlaması kiralık araçların yalnızca havaalanında bulunabilmesi olabilir. Bu, kullanıcının tercih ve kısıtlamalarının karşılandığından emin olmak için otel rezervasyonu yapan etmenin kiralık araç ayarlayan etmenle koordinasyon kurması gerektiği anlamına gelir. Dolayısıyla şu konuya karar vermeniz gerekir: *etmenlerin eylemlerini nasıl koordine ettiğine*.
- **Etmen Mimarisi**: Etmenlerin karar vermek ve kullanıcıyla etkileşimlerinden öğrenmek için bir iç yapıya sahip olması gerekir. Bu, uçuş bulma etmeninin kullanıcıya hangi uçuşları önereceğine karar vermek için bir iç yapıya sahip olması gerektiği anlamına gelir. Dolayısıyla şu konuya karar vermeniz gerekir: *etmenlerin kararları nasıl verdiğine ve kullanıcıyla etkileşimlerinden nasıl öğrendiğine*. Bir etmenin nasıl öğrendiğine ve geliştiğine örnek olarak, uçuş bulma etmeninin kullanıcıya geçmiş tercihlerine göre uçuş önermek için bir makine öğrenmesi modeli kullanması verilebilir.
- **Çok Etmenli Etkileşimleri Görüntüleme**: Birden fazla etmenin birbiriyle nasıl etkileşim kurduğunu görebilmeniz gerekir. Bunun için etmen etkinliklerini ve etkileşimlerini izlemeye yönelik araçlara ve tekniklere ihtiyacınız vardır. Bunlar günlük kaydı ve izleme araçları, görselleştirme araçları ve performans ölçümleri olabilir.
- **Çok Etmenli Kalıplar**: Çok etmenli sistemleri uygulamak için merkezi, merkezi olmayan ve hibrit mimariler gibi farklı kalıplar vardır. Kullanım durumunuza en uygun kalıba karar vermeniz gerekir.
- **Döngüde insan**: Çoğu durumda döngüde bir insan bulunur ve insan müdahalesi istemeleri gereken durumları etmenlere bildirmeniz gerekir. Örneğin, bir kullanıcı etmenlerin önermediği belirli bir otel veya uçuşu isteyebilir ya da uçuş veya otel rezervasyonu yapılmadan önce onay vermesi gerekebilir.

## Çok Etmenli Etkileşimleri Görüntüleme

Birden fazla etmenin birbiriyle nasıl etkileşim kurduğunu görebilmeniz önemlidir. Bu görünürlük, hata ayıklama, optimizasyon ve sistemin genel etkinliğini sağlamak için gereklidir. Bunu sağlamak için etmen etkinliklerini ve etkileşimlerini izlemeye yönelik araçlara ve tekniklere ihtiyacınız vardır. Bunlar günlük kaydı ve izleme araçları, görselleştirme araçları ve performans ölçümleri olabilir.

Örneğin, bir kullanıcı için seyahat rezervasyonu yaparken her etmenin durumunu, kullanıcının tercih ve kısıtlamalarını ve etmenler arasındaki etkileşimleri gösteren bir panonuz olabilir. Bu pano kullanıcının seyahat tarihlerini, uçuş etmeninin önerdiği uçuşları, otel etmeninin önerdiği otelleri ve kiralık araç etmeninin önerdiği araçları gösterebilir. Böylece etmenlerin birbiriyle nasıl etkileşim kurduğunu ve kullanıcının tercih ve kısıtlamalarının karşılanıp karşılanmadığını net bir şekilde görebilirsiniz.

Bu yönlerin her birine daha ayrıntılı bakalım.

- **Günlük Kaydı ve İzleme Araçları**: Bir etmenin gerçekleştirdiği her eylemin kaydının tutulmasını istersiniz. Bir günlük girdisi, eylemi gerçekleştiren etmen, gerçekleştirilen eylem, eylemin gerçekleştirildiği zaman ve sonucu hakkındaki bilgileri depolayabilir. Bu bilgiler daha sonra hata ayıklama, optimizasyon ve daha fazlası için kullanılabilir.

- **Görselleştirme Araçları**: Görselleştirme araçları, etmenler arasındaki etkileşimleri daha sezgisel bir şekilde görmenize yardımcı olabilir. Örneğin, etmenler arasındaki bilgi akışını gösteren bir grafiğiniz olabilir. Bu, sistemdeki darboğazları, verimsizlikleri ve diğer sorunları belirlemenize yardımcı olabilir.

- **Performans Ölçümleri**: Performans ölçümleri, çok etmenli sistemin etkinliğini takip etmenize yardımcı olabilir. Örneğin, bir görevin tamamlanma süresini, birim zamanda tamamlanan görev sayısını ve etmenlerin yaptığı önerilerin doğruluğunu takip edebilirsiniz. Bu bilgiler, iyileştirme alanlarını belirlemenize ve sistemi optimize etmenize yardımcı olabilir.

## Çok Etmenli Kalıplar

Çok etmenli uygulamalar oluşturmak için kullanabileceğimiz bazı somut kalıpları inceleyelim. Değerlendirmeye değer bazı ilginç kalıplar şunlardır:

### Grup sohbeti

Bu kalıp, birden fazla etmenin birbiriyle iletişim kurabildiği bir grup sohbeti uygulaması oluşturmak istediğinizde kullanışlıdır. Bu kalıbın tipik kullanım alanları arasında ekip çalışması, müşteri desteği ve sosyal ağlar bulunur.

Bu kalıpta her etmen grup sohbetindeki bir kullanıcıyı temsil eder ve etmenler arasında bir mesajlaşma protokolü kullanılarak mesaj alışverişi yapılır. Etmenler grup sohbetine mesaj gönderebilir, grup sohbetinden mesaj alabilir ve diğer etmenlerin mesajlarına yanıt verebilir.

Bu kalıp, tüm mesajların merkezi bir sunucu üzerinden yönlendirildiği merkezi bir mimariyle veya mesajların doğrudan alınıp gönderildiği merkezi olmayan bir mimariyle uygulanabilir.

![Grup sohbeti](../../../translated_images/tr/multi-agent-group-chat.ec10f4cde556babd.webp)

### Görev devri

Bu kalıp, birden fazla etmenin görevleri birbirine devredebileceği bir uygulama oluşturmak istediğinizde kullanışlıdır.

Bu kalıbın tipik kullanım alanları arasında müşteri desteği, görev yönetimi ve iş akışı otomasyonu bulunur.

Bu kalıpta her etmen bir görevi veya iş akışındaki bir adımı temsil eder ve etmenler, önceden tanımlanmış kurallara göre görevleri diğer etmenlere devredebilir.

![Görev devri](../../../translated_images/tr/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### İşbirlikçi filtreleme

Bu kalıp, birden fazla etmenin kullanıcılara öneriler sunmak için işbirliği yapabileceği bir uygulama oluşturmak istediğinizde kullanışlıdır.

Birden fazla etmenin işbirliği yapmasının nedeni, her birinin farklı uzmanlıklara sahip olabilmesi ve öneri sürecine farklı şekillerde katkıda bulunabilmesidir.

Bir kullanıcının borsada satın alabileceği en iyi hisse senedi için öneri istediği bir örneği ele alalım.

- **Sektör uzmanı**:. Bir etmen belirli bir sektörde uzman olabilir.
- **Teknik analiz**: Başka bir etmen teknik analiz konusunda uzman olabilir.
- **Temel analiz**: bir başka etmen de temel analiz konusunda uzman olabilir. İşbirliği yaparak kullanıcıya daha kapsamlı bir öneri sunabilirler.

![Öneri](../../../translated_images/tr/multi-agent-filtering.d959cb129dc9f608.webp)

## Senaryo: Para iadesi süreci

Bir müşterinin bir ürün için para iadesi almaya çalıştığı bir senaryoyu ele alalım. Bu sürece epeyce etmen dâhil olabilir; ancak etmenleri bu sürece özel olanlar ve başka süreçlerde de kullanılabilecek genel etmenler olarak ayıralım.

**Para iadesi sürecine özel etmenler**:

Para iadesi sürecinde yer alabilecek bazı etmenler şunlardır:

- **Müşteri etmeni**: Bu etmen müşteriyi temsil eder ve para iadesi sürecini başlatmaktan sorumludur.
- **Satıcı etmeni**: Bu etmen satıcıyı temsil eder ve para iadesini işleme almaktan sorumludur.
- **Ödeme etmeni**: Bu etmen ödeme sürecini temsil eder ve müşterinin ödemesini iade etmekten sorumludur.
- **Çözüm etmeni**: Bu etmen çözüm sürecini temsil eder ve para iadesi sürecinde ortaya çıkan sorunları çözmekten sorumludur.
- **Uyumluluk etmeni**: Bu etmen uyumluluk sürecini temsil eder ve para iadesi sürecinin düzenlemelere ve politikalara uygun olmasını sağlamaktan sorumludur.

**Genel etmenler**:

Bu etmenler işletmenizin diğer bölümlerinde kullanılabilir.

- **Kargo etmeni**: Bu etmen kargo sürecini temsil eder ve ürünü satıcıya geri göndermekten sorumludur. Örneğin, bu etmen hem para iadesi sürecinde hem de satın alınan bir ürünün genel gönderiminde kullanılabilir.
- **Geri bildirim etmeni**: Bu etmen geri bildirim sürecini temsil eder ve müşteriden geri bildirim toplamaktan sorumludur. Geri bildirim yalnızca para iadesi sürecinde değil, herhangi bir zamanda alınabilir.
- **Üst düzeye taşıma etmeni**: Bu etmen üst düzeye taşıma sürecini temsil eder ve sorunları daha üst düzey bir destek birimine iletmekten sorumludur. Bir sorunu üst düzeye taşımanız gereken her süreçte bu tür bir etmeni kullanabilirsiniz.
- **Bildirim etmeni**: Bu etmen bildirim sürecini temsil eder ve para iadesi sürecinin çeşitli aşamalarında müşteriye bildirim göndermekten sorumludur.
- **Analiz etmeni**: Bu etmen analiz sürecini temsil eder ve para iadesi süreciyle ilgili verileri analiz etmekten sorumludur.
- **Denetim etmeni**: Bu etmen denetim sürecini temsil eder ve doğru şekilde yürütüldüğünden emin olmak için para iadesi sürecini denetlemekten sorumludur.
- **Raporlama etmeni**: Bu etmen raporlama sürecini temsil eder ve para iadesi süreciyle ilgili raporlar oluşturmaktan sorumludur.
- **Bilgi etmeni**: Bu etmen bilgi sürecini temsil eder ve para iadesi süreciyle ilgili bilgilerin yer aldığı bir bilgi tabanını güncel tutmaktan sorumludur. Bu etmen hem para iadeleri hem de işletmenizin diğer bölümleri hakkında bilgi sahibi olabilir.
- **Güvenlik etmeni**: Bu etmen güvenlik sürecini temsil eder ve para iadesi sürecinin güvenliğini sağlamaktan sorumludur.
- **Kalite etmeni**: Bu etmen kalite sürecini temsil eder ve para iadesi sürecinin kalitesini sağlamaktan sorumludur.

Yukarıda hem para iadesi sürecine özel hem de işletmenizin diğer bölümlerinde kullanılabilecek genel etmenlerden epeyce söz ettik. Umarız bu, çok etmenli sisteminizde hangi etmenleri kullanacağınıza nasıl karar verebileceğiniz konusunda size fikir verir.

## Ödev

Bir müşteri destek süreci için çok etmenli bir sistem tasarlayın. Sürece dahil olan etmenleri, rollerini ve sorumluluklarını ve birbirleriyle nasıl etkileşim kurduklarını belirleyin. Hem müşteri destek sürecine özgü etmenleri hem de işinizin diğer alanlarında kullanılabilecek genel etmenleri göz önünde bulundurun.

> Aşağıdaki çözümü okumadan önce biraz düşünün; düşündüğünüzden daha fazla etmene ihtiyacınız olabilir.

> İPUCU: Müşteri destek sürecinin farklı aşamalarını düşünün ve ayrıca herhangi bir sistem için gereken etmenleri de göz önünde bulundurun.

## Çözüm

[Çözüm](./solution/solution.md)

## Bilgi kontrolleri

### Soru 1

Hangi senaryo çok etmenli bir sistem için en uygun seçenektir?

- [ ] A1: Bir destek botu, tek bir bilgi bankası ve az sayıda araç kullanarak sık sorulan soruları yanıtlar.
- [ ] A2: Bir geri ödeme iş akışında, her biri kendi araçlarına sahip ayrı dolandırıcılık, ödeme ve uyumluluk rolleri gerekir ve sonuçlarının koordine edilmesi gerekir.
- [ ] A3: Aynı basit sınıflandırma isteği saatte binlerce kez gelir.

### Soru 2

Tek bir etmen genellikle hangi durumda daha iyi bir seçimdir?

- [ ] A1: Görev, uzmanlar arasında devir yapılmasına gerek kalmadan tek bir talimat ve araç kümesiyle yerine getirilebilir.
- [ ] A2: Etmenin birden fazla araca erişimi vardır.
- [ ] A3: İş akışı, farklı izinlere ve bağımsız denetim kayıtlarına sahip ayrı roller gerektirir.

[Çözüm testi](./solution/solution-quiz.md)

## Özet

Bu derste, çok etmenli tasarım örüntüsünü ele aldık; çok etmenli sistemlerin uygun olduğu senaryoları, tek bir etmen yerine çok etmenli sistemler kullanmanın avantajlarını, çok etmenli tasarım örüntüsünü uygulamanın yapı taşlarını ve birden fazla etmenin birbirleriyle nasıl etkileşim kurduğunu nasıl görünür kılabileceğinizi inceledik.

### Çok Etmenli Tasarım Örüntüsü Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrencilerle tanışmak, danışma saatlerine katılmak ve yapay zekâ etmenleriyle ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord'a](https://discord.com/invite/ATgtXmAS5D) katılın.

## Ek kaynaklar

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework belgeleri</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Etmen tabanlı tasarım örüntüleri</a>


## Önceki Ders

[Planlama Tasarımı](../07-planning-design/README.md)

## Sonraki Ders

[Yapay Zekâ Etmenlerinde Üstbiliş](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->