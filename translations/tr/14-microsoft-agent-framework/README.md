# Microsoft Agent Framework'ü Keşfetme

![Agent Framework](../../../translated_images/tr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Giriş

Bu derste şunları ele alacağız:

- Microsoft Agent Framework'ü Anlama: Temel Özellikler ve Değer  
- Microsoft Agent Framework'ün Temel Kavramlarını Keşfetme
- Gelişmiş MAF Kalıpları: İş Akışları, Ara Katman Yazılımları ve Bellek

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Microsoft Agent Framework kullanarak üretime hazır yapay zekâ aracıları oluşturma
- Microsoft Agent Framework'ün temel özelliklerini aracı tabanlı kullanım senaryolarınıza uygulama
- İş akışları, ara katman yazılımları ve gözlemlenebilirlik gibi gelişmiş kalıpları kullanma

## Kod Örnekleri 

Kod örnekleri [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) bu depoda şu konumlarda bulunabilir: `xx-python-agent-framework` ve `xx-dotnet-agent-framework` dosyaları.

## Microsoft Agent Framework'ü Anlama

![Framework'e Giriş](../../../translated_images/tr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) Microsoft'un yapay zekâ aracıları oluşturmak için sunduğu birleşik çerçevedir. Üretim ve araştırma ortamlarında karşılaşılan çok çeşitli aracı tabanlı kullanım senaryolarını ele alacak esnekliği sunar. Bunlara şunlar dahildir:

- **Sıralı aracı düzenleme** adım adım iş akışlarının gerekli olduğu senaryolarda.
- **Eşzamanlı düzenleme** aracıların görevleri aynı anda tamamlaması gereken senaryolarda.
- **Grup sohbeti düzenleme** aracıların bir görev üzerinde birlikte çalışabildiği senaryolarda.
- **Görev devri düzenlemesi** alt görevler tamamlandıkça aracıların görevi birbirlerine devrettiği senaryolarda.
- **Manyetik düzenleme** bir yönetici aracının görev listesi oluşturup değiştirdiği ve görevi tamamlamak için alt aracıların koordinasyonunu sağladığı senaryolarda.

Yapay zekâ aracılarını üretim ortamında kullanıma sunmak için MAF şu özellikleri de içerir:

- **Gözlemlenebilirlik** OpenTelemetry kullanılarak; yapay zekâ aracısının araç çağrıları, düzenleme adımları ve akıl yürütme akışları dahil her eylemi izlenir, performans da Microsoft Foundry panoları aracılığıyla izlenir.
- **Güvenlik** aracıları, rol tabanlı erişim, özel veri işleme ve yerleşik içerik güvenliği gibi güvenlik denetimlerini içeren Microsoft Foundry'de yerel olarak barındırarak sağlanır.
- **Dayanıklılık** aracı dizileri ve iş akışları duraklatılabildiği, sürdürülebildiği ve hatalardan kurtarılabildiği için uzun süre çalışan süreçlere olanak tanır.
- **Denetim** insan onayını gerektiren görevlerin işaretlenebildiği, insan müdahalesi içeren iş akışlarını destekler.

Microsoft Agent Framework ayrıca birlikte çalışabilirliğe de odaklanır:

- **Buluttan bağımsız olma** - Aracılar kapsayıcılarda, şirket içi ortamlarda ve birden fazla farklı bulutta çalışabilir.
- **Sağlayıcıdan bağımsız olma** - Aracılar, Azure OpenAI ve OpenAI dahil olmak üzere tercih ettiğiniz SDK aracılığıyla oluşturulabilir.
- **Açık standartları tümleştirme** - Aracılar, Agent-to-Agent gibi protokollerden(A2A) ve Model Context Protocol'den (MCP) yararlanarak diğer aracıları ve araçları keşfedip kullanabilir.
- **Eklentiler ve Bağlayıcılar** - Microsoft Fabric, SharePoint, Pinecone ve Qdrant gibi veri ve bellek hizmetlerine bağlantılar kurulabilir.

Şimdi bu özelliklerin Microsoft Agent Framework'ün temel kavramlarından bazılarında nasıl uygulandığına bakalım.

Microsoft Agent Framework kodunuzu yerel olarak çalıştırabilir, Microsoft Foundry'ye barındırılan aracı olarak dağıtabilir veya bir Foundry istem aracıya bağlayabilirsiniz. İstem aracı kullanıldığında Foundry aracının düzenlemesini yürütür; barındırılan aracı dağıtıldığında ise düzenleme kodunuzun denetiminde olurken barındırmayı Foundry yönetir. Şu kaynağa göz atın: [Ders 02'de Microsoft aracı türlerine genel bakış](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) çerçeve seçiminizi çalışma zamanı ve barındırma tercihlerinizden ayrı değerlendirmek için.

## Microsoft Agent Framework'ün Temel Kavramları

### Aracılar

![Agent Framework](../../../translated_images/tr/agent-components.410a06daf87b4fef.webp)

**Aracı Oluşturma**

Aracı oluşturmak için çıkarım hizmeti tanımlanır (LLM sağlayıcısı), yapay zekâ aracısının izleyeceği bir
talimatlar kümesi ve atanmış bir `name`.
Örnekleri çalıştırmadan önce ders bağımlılıklarını yükleyin ve Microsoft Foundry projenizi yapılandırın
kullanarak [ders kurulum kılavuzunu](../00-course-setup/README.md) çalıştırmadan
önce.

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

Bağımsız bir Azure OpenAI uç noktası için şu kaynağa bakın: [Ders 2 Azure OpenAI örneği](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework ayrıca iki OpenAI istemcisi içerir. Aralarındaki fark, hangi
API'yi çağırdıklarıdır:

• **`OpenAIChatClient`**: Bu kursta aracı ve araçlar için kullanılan daha yeni Responses API'yi kullanır.

• **`OpenAIChatCompletionClient`**: Mevcut birçok uygulamanın hâlâ kullandığı eski “iletileri gönder, bir ileti al” API'si olan Chat Completions API'yi kullanır.

Bu kursta her iki istemci de Microsoft Foundry'deki bir model dağıtımına bağlanır. Şunları
onlara `azure_endpoint` ve `credential`ile, şu `AZURE_OPENAI_ENDPOINT` ve
`AZURE_OPENAI_DEPLOYMENT` değerlerini kullanarak iletirsiniz: [ders kurulum kılavuzu](../00-course-setup/README.md):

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

Hangisini seçeceğinizden emin değilseniz şunu seçin: `OpenAIChatClient`. `model` değeri Foundry dağıtımınızın
adıdır; bu nedenle
[Foundry model kullanımdan kaldırma takvimine](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
uymalıdır, OpenAI'ninkine değil.

OpenAI ile uyumlu bir Chat Completions uç noktası için temel URL'sini ve modelini belirtin.
Bu [MiniMax](https://platform.minimaxi.com/) örneği de şunu gerektirir: `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A protokolünü kullanan uzak aracılar için şu kaynağa bakın: [Ders 11 A2A örneği](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Aracıları Çalıştırma**

Tam bir yanıt için şunu kullanın: `agent.run()` Güncellemeleri geldikçe almak için
üzerinde yineleme yapın: `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Her aracı çalıştırmasında, aşağıdaki gibi parametreleri özelleştirme seçenekleri de bulunabilir: `max_tokens` aracının kullandığı `tools` aracının çağırabildiği araçlar ve hatta aracının kendisi için kullanılan `model` .

Bu, kullanıcının görevini tamamlamak için belirli modellerin veya araçların gerektiği durumlarda yararlıdır.

**Araçlar**

Araçlar hem aracı tanımlanırken belirtilebilir:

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

hem de aracı çalıştırırken:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Aracı Oturumları**

Şunu kullanın: `agent.create_session()` ve konuşma
durumunu turlar arasında korumak için her çalıştırmada aynı oturumu iletin. Oturum olmadan yapılan bir çalıştırma,
sonraki çalıştırmayla bağlam paylaşmaz.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Daha sonra kullanmak üzere oturumu serileştirip saklayabilirsiniz:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Aracı Ara Katman Yazılımları**

Aracılar, kullanıcı görevlerini tamamlamak için araçlarla ve LLM'lerle etkileşime girer. Bazı senaryolarda bu etkileşimlerin arasında bir işlem yürütmek veya bunları izlemek isteriz. Aracı ara katman yazılımları bunu şu yollarla yapmamızı sağlar:

*İşlev Ara Katman Yazılımı*

Bu ara katman yazılımı, aracı ile çağıracağı işlev/aracı arasında bir işlem yürütmemizi sağlar. Örneğin, işlev çağrısını günlüğe kaydetmek istediğinizde kullanılabilir.

Aşağıdaki kodda `next` sonraki ara katman yazılımının mı yoksa işlevin kendisinin mi çağrılacağını belirler.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Sohbet Ara Katman Yazılımı*

Bu ara katman yazılımı, aracı ile LLM'ye gönderilen istekler arasında bir işlem yürütmemizi veya günlüğe kaydetmemizi sağlar.

Bu, yapay zekâ hizmetine gönderilen `messages` gibi önemli bilgiler içerir.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Aracı Belleği**

Şu derste [Aracı Belleği](../13-agent-memory/README.md)belleğin neden önemli olduğunu gördünüz:
aracının kendisine anlattıklarınızı hatırlamasını sağlar; böylece aynı şeyleri tekrarlamanız gerekmez.
Microsoft Agent Framework, bellek için üç yapı taşı sunar ve her biri
bir öncekini temel alır. Üçünü de aynı anda kullanmanız gerekmez. Oturumlarla başlayın ve
aracınızın ihtiyaç duyduğu diğerlerini ekleyin.

*Oturumlarla kısa süreli bellek*

Bir **oturum** tek bir konuşmanın geçmişini tutar. Bunu, siz konuşurken aracının yanında tuttuğu bir not defteri gibi
düşünebilirsiniz. Oturumlarla yukarıdaki Aracı Oturumları bölümünde tanıştınız:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Ekstra bir kurulum gerekmez. Agent Framework iletileri oturumda sizin için saklar;
bunu yerleşik bir **geçmiş sağlayıcısı** (yani iletileri yükleyip kaydeden bir bileşen)
kullanarak yapar; adı `InMemoryHistoryProvider`. Bu not defteri yalnızca programınız çalıştığı sürece kalır.

*Konuşmayı daha sonra kaydetme*

Uygulamanız yeniden başladıktan sonra konuşmaya devam etmek için oturumu kaydedip yeniden yükleyin.
`to_dict()` geçmişi dahil oturumu, JSON olarak saklayabileceğiniz basit verilere dönüştürür:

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

Geri yüklenen oturum önceki iletileri hâlâ tuttuğu için aracı “Lizbon” diye yanıtlayabilir.
Gerçek bir uygulama genellikle her kullanıcı için kaydedilmiş bir oturumu yerel dosyada değil,
bir veritabanında tutar.

*Bağlam sağlayıcılarıyla uzun süreli bellek*

Bazen bir aracının, örneğin bir *gezginin* tercih ettiği koltuk gibi bir bilgiyi farklı
konuşmalar arasında hatırlaması gerekir. Bunu bir **bağlam sağlayıcısı** yapar. Bu, Agent Framework'ün her çalıştırmada çağırdığı
iki kancaya sahip küçük bir sınıftır:

• **`before_run`**: Model çağrılmadan önce çalışır. Aracının hatırlaması gereken “Bu gezgin pencere kenarı koltuğunu tercih ediyor” gibi bilgileri eklemek için kullanın.

• **`after_run`**: Model yanıt verdikten sonra çalışır. Saklamaya değer yeni bilgileri bulmak için kullanın.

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

Kullanmak için sağlayıcıyı şuna iletin: `as_agent()` aynı `client` ile; bu değeri dersin
başında oluşturdunuz:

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

İkinci çalıştırma yeni bir oturum başlatır, bu nedenle ilk konuşmayı göremez. Ancak
aracı yine de pencere kenarı koltuğu önerir; çünkü `before_run` kaydedilen tercihi talimatlarına eklemiştir
. Oturumlar da eskisi gibi çalışmaya devam eder: Kendi sağlayıcınızı sunmadığınız sürece Agent Framework yerleşik geçmiş sağlayıcısını otomatik olarak ekler.
yerleşik geçmiş sağlayıcısını otomatik olarak ekler.

Bu örnek, tercihleri tüm kullanıcılar için bellekte tutar; öğrenme amacıyla bu uygundur.
Gerçek bir uygulamada bunları kullanıcı başına bir veritabanında saklarsınız. Hazır bellek hizmetleri de
aynı şekilde eklenir. Örneğin, isteğe bağlı `agent-framework-mem0` paketi (yazım sırasında ön sürüm olan
sürümünde) şunları sunar: `Mem0ContextProvider`, anıları şu konumda saklar:
[Mem0](../13-agent-memory/README.md#mem0).

**Aracı Gözlemlenebilirliği**

Gözlemlenebilirlik, güvenilir ve sürdürülebilir aracı tabanlı sistemler oluşturmak için önemlidir. MAF, daha iyi gözlemlenebilirlik sağlamak üzere izleme ve ölçümler sunmak için OpenTelemetry ile tümleşir.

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

MAF, bir görevi tamamlamaya yönelik önceden tanımlanmış adımlar sunan ve bu adımlarda bileşen olarak yapay zekâ aracılarını içeren iş akışları sağlar.

İş akışları, akış denetimini iyileştiren farklı bileşenlerden oluşur. İş akışları ayrıca **çok aracılı düzenlemeyi** ve **denetim noktalarını** iş akışı durumlarını kaydetmek için destekler.

Bir iş akışının temel bileşenleri şunlardır:

**Yürütücüler**

Yürütücüler girdi iletilerini alır, kendilerine atanan görevleri gerçekleştirir ve ardından bir çıktı iletisi üretir. Bu, iş akışını daha büyük görevin tamamlanmasına doğru ilerletir. Yürütücüler yapay zekâ aracısı veya özel mantık olabilir.

**Kenarlar**

Kenarlar, iş akışındaki ileti akışını tanımlamak için kullanılır. Bunlar şunlar olabilir:

*Doğrudan Kenarlar* - Yürütücüler arasında basit bire bir bağlantılar:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Koşullu Kenarlar* - Belirli bir koşul karşılandığında etkinleştirilir. Örneğin, otel odaları müsait olmadığında bir yürütücü başka seçenekler önerebilir.

*Switch-case Kenarları* - İletileri, tanımlı koşullara göre farklı yürütücülere yönlendirir. Örneğin, seyahat müşterisinin öncelikli erişimi varsa görevleri başka bir iş akışı üzerinden ele alınabilir.

*Fan-out Kenarları* - Tek bir iletiyi birden fazla hedefe gönderir.

*Fan-in Kenarları* - Farklı yürütücülerden gelen birden fazla iletiyi toplar ve tek bir hedefe gönderir.

**Olaylar**

İş akışlarının gözlemlenebilirliğini iyileştirmek için MAF, yürütmeye yönelik yerleşik olaylar sunar. Bunlar şunlardır:

- `WorkflowStartedEvent`  - İş akışı yürütmesi başlar
- `WorkflowOutputEvent` - İş akışı bir çıktı üretir
- `WorkflowErrorEvent` - İş akışında hata oluşur
- `ExecutorInvokeEvent`  - Yürütücü işlemeye başlar
- `ExecutorCompleteEvent`  - Yürütücü işlemeyi tamamlar
- `RequestInfoEvent` - Bir istek gönderilir

## Gelişmiş MAF Kalıpları

Yukarıdaki bölümler Microsoft Agent Framework'ün temel kavramlarını ele alıyor. Daha karmaşık aracılar oluştururken şu gelişmiş kalıpları göz önünde bulundurun:

- **Ara Katman Yazılımı Bileşimi**: Birden fazla ara katman işleyicisini zincirleme (günlük kaydı, kimlik doğrulama, hız sınırlama) aracı davranışı üzerinde ayrıntılı denetim sağlamak için işlev ve sohbet ara katman yazılımlarını kullanarak.
- **İş Akışı Denetim Noktaları**: Uzun süre çalışan aracı süreçlerini kaydetmek ve sürdürmek için iş akışı olaylarını ve serileştirmeyi kullanın.
- **Dinamik Araç Seçimi**: Her sorgu için yalnızca ilgili araçları sunmak üzere araç açıklamalarında RAG'i MAF'ın araç kaydıyla birleştirin.
- **Çok Aracılı Görev Devri**: Uzmanlaşmış aracılar arasındaki görev devirlerini düzenlemek için iş akışı kenarlarını ve koşullu yönlendirmeyi kullanın.

## LangChain'i Barındırma / Microsoft Foundry'de LangGraph Aracıları

Microsoft Agent Framework **framework'ler arasında birlikte çalışabilir** — MAF ile yazılmış aracılarla sınırlı değilsiniz. Zaten **LangChain** veya **LangGraph**, kullanılarak oluşturulmuş bir aracınız varsa, onu **Microsoft Foundry'de barındırılan bir aracı** olarak çalıştırabilirsiniz; böylece Foundry çalışma zamanını, oturumları, ölçeklendirmeyi, kimliği ve protokol uç noktalarını sizin için yönetirken aracı mantığınız LangGraph'te kalır.

Bu işlem `langchain_azure_ai.agents.hosting` paketiyle yapılır; bu paket, derlenmiş bir LangGraph grafiğini Foundry'de barındırılan aracıların kullandığı protokoller üzerinden sunar.

**1. Barındırma eklentisini yükleyin:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Şu `hosting` eklentisi Foundry protokol kitaplıklarını yükler: `azure-ai-agentserver-responses` (OpenAI ile uyumlu `/responses` uç noktası) ve `azure-ai-agentserver-invocations` (genel `/invocations` uç noktası).

**2. Barındırma protokolünü seçin:**

| Protokol | Barındırma sınıfı | Uç noktası | Kullanım amacı |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI ile uyumlu sohbet, akış, yanıt geçmişi ve konuşma dizileri istiyorsanız — sohbet aracılarında önerilen varsayılan seçenek. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Özel bir JSON yapısına, webhook tarzı bir uç noktaya veya sohbet dışı işlemeye ihtiyacınız varsa. |

... olduğu için **Responses API, Foundry'de aracı geliştirme için birincil API'dir**, çoğu aracı için `ResponsesHostServer` ile başlayın.

**3. Ortam değişkenlerini yapılandırın** (`az login` önce; böylece `DefaultAzureCredential` kimlik doğrulayabilir):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Aracı daha sonra Foundry'de barındırılan bir aracı olarak çalıştığında platform, otomatik olarak `FOUNDRY_PROJECT_ENDPOINT` ekler.

**4. Responses protokolü üzerinden bir LangGraph aracısı sunun:**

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

Yerel olarak şununla çalıştırın: `python main.py`, ardından şuraya bir Responses isteği gönderin: `http://localhost:8088/responses`.

**Temel davranışlar:**

- **Konuşmalar**: İstemciler, şu değeri ileterek bir konuşmayı sürdürür: `previous_response_id` veya bir `conversation` kimliği. Grafiğiniz bir LangGraph denetim noktası kaydedicisiyle derlenmişse Foundry, konuşma durumunu denetim noktasıyla ilişkilendirir (üretimde kalıcı bir denetim noktası kaydedicisi kullanın; `MemorySaver` yerel testler için uygundur).
- **İnsan müdahalesi**: Grafiğiniz LangGraph'i kullanıyorsa `interrupt()`, `ResponsesHostServer` bekleyen kesintiyi bir Responses `function_call` / `mcp_approval_request` ögesi olarak sunar; istemciler de eşleşen bir `function_call_output` / `mcp_approval_response`.
- **Foundry'ye dağıtım**: Bu yerel `ResponsesHostServer` örneği tek başına bir Foundry dağıtım şablonu değildir. Gerçek bir dağıtım için güncel [barındırılan aracı hızlı başlangıç kılavuzunu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)seçin; LangChain//LangGraph yolunu kullanın ve bakımı sürdürülen [Foundry'de barındırılan aracı örneğine](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)başvurun. Dağıtım için **Foundry Project Manager** rolü ve ek proje önkoşulları gerekir; kaynakları sağlamadan önce şablonu inceleyin.

Bu örneğin çalıştırılabilir yerel sürümü şurada bulunur: [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Invocations protokolü, özel istek şemaları ve sorun giderme dahil olmak üzere LangGraph barındırma kılavuzunun tamamı için bkz. [LangGraph aracılarını Foundry'de barındırılan aracılar olarak barındırma](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kod Örnekleri 

Microsoft Agent Framework için kod örneklerini bu depoda şu konumlarda bulabilirsiniz: `xx-python-agent-framework` ve `xx-dotnet-agent-framework` dosyalarında.

## Microsoft Agent Framework Hakkında Başka Sorularınız mı Var?

Diğer öğrenenlerle tanışmak, danışma saatlerine katılmak ve yapay zekâ aracılarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord'una](https://discord.com/invite/ATgtXmAS5D) katılın.
## Önceki Ders

[Yapay Zekâ Ajanları için Bellek](../13-agent-memory/README.md)

## Sonraki Ders

[Bilgisayar Kullanım Aracıları Oluşturma (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->