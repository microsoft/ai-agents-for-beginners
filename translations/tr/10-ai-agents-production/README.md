# Üretimde Yapay Zeka Ajanları: Gözlemlenebilirlik ve Değerlendirme

[![Üretimde Yapay Zeka Ajanları](../../../translated_images/tr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Yapay zeka ajanları deneysel prototiplerden gerçek dünya uygulamalarına geçerken, davranışlarını anlama, performanslarını izleme ve çıktıları sistematik olarak değerlendirme becerisi önem kazanır.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları bilecek/anlayacaksınız:
- Ajan gözlemlenebilirliği ve değerlendirmesinin temel kavramları
- Ajanların performansını, maliyetlerini ve etkililiğini iyileştirme teknikleri
- Yapay zeka ajanlarınızı sistematik olarak neyin ve nasıl değerlendirileceği
- Yapay zeka ajanlarını üretime dağıtırken maliyetlerin nasıl kontrol edileceği
- Microsoft Agent Framework ile oluşturulan ajanların nasıl enstrümante edileceği

Amaç, "kara kutu" ajanlarınızı şeffaf, yönetilebilir ve güvenilir sistemlere dönüştürecek bilgiyi size kazandırmaktır.

_**Not:** Güvenli ve güvenilir Yapay Zeka Ajanları dağıtmak önemlidir. [Güvenilir Yapay Zeka Ajanları Oluşturma](../06-building-trustworthy-agents/README.md) dersine de göz atın._

## İzler ve Aralıklar

[Langfuse](https://langfuse.com/) veya [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) gibi gözlemlenebilirlik araçları genellikle ajan çalıştırmalarını izler ve aralıklar olarak gösterir.

- **İz**, bir ajanın baştan sona tamamladığı görevi (örneğin bir kullanıcı sorgusunu ele almayı) temsil eder.
- **Aralıklar**, iz içindeki bağımsız adımlardır (örneğin bir dil modelini çağırmak veya veri almak).

![Langfuse'da iz ağacı](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Gözlemlenebilirlik olmadığında yapay zeka ajanı bir "kara kutu" gibi görünebilir; iç durumu ve akıl yürütmesi belirsizdir, bu da sorunları teşhis etmeyi veya performansı iyileştirmeyi zorlaştırır. Gözlemlenebilirlikle ajanlar, güven oluşturmak ve amaçlandığı gibi çalıştıklarından emin olmak için hayati önem taşıyan şeffaflığı sunan "cam kutulara" dönüşür.

## Üretim Ortamlarında Gözlemlenebilirlik Neden Önemlidir?

Yapay zeka ajanlarını üretim ortamlarına geçirmek yeni bir dizi zorluk ve gereksinimi beraberinde getirir. Gözlemlenebilirlik artık "olsa iyi olur" niteliğinde değil, kritik bir özelliktir:

*   **Hata Ayıklama ve Kök Neden Analizi**: Bir ajan başarısız olduğunda veya beklenmeyen bir çıktı ürettiğinde, gözlemlenebilirlik araçları hatanın kaynağını saptamak için gereken izleri sağlar. Bu, birden fazla LLM çağrısı, araç etkileşimi ve koşullu mantık içerebilen karmaşık ajanlarda özellikle önemlidir.
*   **Gecikme ve Maliyet Yönetimi**: Yapay zeka ajanları genellikle belirteç başına veya çağrı başına ücretlendirilen LLM'lere ve diğer harici API'lere dayanır. Gözlemlenebilirlik, bu çağrıların hassas biçimde izlenmesini sağlayarak aşırı yavaş veya pahalı işlemlerin belirlenmesine yardımcı olur. Bu sayede ekipler istemleri iyileştirebilir, daha verimli modeller seçebilir veya işletme maliyetlerini yönetmek ve iyi bir kullanıcı deneyimi sağlamak için iş akışlarını yeniden tasarlayabilir.
*   **Güven, Emniyet ve Uyumluluk**: Pek çok uygulamada ajanların güvenli ve etik biçimde davranmasını sağlamak önemlidir. Gözlemlenebilirlik, ajan eylemleri ve kararlarının denetim izini sunar. Bu iz, istem enjeksiyonu, zararlı içerik üretimi veya kişisel olarak tanımlanabilir bilgilerin (PII) uygunsuz şekilde ele alınması gibi sorunları tespit etmek ve azaltmak için kullanılabilir. Örneğin, bir ajanın neden belirli bir yanıt verdiğini veya belirli bir aracı kullandığını anlamak için izleri inceleyebilirsiniz.
*   **Sürekli İyileştirme Döngüleri**: Gözlemlenebilirlik verileri yinelemeli geliştirme sürecinin temelidir. Ekipler, ajanların gerçek dünyada nasıl performans gösterdiğini izleyerek iyileştirme alanlarını belirleyebilir, modelleri ince ayar yapmak için veri toplayabilir ve değişikliklerin etkisini doğrulayabilir. Bu, çevrimiçi değerlendirmeden elde edilen üretim içgörülerinin çevrimdışı deneyleri ve iyileştirmeleri bilgilendirdiği bir geri bildirim döngüsü oluşturarak ajan performansının giderek iyileşmesini sağlar.

## İzlenecek Temel Ölçümler

Ajan davranışını izlemek ve anlamak için çeşitli ölçüm ve sinyaller takip edilmelidir. Belirli ölçümler ajanın amacına göre değişebilse de bazıları her koşulda önemlidir.

Gözlemlenebilirlik araçlarının izlediği en yaygın ölçümlerden bazıları şunlardır:

**Gecikme:** Ajan ne kadar hızlı yanıt veriyor? Uzun bekleme süreleri kullanıcı deneyimini olumsuz etkiler. Ajan çalıştırmalarını izleyerek görevlerin ve tek tek adımların gecikme süresini ölçmelisiniz. Örneğin, tüm model çağrıları için 20 saniye harcayan bir ajan, daha hızlı bir model kullanılarak veya model çağrıları paralel çalıştırılarak hızlandırılabilir.

**Maliyetler:** Ajan başına çalıştırma maliyeti nedir? Yapay zeka ajanları, belirteç başına ücretlendirilen LLM çağrılarına veya harici API'lere dayanır. Sık araç kullanımı veya birden fazla istem maliyetleri hızla artırabilir. Örneğin, bir ajan marjinal bir kalite artışı için LLM'yi beş kez çağırıyorsa, maliyetin haklı olup olmadığını veya çağrı sayısını azaltıp daha ucuz bir model kullanıp kullanamayacağınızı değerlendirmelisiniz. Gerçek zamanlı izleme, beklenmedik artışları (ör. aşırı API döngülerine neden olan hataları) belirlemeye de yardımcı olabilir.

**İstek Hataları:** Ajan kaç isteği başarısızlıkla sonuçlandırdı? Buna API hataları veya başarısız araç çağrıları dahil olabilir. Ajanınızı üretimde bu hatalara karşı daha sağlam hale getirmek için geri dönüş mekanizmaları veya yeniden denemeler ayarlayabilirsiniz. Örneğin, LLM sağlayıcısı A devre dışı kalırsa, yedek olarak LLM sağlayıcısı B'ye geçebilirsiniz.

**Kullanıcı Geri Bildirimi:** Doğrudan kullanıcı değerlendirmeleri uygulamak değerli içgörüler sağlar. Bu, açık puanlamaları (👍beğeni/👎beğenmeme, ⭐1-5 yıldız) veya yazılı yorumları içerebilir. Sürekli olumsuz geri bildirimlere dikkat etmelisiniz; çünkü bu, ajanın beklendiği gibi çalışmadığının işaretidir.

**Örtük Kullanıcı Geri Bildirimi:** Kullanıcı davranışları, açık puanlamalar olmasa bile dolaylı geri bildirim sağlar. Bu; soruyu hemen yeniden ifade etme, sorguları tekrarlama veya yeniden deneme düğmesine tıklama gibi davranışları içerebilir. Örneğin, kullanıcıların aynı soruyu tekrar tekrar sorduğunu görüyorsanız bu, ajanın beklendiği gibi çalışmadığının işaretidir.

**Doğruluk:** Ajan ne sıklıkla doğru veya istenen çıktılar üretiyor? Doğruluk tanımları farklılık gösterir (ör. problem çözme doğruluğu, bilgi erişim doğruluğu, kullanıcı memnuniyeti). İlk adım, ajanınız için başarının nasıl göründüğünü tanımlamaktır. Doğruluğu otomatik kontroller, değerlendirme puanları veya görev tamamlama etiketleri aracılığıyla izleyebilirsiniz. Örneğin, izleri "başarılı" veya "başarısız" olarak işaretleyebilirsiniz.

**Otomatik Değerlendirme Ölçümleri:** Otomatik değerlendirmeler de ayarlayabilirsiniz. Örneğin, ajanın çıktısını faydalı, doğru olup olmadığı gibi ölçütlere göre puanlamak için bir LLM kullanabilirsiniz. Ayrıca ajanın farklı yönlerini puanlamanıza yardımcı olan çeşitli açık kaynak kitaplıkları da vardır. Örneğin, RAG ajanları için [RAGAS](https://docs.ragas.io/) veya zararlı dili ya da istem enjeksiyonunu tespit etmek için [LLM Guard](https://github.com/protectai/llm-guard).

Uygulamada bu ölçümlerin bir arada kullanılması, yapay zeka ajanının durumunu en iyi biçimde ortaya koyar. Bu bölümdeki [örnek not defterinde](./code_samples/10-expense_claim-demo.ipynb) bu ölçümlerin gerçek örneklerde nasıl göründüğünü göstereceğiz; ancak önce tipik bir değerlendirme iş akışının nasıl göründüğünü öğreneceğiz.

## Ajanınızı Enstrümante Edin

İzleme verilerini toplamak için kodunuzu enstrümante etmeniz gerekir. Amaç, gözlemlenebilirlik platformu tarafından yakalanabilen, işlenebilen ve görselleştirilebilen izler ve ölçümler üretmesi için ajan kodunu enstrümante etmektir.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/), LLM gözlemlenebilirliği için bir endüstri standardı olarak öne çıkmıştır. Telemetri verileri oluşturmak, toplamak ve dışa aktarmak için API'ler, SDK'lar ve araçlar sunar.

Mevcut ajan çerçevelerini sarmalayan ve OpenTelemetry aralıklarını bir gözlemlenebilirlik aracına aktarmayı kolaylaştıran pek çok enstrümantasyon kitaplığı vardır. Microsoft Agent Framework, OpenTelemetry ile yerleşik olarak tümleşir. Aşağıda bir MAF ajanının nasıl enstrümante edileceğine dair bir örnek verilmiştir:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Bu bölümdeki [örnek not defteri](./code_samples/10-expense_claim-demo.ipynb), MAF ajanınızı nasıl enstrümante edeceğinizi gösterecektir.

**Aralıkları Elle Oluşturma:** Enstrümantasyon kitaplıkları iyi bir başlangıç noktası sunsa da genellikle daha ayrıntılı veya özel bilgilere ihtiyaç duyulan durumlar vardır. Özel uygulama mantığı eklemek için aralıkları elle oluşturabilirsiniz. Daha da önemlisi, otomatik veya elle oluşturulmuş aralıkları özel özniteliklerle (etiket veya meta veri olarak da bilinir) zenginleştirebilirler. Bu öznitelikler, `user_id`, `session_id` veya `model_version` gibi iş alanına özgü verileri, ara hesaplamaları ya da hata ayıklama veya analiz için yararlı olabilecek bağlamları içerebilir.

[Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3) ile izleri ve aralıkları elle oluşturmaya dair örnek:

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ajan Değerlendirmesi

Gözlemlenebilirlik bize ölçümler sunar; değerlendirme ise bir yapay zeka ajanının ne kadar iyi performans gösterdiğini ve nasıl iyileştirilebileceğini belirlemek için bu verileri analiz etme (ve testler yürütme) sürecidir. Başka bir deyişle, bu izlere ve ölçümlere sahip olduktan sonra bunları ajanı değerlendirmek ve karar vermek için nasıl kullanırsınız?

Düzenli değerlendirme önemlidir; çünkü yapay zeka ajanları genellikle belirlenimci değildir ve gelişebilir (güncellemeler veya değişen model davranışları aracılığıyla). Değerlendirme olmadan "akıllı ajanınızın" işini gerçekten iyi yapıp yapmadığını veya gerileyip gerilemediğini bilemezsiniz.

Yapay zeka ajanlarına yönelik iki değerlendirme kategorisi vardır: **çevrimiçi değerlendirme** ve **çevrimdışı değerlendirme**. Her ikisi de değerlidir ve birbirini tamamlar. Herhangi bir ajanı dağıtmadan önce gereken asgari adım olduğu için genellikle çevrimdışı değerlendirmeyle başlarız.

### Çevrimdışı Değerlendirme

![Langfuse'daki veri kümesi öğeleri](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Bu, genellikle canlı kullanıcı sorguları yerine test veri kümelerini kullanarak ajanı kontrollü bir ortamda değerlendirmeyi içerir. Beklenen çıktının veya doğru davranışın ne olduğunu bildiğiniz, seçilmiş veri kümelerini kullanır ve ardından ajanınızı bu veri kümelerinde çalıştırırsınız.

Örneğin, matematik problemlerini çözen bir ajan oluşturduysanız, yanıtları bilinen 100 problemden oluşan bir [test veri kümeniz](https://huggingface.co/datasets/openai/gsm8k) olabilir. Çevrimdışı değerlendirme genellikle geliştirme sırasında (ve CI/CD işlem hatlarının bir parçası olarak) iyileştirmeleri kontrol etmek veya gerilemelere karşı önlem almak için yapılır. Bunun avantajı, **tekrarlanabilir olması ve temel doğruluk değerlerine sahip olduğunuz için açık doğruluk ölçümleri elde edebilmenizdir**. Ayrıca kullanıcı sorgularını simüle edebilir, ajanın yanıtlarını ideal yanıtlarla karşılaştırarak ölçebilir veya yukarıda açıklanan otomatik ölçümleri kullanabilirsiniz.

Çevrimdışı değerlendirmenin temel zorluğu, test veri kümenizin kapsamlı olmasını ve güncelliğini korumasını sağlamaktır; ajan sabit bir test kümesinde iyi performans gösterebilir, ancak üretimde çok farklı sorgularla karşılaşabilir. Bu nedenle test kümelerini gerçek dünya senaryolarını yansıtan yeni uç durumlar ve örneklerle güncel tutmalısınız. Küçük "duman testi" örnekleri ile daha büyük değerlendirme kümelerinin bir karışımı yararlıdır: hızlı kontroller için küçük kümeler, daha geniş performans ölçümleri içinse büyük kümeler.

### Çevrimiçi Değerlendirme

![Gözlemlenebilirlik ölçümlerine genel bakış](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Bu, ajanın canlı ve gerçek dünya ortamında, yani üretimdeki gerçek kullanım sırasında değerlendirilmesini ifade eder. Çevrimiçi değerlendirme, ajanın gerçek kullanıcı etkileşimlerindeki performansını izlemeyi ve sonuçları sürekli analiz etmeyi içerir.

Örneğin, canlı trafikte başarı oranlarını, kullanıcı memnuniyeti puanlarını veya diğer ölçümleri takip edebilirsiniz. Çevrimiçi değerlendirmenin avantajı, **laboratuvar ortamında öngöremeyeceğiniz durumları yakalamasıdır**; zaman içinde model kaymasını gözlemleyebilir (girdi örüntüleri değiştikçe ajanın etkinliğinin düşüp düşmediğini görebilir) ve test verilerinizde bulunmayan beklenmedik sorguları veya durumları yakalayabilirsiniz. Ajanın gerçek dünyada nasıl davrandığına dair gerçekçi bir görünüm sunar.

Çevrimiçi değerlendirme, tartışıldığı gibi genellikle örtük ve açık kullanıcı geri bildirimi toplamayı ve muhtemelen gölge testler veya A/B testleri yürütmeyi içerir (ajanın yeni bir sürümünün eskisiyle karşılaştırılmak üzere paralel çalıştırıldığı testler). Zorluk, canlı etkileşimler için güvenilir etiketler veya puanlar elde etmenin zor olabilmesidir; kullanıcı geri bildirimlerine veya alt sistem ölçümlerine (örneğin, kullanıcının sonuca tıklayıp tıklamadığına) güvenmeniz gerekebilir.

### İkisini Birleştirme

Çevrimiçi ve çevrimdışı değerlendirmeler birbirini dışlamaz; birbirlerini büyük ölçüde tamamlarlar. Çevrimiçi izleme içgörüleri (ör. ajanın başarısız olduğu yeni kullanıcı sorgusu türleri), çevrimdışı test veri kümelerini genişletmek ve iyileştirmek için kullanılabilir. Buna karşılık, çevrimdışı testlerde iyi performans gösteren ajanlar daha güvenle dağıtılabilir ve çevrimiçi izlenebilir.

Aslında birçok ekip şu döngüyü benimser:

_çevrimdışı değerlendir -> dağıt -> çevrimiçi izle -> yeni başarısızlık durumları topla -> çevrimdışı veri kümesine ekle -> ajanı iyileştir -> tekrarla_.

## Yaygın Sorunlar

Yapay zeka ajanlarını üretime dağıtırken çeşitli zorluklarla karşılaşabilirsiniz. İşte bazı yaygın sorunlar ve olası çözümleri:

| **Sorun**    | **Olası Çözüm**   |
| ------------- | ------------------ |
| Yapay Zeka Ajanı görevleri tutarlı biçimde yerine getirmiyor | - Yapay Zeka Ajanına verilen istemi iyileştirin; hedefleri netleştirin.<br>- Görevleri alt görevlere ayırmanın ve birden fazla ajanla yürütmenin nerede yardımcı olabileceğini belirleyin. |
| Yapay Zeka Ajanı sürekli döngülere giriyor  | - Ajanın süreci ne zaman durduracağını bilmesi için net sonlandırma koşulları belirleyin.<br>- Akıl yürütme ve planlama gerektiren karmaşık görevlerde, akıl yürütme görevleri için özelleşmiş daha büyük bir model kullanın. |
| Yapay Zeka Ajanının araç çağrıları iyi performans göstermiyor   | - Aracın çıktısını ajan sisteminin dışında test edin ve doğrulayın.<br>- Tanımlanmış parametreleri, istemleri ve araç adlandırmalarını iyileştirin.  |
| Çok Ajanlı sistem tutarlı biçimde performans göstermiyor | - Her ajana verilen istemleri iyileştirerek bunların birbirinden belirgin biçimde farklı ve özgül olmasını sağlayın.<br>- Hangi ajanın doğru olduğunu belirlemek için bir "yönlendirme" veya denetleyici ajan kullanarak hiyerarşik bir sistem kurun. |

Bu sorunların çoğu, gözlemlenebilirlik kullanılarak daha etkili biçimde belirlenebilir. Daha önce ele aldığımız izler ve ölçümler, ajan iş akışının tam olarak hangi noktasında sorunların oluştuğunu saptamaya yardımcı olarak hata ayıklama ve optimizasyonu çok daha verimli hale getirir.

## Maliyetleri Yönetme

Yapay zeka ajanlarını üretime dağıtmanın maliyetlerini yönetmek için bazı stratejiler:

**Daha Küçük Modeller Kullanma:** Küçük Dil Modelleri (SLM'ler), belirli aracı tabanlı kullanım senaryolarında iyi performans gösterebilir ve maliyetleri önemli ölçüde azaltabilir. Daha önce belirtildiği gibi, bir SLM'nin kullanım senaryonuzda ne kadar iyi performans göstereceğini anlamanın en iyi yolu, daha büyük modellere kıyasla performansını belirleyip karşılaştıracak bir değerlendirme sistemi oluşturmaktır. Daha büyük modelleri karmaşık akıl yürütme görevlerine ayırırken, niyet sınıflandırma veya parametre çıkarma gibi daha basit görevlerde SLM kullanmayı değerlendirin.

**Yönlendirici Model Kullanma:** Benzer bir strateji, farklı model ve boyutlardan yararlanmaktır. İstekleri karmaşıklıklarına göre en uygun modellere yönlendirmek için bir LLM/SLM veya sunucusuz işlev kullanabilirsiniz. Bu, doğru görevlerde performansı sağlarken maliyetleri de azaltmaya yardımcı olur. Örneğin, basit sorguları daha küçük ve hızlı modellere yönlendirin; pahalı büyük modelleri yalnızca karmaşık akıl yürütme görevlerinde kullanın.

**Yanıtları Önbelleğe Alma:** Yaygın istek ve görevleri belirleyip bunları aracı tabanlı sisteminizden geçmeden önce yanıtlamak, benzer isteklerin hacmini azaltmanın iyi bir yoludur. Daha temel yapay zekâ modelleri kullanarak bir isteğin önbelleğe alınmış isteklerinize ne kadar benzediğini belirleyen bir akış bile uygulayabilirsiniz. Bu strateji, sık sorulan sorular veya yaygın iş akışları için maliyetleri önemli ölçüde azaltabilir.

## Bunun pratikte nasıl işlediğine bakalım

[Foundry değerlendirme not defterini](./code_samples/10-python-agent-framework.ipynb) çalıştırmak için [kurs kurulumunu](../00-course-setup/README.md#verify-your-setup) tamamlayın. Değerlendiricisi aynı model dağıtımını kullanır ve harici bir telemetri hizmeti gerektirmez.

[Bu bölümün örnek not defterinde](./code_samples/10-expense_claim-demo.ipynb) aracımızı izlemek ve değerlendirmek için gözlemlenebilirlik araçlarını nasıl kullanabileceğimize dair örnekler göreceğiz.


### Yapay Zekâ Ajanlarını Üretimde Kullanmayla İlgili Başka Sorularınız mı Var?

Diğer öğrencilerle tanışmak, çalışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord sunucusuna](https://discord.com/invite/ATgtXmAS5D) katılın.

## Önceki Ders

[Üstbiliş Tasarım Deseni](../09-metacognition/README.md)

## Sonraki Ders

[Aracı Protokoller](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->