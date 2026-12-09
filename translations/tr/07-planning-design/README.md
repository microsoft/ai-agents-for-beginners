[![Planlama Tasarım Deseni](../../../translated_images/tr/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Planlama Tasarımı

## Giriş

Bu derste ele alınacak konular

* Açık ve genel bir hedef tanımlamak ve karmaşık bir görevi yönetilebilir görevlere bölmek.
* Daha güvenilir ve makineler tarafından okunabilir yanıtlar için yapılandırılmış çıktıdan yararlanmak.
* Dinamik görevleri ve beklenmedik girdileri ele almak için olay odaklı bir yaklaşım uygulamak.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları anlayacaksınız:

* Bir yapay zeka aracısı için genel bir hedef belirlemek ve tanımlamak; böylece aracının neyin başarılması gerektiğini açıkça bilmesini sağlamak.
* Karmaşık bir görevi yönetilebilir alt görevlere ayırmak ve bunları mantıksal bir sıraya göre düzenlemek.
* Aracıları doğru araçlarla (ör. arama araçları veya veri analizi araçları) donatmak, bunların ne zaman ve nasıl kullanılacağına karar vermek ve ortaya çıkan beklenmedik durumları ele almak.
* Alt görevlerin sonuçlarını değerlendirmek, performansı ölçmek ve nihai çıktıyı iyileştirmek için eylemleri yinelemek.

## Genel Hedefi Tanımlama ve Görevi Parçalara Ayırma

![Hedefleri ve Görevleri Tanımlama](../../../translated_images/tr/defining-goals-tasks.d70439e19e37c47a.webp)

Gerçek dünyadaki çoğu görev, tek bir adımda üstesinden gelinemeyecek kadar karmaşıktır. Bir yapay zeka aracısının planlamasına ve eylemlerine yol gösterecek özlü bir hedefe ihtiyacı vardır. Örneğin, şu hedefi ele alalım:

    "Generate a 3-day travel itinerary."

Bu hedefi ifade etmek kolay olsa da yine de iyileştirilmesi gerekir. Hedef ne kadar açık olursa, aracı (ve insan işbirlikçileri) doğru sonuca ulaşmaya o kadar iyi odaklanabilir; örneğin uçuş seçenekleri, otel önerileri ve etkinlik tavsiyeleri içeren kapsamlı bir seyahat programı oluşturabilir.

### Görev Ayrıştırma

Büyük veya karmaşık görevler, daha küçük ve hedef odaklı alt görevlere bölündüğünde daha yönetilebilir hale gelir.
Seyahat programı örneğinde hedefi şu şekilde ayrıştırabilirsiniz:

* Uçak Bileti Rezervasyonu
* Otel Rezervasyonu
* Araç Kiralama
* Kişiselleştirme

Her alt görev, bu işe özel aracılar veya süreçler tarafından ele alınabilir. Bir aracı en iyi uçak bileti fırsatlarını arama konusunda uzmanlaşabilir, bir diğeri otel rezervasyonlarına odaklanabilir ve bu şekilde devam edebilir. Ardından koordinatör veya “alt akış” aracısı, bu sonuçları son kullanıcı için tutarlı tek bir seyahat programında birleştirebilir.

Bu modüler yaklaşım, artımlı iyileştirmelere de olanak tanır. Örneğin, Yiyecek Önerileri veya Yerel Etkinlik Önerileri için özel aracılar ekleyebilir ve seyahat programını zaman içinde iyileştirebilirsiniz.

### Yapılandırılmış çıktı

Büyük Dil Modelleri (LLM'ler), alt akıştaki aracıların veya hizmetlerin ayrıştırıp işlemesi daha kolay olan yapılandırılmış çıktılar (ör. JSON) üretebilir. Bu, özellikle planlama çıktısı alındıktan sonra bu görevleri gerçekleştirebildiğimiz çok aracılı ortamlarda kullanışlıdır.

Aşağıdaki Python kod parçacığı, bir hedefi alt görevlere ayıran ve yapılandırılmış bir plan oluşturan basit bir planlama aracısını gösterir:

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

### Çok Aracılı Orkestrasyon ile Planlama Aracısı

Bu örnekte, bir Anlamsal Yönlendirici Aracısı kullanıcı isteğini alır (ör. "Seyahatim için bir otel planına ihtiyacım var.").

Planlayıcı daha sonra:

* Otel Planı İsteğini Alır: Planlayıcı, kullanıcının mesajını alır ve bir sistem istemine (kullanılabilir aracıların ayrıntıları dahil) dayanarak yapılandırılmış bir seyahat planı oluşturur.
* Aracıları ve Araçlarını Listeler: Aracı kayıt defteri; aracıların (ör. uçuş, otel, araç kiralama ve etkinlikler için) yanı sıra sundukları işlevlerin veya araçların bir listesini tutar.
* Planı İlgili Aracılara Yönlendirir: Alt görevlerin sayısına bağlı olarak planlayıcı, iletiyi doğrudan özel bir aracıya gönderir (tek görevli senaryolar için) veya çok aracılı işbirliği için bir grup sohbeti yöneticisi aracılığıyla koordinasyon sağlar.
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

Aşağıda önceki kodun çıktısı yer alıyor. Daha sonra bu yapılandırılmış çıktıyı `assigned_agent` yönlendirmek ve seyahat planını son kullanıcıya özetlemek için kullanabilirsiniz.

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

[Foundry not defteri kurulumunu](../00-course-setup/README.md#verify-your-setup) tamamlayın ve ardından [planlama not defterini](./code_samples/07-python-agent-framework.ipynb) çalıştırın. Rezervasyon araçları simüle edilmiştir; herhangi bir seyahat hizmeti kimlik bilgisine gerek yoktur.

### Yinelemeli Planlama

Bazı görevler, bir alt görevin sonucunun sonrakini etkilediği, karşılıklı iletişim veya yeniden planlama gerektirir. Örneğin, aracı uçak bileti rezervasyonu yaparken beklenmedik bir veri biçimiyle karşılaşırsa otel rezervasyonlarına geçmeden önce stratejisini uyarlaması gerekebilir.

Ayrıca kullanıcı geri bildirimi (ör. bir insanın daha erken bir uçuşu tercih ettiğine karar vermesi) kısmi bir yeniden planlamayı tetikleyebilir. Bu dinamik ve yinelemeli yaklaşım, nihai çözümün gerçek dünya kısıtlamalarıyla ve değişen kullanıcı tercihleriyle uyumlu olmasını sağlar.

ör. örnek kod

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

Daha kapsamlı planlama için, karmaşık görevleri çözmeye yönelik Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Blog yazısına</a> göz atın.

## Özet

Bu makalede, tanımlanmış kullanılabilir aracıları dinamik olarak seçebilen bir planlayıcıyı nasıl oluşturabileceğimize dair bir örneği inceledik. Planlayıcının çıktısı görevleri ayrıştırır ve yürütülebilmeleri için aracıları atar. Aracıların, görevi gerçekleştirmek için gereken işlevlere/araçlara erişimi olduğu varsayılır. Aracılara ek olarak, daha fazla özelleştirme için yansıtma, özetleyici ve sırayla sohbet gibi diğer kalıpları da ekleyebilirsiniz.

## Ek Kaynaklar

Magentic One - Karmaşık görevleri çözmeye yönelik genel amaçlı çok aracılı bir sistemdir ve birçok zorlu aracı kıyaslamasında etkileyici sonuçlar elde etmiştir. Başvuru: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Bu uygulamada orkestratör, göreve özel planlar oluşturur ve bu görevleri kullanılabilir aracılara devreder. Planlamaya ek olarak orkestratör, görevin ilerlemesini izlemek için bir takip mekanizması da kullanır ve gerektiğinde planı yeniden oluşturur.

### Planlama Tasarım Deseni Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrenenlerle tanışmak, çalışma saatlerine katılmak ve yapay zeka aracılarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord'a](https://discord.com/invite/ATgtXmAS5D) katılın.

## Önceki Ders

[Güvenilir Yapay Zeka Aracıları Oluşturma](../06-building-trustworthy-agents/README.md)

## Sonraki Ders

[Çok Aracılı Tasarım Deseni](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->