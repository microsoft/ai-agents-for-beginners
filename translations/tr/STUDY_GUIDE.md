# Yeni Başlayanlar İçin AI Agents - Çalışma Rehberi

Kurs boyunca ilerlerken bu rehberi pratik bir yardımcı olarak kullanın. Bu rehber
derslerin yerini almak için hazırlanmadı. Nereden başlayacağınıza, her derste nelere
bakacağınıza ve fikirleri çalışan küçük bir ajan demosunda nasıl birleştireceğinize
karar vermenize yardımcı olur.

Buraya ilk kez geliyorsanız basit başlayın:

1. Şunu okuyun: [Kurs Kurulumu](./00-course-setup/README.md).
2. 01-06. dersleri sırayla tamamlayın.
3. Öğrenirken aklınızda küçük bir demo fikri tutun.
4. Her dersten sonra şunu sorun: "Ajanım şimdi, önceden yapamadığı hangi şeyi yapabiliyor
   ?"

## Aklınızda Tutabileceğiniz Basit Bir Demo

Ajanları öğrenmenin iyi bir yolu, kurs boyunca tek bir demo fikrini takip etmektir.

Örnek demo: **bir kurs yardımcısı ajan**.

Kullanıcı şunu sorar:

> "Ajanların araçları nasıl kullandığını öğrenmek istiyorum. İlgili dersleri bul, önce
> neleri okumam gerektiğini özetle ve bana kısa bir alıştırma ver."

Sıradan bir sohbet botu, bildiklerinden yanıt verebilir. Bir ajan daha fazlasını yapabilir:

1. **Kurs dosyalarını okuyabilir veya arayabilir** ve ilgili dersleri bulabilir.
2. **Araçları kullanabilir** ders bağlantılarını, örnekleri veya destekleyici materyalleri getirebilir.
3. **Plan yapabilir** tek bir uzun yanıt vermek yerine kısa bir öğrenme yolu oluşturabilir.
4. **Bağlamı kullanabilir** öğrencinin
   hedefine odaklanmak için mevcut konuşmadan yararlanabilir.
5. **Yararlı tercihleri hatırlayabilir** uygulama bellek özelliğini destekliyorsa.
6. **İzleri, kaynakları veya günlükleri gösterebilir** böylece kullanıcı ne olduğunu anlayabilir.
7. **Güvenlik önlemlerini uygulayabilir** riskli eylemlerde bulunmadan veya hassas verileri kullanmadan önce.

Her dersi incelerken bu demoya geri dönüp şu soruyu sorun: bu ders hangi yeni özelliği
kazandırır?

## Neler Geliştirmeye Hazırlanıyorsunuz?

Kursun sonunda, aşağıdaki parçaları bir araya getiren ajan sistemlerini açıklayabilmeli ve geliştirebilmelisiniz:
şu parçaları:

| Parça | Basitçe açıklaması | Demodaki karşılığı |
|------|------------------------|-------------|
| Model | Kullanıcının isteğini yorumlayan akıl yürütme motoru | Öğrencinin araç kullanımıyla ilgili dersleri istediğini anlar |
| Araçlar | Ajanın kullanabileceği işlevler, API'ler, dosyalar, tarayıcılar veya hizmetler | Depoda arama yapar veya ders içeriğini getirir |
| Bilgi | Yanıtı temellendirmek için kullanılan belgeler veya veriler | Kursun README dosyaları ve ders materyalleri |
| Bağlam | Bir sonraki model çağrısına eklenen bilgiler | Kullanıcının amacı ve araç sonuçları |
| Bellek | Daha sonra kullanılmak üzere kaydedilen bilgiler | Öğrenci, uygulamalı Python örneklerini tercih ediyor |
| Planlama | Daha büyük bir hedefi küçük adımlara bölme | Dersleri bulma, özetleme ve alıştırma önerme |
| Orkestrasyon | İşi araçlar, adımlar veya ajanlar arasında yönlendirme | Bir planlayıcı arama aracını, ardından da bir özetleyiciyi çağırır |
| Güven | Emniyet, güvenlik, değerlendirme ve gözlemlenebilirlik | Araç çağrılarını günlüğe kaydeder ve önemli etkileri olan eylemlerden önce izin ister |

## Modeller, Sağlayıcılar ve Oturum Açma

Bulut tabanlı Python örneklerinin çoğu şunu kullanır: **Microsoft Agent Framework (MAF)** ile birlikte
`FoundryChatClient` ve bir **Microsoft Foundry** projesindeki model dağıtımını.
Ajan kodu ve araçları uygulamanızda veya not defteri çekirdeğinizde çalışır; çağrı yapmak
`as_agent()` kaydedilmiş bir Foundry ajanı oluşturmaz. Bazı dersler Azure
OpenAI'ı doğrudan Responses API üzerinden çağırırken 17. ders yerel olarak
Foundry Local ile çalışır. Her dersin ön koşullarını ve [Kurs Kurulumu'nu](./00-course-setup/README.md).

izleyin. Foundry için şu yöntemle oturum açın: `az login` Jupyter çekirdeğinizle aynı ortamda.
Azure aboneliği olan kişisel bir Microsoft hesabı desteklenir; iş veya okul hesabına ya da yeni bir kiracıya ihtiyacınız yoktur. Foundry projesi
seçilen kiracı ve abonelikte olmalıdır; oturum açan kullanıcının
projede şu role sahip olması gerekir:
Foundry **Kullanıcısı** rolü (önceden **Azure AI Kullanıcısı**) veya eşdeğer veri düzlemi
izinleri. Kurs Kurulumu; kiracı seçimini, isteğe bağlı rol atamasını ve kurulum doğrulamasını açıklar.
`AZURE_TENANT_ID`.

Kursun temel SDK bağımlılıklarının sürümleri [`requirements.txt`](../../requirements.txt).
belirtilmiştir. Bazı derslerin ayrı ön koşulları vardır. Örneğin, 11. dersin iş akışı
süreç içi iş birliğini gösterir ve A2A SDK'sını gerektirmez; yalnızca ayrı olarak belirtilmiş
isteğe bağlı A2A gereksinimlerini [yükleyin](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
uzak bir A2A ajanına bağlanırken.

Derse ve ortamınıza göre bir sağlayıcı seçin:

- **Microsoft Foundry** — ajan çerçevesi not defterleri için temel bulut yolu.
- **Azure OpenAI** — belirli örneklerde doğrudan kullanılır; uç noktası ve dağıtım
  ayarları Foundry projesi ayarlarından ayrıdır.
- **Foundry Local** — modelleri OpenAI uyumlu bir API aracılığıyla cihazda çalıştırır,
  bulut projesi olmadan. Bkz. [Kurs Kurulumu](./00-course-setup/README.md).
- **MiniMax** — seçili örnekler için isteğe bağlı, OpenAI uyumlu bir sağlayıcı.

Kurs örnekleri artık Temmuz 2026'da kullanımdan kaldırılan ve Responses API'yi desteklemeyen GitHub Models'ı kullanmıyor;
eski sürüm notlarında geçişten hâlâ söz ediliyor olabilir.
geçişten.

Karşılaştırmak için **Foundry istem ajanlarını**, **barındırılan ajanları**, ve isteğe bağlı
**Microsoft Copilot harness** çalışma zamanını, şuradan başlayın: [02. dersteki ajan türleri
genel bakışı](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness, ayrı bir ajan türü değil, istem ajanı için bir çalışma zamanı seçimidir;
önizleme aşamasındadır ve üretim iş yükleri için önerilmez.

## Öğrenme Yolunuzu Seçin

Kursun tamamını sırayla izleyebilir veya geliştirmek istediğiniz şeye göre bir yola
geçebilirsiniz.

| Hedefiniz... ise | Şununla başlayın | Ardından şunları inceleyin |
|-----------------------|------------|------------|
| Ajanların ne olduğunu anlamak | 01, 02, 03 | 04, 05, 06 |
| Araçları kullanan bir ajan geliştirmek | 04 | 05, 07, 14 |
| RAG tabanlı bir ajan geliştirmek | 05 | 04, 06, 12 |
| Çok adımlı iş akışları tasarlamak | 07 | 08, 09, 14 |
| Çok ajanlı sistemleri anlamak | 08 | 07, 09, 11 |
| Ajanları üretime hazırlamak | 06, 10 | 12, 13, 16, 18 |
| Foundry'de ajanları dağıtmak ve ölçeklendirmek | 10, 16 | 06, 13, 18 |
| Yerel / çevrimdışı öncelikli ajanlar geliştirmek | 17 | 04, 05, 11 |
| Protokolleri ve tarayıcı otomasyonunu keşfetmek | 11, 15 | 10, 18 |

İpucu: ajanlara yeni başlıyorsanız 01-06. dersleri atlamayın. Bu dersler size kursun
geri kalanı için gereken terimleri öğretir.

## Ders Ders Rehber

| Ders | Öğrenecekleriniz | Dersten sonra deneyin |
|--------|----------------|---------------------------|
| [01 - AI Ajanlarına Giriş](./01-intro-to-ai-agents/README.md) | Bir ajanı temel bir sohbet botundan ayıran özellikler. | Demo fikrinizi yalnızca bir sohbet uygulaması olarak değil, bir ajan olarak açıklayın. |
| [02 - Ajantik Çerçeveler](./02-explore-agentic-frameworks/README.md) | Çerçevelerin modeller, araçlar, durum ve iş akışları konusunda nasıl yardımcı olduğu ve Microsoft ajan türleri arasındaki farklar. | Demonuzun süreç içi bir ajana, kaydedilmiş bir istem ajanına, önizleme aşamasındaki harness çalışma zamanına mı yoksa barındırılan bir ajana mı ihtiyaç duyduğunu seçin. |
| [03 - Ajantik Tasarım Örüntüleri](./03-agentic-design-patterns/README.md) | Ajan davranışını tasarlamaya yönelik yaygın örüntüler. | Kod yazmadan önce kullanıcı yolculuğunun taslağını çıkarın. |
| [04 - Araç Kullanımı](./04-tool-use/README.md) | Ajanların veri almak veya eylemde bulunmak için araçları nasıl çağırdığı. | Demo ajanınızın ihtiyaç duyacağı bir aracı tanımlayın. |
| [05 - Ajantik RAG](./05-agentic-rag/README.md) | Getirmenin, ajan yanıtlarını belgelere veya verilere nasıl dayandırdığı. | Demonuzun hangi bilgi kaynağında arama yapması gerektiğine karar verin. |
| [06 - Güvenilir Ajanlar](./06-building-trustworthy-agents/README.md) | Güvenlik önlemleri, gözetim ve daha güvenli davranış ekleme yöntemleri. | Ajanın hangi durumda önce kullanıcıya sorması gerektiğine dair bir kural ekleyin. |
| [07 - Planlama Tasarımı](./07-planning-design/README.md) | Ajanların daha büyük hedefleri küçük adımlara nasıl böldüğü. | Demo isteğiniz için üç adımlı bir plan yazın. |
| [08 - Çok Ajanlı Tasarım](./08-multi-agent/README.md) | Sıralı bağımlılıkların ve eşzamanlı dağıtım/ve toplama iş akışlarının uzmanlaşmış ajanları nasıl koordine ettiği. | Ajanların bağımsız çalışıp çalışamayacağına veya birinin diğerinin çıktısını alması gerekip gerekmediğine karar verin. |
| [09 - Üstbiliş](./09-metacognition/README.md) | Ajanların kendi çıktılarını nasıl gözden geçirip iyileştirebildiği. | Ajan yanıt vermeden önce son bir öz denetim ekleyin. |
| [10 - Üretimde AI Ajanları](./10-ai-agents-production/README.md) | Bir ajan demodan üretime geçtiğinde nelerin değiştiği. | Neleri izleyeceğinizi listeleyin: kalite, maliyet, gecikme, hatalar. |
| [11 - Ajantik Protokoller](./11-agentic-protocols/README.md) | MCP, A2A ve NLWeb'in ajanları araçlara, verilere ve diğer ajanlara nasıl bağladığı. MCP örneklerinde güncel 2.x Python SDK'sı kullanılır; not defterindeki iş akışı süreç içidir ve uzak A2A bağımlılıkları isteğe bağlıdır. | Standart bir protokolün entegrasyonu nerede basitleştirebileceğini belirleyin ve yerel iş birliğini uzak A2A iletişiminden ayırt edin. |
| [12 - Bağlam Mühendisliği](./12-context-engineering/README.md) | Bağlamı seçme, kısaltma, yalıtma ve yönetme yöntemleri. | İstemde neyin yer alacağına ve nelerin dışarıda kalacağına karar verin. |
| [13 - Ajan Belleği](./13-agent-memory/README.md) | Ajanların etkileşimler boyunca yararlı bilgileri nasıl kaydedebildiği. | Demonuzun hatırlayabileceği güvenli bir tercih seçin. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Ajanlar ve iş akışları için çerçeveye özgü yapı taşları ve LangChain ajanlarını Microsoft Foundry'de barındırma./LangGraph ajanlarını Microsoft Foundry'de barındırma. | Demo adımlarınızı çerçeve kavramlarıyla eşleştirin. |
| [15 - Bilgisayar Kullanım Ajanları](./15-browser-use/README.md) | Ajanların tarayıcı veya kullanıcı arayüzleriyle nasıl etkileşime girebildiği; Microsoft Project Opal gibi gerçek dünya örnekleri de dahildir. | Kullanıcı onayı gerektirmeye devam etmesi gereken bir tarayıcı görevi seçin. |
| [16 - Ölçeklenebilir Ajanları Dağıtma](./16-deploying-scalable-agents/README.md) | Bir prototip ajanı Microsoft Foundry üzerinde ölçeklenebilir, gözlemlenebilir bir üretim dağıtımına dönüştürme yöntemleri (barındırılan ajanlar, model yönlendirme, önbelleğe alma, değerlendirme eşikleri, duman testleri). | Demonuzun hâlâ ihtiyaç duyduğu üretim gereksinimlerini listeleyin: barındırma, yönlendirme, maliyet, değerlendirme. |
| [17 - Yerel AI Ajanları Oluşturma](./17-creating-local-ai-agents/README.md) | Foundry Local ve Qwen ile tümüyle makinenizde çalışan, yerel öncelikli ajanlar oluşturma yöntemleri (yerel araçlar, yerel RAG, yerel MCP). | Demonuzun hangi bölümlerinin gizli kalması ve yerel olarak çalışması gerektiğine karar verin. |
| [18 - AI Ajanlarının Güvenliğini Sağlama](./18-securing-ai-agents/README.md) | Ajan eylemlerinin denetlenebilirliğini ve kurcalamaya karşı kanıt niteliğini artırma yöntemleri. | Demonuzdaki hangi eylemlerin günlüğe kaydedilmesi veya makbuzla belgelenmesi gerektiğine karar verin. |

## Dağıtılan Ajanları Duman Testleriyle Doğrulama

Bir ajanı dağıttığınızda (16. ders), bir **duman testi** dağıtımın gerçekten yanıt verdiğini denetlemenin
en ucuz ilk yoludur. Bu depo, dağıtılabilir ajanlar için çalıştırılmaya hazır
kataloglar sunar: [tests/](./tests/README.md) derslerdeki dağıtılabilir ajanlar için
01, 04, 05 ve 16. derslerde; testler
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action'a bağlanmıştır. Bunları dağıtımdan sonra **Actions** sekmesinden çalıştırın.
Duman testleri ilk kontrol kapısıdır — çevrimdışı ve çevrimiçi değerlendirme için (10. ve 16. dersler)
size ajanın ne kadar *iyi* olduğunu anlatır.

## Yeni Başlayanlar İçin Temel Fikirler

### Araçlar

Araç, ajanın model dışındaki işleri gerçekleştirmek için çağırabildiği bir şeydir. İyi bir aracın
açık bir adı, sınırlı bir görevi, türü belirtilmiş girdileri, öngörülebilir çıktısı ve güvenli bir
hata verme yöntemi vardır.

Kurs yardımcısı demosu için bir araç şöyle olabilir:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG ve Bilgi

RAG, ajanın tahminde bulunmak yerine kaynak materyale dayanarak yanıt vermesine yardımcı olur. Bu
kursta kaynak materyal; ders README dosyaları, kod örnekleri veya derslerde bağlantısı verilen harici
kaynaklar olabilir.

Yanıtın belgelere, verilere veya güncel
proje dosyalarına dayanması gerektiğinde RAG kullanın.

### Planlama

İstek birden fazla adımdan oluşuyorsa planlama yararlıdır. Planları kısa tutun ve
geliştiricinin veya kullanıcının inceleyebileceği kadar görünür kılın.

Demo için bir plan şöyle olabilir:

1. Araç kullanımıyla ilgili dersleri bulun.
2. En ilgili dersleri özetleyin.
3. Bir alıştırma önerin.

### Bağlam

Bağlam, modelin o anda gördüğü şeydir. Bağlamın yetersiz olması ajanın
önemli ayrıntıları kaçırmasına neden olabilir. Aşırı bağlam ise ajanı yavaşlatabilir, maliyetini artırabilir
veya kafasını daha kolay karıştırabilir.

İyi bir bağlam mühendisliği, bir sonraki model
çağrısı için doğru bilgileri seçmek demektir.

### Bellek

Bellek, daha sonra kullanılmak üzere kaydedilen bilgilerdir. Her şeyi kaydetmeyin. Bilgileri
yalnızca yararlı, güvenli ve güncellenmesi veya silinmesi kolay olduklarında kaydedin.

Örneğin, "öğrenci Python örneklerini tercih ediyor" bilgisini hatırlamak yararlı olabilir.
Hassas kişisel verileri hatırlamak genellikle doğru değildir.

### Değerlendirme ve Gözlemlenebilirlik

Değerlendirme şu soruyu sorar: ajan doğru şeyi yaptı mı?

Gözlemlenebilirlik şu soruyu sorar: bunun nasıl gerçekleştiğini görebiliyor muyuz?

Üretim ortamındaki ajanlar için model çağrılarını, araç çağrılarını, alınan bağlamı,
gecikmeyi, maliyeti, hataları ve kullanıcı geri bildirimlerini takip edin.

### Güven ve Güvenlik

Güvenilir ajanlar, yardımcı bir istemden fazlasına ihtiyaç duyar. En az ayrıcalık ilkesine uygun araçlar kullanın,
yüksek etkili işlemler için insan onayı alın, gerektiğinde verileri maskeleyin ve denetlenmesi gereken işlemler için
günlükler veya işlem kayıtları tutun.

## 15 Dakikalık Gözden Geçirme Rutini

Her dersten sonra şu rutini uygulayın:

1. **Dersi tek cümlede özetleyin.**
2. **Ajanın yeni yeteneğini adlandırın.** Örneğin: araç kullanımı, bilgi getirme,
   planlama, bellek, gözlemlenebilirlik veya güvenlik.
3. **Bunu kurs yardımcısı demosuna ekleyin.** Demoda şimdi ne değişiyor?
4. **Riski bulun.** Bu yetenek kötüye kullanılırsa ne ters gidebilir?
5. **Bir test sorusu yazın.** Ajanın doğru davrandığını nasıl kontrol edersiniz?

## Hızlı Öz Değerlendirme

Devam etmeden önce şu soruları yanıtlamaya çalışın:

1. Bir ajan, normal bir sohbet botunun kendi başına yapamadığı neyi yapabilir?
2. Ajanınızın ilk olarak hangi araca ihtiyacı olur ve neden?
3. Ajanın yanıtını hangi bilgi kaynağı temellendirmeli?
4. Bir sonraki model çağrısına hangi bağlam eklenmeli?
5. Ajan neyi hatırlamalı, neleri depolamaktan kaçınmalı?
6. Ajan ne zaman insan onayı istemeli?
7. Ajanın hatalarını ayıklamanıza veya sonradan denetlemenize hangi günlükler, izler ya da işlem kayıtları yardımcı olur?

## Önerilen Bitirme Projesi Alıştırması

Kursun sonunda, öğrencilerin bu depoda gezinmesine yardımcı olan küçük bir ajan
geliştirin.

Asgari sürüm:

- Kullanıcıdan bir konu alın.
- En alakalı dersleri bulun.
- Önce nelerin okunacağını özetleyin.
- Uygulamalı bir alıştırma görevi önerin.
- Hangi ders dosyalarının veya bağlantıların kullanıldığını gösterin.

Gelişmiş sürüm:

- Öğrencinin tercih ettiği programlama dilini hatırlayın.
- Yanıtlamadan önce basit bir plan kullanın.
- Nihai yanıttan önce bir öz denetim adımı ekleyin.
- Araç çağrılarını ve alınan kaynakları günlüğe kaydedin.
- Tarayıcıyı açmadan veya kullanıcı arayüzü otomasyonu görevlerini gerçekleştirmeden önce onay isteyin.

Bu proje; araçları, RAG'yi, planlamayı,
bağlamı, belleği, gözlemlenebilirliği ve güveni tek bir projede uygulamak için küçük ama gerçekçi bir fırsat sunar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->