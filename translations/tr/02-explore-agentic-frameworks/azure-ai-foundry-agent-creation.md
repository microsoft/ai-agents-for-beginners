# Microsoft Foundry'de bir aracı oluşturma

Bu alıştırmada, bir Microsoft Foundry projesinde istem aracısı oluşturup kurgusal uçuş bilgileriyle test edeceksiniz. Foundry, modelin, yönergelerin ve araçların bir sürümünü depolar; ardından siz çağırdığınızda istem aracısı döngüsünü çalıştırır. Bu alıştırma gerçek bir hava yolu şirketine bağlanmaz veya uçak bileti ayırtmaz.

## Önkoşullar

- Bir Azure aboneliği ve dağıtılmış bir sohbet modeline sahip bir Microsoft Foundry projesi.
- Projede **Foundry Kullanıcısı** rolü. Oturum açmak ve erişimi doğrulamak için [Kurs Kurulumu](../00-course-setup/README.md) yönergelerini izleyin.
- Projenizin bölgesinde kullanılabilir bir model dağıtımı. Model çağrıları ücrete tabi olabilir.

## İstem aracısı oluşturma

1. [Microsoft Foundry](https://ai.azure.com) sayfasını açın ve projenizi seçin.
2. Proje ana sayfasında, **Bir aracı oluştur** bölümünün altında **Aracı oluştur**'u seçin.
3. `flight-assistant-demo` gibi benzersiz bir aracı adı girin.
4. Dağıtılmış bir model seçin.
5. Aşağıdakine benzer yönergeler ekleyin:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Aracı oyun alanını açmak için **Oluştur**'u seçin. İstenirse aracı tanımını gözden geçirip kaydedin.

## Birden çok turlu konuşmayı test etme

1. Şunu sorun: `What time does Northstar 204 depart?`
2. Bir takip sorusu sorun: `Which cities does it connect?`
3. Aracının kurgusal yönergelerden yanıt verdiğini ve aynı konuşmadaki takip sorusunu anladığını doğrulayın.

Aracının gerçek zamanlı uçuş verileri yoktur. Yanıtları, yönergelerle desteklenen bir istem aracısının nasıl davrandığını gösterir; seyahat bilgisi değildir.

## Microsoft Copilot harness önizlemesini deneme

Microsoft Copilot harness, ayrı bir aracı türü değil, **yeni bir istem aracısı** için isteğe bağlı bir çalışma zamanıdır. Portalda denemek için başka bir istem aracısı oluşturun ve oluşturma sırasında **Microsoft Copilot harness'i kullan**'ı seçin. Geçerli önizlemede mevcut bir aracıyı bu çalışma zamanına geçiremezsiniz.

Projenin desteklenen bir bölgede bulunması ve akıl yürütmeyi ve araç çağırmayı destekleyen bir modele sahip olması gerekir. Önizlemede, hizmet ve kuruluş ilkelerine tabi olarak yalıtılmış çalışma alanı araçları varsayılan olarak etkinleştirilir. Kurgusal verilerle test edin, [Copilot harness kılavuzu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) içindeki önizleme sınırlamalarını inceleyin ve bu önizlemeyi üretim iş yüklerinde kullanmayın.

SDK yoluyla ilgili olarak, çalıştırılabilir [istem aracısı harness örneğine](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) bakın. Bu örnek benzersiz adla bir aracı oluşturur, aracı kapsamında bir Responses uç noktası üzerinden çağırır ve konuşmayı ve aracıyı kaldırır.

## Kendi kodunuza ihtiyacınız olduğunda barındırılan aracı seçme

Barındırılan aracı, farklı bir dağıtım yoludur: uygulama kodunu ve çerçevesini siz sağlarsınız, Foundry ise ortaya çıkan hizmeti çalıştırır. Dağıtım için ek proje izinleri ve hizmet kurulumu gerekir; bir istem aracısı tanımı veya tek başına yerel bir `ResponsesHostServer` kod dağıtmaz.

Güncel [barındırılan aracı hızlı başlangıç kılavuzunu](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ve [Microsoft Agent Framework Responses örneğini](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) izleyin. Bu kaynaklarda proje izinleri, model ve izleme önkoşulları, dağıtım, çağırma ve temizleme adımları belgelenmiştir. Yerel çerçeve aracıları ile dağıtılmış aracılar arasındaki fark için [16. Ders](../16-deploying-scalable-agents/README.md) bölümüne bakın.

## Temizleme

Artık ihtiyacınız yoksa yalnızca oluşturduğunuz demo aracısını silin. Diğer derslerde veya öğrenciler tarafından kullanılıyorsa paylaşılan projeyi ve model dağıtımını koruyun. SDK harness örneği, oluşturduğu sürümü ve konuşmayı otomatik olarak kaldırır.

## Ek okuma

- [İstem aracısı oluşturma](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry'de istem aracıları](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [İstem aracılarıyla Microsoft Copilot harness'i kullanma (önizleme)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Barındırılan bir aracı dağıtma](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry rol tabanlı erişim denetimi](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->