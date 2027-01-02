# Microsoft Foundry'de bir aracı oluşturma

Bu alıştırmada, bir Microsoft Foundry projesinde istem aracısı oluşturup bunu kurgusal uçuş bilgileriyle test edersiniz. Foundry modelin, yönergelerin ve araçların bir sürümünü depolar, ardından aracıyı çağırdığınızda istem aracısı döngüsünü çalıştırır. Bu alıştırma gerçek bir hava yolu şirketine bağlanmaz veya uçuş rezervasyonu yapmaz.

## Ön koşullar

- Azure aboneliği ve dağıtılmış bir sohbet modelinin bulunduğu Microsoft Foundry projesi.
- Projede **Foundry Kullanıcısı** rolü. Oturum açmak ve erişimi doğrulamak için [Kurs Kurulumu](../00-course-setup/README.md) adımlarını izleyin.
- Projenizin bölgesinde kullanılabilir bir model dağıtımı. Model çağrıları ücretlendirmeye neden olabilir.

## İstem aracısı oluşturma

1. Açın [Microsoft Foundry'yi](https://ai.azure.com) ve projenizi seçin.
2. Proje ana sayfasında, **Bir aracı oluştur**, bölümünün altında **Aracı oluştur'u**.
3. seçin. Örneğin, benzersiz bir aracı adı girin: `flight-assistant-demo`.
4. Dağıtılmış bir model seçin.
5. Şu yönergeler gibi yönergeler ekleyin:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Aracı oyun alanını açmak için **Oluştur'u** seçin. İstenirse aracı tanımını gözden geçirip kaydedin.

## Çok turlu bir konuşmayı test etme

1. Şunu sorun: `What time does Northstar 204 depart?`
2. Takip sorusu olarak şunu sorun: `Which cities does it connect?`
3. Aracının kurgusal yönergelerden yanıt verdiğini ve aynı konuşmadaki takip sorusunu anladığını doğrulayın.

Aracının gerçek zamanlı uçuş verileri yoktur. Yanıtları, yönergelerle desteklenen bir istem aracısının nasıl davrandığını gösterir; seyahat bilgisi değildir.

## Microsoft Copilot harness önizlemesini deneyin

Microsoft Copilot harness, aşağıdakiler için isteğe bağlı bir çalışma zamanıdır: **yeni bir istem aracısı**, ; ayrı bir aracı türü değildir. Portalda denemek için başka bir istem aracısı oluşturun ve oluşturma sırasında **Microsoft Copilot harness'i kullan** seçeneğini belirleyin. Mevcut önizlemede var olan bir aracıyı bu çalışma zamanına geçiremezsiniz.

Proje desteklenen bir bölgede olmalı ve akıl yürütmeyi ve araç çağırmayı destekleyen bir modele sahip olmalıdır. Önizlemede, hizmet ve kuruluş ilkelerine tabi olarak yalıtılmış çalışma alanı araçları varsayılan olarak etkinleştirilir. Kurgusal verilerle test edin, önizleme sınırlamalarını [Copilot harness kılavuzunda](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)inceleyin ve bu önizlemeyi üretim iş yükleri için kullanmayın.

SDK yoluyla ilgili olarak çalıştırılabilir [istem aracısı harness örneğine](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)bakın. Örnek, benzersiz bir ada sahip bir aracı oluşturur, aracı kapsayan bir Responses uç noktası üzerinden çağırır ve konuşmayı ve aracıyı siler.

## Kendi kodunuza ihtiyaç duyduğunuzda barındırılan bir aracı seçin

Barındırılan aracı farklı bir dağıtım yoludur: uygulama kodunu ve çerçeveyi siz sağlarsınız, Foundry ise ortaya çıkan hizmeti çalıştırır. Dağıtım için ek proje izinleri ve hizmet kurulumu gerekir; istem aracısı tanımı veya yerel bir `ResponsesHostServer` tek başına kod dağıtmaz.

Güncel [barındırılan aracı hızlı başlangıç kılavuzunu](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ve [Microsoft Agent Framework Responses örneğini](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)izleyin. Bu kaynak; proje izinlerini, model ve izleme ön koşullarını, dağıtımı, çağırmayı ve temizlemeyi açıklar. Yerel çerçeve aracılarıyla dağıtılmış aracılar arasındaki fark için bkz. [Ders 16](../16-deploying-scalable-agents/README.md).

## Temizleme

Artık ihtiyacınız yoksa yalnızca oluşturduğunuz demo aracısını silin. Diğer derslerde veya öğrenciler tarafından kullanılıyorsa paylaşılan projeyi ve model dağıtımını koruyun. SDK harness örneği, oluşturduğu sürümü ve konuşmayı otomatik olarak siler.

## Daha fazla bilgi

- [İstem aracısı oluşturma](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry'deki istem aracıları](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [İstem aracılarıyla Microsoft Copilot harness'i kullanma (önizleme)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Barındırılan bir aracı dağıtma](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry rol tabanlı erişim denetimi](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->