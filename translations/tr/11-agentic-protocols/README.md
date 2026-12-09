# Agentik Protokolleri Kullanma (MCP, A2A ve NLWeb)

[![Agentik Protokoller](../../../translated_images/tr/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

Yapay zekâ ajanlarının kullanımı arttıkça standartlaşmayı ve güvenliği sağlayan, açık inovasyonu destekleyen protokollere duyulan ihtiyaç da artıyor. Bu derste, bu ihtiyacı karşılamayı amaçlayan 3 protokolü ele alacağız: Model Context Protocol (MCP), Agent to Agent (A2A) ve Natural Language Web (NLWeb).

## Giriş

Bu derste şunları ele alacağız:

• **MCP**'nin, kullanıcı görevlerini tamamlamak için yapay zekâ ajanlarının harici araçlara ve verilere erişmesini nasıl sağladığı.

• **A2A**'nın farklı yapay zekâ ajanları arasında iletişim ve iş birliğini nasıl mümkün kıldığı.

• **NLWeb**'in, her web sitesine doğal dil arayüzleri getirerek yapay zekâ ajanlarının içerikleri keşfetmesini ve bunlarla etkileşim kurmasını nasıl sağladığı.

## Öğrenme Hedefleri

• Yapay zekâ ajanları bağlamında MCP, A2A ve NLWeb'in temel amaçlarını ve faydalarını **belirlemek**.

• Her protokolün LLM'ler, araçlar ve diğer ajanlar arasındaki iletişimi ve etkileşimi nasıl kolaylaştırdığını **açıklamak**.

• Her protokolün karmaşık agentik sistemler oluşturmada oynadığı farklı rolleri **tanımak**.

## Model Context Protocol

**Model Context Protocol (MCP)**, uygulamaların LLM'lere bağlam ve araçlar sağlaması için standart bir yol sunan açık bir standarttır. Bu, yapay zekâ ajanlarının tutarlı bir şekilde bağlanabileceği farklı veri kaynakları ve araçlar için "evrensel bir adaptör" sağlar.

MCP'nin bileşenlerine, doğrudan API kullanımına kıyasla sağladığı faydalara ve yapay zekâ ajanlarının bir MCP sunucusunu nasıl kullanabileceğine dair bir örneğe bakalım.

### MCP'nin Temel Bileşenleri

MCP bir **istemci-sunucu mimarisi** üzerinde çalışır ve temel bileşenleri şunlardır:

• **Ana bilgisayarlar**, MCP Sunucusuna bağlantıları başlatan LLM uygulamalarıdır (örneğin VSCode gibi bir kod düzenleyici).

• **İstemciler**, sunucularla bire bir bağlantıları sürdüren ana bilgisayar uygulamasındaki bileşenlerdir.

• **Sunucular**, belirli özellikleri kullanıma sunan hafif programlardır.

Protokol, bir MCP Sunucusunun özelliklerini oluşturan üç temel ilkel içermektedir:

• **Araçlar**: Bunlar, yapay zekâ ajanının bir eylemi gerçekleştirmek için çağırabileceği bağımsız eylemler veya işlevlerdir. Örneğin bir hava durumu hizmeti "hava durumunu al" aracını, bir e-ticaret sunucusu ise "ürün satın al" aracını kullanıma sunabilir. MCP sunucuları, özellikler listelerinde her aracın adını, açıklamasını ve girdi/çıktı şemasını duyurur.

• **Kaynaklar**: Bunlar, bir MCP sunucusunun sağlayabileceği ve istemcilerin istediklerinde alabileceği salt okunur veri öğeleri veya belgelerdir. Dosya içerikleri, veritabanı kayıtları veya günlük dosyaları bunlara örnektir. Kaynaklar metin (kod veya JSON gibi) ya da ikili veri (görseller veya PDF'ler gibi) olabilir.

• **İstemler**: Bunlar, daha karmaşık iş akışları sağlayan önerilen istemleri içeren önceden tanımlanmış şablonlardır.

### MCP'nin Faydaları

MCP, yapay zekâ ajanlarına önemli avantajlar sunar:

• **Dinamik Araç Keşfi**: Ajanlar, sunucudan kullanılabilir araçların listesini ve bu araçların ne işe yaradığına dair açıklamaları dinamik olarak alabilir. Bu, entegrasyonlar için genellikle statik kodlama gerektiren geleneksel API'lerin aksine, herhangi bir API değişikliğinde kodun güncellenmesini gerektirir. MCP, daha fazla uyarlanabilirlik sağlayan "bir kez entegre et" yaklaşımını sunar.

• **LLM'ler Arasında Birlikte Çalışabilirlik**: MCP farklı LLM'lerle çalışır ve daha iyi performansı değerlendirmek için temel modeller arasında geçiş yapma esnekliği sağlar.

• **Standartlaştırılmış Güvenlik**: MCP, standart bir kimlik doğrulama yöntemi içerir ve ek MCP sunucularına erişim eklerken ölçeklenebilirliği artırır. Bu, çeşitli geleneksel API'ler için farklı anahtarları ve kimlik doğrulama türlerini yönetmekten daha basittir.

### MCP Örneği

![MCP Diyagramı](../../../translated_images/tr/mcp-diagram.e4ca1cbd551444a1.webp)

Bir kullanıcının MCP destekli bir yapay zekâ asistanı kullanarak uçak bileti ayırtmak istediğini düşünün.

1. **Bağlantı**: Yapay zekâ asistanı (MCP istemcisi), bir hava yolu şirketinin sağladığı MCP sunucusuna bağlanır.

2. **Araç Keşfi**: İstemci, hava yolu şirketinin MCP sunucusuna "Hangi araçlarınız kullanılabilir?" diye sorar. Sunucu, "uçuş ara" ve "uçuş rezervasyonu yap" gibi araçlarla yanıt verir.

3. **Araç Çağırma**: Ardından yapay zekâ asistanına "Lütfen Portland'dan Honolulu'ya bir uçuş ara" dersiniz. Yapay zekâ asistanı, LLM'ini kullanarak "uçuş ara" aracını çağırması gerektiğini belirler ve ilgili parametreleri (kalkış noktası, varış noktası) MCP sunucusuna iletir.

4. **Yürütme ve Yanıt**: Bir sarmalayıcı görevi gören MCP sunucusu, hava yolu şirketinin dahili rezervasyon API'sini gerçekten çağırır. Ardından uçuş bilgilerini (ör. JSON verileri) alır ve yapay zekâ asistanına geri gönderir.

5. **Sonraki Etkileşim**: Yapay zekâ asistanı uçuş seçeneklerini sunar. Bir uçuş seçtiğinizde asistan aynı MCP sunucusundaki "uçuş rezervasyonu yap" aracını çağırarak rezervasyonu tamamlayabilir.

## Agent-to-Agent Protocol (A2A)

MCP, LLM'leri araçlara bağlamaya odaklanırken **Agent-to-Agent (A2A) protokolü**, farklı yapay zekâ ajanları arasında iletişim ve iş birliğini mümkün kılarak bunu bir adım ileri taşır. A2A, ortak bir görevi tamamlamak için farklı kuruluşlar, ortamlar ve teknoloji yığınları genelindeki yapay zekâ ajanlarını birbirine bağlar.

A2A'nın bileşenlerini ve faydalarını, ayrıca seyahat uygulamamızda nasıl kullanılabileceğine dair bir örneği inceleyeceğiz.

[Seyahat ajanı not defteri](./code_samples/11-a2a-agent-framework.ipynb), tek bir Python sürecinde ajanlar arasında mesaj aktarır. A2A istemcisi veya sunucusu yerine [standart kurs kurulumunu](../00-course-setup/README.md) kullanır.

Bunun yerine uzak bir A2A ajanına bağlanmak için aynı ortamda [isteğe bağlı A2A gereksinimlerini](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) yükleyin. Depo kökünden `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt` komutunu çalıştırın. Bu, Microsoft'un önizleme sürümündeki `agent-framework-a2a` bağdaştırıcısını ve uyumlu `a2a-sdk` protokol kitaplığını yükler. İstemci örneği için [Bir A2A ajanına bağlanma](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) bölümüne bakın.

### A2A'nın Temel Bileşenleri

A2A, ajanlar arasında iletişimi mümkün kılmaya ve kullanıcıya ait bir alt görevi tamamlamak için birlikte çalışmalarını sağlamaya odaklanır. Protokolün her bileşeni buna katkıda bulunur:

#### Ajan Kartı

Bir MCP sunucusunun araç listesini paylaşmasına benzer şekilde, bir Ajan Kartı şunları içerir:
- Ajanın adı.
- Tamamladığı genel görevlerin **açıklaması**.
- Diğer ajanların (hatta insan kullanıcıların) bu ajanı ne zaman ve neden çağırmak isteyebileceklerini anlamalarına yardımcı olacak açıklamalarıyla birlikte **belirli becerilerin listesi**.
- Ajanın **geçerli Uç Nokta URL'si**
- Ajanın akış yanıtları ve anlık bildirimler gibi **sürümü** ve **özellikleri**.

#### Ajan Yürütücüsü

Ajan Yürütücüsü, **kullanıcı sohbetinin bağlamını uzak ajana iletmekten** sorumludur; uzak ajanın tamamlanması gereken görevi anlayabilmesi için bu bağlama ihtiyacı vardır. Bir A2A sunucusunda ajan, gelen istekleri ayrıştırmak ve kendi dahili araçlarını kullanarak görevleri yürütmek için kendi Büyük Dil Modelini (LLM) kullanır.

#### Yapıt

Uzak bir ajan istenen görevi tamamladığında, çalışmasının ürünü bir yapıt olarak oluşturulur. Yapıt, **ajanın çalışmasının sonucunu**, **tamamlanan işin açıklamasını** ve protokol üzerinden gönderilen **metin bağlamını** içerir. Yapıt gönderildikten sonra, yeniden gerek duyulana kadar uzak ajanla bağlantı kapatılır.

#### Olay Kuyruğu

Bu bileşen, **güncellemeleri işlemek ve mesajları aktarmak** için kullanılır. Özellikle üretimde agentik sistemler için önemlidir; görevlerin tamamlanması daha uzun sürebildiğinden, görevi tamamlanmadan önce ajanlar arasındaki bağlantının kapanmasını önler.

### A2A'nın Faydaları

• **Gelişmiş İş Birliği**: Farklı tedarikçi ve platformlardaki ajanların etkileşim kurmasını, bağlam paylaşmasını ve birlikte çalışmasını sağlayarak geleneksel olarak bağlantısız sistemler arasında sorunsuz otomasyonu kolaylaştırır.

• **Model Seçiminde Esneklik**: Bazı MCP senaryolarındaki tek bir LLM bağlantısının aksine, her A2A ajanı isteklerini karşılamak için hangi LLM'i kullanacağına karar verebilir. Böylece her ajan için optimize edilmiş veya ince ayar yapılmış modeller kullanılabilir.

• **Yerleşik Kimlik Doğrulama**: Kimlik doğrulama doğrudan A2A protokolüne entegre edilmiştir ve ajan etkileşimleri için sağlam bir güvenlik çerçevesi sunar.

### A2A Örneği

![A2A Diyagramı](../../../translated_images/tr/A2A-Diagram.8666928d648acc26.webp)

Seyahat rezervasyonu senaryomuzu bu kez A2A kullanarak genişletelim.

1. **Kullanıcı İsteği ve Çoklu Ajan**: Bir kullanıcı, belki de "Lütfen gelecek hafta için Honolulu'ya uçuşlar, bir otel ve kiralık araba dahil tüm seyahatimi ayırt" diyerek bir "Seyahat Ajanı" A2A istemcisi/ajanıyla etkileşime girer.

2. **Seyahat Ajanının Orkestrasyonu**: Seyahat Ajanı bu karmaşık isteği alır. Görev üzerine akıl yürütmek ve diğer uzmanlaşmış ajanlarla etkileşim kurması gerektiğini belirlemek için LLM'ini kullanır.

3. **Ajanlar Arası İletişim**: Seyahat Ajanı, farklı şirketler tarafından oluşturulmuş "Hava Yolu Ajanı", "Otel Ajanı" ve "Araç Kiralama Ajanı" gibi sonraki aşama ajanlarına bağlanmak için A2A protokolünü kullanır.

4. **Görevlerin Devredilerek Yürütülmesi**: Seyahat Ajanı bu uzmanlaşmış ajanlara belirli görevler gönderir (ör. "Honolulu'ya uçuş bul", "Otel rezervasyonu yap", "Araba kirala"). Kendi LLM'lerini çalıştıran ve kendi araçlarını (bunlar MCP sunucularının kendisi olabilir) kullanan uzmanlaşmış ajanların her biri, rezervasyonun kendine düşen kısmını gerçekleştirir.

5. **Birleştirilmiş Yanıt**: Tüm sonraki aşama ajanları görevlerini tamamladığında Seyahat Ajanı sonuçları (uçuş ayrıntıları, otel onayı, araç kiralama rezervasyonu) derler ve kullanıcıya kapsamlı, sohbet biçiminde bir yanıt gönderir.

## Natural Language Web (NLWeb)

Web siteleri, kullanıcıların internet genelindeki bilgi ve verilere erişmesinin başlıca yolu olagelmiştir.

NLWeb'in farklı bileşenlerine ve faydalarına, ayrıca seyahat uygulamamıza bakarak NLWeb'in nasıl çalıştığına dair bir örneğe göz atalım.

### NLWeb'in Bileşenleri

- **NLWeb Uygulaması (Temel Hizmet Kodu)**: Doğal dildeki soruları işleyen sistemdir. Yanıtlar oluşturmak için platformun farklı bölümlerini birbirine bağlar. Bunu, bir web sitesinin **doğal dil özelliklerine güç veren motor** olarak düşünebilirsiniz.

- **NLWeb Protokolü**: Bu, bir web sitesiyle **doğal dilde etkileşim kurmaya yönelik temel bir kurallar dizisidir**. Yanıtları JSON biçiminde (genellikle Schema.org kullanarak) geri gönderir. Amacı, HTML'in belgeleri çevrimiçi paylaşmayı mümkün kılması gibi, "Yapay Zekâ Web'i" için basit bir temel oluşturmaktır.

- **MCP Sunucusu (Model Context Protocol Uç Noktası)**: Her NLWeb kurulumu aynı zamanda bir **MCP sunucusu** olarak çalışır. Bu, diğer yapay zekâ sistemleriyle **araçları ("sor" yöntemi gibi) ve verileri paylaşabileceği** anlamına gelir. Uygulamada bu, web sitesinin içeriğini ve özelliklerini yapay zekâ ajanları tarafından kullanılabilir hale getirerek sitenin daha geniş "ajan ekosisteminin" bir parçası olmasını sağlar.

- **Gömme Modelleri**: Bu modeller, web sitesi içeriğini vektörler (gömmeler) adı verilen sayısal temsillere **dönüştürmek** için kullanılır. Bu vektörler, bilgisayarların karşılaştırıp arayabileceği şekilde anlamı temsil eder. Özel bir veritabanında saklanırlar ve kullanıcılar kullanmak istedikleri gömme modelini seçebilir.

- **Vektör Veritabanı (Alma Mekanizması)**: Bu veritabanı, **web sitesi içeriğinin gömmelerini saklar**. Birisi soru sorduğunda NLWeb, en alakalı bilgileri hızla bulmak için vektör veritabanını kontrol eder. Benzerliğe göre sıralanmış olası yanıtların hızlı bir listesini sunar. NLWeb; Qdrant, Snowflake, Milvus, Azure AI Search ve Elasticsearch gibi farklı vektör depolama sistemleriyle çalışır.

### Örneklerle NLWeb

![NLWeb](../../../translated_images/tr/nlweb-diagram.c1e2390b310e5fe4.webp)

Bu kez NLWeb tarafından desteklenen seyahat rezervasyonu web sitemizi tekrar ele alalım.

1. **Veri Alımı**: Seyahat web sitesinin mevcut ürün katalogları (ör. uçuş listeleri, otel açıklamaları, tur paketleri) Schema.org kullanılarak biçimlendirilir veya RSS akışları aracılığıyla yüklenir. NLWeb'in araçları bu yapılandırılmış verileri alır, gömmeler oluşturur ve bunları yerel ya da uzak bir vektör veritabanında saklar.

2. **Doğal Dilde Sorgu (İnsan)**: Bir kullanıcı web sitesini ziyaret eder ve menülerde gezinmek yerine sohbet arayüzüne şunu yazar: "Gelecek hafta için Honolulu'da havuzu olan, aile dostu bir otel bul".

3. **NLWeb İşleme**: NLWeb uygulaması bu sorguyu alır. Sorguyu anlamlandırması için bir LLM'e gönderir ve aynı anda ilgili otel ilanlarını bulmak üzere vektör veritabanını arar.

4. **Doğru Sonuçlar**: LLM, veritabanından gelen arama sonuçlarını yorumlamaya, "aile dostu", "havuz" ve "Honolulu" ölçütlerine göre en iyi eşleşmeleri belirlemeye ve ardından doğal dilde bir yanıt oluşturmaya yardımcı olur. Önemli olarak, yanıt uydurma bilgilerden kaçınarak web sitesinin kataloğundaki gerçek otellere atıfta bulunur.

5. **Yapay Zekâ Ajanı Etkileşimi**: NLWeb bir MCP sunucusu olarak hizmet verdiğinden, harici bir yapay zekâ seyahat ajanı da bu web sitesinin NLWeb örneğine bağlanabilir. Yapay zekâ ajanı, web sitesini doğrudan sorgulamak için `ask` MCP yöntemini kullanabilir: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb örneği, restoran bilgileri veritabanından (yüklenmişse) yararlanarak bunu işler ve yapılandırılmış bir JSON yanıtı döndürür.

### MCP/A2A/NLWeb Hakkında Başka Sorularınız mı Var?

Diğer öğrencilerle tanışmak, çalışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord'a](https://discord.com/invite/ATgtXmAS5D) katılın.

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