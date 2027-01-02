# Microsoft Agent Framework'ü Keşfetme

![Agent Framework](../../../translated_images/tr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Giriş

Bu derste şunlar ele alınacaktır:

- Microsoft Agent Framework'ü Anlama: Temel Özellikler ve Değer  
- Microsoft Agent Framework'ün Temel Kavramlarını Keşfetme
- Gelişmiş MAF Kalıpları: İş Akışları, Ara Katman Yazılımları ve Bellek

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Microsoft Agent Framework kullanarak üretime hazır yapay zekâ aracıları oluşturma
- Microsoft Agent Framework'ün temel özelliklerini aracı tabanlı kullanım senaryolarınıza uygulama
- İş akışları, ara katman yazılımları ve gözlemlenebilirlik gibi gelişmiş kalıpları kullanma

## Kod Örnekleri 

Şu kod örnekleri [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) bu depoda `xx-python-agent-framework` ve `xx-dotnet-agent-framework` dosyalarının altında bulunabilir.

## Microsoft Agent Framework'ü Anlama

![Framework'e Giriş](../../../translated_images/tr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) Microsoft'un yapay zekâ aracıları oluşturmak için geliştirdiği birleşik çerçevedir. Üretim ve araştırma ortamlarında karşılaşılan çok çeşitli aracı tabanlı kullanım senaryolarına yanıt verme esnekliği sunar. Bunlar arasında şunlar bulunur:

- **Sıralı aracı orkestrasyonu** adım adım iş akışlarının gerektiği senaryolarda.
- **Eşzamanlı orkestrasyon** aracıların görevleri aynı anda tamamlaması gereken senaryolarda.
- **Grup sohbeti orkestrasyonu** aracıların bir görev üzerinde birlikte çalışabildiği senaryolarda.
- **Görev Devri Orkestrasyonu** alt görevler tamamlandıkça aracıların görevi birbirlerine devrettiği senaryolarda.
- **Manyetik Orkestrasyon** bir yönetici aracının görev listesi oluşturup değiştirdiği ve görevi tamamlamaları için alt aracıların koordinasyonunu sağladığı senaryolarda.

MAF, üretimde yapay zekâ aracıları sunmak için şu özellikleri de içerir:

- **Gözlemlenebilirlik** OpenTelemetry kullanımı sayesinde; araç çağrıları, orkestrasyon adımları ve akıl yürütme akışları dâhil olmak üzere yapay zekâ aracısının her eylemi izlenir ve Microsoft Foundry panoları üzerinden performans takibi yapılır.
- **Güvenlik** aracıları, rol tabanlı erişim, özel verilerin işlenmesi ve yerleşik içerik güvenliği gibi güvenlik denetimlerini içeren Microsoft Foundry üzerinde yerel olarak barındırarak.
- **Dayanıklılık** aracı iş parçacıkları ve iş akışları duraklatılabildiği, sürdürülebildiği ve hatalardan kurtarılabildiği için uzun süre çalışan süreçler desteklenir.
- **Denetim** insanın sürece dâhil olduğu iş akışları desteklenir ve insan onayı gerektiren görevler işaretlenebilir.

Microsoft Agent Framework, birlikte çalışabilirliğe de odaklanır. Bunu şu yollarla sağlar:

- **Buluttan bağımsız olma** - Aracılar kapsayıcılarda, şirket içi ortamlarda ve farklı bulutlarda çalışabilir.
- **Sağlayıcıdan bağımsız olma** - Aracılar, Azure OpenAI ve OpenAI dâhil olmak üzere tercih ettiğiniz SDK aracılığıyla oluşturulabilir.
- **Açık standartları bütünleştirme** - Aracılar, Agent-to-Agent gibi protokolleri(A2A) ve Model Context Protocol gibi protokolleri (MCP) kullanarak diğer aracıları ve araçları keşfedip kullanabilir.
- **Eklentiler ve Bağlayıcılar** - Microsoft Fabric, SharePoint, Pinecone ve Qdrant gibi veri ve bellek hizmetlerine bağlantı kurulabilir.

Şimdi bu özelliklerin Microsoft Agent Framework'ün temel kavramlarından bazılarına nasıl uygulandığına bakalım.

Microsoft Agent Framework kodunuzu yerel olarak çalıştırabilir, barındırılan bir aracı olarak Microsoft Foundry'ye dağıtabilir veya bir Foundry istem aracısına bağlayabilirsiniz. İstem aracısı kullanıldığında Foundry aracının orkestrasyonunu yürütür; barındırılan aracı dağıtıldığında ise orkestrasyon kodu sizin tarafınızdan yönetilir, barındırmayı Foundry üstlenir. Şu kaynağı inceleyin: [2. Derste Microsoft aracı türlerine genel bakış](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) çerçeve seçiminizi çalışma zamanı ve barındırma tercihlerinizden ayrı değerlendirmek için.

## Microsoft Agent Framework'ün Temel Kavramları

### Aracılar

![Agent Framework](../../../translated_images/tr/agent-components.410a06daf87b4fef.webp)

**Aracı Oluşturma**

Aracı oluşturmak için çıkarım hizmeti tanımlanır (LLM Sağlayıcısı), yapay zekâ aracısının izlemesi gereken
talimatlar kümesi ve atanmış bir `name`.
Dersin bağımlılıklarını yükleyin ve Microsoft Foundry projenizi yapılandırın
ile [ders kurulum kılavuzunu](../00-course-setup/README.md) çalıştırmadan önce
bu örnekleri.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Bağımsız bir Azure OpenAI uç noktası için şu kaynağa bakın: [2. Ders Azure OpenAI örneği](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework ayrıca iki OpenAI istemcisi içerir. Aralarındaki fark, hangi
API'yi çağırdıklarıdır:

• **`OpenAIChatClient`**: Bu kursta aracılar ve araçlar için kullanılan daha yeni Responses API'sini kullanır.

• **`OpenAIChatCompletionClient`**: Birçok mevcut uygulamanın hâlâ kullandığı, eski “iletileri gönder, bir ileti yanıt al” API'si olan Chat Completions API'sini kullanır.

Bu kursta her iki istemci de Microsoft Foundry'deki bir model dağıtımına bağlanır. Şunları iletin:
bunlara `azure_endpoint` ve `credential`, şu kaynakta bulunan `AZURE_OPENAI_ENDPOINT` ve
`AZURE_OPENAI_DEPLOYMENT` değerlerini [ders kurulum kılavuzundan](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Hangisini seçeceğinizden emin değilseniz şunu seçin: `OpenAIChatClient`. `model` değeri
Foundry dağıtımınızın adıdır; bu nedenle şu kaynağı izler:
[Foundry modelinin kullanımdan kaldırılma takvimi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI'ınkini değil.

OpenAI uyumlu bir Chat Completions uç noktası için temel URL'sini ve modelini belirtin.
Bu [MiniMax](https://platform.minimaxi.com/) örneği ayrıca şunu gerektirir: `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A protokolünü kullanan uzak aracılar için şu kaynağa bakın: [11. Ders A2A örneği](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Aracıları Çalıştırma**

Tam bir yanıt için şunu kullanın: `agent.run()` Güncellemeleri geldikçe almak için
üzerinde yineleme yapın. `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Her aracı çalıştırmasında, aşağıdakiler gibi parametreleri özelleştirme seçenekleri de bulunabilir: `max_tokens` aracının kullandığı `tools` aracının çağırabildiği `model` ve hatta aracının kendisi için kullanılan

Bu, kullanıcının görevini tamamlamak için belirli modellerin veya araçların gerektiği durumlarda yararlıdır.

**Araçlar**

Araçlar, aracı tanımlanırken de belirtilebilir:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

ve aracı çalıştırılırken de:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Aracı Oturumları**

Şunu kullanın: `agent.create_session()` ve tüm çalıştırmalarda aynı oturumu ileterek
turlar arasındaki konuşma durumunu koruyun. Oturumsuz bir çalıştırma, sonraki bir çalıştırmayla bağlamı paylaşmaz
.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Daha sonra oturumu ileride kullanmak üzere serileştirip saklayabilirsiniz:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Aracı Ara Katman Yazılımı**

Aracılar, kullanıcı görevlerini tamamlamak için araçlar ve LLM'lerle etkileşime girer. Bazı senaryolarda bu etkileşimlerin arasında işlem yürütmek veya bunları izlemek isteriz. Aracı ara katman yazılımı bunu şu yollarla yapmamızı sağlar:

*İşlev Ara Katman Yazılımı*

Bu ara katman yazılımı, aracı ile çağıracağı işlev/aracı arasında bir eylem yürütmemizi sağlar. Örneğin işlev çağrısını kaydetmek istediğinizde kullanılabilir.

Aşağıdaki kodda `next` sonraki ara katman yazılımının mı yoksa asıl işlevin mi çağrılacağını belirler.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Sohbet Ara Katman Yazılımı*

Bu ara katman yazılımı, aracı ile LLM'ye gönderilen istekler arasında bir eylem yürütmemizi veya bu eylemi kaydetmemizi sağlar.

Bu, yapay zekâ hizmetine gönderilen `messages` gibi önemli bilgileri içerir.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Aracı Belleği**

Şu derste [Aracı Belleği](../13-agent-memory/README.md)belleğin neden önemli olduğunu gördünüz:
aracının ona anlattıklarınızı hatırlamasını sağlar; böylece kendinizi tekrarlamak zorunda kalmazsınız.
Microsoft Agent Framework, bellek için üç yapı taşı sunar ve her biri
öncekinin üzerine inşa edilir. Üçünü birden kullanmanız gerekmez. Oturumlarla başlayın ve
aracınız ihtiyaç duydukça diğerlerini ekleyin.

*Oturumlarla kısa süreli bellek*

Bir **oturum** tek bir konuşmanın geçmişini tutar. Bunu, siz konuşurken aracının yanında tuttuğu
bir not defteri gibi düşünebilirsiniz. Oturumlarla yukarıdaki Aracı Oturumları bölümünde tanıştınız:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Ek bir kurulum gerekmez. Agent Framework, oturumdaki iletileri sizin için
yerleşik bir **geçmiş sağlayıcısı** ((iletileri yükleyen ve kaydeden bir bileşen))
adlı bileşeni kullanarak tutar. `InMemoryHistoryProvider`. Bu not defteri yalnızca programınız çalıştığı sürece kalır.

*Konuşmayı daha sonra kaydetme*

Uygulamanız yeniden başlatıldıktan sonra bir konuşmaya devam etmek için oturumu kaydedip yeniden yükleyin.
`to_dict()` oturumu, geçmişi dâhil olmak üzere, JSON olarak saklayabileceğiniz basit verilere dönüştürür:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Geri yüklenen oturum önceki iletileri hâlâ tuttuğu için aracı “Lizbon” yanıtını verebilir.
Gerçek bir uygulama genellikle her kullanıcı için kaydedilmiş bir oturumu yerel bir dosyada
tutmak yerine veritabanında saklar.

*Bağlam sağlayıcılarıyla uzun süreli bellek*

Bazen bir aracının, bir olguyu farklı *konuşmalar* arasında hatırlaması gerekir; örneğin bir
gezginin tercih ettiği koltuk gibi. Bunu bir **bağlam sağlayıcısı** yapar. Bu, Agent Framework'ün her çalıştırmada çağırdığı
iki kancaya sahip küçük bir sınıftır:

• **`before_run`**: Model çağrılmadan önce çalışır. Aracının hatırlaması gerekenleri eklemek için kullanın; örneğin “Bu gezgin pencere kenarı koltuğu tercih ediyor.”

• **`after_run`**: Model yanıt verdikten sonra çalışır. Saklamaya değer yeni olguları belirlemek için kullanın.

İşte tek tür tercihi hatırlayan küçük bir sağlayıcı:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Kullanmak için sağlayıcıyı şu bileşene iletin: `as_agent()` aynı `client` kullanarak, bu dersin
başında oluşturduğunuz

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

İkinci çalıştırma yeni bir oturum başlatır, dolayısıyla ilk konuşmayı göremez. Ancak
aracı yine de pencere kenarı koltuğu önerir; çünkü `before_run` kaydedilen tercihi
talimatlarına eklemiştir. Oturumlar eskisi gibi çalışmaya devam eder: Kendi sağlayıcınızı
belirtmediğiniz sürece Agent Framework yerleşik geçmiş sağlayıcısını otomatik olarak ekler.

Bu örnekte tercihler tüm kullanıcılar için bellekte tutulur; öğrenme amacıyla bu uygundur.
Gerçek bir uygulamada tercihleri kullanıcı başına bir veritabanında saklarsınız. Hazır bellek hizmetleri
de aynı şekilde bağlanır. Örneğin isteğe bağlı `agent-framework-mem0` paket (yazım sırasında
ön sürüm olan) şunu sağlar: `Mem0ContextProvider`, bellekleri burada saklar:
[Mem0](../13-agent-memory/README.md#mem0).

**Aracı Gözlemlenebilirliği**

Gözlemlenebilirlik, güvenilir ve sürdürülebilir aracı tabanlı sistemler oluşturmak için önemlidir. MAF, daha iyi gözlemlenebilirlik sağlamak üzere izleme kayıtları ve ölçümler sunmak için OpenTelemetry ile tümleşir.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### İş Akışları

MAF, bir görevi tamamlamak için önceden tanımlanmış adımlardan oluşan ve bu adımlara bileşen olarak yapay zekâ aracılarını dâhil eden iş akışları sunar.

İş akışları, akışın daha iyi denetlenmesini sağlayan farklı bileşenlerden oluşur. İş akışları ayrıca şunları da mümkün kılar: **çok aracılı orkestrasyon** ve **kontrol noktası oluşturma** iş akışı durumlarını kaydetmek için.

İş akışının temel bileşenleri şunlardır:

**Yürütücüler**

Yürütücüler girdi iletilerini alır, kendilerine atanan görevleri yerine getirir ve ardından bir çıktı iletisi üretir. Böylece iş akışı, genel görevin tamamlanmasına doğru ilerler. Yürütücüler yapay zekâ aracıları veya özel mantık olabilir.

**Kenarlar**

Kenarlar, bir iş akışındaki ileti akışını tanımlamak için kullanılır. Bunlar şunlar olabilir:

*Doğrudan Kenarlar* - Yürütücüler arasında basit, bire bir bağlantılar:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Koşullu Kenarlar* - Belirli bir koşul karşılandığında etkinleşir. Örneğin otel odaları müsait olmadığında bir yürütücü başka seçenekler önerebilir.

*Switch-case Kenarları* - İletileri, tanımlanmış koşullara göre farklı yürütücülere yönlendirir. Örneğin seyahat müşterisinin öncelikli erişimi varsa görevleri başka bir iş akışı üzerinden yürütülür.

*Fan-out Kenarları* - Tek bir iletiyi birden çok hedefe gönderir.

*Fan-in Kenarları* - Farklı yürütücülerden gelen birden çok iletiyi toplar ve tek bir hedefe gönderir.

**Olaylar**

Ne olduğunu görmek için her `event.type` üzerinde `WorkflowEvent` denetimi yapın:

- `started` - İş akışının yürütülmesi başlar
- `output` - İş akışı bir çıktı üretir: `event.data`
- `failed` - İş akışı bir hatayla sonlanır
- `executor_invoked` - Bir yürütücü işlemeye başlar
- `executor_completed` - Bir yürütücü işlemeyi tamamlar
- `request_info` - Bir yürütücü girdi ister. Yanıtı göndermek için şunu kullanın: `event.request_id` yanıtı göndermek için.

## Gelişmiş MAF Kalıpları

Yukarıdaki bölümlerde Microsoft Agent Framework'ün temel kavramları ele alındı. Daha karmaşık aracılar oluştururken şu gelişmiş kalıpları değerlendirebilirsiniz:

- **Ara Katman Yazılımı Birleştirme**: Birden çok ara katman yazılımı işleyicisini zincirleyin (günlük kaydı, kimlik doğrulama, hız sınırlama) ve aracı davranışı üzerinde ayrıntılı denetim için işlev ve sohbet ara katman yazılımlarını kullanın.
- **İş Akışı Kontrol Noktaları**: Uzun süren aracı süreçlerini kaydedip sürdürmek için iş akışı olaylarını ve serileştirmeyi kullanın.
- **Dinamik Araç Seçimi**: Her sorgu için yalnızca ilgili araçları sunmak üzere araç açıklamalarında RAG'i MAF'ın araç kaydıyla birleştirin.
- **Çok Aracılı Görev Devri**: Uzmanlaşmış aracılar arasındaki görev devirlerini düzenlemek için iş akışı kenarlarını ve koşullu yönlendirmeyi kullanın.

## LangChain Aracılarını / Microsoft Foundry üzerinde barındırma / LangGraph Aracıları

Microsoft Agent Framework **çerçeveler arası birlikte çalışabilir** — MAF ile yazılmış aracılarla sınırlı değilsiniz. Zaten **LangChain** veya **LangGraph**, olarak çalıştırabilirsiniz **Microsoft Foundry tarafından barındırılan bir aracı** böylece Foundry sizin için çalışma zamanını, oturumları, ölçeklendirmeyi, kimliği ve protokol uç noktalarını yönetirken aracı mantığınız LangGraph'te kalır.

Bu işlem `langchain_azure_ai.agents.hosting` paketiyle yapılır; bu paket, derlenmiş bir LangGraph grafiğini Foundry tarafından barındırılan aracıların kullandığı protokollerin aynısı üzerinden sunar.

**1. Barındırma ek bileşenini yükleyin:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Bu `hosting` ek bileşen, Foundry protokol kitaplıklarını yükler: `azure-ai-agentserver-responses` (OpenAI uyumlu `/responses` uç noktası) ve `azure-ai-agentserver-invocations` (genel `/invocations` uç noktası).

**2. Bir barındırma protokolü seçin:**

| Protokol | Barındırma sınıfı | Uç nokta | Kullanım durumu |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI uyumlu sohbet, akış, yanıt geçmişi ve konuşma dizilemesi istiyorsanız — konuşma aracılarında önerilen varsayılan seçenek. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Özel bir JSON biçimine, webhook tarzı bir uç noktaya veya konuşma dışı işlemeye ihtiyacınız varsa. |

Foundry'de aracı geliştirme için birincil API **Responses API olduğundan**, ile başlayın `ResponsesHostServer` çoğu aracı için.

**3. Ortam değişkenlerini yapılandırın** (`az login` önce, böylece `DefaultAzureCredential` kimlik doğrulaması yapabilir):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Aracı daha sonra Foundry'de barındırılan bir aracı olarak çalıştığında platform `FOUNDRY_PROJECT_ENDPOINT` değerini otomatik olarak ekler.

**4. LangGraph aracısını Responses protokolü üzerinden sunun:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Şu komutla yerel olarak çalıştırın `python main.py`; ardından `http://localhost:8088/responses`.

**Temel davranışlar:**

- **Konuşmalar**: İstemciler, şunu ileterek bir konuşmayı sürdürür: `previous_response_id` veya bir `conversation` kimliği. Grafiğiniz bir LangGraph kontrol noktası oluşturucuyla derlenmişse Foundry, konuşma durumunu kontrol noktasına bağlar (üretimde kalıcı bir kontrol noktası oluşturucu kullanın; `MemorySaver` yerel testler için uygundur).
- **İnsan müdahalesi**: Grafiğiniz LangGraph `interrupt()`, `ResponsesHostServer` bekleyen kesintiyi bir Responses `function_call` / `mcp_approval_request` öğesi olarak sunar ve istemciler eşleşen bir değerle devam eder `function_call_output` / `mcp_approval_response`.
- **Foundry'ye dağıtma**: Bu yerel `ResponsesHostServer` örnek, tek başına bir Foundry dağıtım şablonu değildir. Gerçek bir dağıtım için güncel [barındırılan aracı hızlı başlangıç kılavuzunu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)izleyin, LangChain/LangGraph yolunu seçin ve bakımı yapılan [Foundry tarafından barındırılan aracı örneğini](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)kullanın. Dağıtım için **Foundry Project Manager** rolü ve ek proje ön koşulları gerekir; kaynakları oluşturmadan önce şablonu inceleyin.

Bu örneğin çalıştırılabilir yerel bir sürümü [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)konumunda bulunur. Invocations protokolü, özel istek şemaları ve sorun giderme dâhil olmak üzere LangGraph barındırma sürecinin tamamını anlatan kılavuz için bkz. [LangGraph aracılarını Foundry tarafından barındırılan aracılar olarak barındırma](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kod Örnekleri 

Microsoft Agent Framework için kod örneklerini bu depoda şu konumda bulabilirsiniz: `xx-python-agent-framework` ve `xx-dotnet-agent-framework` dosyaları.

## Microsoft Agent Framework Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrenenlerle tanışmak, danışma saatlerine katılmak ve yapay zekâ aracılarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) sunucusuna katılın.
## Önceki Ders

[Yapay Zekâ Ajanları için Bellek](../13-agent-memory/README.md)

## Sonraki Ders

[Bilgisayar Kullanım Ajanları Oluşturma (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->