[![Çoklu Ajan Tasarımı](../../../translated_images/tr/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_
# Yapay Zekâ Ajanlarında Üstbiliş

## Giriş

Bu [Python not defteri](./code_samples/09-python-agent-framework.ipynb) CLI oturum açma bilgilerinizle bir Foundry projesinde çalışır. [kurs kurulumunu](../00-course-setup/README.md#verify-your-setup)izleyin; aşağıdaki ayrı örnekte gösterilen API anahtarı not defteri için gerekli değildir.

Yapay zekâ ajanlarında üstbiliş dersine hoş geldiniz! Bu bölüm, yapay zekâ ajanlarının kendi düşünme süreçleri üzerine nasıl düşünebildiğini merak eden yeni başlayanlar için hazırlanmıştır. Bu dersin sonunda temel kavramları anlayacak ve yapay zekâ ajanı tasarımında üstbilişi uygulamak için pratik örneklerden yararlanabileceksiniz.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

1. Ajan tanımlarındaki akıl yürütme döngülerinin sonuçlarını anlamak.
2. Kendini düzelten ajanlara yardımcı olmak için planlama ve değerlendirme tekniklerini kullanmak.
3. Görevleri tamamlamak için kodu değiştirebilen kendi ajanlarınızı oluşturmak.

## Üstbilişe Giriş

Üstbiliş, kişinin kendi düşüncesi üzerine düşünmesini içeren üst düzey bilişsel süreçleri ifade eder. Yapay zekâ ajanları açısından bu, öz farkındalık ve geçmiş deneyimlere dayanarak eylemlerini değerlendirebilmek ve ayarlayabilmek anlamına gelir. “Düşünme üzerine düşünme” olarak da bilinen üstbiliş, ajan tabanlı yapay zekâ sistemlerinin geliştirilmesinde önemli bir kavramdır. Yapay zekâ sistemlerinin kendi iç süreçlerinin farkında olmasını ve davranışlarını buna göre izleyip düzenleyerek uyarlayabilmesini kapsar. Tıpkı ortamı okuyup bir sorunu ele alırken yaptığımız gibi. Bu öz farkındalık, yapay zekâ sistemlerinin daha iyi kararlar almasına, hataları belirlemesine ve zamanla performansını geliştirmesine yardımcı olabilir; bu da Turing testine ve yapay zekânın kontrolü ele geçirip geçirmeyeceği tartışmasına yeniden bağlanır.

Ajan tabanlı yapay zekâ sistemlerinde üstbiliş, aşağıdakiler gibi çeşitli zorlukların ele alınmasına yardımcı olabilir:
- Şeffaflık: Yapay zekâ sistemlerinin akıl yürütme süreçlerini ve kararlarını açıklayabilmesini sağlamak.
- Akıl yürütme: Yapay zekâ sistemlerinin bilgileri birleştirme ve sağlıklı kararlar verme becerisini geliştirmek.
- Uyum sağlama: Yapay zekâ sistemlerinin yeni ortamlara ve değişen koşullara uyum sağlamasına olanak tanımak.
- Algılama: Yapay zekâ sistemlerinin ortamlarından gelen verileri tanıma ve yorumlama doğruluğunu artırmak.

### Üstbiliş Nedir?

“Düşünme üzerine düşünme” olarak da bilinen üstbiliş, kişinin kendi bilişsel süreçlerine ilişkin öz farkındalık ve öz düzenleme içeren üst düzey bir bilişsel süreçtir. Yapay zekâ alanında üstbiliş, ajanların stratejilerini ve eylemlerini değerlendirmesini ve uyarlamasını sağlayarak problem çözme ve karar verme becerilerini geliştirir. Üstbilişi anlayarak yalnızca daha zeki değil, aynı zamanda daha uyumlu ve verimli yapay zekâ ajanları tasarlayabilirsiniz. Gerçek üstbilişte yapay zekânın kendi akıl yürütmesi üzerine açıkça akıl yürüttüğünü görürsünüz.

Örnek: “Daha ucuz uçuşlara öncelik verdim çünkü… Direkt uçuşları gözden kaçırıyor olabilirim, o yüzden yeniden kontrol edeyim.”
Belirli bir rotayı nasıl ya da neden seçtiğini takip etmek.
- Geçen sefer kullanıcının tercihlerine fazlasıyla dayanarak hata yaptığını fark etmek ve yalnızca son öneriyi değil, karar verme stratejisini de değiştirmek.
- “Kullanıcının ‘çok kalabalık’ dediğini her duyduğumda yalnızca bazı turistik yerleri listeden çıkarmamalı, aynı zamanda ‘en popüler turistik yerleri’ her zaman popülerliğe göre sıralıyorsam seçim yöntemimin kusurlu olduğunu da düşünmeliyim” gibi örüntüleri teşhis etmek.

### Yapay Zekâ Ajanlarında Üstbilişin Önemi

Üstbiliş, yapay zekâ ajanı tasarımında çeşitli nedenlerle kritik bir rol oynar:

![Üstbilişin Önemi](../../../translated_images/tr/importance-of-metacognition.b381afe9aae352f7.webp)

- Öz değerlendirme: Ajanlar kendi performanslarını değerlendirebilir ve geliştirilmesi gereken alanları belirleyebilir.
- Uyum sağlama: Ajanlar geçmiş deneyimlere ve değişen ortamlara göre stratejilerini değiştirebilir.
- Hata düzeltme: Ajanlar hataları bağımsız olarak tespit edip düzelterek daha doğru sonuçlar elde edebilir.
- Kaynak yönetimi: Ajanlar eylemlerini planlayıp değerlendirerek zaman ve işlem gücü gibi kaynakları en iyi şekilde kullanabilir.

## Yapay Zekâ Ajanının Bileşenleri

Üstbilişsel süreçlere geçmeden önce, bir yapay zekâ ajanının temel bileşenlerini anlamak önemlidir. Bir yapay zekâ ajanı genellikle şunlardan oluşur:

- Kişilik: Ajanın kullanıcılarla nasıl etkileşim kuracağını belirleyen kişiliği ve özellikleri.
- Araçlar: Ajanın gerçekleştirebileceği yetenekler ve işlevler.
- Beceriler: Ajanın sahip olduğu bilgi ve uzmanlık.

Bu bileşenler, belirli görevleri yerine getirebilen bir “uzmanlık birimi” oluşturmak için birlikte çalışır.

**Örnek**:
Yalnızca tatilinizi planlamakla kalmayıp gerçek zamanlı verilere ve geçmiş müşteri yolculuğu deneyimlerine göre rotasını da ayarlayan bir seyahat acentesi hizmetini düşünün.

### Örnek: Seyahat Acentesi Hizmetinde Üstbiliş

Yapay zekâ destekli bir seyahat acentesi hizmeti tasarladığınızı düşünün. “Travel Agent” adlı bu ajan, kullanıcıların tatillerini planlamasına yardımcı olur. Üstbilişi uygulamak için Travel Agent'ın öz farkındalık ve geçmiş deneyimlere dayanarak eylemlerini değerlendirmesi ve ayarlaması gerekir. Üstbiliş şu şekillerde rol oynayabilir:

#### Mevcut Görev

Mevcut görev, bir kullanıcının Paris gezisini planlamasına yardımcı olmaktır.

#### Görevi Tamamlama Adımları

1. **Kullanıcı Tercihlerini Toplama**: Kullanıcıya seyahat tarihlerini, bütçesini ve ilgi alanlarını sorun (ör. müzeler, yemek kültürü, alışveriş)ve özel gereksinimleri olup olmadığını öğrenin.
2. **Bilgi Alma**: Kullanıcının tercihleriyle eşleşen uçuş seçeneklerini, konaklama yerlerini, turistik yerleri ve restoranları arayın.
3. **Öneriler Oluşturma**: Uçuş ayrıntıları, otel rezervasyonları ve önerilen etkinlikleri içeren kişiselleştirilmiş bir gezi programı sunun.
4. **Geri Bildirime Göre Ayarlama**: Kullanıcıdan öneriler hakkında geri bildirim alın ve gerekli ayarlamaları yapın.

#### Gerekli Kaynaklar

- Uçuş ve otel rezervasyon veri tabanlarına erişim.
- Paris'teki turistik yerler ve restoranlar hakkında bilgi.
- Önceki etkileşimlerden elde edilen kullanıcı geri bildirimleri.

#### Deneyim ve Öz Değerlendirme

Travel Agent, performansını değerlendirmek ve geçmiş deneyimlerden öğrenmek için üstbilişten yararlanır. Örneğin:

1. **Kullanıcı Geri Bildirimini Analiz Etme**: Travel Agent, hangi önerilerin beğenildiğini ve hangilerinin beğenilmediğini belirlemek için kullanıcı geri bildirimlerini inceler. Gelecekteki önerilerini buna göre ayarlar.
2. **Uyum Sağlama**: Kullanıcı daha önce kalabalık yerlerden hoşlanmadığını belirtmişse Travel Agent, gelecekte yoğun saatlerde popüler turistik yerleri önermekten kaçınır.
3. **Hata Düzeltme**: Travel Agent geçmişte, örneğin dolu bir oteli önermek gibi bir rezervasyon hatası yaptıysa, öneride bulunmadan önce müsaitlik durumunu daha kapsamlı kontrol etmeyi öğrenir.

#### Uygulamalı Geliştirici Örneği

Üstbiliş uygulandığında Travel Agents kodunun nasıl görünebileceğine ilişkin basitleştirilmiş bir örnek:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Üstbiliş Neden Önemlidir?

- **Öz Değerlendirme**: Ajanlar performanslarını analiz edebilir ve geliştirilmesi gereken alanları belirleyebilir.
- **Uyum Sağlama**: Ajanlar geri bildirimlere ve değişen koşullara göre stratejilerini değiştirebilir.
- **Hata Düzeltme**: Ajanlar hataları bağımsız olarak tespit edip düzeltebilir.
- **Kaynak Yönetimi**: Ajanlar zaman ve işlem gücü gibi kaynakların kullanımını en iyi duruma getirebilir.

Üstbilişi uygulayarak Travel Agent, daha kişiselleştirilmiş ve doğru seyahat önerileri sunabilir ve genel kullanıcı deneyimini iyileştirebilir.

---

## 2. Ajanlarda Planlama

Planlama, yapay zekâ ajanı davranışının kritik bir bileşenidir. Bir hedefe ulaşmak için gereken adımları mevcut durumu, kaynakları ve olası engelleri göz önünde bulundurarak belirlemeyi içerir.

### Planlama Unsurları

- **Mevcut Görev**: Görevi açıkça tanımlayın.
- **Görevi Tamamlama Adımları**: Görevi yönetilebilir adımlara bölün.
- **Gerekli Kaynaklar**: Gerekli kaynakları belirleyin.
- **Deneyim**: Planlamaya yön vermesi için geçmiş deneyimlerden yararlanın.

**Örnek**:
Travel Agent'ın bir kullanıcının gezisini etkili biçimde planlamasına yardımcı olmak için izlemesi gereken adımlar şunlardır:

### Travel Agent İçin Adımlar

1. **Kullanıcı Tercihlerini Toplama**
   - Kullanıcıdan seyahat tarihleri, bütçesi, ilgi alanları ve özel gereksinimleri hakkında bilgi isteyin.
   - Örnekler: “Ne zaman seyahat etmeyi planlıyorsunuz?” “Bütçe aralığınız nedir?” “Tatilde hangi etkinliklerden hoşlanırsınız?”

2. **Bilgi Alma**
   - Kullanıcı tercihlerine göre uygun seyahat seçeneklerini arayın.
   - **Uçuşlar**: Kullanıcının bütçesine ve tercih ettiği seyahat tarihlerine uygun uçuşları arayın.
   - **Konaklama**: Kullanıcının konum, fiyat ve olanak tercihleriyle eşleşen otel veya kiralık konaklama yerleri bulun.
   - **Turistik Yerler ve Restoranlar**: Kullanıcının ilgi alanlarına uygun popüler turistik yerleri, etkinlikleri ve yemek seçeneklerini belirleyin.

3. **Öneriler Oluşturma**
   - Alınan bilgileri kişiselleştirilmiş bir gezi programında derleyin.
   - Önerileri kullanıcının tercihlerine göre uyarlamaya dikkat ederek uçuş seçenekleri, otel rezervasyonları ve önerilen etkinlikler gibi ayrıntıları sunun.

4. **Gezi Programını Kullanıcıya Sunma**
   - Önerilen gezi programını incelemesi için kullanıcıyla paylaşın.
   - Örnek: “Paris geziniz için önerilen gezi programı burada. Uçuş ayrıntılarını, otel rezervasyonlarını ve önerilen etkinliklerle restoranların listesini içeriyor. Ne düşündüğünüzü bana bildirin!"

5. **Geri Bildirim Toplama**
   - Kullanıcıdan önerilen gezi programı hakkında geri bildirim isteyin.
   - Örnekler: “Uçuş seçeneklerini beğendiniz mi?” “Otel ihtiyaçlarınıza uygun mu?” “Eklemek veya çıkarmak istediğiniz etkinlikler var mı?”

6. **Geri Bildirime Göre Ayarlama**
   - Gezi programını kullanıcının geri bildirimine göre değiştirin.
   - Uçuş, konaklama ve etkinlik önerilerini kullanıcının tercihlerine daha iyi uyacak şekilde gerekli ölçüde değiştirin.

7. **Son Onay**
   - Güncellenmiş gezi programını son onay için kullanıcıya sunun.
   - Örnek: “Geri bildiriminize göre ayarlamaları yaptım. Güncellenmiş gezi programı burada. Her şey sizin için uygun görünüyor mu?”

8. **Rezervasyonları Yapma ve Onaylama**
   - Kullanıcı gezi programını onayladıktan sonra uçuş, konaklama ve önceden planlanan etkinlikler için rezervasyon yapın.
   - Onay ayrıntılarını kullanıcıya gönderin.

9. **Sürekli Destek Sunma**
   - Gezi öncesinde ve sırasında kullanıcıya değişiklikler veya ek istekler konusunda yardımcı olmak için hazır bulunmaya devam edin.
   - Örnek: “Geziniz sırasında daha fazla yardıma ihtiyacınız olursa istediğiniz zaman bana ulaşabilirsiniz!"

### Örnek Etkileşim

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Düzeltici RAG Sistemi

Öncelikle RAG Aracı ile Önleyici Bağlam Yükleme arasındaki farkı anlayarak başlayalım

![RAG ve Bağlam Yükleme](../../../translated_images/tr/rag-vs-context.9eae588520c00921.webp)

### Geri Getirimle Güçlendirilmiş Üretim (RAG)

RAG, bir bilgi getirme sistemini üretken bir modelle birleştirir. Bir sorgu gönderildiğinde bilgi getirme sistemi harici bir kaynaktan ilgili belgeleri veya verileri alır ve alınan bu bilgiler üretken modele sağlanan girdiyi zenginleştirmek için kullanılır. Bu, modelin daha doğru ve bağlama daha uygun yanıtlar üretmesine yardımcı olur.

RAG sisteminde ajan, bir bilgi tabanından ilgili bilgileri alır ve uygun yanıtlar veya eylemler oluşturmak için bunları kullanır.

### Düzeltici RAG Yaklaşımı

Düzeltici RAG yaklaşımı, hataları gidermek ve yapay zekâ ajanlarının doğruluğunu artırmak için RAG tekniklerinin kullanılmasına odaklanır. Bu yaklaşım şunları içerir:

1. **İstem Tekniği**: Ajanın ilgili bilgileri almasına yön vermek için belirli istemler kullanmak.
2. **Araç**: Ajanın alınan bilgilerin ilgililiğini değerlendirmesini ve doğru yanıtlar üretmesini sağlayan algoritma ve mekanizmaları uygulamak.
3. **Değerlendirme**: Ajanın performansını sürekli değerlendirmek ve doğruluğunu ve verimliliğini artırmak için ayarlamalar yapmak.

#### Örnek: Arama Ajanında Düzeltici RAG

Kullanıcı sorgularını yanıtlamak için web'den bilgi alan bir arama ajanını düşünün. Düzeltici RAG yaklaşımı şunları içerebilir:

1. **İstem Tekniği**: Kullanıcının girdisine göre arama sorguları oluşturmak.
2. **Araç**: Arama sonuçlarını sıralamak ve filtrelemek için doğal dil işleme ve makine öğrenimi algoritmalarını kullanmak.
3. **Değerlendirme**: Alınan bilgilerdeki yanlışlıkları belirlemek ve düzeltmek için kullanıcı geri bildirimlerini analiz etmek.

### Travel Agent'ta Düzeltici RAG

Düzeltici RAG (Geri Getirimle Güçlendirilmiş Üretim) yapay zekânın, yanlışlıkları düzeltirken bilgileri alıp üretme becerisini geliştirir. Travel Agent'ın daha doğru ve ilgili seyahat önerileri sunmak için Düzeltici RAG yaklaşımından nasıl yararlanabileceğine bakalım.

Bu yaklaşım şunları içerir:

- **İstem Tekniği:** Ajanın ilgili bilgileri almasına yön vermek için belirli istemler kullanmak.
- **Araç:** Ajanın alınan bilgilerin ilgililiğini değerlendirmesini ve doğru yanıtlar üretmesini sağlayan algoritma ve mekanizmaları uygulamak.
- **Değerlendirme:** Ajanın performansını sürekli değerlendirmek ve doğruluğunu ve verimliliğini artırmak için ayarlamalar yapmak.

#### Travel Agent'ta Düzeltici RAG'yi Uygulama Adımları

1. **İlk Kullanıcı Etkileşimi**
   - Travel Agent; kullanıcıdan gidilecek yer, seyahat tarihleri, bütçe ve ilgi alanları gibi ilk tercih bilgilerini toplar.
   - Örnek:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Bilgi Alma**
   - Travel Agent, kullanıcı tercihlerine göre uçuşlar, konaklama yerleri, turistik yerler ve restoranlar hakkında bilgi alır.
   - Örnek:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **İlk Önerileri Oluşturma**
   - Travel Agent, kişiselleştirilmiş bir gezi programı oluşturmak için alınan bilgileri kullanır.
   - Örnek:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Kullanıcı Geri Bildirimi Toplama**
   - Travel Agent, kullanıcıdan ilk öneriler hakkında geri bildirim ister.
   - Örnek:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Düzeltici RAG Süreci**
   - **İstem Tekniği**: Travel Agent, kullanıcı geri bildirimlerine göre yeni arama sorguları oluşturur.
     - Örnek:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Araç**: Travel Agent, yeni arama sonuçlarını sıralamak ve filtrelemek için algoritmalar kullanır ve kullanıcı geri bildirimine göre ilgililiğe öncelik verir.
     - Örnek:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Değerlendirme**: Travel Agent, kullanıcı geri bildirimlerini analiz ederek ve gerekli ayarlamaları yaparak önerilerinin ilgililiğini ve doğruluğunu sürekli değerlendirir.
     - Örnek:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Uygulamalı Örnek

Travel Agent'ta Düzeltici RAG yaklaşımını uygulayan basitleştirilmiş bir Python kodu örneği:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Önceden Bağlam Yükleme

Önceden bağlam yükleme, bir sorguyu işlemeden önce ilgili bağlamın veya arka plan bilgilerinin modele yüklenmesini içerir. Böylece model, bu bilgilere en başından erişebilir ve işlem sırasında ek veri getirmesine gerek kalmadan daha bilinçli yanıtlar oluşturabilir.

Python'daki bir seyahat acentesi uygulamasında önceden bağlam yüklemenin nasıl görünebileceğine dair basitleştirilmiş bir örnek:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Açıklama

1. **Başlatma (`__init__` yöntemi)**: Bu `TravelAgent` sınıfı, Paris, Tokyo, New York ve Sydney gibi popüler destinasyonlar hakkında bilgiler içeren bir sözlüğü önceden yükler. Bu sözlükte her destinasyonun ülkesi, para birimi, dili ve başlıca turistik yerleri gibi ayrıntılar bulunur.

2. **Bilgi Alma (`get_destination_info` yöntemi)**: Kullanıcı belirli bir destinasyon hakkında sorgu yaptığında, `get_destination_info` yöntemi ilgili bilgileri önceden yüklenmiş bağlam sözlüğünden alır.

Bağlamı önceden yükleyerek seyahat acentesi uygulaması, bu bilgileri gerçek zamanlı olarak harici bir kaynaktan almak zorunda kalmadan kullanıcı sorgularına hızlıca yanıt verebilir. Bu da uygulamayı daha verimli ve duyarlı hâle getirir.

### Hedef Belirleyerek Planı Başlatma ve Ardından Yineleme

Bir planı hedef belirleyerek başlatmak, işe net bir amaç veya hedeflenen sonuçla başlamak demektir. Bu hedefi en başta tanımlayarak model, yinelemeli süreç boyunca onu yol gösterici bir ilke olarak kullanabilir. Böylece her yinelemenin istenen sonuca yaklaşması sağlanır ve süreç daha verimli ve odaklı hâle gelir.

Python'daki bir seyahat acentesi için yinelemeye başlamadan önce hedef belirleyerek seyahat planını nasıl başlatabileceğinize dair bir örnek:

### Senaryo

Bir seyahat acentesi, müşterisi için kişiye özel bir tatil planlamak istiyor. Amaç, müşterinin tercihleri ve bütçesi doğrultusunda memnuniyetini en üst düzeye çıkaran bir seyahat programı oluşturmaktır.

### Adımlar

1. Müşterinin tercihlerini ve bütçesini belirleyin.
2. Bu tercihlere göre ilk planı oluşturun.
3. Müşterinin memnuniyetini en üst düzeye çıkarmak için planı yineleyerek iyileştirin.

#### Python Kodu

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Kod Açıklaması

1. **Başlatma (`__init__` yöntemi)**: Bu `TravelAgent` sınıfı; her biri ad, maliyet ve etkinlik türü gibi özelliklere sahip olası destinasyonların listesini kullanarak başlatılır.

2. **Planı Başlatma (`bootstrap_plan` yöntemi)**: Bu yöntem, müşterinin tercihleri ve bütçesine göre ilk seyahat planını oluşturur. Destinasyonlar listesinde dolaşır ve müşterinin tercihleriyle eşleşip bütçeye uyan destinasyonları plana ekler.

3. **Tercihleri Eşleştirme (`match_preferences` yöntemi)**: Bu yöntem, bir destinasyonun müşterinin tercihleriyle eşleşip eşleşmediğini kontrol eder.

4. **Planı Yineleme (`iterate_plan` yöntemi)**: Bu yöntem, müşterinin tercihlerini ve bütçe kısıtlamalarını dikkate alarak plandaki her destinasyonu daha uygun bir seçenekle değiştirmeye çalışıp ilk planı iyileştirir.

5. **Maliyeti Hesaplama (`calculate_cost` yöntemi)**: Bu yöntem, olası yeni bir destinasyon da dâhil olmak üzere mevcut planın toplam maliyetini hesaplar.

#### Kullanım Örneği

- **İlk Plan**: Seyahat acentesi; müşterinin turistik yerleri gezme tercihine ve $2000 bütçesine göre ilk planı oluşturur. $2000.
- **İyileştirilmiş Plan**: Seyahat acentesi, müşterinin tercihlerini ve bütçesini en iyi şekilde karşılamak için planı yineleyerek iyileştirir.

Planı net bir hedef belirleyerek başlatıp (ör. müşteri memnuniyetini en üst düzeye çıkararak) ve planı yinelemelerle iyileştirerek seyahat acentesi, müşteri için kişiye özel ve optimize edilmiş bir seyahat programı oluşturabilir. Bu yaklaşım, seyahat planının en başından itibaren müşterinin tercihleri ve bütçesiyle uyumlu olmasını ve her yinelemede daha da iyileşmesini sağlar.

### Yeniden Sıralama ve Puanlama için LLM'lerden Yararlanma

Büyük Dil Modelleri (LLM'ler) getirilen belgelerin veya oluşturulan yanıtların uygunluğunu ve kalitesini değerlendirerek yeniden sıralama ve puanlama için kullanılabilir. İşleyişi şöyledir:

**Getirme:** İlk getirme adımı, sorguya göre aday belgeler veya yanıtlar kümesini getirir.

**Yeniden sıralama:** LLM bu adayları değerlendirir ve uygunlukları ile kalitelerine göre yeniden sıralar. Bu adım, en uygun ve yüksek kaliteli bilgilerin ilk sırada sunulmasını sağlar.

**Puanlama:** LLM, her adayın uygunluğunu ve kalitesini yansıtan puanlar atar. Bu, kullanıcı için en iyi yanıtın veya belgenin seçilmesine yardımcı olur.

Yeniden sıralama ve puanlama için LLM'lerden yararlanılması, sistemin daha doğru ve bağlama daha uygun bilgiler sunmasını sağlayarak genel kullanıcı deneyimini iyileştirebilir.

Bir seyahat acentesinin Büyük Dil Modelini nasıl kullanabileceğine dair bir örnek: (LLM) Python'da kullanıcı tercihleri doğrultusunda seyahat destinasyonlarını yeniden sıralamak ve puanlamak için:

#### Senaryo - Tercihlere Göre Seyahat

Bir seyahat acentesi, müşterisine tercihleri doğrultusunda en iyi seyahat destinasyonlarını önermek istiyor. LLM, en uygun seçeneklerin sunulmasını sağlamak için destinasyonları yeniden sıralayıp puanlamaya yardımcı olacak.

#### Adımlar:

1. Kullanıcı tercihlerini toplayın.
2. Olası seyahat destinasyonlarının listesini alın.
3. Destinasyonları kullanıcı tercihlerine göre yeniden sıralayıp puanlamak için LLM'yi kullanın.

Önceki örneği Azure OpenAI Services kullanacak şekilde şöyle güncelleyebilirsiniz:

#### Gereksinimler

1. Bir Azure aboneliğiniz olmalıdır.
2. Bir Azure OpenAI kaynağı oluşturun ve API anahtarınızı alın.

#### Python Kodu Örneği

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Kod Açıklaması - Preference Booker

1. **Başlatma**: Bu `TravelAgent` sınıfı; her biri ad ve açıklama gibi özelliklere sahip olası seyahat destinasyonlarının listesiyle başlatılır.

2. **Önerileri Alma (`get_recommendations` yöntemi)**: Bu yöntem, kullanıcının tercihlerine göre Azure OpenAI hizmeti için bir istem oluşturur ve yeniden sıralanmış, puanlanmış destinasyonları almak üzere Azure OpenAI API'sine bir HTTP POST isteği gönderir.

3. **İstem Oluşturma (`generate_prompt` yöntemi)**: Bu yöntem, kullanıcının tercihlerini ve destinasyon listesini içeren bir Azure OpenAI istemi oluşturur. İstem, modele verilen tercihlere göre destinasyonları yeniden sıralaması ve puanlaması için yol gösterir.

4. **API Çağrısı**: Bu `requests` kitaplığı, Azure OpenAI API uç noktasına HTTP POST isteği göndermek için kullanılır. Yanıtta yeniden sıralanmış ve puanlanmış destinasyonlar bulunur.

5. **Kullanım Örneği**: Seyahat acentesi kullanıcı tercihlerini toplar; (ör. turistik yerleri gezmeye ve farklı kültürlere ilgi) ve seyahat destinasyonları için yeniden sıralanmış, puanlanmış öneriler almak üzere Azure OpenAI hizmetini kullanır.

Şunu `your_azure_openai_api_key` gerçek Azure OpenAI API anahtarınızla ve şunu `https://your-endpoint.com/...` Azure OpenAI dağıtımınızın gerçek uç nokta URL'siyle değiştirdiğinizden emin olun.

Yeniden sıralama ve puanlama için LLM'den yararlanan seyahat acentesi, müşterilere daha kişiselleştirilmiş ve daha uygun seyahat önerileri sunarak genel deneyimlerini iyileştirebilir.

### RAG: İstem Tekniği mi, Araç mı?

Getirme Destekli Üretim (RAG) yapay zekâ ajanlarının geliştirilmesinde hem bir istem tekniği hem de bir araç olarak kullanılabilir. İkisi arasındaki farkı anlamak, projelerinizde RAG'den daha etkili biçimde yararlanmanıza yardımcı olabilir.

#### İstem Tekniği Olarak RAG

**Nedir?**

- Bir istem tekniği olarak RAG, geniş bir külliyattan veya veri tabanından ilgili bilgilerin getirilmesine yön vermek amacıyla belirli sorgular ya da istemler oluşturmayı içerir. Ardından bu bilgiler, yanıtlar veya eylemler üretmek için kullanılır.

**Nasıl çalışır:**

1. **İstemleri Oluşturma**: Eldeki göreve veya kullanıcının girdisine göre iyi yapılandırılmış istemler ya da sorgular oluşturun.
2. **Bilgi Getirme**: Önceden var olan bir bilgi tabanında veya veri kümesinde ilgili verileri aramak için istemleri kullanın.
3. **Yanıt Oluşturma**: Kapsamlı ve tutarlı bir yanıt üretmek için getirilen bilgileri üretken yapay zekâ modelleriyle birleştirin.

**Seyahat Acentesi Örneği**:

- Kullanıcı girdisi: "Paris'teki müzeleri ziyaret etmek istiyorum."
- İstem: "Paris'teki en iyi müzeleri bul."
- Getirilen bilgiler: Louvre Müzesi, Musée d'Orsay vb. hakkında ayrıntılar.
- Oluşturulan yanıt: "Paris'teki en iyi müzelerden bazıları şunlardır: Louvre Müzesi, Musée d'Orsay ve Centre Pompidou."

#### Araç Olarak RAG

**Nedir?**

- Bir araç olarak RAG, getirme ve üretme süreçlerini otomatikleştiren entegre bir sistemdir. Geliştiricilerin her sorgu için elle istem hazırlamadan karmaşık yapay zekâ işlevlerini uygulamasını kolaylaştırır.

**Nasıl çalışır:**

1. **Entegrasyon**: RAG'yi yapay zekâ ajanının mimarisine yerleştirerek getirme ve üretme görevlerini otomatik olarak yerine getirmesini sağlayın.
2. **Otomasyon**: Araç, her adım için açık istemler gerektirmeden kullanıcı girdisinin alınmasından nihai yanıtın oluşturulmasına kadar tüm süreci yönetir.
3. **Verimlilik**: Getirme ve üretme sürecini kolaylaştırarak ajanın performansını artırır, böylece daha hızlı ve doğru yanıtlar verilmesini sağlar.

**Seyahat Acentesi Örneği**:

- Kullanıcı girdisi: "Paris'teki müzeleri ziyaret etmek istiyorum."
- RAG aracı: Müzeler hakkındaki bilgileri otomatik olarak getirir ve bir yanıt oluşturur.
- Oluşturulan yanıt: "Paris'teki en iyi müzelerden bazıları şunlardır: Louvre Müzesi, Musée d'Orsay ve Centre Pompidou."

### Karşılaştırma

| Özellik                 | İstem Tekniği                                        | Araç                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Elle ve Otomatik**| Her sorgu için istemlerin elle oluşturulması.               | Getirme ve üretme için otomatik süreç.       |
| **Denetim**            | Getirme süreci üzerinde daha fazla denetim sağlar.             | Getirme ve üretme süreçlerini kolaylaştırıp otomatikleştirir.|
| **Esneklik**        | Belirli ihtiyaçlara göre özelleştirilmiş istemlere olanak tanır.      | Büyük ölçekli uygulamalarda daha verimlidir.       |
| **Karmaşıklık**         | İstemlerin hazırlanıp düzenlenmesini gerektirir.                  | Bir yapay zekâ ajanının mimarisine daha kolay entegre edilir. |

### Uygulamalı Örnekler

**İstem Tekniği Örneği:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Araç Örneği:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### İlgililiği Değerlendirme

İlgililiği değerlendirmek, yapay zekâ ajanlarının performansının önemli bir unsurudur. Ajanın getirdiği ve oluşturduğu bilgilerin kullanıcı için uygun, doğru ve yararlı olmasını sağlar. Uygulamalı örnekler ve teknikler de dâhil olmak üzere, yapay zekâ ajanlarında ilgililiğin nasıl değerlendirileceğini inceleyelim.

#### İlgililiği Değerlendirmede Temel Kavramlar

1. **Bağlam Farkındalığı**:
   - Ajan, ilgili bilgileri getirmek ve oluşturmak için kullanıcının sorgusunun bağlamını anlamalıdır.
   - Örnek: Kullanıcı "Paris'teki en iyi restoranlar" diye sorarsa ajan, mutfak türü ve bütçe gibi kullanıcı tercihlerini dikkate almalıdır.

2. **Doğruluk**:
   - Ajanın sunduğu bilgiler olgusal olarak doğru ve güncel olmalıdır.
   - Örnek: Güncelliğini yitirmiş ya da kapanmış seçenekler yerine şu anda açık olan ve iyi yorumlara sahip restoranları önermek.

3. **Kullanıcı Niyeti**:
   - Ajan, en uygun bilgileri sunmak için kullanıcının sorgusunun ardındaki niyeti çıkarsamalıdır.
   - Örnek: Kullanıcı "uygun fiyatlı oteller" diye sorarsa ajan, ekonomik seçeneklere öncelik vermelidir.

4. **Geri Bildirim Döngüsü**:
   - Kullanıcı geri bildirimlerinin sürekli toplanıp analiz edilmesi, ajanın ilgililik değerlendirme sürecini geliştirmesine yardımcı olur.
   - Örnek: Gelecekteki yanıtları iyileştirmek için önceki önerilere ilişkin kullanıcı puanlarını ve geri bildirimlerini sürece dâhil etmek.

#### İlgililiği Değerlendirmeye Yönelik Uygulamalı Teknikler

1. **İlgililik Puanlaması**:
   - Getirilen her öğeye, kullanıcının sorgusu ve tercihleriyle ne ölçüde eşleştiğine göre bir ilgililik puanı verin.
   - Örnek:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Filtreleme ve Sıralama**:
   - İlgisiz öğeleri filtreleyin ve kalanları ilgililik puanlarına göre sıralayın.
   - Örnek:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Doğal Dil İşleme (NLP)**:
   - Kullanıcının sorgusunu anlamak ve ilgili bilgileri getirmek için NLP tekniklerini kullanın.
   - Örnek:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Kullanıcı Geri Bildirimini Entegre Etme**:
   - Sunulan öneriler hakkında kullanıcı geri bildirimlerini toplayın ve gelecekteki ilgililik değerlendirmelerini ayarlamak için bunlardan yararlanın.
   - Örnek:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Örnek: Seyahat Acentesinde İlgililiği Değerlendirme

Seyahat Acentesinin seyahat önerilerinin ilgililiğini nasıl değerlendirebileceğine dair uygulamalı bir örnek:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Niyete Göre Arama

Niyete göre arama, en uygun ve yararlı bilgileri getirmek ve oluşturmak için kullanıcının sorgusunun ardındaki temel amacı veya hedefi anlamayı ve yorumlamayı içerir. Bu yaklaşım, yalnızca anahtar kelimeleri eşleştirmenin ötesine geçer ve kullanıcının gerçek ihtiyaçlarını ve bağlamını kavramaya odaklanır.

#### Niyete Göre Aramada Temel Kavramlar

1. **Kullanıcı Niyetini Anlama**:
   - Kullanıcı niyeti üç temel türe ayrılabilir: bilgilendirici, gezinme amaçlı ve işlemsel.
     - **Bilgilendirici Niyet**: Kullanıcı bir konu hakkında bilgi edinmek ister (ör. "Paris'teki en iyi müzeler hangileri?").
     - **Gezinme Amaçlı Niyet**: Kullanıcı belirli bir web sitesine veya sayfaya gitmek ister (ör. "Louvre Müzesi resmî web sitesi").
     - **İşlemsel Niyet**: Kullanıcı, uçak bileti ayırtmak veya bir ürün satın almak gibi bir işlemi gerçekleştirmeyi amaçlar (ör. "Paris'e uçak bileti ayırt").

2. **Bağlam Farkındalığı**:
   - Kullanıcının sorgusunun bağlamını analiz etmek, niyetini doğru belirlemeye yardımcı olur. Buna önceki etkileşimleri, kullanıcı tercihlerini ve mevcut sorgunun özel ayrıntılarını dikkate almak da dâhildir.

3. **Doğal Dil İşleme (NLP)**:
   - Kullanıcıların doğal dilde ilettiği sorguları anlamak ve yorumlamak için NLP tekniklerinden yararlanılır. Bu teknikler; varlık tanıma, duygu analizi ve sorgu ayrıştırma gibi görevleri içerir.

4. **Kişiselleştirme**:
   - Arama sonuçlarını kullanıcının geçmişine, tercihlerine ve geri bildirimlerine göre kişiselleştirmek, getirilen bilgilerin ilgililiğini artırır.

#### Uygulamalı Örnek: Seyahat Acentesinde Niyete Göre Arama

Niyete göre aramanın nasıl uygulanabileceğini görmek için Seyahat Acentesini örnek alalım.

1. **Kullanıcı Tercihlerinin Toplanması**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Kullanıcı Niyetinin Anlaşılması**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Bağlam Farkındalığı**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Sonuçları Arama ve Kişiselleştirme**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Kullanım Örneği**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Bir Araç Olarak Kod Üretme

Kod üreten ajanlar, kod yazıp çalıştırmak için yapay zekâ modellerini kullanır; karmaşık sorunları çözer ve görevleri otomatikleştirir.

### Kod Üreten Ajanlar

Kod üreten ajanlar, kod yazıp çalıştırmak için üretken yapay zekâ modellerini kullanır. Bu ajanlar karmaşık sorunları çözebilir, görevleri otomatikleştirebilir ve çeşitli programlama dillerinde kod üretip çalıştırarak değerli içgörüler sağlayabilir.

#### Pratik Uygulamalar

1. **Otomatik Kod Üretimi**: Veri analizi, web kazıma veya makine öğrenmesi gibi belirli görevler için kod parçacıkları oluşturur.
2. **RAG olarak SQL**: Veritabanlarından veri almak ve verileri düzenlemek için SQL sorgularını kullanır.
3. **Problem Çözme**: Algoritmaları iyileştirmek veya verileri analiz etmek gibi belirli sorunları çözmek için kod oluşturur ve çalıştırır.

#### Örnek: Veri Analizi için Kod Üreten Ajan

Bir kod üreten ajan tasarladığınızı düşünün. İşleyişi şöyle olabilir:

1. **Görev**: Eğilimleri ve kalıpları belirlemek için bir veri kümesini analiz etmek.
2. **Adımlar**:
   - Veri kümesini bir veri analizi aracına yükleyin.
   - Verileri filtrelemek ve toplulaştırmak için SQL sorguları oluşturun.
   - Sorguları çalıştırın ve sonuçları alın.
   - Sonuçları görselleştirmeler ve içgörüler oluşturmak için kullanın.
3. **Gerekli Kaynaklar**: Veri kümesine, veri analizi araçlarına ve SQL özelliklerine erişim.
4. **Deneyim**: Gelecekteki analizlerin doğruluğunu ve uygunluğunu artırmak için geçmiş analiz sonuçlarını kullanın.

### Örnek: Seyahat Acentesi için Kod Üreten Ajan

Bu örnekte, üretken yapay zekâ kullanarak kod oluşturup çalıştıran ve kullanıcılara seyahat planlamalarında yardımcı olan Travel Agent adlı bir kod üreten ajan tasarlayacağız. Bu ajan, seyahat seçeneklerini getirme, sonuçları filtreleme ve bir seyahat planı derleme gibi görevleri yerine getirebilir.

#### Kod Üreten Ajana Genel Bakış

1. **Kullanıcı Tercihlerinin Toplanması**: Kullanıcının varış noktası, seyahat tarihleri, bütçesi ve ilgi alanları gibi bilgilerini toplar.
2. **Verileri Getirmek için Kod Üretme**: Uçuşlar, oteller ve gezilecek yerler hakkındaki verileri almak için kod parçacıkları oluşturur.
3. **Oluşturulan Kodu Çalıştırma**: Gerçek zamanlı bilgileri almak için oluşturulan kodu çalıştırır.
4. **Seyahat Planı Oluşturma**: Getirilen verileri kişiselleştirilmiş bir seyahat planında derler.
5. **Geri Bildirime Göre Ayarlama**: Kullanıcı geri bildirimini alır ve sonuçları iyileştirmek için gerekirse kodu yeniden oluşturur.

#### Adım Adım Uygulama

1. **Kullanıcı Tercihlerinin Toplanması**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Verileri Getirmek için Kod Üretme**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Oluşturulan Kodu Çalıştırma**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Seyahat Planı Oluşturma**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Geri Bildirime Göre Ayarlama**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Çevresel farkındalıktan ve akıl yürütmeden yararlanma

Tablonun şemasına dayanmak, çevresel farkındalık ve akıl yürütmeden yararlanarak sorgu oluşturma sürecini gerçekten iyileştirebilir.

Bunun nasıl yapılabileceğine dair bir örnek:

1. **Şemayı Anlama**: Sistem, tablonun şemasını anlayacak ve sorgu oluşturma sürecini bu bilgiye dayandıracaktır.
2. **Geri Bildirime Göre Ayarlama**: Sistem, geri bildirime göre kullanıcı tercihlerini ayarlayacak ve şemadaki hangi alanların güncellenmesi gerektiği üzerine akıl yürütecektir.
3. **Sorgu Oluşturma ve Çalıştırma**: Sistem, yeni tercihlere göre güncellenmiş uçuş ve otel verilerini almak için sorgular oluşturup çalıştıracaktır.

Bu kavramları içeren güncellenmiş bir Python kodu örneği:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Açıklama - Geri Bildirime Göre Rezervasyon

1. **Şema Farkındalığı**: Şu `schema` sözlüğü, geri bildirime göre tercihlerin nasıl ayarlanması gerektiğini tanımlar. Şu alanları içerir: `favorites` ve `avoid`ile bunlara karşılık gelen ayarlamalar.
2. **Tercihleri Ayarlama (`adjust_based_on_feedback` yöntemi)**: Bu yöntem, kullanıcı geri bildirimine ve şemaya göre tercihleri ayarlar.
3. **Ortama Dayalı Ayarlamalar (`adjust_based_on_environment` yöntemi)**: Bu yöntem, ayarlamaları şema ve geri bildirime göre özelleştirir.
4. **Sorgu Oluşturma ve Çalıştırma**: Sistem, ayarlanan tercihlere göre güncellenmiş uçuş ve otel verilerini getirmek için kod oluşturur ve bu sorguların çalıştırılmasını simüle eder.
5. **Seyahat Planı Oluşturma**: Sistem, yeni uçuş, otel ve gezilecek yer verilerine göre güncellenmiş bir seyahat planı oluşturur.

Sistemi çevrenin farkında olacak şekilde tasarlayıp akıl yürütmeyi şemaya dayandırarak daha doğru ve uygun sorgular oluşturabilir; böylece daha iyi seyahat önerileri ve daha kişiselleştirilmiş bir kullanıcı deneyimi sunabilir.

### SQL'i Geri Getirmeyle Zenginleştirilmiş Üretim için Kullanma (RAG) Tekniği

SQL (Yapılandırılmış Sorgu Dili) veritabanlarıyla etkileşim kurmak için güçlü bir araçtır. Geri Getirmeyle Zenginleştirilmiş Üretim (RAG) yaklaşımının bir parçası olarak kullanıldığında SQL, yapay zekâ ajanlarındaki yanıtları veya eylemleri bilgilendirmek ve oluşturmak için veritabanlarından ilgili verileri alabilir. Travel Agent bağlamında SQL'in bir RAG tekniği olarak nasıl kullanılabileceğini inceleyelim.

#### Temel Kavramlar

1. **Veritabanıyla Etkileşim**:
   - SQL, veritabanlarını sorgulamak, ilgili bilgileri almak ve verileri düzenlemek için kullanılır.
   - Örnek: Seyahat veritabanından uçuş ayrıntılarını, otel bilgilerini ve gezilecek yerleri getirme.

2. **RAG ile Entegrasyon**:
   - SQL sorguları, kullanıcı girdilerine ve tercihlerine göre oluşturulur.
   - Getirilen veriler daha sonra kişiselleştirilmiş öneriler veya eylemler oluşturmak için kullanılır.

3. **Dinamik Sorgu Oluşturma**:
   - Yapay zekâ ajanı, bağlama ve kullanıcı ihtiyaçlarına göre dinamik SQL sorguları oluşturur.
   - Örnek: Sonuçları bütçeye, tarihlere ve ilgi alanlarına göre filtrelemek için SQL sorgularını özelleştirme.

#### Uygulamalar

- **Otomatik Kod Üretimi**: Belirli görevler için kod parçacıkları oluşturun.
- **RAG olarak SQL**: Verileri düzenlemek için SQL sorgularını kullanın.
- **Problem Çözme**: Sorunları çözmek için kod oluşturup çalıştırın.

**Örnek**:
Bir veri analizi ajanı:

1. **Görev**: Eğilimleri bulmak için bir veri kümesini analiz edin.
2. **Adımlar**:
   - Veri kümesini yükleyin.
   - Verileri filtrelemek için SQL sorguları oluşturun.
   - Sorguları çalıştırıp sonuçları alın.
   - Görselleştirmeler ve içgörüler oluşturun.
3. **Kaynaklar**: Veri kümesine erişim, SQL özellikleri.
4. **Deneyim**: Gelecekteki analizleri iyileştirmek için geçmiş sonuçları kullanın.

#### Pratik Örnek: Travel Agent'ta SQL Kullanımı

1. **Kullanıcı Tercihlerinin Toplanması**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL Sorgularının Oluşturulması**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL Sorgularının Çalıştırılması**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Öneri Oluşturma**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Örnek SQL Sorguları

1. **Uçuş Sorgusu**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Otel Sorgusu**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Gezilecek Yer Sorgusu**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Geri Getirmeyle Zenginleştirilmiş Üretim (RAG) tekniğinin bir parçası olarak SQL'den yararlanan Travel Agent gibi yapay zekâ ajanları, doğru ve kişiselleştirilmiş öneriler sunmak için ilgili verileri dinamik olarak alıp kullanabilir.

### Üstbiliş Örneği

Üstbilişin bir uygulamasını göstermek için, bir sorun çözerken *karar verme sürecini gözden geçiren* basit bir ajan oluşturalım. Bu örnekte, bir otel seçimini en iyi hâle getirmeye çalışan, ancak kendi akıl yürütmesini değerlendirip hata yaptığında veya en iyi olmayan seçimlerde bulunduğunda stratejisini ayarlayan bir sistem kuracağız.

Bunu, ajanın fiyat ve kalite bileşimine göre oteller seçtiği temel bir örnekle simüle edeceğiz; ancak ajan kararlarını "gözden geçirip" buna göre ayarlamalar yapacak.

#### Bu, üstbilişin nasıl işlediğini gösteriyor:

1. **İlk Karar**: Ajan, kalite üzerindeki etkisini anlamadan en ucuz oteli seçecektir.
2. **Gözden Geçirme ve Değerlendirme**: İlk seçimden sonra ajan, kullanıcı geri bildirimine dayanarak otelin "kötü" bir seçim olup olmadığını kontrol edecektir. Otelin kalitesinin çok düşük olduğunu fark ederse akıl yürütme sürecini gözden geçirir.
3. **Stratejiyi Ayarlama**: Ajan, stratejisini gözden geçirmesine göre ayarlayarak "en ucuz" seçeneğinden "highest_qualityhighest_quality

İşte bir örnek:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Ajanların Üstbiliş Yetileri

Buradaki temel nokta, ajanın şu yeteneğe sahip olmasıdır:
- Önceki seçimlerini ve karar verme sürecini değerlendirme.
- Bu değerlendirmeye dayanarak stratejisini ayarlama; yani üstbilişi uygulama.

Bu, sistemin kendi iç geri bildirimine dayanarak akıl yürütme sürecini ayarlayabildiği basit bir üstbiliş biçimidir.

### Sonuç

Üstbiliş, yapay zekâ ajanlarının yeteneklerini önemli ölçüde geliştirebilen güçlü bir araçtır. Üstbilişsel süreçleri dâhil ederek daha akıllı, uyarlanabilir ve verimli ajanlar tasarlayabilirsiniz. Yapay zekâ ajanlarında üstbilişin ilgi çekici dünyasını daha ayrıntılı keşfetmek için ek kaynaklardan yararlanın.

### Üstbiliş Tasarım Deseni Hakkında Daha Fazla Sorunuz mu Var?

Katılın: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) diğer öğrenenlerle tanışmak, danışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için.

## Önceki Ders

[Çoklu Ajan Tasarım Deseni](../08-multi-agent/README.md)

## Sonraki Ders

[Üretimde Yapay Zekâ Ajanları](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->