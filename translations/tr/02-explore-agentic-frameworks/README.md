[![Yapay Zekâ Ajanı Çerçevelerini Keşfetme](../../../translated_images/tr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Yapay Zekâ Ajanı Çerçevelerini Keşfedin

Yapay zekâ ajanı çerçeveleri, yapay zekâ ajanlarının oluşturulmasını, dağıtılmasını ve yönetilmesini kolaylaştırmak için tasarlanmış yazılım platformlarıdır. Bu çerçeveler, geliştiricilere karmaşık yapay zekâ sistemlerinin geliştirilmesini kolaylaştıran önceden oluşturulmuş bileşenler, soyutlamalar ve araçlar sunar.

Bu çerçeveler, yapay zekâ ajanı geliştirmedeki yaygın zorluklara standart yaklaşımlar sunarak geliştiricilerin uygulamalarının kendine özgü yönlerine odaklanmasına yardımcı olur. Yapay zekâ sistemleri oluştururken ölçeklenebilirliği, erişilebilirliği ve verimliliği artırırlar.

## Giriş 

Bu derste ele alınacak konular:

- Yapay zekâ ajanı çerçeveleri nedir ve geliştiricilerin neler yapmasını sağlar?
- Ekipler bunları kullanarak ajanlarının yeteneklerini nasıl hızla prototipleyebilir, yineleyebilir ve geliştirebilir?
- Microsoft tarafından oluşturulan çerçeveler ile araçlar arasındaki farklar nelerdir? (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ve <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mevcut Azure ekosistemi araçlarımı doğrudan tümleştirebilir miyim, yoksa bağımsız çözümlere mi ihtiyacım var?
- Microsoft Foundry Agent Service nedir ve bana nasıl yardımcı olur?
- Hangi Microsoft ajan türleri ihtiyaçlarınıza uygundur ve Microsoft Copilot altyapısının (önizleme sürümü) çalışma zamanını nasıl değiştirir?

## Öğrenme hedefleri

Bu dersin hedefleri, aşağıdakileri anlamanıza yardımcı olmaktır:

- Yapay zekâ geliştirmede yapay zekâ ajanı çerçevelerinin rolü.
- Akıllı ajanlar oluşturmak için yapay zekâ ajanı çerçevelerinden nasıl yararlanılacağı.
- Yapay zekâ ajanı çerçevelerinin sağladığı temel yetenekler.
- Microsoft Agent Framework ile Microsoft Foundry Agent Service arasındaki farklar.
- Orkestrasyonun ve çalışma zamanının kime ait olduğuna göre Microsoft ajan türlerinin nasıl seçileceği ve bir ajan türünün Microsoft Copilot altyapısından nasıl ayırt edileceği (önizleme sürümü).

## Yapay zekâ ajanı çerçeveleri nedir ve geliştiricilerin neler yapmasını sağlar?

Geleneksel yapay zekâ çerçeveleri, yapay zekâyı uygulamalarınıza tümleştirmenize ve uygulamalarınızı şu şekillerde daha iyi hâle getirmenize yardımcı olabilir:

- **Kişiselleştirme**: Yapay zekâ; kişiselleştirilmiş öneriler, içerikler ve deneyimler sunmak için kullanıcı davranışlarını ve tercihlerini analiz edebilir.
Örnek: Netflix gibi yayın hizmetleri, izleme geçmişine göre film ve dizi önererek kullanıcı etkileşimini ve memnuniyetini artırmak için yapay zekâ kullanır.
- **Otomasyon ve Verimlilik**: Yapay zekâ yinelenen görevleri otomatikleştirebilir, iş akışlarını kolaylaştırabilir ve operasyonel verimliliği artırabilir.
Örnek: Müşteri hizmetleri uygulamaları, yaygın soruları yanıtlamak için yapay zekâ destekli sohbet robotlarından yararlanır; böylece yanıt süreleri kısalır ve insan temsilciler daha karmaşık konulara odaklanabilir.
- **Gelişmiş Kullanıcı Deneyimi**: Yapay zekâ; ses tanıma, doğal dil işleme ve tahmine dayalı metin gibi akıllı özellikler sunarak genel kullanıcı deneyimini geliştirebilir.
Örnek: Siri ve Google Assistant gibi sanal asistanlar, sesli komutları anlayıp yanıtlamak için yapay zekâ kullanır; böylece kullanıcıların cihazlarıyla etkileşim kurması kolaylaşır.

### Bunların hepsi kulağa harika geliyor, değil mi? Peki neden yapay zekâ ajanı çerçevesine ihtiyacımız var?

Yapay zekâ ajanı çerçeveleri, yapay zekâ çerçevelerinden daha fazlasını sunar. Belirli hedeflere ulaşmak için kullanıcılarla, diğer ajanlarla ve ortamla etkileşim kurabilen akıllı ajanların oluşturulmasını sağlamak üzere tasarlanmışlardır. Bu ajanlar özerk davranabilir, kararlar alabilir ve değişen koşullara uyum sağlayabilir. Yapay zekâ ajanı çerçevelerinin sağladığı bazı temel yeteneklere bakalım:

- **Ajan İş Birliği ve Eşgüdümü**: Karmaşık görevleri çözmek için birlikte çalışabilen, iletişim kurabilen ve eşgüdüm sağlayabilen birden fazla yapay zekâ ajanı oluşturulmasını sağlar.
- **Görev Otomasyonu ve Yönetimi**: Ajanlar arasında çok adımlı iş akışlarını otomatikleştirme, görev devretme ve dinamik görev yönetimi mekanizmaları sunar.
- **Bağlamsal Anlayış ve Uyarlama**: Ajanlara bağlamı anlama, değişen ortamlara uyum sağlama ve gerçek zamanlı bilgilere dayanarak karar verme yeteneği kazandırır.

Özetle ajanlar, daha fazlasını yapmanıza ve otomasyonu bir üst seviyeye taşımanıza olanak tanır; ortamlarına uyum sağlayıp onlardan öğrenebilen daha akıllı sistemler oluşturmanıza yardımcı olur.

## Ajanın yetenekleri nasıl hızla prototiplenebilir, yinelenebilir ve geliştirilebilir?

Bu alan hızla gelişiyor; ancak modüler bileşenler, iş birliğine dayalı araçlar ve gerçek zamanlı öğrenme gibi, çoğu yapay zekâ ajanı çerçevesinde ortak olan ve hızla prototip oluşturup yineleme yapmanıza yardımcı olabilecek bazı özellikler var. Bunları inceleyelim:

- **Modüler Bileşenlerden Yararlanın**: Yapay zekâ SDK'ları; yapay zekâ ve bellek bağlayıcıları, doğal dil veya kod eklentileri kullanarak işlev çağırma, istem şablonları ve daha fazlası gibi önceden oluşturulmuş bileşenler sunar.
- **İş Birliğine Dayalı Araçlardan Yararlanın**: Ajanları belirli roller ve görevlerle tasarlayarak iş birliğine dayalı iş akışlarını test etmelerini ve iyileştirmelerini sağlayın.
- **Gerçek Zamanlı Öğrenme**: Ajanların etkileşimlerden öğrenip davranışlarını dinamik olarak ayarladığı geri bildirim döngüleri uygulayın.

### Modüler Bileşenlerden Yararlanın

Microsoft Agent Framework gibi SDK'lar, yapay zekâ bağlayıcıları, araç tanımları ve ajan yönetimi gibi önceden oluşturulmuş bileşenler sunar.

**Ekipler bunları nasıl kullanabilir?**: Ekipler bu bileşenleri bir araya getirerek sıfırdan başlamadan işlevsel bir prototip oluşturabilir; böylece hızlı deneyler yapıp yineleme olanağı elde eder.

**Uygulamada nasıl çalışır?**: Bu bileşenleri sıfırdan oluşturmanız gerekmeden kullanıcı girdilerinden bilgi çıkarmak için önceden oluşturulmuş bir ayrıştırıcı, verileri depolayıp almak için bir bellek modülü ve kullanıcılarla etkileşim kurmak için bir istem oluşturucu kullanabilirsiniz.

**Örnek kod**. Modelin kullanıcı girdilerine araç çağrıları kullanarak yanıt vermesini sağlamak için Microsoft Agent Framework'ün `FoundryChatClient` ile nasıl kullanılabileceğine ilişkin bir örneğe bakalım:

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

Bu örnekte, uçuş rezervasyonu isteğinin kalkış yeri, varış yeri ve tarih gibi temel bilgilerini kullanıcı girdilerinden çıkarmak için önceden oluşturulmuş bir ayrıştırıcıdan nasıl yararlanabileceğinizi görebilirsiniz. Bu modüler yaklaşım, üst düzey mantığa odaklanmanıza olanak tanır.

### İş Birliğine Dayalı Araçlardan Yararlanın

Microsoft Agent Framework gibi çerçeveler, birlikte çalışabilen birden fazla ajanın oluşturulmasını kolaylaştırır.

**Ekipler bunları nasıl kullanabilir?**: Ekipler, iş birliğine dayalı iş akışlarını test edip iyileştirmek ve sistemin genel verimliliğini artırmak için belirli rollere ve görevlere sahip ajanlar tasarlayabilir.

**Uygulamada nasıl çalışır?**: Her ajanın veri alma, analiz veya karar verme gibi uzmanlaşmış bir işlevi olduğu bir ajan ekibi oluşturabilirsiniz. Bu ajanlar; kullanıcı sorgularını yanıtlama veya bir görevi tamamlama gibi ortak bir hedefe ulaşmak için iletişim kurabilir ve bilgi paylaşabilir.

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

Önceki kodda, verileri analiz etmek için birden fazla ajanın birlikte çalışmasını içeren bir görevin nasıl oluşturulabileceğini görüyorsunuz. Her ajan belirli bir işlevi yerine getirir ve istenen sonuca ulaşmak için ajanların eşgüdümü sağlanarak görev yürütülür. Uzmanlaşmış rollere sahip özel ajanlar oluşturarak görev verimliliğini ve performansını artırabilirsiniz.

### Gerçek Zamanlı Öğrenme

Gelişmiş çerçeveler, bağlamı gerçek zamanlı olarak anlama ve uyarlama yetenekleri sunar.

**Ekipler bunları nasıl kullanabilir?**: Ekipler, ajanların etkileşimlerden öğrenip davranışlarını dinamik olarak ayarladığı geri bildirim döngüleri uygulayabilir; bu da yeteneklerin sürekli geliştirilmesini ve iyileştirilmesini sağlar.

**Uygulamada nasıl çalışır?**: Ajanlar, bilgi tabanlarını güncellemek, karar verme algoritmalarını ayarlamak ve zaman içinde performanslarını artırmak için kullanıcı geri bildirimlerini, çevresel verileri ve görev sonuçlarını analiz edebilir. Bu yinelemeli öğrenme süreci, ajanların değişen koşullara ve kullanıcı tercihlerine uyum sağlamasına olanak tanıyarak sistemin genel etkinliğini artırır.

## Microsoft Agent Framework ile Microsoft Foundry Agent Service arasındaki farklar nelerdir?

Bu yaklaşımları karşılaştırmanın birçok yolu var; ancak tasarımları, yetenekleri ve hedef kullanım senaryoları açısından bazı temel farklara bakalım:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework, ajanlar ve çoklu ajan iş akışları oluşturmak için SDK'lar sunar. `FoundryChatClient` uygulamanızı bir Foundry projesindeki model dağıtımına bağlar; Foundry tarafından yönetilen bir ajan oluşturmaz veya yayımlamaz. Kod ve araçlar çağrıyı yapan süreçte çalışır, Azure kimliği ise anahtarsız erişim sağlar.

**Kullanım Senaryoları**: Araç kullanımı, çok adımlı iş akışları ve kurumsal tümleştirme senaryoları içeren, üretime hazır yapay zekâ ajanları oluşturma.

Microsoft Agent Framework'ün bazı önemli temel kavramları şunlardır:

- **Ajanlar**. `FoundryChatClient` model istemcisidir. Çağrıldığında `provider.as_agent()` uygulamanızda ad, yönergeler ve araçlarla yapılandırılmış bir Agent Framework ajanı oluşturur. Ajan şunları yapabilir:
  - **Kullanıcı mesajlarını işleme** ve Foundry projenizdeki bir model dağıtımını kullanarak yanıtlar oluşturma.
  - **Araçları çağırma** konuşma bağlamına göre otomatik olarak.
  - **Bir konuşmayı sürdürme** uygulamanız aynı iş parçacığını yeniden kullandığında.

  Ajan oluşturmayı gösteren bir kod parçacığı aşağıda verilmiştir:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Araçlar**. Çerçeve, ajanın otomatik olarak çağırabileceği araçların Python işlevleri olarak tanımlanmasını destekler. Ajan oluşturulurken araçlar kaydedilir:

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

- **Çoklu Ajan Eşgüdümü**. Farklı uzmanlıklara sahip birden fazla ajan oluşturabilir ve çalışmalarını eşgüdüm sağlayarak yürütebilirsiniz:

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

- **Azure Kimlik Tümleştirmesi**. Çerçeve, güvenli ve anahtarsız kimlik doğrulama için `AzureCliCredential` (veya `DefaultAzureCredential`) kullanır; böylece API anahtarlarını doğrudan yönetme gereği ortadan kalkar.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (önceden Azure AI Agent Service olarak bilinen) ajanlar oluşturmak, dağıtmak ve ölçeklendirmek için yönetilen bir platformdur. Microsoft Foundry'deki desteklenen modelleri ve araçları kullanarak istem ajanlarını, ses tabanlı istem ajanlarını ve barındırılan ajanları destekler.

Foundry kimlik, ölçeklendirme ve gözlemlenebilirlik sağlar. Ajan türü seçiminiz, orkestrasyonu Foundry'nin mi yöneteceğini yoksa kendi ajan kodunuzu mu çalıştıracağınızı belirler.

Ana Python not defteri ajanı kendi çekirdeğinizde çalıştırır ve projenin Responses API'sine istek gönderir. Bunun yerine ajanı Foundry'de çalıştırmak için yönetilen bir istem ajanı oluşturun veya çerçeve kodunuzu barındırılan bir ajan olarak dağıtın.

### Yönetilen istem ajanı oluşturma

aksine, `provider.as_agent()`, `project.agents.create_version()` projenizde sürümlendirilmiş bir tanım kaydeder. Bu örnek, [Kurs Kurulumu](../00-course-setup/README.md)bölümündeki yapılandırmayı kullanır. Bir menü asistanına aynı konuşmada iki soru sorar, ardından oluşturduğu konuşmayı ve sürümü siler.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Microsoft Copilot altyapısıyla bir istem ajanı oluşturma (önizleme sürümü)

Altyapı, bir **yeni istem ajanı**, için isteğe bağlı bir çalışma zamanıdır; başka bir ajan türü değildir. Depo kök dizininde [altyapıyı oluşturma ve çağırma örneğini](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) tamamladıktan sonra [Kurs Kurulumu](../00-course-setup/README.md)komutunu çalıştırın. Altyapı, `.env`içindeki proje uç noktasını ve model dağıtımını kullanır; benzersiz bir adlandırılmış istem ajanı oluşturur, onu ajana özgü bir Responses istemcisi üzerinden çağırır, ardından konuşmayı ve ajanı siler.

Örnek, altyapıdan yalıtılmış çalışma alanında kurgusal bir gezi planı oluşturmasını ve okumasını ister. Yerleşik çalışma alanı araçları varsayılan olarak etkin olsa da model ve araç kullanılabilirliği projenin bölgesine ve hizmet ilkesine bağlıdır. Projede **Foundry User**, rolü gerekir ve modelin, altyapıyı destekleyen bir bölgede akıl yürütme ve araç çağırma özelliklerini desteklemesi gerekir. Önizleme özellikleri değişebilir ve Microsoft, Foundry altyapısının önizleme sürümünü üretimde kullanmanızı önermez. Altyapı için açık bir konuşma ve ajana özgü uç nokta gerekir; bunu proje düzeyindeki Responses uç noktasıyla veya `previous_response_id`.

### Barındırılan ajan dağıtma

barındırılan bir ajan çerçeve kodunuzu Foundry'de çalıştırır. Yukarıdaki istem ajanı örneğinden farklı olarak bu yol, uygulama kodunu paketleyip dağıtır ve **Foundry Project Manager** rolüne, uyumlu bir proje/modeline ve Application Insights gibi barındırılan ajan önkoşullarına ihtiyaç duyar. Güncel uçtan uca oluşturma, dağıtma, çağırma ve temizleme iş akışı için [barındırılan ajan hızlı başlangıç kılavuzunu](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ve ilgili [Microsoft Agent Framework Responses örneğini](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) izleyin.

Mevcut [14. Ders LangGraph Responses ana bilgisayarı](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) çerçeve kodunun Responses protokolünü yerel olarak nasıl sunabileceğini gösterir; tek başına bir Foundry dağıtımı değildir. Bkz. [16. Ders](../16-deploying-scalable-agents/README.md) üretim dağıtım kalıpları için.

### Temel kavramlar

- **Ajan sürümü**: Foundry'de depolanan model, yönergeler ve araçlar. Ajanı adına göre başvurmak, hizmetin her turda bu tanımı kullanmasını sağlar.
- **Konuşma**: her iki çağrı tarafından paylaşılan, hizmet tarafındaki geçmiş. Kimliğini yeniden kullanmak, menü asistanının “onun” neyi ifade ettiğini anlamasını sağlar.
- **Yanıt**: metin ve araç çağrıları içerebilen tek bir turun sonucu. Metin yanıtı için `output_text` öğesini okuyun.

Hizmet yaşam döngüsü ve diğer dillerdeki örnekler için [Microsoft Foundry istem ajanı hızlı başlangıç kılavuzuna](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) bakın.

**Kullanım Senaryoları**: Microsoft Foundry Agent Service, güvenli, ölçeklenebilir ve esnek yapay zekâ ajanı dağıtımı gerektiren kurumsal uygulamalar için tasarlanmıştır.

## Bu yaklaşımlar arasındaki fark nedir?
 
Aralarında örtüşme var gibi görünüyor; ancak tasarımları, yetenekleri ve hedef kullanım senaryoları bakımından bazı temel farklar bulunuyor:
 
- **Microsoft Agent Framework (MAF)**: Yapay zekâ ajanları oluşturmak için üretime hazır bir SDK'dır. Araç çağırma, konuşma yönetimi ve Azure kimlik tümleştirmesi özelliklerine sahip ajanları oluşturmak için kolaylaştırılmış bir API sunar.
- **Microsoft Foundry Agent Service**: Microsoft Foundry'de ajanlara yönelik bir platform ve dağıtım hizmetidir. Azure OpenAI, Azure AI Search, Bing Search ve kod yürütme gibi hizmetlere yerleşik bağlantı sunar.
 
Hangisini seçeceğinizden hâlâ emin değil misiniz?

### Kullanım Senaryoları
 
Bazı yaygın kullanım senaryolarını inceleyerek size yardımcı olabilir miyiz, görelim:
 
> S: Üretim ortamında kullanılacak yapay zekâ ajanı uygulamaları geliştiriyorum ve hızlıca başlamak istiyorum
>

>C: Microsoft Agent Framework harika bir seçimdir. Şu aracılığıyla basit, Python'a özgü bir API sunar: `FoundryChatClient` bu sayede yalnızca birkaç satır kodla araçlara ve yönergelere sahip ajanlar tanımlayabilirsiniz.

>S: Search ve kod yürütme gibi Azure tümleştirmeleriyle kurumsal düzeyde dağıtıma ihtiyacım var
>
> Y: Microsoft Foundry Agent Service en uygun seçenektir. Birden fazla model, Azure AI Search, Bing Search ve Azure Functions için yerleşik özellikler sunan bir platform hizmetidir. Foundry Portal'da aracılarını kolayca oluşturup geniş ölçekte dağıtmanı sağlar.
 
> S: Hâlâ kafam karıştı, bana tek bir seçenek söyle
>
> Y: Aracılarını oluşturmak için Microsoft Agent Framework ile başla, ardından üretimde dağıtıp ölçeklendirmen gerektiğinde Microsoft Foundry Agent Service'i kullan. Bu yaklaşım, kurumsal dağıtıma giden açık bir yol sunarken aracı mantığın üzerinde hızlıca yineleme yapmanı sağlar.
 
Temel farkları bir tabloda özetleyelim:

| Framework | Odak | Temel Kavramlar | Kullanım Alanları |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Araç çağırma özellikli, kolaylaştırılmış aracı SDK'sı | Aracılar, Araçlar, Azure Identity | Yapay zekâ aracıları oluşturma, araç kullanımı, çok adımlı iş akışları |
| Microsoft Foundry Agent Service | Esnek modeller, kurumsal güvenlik, kod oluşturma, araç çağırma | Modülerlik, İş Birliği, Süreç Düzenleme | Güvenli, ölçeklenebilir ve esnek yapay zekâ aracı dağıtımı |

## Microsoft aracı türlerine genel bakış

Microsoft, aracıları platforma göre sınıflandırır; bu nedenle aynı sözcük farklı seçenekleri ifade edebilir. Şu soruyla başla: **düzenlemeyi ve çalışma zamanını kim yönetiyor — Microsoft mu, sen mi?** Düzenleme, sırada ne olacağına karar vermek demektir: model çağırmak, araç kullanmak veya işi devretmek. Çalışma zamanı ise bu adımları yürüten ortamdır.

Bu soruyu, Ders 01'deki davranış temelli aracı türlerinden ayrı tut. Hedef odaklı bir seyahat asistanı, birkaç farklı Microsoft platformunu kullanabilir. Burada amacını değiştirmiyor, onu nasıl oluşturup çalıştıracağını seçiyorsun. Önce aracının yürütülmesinin ne kadarını yönetmen gerektiğine karar ver, ardından platform seçeneklerini karşılaştır.

### Microsoft 365 Copilot

Kullanıcıların Microsoft 365 Copilot'ta çalışıyorsa Copilot'ın kendi altyapısını genişletmekle kendi altyapısına sahip bir aracı bağlamak arasında seçim yap. Her iki yaklaşım da aracıyı insanların çalıştığı yere taşıyabilir; temel fark, modellerini ve düzenlemesini kimin denetlediğidir.

| Tür | Nedir | Kim çalıştırır | Şunlarla oluşturulur |
| --- | --- | --- | --- |
| Bildirim temelli aracı | Copilot'ın düzenleyicisine ve modellerine kendi talimatlarını, bilgini ve eylemlerini ekler. Microsoft 365 güvenlik, uyumluluk ve Sorumlu Yapay Zekâ gereksinimlerini devralır. | Altyapıyı Microsoft 365'te Microsoft çalıştırır. Ek aracı barındırma gerekmez. | Agent Builder veya Copilot Studio; desteklenen profesyonel kodlama senaryolarında güncel öneri Work IQ Dev Tools'tur. |
| Özel altyapılı aracı | Karmaşık, özerk veya aracıdan aracıya senaryolar için modelleri, düzenlemeyi, bilgiyi ve becerileri seçmeni sağlar. | Seçtiğin altyapı, Copilot'ın yerleşik düzenlemesinin dışında çalışır. Özel çözümler Microsoft 365 dışında barındırılmalıdır; Copilot Studio ise yönetilen bir seçenek sunar. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Yalnızca aracının göründüğü uygulamaya göre seçim yapma. Teams veya Outlook deneyimi, aracının bildirim temelli olduğu anlamına gelmez. Bu deneyimin arkasında kendi modellerine ve düzenlemene ihtiyacın varsa bunun yerine özel altyapılı bir aracı düşün. Özel altyapılı bir aracıyla çözümünün güvenlik, uyumluluk ve Sorumlu Yapay Zekâ gereksinimlerini karşılamasını sağlamak da senin sorumluluğundadır.

### Microsoft Foundry Agent Service

Azure'da Foundry Agent Service, yapılandırma ile kod arasında benzer bir seçim sunar. İhtiyacını talimatlar, bir model ve araçlar karşılıyorsa istem aracısını seç. Uygulamanın framework'ü ve düzenlemeyi sağlaması gerekiyorsa barındırılan aracıyı seç.

| Tür | Nedir | Kim çalıştırır | Şu durumda seç |
| --- | --- | --- | --- |
| İstem aracısı | Responses API üzerinden çağrılan, modelin, talimatların ve araçların sürümlenmiş yapılandırması. | Düzenlemeyi ve çalışma zamanını Foundry yürütür. | Düzenleme kodu dağıtmadan en hızlı yolu istiyorsun. |
| Microsoft Copilot altyapısını kullanan istem aracısı (önizleme) | İsteğe bağlı yönetilen altyapı çalışma zamanına sahip aynı istem aracısı türü. | Altyapıyı ve yalıtılmış çalışma alanını Foundry yürütür. | Desteklenen çok adımlı dosya, araç veya beceri çalışmalarına ihtiyacın var ve önizleme sınırlamalarını kabul ediyorsun. |
| Ses tabanlı istem aracısı | Voice Live üzerinden bağlanan gerçek zamanlı ses aracısı. | Ses düzenlemesini Foundry yönetir. | Ses düzenlemesini barındırmadan sözlü etkileşimlere ihtiyacın var. |
| Barındırılan aracı | Microsoft Agent Framework veya LangGraph gibi kodun ve framework'ün bir kapsayıcıda çalışır. | Aracı mantığının sahibi sensin; Foundry uç noktayı, kimliği, ölçeklendirmeyi ve gözlemlenebilirliği sağlar. | Kendi framework'üne, durumuna, ara katman yazılımına veya çok aracılı düzenlemeye ihtiyacın var. Bu, kurstaki Agent Framework kodunun dağıtım yoludur. |

Foundry'yi çağırmak, kaydedilmiş bir aracı gerektirmez. Uygulaman her istekte modeli, talimatları ve araçları sağlıyorsa Responses API'yi doğrudan çağır. Bu seçeneği kaydedilmiş bir istem aracısından ayrı tut: aracı tanımı, sürümlenmiş bir Foundry aracı kaynağında değil, uygulamanda bulunur.

> [!NOTE]
> Foundry bildirim temelli iş akışları (önizleme) 1 Aralık 2026'da kullanımdan kaldırıldı. Bunun yerine Microsoft Agent Framework ile kod tabanlı düzenleme kullan. Bu kullanımdan kaldırma, barındırılan aracılardaki kod tabanlı düzenlemeyi etkilemez. Bkz. [iş akışlarını geçirme kılavuzu](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot altyapısı — yeni bir aracı türü değil, bir çalışma zamanı

Altyapı, aracı döngüsünü yürüten model çevresindeki motordur. **Microsoft Copilot altyapısı (önizleme)** çalışma zamanında sonraki adıma karar verir, araçları çağırır, becerileri uygular, korumalı alandaki dosyalarla çalışır ve görevleri alt aracılara devreder. Bu döngüyü ve korumalı alanı Microsoft çalıştırır; bilgiyi, becerileri ve araçları sen sağlarsın.

**Foundry'de (genel önizlemede)**, 28 Ekim 2026'da duyurulan altyapı, istem aracılar için isteğe bağlı bir çalışma zamanıdır. Kaynağın istem aracısı olarak kalır ve onu yine Responses API üzerinden çağırırsın. Bu çalışma zamanını seçmek aracını barındırılan aracıya dönüştürmez.

Yerleşik dosya sistemi, kabuk, web'den veri alma ve alt aracı araçlarının yanı sıra desteklenen MCP araçlarını ve klasörler halinde paketlenmiş, yeniden kullanılabilir becerileri ekler `SKILL.md`. Her konuşmaya ayrı bir korumalı çalışma alanı ayrılır. Bu fikri [Ders 12'deki bağlam mühendisliğiyle](../12-context-engineering/README.md)ilişkilendir: beceriler, aracıya çalışması için yeniden kullanılabilir yordamlar ve destekleyici bağlam sağlar.

**Copilot Studio'da (önizlemede)**, altyapı, standart altyapının bir alternatifidir. Açık konuşma konuları yazmak yerine aracıyı doğal dille tanımlarsın. İstem araçlarının yerini beceriler, konuların yerini kancalar alır ve kod yorumlayıcı yerleşik olarak sunulur. Bellek (önizlemedeki) özelliği önceki etkileşimlerden bağlam ekler; temel bellek kavramları için [Ders 13'e](../13-agent-memory/README.md) bak. Bu aracıları oluşturmak, test etmek, değerlendirmek ve kullanmak, kullanıma dayalı faturalandırma üzerinden Copilot Kredisi tüketebilir.

Seçmeden önce önizleme sınırlarını kontrol et. Foundry'de altyapıyı yalnızca aracıyı oluştururken seçebilirsin; mevcut bir aracıya geçiş yapamazsın ve kendi modelini getirme desteklenmez. Copilot Studio'da da oluşturma sırasında seçim yaparsın; ancak mevcut belgeler, standart altyapılı bir aracıdan altyapı destekli bir aracı oluşturmaya izin veriyor; ters yönde geçiş desteklenmiyor. İki platformun geçiş seçeneklerinin aynı olduğunu varsayma. Microsoft, Foundry altyapısı önizlemesinin üretim iş yüklerinde kullanılmasını önermiyor.

### Hangisini seçmeliyim?

> S: Aracım Teams veya Outlook'ta yer alıyor ve her şeyi Microsoft'un çalıştırmasını istiyorum.
>
> Y: Microsoft 365 Copilot'ın altyapısını kullanan bildirim temelli bir aracı seç.

> S: Azure'da hızlıca yönetilen bir aracı istiyorum.
>
> Y: Foundry istem aracısıyla başla.

> S: İstem aracımın çok adımlı dosya, araç ve beceri çalışmalarına ihtiyacı var ve önizleme sürümü benim için uygun.
>
> Y: Microsoft Copilot altyapısını kullanan bir istem aracısını değerlendir (önizleme).

> S: Kendi framework'üme, duruma, ara katman yazılımına veya çok aracılı düzenlemeye ihtiyacım var.
>
> Y: Foundry'de barındırılan bir aracı seç.

> S: Kendi modellerime ve düzenlememe ihtiyacım var, ancak kullanıcılar aracıyla Microsoft 365 Copilot'ta etkileşim kuruyor.
>
> Y: Özel altyapılı bir aracı seç.

Genel kural: **Beyni Microsoft'un çalıştırmasını mı istiyorsun? Bildirim temelli veya istem aracısı. Beyni senin yönetmen mi gerekiyor? Özel altyapılı veya barındırılan aracı.** Burada "beyin", yalnızca model seçimini değil, düzenlemeyi ifade eder.

### Bilgini ölç

**1. Microsoft Copilot altyapısı yeni bir aracı türü müdür?**

<details>
<summary>Yanıt</summary>

Hayır. Bu bir çalışma zamanı seçeneğidir; Foundry istem aracısı, istem aracısı olarak kalır.
</details>

**2. Hangi Foundry aracı türü Microsoft Agent Framework kodunu dağıtır?**

<details>
<summary>Yanıt</summary>

Barındırılan aracı.
</details>

**3. Hangi Microsoft 365 aracı türü Copilot'ın kendi düzenleyicisini kullanır?**

<details>
<summary>Yanıt</summary>

Bildirim temelli aracı.
</details>

## Mevcut Azure ekosistemi araçlarımı doğrudan tümleştirebilir miyim, yoksa bağımsız çözümlere mi ihtiyacım var?

Yanıt evet; mevcut Azure ekosistemi araçlarını, özellikle diğer Azure hizmetleriyle sorunsuz çalışacak şekilde tasarlanan Microsoft Foundry Agent Service ile doğrudan tümleştirebilirsin. Örneğin Bing'i, Azure AI Search'ü ve Azure Functions'ı tümleştirebilirsin. Microsoft Foundry ile de derin tümleştirme vardır.

Microsoft Agent Framework, Azure hizmetleriyle şu yollar üzerinden de tümleşir: `FoundryChatClient` ve Azure kimliği; böylece Azure hizmetlerini doğrudan aracı araçlarından çağırabilirsin.

## Örnek Kodlar

Foundry not defteri için şunları tamamla: [kurs kurulumu ve oturum açma kontrolleri](../00-course-setup/README.md#verify-your-setup). Ayrı Azure OpenAI not defteri doğrudan bir modeli çağırır; burada başarılı bir çalıştırma, Foundry projenize erişimi doğrulamaz.

- Portal alıştırması: [Microsoft Foundry'de aracı oluştur](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot altyapısıyla Foundry istem aracısı oluştur ve çağır (önizleme)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Barındırılan Agent Framework aracısı dağıt](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Yapay Zekâ Aracı Framework'leri Hakkında Daha Fazla Sorunuz mu Var?

Şuraya katıl: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) diğer öğrencilerle tanışmak, danışma saatlerine katılmak ve yapay zekâ aracılarıyla ilgili sorularının yanıtlarını almak için.

## Kaynaklar

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework'e genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot bildirim temelli ve özel altyapılı aracıları karşılaştırma</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'e genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry'de istem aracıları</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Barındırılan aracı dağıtma</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework barındırılan aracı örneği</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">İstem aracılarıyla Microsoft Copilot altyapısını kullanma (önizleme)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry'de Microsoft Copilot altyapısı duyurusu (28 Ekim 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio'da Microsoft Copilot altyapısı (önizleme)</a>

## Önceki Ders

[Yapay Zekâ Aracılarına ve Aracı Kullanım Alanlarına Giriş](../01-intro-to-ai-agents/README.md)

## Sonraki Ders

[Aracı Tabanlı Tasarım Örüntülerini Anlama](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->