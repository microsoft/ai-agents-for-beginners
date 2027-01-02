[![Güvenilir Yapay Zekâ Ajanları](../../../translated_images/tr/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Bu derse ait videoyu izlemek için yukarıdaki görsele tıklayın)_

# Güvenilir Yapay Zekâ Ajanları Oluşturma

## Giriş

Bu derste şunları ele alacağız:

- Güvenli ve etkili Yapay Zekâ Ajanları oluşturma ve dağıtma
- Yapay Zekâ Ajanları geliştirirken dikkate alınması gereken önemli güvenlik konuları.
- Yapay Zekâ Ajanları geliştirirken verilerin ve kullanıcı gizliliğinin nasıl korunacağı.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Yapay Zekâ Ajanları oluştururken riskleri belirleme ve azaltma.
- Verilerin ve erişimin uygun şekilde yönetilmesini sağlamak için güvenlik önlemleri uygulama.
- Veri gizliliğini koruyan ve kaliteli bir kullanıcı deneyimi sunan Yapay Zekâ Ajanları oluşturma.

## Güvenlik

Öncelikle güvenli ajan tabanlı uygulamalar oluşturmayı inceleyelim. Güvenlik, yapay zekâ ajanının tasarlandığı şekilde çalışması anlamına gelir. Ajan tabanlı uygulamalar geliştiren kişiler olarak güvenliği en üst düzeye çıkarmak için kullanabileceğimiz yöntem ve araçlar vardır:

### Sistem İletisi Çerçevesi Oluşturma

Daha önce Büyük Dil Modellerini kullanarak bir yapay zekâ uygulaması oluşturduysanız (LLM'ler), güçlü bir sistem istemi veya sistem iletisi tasarlamanın önemini bilirsiniz. Bu istemler, LLM'nin kullanıcı ve verilerle nasıl etkileşim kuracağına ilişkin meta kuralları, talimatları ve yönergeleri belirler.

Yapay Zekâ Ajanları için sistem istemi daha da önemlidir; çünkü bu ajanların, kendileri için tasarladığımız görevleri tamamlamak üzere son derece belirli talimatlara ihtiyacı vardır.

Ölçeklenebilir sistem istemleri oluşturmak için uygulamamızda bir veya daha fazla ajan oluşturmaya yönelik bir sistem ileti çerçevesi kullanabiliriz:

![Sistem İletisi Çerçevesi Oluşturma](../../../translated_images/tr/system-message-framework.3a97368c92d11d68.webp)

#### 1. Adım: Meta Sistem İletisi Oluşturma 

Meta istem, oluşturduğumuz ajanlara yönelik sistem istemlerini üretmesi için bir LLM tarafından kullanılacaktır. Gerektiğinde birden fazla ajanı verimli biçimde oluşturabilmek için bunu bir şablon olarak tasarlarız.

LLM'ye vereceğimiz meta sistem iletisine bir örnek:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2. Adım: Temel bir istem oluşturma

Sonraki adım, Yapay Zekâ Ajanını tanımlayan temel bir istem oluşturmaktır. Ajanın rolünü, tamamlayacağı görevleri ve diğer sorumluluklarını eklemelisiniz.

İşte bir örnek:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3. Adım: LLM'ye Temel Sistem İletisi Sağlama

Artık meta sistem iletisini sistem iletisi olarak, temel sistem iletimizi de girdi olarak sağlayarak bu sistem iletisini iyileştirebiliriz.

Böylece Yapay Zekâ Ajanlarımıza rehberlik etmek üzere daha iyi tasarlanmış bir sistem iletisi elde ederiz:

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

#### 4. Adım: Yineleme ve İyileştirme

Bu sistem ileti çerçevesi, birden fazla ajan için sistem iletileri oluşturmayı kolaylaştırıp ölçeklendirmenin yanı sıra sistem iletilerinizi zaman içinde iyileştirmenizi de sağlar. Tüm kullanım senaryonuz için ilk denemede işe yarayan bir sistem iletisine sahip olmanız nadirdir. Temel sistem iletisini değiştirerek küçük ayarlamalar ve iyileştirmeler yapabilmek ve bunu sistemden geçirerek sonuçları karşılaştırıp değerlendirebilmek önemlidir.

## Tehditleri Anlama

Güvenilir Yapay Zekâ Ajanları oluşturmak için ajanınıza yönelik riskleri ve tehditleri anlamak ve azaltmak önemlidir. Yapay Zekâ Ajanlarına yönelik farklı tehditlerden yalnızca bazılarına ve bunlar için daha iyi nasıl plan yapıp hazırlık gerçekleştirebileceğinize bakalım.

![Tehditleri Anlama](../../../translated_images/tr/understanding-threats.89edeada8a97fc0f.webp)

### Görev ve Talimat

**Açıklama:** Saldırganlar, istemler aracılığıyla veya girdileri manipüle ederek Yapay Zekâ Ajanının talimatlarını ya da hedeflerini değiştirmeye çalışır.

**Azaltma**: Yapay Zekâ Ajanı tarafından işlenmeden önce potansiyel olarak tehlikeli istemleri tespit etmek için doğrulama kontrolleri ve girdi filtreleri uygulayın. Bu saldırılar genellikle Ajanla sık etkileşim gerektirdiğinden, bir konuşmadaki tur sayısını sınırlamak da bu tür saldırıları önlemenin bir yoludur.

### Kritik Sistemlere Erişim

**Açıklama**: Bir Yapay Zekâ Ajanı hassas verileri depolayan sistemlere ve hizmetlere erişebiliyorsa saldırganlar, ajan ile bu hizmetler arasındaki iletişimi tehlikeye atabilir. Bunlar doğrudan saldırılar olabileceği gibi ajan üzerinden bu sistemler hakkında bilgi edinmeye yönelik dolaylı girişimler de olabilir.

**Azaltma**: Bu tür saldırıları önlemek için Yapay Zekâ Ajanları yalnızca ihtiyaç duydukları sistemlere erişebilmelidir. Ajan ile sistem arasındaki iletişim de güvenli olmalıdır. Kimlik doğrulama ve erişim denetimi uygulamak da bu bilgileri korumanın bir başka yoludur.

### Kaynakların ve Hizmetlerin Aşırı Yüklenmesi

**Açıklama:** Yapay Zekâ Ajanları görevleri tamamlamak için farklı araç ve hizmetlere erişebilir. Saldırganlar, Yapay Zekâ Ajanı üzerinden çok sayıda istek göndererek bu hizmetlere saldırabilir; bu da sistem arızalarına veya yüksek maliyetlere yol açabilir.

**Azaltma:** Bir Yapay Zekâ Ajanının bir hizmete gönderebileceği istek sayısını sınırlayan ilkeler uygulayın. Bir Yapay Zekâ Ajanıyla yapılan konuşmalardaki tur ve istek sayısını sınırlamak da bu tür saldırıları önlemenin bir başka yoludur.

### Bilgi Tabanının Zehirlenmesi

**Açıklama:** Bu saldırı türü doğrudan Yapay Zekâ Ajanını değil, ajanın kullanacağı bilgi tabanını ve diğer hizmetleri hedef alır. Yapay Zekâ Ajanının bir görevi tamamlamak için kullanacağı verilerin veya bilgilerin bozulmasını içerebilir ve bunun sonucunda kullanıcıya taraflı ya da istenmeyen yanıtlar verilebilir.

**Azaltma:** Yapay Zekâ Ajanının iş akışlarında kullanacağı verileri düzenli olarak doğrulayın. Bu tür saldırıları önlemek için verilere erişimin güvenli olduğundan ve verilerin yalnızca güvenilir kişiler tarafından değiştirildiğinden emin olun.

### Zincirleme Hatalar

**Açıklama:** Yapay Zekâ Ajanları görevleri tamamlamak için çeşitli araç ve hizmetlere erişir. Saldırganların yol açtığı hatalar, Yapay Zekâ Ajanının bağlı olduğu diğer sistemlerin arızalanmasına neden olabilir; bu da saldırının daha geniş bir alana yayılmasına ve sorunun giderilmesinin zorlaşmasına yol açar.

**Azaltma**: Bunu önlemenin bir yolu, Yapay Zekâ Ajanını doğrudan sistem saldırılarını önlemek amacıyla görevleri Docker kapsayıcısı gibi sınırlı bir ortamda gerçekleştirecek şekilde çalıştırmaktır. Belirli sistemler hata yanıtı verdiğinde yedek mekanizmalar ve yeniden deneme mantığı oluşturmak, daha büyük sistem arızalarını önlemenin bir başka yoludur.

## Döngüde İnsan

Güvenilir Yapay Zekâ Ajanı sistemleri oluşturmanın bir başka etkili yolu da insanı döngüye dâhil etmektir. Bu yaklaşım, kullanıcıların çalıştırma sırasında Ajanlara geri bildirim verebildiği bir akış oluşturur. Kullanıcılar, çalışan sürece onay vererek veya süreci sonlandırarak çok ajanlı bir sistemdeki ajanlar gibi hareket eder.

![Döngüde İnsan](../../../translated_images/tr/human-in-the-loop.5f0068a678f62f4f.webp)

Bu kavramın nasıl uygulandığını göstermek için Microsoft Agent Framework'ü kullanan bir kod parçacığı:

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

Güvenilir Yapay Zekâ Ajanları oluşturmak; dikkatli tasarım, sağlam güvenlik önlemleri ve sürekli yineleme gerektirir. Yapılandırılmış meta istem sistemleri uygulayarak, olası tehditleri anlayarak ve azaltma stratejilerini hayata geçirerek geliştiriciler hem güvenli hem de etkili Yapay Zekâ Ajanları oluşturabilir. Ayrıca, insanı döngüye dâhil eden bir yaklaşım benimsemek, riskleri en aza indirirken Yapay Zekâ Ajanlarının kullanıcı ihtiyaçlarıyla uyumlu kalmasını sağlar. Yapay zekâ gelişmeye devam ederken güvenliği, gizliliği ve etik konuları proaktif biçimde ele almak, yapay zekâ destekli sistemlere duyulan güveni ve bu sistemlerin güvenilirliğini artırmanın temel unsurlarından olacaktır.

## Kod Örnekleri

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Meta istem-sistem iletisi çerçevesinin adım adım gösterimi.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Güvenilir ajanlar için eylem öncesi onay eşikleri, risk sınıflandırması ve denetim günlükleri.

### Güvenilir Yapay Zekâ Ajanları Oluşturma Hakkında Başka Sorularınız mı Var?

Katılın: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) diğer öğrenenlerle tanışın, danışma saatlerine katılın ve Yapay Zekâ Ajanlarıyla ilgili sorularınıza yanıt alın.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry için Sorumlu Yapay Zekâ</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Microsoft Foundry'de değerlendirme ve gözlemlenebilirlik</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Güvenlik sistem iletileri</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Risk Değerlendirme Şablonu</a>

## Önceki Ders

[Ajan Tabanlı RAG](../05-agentic-rag/README.md)

## Sonraki Ders

[Planlama Tasarım Deseni](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->