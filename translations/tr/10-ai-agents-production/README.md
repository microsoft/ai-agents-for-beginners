# Üretimdeki Yapay Zekâ Ajanları: Gözlemlenebilirlik ve Değerlendirme

[![Üretimdeki Yapay Zekâ Ajanları](../../../translated_images/tr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Yapay zekâ ajanları deneysel prototiplerden gerçek dünya uygulamalarına geçtikçe davranışlarını anlama, performanslarını izleme ve çıktılarını sistematik olarak değerlendirme becerisi önem kazanır.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları/anlayabileceksiniz:
- Ajan gözlemlenebilirliği ve değerlendirmesinin temel kavramları
- Ajanların performansını, maliyetlerini ve etkililiğini iyileştirme teknikleri
- Yapay zekâ ajanlarınızı sistematik olarak neyin ve nasıl değerlendirileceği
- Yapay zekâ ajanlarını üretime dağıtırken maliyetlerin nasıl kontrol edileceği
- Microsoft Agent Framework ile oluşturulan ajanların nasıl enstrümante edileceği

Amaç, "kara kutu" ajanlarınızı şeffaf, yönetilebilir ve güvenilir sistemlere dönüştürecek bilgiyi size kazandırmaktır.

_**Not:** Güvenli ve güvenilir Yapay Zekâ Ajanları dağıtmak önemlidir. Şu dersi de inceleyin: [Güvenilir Yapay Zekâ Ajanları Oluşturma](../06-building-trustworthy-agents/README.md) dersine de göz atın._

## İzler ve Aralıklar

Şu tür gözlemlenebilirlik araçları: [Langfuse](https://langfuse.com/) veya [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) genellikle ajan çalıştırmalarını izler ve aralıklar olarak gösterir.

- **İz** bir kullanıcı sorgusunu işleme (gibi).
- **Aralıklar** iz içindeki ayrı adımlardır (örneğin dil modeli çağrısı yapmak veya veri almak).

![Langfuse'daki iz ağacı](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Gözlemlenebilirlik olmadığında, bir yapay zekâ ajanı "kara kutu" gibi görünebilir; iç durumu ve akıl yürütmesi belirsizdir, bu da sorunları teşhis etmeyi veya performansı iyileştirmeyi zorlaştırır. Gözlemlenebilirlikle ajanlar, güven oluşturmak ve amaçlandığı gibi çalıştıklarından emin olmak açısından hayati önem taşıyan şeffaflığı sunan "cam kutulara" dönüşür. 

## Üretim Ortamlarında Gözlemlenebilirlik Neden Önemlidir?

Yapay zekâ ajanlarını üretim ortamlarına geçirmek, beraberinde yeni zorluklar ve gereksinimler getirir. Gözlemlenebilirlik artık "olsa iyi olur" denecek bir özellik değil, kritik bir yetkinliktir:

*   **Hata Ayıklama ve Temel Neden Analizi**: Bir ajan başarısız olduğunda veya beklenmeyen bir çıktı ürettiğinde, gözlemlenebilirlik araçları hatanın kaynağını belirlemek için gereken izleri sağlar. Bu, birden fazla LLM çağrısı, araç etkileşimi ve koşullu mantık içerebilen karmaşık ajanlarda özellikle önemlidir.
*   **Gecikme ve Maliyet Yönetimi**: Yapay zekâ ajanları genellikle token veya çağrı başına ücretlendirilen LLM'lere ve diğer harici API'lere dayanır. Gözlemlenebilirlik, bu çağrıların hassas biçimde izlenmesini sağlayarak aşırı yavaş veya pahalı işlemlerin belirlenmesine yardımcı olur. Böylece ekipler istemleri iyileştirebilir, daha verimli modeller seçebilir veya iş akışlarını yeniden tasarlayarak operasyonel maliyetleri yönetebilir ve iyi bir kullanıcı deneyimi sağlayabilir.
*   **Güven, Emniyet ve Uyumluluk**: Birçok uygulamada ajanların güvenli ve etik davranmasını sağlamak önemlidir. Gözlemlenebilirlik, ajan eylemlerinin ve kararlarının denetim izini sunar. Bu iz; istem enjeksiyonu, zararlı içerik üretimi veya kişisel olarak tanımlanabilir bilgilerin yanlış işlenmesi gibi sorunları saptamak ve azaltmak için kullanılabilir (PII). Örneğin, bir ajanın neden belirli bir yanıt verdiğini veya belirli bir aracı kullandığını anlamak için izleri inceleyebilirsiniz.
*   **Sürekli İyileştirme Döngüleri**: Gözlemlenebilirlik verileri, yinelemeli bir geliştirme sürecinin temelidir. Ekipler, ajanların gerçek dünyadaki performansını izleyerek iyileştirme alanlarını belirleyebilir, modelleri ince ayar yapmak için veri toplayabilir ve değişikliklerin etkisini doğrulayabilir. Böylece çevrimiçi değerlendirmeden elde edilen üretim içgörülerinin çevrimdışı deneme ve iyileştirmeye yön verdiği bir geri bildirim döngüsü oluşur ve ajan performansı giderek artar.

## İzlenecek Temel Ölçümler

Ajan davranışını izlemek ve anlamak için çeşitli ölçümler ve sinyaller takip edilmelidir. Belirli ölçümler ajanın amacına göre değişebilse de bazıları her durumda önemlidir.

Gözlemlenebilirlik araçlarının izlediği en yaygın ölçümlerden bazıları şunlardır:

**Gecikme:** Ajan ne kadar hızlı yanıt veriyor? Uzun bekleme süreleri kullanıcı deneyimini olumsuz etkiler. Ajan çalıştırmalarını izleyerek görevlerin ve ayrı adımların gecikmesini ölçmelisiniz. Örneğin, tüm model çağrıları 20 saniye süren bir ajan, daha hızlı bir model kullanılarak veya model çağrıları paralel çalıştırılarak hızlandırılabilir.

**Maliyetler:** Ajan çalıştırması başına maliyet nedir? Yapay zekâ ajanları, token başına ücretlendirilen LLM çağrılarına veya harici API'lere dayanır. Sık araç kullanımı ya da birden fazla istem maliyetleri hızla artırabilir. Örneğin, bir ajan kalitede küçük bir iyileşme için LLM'yi beş kez çağırıyorsa, maliyetin buna değip değmediğini veya çağrı sayısını azaltıp daha ucuz bir model kullanıp kullanamayacağınızı değerlendirmelisiniz. Gerçek zamanlı izleme, beklenmedik artışları belirlemeye de yardımcı olabilir (ör. aşırı API döngülerine neden olan hatalar).

**İstek Hataları:** Ajan kaç isteği başarısız tamamladı? Buna API hataları veya başarısız araç çağrıları dahil olabilir. Üretimde bu tür durumlara karşı ajanın dayanıklılığını artırmak için geri dönüş mekanizmaları veya yeniden denemeler ayarlayabilirsiniz. Örneğin, LLM sağlayıcısı A devre dışı kalırsa yedek olarak LLM sağlayıcısı B'ye geçebilirsiniz.

**Kullanıcı Geri Bildirimi:** Doğrudan kullanıcı değerlendirmeleri uygulamak değerli içgörüler sağlar. Bu, açık puanlamaları içerebilir (👍beğeni/👎beğenmeme, ⭐1-5 yıldız) veya yazılı yorumlar. Sürekli olumsuz geri bildirimler sizi uyarmalıdır; çünkü bu, ajanın beklendiği gibi çalışmadığının bir işaretidir. 

**Örtük Kullanıcı Geri Bildirimi:** Kullanıcı davranışları, açık puanlar olmasa bile dolaylı geri bildirim sağlar. Buna soruyu hemen yeniden ifade etme, sorguları tekrarlama veya yeniden deneme düğmesine tıklama dahil olabilir. Örneğin, kullanıcıların aynı soruyu tekrar tekrar sorduğunu görüyorsanız bu, ajanın beklendiği gibi çalışmadığının işaretidir.

**Doğruluk:** Ajan ne sıklıkla doğru veya arzu edilen çıktılar üretiyor? Doğruluk tanımları değişiklik gösterir (ör. problem çözme doğruluğu, bilgi erişim doğruluğu, kullanıcı memnuniyeti). İlk adım, ajanınız için başarının neye benzediğini tanımlamaktır. Doğruluğu otomatik kontroller, değerlendirme puanları veya görev tamamlama etiketleri aracılığıyla izleyebilirsiniz. Örneğin, izleri "başarılı" veya "başarısız" olarak işaretleyebilirsiniz. 

**Otomatik Değerlendirme Ölçümleri:** Otomatik değerlendirmeler de ayarlayabilirsiniz. Örneğin, ajanın çıktısının yararlı, doğru olup olmadığını puanlamak için bir LLM kullanabilirsiniz. Ajanın farklı yönlerini puanlamaya yardımcı olan çeşitli açık kaynak kitaplıklar da vardır. Örn. [RAGAS](https://docs.ragas.io/) RAG ajanları için veya [LLM Guard](https://github.com/protectai/llm-guard) zararlı dili ya da istem enjeksiyonunu tespit etmek için. 

Uygulamada, bu ölçümlerin bir birleşimi yapay zekâ ajanının durumunu en kapsamlı biçimde gösterir. Bu bölümlerdeki [örnek not defterinde](./code_samples/10-expense_claim-demo.ipynb), bu ölçümlerin gerçek örneklerde nasıl göründüğünü göstereceğiz; ancak önce tipik bir değerlendirme iş akışının nasıl göründüğünü öğreneceğiz.

## Ajanınızı Enstrümante Edin

İzleme verilerini toplamak için kodunuzu enstrümante etmeniz gerekir. Amaç, gözlemlenebilirlik platformu tarafından yakalanabilecek, işlenebilecek ve görselleştirilebilecek izler ve ölçümler üretmesi için ajan kodunu enstrümante etmektir.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) LLM gözlemlenebilirliği için sektör standardı olarak öne çıkmıştır. Telemetri verileri oluşturmak, toplamak ve dışa aktarmak için API'ler, SDK'lar ve araçlardan oluşan bir küme sunar. 

Mevcut ajan çerçevelerini saran ve OpenTelemetry aralıklarını gözlemlenebilirlik araçlarına aktarmayı kolaylaştıran birçok enstrümantasyon kitaplığı vardır. Microsoft Agent Framework, OpenTelemetry ile yerel olarak tümleşiktir. Aşağıda bir MAF ajanının enstrümante edilmesine ilişkin bir örnek verilmiştir:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Bu [örnek not defteri](./code_samples/10-expense_claim-demo.ipynb) bu bölümde MAF ajanınızı nasıl enstrümante edeceğinizi gösterecek.

**Elle Aralık Oluşturma:** Enstrümantasyon kitaplıkları iyi bir temel sunsa da, daha ayrıntılı veya özel bilgilere ihtiyaç duyulan durumlar sık görülür. Özel uygulama mantığı eklemek için aralıkları elle oluşturabilirsiniz. Daha da önemlisi, bu aralıkları özel özniteliklerle zenginleştirebilir; öznitelikleri otomatik olarak veya elle oluşturulmuş aralıklara ekleyebilirsiniz (etiketler veya meta veriler olarak da bilinir). Bu öznitelikler işletmeye özgü verileri, ara hesaplamaları veya hata ayıklama ya da analiz için yararlı olabilecek tüm bağlamları içerebilir; örneğin `user_id`, `session_id`veya `model_version`.

Şununla izleri ve aralıkları elle oluşturmaya ilişkin örnek: [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ajan Değerlendirmesi

Gözlemlenebilirlik bize ölçümler sunar; değerlendirme ise bu verileri analiz etme (ve testleri yürütme) sürecidir; amacı, bir yapay zekâ ajanının ne kadar iyi performans gösterdiğini ve nasıl iyileştirilebileceğini belirlemektir. Başka bir deyişle, bu izlere ve ölçümlere sahip olduktan sonra bunları ajanı değerlendirmek ve karar vermek için nasıl kullanırsınız? 

Düzenli değerlendirme önemlidir; çünkü yapay zekâ ajanları genellikle deterministik değildir ve zaman içinde değişebilir (güncellemeler veya model davranışındaki kaymalar nedeniyle) —değerlendirme yapmazsanız "akıllı ajanınızın" işini gerçekten iyi yapıp yapmadığını ya da performansının gerileyip gerilemediğini bilemezsiniz.

Yapay zekâ ajanları için iki değerlendirme kategorisi vardır: **çevrimiçi değerlendirme** ve **çevrimdışı değerlendirme**. Her ikisi de değerlidir ve birbirini tamamlar. Genellikle çevrimdışı değerlendirmeyle başlarız; çünkü herhangi bir ajanı dağıtmadan önce gereken asgari adım budur.

### Çevrimdışı Değerlendirme

![Langfuse'daki veri kümesi öğeleri](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Bu, ajanın canlı kullanıcı sorguları yerine genellikle test veri kümeleri kullanılarak kontrollü bir ortamda değerlendirilmesini içerir. Beklenen çıktıyı veya doğru davranışı bildiğiniz, özenle seçilmiş veri kümeleri kullanır ve ardından ajanınızı bunlar üzerinde çalıştırırsınız. 

Örneğin, matematik problemlerini çözen bir ajan geliştirdiyseniz yanıtları bilinen 100 problemden oluşan bir [test veri kümeniz](https://huggingface.co/datasets/openai/gsm8k) olabilir. Çevrimdışı değerlendirme genellikle geliştirme sırasında yapılır (ve CI/CD işlem hatlarının bir parçası olabilir) ; böylece iyileştirmeleri kontrol edebilir veya gerilemeleri önleyebilirsiniz. Bunun yararı, **yinelenebilir olması ve temel doğrulara sahip olduğunuz için net doğruluk ölçümleri elde edebilmenizdir**. Ayrıca kullanıcı sorgularını simüle edip ajanın yanıtlarını ideal yanıtlarla karşılaştırabilir veya yukarıda açıklanan otomatik ölçümleri kullanabilirsiniz. 

Çevrimdışı değerlendirmenin temel zorluğu, test veri kümenizin kapsamlı ve güncel kalmasını sağlamaktır: ajan sabit bir test kümesinde iyi performans gösterebilir, ancak üretimde çok farklı sorgularla karşılaşabilir. Bu nedenle, gerçek dünya senaryolarını yansıtan yeni uç durumlar ve örneklerle test kümelerini güncel tutmalısınız. Küçük "duman testi" örnekleriyle daha büyük değerlendirme kümelerinin bir karışımını kullanmak yararlıdır: hızlı kontroller için küçük kümeler, daha kapsamlı performans ölçümleri içinse daha büyük kümeler.

### Çevrimiçi Değerlendirme 

![Gözlemlenebilirlik ölçümlerine genel bakış](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Bu, ajanın canlı ve gerçek dünya ortamında, yani üretimdeki fiilî kullanımı sırasında değerlendirilmesini ifade eder. Çevrimiçi değerlendirme, ajanın gerçek kullanıcı etkileşimlerindeki performansını izlemeyi ve sonuçları sürekli analiz etmeyi içerir. 

Örneğin, canlı trafikte başarı oranlarını, kullanıcı memnuniyeti puanlarını veya diğer ölçümleri izleyebilirsiniz. Çevrimiçi değerlendirmenin avantajı, **laboratuvar ortamında öngöremeyeceğiniz durumları yakalamasıdır** —zaman içinde model kaymasını gözlemleyebilirsiniz (girdi örüntüleri değiştikçe ajanın etkililiği azalırsa) ve test verilerinizde bulunmayan beklenmedik sorguları veya durumları yakalayabilirsiniz. Bu, ajanın gerçek dünyada nasıl davrandığına dair doğru bir tablo sunar. 

Çevrimiçi değerlendirme, daha önce ele alındığı gibi genellikle örtük ve açık kullanıcı geri bildirimlerinin toplanmasını ve muhtemelen gölge testleri ya da A/B testleri (yürütülmesini içerir; bu testlerde ajanın yeni bir sürümü eskisiyle karşılaştırmak için paralel çalışır). Buradaki zorluk, canlı etkileşimler için güvenilir etiketler veya puanlar elde etmenin güç olabilmesidir; kullanıcı geri bildirimlerine veya sonraki aşama ölçümlerine güvenmeniz gerekebilir (ör. kullanıcının sonuca tıklayıp tıklamadığı). 

### İkisini Birleştirme

Çevrimiçi ve çevrimdışı değerlendirmeler birbirini dışlamaz; aksine birbirini büyük ölçüde tamamlar. Çevrimiçi izlemeden elde edilen içgörüler (ör. ajanın başarısız olduğu yeni kullanıcı sorgusu türleri) çevrimdışı test veri kümelerini genişletmek ve iyileştirmek için kullanılabilir. Tersine, çevrimdışı testlerde iyi performans gösteren ajanlar daha fazla güvenle dağıtılıp çevrimiçi izlenebilir. 

Aslında birçok ekip şu döngüyü benimser: 

_çevrimdışı değerlendir —> dağıt —> çevrimiçi izle —> yeni başarısızlık durumlarını topla —> çevrimdışı veri kümesine ekle —> ajanı iyileştir —> tekrarla_.

## Yaygın Sorunlar

Yapay zekâ ajanlarını üretime dağıtırken çeşitli zorluklarla karşılaşabilirsiniz. İşte bazı yaygın sorunlar ve olası çözümleri:

| **Sorun**    | **Olası Çözüm**   |
| ------------- | ------------------ |
| Yapay zekâ ajanı görevleri tutarlı biçimde yerine getirmiyor | - Yapay zekâ ajanına verilen istemi iyileştirin; hedefleri açıkça belirtin.<br>- Görevleri alt görevlere bölmenin ve bunları birden fazla ajanla yürütmenin nerede yararlı olabileceğini belirleyin. |
| Yapay zekâ ajanı sürekli döngülere giriyor  | - Ajanın süreci ne zaman durduracağını bilmesi için açık sonlandırma koşulları belirleyin.<br>- Akıl yürütme ve planlama gerektiren karmaşık görevlerde, akıl yürütme görevlerinde uzmanlaşmış daha büyük bir model kullanın. |
| Yapay zekâ ajanı araç çağrıları iyi performans göstermiyor   | - Aracın çıktısını ajan sisteminin dışında test edin ve doğrulayın.<br>- Tanımlanan parametreleri, istemleri ve araç adlarını iyileştirin.  |
| Çok ajanlı sistem tutarlı performans göstermiyor | - Her ajana verilen istemleri iyileştirerek bunların özgül ve birbirinden farklı olmasını sağlayın.<br>Hangi ajanın uygun olduğunu belirlemek için bir "yönlendirme" veya denetleyici ajan kullanan hiyerarşik bir sistem kurun. |

Bu sorunların çoğu, gözlemlenebilirlik devredeyken daha etkili biçimde belirlenebilir. Daha önce ele aldığımız izler ve ölçümler, ajan iş akışında sorunların tam olarak nerede ortaya çıktığını belirlemeye yardımcı olur; böylece hata ayıklama ve optimizasyon çok daha verimli hale gelir.

## Maliyetleri Yönetme

Yapay zekâ ajanlarını üretime dağıtmanın maliyetlerini yönetmek için bazı stratejiler şunlardır:

**Daha Küçük Modelleri Kullanma:** Küçük Dil Modelleri (SLM'ler) belirli ajan tabanlı kullanım senaryolarında iyi performans gösterebilir ve maliyetleri önemli ölçüde azaltabilir. Daha önce belirtildiği gibi, bir SLM'nin kullanım senaryonuzda ne kadar iyi performans göstereceğini anlamanın en iyi yolu, daha büyük modellere kıyasla performansını belirleyip karşılaştıracak bir değerlendirme sistemi oluşturmaktır. Niyet sınıflandırma veya parametre çıkarma gibi daha basit görevlerde SLM kullanmayı, karmaşık akıl yürütme görevleri içinse daha büyük modelleri ayırmayı düşünebilirsiniz.

**Bir Yönlendirici Model Kullanma:** Benzer bir strateji, çeşitli model ve boyutlardan yararlanmaktır. İstekleri karmaşıklıklarına göre en uygun modellere yönlendirmek için bir LLM/SLM veya sunucusuz işlev kullanabilirsiniz. Bu, doğru görevlerde performansı korurken maliyetleri de azaltmaya yardımcı olur. Örneğin, basit sorguları daha küçük ve hızlı modellere yönlendirebilir, pahalı büyük modelleri yalnızca karmaşık akıl yürütme görevlerinde kullanabilirsiniz.

**Yanıtları Önbelleğe Alma:** Yaygın istekleri ve görevleri belirleyip bunlara yönelik yanıtları ajan tabanlı sisteminizden geçmeden sunmak, benzer isteklerin sayısını azaltmanın iyi bir yoludur. Daha temel yapay zekâ modellerini kullanarak bir isteğin önbelleğe alınmış isteklerinize ne kadar benzediğini belirleyen bir akış bile uygulayabilirsiniz. Bu strateji, sık sorulan sorular veya yaygın iş akışları için maliyetleri önemli ölçüde azaltabilir.

## Bunun uygulamada nasıl çalıştığını görelim

Foundry değerlendirme not defterini çalıştırmak için [Foundry değerlendirme not defterini](./code_samples/10-python-agent-framework.ipynb)şunları tamamlayın: [kurs kurulumu](../00-course-setup/README.md#verify-your-setup). Değerlendiricisi aynı model dağıtımını kullanır ve harici bir telemetri hizmeti gerektirmez.

Bu bölümün [örnek not defterinde](./code_samples/10-expense_claim-demo.ipynb), ajanımızı izlemek ve değerlendirmek için gözlemlenebilirlik araçlarını nasıl kullanabileceğimize dair örnekler göreceğiz.


### Üretimdeki Yapay Zekâ Ajanları Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrenenlerle tanışmak, danışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord sunucusuna](https://discord.com/invite/ATgtXmAS5D) katılın.

## Yayımlamaya hazır mısınız?

Artık bir ajanı izler, aralıklar ve metriklerle nasıl gözlemleyeceğinizi, çevrimdışı ve çevrimiçi olarak nasıl değerlendireceğinizi biliyorsunuz. Bu fikirler, 16. derste ölçekli dağıtım da dâhil olmak üzere sonraki derslerde birbirinin üzerine inşa edilir. Üretim uygulamalarını tek bir ajan üzerinde bir araya getiren ayrı ve baştan sona bir kurs için şuraya göz atın:

**[Yapay Zekâ Ajanlarını Sıfırdan Üretime Oluşturma](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** tek bir örneği temel alarak sırayla izlenmek üzere tasarlanmıştır: bir **Geliştirici İşe Alıştırma ajanı**. Bu ajanı yaşam döngüsünün tamamından geçirir:

- **Tasarım**, ardından **oluşturma** Microsoft Agent Framework ile.
- **Değerlendirme** Microsoft Foundry'de, bu dersteki çevrimdışı ve çevrimiçi değerlendirme fikirlerini uygulayarak.
- **Dağıtım** barındırılan bir ajan olarak ve onu üretime hazırlama: yönetişim, bellek, MCP üzerinden bir araç kutusu ve A2A.

Bu kurs üretim kavramlarını birden fazla derste tanıtırken, Zero To Production bunları tek bir ajanla baştan sona bir yolculukta bir araya getirir.

## Önceki Ders

[Üstbiliş Tasarım Deseni](../09-metacognition/README.md)

## Sonraki Ders

[Ajan Protokolleri](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->