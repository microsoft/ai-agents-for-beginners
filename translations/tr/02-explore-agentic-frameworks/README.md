[![Yapay Zeka Ajan Çerçevelerini Keşfetmek](../../../translated_images/tr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Yapay Zeka Ajan Çerçevelerini Keşfedin

Yapay zeka ajan çerçeveleri, yapay zeka ajanlarının oluşturulmasını, dağıtımını ve yönetimini kolaylaştırmak için tasarlanmış yazılım platformlarıdır. Bu çerçeveler, geliştiricilere karmaşık yapay zeka sistemlerinin geliştirilmesini hızlandıran önceden hazırlanmış bileşenler, soyutlamalar ve araçlar sunar.

Bu çerçeveler, yaygın yapay zeka ajan geliştirme zorluklarına standartlaştırılmış yaklaşımlar sağlayarak geliştiricilerin uygulamalarının benzersiz yönlerine odaklanmalarına yardımcı olur. Yapay zeka sistemleri oluştururken ölçeklenebilirliği, erişilebilirliği ve verimliliği artırırlar.

## Giriş

Bu ders şunları kapsayacaktır:

- Yapay Zeka Ajan Çerçeveleri nedir ve geliştiricilere neler sağlar?
- Takımlar bu çerçeveleri ajanlarının yeteneklerini hızlıca prototiplemek, yinelemek ve geliştirmek için nasıl kullanabilir?
- Microsoft tarafından oluşturulan çerçeveler ve araçlar arasındaki farklar nelerdir (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ve <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mevcut Azure ekosistem araçlarımı doğrudan entegre edebilir miyim yoksa bağımsız çözümlere mi ihtiyacım var?
- Microsoft Foundry Agent Service nedir ve bana nasıl yardımcı oluyor?
- Hangi Microsoft ajan türleri ihtiyaçlarınıza uygundur ve Microsoft Copilot harness (önizleme) çalışma zamanını nasıl değiştirir?

## Öğrenme hedefleri

Bu dersin hedefleri size yardımcı olmaktır:

- Yapay Zeka Gelişiminde Yapay Zeka Ajan Çerçevelerinin rolünü anlamak.
- Yapay Zeka Ajan Çerçevelerini kullanarak akıllı ajanlar inşa etmeyi öğrenmek.
- Yapay Zeka Ajan Çerçeveleri tarafından sağlanan anahtar yetenekleri kavramak.
- Microsoft Agent Framework ile Microsoft Foundry Agent Service arasındaki farkları öğrenmek.
- Orkestrasyon ve çalışma zamanı sahipliğine göre Microsoft ajan türlerini seçmek ve Microsoft Copilot harness (önizleme) ajan türünden nasıl ayrıldığını anlamak.

## Yapay Zeka Ajan Çerçeveleri nedir ve geliştiricilere neler sağlar?

Geleneksel Yapay Zeka Çerçeveleri, yapay zekayı uygulamalarınıza entegre etmenize ve bu uygulamaları aşağıdaki şekillerde iyileştirmenize yardımcı olabilir:

- **Kişiselleştirme**: Yapay zeka, kullanıcı davranışlarını ve tercihlerini analiz ederek kişiselleştirilmiş öneriler, içerik ve deneyimler sunabilir.
Örnek: Netflix gibi yayın hizmetleri, izleme geçmişine dayalı film ve program önerileri sunarak kullanıcı etkileşimini ve memnuniyetini artırır.
- **Otomasyon ve Verimlilik**: Yapay zeka tekrarlayan görevleri otomatikleştirerek iş akışlarını düzenler ve operasyonel verimliliği artırır.
Örnek: Müşteri hizmetleri uygulamaları, yapay zeka destekli sohbet robotları ile sık sorulan soruları yanıtlayarak yanıt sürelerini kısaltır ve insan temsilcilerin daha karmaşık sorunlara odaklanmasını sağlar.
- **Geliştirilmiş Kullanıcı Deneyimi**: Yapay zeka, ses tanıma, doğal dil işleme ve tahmin edici metin gibi akıllı özellikler sunarak genel kullanıcı deneyimini iyileştirir.
Örnek: Siri ve Google Asistan gibi sanal asistanlar, sesli komutları anlayarak kullanıcının cihazlarla etkileşimini kolaylaştırır.

### Tüm bunlar güzel, peki neden Yapay Zeka Ajan Çerçevelerine ihtiyacımız var?

Yapay Zeka Ajan çerçeveleri, sadece yapay zekadan daha fazlasını temsil eder. Kullanıcılar, diğer ajanlar ve ortam ile etkileşime geçip belirli hedeflere ulaşabilen akıllı ajanlar yaratmayı mümkün kılar. Bu ajanlar otonom davranış sergileyebilir, kararlar alabilir ve değişen koşullara uyum sağlayabilir. İşte Yapay Zeka Ajan Çerçeveleri tarafından sağlanan bazı temel yetenekler:

- **Ajan İş Birliği ve Koordinasyonu**: Birden fazla yapay zeka ajanının birlikte çalışmasını, iletişim kurmasını ve karmaşık görevleri çözmek üzere koordinasyonunu sağlar.
- **Görev Otomasyonu ve Yönetimi**: Çok adımlı iş akışlarını otomatikleştirme, görev yetkilendirme ve ajanlar arasında dinamik görev yönetimi mekanizmaları sunar.
- **Bağlamsal Anlayış ve Uy adap orta**: Ajanları bağlamı anlama, değişen ortamlara uyum sağlama ve gerçek zamanlı bilgilere dayalı karar alma becerileriyle donatır.

Özetle, ajanlar size daha fazlasını yapma, otomasyonu bir sonraki seviyeye taşıma ve ortamlarından öğrenip uyum sağlayabilen daha akıllı sistemler yaratma imkanı verir.

## Ajanın yeteneklerini hızlıca prototiplemek, yinelemek ve geliştirmek nasıl mümkün?

Bu hızla değişen bir alan, ancak çoğu Yapay Zeka Ajan Çerçevesinde yaygın olan bazı şeyler vardır: modüler bileşenler, iş birliği araçları ve gerçek zamanlı öğrenme. Bunlara daha yakından bakalım:

- **Modüler Bileşenler Kullanın**: Yapay zeka SDK'ları, yapay zeka ve hafıza bağlantıları, doğal dil veya kod eklentileri ile işlev çağrısı, istem şablonları ve daha fazlası gibi önceden hazırlanmış bileşenler sunar.
- **İş Birliği Araçlarından Yararlanın**: Ajanları belirli roller ve görevlerle tasarlayarak iş birliği iş akışlarını test edip geliştirmeyi sağlar.
- **Gerçek Zamanlı Öğrenin**: Ajanların etkileşimlerden öğrenip davranışlarını dinamik olarak ayarladığı geri bildirim döngüleri uygulayarak sürekli gelişim sağlar.

### Modüler Bileşenler Kullanın

Microsoft Agent Framework gibi SDK'lar, yapay zeka bağlantıları, araç tanımları ve ajan yönetimi gibi önceden hazırlanmış bileşenler sunar.

**Takımlar nasıl kullanabilir:** Takımlar, bu bileşenleri kullanarak sıfırdan başlamadan hızlıca işlevsel prototipler oluşturabilir, böylece hızlı deneyler yapılabilir ve yinelemeler sağlanabilir.

**Pratikte nasıl çalışır:** Kullanıcı girdisinden bilgi çıkarmak için önceden hazırlanmış bir ayrıştırıcı kullanabilir, veri depolamak ve erişmek için hafıza modülü, kullanıcıyla etkileşim için istem oluşturucu kullanabilirsiniz; tüm bunları baştan inşa etmek zorunda kalmazsınız.

**Örnek kod**. Microsoft Agent Framework ile `FoundryChatClient` kullanarak modeli kullanıcı girdisiyle araç çağrısı yapmaya nasıl yönlendirebileceğinize bakalım:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Bu örnekten görebileceğiniz, kullanıcı girdisinden uçuş rezervasyonu talebinin origin, destination ve tarih gibi anahtar bilgileri çıkarmak için önceden hazırlanmış bir ayrıştırıcı nasıl kullanılabilir. Bu modüler yaklaşım, yüksek seviyeli mantığa odaklanmanızı sağlar.

### İş Birliği Araçlarından Yararlanın

Microsoft Agent Framework gibi çerçeveler, birlikte çalışabilen birden fazla ajan yaratmayı kolaylaştırır.

**Takımlar nasıl kullanabilir:** Takımlar, ajanları belirli roller ve görevlerle tasarlayarak iş birliği iş akışlarını test edip geliştirebilir ve genel sistem verimliliğini artırabilir.

**Pratikte nasıl çalışır:** Veri getirme, analiz veya karar verme gibi uzmanlaşmış işlevlere sahip ajanlardan oluşan bir ekip oluşturabilirsiniz. Bu ajanlar, kullanıcı sorgusunu yanıtlamak veya bir görevi tamamlamak gibi ortak bir hedefe ulaşmak için iletişim kurar ve bilgi paylaşır.

**Örnek kod (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Önceki kodda görebileceğiniz, birden fazla ajanı birlikte çalıştırarak veri analizini içeren bir görev nasıl oluşturulur. Her ajan belirli bir işlevi yerine getirir ve istenen sonuca ulaşmak için ajanlar koordine edilir. Uzman rollerle atanmış ajanlar oluşturarak görev verimliliği ve performansı artırabilirsiniz.

### Gerçek Zamanlı Öğrenin

Gelişmiş çerçeveler, gerçek zamanlı bağlam anlayışı ve uyum sağlama yetenekleri sağlar.

**Takımlar nasıl kullanabilir:** Takımlar, ajanların etkileşimlerden öğrenip davranışlarını dinamik olarak ayarladığı geri bildirim döngüleri uygulayarak yeteneklerin sürekli geliştirilmesi ve iyileştirilmesini sağlar.

**Pratikte nasıl çalışır**: Ajanlar, kullanıcı geri bildirimlerini, çevresel verileri ve görev sonuçlarını analiz ederek bilgi tabanlarını güncelleyebilir, karar alma algoritmalarını ayarlayabilir ve zamanla performansı iyileştirebilir. Bu yinelemeli öğrenme süreci, ajanların değişen koşullara ve kullanıcı tercihlerine uyum sağlamasını mümkün kılarak genel sistem etkinliğini artırır.

## Microsoft Agent Framework ile Microsoft Foundry Agent Service arasındaki farklar nelerdir?

Bu yaklaşımları karşılaştırmanın birçok yolu vardır, ancak tasarım, yetenekler ve hedef kullanım senaryoları açısından bazı temel farklara bakalım:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework, `FoundryChatClient` kullanarak AI ajanları oluşturmak için özelleştirilmiş bir SDK sağlar. Geliştiricilerin Azure OpenAI modellerini yerleşik araç çağrıları, konuşma yönetimi ve Azure kimlik doğrulaması yoluyla kurumsal düzeyde güvenlik ile kullanan ajanlar oluşturmasına olanak tanır.

**Kullanım Alanları**: Araç kullanımı, çok adımlı iş akışları ve kurumsal entegrasyon senaryolarıyla üretime hazır AI ajanları oluşturmak.

Microsoft Agent Framework'ün bazı önemli temel kavramları şunlardır:

- **Ajanlar**. Bir ajan `FoundryChatClient` ile oluşturulur ve bir ad, talimatlar ve araçlarla yapılandırılır. Ajan şunları yapabilir:
  - **Kullanıcı mesajlarını işleyebilir** ve yanıtları Azure OpenAI modelleri kullanarak oluşturabilir.
  - **Araçları çağırabilir** konuşma bağlamına göre otomatik olarak.
  - **Konuşma durumunu** birden fazla etkileşim boyunca sürdürebilir.

  İşte bir ajan oluşturmayı gösteren bir kod örneği:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Araçlar**. Çerçeve, ajanların otomatik olarak çağırabileceği Python fonksiyonları olarak araçlar tanımlamayı destekler. Araçlar ajan oluşturulurken kayıt edilir:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Çok Ajanlı Koordinasyon**. Farklı uzmanlıklara sahip birden fazla ajan oluşturabilir ve çalışmalarını koordine edebilirsiniz:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure Kimlik Entegrasyonu**. Çerçeve, API anahtarlarını doğrudan yönetme ihtiyacını ortadan kaldıran güvenli, anahtarsız kimlik doğrulama için `AzureCliCredential` (veya `DefaultAzureCredential`) kullanır.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (eski adıyla Azure AI Agent Service), ajanlar oluşturmak, dağıtmak ve ölçeklendirmek için yönetilen bir platformdur. Prompt ajanları, ses tabanlı prompt ajanları ve barındırılan ajanları destekler; Microsoft Foundry’den modeller ve araçlar sunar.

Foundry kimlik doğrulama, ölçeklendirme ve izlenebilirlik sağlar. Seçtiğiniz ajan türü, Foundry'nin orkestrasyonu yönetip yönetmeyeceğini veya kendi ajan kodunuzu çalıştırıp çalıştırmayacağını belirler.

Bu kurs, Microsoft Agent Framework ile Foundry Agent Service V2'yi kullanır. Foundry tarafından yönetilen barındırma istediğinizde çerçeve kodunuzu barındırılan ajan olarak dağıtın.

Önizleme durumu, yeteneğe bağlıdır. Microsoft Copilot harness (önizleme), hizmetin tamamının durumu değil, isteğe bağlı bir çalışma zamanıdır.

Aşağıdaki SDK kod parçacıkları ve thread/run kavramları, kursun V2 Yanıt API yığını değil, eski Agent Service API'sını gösterir. O model için bağlı [güncel prompt-agent dokümantasyonunu](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) kullanın. Eski örnek, kullanıcı tanımlı bir araç ile ajan oluşturur:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Temel kavramlar

Microsoft Foundry Agent Service'in aşağıdaki temel kavramları vardır:

- **Ajan**. Microsoft Foundry Agent Service, Microsoft Foundry ile entegredir. Microsoft Foundry içinde bir AI Ajan, soruları yanıtlamak (RAG), eylemler gerçekleştirmek veya iş akışlarını tamamen otomatikleştirmek için kullanılabilen "akıllı" bir mikroservis olarak hareket eder. Bunu, üretken AI modellerinin gücünü, gerçek dünya veri kaynaklarına erişip etkileşim kurmasını sağlayan araçlarla birleştirerek başarır. İşte bir ajan örneği:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Bu örnekte, `gpt-5-mini` modeli, `my-agent` adı ve `You are helpful agent` talimatları ile bir ajan oluşturulur. Ajan, kod yorumlama görevlerini gerçekleştirmek için araçlar ve kaynaklarla donatılmıştır.

- **Thread ve mesajlar**. Thread (konu dizisi) başka önemli bir kavramdır. Bir ajan ile kullanıcı arasındaki konuşmayı veya etkileşimi temsil eder. Thread'ler, bir konuşmanın ilerlemesini takip etmek, bağlam bilgisini depolamak ve etkileşim durumunu yönetmek için kullanılabilir. İşte bir thread örneği:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    Önceki kodda bir thread oluşturulur. Ardından, thread'e bir mesaj gönderilir. `create_and_process_run` çağrılarak ajan, thread üzerinde çalışma yapması istenir. Son olarak mesajlar alınır ve ajanın yanıtını görmek için günlüklenir. Mesajlar, kullanıcı ile ajan arasındaki konuşmanın ilerlemesini gösterir. Aynı zamanda mesajların metin, resim veya dosya gibi farklı türlerde olabileceğini anlamak da önemlidir; yani ajan çalışması örneğin bir resim ya da metin yanıtı oluşturmuş olabilir. Bir geliştirici olarak, bu bilgiyi yanıtı daha fazla işlemek veya kullanıcıya sunmak için kullanabilirsiniz.

- **Microsoft Agent Framework ile entegre olur**. Microsoft Foundry Agent Service, Microsoft Agent Framework ile sorunsuz çalışır; yani `FoundryChatClient` kullanarak ajanlar oluşturabilir ve bunları üretim senaryoları için Agent Service aracılığıyla dağıtabilirsiniz.

**Kullanım Alanları**: Microsoft Foundry Agent Service, güvenli, ölçeklenebilir ve esnek AI ajan dağıtımı gerektiren kurumsal uygulamalar için tasarlanmıştır.

## Bu yaklaşımlar arasındaki fark nedir?
 
Benzerlik var gibi görünse de tasarım, yetenekler ve hedef kullanım senaryoları açısından bazı önemli farklar vardır:
 
- **Microsoft Agent Framework (MAF)**: AI ajanları oluşturmak için üretime hazır bir SDK'dır. Araç çağrıları, konuşma yönetimi ve Azure kimlik entegrasyonu ile ajanlar oluşturmak için optimize edilmiş bir API sunar.
- **Microsoft Foundry Agent Service**: Microsoft Foundry içinde ajanlar için bir platform ve dağıtım hizmetidir. Azure OpenAI, Azure AI Search, Bing Search ve kod yürütme gibi hizmetlere yerleşik bağlantı imkanı sağlar.
 
Hangi seçeneği tercih edeceğinizden hala emin değil misiniz?

### Kullanım Alanları
 
Bazı yaygın kullanım senaryolarına göz atarak size yardımcı olmaya çalışalım:
 
> S: Üretim AI ajan uygulamaları geliştiriyorum ve hızlıca başlamam gerekiyor
>

>C: Microsoft Agent Framework mükemmel bir seçimdir. Sadece birkaç satır kodla ajanları araçlar ve talimatlarla tanımlamanızı sağlayan, `FoundryChatClient` aracılığıyla basit, Python tarzı bir API sunar.

>S: Arama ve kod yürütme gibi Azure entegrasyonları içeren kurumsal düzeyde dağıtım ihtiyacım var
>
> C: Microsoft Foundry Agent Service en uygun olanıdır. Birden çok model, Azure AI Search, Bing Search ve Azure Functions için yerleşik yetenekler sunan bir platform hizmetidir. Foundry Portal’da ajanlarınızı kolayca oluşturabilir ve ölçeklendirebilirsiniz.
 
> S: Hala kararsızım, sadece bir seçenek verin
>
> C: Öncelikle Microsoft Agent Framework ile ajanlarınızı oluşturun, ardından üretimde bunları dağıtmak ve ölçeklendirmek istediğinizde Microsoft Foundry Agent Service’i kullanın. Bu yaklaşım, ajan mantığınız üzerinde hızlı iterasyon yapmanızı sağlarken kurumsal dağıtım için net bir yol sunar.
 
Önemli farkları bir tabloyla özetleyelim:

| Çerçeve | Odak | Temel Kavramlar | Kullanım Alanları |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Araç çağırma ile kolaylaştırılmış ajan SDK'sı | Ajanlar, Araçlar, Azure Kimlik Doğrulama | AI ajanları oluşturma, araç kullanımı, çok adımlı iş akışları |
| Microsoft Foundry Agent Service | Esnek modeller, kurumsal güvenlik, Kod üretimi, Araç çağırma | Modülerlik, İşbirliği, Süreç Orkestrasyonu | Güvenli, ölçeklenebilir ve esnek AI ajan dağıtımı |

## Microsoft ajan türlerine genel bakış

Microsoft ajanları platforma göre sınıflandırır, bu nedenle aynı kelime farklı seçenekleri tanımlayabilir. Bir sorudan başlayın: **orkestrasyon ve çalışma zamanı kimin kontrolünde — Microsoft mu yoksa siz misiniz?** Orkestrasyon, sıradaki adımı belirlemek anlamına gelir: bir modeli çağırmak, bir araç kullanmak veya işi devretmek. Çalışma zamanı, bu adımları gerçekleştiren ortamdır.

Bu soruyu Ders 01'deki davranışa dayalı ajan türlerinden ayrı tutun. Amaç odaklı bir seyahat asistanı birden çok Microsoft platformunu kullanabilir. Burada, onu nasıl oluşturup çalıştıracağınızı seçiyorsunuz, amacını değiştirmiyorsunuz. Önce ajan yürütmesinin ne kadarını yönetmek istediğinize karar verin, ardından platform seçeneklerini karşılaştırın.

### Microsoft 365 Copilot

Kullanıcılarınız Microsoft 365 Copilot'ta çalışıyorsa, Copilot'un kendi motorunu genişletmekle ayrı motoru olan bir ajan bağlamak arasında seçim yapın. Her iki yaklaşım da ajanı insanların çalıştığı yere koyabilir; önemli fark, modelleri ve orkestrasyonu kimin kontrol ettiğidir.

| Türü | Nedir | Kim çalıştırır | İle oluştur |
| --- | --- | --- | --- |
| Bildirimsel ajan | Talimatlarınızı, bilginizi ve eylemlerinizi Copilot'un orkestratörüne ve modellerine ekler. Microsoft 365 güvenliği, uyumluluğu ve Sorumlu AI gereksinimlerini devralır. | Microsoft, Microsoft 365 içinde motoru çalıştırır. Ek ajan barındırma yok. | Agent Builder veya Copilot Studio; desteklenen profesyonel kod senaryoları için güncel öneri Work IQ Geliştirici Araçlarıdır. |
| Özel motor ajan | Karmaşık, otonom veya ajanlar arası senaryolar için modelleri, orkestrasyonu, bilgiyi ve becerileri seçmenizi sağlar. | Seçtiğiniz motor, Copilot'un yerleşik orkestrasyonunun dışında çalışır. Özel çözümler Microsoft 365 dışında barındırma gerektirir; Copilot Studio yönetilen bir seçenek sunar. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ajanın göründüğü uygulamaya göre sadece seçim yapmayın. Bir Teams veya Outlook deneyimi otomatik olarak bildirimsel ajan anlamına gelmez. O deneyimin arkasında kendi modellerinize ve orkestrasyonunuza ihtiyacınız varsa, bunun yerine özel motor ajanı düşünün. Özel motorla, çözümünüzün güvenlik, uyumluluk ve Sorumlu AI gereksinimlerini karşıladığından da siz sorumlusunuz.

### Microsoft Foundry Agent Service

Azure'da, Foundry Agent Service konfigürasyon ve kod arasında benzer bir seçenek sunar. Talimatlar, model ve araçlar ihtiyaçlarınızı tanımladığında bir prompt ajanı seçin. Uygulamanız çerçeve ve orkestrasyon sağlamalıysa barındırılan ajanı seçin.

| Türü | Nedir | Kim çalıştırır | Ne zaman seçilir |
| --- | --- | --- | --- |
| Prompt ajanı | Model, talimatlar ve araçların sürümlenmiş konfigürasyonu, Responses API aracılığıyla çağrılır. | Foundry orkestrasyonu ve çalışma zamanını yönetir. | Orkestrasyon kodu dağıtmadan en hızlı yolu istiyorsanız. |
| Ses tabanlı prompt ajanı | Voice Live aracılığıyla bağlı gerçek zamanlı ses ajanı. | Foundry ses orkestrasyonunu yönetir. | Ses orkestrasyonu barındırmadan sesli etkileşimlere ihtiyacınız varsa. |
| Barındırılan ajan | Microsoft Agent Framework veya LangGraph gibi çerçeveniz ve kodunuz, bir konteynerde çalışır. | Ajan mantığı sizin kontrolünüzde; Foundry uç noktayı, kimliği, ölçeklemeyi ve gözlemlenebilirliği sağlar. | Kendi çerçevenize, duruma, ara katmana veya çoklu ajan orkestrasyonuna ihtiyacınız varsa. Bu kursun Agent Framework kodu için dağıtım yoludur. |

Foundry çağırmak için kayıtlı bir ajan gerekmez. Uygulamanız her istekte model, talimat ve araçlar sağlıyorsa Responses API'yı doğrudan çağırın. Bu seçeneği kayıtlı bir prompt ajanından ayrı tutun: ajan tanımı uygulamanızda, sürümlenmiş Foundry ajan kaynağında değil.

> [!NOTE]
> Foundry bildirimsel iş akışları (önizleme) 1 Aralık 2026'da sona erdi. Onun yerine Microsoft Agent Framework ile kod tabanlı orkestrasyon kullanın. Bu sona erdirme barındırılan ajanlardaki kod tabanlı orkestrasyonu etkilemez. [iş akışı geçiş rehberine](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) bakın.

### Microsoft Copilot harness — yeni bir ajan türü değil, çalışma zamanı

Harness, ajan döngüsünü çalıştıran model etrafındaki motordur. **Microsoft Copilot harness (önizleme)** çalışma zamanında sonraki adımı belirler, araçları çağırır, becerileri uygular, sandbox'ta dosyalarla çalışır ve alt ajanlara görevler devreder. Microsoft bu döngüyü ve sandbox'ı yönetir; siz bilgi, beceri ve araçları sağlarsınız.

**Foundry'de (genel önizleme)** 28 Ekim 2026'da duyurulan, harness prompt ajanlar için isteğe bağlı bir çalışma zamanıdır. Kaynağınız hâlâ bir prompt ajandır ve hala Responses API ile çağrılır. Bu çalışma zamanını seçmek, ajanınızı barındırılan ajana dönüştürmez.

Dahili dosya sistemi, kabuk, web-getirme ve alt ajan araçları ile desteklenen MCP araçları ve `SKILL.md` olarak paketlenmiş yeniden kullanılabilir beceriler ekler. Her konuşmaya ayrı sandbox alanı sağlanır. Bu fikri [Ders 12'deki bağlam mühendisliğine](../12-context-engineering/README.md) bağlayın: beceriler ajana tekrar kullanılabilir işlemler ve iş için destekleyici bağlam sağlar.

**Copilot Studio'da (önizleme)** harness standart harness yerine bir seçenektir. Ajanı açık konuşma konuları oluşturmak yerine doğal dilde tanımlayın. Beceriler prompt araçlarının yerini alır, kancalar konuların, kod yorumlayıcı yerleşiktir. Bellek (önizleme) önceki etkileşimlerden bağlam ekler; temel bellek kavramları için [Ders 13](../13-agent-memory/README.md) inceleyin. Bu ajanları oluşturma, test etme, değerlendirme ve kullanma Copilot Kredileri üzerinden kullanım tabanlı faturalandırma tüketebilir.

Seçmeden önce önizleme sınırlarını kontrol edin. Foundry'de harness'ı sadece ajan oluştururken seçin; mevcut ajan değiştirilemez ve modelinizi getirme desteklenmez. Copilot Studio'da da oluştururken seçilir ancak mevcut dokümantasyon standart harness ajanından harness powered ajana geçişi destekler; geri dönüş yoktur. İki platformun geçiş seçeneklerinin özdeş olduğunu varsamayın. Microsoft Foundry harness önizlemesini üretim iş yükleri için önermiyor.

### Hangi tercihi yapmalıyım?

> S: Ajanım Teams veya Outlook'ta bulunuyor ve her şeyi Microsoft yönetmesini istiyorum.
>
> C: Microsoft 365 Copilot motorunu kullanan bildirimsel ajanı seçin.

> S: Azure'da en hızlı yönetilen ajanı istiyorum.
>
> C: Foundry prompt ajanla başlayın.

> S: Prompt ajanım çok adımlı dosya, araç ve beceri işleri yapmalı, önizleme uygundur.
>
> C: Microsoft Copilot harness (önizleme) ile prompt ajanı düşünün.

> S: Kendi çerçevem, durumum, ara katmanım veya çoklu ajan orkestrasyonum olmalı.
>
> C: Foundry barındırılan ajanı seçin.

> S: Kendi modellerim ve orkestrasyonum olmalı ama kullanıcılar ajanı Microsoft 365 Copilot'ta karşılaşıyor.
>
> C: Özel motor ajanı seçin.

Genel kural: **Beyni Microsoft mu yönetsin? Bildirimsel ya da prompt ajan. Beynin sahibi siz mi olmalısınız? Özel motor ya da barındırılan ajan.** Burada "beyin" sadece model seçimi değil, orkestrasyon anlamına gelir.

### Bilgi kontrolü

**1. Microsoft Copilot harness yeni bir ajan türü müdür?**

<details>
<summary>Cevap</summary>

Hayır. Bu bir çalışma zamanı seçeneğidir; Foundry prompt ajanı hâlâ prompt ajanıdır.
</details>

**2. Hangi Foundry ajan türü Microsoft Agent Framework kodunu dağıtır?**

<details>
<summary>Cevap</summary>

Barındırılan ajan.
</details>

**3. Hangi Microsoft 365 ajan türü Copilot'un kendi orkestratörünü kullanır?**

<details>
<summary>Cevap</summary>

Bildirimsel ajan.
</details>

## Mevcut Azure ekosistemi araçlarımı doğrudan entegre edebilir miyim yoksa ayrı çözümlere mi ihtiyacım var?

Cevap evet, özellikle Microsoft Foundry Agent Service ile mevcut Azure ekosistem araçlarınızı doğrudan entegre edebilirsiniz çünkü diğer Azure hizmetleriyle sorunsuz çalışacak şekilde tasarlanmıştır. Örneğin Bing, Azure AI Search ve Azure Functions'ı entegre edebilirsiniz. Ayrıca Microsoft Foundry ile derin entegrasyon vardır.

Microsoft Agent Framework ayrıca `FoundryChatClient` ve Azure kimliği aracılığıyla Azure hizmetleri ile entegre olarak agent araçlarınızdan Azure hizmetlerini doğrudan çağırmanıza olanak tanır.

## Örnek Kodlar

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Ajan Çerçeveleri hakkında daha fazla sorunuz mu var?

Diğer öğrenenlerle tanışmak, ofis saatlerine katılmak ve AI Ajanları sorularınızı yanıtlatmak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kanalına katılın.

## Referanslar

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot bildirimsel ve özel motor ajanları karşılaştırması</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry'de prompt ajanlar</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copilot harness ile prompt ajanların kullanımı (önizleme)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Foundry'de Microsoft Copilot harness duyurusu (28 Ekim 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio'da Microsoft Copilot harness (önizleme)</a>

## Önceki Ders

[AI Ajanlarına ve Kullanım Senaryolarına Giriş](../01-intro-to-ai-agents/README.md)

## Sonraki Ders

[Agentic Tasarım Kalıplarını Anlama](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->