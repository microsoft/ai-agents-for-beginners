# Yeni Başlayanlar için Yapay Zekâ Ajanları - Çalışma Rehberi

Bu rehberi kurs boyunca pratik bir yardımcı olarak kullanın. Rehberin
amacı derslerin yerini almak değildir. Nereden başlayacağınıza, her derste nelere
dikkat edeceğinize ve fikirleri küçük, çalışan bir ajan
demosunda nasıl birleştireceğinize karar vermenize yardımcı olur.

Buraya ilk kez geliyorsanız basitten başlayın:

1. Şu bölümü okuyun: [Kurs Kurulumu](./00-course-setup/README.md).
2. 01-06 derslerini sırayla tamamlayın.
3. Öğrenirken aklınızda küçük bir demo fikri bulundurun.
4. Her dersten sonra şunu sorun: "Ajanım artık daha önce
   yapamadığı neyi yapabiliyor?"

## Aklınızda Bulundurabileceğiniz Basit Bir Demo

Ajanları öğrenmenin iyi bir yolu, kurs boyunca tek bir demo fikrini takip etmektir.

Örnek demo: **bir kurs yardımcısı ajanı**.

Kullanıcı sorar:

> "Ajanların araçları nasıl kullandığını öğrenmek istiyorum. Doğru dersleri bul,
> önce ne okumam gerektiğini özetle ve bana kısa bir alıştırma ver."

Sıradan bir sohbet botu zaten bildiklerine dayanarak yanıt verebilir. Bir ajan daha fazlasını yapabilir:

1. **Kurs dosyalarını okuyabilir veya arayabilir** ve böylece doğru dersleri bulabilir.
2. **Araçları kullanabilir** ve ders bağlantılarını, örnekleri veya destekleyici materyalleri getirebilir.
3. **Plan yapabilir** ve tek bir uzun yanıt vermek yerine kısa bir öğrenme yolu oluşturabilir.
4. **Bağlamı kullanabilir** ve mevcut konuşmadaki bilgilerle öğrencinin
   hedefine odaklanabilir.
5. **Faydalı tercihleri hatırlayabilir** eğer uygulama belleği destekliyorsa.
6. **İzleri, kaynakları veya günlükleri gösterebilir** böylece kullanıcı ne olduğunu anlayabilir.
7. **Koruyucu önlemler uygulayabilir** riskli eylemlerde bulunmadan veya hassas verileri kullanmadan önce.

Her dersi çalışırken bu demoya dönün ve şunu sorun: Bu ders
hangi yeni yeteneği eklerdi?

## Neye Doğru İlerliyorsunuz?

Kursun sonunda şu parçaları birleştiren ajan sistemlerini
açıklayabilmeli ve oluşturabilmelisiniz:

| Parça | Basitçe anlamı | Demodaki karşılığı |
|------|------------------------|-------------|
| Model | Kullanıcının isteğini yorumlayan akıl yürütme motoru | Öğrencinin araç kullanımıyla ilgili dersler istediğini anlar |
| Araçlar | Ajanın kullanabileceği işlevler, API'ler, dosyalar, tarayıcılar veya hizmetler | Depoda arama yapar veya ders içeriğini getirir |
| Bilgi | Yanıtı kaynaklara dayandırmak için kullanılan belgeler veya veriler | Kurs README dosyaları ve ders materyalleri |
| Bağlam | Bir sonraki model çağrısına eklenen bilgiler | Kullanıcının hedefi ve araç sonuçları |
| Bellek | Daha sonra kullanılmak üzere kaydedilen bilgiler | Öğrenci uygulamalı Python örneklerini tercih eder |
| Planlama | Büyük bir hedefi küçük adımlara bölme | Dersleri bul, özetle, alıştırma öner |
| Orkestrasyon | İşleri araçlar, adımlar veya ajanlar arasında yönlendirme | Bir planlayıcı önce arama aracını, ardından özetleyiciyi çağırır |
| Güven | Emniyet, güvenlik, değerlendirme ve gözlemlenebilirlik | Araç çağrılarını günlüğe kaydeder ve etkisi büyük eylemlerden önce kullanıcıya sorar |

## Modeller, Sağlayıcılar ve Oturum Açma

Bulut tabanlı Python örneklerinin çoğu **Microsoft Agent Framework (MAF)** ile birlikte
`FoundryChatClient` ve bir **Microsoft Foundry** projesindeki model dağıtımını kullanır.
Ajan kodu ve araçları uygulamanızda veya notebook çekirdeğinde çalışır;
`as_agent()` çağrısı kayıtlı bir Foundry ajanı oluşturmaz. Bazı dersler Azure
OpenAI'yi doğrudan Responses API üzerinden çağırırken 17. Ders
Foundry Local ile yerel olarak çalışır. Her dersin ön koşullarını ve şu bölümü takip edin: [Kurs Kurulumu](./00-course-setup/README.md).

Foundry için Jupyter `az login` çekirdeğinizle aynı ortamda şu komutla oturum açın:
Azure aboneliği olan kişisel bir Microsoft hesabı desteklenir;
iş veya okul hesabına ya da yeni bir kiracıya ihtiyacınız yoktur. Foundry projesi
seçilen kiracı ve abonelikte bulunmalı ve oturum açan kullanıcı
projede **Foundry User** rolüne (önceki adıyla **Azure AI User**) veya eşdeğer veri düzlemi
izinlerine sahip olmalıdır. Kurs Kurulumu bölümünde kiracı seçimi, isteğe bağlı
`AZURE_TENANT_ID`, rol ataması ve kurulumun doğrulanması açıklanır.

Kurs, temel SDK bağımlılıklarını şu dosyada sabitler: [`requirements.txt`](../../requirements.txt).
Bazı derslerin ayrı ön koşulları vardır. Örneğin 11. Dersin iş akışı
işlem içi iş birliğini gösterir ve A2A SDK gerektirmez; ayrıca sabitlenmiş
şu bağımlılıkları [isteğe bağlı A2A gereksinimleri](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
yalnızca uzak bir A2A ajanına bağlanırken yükleyin.

Derse ve ortamınıza göre bir sağlayıcı seçin:

- **Microsoft Foundry** — agent-framework notebook'ları için birincil bulut yolu.
- **Azure OpenAI** — belirli örneklerde doğrudan kullanılır; uç nokta ve dağıtım
  ayarları Foundry proje ayarlarından ayrıdır.
- **Foundry Local** — modelleri OpenAI uyumlu bir API üzerinden cihazda çalıştırır,
  bulut projesi gerektirmez. Bkz. [Kurs Kurulumu](./00-course-setup/README.md).
- **MiniMax** — belirli örnekler için isteğe bağlı, OpenAI uyumlu bir sağlayıcı.

Kurs örnekleri artık Temmuz 2026'da kullanımdan kaldırılan ve
Responses API'yi desteklemeyen GitHub Models'ı kullanmıyor. Eski sürüm notlarında
geçişten hâlâ söz ediliyor olabilir.

Şunları karşılaştırmak için: **Foundry istem ajanları**, **barındırılan ajanlar**, ve isteğe bağlı
**Microsoft Copilot harness** çalışma zamanı; şu bölümle başlayın: [02. Dersin ajan türlerine
genel bakışı](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness, ayrı bir ajan türü değil, bir istem ajanı için çalışma zamanı seçeneğidir;
hâlâ önizleme aşamasındadır ve üretim iş yükleri için önerilmez.

## Öğrenme Yolunuzu Seçin

Kursun tamamını sırayla alabilir veya oluşturmak istediğiniz şeye göre
bir yola geçebilirsiniz.

| Hedefiniz şunsa... | Bununla başlayın | Sonra bunları çalışın |
|-----------------------|------------|------------|
| Ajanların ne olduğunu anlamak | 01, 02, 03 | 04, 05, 06 |
| Araç kullanan bir ajan oluşturmak | 04 | 05, 07, 14 |
| RAG tabanlı bir ajan oluşturmak | 05 | 04, 06, 12 |
| Çok adımlı iş akışları tasarlamak | 07 | 08, 09, 14 |
| Çok ajanlı sistemleri anlamak | 08 | 07, 09, 11 |
| Ajanları üretime hazırlamak | 06, 10 | 12, 13, 16, 18 |
| Ajanları Foundry üzerinde dağıtmak ve ölçeklendirmek | 10, 16 | 06, 13, 18 |
| Yerel / öncelikle çevrimdışı çalışan ajanlar oluşturmak | 17 | 04, 05, 11 |
| Protokolleri ve tarayıcı otomasyonunu keşfetmek | 11, 15 | 10, 18 |

İpucu: Ajanlara yeniyseniz 01-06 derslerini atlamayın. Bu dersler
kursun geri kalanında ihtiyaç duyacağınız kavramları öğretir.

## Ders Ders Rehber

| Ders | Ne öğreneceksiniz? | Dersten sonra bunu deneyin |
|--------|----------------|---------------------------|
| [01 - Yapay Zekâ Ajanlarına Giriş](./01-intro-to-ai-agents/README.md) | Bir ajanı temel bir sohbet botundan farklı kılan özellikler. | Demo fikrinizi yalnızca bir sohbet uygulaması olarak değil, bir ajan olarak açıklayın. |
| [02 - Ajan Çerçeveleri](./02-explore-agentic-frameworks/README.md) | Çerçevelerin modeller, araçlar, durum ve iş akışları konusunda nasıl yardımcı olduğu ve Microsoft ajan türleri arasındaki farklar. | Demonuzun işlem içi bir ajana, kayıtlı bir istem ajanına, önizleme aşamasındaki harness çalışma zamanına veya barındırılan bir ajana ihtiyacı olup olmadığını seçin. |
| [03 - Ajan Tasarım Kalıpları](./03-agentic-design-patterns/README.md) | Ajan davranışı tasarlamak için yaygın kalıplar. | Kod yazmadan önce kullanıcı yolculuğunun taslağını çizin. |
| [04 - Araç Kullanımı](./04-tool-use/README.md) | Ajanların veri almak veya eylemde bulunmak için araçları nasıl çağırdığı. | Demo ajanınızın ihtiyaç duyacağı bir araç tanımlayın. |
| [05 - Ajan Tabanlı RAG](./05-agentic-rag/README.md) | Bilgi getirmenin ajan yanıtlarını belgelere veya verilere nasıl dayandırdığı. | Demonuzun hangi bilgi kaynağında arama yapması gerektiğine karar verin. |
| [06 - Güvenilir Ajanlar](./06-building-trustworthy-agents/README.md) | Koruyucu önlemlerin, gözetimin ve daha güvenli davranışların nasıl ekleneceği. | Ajanın önce kullanıcıya ne zaman sorması gerektiğine dair bir kural ekleyin. |
| [07 - Planlama Tasarımı](./07-planning-design/README.md) | Ajanların büyük hedefleri nasıl küçük adımlara böldüğü. | Demo isteğiniz için üç adımlı bir plan yazın. |
| [08 - Çok Ajanlı Tasarım](./08-multi-agent/README.md) | Sıralı bağımlılıkların ve eş zamanlı dağıtma/toplama iş akışlarının uzmanlaşmış ajanları nasıl koordine ettiği. | Ajanların bağımsız çalışıp çalışamayacağına veya birinin diğerinin çıktısını alması gerekip gerekmediğine karar verin. |
| [09 - Üstbiliş](./09-metacognition/README.md) | Ajanların kendi çıktılarını nasıl gözden geçirip iyileştirebildiği. | Ajan yanıt vermeden önce son bir öz denetim ekleyin. |
| [10 - Üretimde Yapay Zekâ Ajanları](./10-ai-agents-production/README.md) | Bir ajan demodan üretime geçtiğinde nelerin değiştiği. | İzleyeceklerinizi listeleyin: kalite, maliyet, gecikme, hatalar. |
| [11 - Ajan Protokolleri](./11-agentic-protocols/README.md) | MCP, A2A ve NLWeb'in ajanları araçlara, verilere ve diğer ajanlara nasıl bağladığı. MCP örnekleri güncel 2.x Python SDK'sını kullanır; notebook'un iş akışı işlem içindedir ve uzak A2A bağımlılıkları isteğe bağlıdır. | Standart bir protokolün entegrasyonu nerede basitleştirebileceğini belirleyin ve yerel iş birliğini uzak A2A iletişiminden ayırın. |
| [12 - Bağlam Mühendisliği](./12-context-engineering/README.md) | Bağlamın nasıl seçileceği, kısaltılacağı, yalıtılacağı ve yönetileceği. | İstemde nelerin yer alması ve nelerin dışarıda kalması gerektiğine karar verin. |
| [13 - Ajan Belleği](./13-agent-memory/README.md) | Ajanların etkileşimler arasında faydalı bilgileri nasıl kaydedebildiği. | Demonuzun hatırlayabileceği güvenli bir tercih seçin. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Ajanlar ve iş akışları için çerçeveye özgü yapı taşları ve LangChain/LangGraph ajanlarını Microsoft Foundry üzerinde barındırma. | Demo adımlarınızı çerçeve kavramlarıyla eşleştirin. |
| [15 - Bilgisayar Kullanan Ajanlar](./15-browser-use/README.md) | Microsoft Project Opal gibi gerçek dünya örnekleri de dahil olmak üzere ajanların tarayıcı veya kullanıcı arayüzleriyle nasıl etkileşime girebildiği. | Yine de kullanıcı onayı gerektirmesi gereken bir tarayıcı görevi seçin. |
| [16 - Ölçeklenebilir Ajanların Dağıtımı](./16-deploying-scalable-agents/README.md) | Bir ajanın prototipten Microsoft Foundry üzerinde ölçeklenebilir, gözlemlenebilir bir üretim dağıtımına nasıl taşınacağı (barındırılan ajanlar, model yönlendirme, önbelleğe alma, değerlendirme kapıları, duman testleri). | Demonuzun hâlâ ihtiyaç duyduğu üretim konularını listeleyin: barındırma, yönlendirme, maliyet, değerlendirme. |
| [17 - Yerel Yapay Zekâ Ajanları Oluşturma](./17-creating-local-ai-agents/README.md) | Foundry Local ve Qwen ile tamamen kendi makinenizde çalışan yerel öncelikli ajanların nasıl oluşturulacağı (yerel araçlar, yerel RAG, yerel MCP). | Demonuzun hangi bölümlerinin gizli kalması ve yerel olarak çalışması gerektiğine karar verin. |
| [18 - Yapay Zekâ Ajanlarının Güvenliğini Sağlama](./18-securing-ai-agents/README.md) | Ajan eylemlerinin nasıl daha denetlenebilir ve müdahaleyi belli eder hâle getirileceği. | Demonuzdaki hangi eylemlerin günlüğe kaydedilmesi veya belgelendirilmesi gerektiğine karar verin. |

## Dağıtılan Ajanları Duman Testleriyle Doğrulama

Bir ajanı dağıttığınızda (16. Ders), bir **duman testi** dağıtımın gerçekten yanıt verdiğini kontrol etmenin
en düşük maliyetli ilk yoludur. Bu depo, çalıştırılmaya hazır
katalogları şu dizinde sunar: [tests/](./tests/README.md) Bu kataloglar
01, 04, 05 ve 16. Derslerde dağıtılabilen ajanlar içindir ve şu eyleme bağlıdır:
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Dersin ajanını dağıttıktan sonra bunları **Actions** sekmesinden çalıştırın.
Duman testleri ilk kontrol aşamasıdır; çevrimdışı ve çevrimiçi değerlendirme (10. ve 16. Dersler)
ajanın ne kadar *iyi* olduğunu gösterir.

## Temel Fikirler: Yeni Başlayanlar için Açıklamalar

### Araçlar

Araç, ajanın model dışında iş yapmak için çağırabileceği bir şeydir. İyi bir aracın
açık bir adı, dar kapsamlı bir görevi, türleri belirlenmiş girdileri, öngörülebilir çıktısı ve
güvenli bir hata verme biçimi vardır.

Kurs yardımcısı demosu için bir araç şu olabilir:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG ve Bilgi

RAG, ajanın tahmin yürütmek yerine kaynak materyale dayanarak yanıt vermesine yardımcı olur. Bu
kursta kaynak materyal ders README dosyaları, kod örnekleri veya derslerden bağlantı verilen harici
kaynaklar olabilir.

Yanıtın belgelere, verilere veya güncel
proje dosyalarına dayanması gerektiğinde RAG kullanın.

### Planlama

İstek birden fazla adım içerdiğinde planlama faydalıdır. Planları kısa tutun ve
bir geliştiricinin veya kullanıcının inceleyebileceği kadar görünür kılın.

Demo için bir plan şöyle olabilir:

1. Araç kullanımıyla ilgili dersleri bulun.
2. En ilgili dersleri özetleyin.
3. Bir alıştırma önerin.

### Bağlam

Bağlam, modelin o anda gördüğü şeydir. Çok az bağlam ajanın
önemli ayrıntıları kaçırmasına neden olabilir. Çok fazla bağlam ise ajanı yavaşlatabilir, maliyetini artırabilir
veya daha kolay yanılmasına yol açabilir.

İyi bağlam mühendisliği, bir sonraki model
çağrısı için doğru bilgileri seçmek demektir.

### Bellek

Bellek, daha sonra kullanılmak üzere kaydedilen bilgilerdir. Her şeyi kaydetmeyin. Bilgileri
yalnızca faydalı, güvenli ve güncellenmesi veya silinmesi kolay olduklarında kaydedin.

Örneğin, "öğrenci Python örneklerini tercih ediyor" bilgisini hatırlamak faydalı olabilir.
Hassas kişisel verileri hatırlamak genellikle iyi bir fikir değildir.

### Değerlendirme ve Gözlemlenebilirlik

Değerlendirme şu soruyu sorar: Ajan doğru şeyi yaptı mı?

Gözlemlenebilirlik ise şu soruyu sorar: Bunun nasıl gerçekleştiğini görebiliyor muyuz?

Üretim ortamındaki ajanlar için model çağrılarını, araç çağrılarını, getirilen bağlamı,
gecikmeyi, maliyeti, hataları ve kullanıcı geri bildirimlerini takip edin.

### Güven ve Güvenlik

Güvenilir ajanlar, yardımcı bir istemden fazlasına ihtiyaç duyar. En az ayrıcalık ilkesine uygun araçlar kullanın,
etkisi yüksek eylemler için insan onayı alın, gerektiğinde verileri anonimleştirin ve denetlenmesi
gereken eylemler için günlükler veya makbuzlar tutun.

## 15 Dakikalık Gözden Geçirme Rutini

Her dersten sonra bu rutini uygulayın:

1. **Dersi tek cümleyle özetleyin.**
2. **Yeni ajan yeteneğini belirtin.** Örneğin: araç kullanımı, bilgi getirme,
   planlama, bellek, gözlemlenebilirlik veya güvenlik.
3. **Bunu kurs yardımcısı demosuna ekleyin.** Demoda şimdi ne değişiyor?
4. **Riski bulun.** Bu yetenek kötüye kullanılırsa ne yanlış gidebilir?
5. **Bir test sorusu yazın.** Ajanın iyi davrandığını nasıl kontrol edersiniz?

## Hızlı Öz Değerlendirme

Devam etmeden önce şu soruları yanıtlamaya çalışın:

1. Bir ajan, sıradan bir sohbet robotunun kendi başına yapamayacağı neyi yapabilir?
2. Ajanınızın ilk olarak hangi araca ihtiyacı olur ve neden?
3. Ajanın yanıtı hangi bilgi kaynağına dayanmalı?
4. Bir sonraki model çağrısına hangi bağlam eklenmeli?
5. Ajan neyi hatırlamalı ve neyi saklamaktan kaçınmalı?
6. Ajan ne zaman insan onayı istemeli?
7. Ajanın hata ayıklamasına veya daha sonra denetlenmesine hangi günlükler, izler ya da makbuzlar yardımcı olur?

## Önerilen Bitirme Projesi Alıştırması

Kursun sonunda, öğrenenlerin bu depoda gezinmesine yardımcı olan küçük bir ajan oluşturun.


Asgari sürüm:

- Kullanıcıdan bir konu alın.
- En ilgili dersleri bulun.
- Önce ne okunacağını özetleyin.
- Uygulamalı bir alıştırma görevi önerin.
- Hangi ders dosyalarının veya bağlantıların kullanıldığını gösterin.

Gelişmiş sürüm:

- Öğrenenin tercih ettiği programlama dilini hatırlayın.
- Yanıtlamadan önce basit bir plan kullanın.
- Nihai yanıttan önce bir öz değerlendirme adımı ekleyin.
- Araç çağrılarını ve getirilen kaynakları günlüğe kaydedin.
- Tarayıcıyı açmadan veya kullanıcı arayüzü otomasyonu görevlerini gerçekleştirmeden önce onay isteyin.

Bu, araçları, RAG'i, planlamayı,
bağlamı, belleği, gözlemlenebilirliği ve güveni tek bir projede uygulamak için küçük ama gerçekçi bir yol sunar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->