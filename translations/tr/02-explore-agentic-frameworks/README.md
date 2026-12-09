[![Yapay Zekâ Aracısı Çerçevelerini Keşfetme](../../../translated_images/tr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Yapay Zekâ Aracısı Çerçevelerini Keşfedin

Yapay zekâ aracısı çerçeveleri, yapay zekâ aracılarını oluşturmayı, dağıtmayı ve yönetmeyi basitleştirmek için tasarlanmış yazılım platformlarıdır. Bu çerçeveler, karmaşık yapay zekâ sistemlerinin geliştirilmesini kolaylaştıran önceden oluşturulmuş bileşenler, soyutlamalar ve araçlar sunar.

Bu çerçeveler, yapay zekâ aracısı geliştirmedeki yaygın zorluklara standart yaklaşımlar sunarak geliştiricilerin uygulamalarının benzersiz yönlerine odaklanmalarına yardımcı olur. Yapay zekâ sistemleri oluştururken ölçeklenebilirliği, erişilebilirliği ve verimliliği artırırlar.

## Giriş 

Bu derste şunlar ele alınacaktır:

- Yapay zekâ aracısı çerçeveleri nedir ve geliştiricilerin neler yapmasını sağlar?
- Ekipler, aracıların özelliklerini hızla prototiplemek, yinelemek ve geliştirmek için bunları nasıl kullanabilir?
- Microsoft tarafından oluşturulan çerçeveler ve araçlar arasındaki farklar nelerdir (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ve <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Mevcut Azure ekosistemi araçlarımı doğrudan tümleştirebilir miyim, yoksa bağımsız çözümlere mi ihtiyacım var?
- Microsoft Foundry Agent Service nedir ve bana nasıl yardımcı olur?
- Hangi Microsoft aracı türleri ihtiyaçlarınıza uygun ve Microsoft Copilot düzeneği (önizleme) çalışma zamanını nasıl değiştiriyor?

## Öğrenme hedefleri

Bu dersin hedefleri, şunları anlamanıza yardımcı olmaktır:

- Yapay zekâ geliştirmede yapay zekâ aracısı çerçevelerinin rolü.
- Akıllı aracılar oluşturmak için yapay zekâ aracısı çerçevelerinden nasıl yararlanılacağı.
- Yapay zekâ aracısı çerçevelerinin sağladığı temel özellikler.
- Microsoft Agent Framework ile Microsoft Foundry Agent Service arasındaki farklar.
- Düzenleme ve çalışma zamanının kime ait olduğuna göre Microsoft aracı türlerinin nasıl seçileceği ve aracı türünün Microsoft Copilot düzeneğinden (önizleme) nasıl ayırt edileceği.

## Yapay zekâ aracısı çerçeveleri nedir ve geliştiricilerin neler yapmasını sağlar?

Geleneksel yapay zekâ çerçeveleri, yapay zekâyı uygulamalarınıza tümleştirmenize ve bu uygulamaları aşağıdaki yollarla iyileştirmenize yardımcı olabilir:

- **Kişiselleştirme**: Yapay zekâ, kişiselleştirilmiş öneriler, içerik ve deneyimler sunmak için kullanıcı davranışlarını ve tercihlerini analiz edebilir.
Örnek: Netflix gibi yayın hizmetleri, kullanıcı etkileşimini ve memnuniyetini artırarak izleme geçmişine göre film ve programlar önermek için yapay zekâ kullanır.
- **Otomasyon ve Verimlilik**: Yapay zekâ, tekrarlanan görevleri otomatikleştirebilir, iş akışlarını kolaylaştırabilir ve operasyonel verimliliği artırabilir.
Örnek: Müşteri hizmetleri uygulamaları, yaygın soruları yanıtlamak için yapay zekâ destekli sohbet botları kullanır; bu da yanıt sürelerini kısaltır ve insan temsilcilerin daha karmaşık sorunlarla ilgilenmesini sağlar.
- **Gelişmiş Kullanıcı Deneyimi**: Yapay zekâ; ses tanıma, doğal dil işleme ve tahmine dayalı metin gibi akıllı özellikler sunarak genel kullanıcı deneyimini iyileştirebilir.
Örnek: Siri ve Google Assistant gibi sanal asistanlar, sesli komutları anlamak ve yanıtlamak için yapay zekâ kullanarak kullanıcıların cihazlarıyla etkileşim kurmasını kolaylaştırır.

### Bunların hepsi kulağa harika geliyor, öyle değil mi? Peki neden yapay zekâ aracısı çerçevesine ihtiyacımız var?

Yapay zekâ aracısı çerçeveleri, yapay zekâ çerçevelerinden daha fazlasını temsil eder. Belirli hedeflere ulaşmak için kullanıcılarla, diğer aracılarla ve ortamla etkileşim kurabilen akıllı aracılar oluşturmayı sağlarlar. Bu aracılar özerk davranışlar sergileyebilir, kararlar alabilir ve değişen koşullara uyum sağlayabilir. Yapay zekâ aracısı çerçevelerinin sağladığı bazı temel özelliklere göz atalım:

- **Aracı İş Birliği ve Koordinasyonu**: Karmaşık görevleri çözmek üzere birlikte çalışabilen, iletişim kurabilen ve koordinasyon sağlayabilen birden çok yapay zekâ aracısı oluşturmayı sağlar.
- **Görev Otomasyonu ve Yönetimi**: Aracılar arasında çok adımlı iş akışlarını otomatikleştirme, görev devri ve dinamik görev yönetimi için mekanizmalar sağlar.
- **Bağlamsal Anlama ve Uyarlama**: Aracılara bağlamı anlama, değişen ortamlara uyum sağlama ve gerçek zamanlı bilgilere dayanarak karar verme yeteneği kazandırır.

Özetle aracılar, daha fazlasını yapmanızı, otomasyonu bir üst düzeye taşımanızı ve ortamlarından öğrenip ortama uyum sağlayabilen daha akıllı sistemler oluşturmanızı sağlar.

## Aracının özelliklerini hızla prototipleme, yineleme ve geliştirme

Bu alan hızla gelişiyor, ancak modüler bileşenler, iş birliğine dayalı araçlar ve gerçek zamanlı öğrenme gibi birçok yapay zekâ aracısı çerçevesinde ortak olan ve hızla prototip oluşturup yineleme yapmanıza yardımcı olabilecek bazı özellikler var. Bunları daha yakından inceleyelim:

- **Modüler Bileşenler Kullanın**: Yapay zekâ SDK'ları; yapay zekâ ve bellek bağlayıcıları, doğal dil veya kod eklentileriyle işlev çağırma, istem şablonları ve daha fazlası gibi önceden oluşturulmuş bileşenler sunar.
- **İş Birliğine Dayalı Araçlardan Yararlanın**: Aracıları belirli roller ve görevlerle tasarlayarak iş birliğine dayalı iş akışlarını test etmelerini ve iyileştirmelerini sağlayın.
- **Gerçek Zamanlı Öğrenme**: Aracıların etkileşimlerden öğrenmesini ve davranışlarını dinamik olarak ayarlamasını sağlayan geri bildirim döngüleri uygulayın.

### Modüler Bileşenler Kullanın

Microsoft Agent Framework gibi SDK'lar yapay zekâ bağlayıcıları, araç tanımları ve aracı yönetimi gibi önceden oluşturulmuş bileşenler sunar.

**Ekipler bunları nasıl kullanabilir**: Ekipler, sıfırdan başlamadan işlevsel bir prototip oluşturmak için bu bileşenleri hızla bir araya getirebilir; böylece hızlı denemeler ve yinelemeler yapabilir.

**Uygulamada nasıl çalışır**: Bu bileşenleri sıfırdan oluşturmanız gerekmeden kullanıcı girdisinden bilgi çıkarmak için önceden oluşturulmuş bir ayrıştırıcı, verileri depolayıp almak için bir bellek modülü ve kullanıcılarla etkileşim kurmak için bir istem oluşturucu kullanabilirsiniz.

**Örnek kod**. Modelin araç çağırma yoluyla kullanıcı girdisine yanıt vermesini sağlamak için Microsoft Agent Framework'ü `FoundryChatClient` ile nasıl kullanabileceğinize ilişkin bir örneğe bakalım:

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

Bu örnekte görebileceğiniz gibi, uçuş rezervasyonu isteğinin kalkış noktası, varış noktası ve tarih gibi temel bilgilerini kullanıcı girdisinden çıkarmak için önceden oluşturulmuş bir ayrıştırıcıdan yararlanabilirsiniz. Bu modüler yaklaşım, üst düzey mantığa odaklanmanıza olanak tanır.

### İş Birliğine Dayalı Araçlardan Yararlanın

Microsoft Agent Framework gibi çerçeveler birlikte çalışabilen birden çok aracının oluşturulmasını kolaylaştırır.

**Ekipler bunları nasıl kullanabilir**: Ekipler, aracıları belirli roller ve görevlerle tasarlayarak iş birliğine dayalı iş akışlarını test edip iyileştirebilir ve genel sistem verimliliğini artırabilir.

**Uygulamada nasıl çalışır**: Veri alma, analiz veya karar verme gibi her birinin uzmanlaşmış bir işlevi olduğu bir aracı ekibi oluşturabilirsiniz. Bu aracılar, kullanıcı sorgusunu yanıtlama veya bir görevi tamamlama gibi ortak bir hedefe ulaşmak için iletişim kurabilir ve bilgi paylaşabilir.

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

Önceki kodda gördüğünüz gibi, verileri analiz etmek için birlikte çalışan birden çok aracıyı içeren bir görev oluşturabilirsiniz. Her aracı belirli bir işlevi yerine getirir ve istenen sonuca ulaşmak için aracılar koordine edilerek görev yürütülür. Uzmanlaşmış rollere sahip özel aracılar oluşturarak görev verimliliğini ve performansını artırabilirsiniz.

### Gerçek Zamanlı Öğrenme

Gelişmiş çerçeveler, bağlamı gerçek zamanlı olarak anlama ve uyarlama özellikleri sunar.

**Ekipler bunları nasıl kullanabilir**: Ekipler, aracıların etkileşimlerden öğrenmesini ve davranışlarını dinamik olarak ayarlamasını sağlayan geri bildirim döngüleri uygulayarak özelliklerin sürekli olarak iyileştirilmesini ve geliştirilmesini sağlayabilir.

**Uygulamada nasıl çalışır**: Aracılar bilgi tabanlarını güncellemek, karar verme algoritmalarını ayarlamak ve zaman içinde performanslarını iyileştirmek için kullanıcı geri bildirimlerini, ortam verilerini ve görev sonuçlarını analiz edebilir. Bu yinelemeli öğrenme süreci, aracıların değişen koşullara ve kullanıcı tercihlerine uyum sağlamasını sağlayarak genel sistem etkinliğini artırır.

## Microsoft Agent Framework ile Microsoft Foundry Agent Service arasındaki farklar nelerdir?

Bu yaklaşımları karşılaştırmanın birçok yolu var; ancak tasarımları, özellikleri ve hedef kullanım senaryoları bakımından bazı temel farklara göz atalım:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework, aracıları ve çok aracılı iş akışlarını oluşturmaya yönelik SDK'lar sunar. `FoundryChatClient`, uygulamanızı bir Foundry projesindeki model dağıtımına bağlar; Foundry tarafından yönetilen bir aracı oluşturmaz veya yayımlamaz. Kod ve araçlar çağıran işlemde çalışır ve Azure kimliği, anahtarsız erişim sağlar.

**Kullanım Senaryoları**: Araç kullanımı, çok adımlı iş akışları ve kurumsal tümleştirme senaryoları içeren, üretime hazır yapay zekâ aracıları oluşturma.

Microsoft Agent Framework'ün bazı önemli temel kavramları şunlardır:

- **Aracılar**. `FoundryChatClient` model istemcisidir. `provider.as_agent()` çağrısı, uygulamanızda ad, yönergeler ve araçlarla yapılandırılmış bir Agent Framework aracısı oluşturur. Aracı şunları yapabilir:
  - Foundry projenizdeki bir model dağıtımını kullanarak **kullanıcı iletilerini işleme** ve yanıtlar oluşturma.
  - Konuşma bağlamına göre otomatik olarak **araçları çağırma**.
  - Uygulamanız aynı ileti dizisini yeniden kullandığında **konuşmayı sürdürme**.

Aşağıda bir aracının nasıl oluşturulacağını gösteren bir kod parçacığı yer alıyor:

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

- **Araçlar**. Çerçeve, aracının otomatik olarak çağırabileceği araçları Python işlevleri olarak tanımlamayı destekler. Araçlar, aracı oluşturulurken kaydedilir:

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

- **Çok Aracılı Koordinasyon**. Farklı uzmanlıklara sahip birden çok aracı oluşturabilir ve çalışmalarını koordine edebilirsiniz:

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

- **Azure Kimlik Tümleştirmesi**. Çerçeve, API anahtarlarını doğrudan yönetme gereksinimini ortadan kaldırarak güvenli, anahtarsız kimlik doğrulaması için `AzureCliCredential` (veya `DefaultAzureCredential`) kullanır.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (eski adıyla Azure AI Agent Service), aracıları oluşturmak, dağıtmak ve ölçeklendirmek için yönetilen bir platformdur. Microsoft Foundry'den desteklenen modelleri ve araçları kullanarak istem aracılarını, ses tabanlı istem aracılarını ve barındırılan aracıları destekler.

Foundry kimlik, ölçeklendirme ve gözlemlenebilirlik özellikleri sağlar. Seçtiğiniz aracı türü, Foundry'nin düzenlemeyi yönetip yönetmeyeceğini veya kendi aracı kodunuzu çalıştırıp çalıştırmayacağını belirler.

Ana Python not defteri aracıyı çekirdeğinizde çalıştırır ve projedeki Responses API'ye istek gönderir. Bunun yerine aracı Foundry'de çalıştırmak için yönetilen bir istem aracısı oluşturun veya çerçeve kodunuzu barındırılan bir aracı olarak dağıtın.

### Yönetilen bir istem aracısı oluşturma

`provider.as_agent()`'dan farklı olarak `project.agents.create_version()` projenizde sürümlenmiş bir tanım kaydeder. Bu örnek, [Kurs Kurulumu](../00-course-setup/README.md) bölümündeki yapılandırmayı kullanır. Menü asistanına aynı konuşma içinde iki soru sorar, ardından oluşturduğu konuşmayı ve sürümü kaldırır.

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

### Microsoft Copilot düzeneğiyle istem aracısı oluşturma (önizleme)

Düzenek, başka bir aracı türü değil, **yeni bir istem aracısı** için isteğe bağlı bir çalışma zamanıdır. [Düzeneği oluşturma ve çağırma örneğini](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py), [Kurs Kurulumu](../00-course-setup/README.md) bölümünü tamamladıktan sonra depo kök dizininden çalıştırın. `.env` içindeki proje uç noktasını ve model dağıtımını kullanır, benzersiz bir ad taşıyan istem aracısı oluşturur, aracı kapsamlı bir Responses istemcisi üzerinden çağırır ve ardından konuşmayı ve aracıyı siler.

Örnek, düzenekten yalıtılmış çalışma alanında kurgusal bir seyahat programı oluşturmasını ve okumasını ister. Yerleşik çalışma alanı araçları varsayılan olarak etkindir; ancak model ve araç kullanılabilirliği proje bölgesine ve hizmet ilkesine bağlıdır. Projede **Foundry User** rolü bulunmalı ve model, düzeneği destekleyen bir bölgede akıl yürütme ve araç çağırmayı desteklemelidir. Önizleme özellikleri değişebilir ve Microsoft, üretim ortamında Foundry düzeneği önizlemesinin kullanılmasını önermez. Düzenek, açıkça belirtilmiş bir konuşma ve aracı kapsamlı uç nokta gerektirir; bunu proje düzeyindeki Responses uç noktasıyla veya `previous_response_id` ile değiştirmeyin.

### Barındırılan aracı dağıtma

Barındırılan aracı, çerçeve kodunuzu Foundry'de çalıştırır. Yukarıdaki istem aracısı örneğinden farklı olarak bu yol, uygulama kodunu paketleyip dağıtır ve **Foundry Project Manager** rolünün yanı sıra uyumlu bir proje/model ve Application Insights gibi barındırılan aracı önkoşullarını gerektirir. Güncel uçtan uca oluşturma, dağıtma, çağırma ve temizleme iş akışı için [barındırılan aracı hızlı başlangıç kılavuzunu](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ve [Microsoft Agent Framework Responses örneğini](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) izleyin.

Mevcut [Ders 14 LangGraph Responses ana bilgisayarı](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py), çerçeve kodunun Responses protokolünü yerel olarak nasıl sunabileceğini gösterir; tek başına bir Foundry dağıtımı değildir. Üretim dağıtım desenleri için [Ders 16](../16-deploying-scalable-agents/README.md) bölümüne bakın.

### Temel kavramlar

- **Aracı sürümü**: Foundry'de depolanan model, yönergeler ve araçlar. Aracıya adıyla başvurmak, hizmetin her turda bu tanımı kullanmasını sağlar.
- **Konuşma**: Her iki çağrının da paylaştığı hizmet tarafındaki geçmiş. Kimliğini yeniden kullanmak, menü asistanının “o” ifadesinin neye karşılık geldiğini anlamasını sağlar.
- **Yanıt**: Metin ve araç çağrıları içerebilen tek bir turun sonucu. Metin yanıtı için `output_text` değerini okuyun.

Hizmet yaşam döngüsü ve diğer dillerdeki örnekler için [Microsoft Foundry istem aracısı hızlı başlangıç kılavuzuna](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) bakın.

**Kullanım Senaryoları**: Microsoft Foundry Agent Service, güvenli, ölçeklenebilir ve esnek yapay zekâ aracısı dağıtımı gerektiren kurumsal uygulamalar için tasarlanmıştır.

## Bu yaklaşımlar arasındaki fark nedir?
 
Aralarında örtüşme var gibi görünüyor; ancak tasarımları, özellikleri ve hedef kullanım senaryoları bakımından bazı temel farklar bulunuyor:
 
- **Microsoft Agent Framework (MAF)**: Yapay zekâ aracıları oluşturmak için üretime hazır bir SDK'dır. Araç çağırma, konuşma yönetimi ve Azure kimlik tümleştirmesi özelliklerine sahip aracılar oluşturmak için kolaylaştırılmış bir API sunar.
- **Microsoft Foundry Agent Service**: Microsoft Foundry'deki aracılara yönelik bir platform ve dağıtım hizmetidir. Azure OpenAI, Azure AI Search, Bing Search ve kod yürütme gibi hizmetlerle yerleşik bağlantı sunar.
 
Hâlâ hangisini seçeceğinizden emin değil misiniz?

### Kullanım Senaryoları
 
Bazı yaygın kullanım senaryolarına göz atarak size yardımcı olup olamayacağımızı görelim:
 
> S: Üretim ortamına yönelik yapay zekâ aracısı uygulamaları geliştiriyorum ve hızla başlamak istiyorum
>

>C: Microsoft Agent Framework harika bir seçenektir. `FoundryChatClient` aracılığıyla, yalnızca birkaç satır kodla araçlara ve yönergelere sahip aracılar tanımlamanızı sağlayan basit, Python tarzı bir API sunar.

>S: Search ve kod yürütme gibi Azure tümleştirmeleriyle kurumsal düzeyde dağıtıma ihtiyacım var
>
> A: Microsoft Foundry Agent Service en uygun seçenektir. Birden fazla model, Azure AI Search, Bing Search ve Azure Functions için yerleşik özellikler sağlayan bir platform hizmetidir. Foundry Portal'da aracılarını oluşturmayı ve geniş ölçekte dağıtmayı kolaylaştırır.
 
> Q: Hâlâ kafam karıştı, bana sadece bir seçenek söyle
>
> A: Ajanlarınızı oluşturmak için Microsoft Agent Framework ile başlayın, ardından üretimde dağıtıp ölçeklendirmeniz gerektiğinde Microsoft Foundry Agent Service'i kullanın. Bu yaklaşım, kurumsal dağıtıma giden açık bir yola sahip olurken ajan mantığınız üzerinde hızlı yinelemeler yapmanızı sağlar.
 
Temel farkları bir tabloda özetleyelim:

| Framework | Odak | Temel Kavramlar | Kullanım Alanları |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Araç çağırma özellikli yalınlaştırılmış ajan SDK'sı | Ajanlar, Araçlar, Azure Identity | Yapay zekâ ajanları oluşturma, araç kullanımı, çok adımlı iş akışları |
| Microsoft Foundry Agent Service | Esnek modeller, kurumsal güvenlik, Kod üretimi, Araç çağırma | Modülerlik, İş Birliği, Süreç Düzenleme | Güvenli, ölçeklenebilir ve esnek yapay zekâ ajanı dağıtımı |

## Microsoft ajan türlerine genel bakış

Microsoft, ajanları platforma göre sınıflandırır; bu nedenle aynı sözcük farklı seçenekleri ifade edebilir. Şu soruyla başlayın: **düzenlemeyi ve çalışma zamanını kim yönetiyor — Microsoft mu, siz mi?** Düzenleme, sırada ne olacağına karar vermek demektir: bir model çağırmak, bir araç kullanmak ya da işi devretmek. Çalışma zamanı, bu adımları yürüten ortamdır.

Bu soruyu, Ders 01'deki davranış temelli ajan türlerinden ayrı tutun. Hedef odaklı bir seyahat asistanı birkaç farklı Microsoft platformunu kullanabilir. Burada, hedefini değiştirmiyor, onu nasıl oluşturup çalıştıracağınızı seçiyorsunuz. Önce ajanın yürütme sürecinin ne kadarını yönetmeniz gerektiğine karar verin, sonra platform seçeneklerini karşılaştırın.

### Microsoft 365 Copilot

Kullanıcılarınız Microsoft 365 Copilot'ta çalışıyorsa, Copilot'ın kendi altyapısını genişletmekle kendi altyapısına sahip bir ajanı bağlamak arasında seçim yapın. Her iki yaklaşım da ajanı insanların çalıştığı yere taşıyabilir; önemli fark, modellerini ve düzenlemesini kimin kontrol ettiğidir.

| Tür | Nedir? | Kim çalıştırır? | Şununla oluşturun |
| --- | --- | --- | --- |
| Bildirimsel ajan | Copilot'ın düzenleyicisine ve modellerine talimatlarınızı, bilginizi ve eylemlerinizi ekler. Microsoft 365 güvenlik, uyumluluk ve Sorumlu Yapay Zekâ gereksinimlerini devralır. | Altyapıyı Microsoft 365'te Microsoft çalıştırır. Ek ajan barındırma gerekmez. | Agent Builder veya Copilot Studio; desteklenen profesyonel kod senaryoları için güncel öneri Work IQ Dev Tools'tur. |
| Özel altyapı ajanı | Karmaşık, özerk veya ajanlar arası senaryolar için modelleri, düzenlemeyi, bilgiyi ve becerileri seçmenizi sağlar. | Seçtiğiniz altyapı, Copilot'ın yerleşik düzenlemesinin dışında çalışır. Özel çözümlerin Microsoft 365 dışında barındırılması gerekir; Copilot Studio yönetilen bir seçenek sunar. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Yalnızca ajanın göründüğü uygulamaya göre seçim yapmayın. Teams veya Outlook deneyimi, otomatik olarak bildirimsel ajan anlamına gelmez. Bu deneyimin arkasında kendi modellerinize ve düzenlemenize ihtiyacınız varsa, bunun yerine özel altyapı ajanını değerlendirin. Özel altyapı kullandığınızda, çözümünüzün güvenlik, uyumluluk ve Sorumlu Yapay Zekâ gereksinimlerini karşıladığından emin olmak da sizin sorumluluğunuzdadır.

### Microsoft Foundry Agent Service

Azure'da Foundry Agent Service, yapılandırma ile kod arasında benzer bir seçim sunar. İhtiyacınızı talimatlar, bir model ve araçlar tanımlıyorsa bir istem ajanı seçin. Uygulamanızın framework ve düzenleme sağlaması gerekiyorsa barındırılan ajanı seçin.

| Tür | Nedir? | Kim çalıştırır? | Şu durumda seçin |
| --- | --- | --- | --- |
| İstem ajanı | Responses API aracılığıyla çağrılan, modelin, talimatların ve araçların sürümlenmiş bir yapılandırması. | Düzenlemeyi ve çalışma zamanını Foundry çalıştırır. | Düzenleme kodunu dağıtmadan en hızlı yolu istiyorsanız. |
| Microsoft Copilot harness'ı ile istem ajanı (önizleme) | İsteğe bağlı, yönetilen bir harness çalışma zamanına sahip aynı istem ajanı türü. | Harness'ı ve yalıtılmış çalışma alanını Foundry çalıştırır. | Desteklenen çok adımlı dosya, araç veya beceri işlerine ihtiyacınız varsa ve önizleme sınırlamalarını kabul ediyorsanız. |
| Ses tabanlı istem ajanı | Voice Live aracılığıyla bağlanan gerçek zamanlı bir ses ajanı. | Ses düzenlemesini Foundry yönetir. | Ses düzenlemesini barındırmadan sözlü etkileşimlere ihtiyacınız varsa. |
| Barındırılan ajan | Microsoft Agent Framework veya LangGraph gibi kodunuz ve framework'ünüz bir kapsayıcıda çalışır. | Ajan mantığının sahibi sizsiniz; Foundry uç noktayı, kimliği, ölçeklendirmeyi ve gözlemlenebilirliği sağlar. | Kendi framework'ünüze, durumunuza, ara katman yazılımınıza veya çoklu ajan düzenlemenize ihtiyacınız varsa. Bu, kurstaki Agent Framework kodunun dağıtım yoludur. |

Foundry'yi çağırmak için kayıtlı bir ajan gerekmez. Uygulamanız her istekte modeli, talimatları ve araçları sağlıyorsa Responses API'yi doğrudan çağırın. Bu seçeneği kayıtlı bir istem ajanından ayrı tutun: ajan tanımı sürümlenmiş bir Foundry ajan kaynağında değil, uygulamanızda bulunur.

> [!NOTE]
> Foundry bildirimsel iş akışları (önizleme) 1 Aralık 2026'da kullanımdan kaldırıldı. Bunun yerine Microsoft Agent Framework ile kod tabanlı düzenlemeyi kullanın. Bu kullanımdan kaldırma, barındırılan ajanlardaki kod tabanlı düzenlemeyi etkilemez. [İş akışı geçiş kılavuzuna](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) bakın.

### Microsoft Copilot harness'ı — yeni bir ajan türü değil, bir çalışma zamanı

Harness, ajan döngüsünü çalıştıran ve modelin etrafında yer alan altyapıdır. **Microsoft Copilot harness'ı (önizleme)** çalışma zamanında sonraki adıma karar verir, araçları çağırır, becerileri uygular, dosyalarla korumalı alanda çalışır ve görevleri alt ajanlara devreder. Bu döngüyü ve korumalı alanı Microsoft çalıştırır; siz bilgiyi, becerileri ve araçları sağlarsınız.

**Foundry'de (genel önizleme)**, 28 Ekim 2026'da duyurulan harness, istem ajanları için isteğe bağlı bir çalışma zamanıdır. Kaynağınız bir istem ajanı olarak kalır ve onu yine Responses API aracılığıyla çağırırsınız. Bu çalışma zamanını seçmek ajanın barındırılan bir ajana dönüşmesine neden olmaz.

`SKILL.md` ile klasörler halinde paketlenmiş yeniden kullanılabilir becerilerin yanı sıra yerleşik dosya sistemi, kabuk, web'den veri çekme ve alt ajan araçları ile desteklenen MCP araçlarını ekler. Her konuşma için ayrı bir korumalı alan çalışma alanı oluşturulur. Bu fikri [Ders 12'deki bağlam mühendisliğiyle](../12-context-engineering/README.md) ilişkilendirin: beceriler, ajana çalışmaları için yeniden kullanılabilir prosedürler ve destekleyici bağlam sağlar.

**Copilot Studio'da (önizleme)** harness, standart harness'a bir alternatiftir. Açık konuşma konuları yazmak yerine ajanı doğal dille tanımlayın. Beceriler istem araçlarının, kancalar konuların yerini alır ve kod yorumlayıcı yerleşik olarak sunulur. Bellek (önizleme), önceki etkileşimlerden bağlam ekler; temel bellek kavramları için [Ders 13'e](../13-agent-memory/README.md) bakın. Bu ajanları oluşturmak, test etmek, değerlendirmek ve kullanmak, kullanıma dayalı faturalandırma yoluyla Copilot Credits tüketebilir.

Seçmeden önce önizleme sınırlarını kontrol edin. Foundry'de harness'ı yalnızca ajanı oluştururken seçebilirsiniz; mevcut bir ajanı değiştiremezsiniz ve kendi modelinizi getirme desteklenmez. Copilot Studio'da da oluşturma sırasında seçim yaparsınız; ancak güncel belgeler, standart harness kullanan bir ajandan harness destekli ajan oluşturmayı destekler; geriye aktarım desteklenmez. İki platformun geçiş seçeneklerinin aynı olduğunu varsaymayın. Microsoft, Foundry harness önizlemesinin üretim iş yüklerinde kullanılmasını önermez.

### Hangisini seçmeliyim?

> Q: Ajanım Teams veya Outlook'ta yer alıyor ve her şeyi Microsoft'un çalıştırmasını istiyorum.
>
> A: Microsoft 365 Copilot'ın altyapısını kullanan bir bildirimsel ajan seçin.

> Q: Azure'da yönetilen en hızlı ajanı istiyorum.
>
> A: Foundry istem ajanıyla başlayın.

> Q: İstem ajanımın çok adımlı dosya, araç ve beceri çalışmalarına ihtiyacı var ve önizleme benim için uygun.
>
> A: Microsoft Copilot harness'ına sahip bir istem ajanını (önizleme) değerlendirin.

> Q: Kendi framework'üme, durumuma, ara katman yazılımıma veya çoklu ajan düzenlememe ihtiyacım var.
>
> A: Foundry barındırılan ajanını seçin.

> Q: Kendi modellerime ve düzenlememe ihtiyacım var, ancak kullanıcılar ajanla Microsoft 365 Copilot'ta etkileşime geçiyor.
>
> A: Özel altyapı ajanı seçin.

Genel kural: **Microsoft'un beyni çalıştırmasını mı istiyorsunuz? Bildirimsel veya istem ajanı. Beyni kendiniz mi yönetmeniz gerekiyor? Özel altyapı veya barındırılan ajan.** Burada "beyin", yalnızca model seçimini değil, düzenlemeyi ifade eder.

### Bilgi kontrolü

**1. Microsoft Copilot harness'ı yeni bir ajan türü müdür?**

<details>
<summary>Yanıt</summary>

Hayır. Bu bir çalışma zamanı seçeneğidir; Foundry istem ajanı, istem ajanı olarak kalır.
</details>

**2. Hangi Foundry ajan türü Microsoft Agent Framework kodunu dağıtır?**

<details>
<summary>Yanıt</summary>

Barındırılan ajan.
</details>

**3. Hangi Microsoft 365 ajan türü Copilot'ın kendi düzenleyicisini kullanır?**

<details>
<summary>Yanıt</summary>

Bildirimsel ajan.
</details>

## Mevcut Azure ekosistemi araçlarımı doğrudan tümleştirebilir miyim, yoksa bağımsız çözümlere mi ihtiyacım var?

Yanıt evet; mevcut Azure ekosistemi araçlarınızı özellikle Microsoft Foundry Agent Service ile doğrudan tümleştirebilirsiniz, çünkü bu hizmet diğer Azure hizmetleriyle sorunsuz çalışacak şekilde oluşturulmuştur. Örneğin Bing, Azure AI Search ve Azure Functions'ı tümleştirebilirsiniz. Microsoft Foundry ile de derin tümleştirme sunulur.

Microsoft Agent Framework ayrıca `FoundryChatClient` ve Azure kimliği aracılığıyla Azure hizmetleriyle tümleştirilir; böylece Azure hizmetlerini doğrudan ajan araçlarınızdan çağırabilirsiniz.

## Örnek Kodlar

Foundry not defteri için [kurs kurulumunu ve oturum açma denetimlerini](../00-course-setup/README.md#verify-your-setup) tamamlayın. Ayrı Azure OpenAI not defteri bir modeli doğrudan çağırır; burada başarılı bir çalıştırma, Foundry projenize erişiminiz olduğunu doğrulamaz.

- Portal alıştırması: [Microsoft Foundry'de ajan oluşturma](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness'ı ile Foundry istem ajanı oluşturma ve çağırma (önizleme)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Barındırılan bir Agent Framework ajanı dağıtma](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Yapay Zekâ Ajanı Framework'leri Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrencilerle tanışmak, danışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) sunucusuna katılın.

## Kaynaklar

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework'e genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot bildirimsel ve özel altyapı ajanlarını karşılaştırma</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service'e genel bakış</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry'de istem ajanları</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Barındırılan ajan dağıtma</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework barındırılan ajan örneği</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">İstem ajanlarıyla Microsoft Copilot harness'ını kullanma (önizleme)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry'de Microsoft Copilot harness duyurusu (28 Ekim 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio'da Microsoft Copilot harness'ı (önizleme)</a>

## Önceki Ders

[Yapay Zekâ Ajanlarına ve Ajan Kullanım Senaryolarına Giriş](../01-intro-to-ai-agents/README.md)

## Sonraki Ders

[Ajantik Tasarım Örüntülerini Anlama](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->