[![Güvenilir Yapay Zekâ Aracıları](../../../translated_images/tr/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Bu dersin videosunu görüntülemek için yukarıdaki görsele tıklayın)_

# Güvenilir Yapay Zekâ Aracıları Oluşturma

## Giriş

Bu derste şunlar ele alınacaktır:

- Güvenli ve etkili Yapay Zekâ Aracıları oluşturma ve dağıtma
- Yapay Zekâ Aracıları geliştirirken dikkate alınması gereken önemli güvenlik noktaları.
- Yapay Zekâ Aracıları geliştirirken verilerin ve kullanıcı gizliliğinin nasıl korunacağı.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları öğrenmiş olacaksınız:

- Yapay Zekâ Aracıları oluştururken riskleri belirleme ve azaltma.
- Verilerin ve erişimin uygun şekilde yönetilmesini sağlamak için güvenlik önlemleri uygulama.
- Veri gizliliğini koruyan ve kaliteli bir kullanıcı deneyimi sunan Yapay Zekâ Aracıları oluşturma.

## Güvenlik

Öncelikle güvenli aracı tabanlı uygulamalar oluşturmaya bakalım. Güvenlik, yapay zekâ aracısının tasarlandığı şekilde çalışması demektir. Aracı tabanlı uygulamalar geliştiren kişiler olarak güvenliği en üst düzeye çıkarmak için yöntem ve araçlarımız vardır:

### Sistem İletisi Çerçevesi Oluşturma

Büyük Dil Modellerini (LLM'ler) kullanarak daha önce bir yapay zekâ uygulaması oluşturduysanız, sağlam bir sistem istemi veya sistem iletisi tasarlamanın önemini bilirsiniz. Bu istemler, LLM'nin kullanıcı ve verilerle nasıl etkileşim kuracağına ilişkin üst düzey kuralları, talimatları ve yönergeleri belirler.

Yapay Zekâ Aracıları için sistem istemi daha da önemlidir; çünkü Yapay Zekâ Aracılarının, onlar için tasarladığımız görevleri tamamlayabilmeleri için son derece özel talimatlara ihtiyacı vardır.

Ölçeklenebilir sistem istemleri oluşturmak için uygulamamızda bir veya daha fazla aracı oluşturmaya yönelik bir sistem iletisi çerçevesi kullanabiliriz:

![Sistem İletisi Çerçevesi Oluşturma](../../../translated_images/tr/system-message-framework.3a97368c92d11d68.webp)

#### Adım 1: Bir Üst Sistem İletisi Oluşturun 

Üst istem, oluşturduğumuz aracılar için sistem istemleri oluşturması amacıyla bir LLM tarafından kullanılacaktır. Gerektiğinde birden çok aracıyı verimli bir şekilde oluşturabilmek için bunu bir şablon olarak tasarlarız.

LLM'ye vereceğimiz bir üst sistem iletisi örneği:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Adım 2: Temel bir istem oluşturun

Sonraki adım, Yapay Zekâ Aracısını açıklayan temel bir istem oluşturmaktır. Aracının rolünü, tamamlayacağı görevleri ve diğer sorumluluklarını eklemelisiniz.

İşte bir örnek:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Adım 3: LLM'ye Temel Sistem İletisini Verin

Şimdi üst sistem iletisini sistem iletisi olarak ve temel sistem iletimizi sağlayarak bu sistem iletisini iyileştirebiliriz.

Böylece Yapay Zekâ Aracılarımıza yol göstermeye daha uygun tasarlanmış bir sistem iletisi elde edilir:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Adım 4: Yineleyin ve İyileştirin

Bu sistem iletisi çerçevesinin faydası, birden çok aracı için sistem iletileri oluşturmayı kolayca ölçeklendirebilmenin yanı sıra sistem iletilerinizi zaman içinde iyileştirebilmektir. Tüm kullanım durumunuz için ilk denemede işe yarayan bir sistem iletisine sahip olmanız pek olası değildir. Temel sistem iletisini değiştirerek küçük ayarlamalar ve iyileştirmeler yapabilmek ve bunu sistemden geçirerek çalıştırmak, sonuçları karşılaştırmanıza ve değerlendirmenize olanak tanır.

## Tehditleri Anlama

Güvenilir Yapay Zekâ Aracıları oluşturmak için, yapay zekâ aracınıza yönelik riskleri ve tehditleri anlamak ve azaltmak önemlidir. Yapay Zekâ Aracılarına yönelik farklı tehditlerden yalnızca bazılarına ve bunlar için daha iyi nasıl plan yapıp hazırlık yapabileceğinize bakalım.

![Tehditleri Anlama](../../../translated_images/tr/understanding-threats.89edeada8a97fc0f.webp)

### Görev ve Talimat

**Açıklama:** Saldırganlar, istemler aracılığıyla veya girdileri manipüle ederek yapay zekâ aracısının talimatlarını ya da hedeflerini değiştirmeye çalışır.

**Azaltma**: Yapay Zekâ Aracısı tarafından işlenmeden önce potansiyel olarak tehlikeli istemleri tespit etmek için doğrulama kontrolleri ve girdi filtreleri uygulayın. Bu saldırılar genellikle Aracıyla sık etkileşim gerektirdiğinden, bir konuşmadaki tur sayısını sınırlamak bu tür saldırıları önlemenin başka bir yoludur.

### Kritik Sistemlere Erişim

**Açıklama**: Bir yapay zekâ aracısı hassas verileri depolayan sistemlere ve hizmetlere erişebiliyorsa, saldırganlar aracı ile bu hizmetler arasındaki iletişimi tehlikeye atabilir. Bunlar doğrudan saldırılar olabileceği gibi aracı üzerinden bu sistemler hakkında bilgi edinmeye yönelik dolaylı girişimler de olabilir.

**Azaltma**: Bu tür saldırıları önlemek için yapay zekâ aracılarına sistemlere yalnızca ihtiyaç duydukları ölçüde erişim izni verilmelidir. Aracı ile sistem arasındaki iletişim de güvenli olmalıdır. Kimlik doğrulama ve erişim denetimi uygulamak, bu bilgileri korumanın başka bir yoludur.

### Kaynak ve Hizmetlerin Aşırı Yüklenmesi

**Açıklama:** Yapay zekâ aracıları görevleri tamamlamak için çeşitli araçlara ve hizmetlere erişebilir. Saldırganlar, Yapay Zekâ Aracısı üzerinden çok sayıda istek göndererek bu hizmetlere saldırabilir; bu da sistem arızalarına veya yüksek maliyetlere yol açabilir.

**Azaltma:** Bir yapay zekâ aracısının bir hizmete gönderebileceği istek sayısını sınırlayan ilkeler uygulayın. Konuşma turlarının ve yapay zekâ aracınıza gönderilen isteklerin sayısını sınırlamak da bu tür saldırıları önlemenin başka bir yoludur.

### Bilgi Bankasının Zehirlenmesi

**Açıklama:** Bu tür saldırılar yapay zekâ aracısını doğrudan değil, yapay zekâ aracısının kullanacağı bilgi bankasını ve diğer hizmetleri hedef alır. Bu saldırılar, yapay zekâ aracısının bir görevi tamamlamak için kullanacağı verileri veya bilgileri bozmayı içerebilir ve kullanıcıya önyargılı ya da istenmeyen yanıtlar verilmesine yol açabilir.

**Azaltma:** Yapay zekâ aracısının iş akışlarında kullanacağı verileri düzenli olarak doğrulayın. Bu tür saldırıları önlemek için bu verilere erişimin güvenli olduğundan ve yalnızca güvenilir kişiler tarafından değiştirildiğinden emin olun.

### Zincirleme Hatalar

**Açıklama:** Yapay zekâ aracıları görevleri tamamlamak için çeşitli araçlara ve hizmetlere erişir. Saldırganların neden olduğu hatalar, yapay zekâ aracısının bağlı olduğu diğer sistemlerde arızalara yol açabilir; bu da saldırının daha geniş alana yayılmasına ve sorun gidermenin zorlaşmasına neden olabilir.

**Azaltma**: Bunu önlemenin bir yolu, Yapay Zekâ Aracısını Docker kapsayıcısında görevleri gerçekleştirmek gibi sınırlı bir ortamda çalıştırarak doğrudan sistem saldırılarını önlemektir. Belirli sistemler bir hatayla yanıt verdiğinde geri dönüş mekanizmaları ve yeniden deneme mantığı oluşturmak, daha büyük sistem arızalarını önlemenin başka bir yoludur.

## İnsan Döngüde

Güvenilir Yapay Zekâ Aracısı sistemleri oluşturmanın bir başka etkili yolu da insanı döngüye dahil etmektir. Bu, kullanıcıların çalışma sırasında Aracılara geri bildirim sağlayabildiği bir akış oluşturur. Kullanıcılar, çalışan süreci onaylayarak veya sonlandırarak çok aracılı bir sistemde esasen aracı görevi görür.

![İnsan Döngüde](../../../translated_images/tr/human-in-the-loop.5f0068a678f62f4f.webp)

Bu kavramın nasıl uygulandığını gösteren, Microsoft Agent Framework kullanan bir kod parçacığı:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Sonuç

Güvenilir Yapay Zekâ Aracıları oluşturmak; dikkatli tasarım, güçlü güvenlik önlemleri ve sürekli yineleme gerektirir. Yapılandırılmış üst istem sistemleri uygulayarak, olası tehditleri anlayarak ve azaltma stratejileri kullanarak geliştiriciler hem güvenli hem de etkili yapay zekâ aracıları oluşturabilir. Ayrıca, insanı döngüye dahil eden bir yaklaşım, riskleri en aza indirirken yapay zekâ aracılarının kullanıcı ihtiyaçlarıyla uyumlu kalmasını sağlar. Yapay zekâ gelişmeye devam ettikçe güvenlik, gizlilik ve etik hususlarda proaktif bir yaklaşım sürdürmek, yapay zekâ destekli sistemlere güven ve itimat kazandırmanın anahtarı olacaktır.

## Kod Örnekleri

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Üst istem-sistem iletisi çerçevesinin adım adım gösterimi.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Güvenilir aracılar için eylem öncesi onay kapıları, risk sınıflandırması ve denetim günlüğü kaydı.

### Güvenilir Yapay Zekâ Aracıları Oluşturma Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrenenlerle tanışmak, çalışma saatlerine katılmak ve Yapay Zekâ Aracılarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) sunucusuna katılın.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry için Sorumlu Yapay Zekâ</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry'de değerlendirme ve gözlemlenebilirlik</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Güvenlik sistem iletileri</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Risk Değerlendirme Şablonu</a>

## Önceki Ders

[Aracı Tabanlı RAG](../05-agentic-rag/README.md)

## Sonraki Ders

[Planlama Tasarım Deseni](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->