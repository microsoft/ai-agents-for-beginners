# Yapay Zekâ Ajanları için Bellek 
[![Ajan Belleği](../../../translated_images/tr/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Yapay zekâ ajanları oluşturmanın benzersiz faydaları ele alınırken genellikle iki özellikten söz edilir: görevleri tamamlamak için araçları çağırabilme ve zamanla gelişebilme. Kullanıcılarımıza daha iyi deneyimler sunabilen, kendini geliştiren ajanlar oluşturmanın temelinde bellek yatar.

Bu derste yapay zekâ ajanları için belleğin ne olduğuna, onu nasıl yönetebileceğimize ve uygulamalarımızın yararına nasıl kullanabileceğimize bakacağız.

## Giriş

Bu derste şunlar ele alınacaktır:

• **Yapay Zekâ Ajanı Belleğini Anlamak**: Belleğin ne olduğu ve ajanlar için neden vazgeçilmez olduğu.

• **Belleği Uygulama ve Depolama**: Yapay zekâ ajanlarınıza bellek özellikleri eklemek için kısa süreli ve uzun süreli belleğe odaklanan pratik yöntemler.

• **Yapay Zekâ Ajanlarının Kendini Geliştirmesini Sağlama**: Belleğin, ajanların geçmiş etkileşimlerden öğrenip zamanla gelişmesini nasıl sağladığı.

## Kullanılabilir Uygulamalar

Bu derste iki kapsamlı not defteri öğreticisi yer alıyor:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Microsoft Agent Framework ile Mem0 ve Azure AI Search kullanarak bellek uygular

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Cognee kullanarak yapılandırılmış bellek uygular; eklemelerle desteklenen bir bilgi grafiğini otomatik olarak oluşturur, grafiği görselleştirir ve akıllı bilgi erişimi sağlar

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

• **Yapay zekâ ajanı belleğinin farklı türlerini ayırt etmek**, çalışma, kısa süreli ve uzun süreli belleğin yanı sıra persona ve epizodik bellek gibi özel türler de dahil olmak üzere.

• **Yapay zekâ ajanları için kısa süreli ve uzun süreli belleği uygulamak ve yönetmek** Microsoft Agent Framework'ü kullanarak Mem0, Cognee ve Whiteboard belleği gibi araçlardan yararlanmak ve Azure AI Search ile tümleştirmek.

• **Kendini geliştiren yapay zekâ ajanlarının ardındaki ilkeleri anlamak** ve güçlü bellek yönetimi sistemlerinin sürekli öğrenmeye ve uyum sağlamaya nasıl katkıda bulunduğunu kavramak.

## Yapay Zekâ Ajanı Belleğini Anlamak

Özünde, **yapay zekâ ajanları için bellek, bilgileri saklamalarını ve gerektiğinde hatırlamalarını sağlayan mekanizmaları ifade eder**. Bu bilgiler; bir konuşmanın belirli ayrıntıları, kullanıcı tercihleri, geçmiş eylemler ve hatta öğrenilmiş örüntüler olabilir.

Bellek olmadan yapay zekâ uygulamaları çoğunlukla durumsuzdur; yani her etkileşim en baştan başlar. Bu da ajanın önceki bağlamı veya tercihleri "unutmasıyla" tekrarlayan ve can sıkıcı bir kullanıcı deneyimine yol açar.

### Bellek Neden Önemlidir?

bir ajanın zekâsı, geçmiş bilgileri hatırlama ve kullanma becerisiyle yakından ilişkilidir. Bellek, ajanların şu özelliklere sahip olmasını sağlar:

• **Yansıtıcı**: Geçmiş eylemlerden ve sonuçlardan öğrenme.

• **Etkileşimli**: Devam eden bir konuşmanın bağlamını koruma.

• **Proaktif ve Tepkisel**: İhtiyaçları öngörme veya geçmiş verilere dayanarak uygun şekilde yanıt verme.

• **Özerk**: Depolanan bilgiden yararlanarak daha bağımsız çalışma.

Bellek uygulamanın amacı, ajanları daha **güvenilir ve yetkin**.

### Bellek Türleri

#### Çalışma Belleği

Bunu, bir ajanın tek bir devam eden görev veya düşünce süreci sırasında kullandığı karalama kâğıdı gibi düşünebilirsiniz. Bir sonraki adımı hesaplamak için gereken anlık bilgileri tutar.

Yapay zekâ ajanlarında çalışma belleği, sohbet geçmişi uzun veya kısaltılmış olsa bile konuşmadaki en ilgili bilgileri çoğunlukla yakalar. Gereksinimler, öneriler, kararlar ve eylemler gibi temel unsurları çıkarmaya odaklanır.

**Çalışma Belleği Örneği**

Bir seyahat rezervasyonu yapan ajanın çalışma belleği, kullanıcının "Paris'e bir gezi ayırtmak istiyorum" gibi mevcut isteğini içerebilir. Bu özel gereksinim, mevcut etkileşimi yönlendirmek için ajanın anlık bağlamında tutulur.

#### Kısa Süreli Bellek

Bu bellek türü, bilgileri tek bir konuşma veya oturum süresince saklar. Mevcut sohbetin bağlamını tutar ve ajanın diyalogdaki önceki mesajlara başvurmasını sağlar.

Şu [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK örneklerinde bu, `AgentSession`, şu kullanılarak oluşturulan `agent.create_session()`. Oturum, çerçevenin yerleşik kısa süreli belleğidir: aynı oturum yeniden kullanıldığında konuşma bağlamını kullanılabilir durumda tutar; ancak oturum sona erdiğinde veya uygulama yeniden başlatıldığında bu bağlam kalıcı olmaz. Oturumlar arasında korunması gereken bilgiler ve tercihler için genellikle bir veritabanı, vektör dizini veya başka bir kalıcı depolama alanı aracılığıyla uzun süreli bellek kullanın.

**Kısa Süreli Bellek Örneği**

Bir kullanıcı "Paris'e uçak bileti ne kadar tutar?" diye sorup ardından "Peki oradaki konaklama?" diye devam ederse kısa süreli bellek, aynı konuşma içinde ajanın "oradaki" ifadesinin "Paris" anlamına geldiğini bilmesini sağlar.

#### Uzun Süreli Bellek

Bu, birden çok konuşma veya oturum boyunca kalıcı olan bilgilerdir. Ajanların kullanıcı tercihlerini, geçmiş etkileşimleri veya genel bilgileri uzun süre hatırlamasını sağlar. Kişiselleştirme açısından önemlidir.

**Uzun Süreli Bellek Örneği**

Uzun süreli bellekte "Ben kayak yapmayı ve açık hava etkinliklerini sever, dağ manzaralı yerlerde kahve içmekten hoşlanır ve geçmişteki bir sakatlık nedeniyle zor kayak pistlerinden kaçınmak ister" bilgisi saklanabilir. Önceki etkileşimlerden öğrenilen bu bilgi, gelecekteki seyahat planlama oturumlarındaki önerileri etkileyerek bunları son derece kişiselleştirir.

#### Persona Belleği

Bu özel bellek türü, ajanın tutarlı bir "kişilik" veya "persona" geliştirmesine yardımcı olur. Ajanın kendisi ya da üstlendiği rol hakkındaki ayrıntıları hatırlamasını sağlayarak etkileşimleri daha akıcı ve odaklı hâle getirir.

**Persona Belleği Örneği**
Seyahat ajanı "uzman bir kayak planlayıcısı" olacak şekilde tasarlanmışsa persona belleği bu rolü pekiştirerek yanıtlarının bir uzmanın üslubuna ve bilgisine uygun olmasını sağlayabilir.

#### İş Akışı/Epizodik Bellek

Bu bellek, başarılar ve başarısızlıklar da dahil olmak üzere ajanın karmaşık bir görev sırasında izlediği adımların sırasını saklar. Öğrenmek için belirli "olayları" veya geçmiş deneyimleri hatırlamaya benzer.

**Epizodik Bellek Örneği**

Ajan belirli bir uçuşu ayırtmaya çalışıp uçuşun müsait olmaması nedeniyle başarısız olursa epizodik bellek bu başarısızlığı kaydedebilir. Böylece ajan sonraki denemesinde alternatif uçuşları deneyebilir veya kullanıcıyı sorun hakkında daha bilinçli bir şekilde bilgilendirebilir.

#### Varlık Belleği

Bu yaklaşım, belirli varlıkları (kişiler, yerler veya nesneler gibi) ve konuşmalardaki olayları çıkarmayı ve hatırlamayı içerir. Ajanın ele alınan temel unsurları yapılandırılmış biçimde anlamasını sağlar.

**Varlık Belleği Örneği**

Geçmiş bir geziyle ilgili konuşmadan ajan "Paris", "Eyfel Kulesi" ve "Le Chat Noir restoranında akşam yemeği" ifadelerini varlık olarak çıkarabilir. Gelecekteki bir etkileşimde "Le Chat Noir" adını hatırlayıp orada yeni bir rezervasyon yapmayı önerebilir.

#### Yapılandırılmış RAG (Bilgi Eriştirmeyle Artırılmış Üretim)

RAG daha geniş kapsamlı bir teknik olsa da "Yapılandırılmış RAG" güçlü bir bellek teknolojisi olarak öne çıkar. Çeşitli kaynaklardan yoğun ve yapılandırılmış bilgiler çıkarır (konuşmalar, e-postalar, görseller) ve yanıtların kesinliğini, hatırlama başarısını ve hızını artırmak için bunlardan yararlanır. Yalnızca anlamsal benzerliğe dayanan klasik RAG'den farklı olarak Yapılandırılmış RAG, bilgilerin doğasında bulunan yapıyla çalışır.

**Yapılandırılmış RAG Örneği**

Yapılandırılmış RAG, yalnızca anahtar sözcükleri eşleştirmek yerine bir e-postadaki uçuş ayrıntılarını ayrıştırabilir (varış noktası, tarih, saat, hava yolu) ve bunları yapılandırılmış biçimde saklayabilir. Böylece "Salı günü Paris'e hangi uçuşu ayırtmıştım?" gibi kesin sorgular sorulabilir.

## Belleği Uygulama ve Depolama

Yapay zekâ ajanları için bellek uygulamak, sistematik bir **bellek yönetimi**, sürecini içerir; bu süreç bilgileri oluşturma, depolama, getirme, tümleştirme, güncelleme ve hatta "unutma" işlemlerini kapsar (ya da silmeyi) içerir. Bilgilerin getirilmesi özellikle kritik bir unsurdur.

### Özel Bellek Araçları

#### Mem0

Ajan belleğini depolayıp yönetmenin bir yolu Mem0 gibi özel araçlar kullanmaktır. Mem0, kalıcı bir bellek katmanı olarak çalışır; ajanların ilgili etkileşimleri hatırlamasına, kullanıcı tercihlerini ve olgusal bağlamı saklamasına ve zaman içinde başarılarından ve başarısızlıklarından öğrenmesine olanak tanır. Buradaki fikir, durumsuz ajanları durum bilgisi olan ajanlara dönüştürmektir.

Bu, **iki aşamalı bir bellek işlem hattı: çıkarma ve güncelleme**. aracılığıyla çalışır. Öncelikle ajanın iş parçacığına eklenen mesajlar, bir Büyük Dil Modeli kullanan Mem0 hizmetine gönderilir (BDM) bu model sohbet geçmişini özetleyip yeni anıları çıkarır. Ardından BDM destekli bir güncelleme aşaması, bu anıların eklenip eklenmeyeceğine, değiştirilip değiştirilmeyeceğine veya silinip silinmeyeceğine karar verir ve bunları vektör, grafik ve anahtar-değer veritabanlarını içerebilen karma bir veri deposunda saklar. Bu sistem çeşitli bellek türlerini de destekler ve varlıklar arasındaki ilişkileri yönetmek için grafik belleği kullanabilir.

#### Cognee

Diğer bir güçlü yaklaşım ise **Cognee**, kullanmaktır. Cognee, yapılandırılmış ve yapılandırılmamış verileri, eklemelerle desteklenen ve sorgulanabilir bilgi grafiklerine dönüştüren, yapay zekâ ajanlarına yönelik açık kaynaklı bir anlamsal bellek sistemidir. Cognee, **çift depo mimarisi** sağlayarak vektör benzerliği aramasını grafik ilişkileriyle birleştirir. Böylece ajanlar yalnızca hangi bilgilerin benzer olduğunu değil, kavramların birbiriyle nasıl ilişkili olduğunu da anlayabilir.

Özellikle başarılı olduğu alan **karma bilgi erişimidir** ; vektör benzerliğini, grafik yapısını ve BDM akıl yürütmesini bir araya getirerek ham parça aramasından grafik farkındalıklı soru yanıtlamaya kadar çeşitli işlemleri destekler. Sistem, **canlı bir belleği** korur. Bu bellek, tek bir bağlantılı grafik olarak sorgulanabilir kalırken gelişip büyür; hem kısa süreli oturum bağlamını hem de uzun süreli kalıcı belleği destekler.

Cognee not defteri öğreticisi ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) çeşitli veri kaynaklarını içe aktarma, bilgi grafiğini görselleştirme ve belirli ajan ihtiyaçlarına göre uyarlanmış farklı arama stratejileriyle sorgulama konusunda pratik örnekler sunarak bu birleşik bellek katmanının nasıl oluşturulacağını gösterir.

### RAG ile Bellek Depolama

Mem0 gibi özel bellek araçlarının yanı sıra, bellekleri depolamak ve getirmek için arka uç olarak **Azure AI Search gibi güçlü arama hizmetlerinden**, özellikle yapılandırılmış RAG için yararlanabilirsiniz.

Bu sayede ajanın yanıtlarını kendi verilerinizle temellendirerek daha ilgili ve doğru yanıtlar alabilirsiniz. Azure AI Search; kullanıcıya özel seyahat anılarını, ürün kataloglarını veya başka herhangi bir alana özgü bilgiyi depolamak için kullanılabilir.

Azure AI Search, **Yapılandırılmış RAG**, gibi özellikleri destekler. Bu özellik, konuşma geçmişleri, e-postalar ve hatta görseller gibi büyük veri kümelerinden yoğun ve yapılandırılmış bilgileri çıkarmada ve getirmede başarılıdır. Geleneksel metin parçalama ve gömme yaklaşımlarına kıyasla "insanüstü kesinlik ve hatırlama başarısı" sunar.

## Yapay Zekâ Ajanlarının Kendini Geliştirmesini Sağlama

Kendini geliştiren ajanlar için yaygın bir örüntü, bir **"bilgi ajanı"**. eklemeyi içerir. Bu ayrı ajan, kullanıcı ile birincil ajan arasındaki ana konuşmayı gözlemler. Görevi şunlardır:

1. **Değerli bilgileri belirleme**: Konuşmanın herhangi bir bölümünün genel bilgi veya belirli bir kullanıcı tercihi olarak saklanmaya değer olup olmadığına karar verme.

2. **Çıkarma ve özetleme**: Konuşmadan temel öğrenimleri veya tercihleri derleyip özetleme.

3. **Bilgi tabanında saklama**: Çıkarılan bu bilgileri, daha sonra getirilebilmeleri için genellikle bir vektör veritabanında kalıcı olarak saklama.

4. **Gelecekteki sorguları zenginleştirme**: Kullanıcı yeni bir sorgu başlattığında bilgi ajanı, depolanan ilgili bilgileri getirip kullanıcının istemine ekleyerek birincil ajana önemli bağlam sağlar (RAG'e benzer şekilde).

### Bellek İyileştirmeleri

• **Gecikme Yönetimi**: Kullanıcı etkileşimlerini yavaşlatmamak için, bilgilerin saklanmaya veya getirilmeye değer olup olmadığını hızlıca denetlemek üzere başlangıçta daha ucuz ve hızlı bir model kullanılabilir. Daha karmaşık çıkarma işlemi/ve bilgi getirme süreci yalnızca gerektiğinde başlatılır.

• **Bilgi Tabanı Bakımı**: Büyüyen bir bilgi tabanında maliyetleri yönetmek için daha seyrek kullanılan bilgiler "soğuk depolama" alanına taşınabilir.

## Ajan Belleği Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrencilerle tanışmak, danışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) topluluğuna katılın.
## Önceki Ders

[Yapay Zekâ Ajanları için Bağlam Mühendisliği](../12-context-engineering/README.md)

## Sonraki Ders

[Microsoft Agent Framework'ü Keşfetme](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->