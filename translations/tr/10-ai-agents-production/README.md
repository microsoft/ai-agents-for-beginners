# Üretimdeki Yapay Zekâ Ajanları: Gözlemlenebilirlik ve Değerlendirme

[![Üretimdeki Yapay Zekâ Ajanları](../../../translated_images/tr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Yapay zekâ ajanları deneysel prototiplerden gerçek dünya uygulamalarına geçerken davranışlarını anlama, performanslarını izleme ve çıktılarını sistematik olarak değerlendirme becerisi önem kazanır.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları nasıl/anlayacağınızı öğreneceksiniz:
- Ajan gözlemlenebilirliği ve değerlendirmesinin temel kavramları
- Ajanların performansını, maliyetlerini ve etkinliğini iyileştirme teknikleri
- Yapay zekâ ajanlarınızı sistematik olarak neyin ve nasıl değerlendirileceği
- Yapay zekâ ajanlarını üretime dağıtırken maliyetlerin nasıl kontrol edileceği
- Microsoft Agent Framework ile oluşturulan ajanların nasıl enstrümante edileceği

Amaç, "kara kutu" ajanlarınızı şeffaf, yönetilebilir ve güvenilir sistemlere dönüştürmeniz için gereken bilgiyi size kazandırmaktır.

_**Not:** Güvenli ve güvenilir Yapay Zekâ Ajanları dağıtmak önemlidir. Ayrıca şu dersi de inceleyin: [Güvenilir Yapay Zekâ Ajanları Oluşturma](../06-building-trustworthy-agents/README.md) dersi._

## İzler ve Aralıklar

Şu tür gözlemlenebilirlik araçları [Langfuse](https://langfuse.com/) veya [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) genellikle ajan çalıştırmalarını izler ve aralıklar olarak gösterir.

- **İz** bir ajan görevinin başından sonuna kadar tamamını temsil eder (örneğin bir kullanıcı sorgusunu ele alma).
- **Aralıklar** iz içindeki tekil adımlardır (örneğin bir dil modelini çağırma veya veri alma).

![Langfuse'daki iz ağacı](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Gözlemlenebilirlik olmadığında yapay zekâ ajanı bir "kara kutu" gibi görünebilir; iç durumu ve akıl yürütmesi belirsizdir, bu da sorunları teşhis etmeyi veya performansı optimize etmeyi zorlaştırır. Gözlemlenebilirlikle ajanlar, güven oluşturmak ve amaçlandığı gibi çalıştıklarından emin olmak açısından hayati önem taşıyan şeffaflık sunan "cam kutulara" dönüşür. 

## Üretim Ortamlarında Gözlemlenebilirlik Neden Önemlidir?

Yapay zekâ ajanlarını üretim ortamlarına taşımak yeni zorluklar ve gereksinimler doğurur. Gözlemlenebilirlik artık "olsa iyi olur" denebilecek bir özellik değil, kritik bir yetkinliktir:

*   **Hata Ayıklama ve Temel Neden Analizi**: Bir ajan başarısız olduğunda veya beklenmeyen bir çıktı ürettiğinde, gözlemlenebilirlik araçları hatanın kaynağını belirlemeye yarayan izleri sağlar. Bu, birden fazla LLM çağrısı, araç etkileşimi ve koşullu mantık içerebilen karmaşık ajanlar için özellikle önemlidir.
*   **Gecikme ve Maliyet Yönetimi**: Yapay zekâ ajanları genellikle token veya çağrı başına ücretlendirilen LLM'lere ve diğer harici API'lere dayanır. Gözlemlenebilirlik, bu çağrıların hassas biçimde izlenmesini sağlayarak aşırı yavaş veya pahalı işlemlerin belirlenmesine yardımcı olur. Böylece ekipler istemleri optimize edebilir, daha verimli modeller seçebilir veya iş akışlarını yeniden tasarlayarak operasyonel maliyetleri yönetebilir ve iyi bir kullanıcı deneyimi sağlayabilir.
*   **Güven, Emniyet ve Uyumluluk**: Birçok uygulamada ajanların güvenli ve etik davranmasını sağlamak önemlidir. Gözlemlenebilirlik, ajan eylemlerinin ve kararlarının denetim izini sağlar. Bu iz, istem enjeksiyonu, zararlı içerik üretimi veya kişisel olarak tanımlanabilir bilgilerin yanlış işlenmesi gibi sorunları tespit edip azaltmak için kullanılabilir (PII). Örneğin, bir ajanın neden belirli bir yanıt verdiğini veya belirli bir aracı kullandığını anlamak için izleri inceleyebilirsiniz.
*   **Sürekli İyileştirme Döngüleri**: Gözlemlenebilirlik verileri, yinelemeli bir geliştirme sürecinin temelidir. Ekipler, ajanların gerçek dünyadaki performansını izleyerek iyileştirme alanlarını belirleyebilir, modellerde ince ayar yapmak için veri toplayabilir ve değişikliklerin etkisini doğrulayabilir. Böylece çevrimiçi değerlendirmeden elde edilen üretim içgörülerinin çevrimdışı denemeleri ve iyileştirmeleri yönlendirdiği bir geri bildirim döngüsü oluşur ve ajan performansı giderek artar.

## İzlenecek Temel Metrikler

Ajan davranışını izlemek ve anlamak için çeşitli metrikler ve sinyaller takip edilmelidir. Belirli metrikler ajanın amacına göre değişebilse de bazıları her durumda önemlidir.

Gözlemlenebilirlik araçlarının izlediği en yaygın metriklerden bazıları şunlardır:

**Gecikme:** Ajan ne kadar hızlı yanıt veriyor? Uzun bekleme süreleri kullanıcı deneyimini olumsuz etkiler. Ajan çalıştırmalarını izleyerek görevlerin ve tek tek adımların gecikmesini ölçmelisiniz. Örneğin tüm model çağrıları için 20 saniye harcayan bir ajan, daha hızlı bir model kullanılarak veya model çağrıları paralel çalıştırılarak hızlandırılabilir.

**Maliyetler:** Ajan başına çalıştırma maliyeti nedir? Yapay zekâ ajanları, token başına ücretlendirilen LLM çağrılarına veya harici API'lere dayanır. Sık araç kullanımı veya birden fazla istem maliyetleri hızla artırabilir. Örneğin, bir ajan kalitede marjinal bir iyileşme için LLM'yi beş kez çağırıyorsa maliyetin buna değip değmediğini veya çağrı sayısını azaltıp daha ucuz bir model kullanıp kullanamayacağınızı değerlendirmelisiniz. Gerçek zamanlı izleme, beklenmedik artışları da belirlemeye yardımcı olabilir (ör. aşırı API döngülerine neden olan hatalar).

**İstek Hataları:** Ajan kaç istekte başarısız oldu? Buna API hataları veya başarısız araç çağrıları dahil olabilir. Üretimde bu tür sorunlara karşı ajanınızı daha dayanıklı kılmak için yedek seçenekler veya yeniden denemeler ayarlayabilirsiniz. Örneğin, LLM sağlayıcısı A devre dışı kalırsa yedek olarak LLM sağlayıcısı B'ye geçebilirsiniz.

**Kullanıcı Geri Bildirimi:** Doğrudan kullanıcı değerlendirmeleri uygulamak değerli içgörüler sağlar. Buna açık puanlamalar dahil olabilir (👍beğeni/👎beğenmeme, ⭐1-5 yıldız) veya metin yorumları. Sürekli olumsuz geri bildirimler, ajanın beklendiği gibi çalışmadığının işareti olduğundan dikkatinizi çekmelidir. 

**Dolaylı Kullanıcı Geri Bildirimi:** Kullanıcı davranışları, açık puanlama olmasa bile dolaylı geri bildirim sağlar. Buna soruyu hemen yeniden ifade etme, sorguları tekrarlama veya yeniden deneme düğmesine tıklama dahil olabilir. Örneğin, kullanıcıların sürekli aynı soruyu sorduğunu görüyorsanız bu, ajanın beklendiği gibi çalışmadığının işaretidir.

**Doğruluk:** Ajan ne sıklıkla doğru veya istenen çıktılar üretiyor? Doğruluk tanımları değişiklik gösterir (ör. problem çözme doğruluğu, bilgi erişim doğruluğu, kullanıcı memnuniyeti). İlk adım, ajanınız için başarının ne anlama geldiğini tanımlamaktır. Doğruluğu otomatik kontroller, değerlendirme puanları veya görev tamamlama etiketleri aracılığıyla izleyebilirsiniz. Örneğin, izleri "başarılı" veya "başarısız" olarak işaretleyebilirsiniz. 

**Otomatik Değerlendirme Metrikleri:** Otomatik değerlendirmeler de ayarlayabilirsiniz. Örneğin, ajanın çıktısını yararlı veya doğru olup olmadığı gibi ölçütlere göre puanlamak için bir LLM kullanabilirsiniz. Ayrıca ajanın farklı yönlerini puanlamanıza yardımcı olan çeşitli açık kaynak kütüphaneler de vardır. Örneğin, [RAGAS](https://docs.ragas.io/) RAG ajanları için veya [LLM Guard](https://github.com/protectai/llm-guard) zararlı dili ya da istem enjeksiyonunu tespit etmek için. 

Uygulamada, bu metriklerin bir arada kullanılması yapay zekâ ajanının sağlığını en kapsamlı biçimde değerlendirmeyi sağlar. Bu bölümdeki [örnek not defterinde](./code_samples/10-expense_claim-demo.ipynb), bu metriklerin gerçek örneklerde nasıl göründüğünü göstereceğiz; ancak önce tipik bir değerlendirme iş akışının nasıl göründüğünü öğreneceğiz.

## Ajanınızı Enstrümante Edin

İzleme verilerini toplamak için kodunuzu enstrümante etmeniz gerekir. Amaç, gözlemlenebilirlik platformu tarafından yakalanabilen, işlenebilen ve görselleştirilebilen izler ve metrikler üretmesi için ajan kodunu enstrümante etmektir.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) LLM gözlemlenebilirliği için sektör standardı olarak öne çıkmıştır. Telemetri verileri oluşturmak, toplamak ve dışa aktarmak için bir dizi API, SDK ve araç sağlar. 

Mevcut ajan çerçevelerini sarmalayan ve OpenTelemetry aralıklarını bir gözlemlenebilirlik aracına aktarmayı kolaylaştıran birçok enstrümantasyon kütüphanesi vardır. Microsoft Agent Framework, OpenTelemetry ile yerel olarak tümleşiktir. Aşağıda bir MAF ajanının nasıl enstrümante edileceğine dair bir örnek verilmiştir:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Bu bölümdeki [örnek not defteri](./code_samples/10-expense_claim-demo.ipynb) MAF ajanınızı nasıl enstrümante edeceğinizi gösterecektir.

**Aralıkları Elle Oluşturma:** Enstrümantasyon kütüphaneleri iyi bir temel sunsa da daha ayrıntılı veya özel bilgilere ihtiyaç duyulan durumlar sıkça görülür. Özel uygulama mantığı eklemek için aralıkları elle oluşturabilirsiniz. Daha da önemlisi, bu aralıkları özel özniteliklerle zenginleştirebilirsiniz (etiketler veya meta veriler olarak da bilinir). Bu öznitelikler işletmeye özgü verileri, ara hesaplamaları veya hata ayıklama ya da analiz için yararlı olabilecek bağlamları içerebilir; örneğin `user_id`, `session_id`ya da `model_version`.

Şunları kullanarak iz ve aralıkları elle oluşturma örneği: [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ajan Değerlendirmesi

Gözlemlenebilirlik bize metrikler sağlar; değerlendirme ise bu verileri analiz etme (ve testler gerçekleştirme) sürecidir; böylece bir yapay zekâ ajanının ne kadar iyi performans gösterdiğini ve nasıl iyileştirilebileceğini belirleriz. Başka bir deyişle, bu izlere ve metriklere sahip olduğunuzda ajanı değerlendirmek ve karar vermek için bunları nasıl kullanırsınız? 

Yapay zekâ ajanları çoğu zaman belirlenimci olmadığından ve zaman içinde değişebildiğinden düzenli değerlendirme önemlidir (güncellemeler veya model davranışındaki sapmalar nedeniyle) – değerlendirme olmazsa "akıllı ajanınızın" işini gerçekten iyi yapıp yapmadığını veya performansının gerileyip gerilemediğini bilemezsiniz.

Yapay zekâ ajanları için iki değerlendirme kategorisi vardır: **çevrimiçi değerlendirme** ve **çevrimdışı değerlendirme**. Her ikisi de değerlidir ve birbirini tamamlar. Genellikle çevrimdışı değerlendirmeyle başlarız; çünkü herhangi bir ajanı dağıtmadan önce atılması gereken asgari adım budur.

### Çevrimdışı Değerlendirme

![Langfuse'daki veri kümesi öğeleri](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Bu, ajanın genellikle canlı kullanıcı sorguları yerine test veri kümeleri kullanılarak kontrollü bir ortamda değerlendirilmesini içerir. Beklenen çıktıyı veya doğru davranışı bildiğiniz, özenle hazırlanmış veri kümelerini kullanır ve ardından ajanınızı bunlar üzerinde çalıştırırsınız. 

Örneğin, matematik problemlerini çözen bir ajan oluşturduysanız yanıtları bilinen 100 problemden oluşan bir [test veri kümeniz](https://huggingface.co/datasets/openai/gsm8k) olabilir. Çevrimdışı değerlendirme genellikle geliştirme sırasında yapılır (ve CI/CD hatlarının) bir parçası olarak iyileştirmeleri kontrol etmek veya gerilemeleri önlemek için kullanılabilir. Avantajı, **tekrarlanabilir olması ve temel doğrular elinizde bulunduğu için net doğruluk metrikleri elde edebilmenizdir**. Ayrıca kullanıcı sorgularını simüle edip ajanın yanıtlarını ideal yanıtlarla karşılaştırabilir veya yukarıda açıklanan otomatik metrikleri kullanabilirsiniz. 

Çevrimdışı değerlendirmenin temel zorluğu, test veri kümenizin kapsamlı ve güncel olmasını sağlamaktır: ajan sabit bir test kümesinde iyi performans gösterebilir, ancak üretimde çok farklı sorgularla karşılaşabilir. Bu nedenle test kümelerini, gerçek dünya senaryolarını yansıtan yeni uç durumlar ve örneklerle güncel tutmalısınız. Küçük "duman testi" örnekleri ile daha büyük değerlendirme kümelerinin bir arada kullanılması yararlıdır: hızlı kontroller için küçük kümeler, daha kapsamlı performans metrikleri içinse büyük kümeler.

### Çevrimiçi Değerlendirme 

![Gözlemlenebilirlik metriklerine genel bakış](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Bu, ajanın canlı ve gerçek dünya ortamında, yani üretimde gerçek kullanım sırasında değerlendirilmesini ifade eder. Çevrimiçi değerlendirme, ajanın gerçek kullanıcı etkileşimlerindeki performansını izlemeyi ve sonuçları sürekli analiz etmeyi içerir. 

Örneğin, canlı trafikte başarı oranlarını, kullanıcı memnuniyeti puanlarını veya diğer metrikleri izleyebilirsiniz. Çevrimiçi değerlendirmenin avantajı, **laboratuvar ortamında öngöremeyebileceğiniz durumları yakalamasıdır** – zaman içinde model kaymasını gözlemleyebilirsiniz (girdi örüntüleri değiştikçe ajanın etkinliği azalırsa) ve test verilerinizde bulunmayan beklenmedik sorguları veya durumları fark edebilirsiniz. Bu, ajanın gerçek dünyadaki davranışının doğru bir resmini sunar. 

Çevrimiçi değerlendirme genellikle daha önce ele alınan dolaylı ve açık kullanıcı geri bildirimlerini toplamayı ve muhtemelen gölge testleri veya/A/B testleri (yürütmeyi içerir; bu testlerde ajanın yeni sürümü, eskisiyle karşılaştırılmak üzere paralel çalışır). Zorluk, canlı etkileşimler için güvenilir etiketler veya puanlar elde etmenin güç olabilmesidir; kullanıcı geri bildirimlerine veya sonraki aşamalardaki metriklere güvenmeniz gerekebilir (örneğin kullanıcının sonuca tıklayıp tıklamadığı). 

### İkisini Birleştirme

Çevrimiçi ve çevrimdışı değerlendirmeler birbirini dışlamaz; birbirlerini büyük ölçüde tamamlarlar. Çevrimiçi izleme sırasında elde edilen içgörüler (ör. ajanın başarısız olduğu yeni kullanıcı sorgusu türleri) çevrimdışı test veri kümelerini genişletmek ve iyileştirmek için kullanılabilir. Bunun tersine, çevrimdışı testlerde iyi performans gösteren ajanlar daha güvenle dağıtılıp çevrimiçi izlenebilir. 

Aslında birçok ekip şu döngüyü benimser: 

_çevrimdışı değerlendir -> dağıt -> çevrimiçi izle -> yeni hata durumlarını topla -> çevrimdışı veri kümesine ekle -> ajanı iyileştir -> tekrarla_.

## Yaygın Sorunlar

Yapay zekâ ajanlarını üretime dağıtırken çeşitli zorluklarla karşılaşabilirsiniz. Aşağıda bazı yaygın sorunlar ve olası çözümleri yer almaktadır:

| **Sorun**    | **Olası Çözüm**   |
| ------------- | ------------------ |
| Yapay zekâ ajanı görevleri tutarlı biçimde yerine getirmiyor | - Yapay zekâ ajanına verilen istemi iyileştirin; hedefleri açıkça belirtin.<br>- Görevleri alt görevlere bölmenin ve bunları birden fazla ajanla yürütmenin nerede yararlı olabileceğini belirleyin. |
| Yapay zekâ ajanı sürekli döngülere giriyor  | - Ajanın süreci ne zaman durduracağını bilmesi için net sonlandırma koşullarınız olduğundan emin olun.<br>Akıl yürütme ve planlama gerektiren karmaşık görevlerde, akıl yürütme görevleri için özelleştirilmiş daha büyük bir model kullanın. |
| Yapay zekâ ajanının araç çağrıları iyi performans göstermiyor   | - Aracın çıktısını ajan sisteminin dışında test edip doğrulayın.<br>- Araçların tanımlı parametrelerini, istemlerini ve adlandırmalarını iyileştirin.  |
| Çoklu ajan sistemi tutarlı performans göstermiyor | - Her ajana verilen istemleri iyileştirerek bunların özgül ve birbirinden farklı olmasını sağlayın.<br>- Hangi ajanın uygun olduğunu belirlemesi için bir "yönlendirme" veya denetleyici ajan kullanan hiyerarşik bir sistem oluşturun. |

Bu sorunların çoğu, gözlemlenebilirlik kullanılarak daha etkili biçimde belirlenebilir. Daha önce ele aldığımız izler ve metrikler, ajan iş akışının tam olarak hangi noktasında sorun çıktığını belirlemeye yardımcı olur; böylece hata ayıklama ve optimizasyon çok daha verimli hâle gelir.

## Maliyetleri Yönetme

Yapay zekâ ajanlarını üretime dağıtmanın maliyetlerini yönetmek için kullanabileceğiniz bazı stratejiler şunlardır:

**Daha Küçük Modeller Kullanma:** Küçük Dil Modelleri (SLM'ler) belirli ajan tabanlı kullanım senaryolarında iyi performans gösterebilir ve maliyetleri önemli ölçüde azaltabilir. Daha önce belirtildiği gibi, bir SLM'nin kullanım senaryonuzda ne kadar iyi performans göstereceğini anlamanın en iyi yolu, daha büyük modellere kıyasla performansı belirlemek ve karşılaştırmak için bir değerlendirme sistemi oluşturmaktır. Niyet sınıflandırma veya parametre çıkarma gibi daha basit görevlerde SLM kullanmayı, karmaşık akıl yürütme içinse daha büyük modelleri ayırmayı düşünün.

**Yönlendirici Model Kullanma:** Benzer bir strateji, farklı model türlerinden ve boyutlarından yararlanmaktır. İstekleri karmaşıklıklarına göre en uygun modellere yönlendirmek için bir LLM/SLM veya sunucusuz işlev kullanabilirsiniz. Bu, doğru görevlerde performansı korurken maliyetleri düşürmeye de yardımcı olur. Örneğin, basit sorguları daha küçük ve hızlı modellere yönlendirin; pahalı büyük modelleri yalnızca karmaşık akıl yürütme görevlerinde kullanın.

**Yanıtları Önbelleğe Alma:** Yaygın istekleri ve görevleri belirleyip bunlara, ajan tabanlı sisteminizden geçmeden önce yanıt vermek, benzer isteklerin sayısını azaltmanın iyi bir yoludur. Hatta daha temel yapay zeka modellerini kullanarak bir isteğin önbelleğe alınmış isteklerinize ne kadar benzediğini belirleyen bir akış da uygulayabilirsiniz. Bu strateji, sık sorulan sorular veya yaygın iş akışları için maliyetleri önemli ölçüde azaltabilir.

## Bunun pratikte nasıl işlediğine bakalım

Çalıştırmak için [Foundry değerlendirme not defterini](./code_samples/10-python-agent-framework.ipynb), [kurs kurulumunu](../00-course-setup/README.md#verify-your-setup). Değerlendiricisi aynı model dağıtımını kullanır ve harici bir telemetri hizmeti gerektirmez.

Bu bölümün [örnek not defterinde](./code_samples/10-expense_claim-demo.ipynb), ajanımızı izlemek ve değerlendirmek için gözlemlenebilirlik araçlarını nasıl kullanabileceğimize dair örnekler göreceğiz.


### Üretimdeki Yapay Zeka Ajanları Hakkında Başka Sorularınız mı Var?

Diğer öğrencilerle tanışmak, danışma saatlerine katılmak ve yapay zeka ajanlarıyla ilgili sorularınıza yanıt bulmak için [Microsoft Foundry Discord sunucusuna](https://discord.com/invite/ATgtXmAS5D) katılın.

## Yayına almaya hazır mısınız?

Artık bir ajanı izlerle, aralıklarla ve metriklerle nasıl gözlemleyeceğinizi; çevrimdışı ve çevrimiçi olarak nasıl değerlendireceğinizi biliyorsunuz. Bu fikirler, 16. Ders'teki ölçekli dağıtım da dahil olmak üzere sonraki derslerde birbirinin üzerine inşa edilir. Üretim uygulamalarını tek bir ajan üzerinde bir araya getiren, uçtan uca ve ayrı bir kurs için şuraya göz atın:

**[Yapay Zeka Ajanlarını Sıfırdan Üretime Oluşturma](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** tek bir örnek üzerinden sırayla takip edilmek üzere tasarlanmıştır: bir **Geliştirici İşe Alıştırma ajanı**. Bu ajanı tüm yaşam döngüsünden geçirir:

- **Tasarlama**, ardından **Microsoft Agent Framework ile** oluşturma.
- **Değerlendirme** bu dersteki çevrimdışı ve çevrimiçi değerlendirme fikirlerini uygulayarak Microsoft Foundry'de.
- **Dağıtım** barındırılan bir ajan olarak gerçekleştirip üretime hazır hâle getirme: yönetişim, bellek, MCP üzerinden bir araç kutusu ve A2A.

Bu kurs, üretim kavramlarını birden fazla derste tanıtırken Zero To Production, bunları tek bir ajanla uçtan uca bir yolculukta bir araya getirir.

## Önceki Ders

[Üstbiliş Tasarım Deseni](../09-metacognition/README.md)

## Sonraki Ders

[Ajan Protokolleri](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->