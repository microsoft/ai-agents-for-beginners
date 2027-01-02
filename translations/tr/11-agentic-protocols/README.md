# Aracılı Protokollerin Kullanımı (MCP, A2A ve NLWeb)

[![Aracılı Protokoller](../../../translated_images/tr/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

Yapay zekâ aracılarının kullanımı arttıkça standartlaşmayı, güvenliği ve açık inovasyonu destekleyen protokollere duyulan ihtiyaç da artıyor. Bu derste, bu ihtiyacı karşılamayı amaçlayan 3 protokolü ele alacağız: Model Context Protocol (MCP), Agent to Agent (A2A) ve Natural Language Web (NLWeb).

## Giriş

Bu derste şunları ele alacağız:

• **MCP** kullanıcı görevlerini tamamlamak için yapay zekâ aracılarının harici araçlara ve verilere erişmesini nasıl sağlar?

• **A2A** farklı yapay zekâ aracıları arasında iletişimi ve iş birliğini nasıl sağlar?

• **NLWeb** yapay zekâ aracılarının içeriği keşfetmesini ve içerikle etkileşime girmesini sağlayan doğal dil arayüzlerini herhangi bir web sitesine nasıl getirir?

## Öğrenme Hedefleri

• **Belirleyin** MCP, A2A ve NLWeb'in yapay zekâ aracıları bağlamındaki temel amaçlarını ve faydalarını.

• **Açıklayın** Her protokolün LLM'ler, araçlar ve diğer aracılar arasındaki iletişimi ve etkileşimi nasıl kolaylaştırdığını.

• **Ayırt edin** Her protokolün karmaşık aracılı sistemlerin oluşturulmasında üstlendiği farklı rolleri.

## Model Context Protocol

Açık bir standart olan **Model Context Protocol (MCP)** uygulamaların LLM'lere bağlam ve araçlar sunması için standart bir yöntem sağlar. Böylece yapay zekâ aracılarının farklı veri kaynaklarına ve araçlara tutarlı bir şekilde bağlanabilmesini sağlayan bir "evrensel adaptör" oluşturur.

MCP'nin bileşenlerine, doğrudan API kullanımına kıyasla faydalarına ve yapay zekâ aracılarının bir MCP sunucusunu nasıl kullanabileceğine dair bir örneğe bakalım.

### MCP'nin Temel Bileşenleri

MCP, şu mimariyle çalışır: **istemci-sunucu mimarisi** Temel bileşenleri şunlardır:

• **Ana bilgisayarlar** LLM uygulamalarıdır (örneğin VSCode gibi bir kod düzenleyici) ve bir MCP sunucusuna bağlantıları başlatırlar.

• **İstemciler** Ana bilgisayar uygulaması içinde sunucularla bire bir bağlantıları sürdüren bileşenlerdir.

• **Sunucular** Belirli yetenekleri kullanıma sunan hafif programlardır.

Protokol, bir MCP sunucusunun yeteneklerini oluşturan üç temel öğe içerir:

• **Araçlar**: Bunlar, bir yapay zekâ aracısının işlem yapmak için çağırabileceği ayrı eylemler veya işlevlerdir. Örneğin, bir hava durumu hizmeti "hava durumunu al" aracını, bir e-ticaret sunucusu ise "ürün satın al" aracını sunabilir. MCP sunucuları, yetenek listelerinde her aracın adını, açıklamasını ve girdi/çıktı şemasını bildirir.

• **Kaynaklar**: Bunlar, bir MCP sunucusunun sunabileceği ve istemcilerin talep üzerine alabileceği salt okunur veri öğeleri veya belgelerdir. Dosya içerikleri, veritabanı kayıtları ve günlük dosyaları buna örnektir. Kaynaklar metin (kod veya JSON gibi) ya da ikili biçimde olabilir (görseller veya PDF'ler gibi).

• **İstemler**: Bunlar, önerilen istemleri sunarak daha karmaşık iş akışlarına olanak tanıyan önceden tanımlanmış şablonlardır.

### MCP'nin Faydaları

MCP, yapay zekâ aracılarına önemli avantajlar sunar:

• **Dinamik Araç Keşfi**: Aracılar, kullanılabilir araçların listesini ve bunların ne işe yaradığını açıklayan bilgileri bir sunucudan dinamik olarak alabilir. Bu, entegrasyonlar için genellikle statik kodlama gerektiren ve dolayısıyla her API değişikliğinde kodun güncellenmesini zorunlu kılan geleneksel API'lerden farklıdır. MCP, daha fazla uyarlanabilirlik sağlayan bir "bir kez entegre et" yaklaşımı sunar.

• **LLM'ler Arasında Birlikte Çalışabilirlik**: MCP farklı LLM'lerle çalışır ve daha iyi performans arayışında temel modelleri değiştirip değerlendirme esnekliği sağlar.

• **Standartlaştırılmış Güvenlik**: MCP, standart bir kimlik doğrulama yöntemi içererek ek MCP sunucularına erişim eklenirken ölçeklenebilirliği artırır. Bu, çeşitli geleneksel API'ler için farklı anahtarları ve kimlik doğrulama türlerini yönetmekten daha kolaydır.

### MCP Örneği

![MCP Diyagramı](../../../translated_images/tr/mcp-diagram.e4ca1cbd551444a1.webp)

Bir kullanıcının MCP ile çalışan bir yapay zekâ asistanını kullanarak uçak bileti rezervasyonu yapmak istediğini düşünün.

1. **Bağlantı**: Yapay zekâ asistanı (MCP istemcisi) bir havayolu şirketinin sağladığı MCP sunucusuna bağlanır.

2. **Araç Keşfi**: İstemci, havayolu şirketinin MCP sunucusuna "Hangi araçlarınız kullanılabilir?" diye sorar. Sunucu, "uçuş ara" ve "uçuş rezervasyonu yap" gibi araçlarla yanıt verir.

3. **Araç Çağrısı**: Ardından yapay zekâ asistanına "Lütfen Portland'dan Honolulu'ya bir uçuş ara" dersiniz. Asistan, LLM'sini kullanarak "uçuş ara" aracını çağırması gerektiğini belirler ve ilgili parametreleri (kalkış ve varış noktaları) MCP sunucusuna iletir.

4. **Yürütme ve Yanıt**: MCP sunucusu bir sarmalayıcı görevi görerek havayolu şirketinin dahili rezervasyon API'sine asıl çağrıyı yapar. Ardından uçuş bilgilerini (örneğin JSON verilerini) alır ve yapay zekâ asistanına geri gönderir.

5. **Sonraki Etkileşim**: Yapay zekâ asistanı uçuş seçeneklerini sunar. Siz bir uçuş seçtikten sonra asistan, aynı MCP sunucusundaki "uçuş rezervasyonu yap" aracını çağırarak rezervasyonu tamamlayabilir.

## Agent-to-Agent Protocol (A2A)

MCP, LLM'leri araçlara bağlamaya odaklanırken **Agent-to-Agent (A2A) protokolü** farklı yapay zekâ aracıları arasında iletişim ve iş birliği sağlayarak bunu bir adım ileriye taşır. A2A, ortak bir görevi tamamlamak için farklı kuruluşlardaki, ortamlardaki ve teknoloji yığınlarındaki yapay zekâ aracılarını birbirine bağlar.

A2A'nın bileşenlerini ve faydalarını, seyahat uygulamamızda nasıl kullanılabileceğine dair bir örnekle birlikte inceleyeceğiz.

Şu not defteri: [seyahat aracısı not defteri](./code_samples/11-a2a-agent-framework.ipynb) tek bir Python sürecindeki aracılar arasında mesaj iletir. Bir A2A istemcisi veya sunucusu değil, [standart kurs kurulumu](../00-course-setup/README.md)kullanır.

Bunun yerine uzak bir A2A aracısına bağlanmak için aynı ortama şunları yükleyin: [isteğe bağlı A2A gereksinimleri](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) Depo kök dizininden şu komutu çalıştırın: `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Bu, Microsoft'un önizleme sürümündeki `agent-framework-a2a` adaptörünü ve uyumlu `a2a-sdk` protokol kitaplığını yükler. İstemci örneği için şu bölüme bakın: [Bir A2A aracısına bağlanma](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) .

### A2A'nın Temel Bileşenleri

A2A, aracılar arasında iletişim sağlamaya ve kullanıcıya ait bir alt görevi tamamlamak için birlikte çalışmalarına odaklanır. Protokolün her bileşeni buna katkıda bulunur:

#### Aracı Kartı

Bir MCP sunucusunun araç listesi paylaşmasına benzer şekilde, bir Aracı Kartı şunları içerir:
- Aracının adı.
- Aracının tamamladığı **genel görevlerin açıklaması** .
- Diğer aracıların **belirli becerilerin listesini** ne zaman ve neden bu aracıyı çağırmak isteyebileceklerini anlamalarına yardımcı olan açıklamalarla birlikte içerir (hatta insan kullanıcıların bile) .
- Aracının **güncel uç nokta URL'si** .
- Aracının **sürümü** ve **yetenekleri** örneğin akış yanıtları ve anlık bildirimler.

#### Aracı Yürütücüsü

Aracı Yürütücüsü şundan sorumludur: **kullanıcı sohbetinin bağlamını uzak aracıya iletmek**, uzak aracı, tamamlanması gereken görevi anlamak için buna ihtiyaç duyar. Bir A2A sunucusunda aracı, kendi Büyük Dil Modelini (LLM) kullanarak gelen istekleri ayrıştırır ve kendi dahili araçlarıyla görevleri yürütür.

#### Çıktı

Uzak bir aracı istenen görevi tamamladığında, çalışmasının ürünü bir çıktı olarak oluşturulur. Bu çıktı şunları içerir: **aracının çalışmasının sonucu**, tamamlanan işin **açıklaması**, ve protokol üzerinden gönderilen **metin bağlamı** . Çıktı gönderildikten sonra, uzak aracıyla bağlantı yeniden ihtiyaç duyulana kadar kapatılır.

#### Olay Kuyruğu

Bu bileşen şu amaçlarla kullanılır: **güncellemeleri işlemek ve mesajları iletmek**. Üretim ortamındaki aracılı sistemlerde, özellikle görevlerin tamamlanması uzun sürebildiğinde, görev tamamlanmadan aracılar arasındaki bağlantının kapanmasını önlemek açısından önemlidir.

### A2A'nın Faydaları

• **Gelişmiş İş Birliği**: Farklı sağlayıcıların ve platformların aracılarının etkileşime girmesini, bağlam paylaşmasını ve birlikte çalışmasını sağlayarak geleneksel olarak birbirinden kopuk sistemler arasında sorunsuz otomasyonu kolaylaştırır.

• **Model Seçimi Esnekliği**: Bazı MCP senaryolarındaki tek LLM bağlantısının aksine, her A2A aracısı isteklerini karşılamak için hangi LLM'yi kullanacağına karar verebilir; böylece her aracı için optimize edilmiş veya ince ayar yapılmış modeller kullanılabilir.

• **Yerleşik Kimlik Doğrulama**: Kimlik doğrulama doğrudan A2A protokolüne entegre edilmiştir ve aracı etkileşimleri için güçlü bir güvenlik çerçevesi sağlar.

### A2A Örneği

![A2A Diyagramı](../../../translated_images/tr/A2A-Diagram.8666928d648acc26.webp)

Seyahat rezervasyonu senaryomuzu bu kez A2A kullanarak genişletelim.

1. **Kullanıcının Çok Aracılı Sisteme İsteği**: Bir kullanıcı, "Seyahat Aracısı" adlı bir A2A istemcisiyle/aracısıyla etkileşime girer; örneğin şöyle der: "Lütfen gelecek hafta Honolulu'ya uçuş, otel ve kiralık araba dahil bütün bir seyahat ayarla."

2. **Seyahat Aracısının Orkestrasyonu**: Seyahat Aracısı bu karmaşık isteği alır. Görev üzerinde akıl yürütmek ve diğer uzman aracılarla etkileşime girmesi gerektiğini belirlemek için LLM'sini kullanır.

3. **Aracılar Arası İletişim**: Seyahat Aracısı daha sonra A2A protokolünü kullanarak farklı şirketler tarafından oluşturulmuş "Havayolu Aracısı", "Otel Aracısı" ve "Araç Kiralama Aracısı" gibi alt aracılara bağlanır.

4. **Devredilen Görevlerin Yürütülmesi**: Seyahat Aracısı bu uzman aracılara belirli görevler gönderir (örneğin "Honolulu'ya uçuş bul", "Otel rezervasyonu yap", "Araba kirala"). Kendi LLM'lerini çalıştıran ve kendi araçlarını kullanan bu uzman aracıların her biri (bu araçlar MCP sunucularının kendisi olabilir)rezervasyonun kendisine özgü bölümünü gerçekleştirir.

5. **Birleştirilmiş Yanıt**: Tüm alt aracılar görevlerini tamamladıktan sonra Seyahat Aracısı sonuçları (uçuş bilgileri, otel onayı, araç kiralama rezervasyonu) derler ve kullanıcıya sohbet tarzında kapsamlı bir yanıt gönderir.

## Natural Language Web (NLWeb)

Web siteleri uzun zamandır kullanıcıların internet üzerindeki bilgi ve verilere erişmesinin başlıca yolu olmuştur.

NLWeb'in farklı bileşenlerine ve faydalarına bakalım; ayrıca seyahat uygulamamızı inceleyerek NLWeb'in nasıl çalıştığına dair bir örnek görelim.

### NLWeb'in Bileşenleri

- **NLWeb Uygulaması (Temel Hizmet Kodu)**: Doğal dildeki soruları işleyen sistemdir. Yanıtlar oluşturmak için platformun farklı parçalarını birbirine bağlar. Bunu, bir web sitesindeki **doğal dil özelliklerine güç veren motor** olarak düşünebilirsiniz.

- **NLWeb Protokolü**: Bu, **doğal dilde etkileşim için temel bir kurallar kümesidir** ve bir web sitesiyle etkileşimi sağlar. Yanıtları JSON biçiminde geri gönderir (genellikle Schema.org kullanarak). Amacı, HTML'nin belgelerin çevrimiçi paylaşılmasını mümkün kılmasına benzer şekilde, "Yapay Zekâ Web'i" için basit bir temel oluşturmaktır.

- **MCP Sunucusu (Model Context Protocol Uç Noktası)**: Her NLWeb kurulumu aynı zamanda şu şekilde çalışır: **MCP sunucusu**. Bu, şu öğeleri paylaşabileceği anlamına gelir: **araçlar ("ask" yöntemi gibi) ve veriler** diğer yapay zekâ sistemleriyle. Uygulamada bu, web sitesinin içeriğini ve yeteneklerini yapay zekâ aracılarının kullanımına sunarak sitenin daha geniş "aracı ekosisteminin" bir parçası olmasını sağlar.

- **Gömme Modelleri**: Bu modeller şu amaçla kullanılır: **web sitesi içeriğini vektör adı verilen sayısal gösterimlere dönüştürmek** (gömmeler). Bu vektörler, anlamı bilgisayarların karşılaştırıp arayabileceği bir biçimde yakalar. Özel bir veritabanında saklanırlar ve kullanıcılar hangi gömme modelini kullanacaklarını seçebilir.

- **Vektör Veritabanı (Getirme Mekanizması)**: Bu veritabanı şunları saklar: **web sitesi içeriğinin gömmeleri**. Birisi soru sorduğunda NLWeb, en alakalı bilgileri hızlıca bulmak için vektör veritabanını kontrol eder. Olası yanıtların benzerliğe göre sıralanmış bir listesini hızla sunar. NLWeb, Qdrant, Snowflake, Milvus, Azure AI Search ve Elasticsearch gibi farklı vektör depolama sistemleriyle çalışır.

### Örnekle NLWeb

![NLWeb](../../../translated_images/tr/nlweb-diagram.c1e2390b310e5fe4.webp)

Seyahat rezervasyonu web sitemizi tekrar düşünün, ancak bu kez site NLWeb ile çalışıyor olsun.

1. **Veri Alma**: Seyahat web sitesinin mevcut ürün katalogları (örneğin uçuş listeleri, otel açıklamaları, tur paketleri) Schema.org kullanılarak biçimlendirilir veya RSS akışları aracılığıyla yüklenir. NLWeb'in araçları bu yapılandırılmış verileri alır, gömmeler oluşturur ve bunları yerel veya uzak bir vektör veritabanında saklar.

2. **Doğal Dil Sorgusu (İnsan)**: Bir kullanıcı web sitesini ziyaret eder ve menülerde gezinmek yerine sohbet arayüzüne şunu yazar: "Gelecek hafta için Honolulu'da havuzu olan, aile dostu bir otel bul."

3. **NLWeb İşleme**: NLWeb uygulaması bu sorguyu alır. Anlaşılması için sorguyu bir LLM'ye gönderir ve eş zamanlı olarak vektör veritabanında ilgili otel kayıtlarını arar.

4. **Doğru Sonuçlar**: LLM, veritabanından gelen arama sonuçlarını yorumlamaya, "aile dostu", "havuz" ve "Honolulu" ölçütlerine göre en iyi eşleşmeleri belirlemeye yardımcı olur ve ardından doğal dilde bir yanıt biçimlendirir. Önemli olarak, yanıt web sitesinin kataloğundaki gerçek otellere atıfta bulunarak uydurma bilgilerden kaçınır.

5. **Yapay Zekâ Aracısıyla Etkileşim**: NLWeb bir MCP sunucusu olarak hizmet verdiği için harici bir yapay zekâ seyahat aracısı da bu web sitesinin NLWeb örneğine bağlanabilir. Yapay zekâ aracısı daha sonra şu yöntemi kullanabilir: `ask` web sitesini doğrudan sorgulamak için MCP yöntemi: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb örneği, restoran bilgileri veritabanından yararlanarak bunu işler (yüklenmişse)ve yapılandırılmış bir JSON yanıtı döndürür.

### MCP hakkında başka sorularınız mı var/A2A/NLWeb?

Şuraya katılın: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) Diğer öğrenenlerle tanışın, soru-cevap saatlerine katılın ve yapay zekâ aracıları hakkındaki sorularınıza yanıt bulun.

## Kaynaklar

- [Yeni Başlayanlar için MCP](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP araçları](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [MCP SDK 2.x'e geçiş](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb Deposu](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Önceki Ders

[Üretimde Yapay Zeka Ajanları](../10-ai-agents-production/README.md)

## Sonraki Ders

[Yapay Zeka Ajanları için Bağlam Mühendisliği](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->