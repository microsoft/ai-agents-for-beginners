[![Çoklu Ajan Tasarımı](../../../translated_images/tr/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Bu dersin videosunu görüntülemek için yukarıdaki resme tıklayın)_

# Çoklu ajan tasarım kalıpları

Birden fazla ajan içeren bir proje üzerinde çalışmaya başlar başlamaz, çoklu ajan tasarım kalıbını göz önünde bulundurmanız gerekir. Ancak çoklu ajanlara ne zaman geçmeniz gerektiği ve avantajlarının neler olduğu hemen açık olmayabilir.

## Giriş

[Çoklu ajan not defteri](./code_samples/08-python-agent-framework.ipynb), tüm ajanlar için tek bir Foundry dağıtımı kullanır. [Kurs kurulumunu](../00-course-setup/README.md#verify-your-setup) tamamlayın; bu not defteri için Bing bağlantısı gerekmez.

Bu derste aşağıdaki soruları yanıtlamayı amaçlıyoruz:

- Çoklu ajanlar hangi senaryolarda kullanılabilir?
- Birden fazla görevi yerine getiren tek bir ajan yerine çoklu ajanları kullanmanın avantajları nelerdir?
- Çoklu ajan tasarım kalıbını uygulamanın yapı taşları nelerdir?
- Birden fazla ajanın birbiriyle nasıl etkileşim kurduğunu nasıl görebiliriz?

## Öğrenme Hedefleri

Bu dersten sonra şunları yapabilmelisiniz:

- Çoklu ajanların kullanılabileceği senaryoları belirlemek
- Tek bir ajan yerine çoklu ajanlar kullanmanın avantajlarını kavramak.
- Çoklu ajan tasarım kalıbını uygulamanın yapı taşlarını anlamak.

Büyük resim nedir?

*Çoklu ajanlar, birden fazla ajanın ortak bir hedefe ulaşmak için birlikte çalışmasını sağlayan bir tasarım kalıbıdır*.

Bu kalıp; robotik, otonom sistemler ve dağıtık bilgi işlem de dahil olmak üzere çeşitli alanlarda yaygın olarak kullanılır.

## Çoklu Ajanların Kullanılabileceği Senaryolar

Peki, çoklu ajanların kullanımı hangi senaryolarda uygundur? Yanıt şu: Birden fazla ajan kullanmanın yararlı olduğu birçok senaryo vardır; özellikle aşağıdaki durumlarda:

- **Büyük iş yükleri**: Büyük iş yükleri daha küçük görevlere bölünebilir ve farklı ajanlara atanabilir. Böylece paralel işlem yapılması ve işlerin daha hızlı tamamlanması sağlanır. Büyük bir veri işleme görevi buna örnek verilebilir.
- **Karmaşık görevler**: Büyük iş yükleri gibi karmaşık görevler de daha küçük alt görevlere ayrılabilir ve her biri görevin belirli bir alanında uzmanlaşmış farklı ajanlara atanabilir. Farklı ajanların navigasyonu, engel algılamayı ve diğer araçlarla iletişimi yönettiği otonom araçlar buna iyi bir örnektir.
- **Çeşitli uzmanlıklar**: Farklı ajanlar çeşitli uzmanlıklara sahip olabilir ve bir görevin farklı yönlerini tek bir ajandan daha etkili şekilde ele alabilir. Sağlık hizmetleri buna iyi bir örnektir; ajanlar tanı süreçlerini, tedavi planlarını ve hasta takibini yönetebilir.

## Tek Bir Ajan Yerine Çoklu Ajanları Kullanmanın Avantajları

Tek ajanlı bir sistem basit görevlerde iyi çalışabilir, ancak daha karmaşık görevlerde birden fazla ajan kullanmak çeşitli avantajlar sağlayabilir:

- **Uzmanlaşma**: Her ajan belirli bir görev için uzmanlaşabilir. Tek bir ajanın uzmanlaşmamış olması, her şeyi yapabilen ancak karmaşık bir görevle karşılaştığında ne yapacağı konusunda kafası karışabilen bir ajana sahip olduğunuz anlamına gelir. Örneğin, en uygun olmadığı bir görevi yerine getirmeye kalkışabilir.
- **Ölçeklenebilirlik**: Tek bir ajana aşırı yük bindirmek yerine daha fazla ajan ekleyerek sistemleri ölçeklendirmek daha kolaydır.
- **Hata Toleransı**: Bir ajan başarısız olursa diğerleri çalışmaya devam edebilir ve sistemin güvenilirliğini sağlayabilir.

Bir kullanıcı için seyahat rezervasyonu yapma örneğini ele alalım. Tek ajanlı bir sistemin, uçuş bulmaktan otel ve kiralık araç rezervasyonlarına kadar seyahat rezervasyonu sürecinin tüm yönlerini ele alması gerekir. Bunu tek bir ajanla gerçekleştirmek için ajanın tüm bu görevleri yerine getirecek araçlara sahip olması gerekir. Bu da bakımı ve ölçeklendirilmesi zor, karmaşık ve yekpare bir sisteme yol açabilir. Öte yandan, çoklu ajanlı bir sistemde uçuş bulma, otel rezervasyonu ve kiralık araç rezervasyonu konularında uzmanlaşmış farklı ajanlar bulunabilir. Bu, sistemi daha modüler, bakımı daha kolay ve ölçeklenebilir hale getirir.

Bunu, aile işletmesi olarak yürütülen bir seyahat acentesi ile franchise olarak işletilen bir seyahat acentesini karşılaştırmaya benzetebiliriz. Aile işletmesi olan acentede tek bir ajan seyahat rezervasyonu sürecinin tüm yönlerini ele alırken, franchise acentede farklı ajanlar bu sürecin farklı yönlerini ele alır.

## Çoklu Ajan Tasarım Kalıbını Uygulamanın Yapı Taşları

Çoklu ajan tasarım kalıbını uygulamadan önce, bu kalıbı oluşturan yapı taşlarını anlamanız gerekir.

Bunu daha somut hale getirmek için yine bir kullanıcı adına seyahat rezervasyonu yapma örneğine bakalım. Bu durumda yapı taşları şunları içerir:

- **Ajanlar Arası İletişim**: Uçuş bulma, otel rezervasyonu ve kiralık araç rezervasyonu yapan ajanların, kullanıcının tercihleri ve kısıtlamaları hakkında iletişim kurup bilgi paylaşması gerekir. Bu iletişimin protokollerine ve yöntemlerine karar vermeniz gerekir. Somut olarak bu, uçuş bulma ajanının uçuşla aynı tarihler için otel rezervasyonu yapılmasını sağlamak üzere otel rezervasyonu ajanıyla iletişim kurması gerektiği anlamına gelir. Dolayısıyla ajanların kullanıcının seyahat tarihleriyle ilgili bilgileri paylaşması gerekir; yani *hangi ajanların hangi bilgileri, nasıl paylaşacağına* karar vermeniz gerekir.
- **Koordinasyon Mekanizmaları**: Kullanıcının tercih ve kısıtlamalarının karşılanmasını sağlamak için ajanların eylemlerini koordine etmesi gerekir. Kullanıcı tercihi havaalanına yakın bir otel istemesi olabilirken, kısıtlama kiralık araçların yalnızca havaalanında bulunabilmesi olabilir. Bu, kullanıcının tercih ve kısıtlamalarının karşılanmasını sağlamak için otel rezervasyonu ajanının kiralık araç rezervasyonu ajanıyla koordinasyon kurması gerektiği anlamına gelir. Dolayısıyla *ajanların eylemlerini nasıl koordine edeceğine* karar vermeniz gerekir.
- **Ajan Mimarisi**: Ajanların karar vermek ve kullanıcıyla etkileşimlerinden öğrenmek için gereken iç yapıya sahip olması gerekir. Bu, uçuş bulma ajanının kullanıcıya hangi uçuşları önereceğine karar vermek için gereken iç yapıya sahip olması anlamına gelir. Dolayısıyla *ajanların nasıl karar verdiğine ve kullanıcıyla etkileşimlerinden nasıl öğrendiğine* karar vermeniz gerekir. Bir ajanın nasıl öğrendiğine ve geliştiğine örnek olarak, uçuş bulma ajanının kullanıcının geçmiş tercihlerini temel alarak uçuş önermek için bir makine öğrenmesi modeli kullanması verilebilir.
- **Çoklu Ajan Etkileşimlerini Görünür Kılma**: Birden fazla ajanın birbiriyle nasıl etkileşim kurduğunu görebilmeniz gerekir. Bunun için ajan etkinliklerini ve etkileşimlerini izlemeye yönelik araç ve tekniklere ihtiyacınız vardır. Bunlar günlük kaydı ve izleme araçları, görselleştirme araçları ve performans ölçümleri olabilir.
- **Çoklu Ajan Kalıpları**: Merkezi, merkezi olmayan ve hibrit mimariler gibi çoklu ajan sistemlerini uygulamak için farklı kalıplar vardır. Kullanım durumunuza en uygun kalıba karar vermeniz gerekir.
- **Döngüde İnsan**: Çoğu durumda döngüde bir insan bulunur ve ajanlara ne zaman insan müdahalesi isteyeceklerini belirtmeniz gerekir. Örneğin, kullanıcı ajanların önermediği belirli bir oteli veya uçuşu isteyebilir ya da uçuş veya otel rezervasyonu yapılmadan önce onay verebilir.

## Çoklu Ajan Etkileşimlerini Görünür Kılma

Birden fazla ajanın birbiriyle nasıl etkileşim kurduğunu görebilmeniz önemlidir. Bu görünürlük; hata ayıklama, optimizasyon ve genel sistem etkinliğinin sağlanması açısından kritik öneme sahiptir. Bunu başarmak için ajan etkinliklerini ve etkileşimlerini izlemeye yönelik araç ve tekniklere ihtiyacınız vardır. Bunlar günlük kaydı ve izleme araçları, görselleştirme araçları ve performans ölçümleri olabilir.

Örneğin, kullanıcı için seyahat rezervasyonu yapılması durumunda her ajanın durumunu, kullanıcının tercih ve kısıtlamalarını ve ajanlar arasındaki etkileşimleri gösteren bir panonuz olabilir. Bu pano kullanıcının seyahat tarihlerini, uçuş ajanının önerdiği uçuşları, otel ajanının önerdiği otelleri ve kiralık araç ajanının önerdiği araçları gösterebilir. Böylece ajanların birbiriyle nasıl etkileşim kurduğunu ve kullanıcının tercih ve kısıtlamalarının karşılanıp karşılanmadığını net bir şekilde görebilirsiniz.

Bu yönlerin her birine daha ayrıntılı bakalım.

- **Günlük Kaydı ve İzleme Araçları**: Bir ajanın gerçekleştirdiği her eylemin günlüğe kaydedilmesini istersiniz. Bir günlük girdisi, eylemi gerçekleştiren ajan, gerçekleştirilen eylem, eylemin gerçekleştirildiği zaman ve eylemin sonucu hakkındaki bilgileri saklayabilir. Bu bilgiler daha sonra hata ayıklama, optimizasyon ve daha fazlası için kullanılabilir.

- **Görselleştirme Araçları**: Görselleştirme araçları, ajanlar arasındaki etkileşimleri daha sezgisel bir şekilde görmenize yardımcı olabilir. Örneğin, ajanlar arasındaki bilgi akışını gösteren bir grafiğiniz olabilir. Bu, sistemdeki darboğazları, verimsizlikleri ve diğer sorunları belirlemenize yardımcı olabilir.

- **Performans Ölçümleri**: Performans ölçümleri, çoklu ajan sisteminin etkinliğini izlemenize yardımcı olabilir. Örneğin, bir görevin tamamlanma süresini, birim zaman başına tamamlanan görev sayısını ve ajanların önerilerinin doğruluğunu izleyebilirsiniz. Bu bilgiler, iyileştirilmesi gereken alanları belirlemenize ve sistemi optimize etmenize yardımcı olabilir.

## Çoklu Ajan Kalıpları

Çoklu ajan uygulamaları oluşturmak için kullanabileceğimiz somut kalıpları inceleyelim. Göz önünde bulundurmaya değer bazı ilginç kalıplar şunlardır:

### Grup sohbeti

Bu kalıp, birden fazla ajanın birbiriyle iletişim kurabildiği bir grup sohbeti uygulaması oluşturmak istediğinizde kullanışlıdır. Bu kalıbın tipik kullanım alanları arasında ekip iş birliği, müşteri desteği ve sosyal ağlar bulunur.

Bu kalıpta her ajan, grup sohbetindeki bir kullanıcıyı temsil eder ve ajanlar arasında mesajlaşma protokolü kullanılarak mesaj alışverişi yapılır. Ajanlar grup sohbetine mesaj gönderebilir, grup sohbetinden mesaj alabilir ve diğer ajanların mesajlarına yanıt verebilir.

Bu kalıp, tüm mesajların merkezi bir sunucu üzerinden yönlendirildiği merkezi bir mimariyle veya mesajların doğrudan alınıp verildiği merkezi olmayan bir mimariyle uygulanabilir.

![Grup sohbeti](../../../translated_images/tr/multi-agent-group-chat.ec10f4cde556babd.webp)

### Görev devri

Bu kalıp, birden fazla ajanın görevleri birbirine devredebildiği bir uygulama oluşturmak istediğinizde kullanışlıdır.

Bu kalıbın tipik kullanım alanları arasında müşteri desteği, görev yönetimi ve iş akışı otomasyonu bulunur.

Bu kalıpta her ajan, bir iş akışındaki görevi veya adımı temsil eder ve ajanlar, önceden tanımlanmış kurallara göre görevleri diğer ajanlara devredebilir.

![Görev devri](../../../translated_images/tr/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### İşbirlikçi filtreleme

Bu kalıp, birden fazla ajanın kullanıcılara öneriler sunmak için iş birliği yapabildiği bir uygulama oluşturmak istediğinizde kullanışlıdır.

Birden fazla ajanın iş birliği yapmasının nedeni, her ajanın farklı bir uzmanlığa sahip olabilmesi ve öneri sürecine farklı şekillerde katkıda bulunabilmesidir.

Borsada satın alınabilecek en iyi hisse senedi hakkında öneri isteyen bir kullanıcının olduğu bir örneği ele alalım.

- **Sektör uzmanı**:. Bir ajan belirli bir sektörde uzman olabilir.
- **Teknik analiz**: Başka bir ajan teknik analiz uzmanı olabilir.
- **Temel analiz**: Bir diğer ajan da temel analiz uzmanı olabilir. Bu ajanlar iş birliği yaparak kullanıcıya daha kapsamlı bir öneri sunabilir.

![Öneri](../../../translated_images/tr/multi-agent-filtering.d959cb129dc9f608.webp)

## Senaryo: Para iadesi süreci

Bir müşterinin bir ürün için para iadesi almaya çalıştığı bir senaryoyu düşünün. Bu süreçte epeyce ajan yer alabilir; ancak bunları bu sürece özgü ajanlar ve diğer süreçlerde kullanılabilecek genel ajanlar olarak ikiye ayıralım.

**Para iadesi sürecine özgü ajanlar**:

Para iadesi sürecinde yer alabilecek bazı ajanlar şunlardır:

- **Müşteri ajanı**: Bu ajan müşteriyi temsil eder ve para iadesi sürecini başlatmaktan sorumludur.
- **Satıcı ajanı**: Bu ajan satıcıyı temsil eder ve para iadesini işleme almaktan sorumludur.
- **Ödeme ajanı**: Bu ajan ödeme sürecini temsil eder ve müşterinin ödemesini iade etmekten sorumludur.
- **Çözüm ajanı**: Bu ajan çözüm sürecini temsil eder ve para iadesi sürecinde ortaya çıkan sorunları çözmekten sorumludur.
- **Uyumluluk ajanı**: Bu ajan uyumluluk sürecini temsil eder ve para iadesi sürecinin düzenlemelere ve politikalara uygun olmasını sağlamaktan sorumludur.

**Genel ajanlar**:

Bu ajanlar işletmenizin diğer bölümleri tarafından kullanılabilir.

- **Gönderim ajanı**: Bu ajan gönderim sürecini temsil eder ve ürünü satıcıya geri göndermekten sorumludur. Bu ajan hem para iadesi sürecinde hem de örneğin satın alma yoluyla ürün gönderimi gibi genel gönderim işlemlerinde kullanılabilir.
- **Geri bildirim ajanı**: Bu ajan geri bildirim sürecini temsil eder ve müşteriden geri bildirim toplamaktan sorumludur. Geri bildirim yalnızca para iadesi sürecinde değil, herhangi bir zamanda alınabilir.
- **Üst makama iletme ajanı**: Bu ajan üst makama iletme sürecini temsil eder ve sorunları daha üst düzey bir desteğe iletmekten sorumludur. Bir sorunu üst makama iletmeniz gereken her süreçte bu tür bir ajanı kullanabilirsiniz.
- **Bildirim ajanı**: Bu ajan bildirim sürecini temsil eder ve para iadesi sürecinin çeşitli aşamalarında müşteriye bildirim göndermekten sorumludur.
- **Analiz ajanı**: Bu ajan analiz sürecini temsil eder ve para iadesi süreciyle ilgili verileri analiz etmekten sorumludur.
- **Denetim ajanı**: Bu ajan denetim sürecini temsil eder ve para iadesi sürecinin doğru şekilde yürütüldüğünden emin olmak için süreci denetlemekten sorumludur.
- **Raporlama ajanı**: Bu ajan raporlama sürecini temsil eder ve para iadesi süreciyle ilgili raporlar oluşturmaktan sorumludur.
- **Bilgi ajanı**: Bu ajan bilgi sürecini temsil eder ve para iadesi süreciyle ilgili bilgilerin yer aldığı bir bilgi tabanını sürdürmekten sorumludur. Bu ajan hem para iadeleri hem de işletmenizin diğer bölümleri hakkında bilgi sahibi olabilir.
- **Güvenlik ajanı**: Bu ajan güvenlik sürecini temsil eder ve para iadesi sürecinin güvenliğini sağlamaktan sorumludur.
- **Kalite ajanı**: Bu ajan kalite sürecini temsil eder ve para iadesi sürecinin kalitesini sağlamaktan sorumludur.

Daha önce, hem para iadesi sürecine özgü hem de işletmenizin diğer bölümlerinde kullanılabilecek genel ajanlar olmak üzere epeyce ajan sıraladık. Umarız bu, çoklu ajan sisteminizde hangi ajanları kullanacağınıza nasıl karar verebileceğiniz konusunda size fikir vermiştir.

## Ödev

Bir müşteri destek süreci için çoklu ajan sistemi tasarlayın. Sürece dahil olan ajanları, rollerini ve sorumluluklarını, ayrıca birbirleriyle nasıl etkileşim kurduklarını belirleyin. Hem müşteri destek sürecine özgü ajanları hem de işletmenizin diğer bölümlerinde kullanılabilecek genel ajanları göz önünde bulundurun.

> Aşağıdaki çözümü okumadan önce biraz düşünün; düşündüğünüzden daha fazla ajana ihtiyacınız olabilir.

> İPUCU: Müşteri destek sürecinin farklı aşamalarını düşünün ve ayrıca herhangi bir sistem için gereken ajanları da göz önünde bulundurun.

## Çözüm

[Çözüm](./solution/solution.md)

## Bilgi kontrolü

### Soru 1

Hangi senaryo çoklu ajan sistemi için en uygun seçenektir?

- [ ] A1: Bir destek botu, tek bir bilgi tabanını ve az sayıda aracı kullanarak sık sorulan soruları yanıtlar.
- [ ] A2: Bir geri ödeme iş akışında ayrı dolandırıcılık, ödeme ve uyumluluk rolleri gerekir; her rolün kendine ait araçları vardır ve sonuçlarının koordine edilmesi gerekir.
- [ ] A3: Aynı basit sınıflandırma isteği saatte binlerce kez gelir.

### Soru 2

Tek bir ajan genellikle hangi durumda daha iyi bir seçimdir?

- [ ] A1: Görev, uzmanlar arasında devir gerekmeksizin tek bir talimat ve araç kümesiyle yerine getirilebilir.
- [ ] A2: Ajan birden fazla araca erişebilir.
- [ ] A3: İş akışı, farklı izinlere ve bağımsız denetim izlerine sahip ayrı roller gerektirir.

[Çözüm testi](./solution/solution-quiz.md)

## Özet

Bu derste, çoklu ajan tasarım kalıbını ele aldık; çoklu ajanların uygun olduğu senaryoları, tek bir ajan yerine çoklu ajan kullanmanın avantajlarını, çoklu ajan tasarım kalıbını uygulamanın yapı taşlarını ve birden fazla ajanın birbiriyle nasıl etkileşim kurduğunu görünür kılma yöntemlerini inceledik.

### Çoklu Ajan Tasarım Kalıbı Hakkında Daha Fazla Sorunuz mu Var?

Diğer katılımcılarla tanışmak, danışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) sunucusuna katılın.

## Ek kaynaklar

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework belgeleri</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Ajan tabanlı tasarım kalıpları</a>


## Önceki Ders

[Planlama Tasarımı](../07-planning-design/README.md)

## Sonraki Ders

[Yapay Zekâ Ajanlarında Üstbiliş](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->