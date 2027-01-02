[![Planlama Tasarım Deseni](../../../translated_images/tr/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Planlama Tasarımı

## Giriş

Bu derste şunlar ele alınacaktır

* Net bir genel hedef tanımlamak ve karmaşık bir görevi yönetilebilir görevlere bölmek.
* Daha güvenilir ve makineler tarafından okunabilir yanıtlar için yapılandırılmış çıktıdan yararlanmak.
* Dinamik görevleri ve beklenmedik girdileri ele almak için olay odaklı bir yaklaşım uygulamak.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları anlayabileceksiniz:

* Bir yapay zekâ temsilcisi için genel bir hedef belirlemek ve tanımlamak; böylece temsilcinin neyi başarması gerektiğini açıkça bilmesini sağlamak.
* Karmaşık bir görevi yönetilebilir alt görevlere ayırmak ve bunları mantıksal bir sırayla düzenlemek.
* Temsilcilere doğru araçları sağlamak (ör. arama araçları veya veri analizi araçları), bunların ne zaman ve nasıl kullanılacağına karar vermek ve ortaya çıkan beklenmedik durumları ele almak.
* Alt görevlerin sonuçlarını değerlendirmek, performansı ölçmek ve nihai çıktıyı iyileştirmek için eylemleri yinelemek.

## Genel Hedefi Tanımlama ve Görevi Parçalara Ayırma

![Hedefleri ve Görevleri Tanımlama](../../../translated_images/tr/defining-goals-tasks.d70439e19e37c47a.webp)

Gerçek dünyadaki görevlerin çoğu tek bir adımda tamamlanamayacak kadar karmaşıktır. Bir yapay zekâ temsilcisinin planlama ve eylemlerine yön verecek kısa ve öz bir hedefe ihtiyacı vardır. Örneğin şu hedefi ele alalım:

    "Generate a 3-day travel itinerary."

İfade etmesi basit olsa da yine de iyileştirilmesi gerekir. Hedef ne kadar net olursa, temsilci (ve insan işbirlikçileri) uçuş seçenekleri, otel önerileri ve etkinlik önerileri içeren kapsamlı bir seyahat programı oluşturmak gibi doğru sonucu elde etmeye o kadar iyi odaklanabilir.

### Görev Ayrıştırma

Büyük veya karmaşık görevleri daha küçük, hedef odaklı alt görevlere bölmek onları daha yönetilebilir hâle getirir.
Seyahat programı örneğinde hedefi şu alt görevlere ayırabilirsiniz:

* Uçak Bileti Rezervasyonu
* Otel Rezervasyonu
* Araç Kiralama
* Kişiselleştirme

Ardından her alt görev, bu iş için görevlendirilmiş temsilciler veya süreçler tarafından ele alınabilir. Bir temsilci en iyi uçak bileti fırsatlarını arama konusunda uzmanlaşabilir, bir diğeri otel rezervasyonlarına odaklanabilir ve bu böyle devam eder. Bir koordinatör veya “aşağı akış” temsilcisi, bu sonuçları son kullanıcı için bütünlüklü tek bir seyahat programında bir araya getirebilir.

Bu modüler yaklaşım, aşamalı iyileştirmelere de olanak tanır. Örneğin, Yiyecek Önerileri veya Yerel Etkinlik Önerileri için uzmanlaşmış temsilciler ekleyebilir ve seyahat programını zaman içinde iyileştirebilirsiniz.

### Yapılandırılmış çıktı

Büyük Dil Modelleri (LLM'ler) yapılandırılmış çıktılar üretebilir (ör. JSON) ve bu çıktılar, aşağı akıştaki temsilciler veya hizmetler tarafından daha kolay ayrıştırılıp işlenebilir. Bu, özellikle planlama çıktısı alındıktan sonra bu görevleri eyleme geçirebildiğimiz çok temsilcili ortamlarda yararlıdır.

Aşağıdaki Python kod parçacığı, bir hedefi alt görevlere ayıran ve yapılandırılmış bir plan oluşturan basit bir planlama temsilcisini gösterir:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### Çok Temsilcili Orkestrasyonla Planlama Temsilcisi

Bu örnekte, bir Semantic Router Agent kullanıcı isteğini alır (ör. "Seyahatim için bir otel planına ihtiyacım var.").

Ardından planlayıcı şunları yapar:

* Otel Planını Alır: Planlayıcı, kullanıcının mesajını alır ve bir sistem istemine dayanarak (kullanılabilir temsilcilere ilişkin ayrıntılar da dâhil olmak üzere)yapılandırılmış bir seyahat planı oluşturur.
* Temsilcileri ve Araçlarını Listeler: Temsilci kayıt defteri, temsilcilerin listesini içerir (ör. uçuş, otel, araç kiralama ve etkinlik temsilcileri) ve sundukları işlevler veya araçlarla birlikte.
* Planı İlgili Temsilcilere Yönlendirir: Alt görevlerin sayısına bağlı olarak planlayıcı, mesajı doğrudan özel bir temsilciye gönderir (tek görevli senaryolarda) veya çok temsilcili iş birliği için bir grup sohbeti yöneticisi aracılığıyla koordinasyon sağlar.
* Sonucu Özetler: Son olarak planlayıcı, oluşturulan planı anlaşılır olması için özetler.
Aşağıdaki Python kod örneği bu adımları gösterir:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

Önceki kodun çıktısı aşağıdadır; bu yapılandırılmış çıktıyı daha sonra yönlendirme amacıyla kullanabilir `assigned_agent` ve seyahat planını son kullanıcıya özetleyebilirsiniz.

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

Tamamlayın: [Foundry not defteri kurulumunu](../00-course-setup/README.md#verify-your-setup), ardından [planlama not defterini](./code_samples/07-python-agent-framework.ipynb)çalıştırın. Rezervasyon araçları simüle edilmiştir; herhangi bir seyahat hizmeti kimlik bilgisi gerekmez.

### Yinelemeli Planlama

Bazı görevlerde, bir alt görevin sonucunun bir sonrakini etkilediği karşılıklı iletişim veya yeniden planlama gerekir. Örneğin temsilci, uçak bileti rezervasyonu yaparken beklenmedik bir veri biçimiyle karşılaşırsa otel rezervasyonlarına geçmeden önce stratejisini uyarlaması gerekebilir.

Ayrıca kullanıcı geri bildirimi (ör. bir insanın daha erken bir uçuşu tercih ettiğine karar vermesi) kısmi bir yeniden planlamayı tetikleyebilir. Bu dinamik ve yinelemeli yaklaşım, nihai çözümün gerçek dünyadaki kısıtlamalara ve değişen kullanıcı tercihlerine uygun olmasını sağlar.

örnek kod

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

Daha kapsamlı planlama için, karmaşık görevleri çözmeye yönelik Magnetic One'a göz atın <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Blog yazısı</a> .

## Özet

Bu makalede, kullanılabilir olarak tanımlanmış temsilcileri dinamik biçimde seçebilen bir planlayıcı oluşturma örneğini inceledik. Planlayıcının çıktısı görevleri alt görevlere ayırır ve yürütülebilmeleri için temsilcileri görevlere atar. Temsilcilerin işlevlere/görevi yerine getirmek için gereken araçlara erişimi olduğu varsayılır. Temsilcilere ek olarak, daha fazla özelleştirme için yansıtma, özetleyici ve sırayla konuşma gibi başka desenler de ekleyebilirsiniz.

## Ek Kaynaklar

Magentic One — karmaşık görevleri çözmeye yönelik genel amaçlı çok temsilcili bir sistemdir ve zorlu birçok temsilci kıyaslamasında etkileyici sonuçlar elde etmiştir. Kaynak: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Bu uygulamada orkestratör, göreve özel planlar oluşturur ve bu görevleri kullanılabilir temsilcilere devreder. Planlamaya ek olarak orkestratör, görevin ilerlemesini izlemek için bir takip mekanizması da kullanır ve gerektiğinde planı yeniden oluşturur.

### Planlama Tasarım Deseni hakkında başka sorularınız mı var?

Diğer öğrencilerle tanışmak, danışma saatlerine katılmak ve yapay zekâ temsilcilerinizle ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) sunucusuna katılın.

## Önceki Ders

[Güvenilir Yapay Zekâ Temsilcileri Oluşturma](../06-building-trustworthy-agents/README.md)

## Sonraki Ders

[Çok Temsilcili Tasarım Deseni](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->