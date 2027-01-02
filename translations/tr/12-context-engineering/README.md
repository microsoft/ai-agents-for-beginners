# Yapay Zeka Ajanları için Bağlam Mühendisliği

[![Bağlam Mühendisliği](../../../translated_images/tr/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

Yapay zeka ajanı geliştirdiğiniz uygulamanın karmaşıklığını anlamak, güvenilir bir ajan oluşturmak için önemlidir. İstem mühendisliğinin ötesindeki karmaşık ihtiyaçları karşılamak üzere bilgileri etkili bir şekilde yöneten yapay zeka ajanları geliştirmemiz gerekir.

Bu derste bağlam mühendisliğinin ne olduğunu ve yapay zeka ajanları geliştirmedeki rolünü inceleyeceğiz.

## Giriş

Bu derste şunlar ele alınacaktır:

• **Bağlam Mühendisliğinin ne olduğu** ve istem mühendisliğinden neden farklı olduğu.

• **Etkili Bağlam Mühendisliği stratejileri**, bilgilerin nasıl yazılacağı, seçileceği, sıkıştırılacağı ve yalıtılacağı da dahil.

• **Yaygın Bağlam Hataları** yapay zeka ajanınızı rayından çıkarabilecek ve bunları nasıl düzeltebileceğiniz.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları anlayabileceksiniz:

• **Bağlam mühendisliğini tanımlamak** ve onu istem mühendisliğinden ayırt etmek.

• **Bağlamın temel bileşenlerini belirlemek** Büyük Dil Modeli (LLM) uygulamalarında.

• **Bağlamı yazma, seçme, sıkıştırma ve yalıtma stratejilerini uygulamak** ajan performansını iyileştirmek için.

• **Yaygın bağlam hatalarını tanımak** zehirlenme, dikkat dağınıklığı, kafa karışıklığı ve çatışma gibi hataları ve azaltma tekniklerini uygulamak.

## Bağlam Mühendisliği Nedir?

Yapay zeka ajanları için bağlam, bir yapay zeka ajanının belirli eylemleri gerçekleştirmek üzere plan yapmasını sağlayan unsurdur. Bağlam mühendisliği, yapay zeka ajanının görevin bir sonraki adımını tamamlamak için doğru bilgilere sahip olmasını sağlama uygulamasıdır. Bağlam penceresinin boyutu sınırlı olduğundan, ajan geliştiricileri olarak bağlam penceresine bilgi eklemeyi, buradan bilgi çıkarmayı ve bilgileri kısaltmayı yönetecek sistemler ve süreçler oluşturmamız gerekir.

### İstem Mühendisliği ve Bağlam Mühendisliği

İstem mühendisliği, yapay zeka ajanlarına bir dizi kuralı etkili biçimde uygulatan tek bir statik talimat kümesine odaklanır. Bağlam mühendisliği ise yapay zeka ajanının zaman içinde ihtiyaç duyduğu bilgilere sahip olmasını sağlamak için ilk istem de dahil olmak üzere dinamik bir bilgi kümesini yönetme yöntemidir. Bağlam mühendisliğinin temel fikri, bu süreci tekrarlanabilir ve güvenilir kılmaktır.

### Bağlam Türleri

[![Bağlam Türleri](../../../translated_images/tr/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Bağlamın tek bir şeyden ibaret olmadığını unutmamak önemlidir. Yapay zeka ajanının ihtiyaç duyduğu bilgiler farklı kaynaklardan gelebilir ve ajanın bu kaynaklara erişebilmesini sağlamak bize düşer:

Bir yapay zeka ajanının yönetmesi gerekebilecek bağlam türleri şunlardır:

• **Talimatlar:** Bunlar ajanın “kuralları” gibidir: istemler, sistem mesajları, yapay zekaya bir şeyi nasıl yapacağını gösteren az örnekli örnekler (ve kullanabileceği araçların açıklamaları). İstem mühendisliğinin odağının bağlam mühendisliğiyle birleştiği nokta burasıdır.

• **Bilgi:** Bu kapsamda olgular, veritabanlarından alınan bilgiler veya ajanın biriktirdiği uzun süreli anılar yer alır. Buna, ajan farklı bilgi depolarına ve veritabanlarına erişmek zorundaysa, Bilgi Getirimli Üretim sisteminin entegrasyonu da dahildir (RAG) .

• **Araçlar:** Bunlar, ajanın çağırabileceği harici işlevlerin, API'lerin ve MCP Sunucularının tanımları ile bunları kullanmasından elde ettiği geri bildirim (sonuçlarıdır) .

• **Konuşma Geçmişi:** Kullanıcıyla devam eden diyalog. Zaman geçtikçe bu konuşmalar uzayıp karmaşıklaşır ve bağlam penceresinde yer kaplar.

• **Kullanıcı Tercihleri:** Zaman içinde kullanıcının beğenileri veya beğenmedikleri hakkında öğrenilen bilgiler. Kullanıcıya yardımcı olacak önemli kararlar alınırken bunlar saklanıp kullanılabilir.

## Etkili Bağlam Mühendisliği Stratejileri

### Planlama Stratejileri

[![Bağlam Mühendisliği için En İyi Uygulamalar](../../../translated_images/tr/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

İyi bir bağlam mühendisliği iyi bir planlamayla başlar. Bağlam mühendisliği kavramını nasıl uygulayacağınızı düşünmeye başlamanıza yardımcı olacak bir yaklaşım şöyle:

1. **Net Sonuçlar Tanımlayın** - Yapay zeka ajanlarına verilecek görevlerin sonuçları açıkça tanımlanmalıdır. Şu soruyu yanıtlayın: “Yapay zeka ajanı görevini tamamladığında dünya nasıl görünecek?” Başka bir deyişle, yapay zeka ajanıyla etkileşimden sonra kullanıcıda hangi değişiklik, bilgi veya yanıt bulunmalıdır?
2. **Bağlamın Haritasını Çıkarın** - Yapay zeka ajanının sonuçlarını tanımladıktan sonra şu soruyu yanıtlamanız gerekir: “Bu görevi tamamlamak için yapay zeka ajanının hangi bilgilere ihtiyacı var?” Böylece bu bilgilerin nerede bulunabileceğinin haritasını çıkarmaya başlayabilirsiniz.
3. **Bağlam İş Akışları Oluşturun** - Bilginin nerede olduğunu öğrendiğinize göre, “Ajan bu bilgiyi nasıl alacak?” sorusunu yanıtlamanız gerekir. Bu, RAG, MCP sunucularının kullanımı ve diğer araçlar dahil çeşitli yollarla yapılabilir.

### Pratik Stratejiler

Planlama önemlidir; ancak bilgiler ajanımızın bağlam penceresine akmaya başladığında bunları yönetmek için pratik stratejiler kullanmamız gerekir:

#### Bağlamı Yönetme

Bazı bilgiler bağlam penceresine otomatik olarak eklense de, bağlam mühendisliği bu bilgilerde daha etkin bir rol üstlenmekle ilgilidir. Bu, birkaç stratejiyle yapılabilir:

 1. **Ajan Not Defteri**
 Bu yöntem, yapay zeka ajanının tek bir oturum sırasında mevcut görevler ve kullanıcı etkileşimleriyle ilgili bilgileri not almasını sağlar. Bu notlar, bağlam penceresinin dışında bir dosyada veya çalışma zamanı nesnesinde bulunmalıdır; böylece ajan gerekirse bu oturum sırasında daha sonra bunlara erişebilir.

 2. **Anılar**
 Not defterleri, tek bir oturumun bağlam penceresi dışındaki bilgileri yönetmek için kullanışlıdır. Anılar, ajanların birden fazla oturum boyunca ilgili bilgileri saklamasını ve geri getirmesini sağlar. Bunlara özetler, kullanıcı tercihleri ve gelecekteki iyileştirmelere yönelik geri bildirimler dahil olabilir.

 3. **Bağlamı Sıkıştırma**
  Bağlam penceresi büyüyüp sınıra yaklaştığında özetleme ve kısaltma gibi teknikler kullanılabilir. Bu, yalnızca en ilgili bilgileri tutmayı veya eski mesajları kaldırmayı kapsar.
  
 4. **Çok Ajanlı Sistemler**
  Çok ajanlı bir sistem geliştirmek, her ajanın kendi bağlam penceresi olduğundan, bir bağlam mühendisliği biçimidir. Bu sistemleri geliştirirken bağlamın nasıl paylaşılacağı ve farklı ajanlara nasıl aktarılacağı da planlanmalıdır.
  
 5. **Korumalı Alan Ortamları**
  Bir ajanın kod çalıştırması veya bir belgedeki büyük miktarda bilgiyi işlemesi gerekiyorsa, sonuçları işlemek çok sayıda belirteç kullanabilir. Tüm bunları bağlam penceresinde tutmak yerine ajan, kodu çalıştırabilen ve yalnızca sonuçları ve diğer ilgili bilgileri okuyabilen bir korumalı alan ortamı kullanabilir.
  
 6. **Çalışma Zamanı Durum Nesneleri**
   Bu yöntem, ajanın belirli bilgilere erişmesi gerektiği durumları yönetmek için bilgi kapsayıcıları oluşturarak uygulanır. Karmaşık bir görevde bu, ajanın her alt görevin sonuçlarını adım adım saklamasını sağlayarak bağlamın yalnızca o belirli alt görevle bağlantılı kalmasına olanak tanır.

#### Bağlamı İnceleme

Bu stratejilerden birini uyguladıktan sonra, sonraki model çağrısının gerçekte ne aldığını kontrol etmek faydalı olacaktır. Hata ayıklama için şu soru yararlıdır:

> Ajan çok fazla bağlam mı yükledi, yanlış bağlamı mı yükledi, yoksa ihtiyaç duyduğu bağlamı mı kaçırdı?

Bu soruyu yanıtlamak için ham istemleri, araç çıktılarını veya bellek içeriklerini günlüğe kaydetmeniz gerekmez. Üretim ortamında sayımları, kimlikleri, özet değerlerini ve ilke etiketlerini kaydeden küçük bağlam inceleme kayıtlarını tercih edin:

- **Seçim:** Kaç aday parçanın, aracın veya anının değerlendirildiğini, kaçının seçildiğini ve diğerlerinin hangi kural ya da puan nedeniyle elendiğini izleyin.
- **Sıkıştırma:** Kaynak aralığını veya izleme kimliğini, özet kimliğini, sıkıştırma öncesi ve sonrasındaki tahmini belirteç sayısını ve ham içeriğin sonraki çağrıdan çıkarılıp çıkarılmadığını kaydedin.
- **Yalıtım:** Hangi alt görevin ayrı bir ajan, oturum veya korumalı alanda yürütüldüğünü, hangi sınırlı özetin döndürüldüğünü ve büyük araç çıktılarının üst ajan bağlamının dışında kalıp kalmadığını not edin.
- **Bellek ve RAG:** Getirilen metnin tamamı yerine getirim belgesi kimliklerini, bellek kimliklerini, puanları, seçilen kimlikleri ve hassas bilgilerin gizlenme durumunu saklayın.
- **Güvenlik ve gizlilik:** Hassas istem metinleri, araç bağımsız değişkenleri, araç sonuçları veya kullanıcı bellek içerikleri yerine özet değerleri, kimlikleri, belirteç aralıklarını ve ilke etiketlerini tercih edin.

Amaç daha fazla bağlam tutmak değildir. Amaç, bir geliştiricinin hangi bağlam stratejisinin çalıştığını ve sonraki model çağrısını amaçlandığı şekilde değiştirip değiştirmediğini anlayabilmesi için yeterli kanıt bırakmaktır.

### Bağlam Mühendisliği Örneği

Bir yapay zeka ajanından şunu yapmasını istediğimizi varsayalım: **"Bana Paris'e bir seyahat ayarla."**

• Yalnızca istem mühendisliğini kullanan basit bir ajan şöyle yanıt verebilir: **"Tamam, Paris'e ne zaman gitmek istersiniz?**". Bu, yalnızca kullanıcının doğrudan sorusunu sorduğu anda işledi.

• Ele alınan bağlam mühendisliği stratejilerini kullanan bir ajan çok daha fazlasını yapardı. Yanıt vermeden önce sistem şunları yapabilirdi:

  ◦ **Takviminizi kontrol etmek** uygun tarihler için (gerçek zamanlı verileri getirerek).

 ◦ **Geçmiş seyahat tercihlerini hatırlamak** (uzun süreli bellekten) örneğin tercih ettiğiniz hava yolu, bütçeniz veya aktarmasız uçuşları tercih edip etmediğiniz gibi.

 ◦ **Kullanılabilir araçları belirlemek** uçuş ve otel rezervasyonu için.

- Ardından örnek bir yanıt şöyle olabilir: “Merhaba [Your Name]! Ekim ayının ilk haftasında müsait olduğunuzu görüyorum. Paris'e şu tarihte doğrudan uçuşlara bakmamı ister misiniz: [Preferred Airline] alışılagelmiş bütçeniz olan [Budget]?” Bu daha zengin ve bağlamı dikkate alan yanıt, bağlam mühendisliğinin gücünü gösterir.

## Yaygın Bağlam Hataları

### Bağlamın Zehirlenmesi

**Nedir?:** Halüsinasyon (LLM'nin ürettiği yanlış bilgi) veya bir hata bağlama girip tekrar tekrar referans alındığında ajan imkânsız hedeflerin peşine düşebilir veya anlamsız stratejiler geliştirebilir.

**Ne yapılmalı?:** Uygulayın: **bağlam doğrulaması** ve **karantinaya alma**. Bilgileri uzun süreli belleğe eklemeden önce doğrulayın. Olası bir zehirlenme tespit edilirse, hatalı bilginin yayılmasını önlemek için yeni bağlam dizileri başlatın.

**Seyahat Rezervasyonu Örneği:** Ajanınız, küçük bir yerel havaalanından uzak bir uluslararası şehre **gerçekte uluslararası uçuşların yapılmadığı bir doğrudan uçuş** olduğunu sanrılar. Bu var olmayan uçuş bilgisi bağlama kaydedilir. Daha sonra ajandan rezervasyon yapmasını istediğinizde, imkânsız güzergâh için bilet bulmaya çalışmayı sürdürür ve tekrarlanan hatalara yol açar.

**Çözüm:** Şu adımı uygulayın: **uçuşun varlığını ve güzergâhları gerçek zamanlı bir API ile doğrulayan** _ve doğrulama başarılı olmadan önce_ uçuş bilgisini ajanın çalışma bağlamına eklemeyen bir adım. Doğrulama başarısız olursa hatalı bilgi “karantinaya alınır” ve artık kullanılmaz.

### Bağlam Dikkat Dağınıklığı

**Nedir?:** Bağlamın o kadar büyümesi ki model, eğitim sırasında öğrendiklerini kullanmak yerine biriken geçmişe aşırı odaklanır; bu da tekrarlayan veya yararsız eylemlere yol açar. Bağlam penceresi dolmadan önce bile modeller hata yapmaya başlayabilir.

**Ne yapılmalı?:** Kullanın: **bağlam özetleme**. Biriken bilgileri önemli ayrıntıları koruyup gereksiz geçmişi çıkararak düzenli aralıklarla daha kısa özetlere sıkıştırın. Bu, odağı “sıfırlamaya” yardımcı olur.

**Seyahat Rezervasyonu Örneği:** İki yıl önceki sırt çantalı seyahatinizin ayrıntılı anlatımı da dahil olmak üzere, uzun süredir çeşitli hayalinizdeki seyahat noktalarını konuşuyorsunuz. Sonunda şunu istediğinizde: **"bana şu tarihte ucuz bir uçuş bul** **gelecek ay****,"** ajan eski ve ilgisiz ayrıntılara takılıp sırt çantalı seyahatinizde kullandığınız ekipmanları veya geçmiş güzergâhları sormayı sürdürüyor ve mevcut isteğinizi ihmal ediyor.

**Çözüm:** Belirli sayıda turdan sonra veya bağlam çok büyüdüğünde ajan şunları yapmalıdır: **konuşmanın en yeni ve en ilgili bölümlerini özetlemek** – mevcut seyahat tarihlerinize ve varış noktanıza odaklanarak – ve daha az ilgili geçmiş konuşmaları atıp sonraki LLM çağrısında bu kısa özeti kullanmak.

### Bağlam Karmaşası

**Nedir?:** Genellikle kullanılabilir araç sayısının çok fazla olmasından kaynaklanan gereksiz bağlam, modelin hatalı yanıtlar üretmesine veya ilgisiz araçları çağırmasına yol açar. Küçük modeller bu soruna özellikle yatkındır.

**Ne yapılmalı?:** Uygulayın: **araç seçkisi yönetimi** RAG tekniklerini kullanarak. Araç açıklamalarını bir vektör veritabanında saklayın ve seçin: _yalnızca_ her belirli görev için en ilgili araçları. Araştırmalar, araç seçimini 30'dan az araçla sınırlamayı öneriyor.

**Seyahat Rezervasyonu Örneği:** Ajanınızın onlarca araca erişimi var: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, vb. Şunu soruyorsunuz: **"Paris'te dolaşmanın en iyi yolu nedir?"** Çok sayıda araç olduğundan ajan kafası karışır ve şu aracı çağırmaya çalışır: `book_flight` _içinde_ Paris'te; `rent_car` oysa siz toplu taşımayı tercih ediyorsunuz. Bunun nedeni araç açıklamalarının örtüşmesi veya ajanın en uygun aracı ayırt edememesi olabilir.

**Çözüm:** Kullanın: **araç açıklamaları üzerinde RAG**. Paris'te dolaşmayı sorduğunuzda sistem dinamik olarak şunları getirir: _yalnızca_ sorgunuzla en ilgili araçları, örneğin `rent_car` veya `public_transport_info` ve LLM'ye odaklanmış bir araç “seçkisi” sunar.

### Bağlam Çatışması

**Nedir?:** Bağlamda çelişkili bilgiler bulunduğunda tutarsız akıl yürütme veya kötü nihai yanıtlar ortaya çıkar. Bu, genellikle bilgiler aşamalı olarak geldiğinde ve başlangıçtaki yanlış varsayımlar bağlamda kaldığında olur.

**Ne yapılmalı?:** Kullanın: **bağlamı budama** ve **bağlam dışına aktarma**. Budama, yeni ayrıntılar geldikçe güncelliğini yitirmiş veya çelişkili bilgileri kaldırmak anlamına gelir. Bağlam dışına aktarma ise modele, ana bağlamı karmaşıklaştırmadan bilgileri işlemesi için ayrı bir “not defteri” çalışma alanı sağlar.

**Seyahat Rezervasyonu Örneği:** Başlangıçta ajanınıza şöyle söylersiniz, **"Ekonomi sınıfında uçmak istiyorum."** Konuşmanın ilerleyen kısmında fikrinizi değiştirip şöyle dersiniz, **"Aslında bu seyahat için business sınıfında uçalım."** Her iki talimat da bağlamda kalırsa ajan çelişkili arama sonuçları alabilir veya hangi tercihe öncelik vereceği konusunda kafası karışabilir.

**Çözüm:** Uygulayın **bağlam budamayı**. Yeni bir talimat eskisiyle çeliştiğinde, eski talimat bağlamdan kaldırılır veya açıkça geçersiz kılınır. Alternatif olarak ajan, karar vermeden önce çelişen tercihleri uzlaştırmak için bir **çalışma not defteri** kullanabilir; böylece eylemlerine yalnızca son ve tutarlı talimat yön verir.

## Bağlam Mühendisliği Hakkında Daha Fazla Sorunuz mu Var?

Şu adresten katılın: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) üzerinden diğer öğrenenlerle tanışabilir, danışma saatlerine katılabilir ve yapay zekâ ajanlarınızla ilgili sorularınıza yanıt alabilirsiniz.
## Önceki Ders

[Ajan Protokolleri](../11-agentic-protocols/README.md)

## Sonraki Ders

[Yapay Zekâ Ajanları için Bellek](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->