# Microsoft Agent Framework'ü Keşfetme

![Agent Framework](../../../translated_images/tr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Giriş

Bu derste şunları ele alacağız:

- Microsoft Agent Framework'ün temel özelliklerini ve değerini anlama  
- Microsoft Agent Framework'ün temel kavramlarını keşfetme
- Gelişmiş MAF kalıpları: İş akışları, ara yazılımlar ve bellek

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Microsoft Agent Framework'ü kullanarak üretime hazır yapay zekâ ajanları oluşturma
- Microsoft Agent Framework'ün temel özelliklerini ajan tabanlı kullanım senaryolarınıza uygulama
- İş akışları, ara yazılımlar ve gözlemlenebilirlik gibi gelişmiş kalıpları kullanma

## Kod Örnekleri 

Kod örnekleri [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) için şu depoda bulunabilir: `xx-python-agent-framework` ve `xx-dotnet-agent-framework` dosyaları.

## Microsoft Agent Framework'ü Anlama

![Framework'e Giriş](../../../translated_images/tr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) Microsoft'un yapay zekâ ajanları oluşturmaya yönelik birleşik çerçevesidir. Hem üretim hem de araştırma ortamlarında görülen çok çeşitli ajan tabanlı kullanım senaryolarını ele alma esnekliği sunar. Bunlar şunları içerir:

- **Sıralı ajan orkestrasyonu** adım adım iş akışlarının gerektiği senaryolarda.
- **Eşzamanlı orkestrasyon** ajanların görevleri aynı anda tamamlaması gereken senaryolarda.
- **Grup sohbeti orkestrasyonu** ajanların tek bir görev üzerinde birlikte çalışabildiği senaryolarda.
- **Devir orkestrasyonu** alt görevler tamamlandıkça ajanların görevi birbirlerine devrettiği senaryolarda.
- **Manyetik orkestrasyon** bir yönetici ajanın görev listesi oluşturup değiştirdiği ve görevi tamamlamaları için alt ajanların koordinasyonunu sağladığı senaryolarda.

MAF, yapay zekâ ajanlarını üretim ortamına taşımak için ayrıca şu özellikleri de içerir:

- **Gözlemlenebilirlik** Her yapay zekâ ajanı eyleminin (araç çağrıları, orkestrasyon adımları ve akıl yürütme akışları dahil) izlenmesi ve Microsoft Foundry panoları üzerinden performansın takip edilmesi için OpenTelemetry kullanımıyla.
- **Güvenlik** Ajanların, rol tabanlı erişim, özel verilerin işlenmesi ve yerleşik içerik güvenliği gibi güvenlik denetimleri içeren Microsoft Foundry üzerinde yerel olarak barındırılmasıyla.
- **Dayanıklılık** Ajan iş parçacıkları ve iş akışları duraklatılabildiği, sürdürülebildiği ve hatalardan kurtarılabildiği için daha uzun süre çalışan süreçlerin yürütülmesini sağlar.
- **Denetim** İnsan onayı gerektiren görevlerin işaretlendiği, insan denetimli iş akışlarının desteklenmesiyle.

Microsoft Agent Framework ayrıca şu yollarla birlikte çalışabilirliğe odaklanır:

- **Buluttan bağımsız olma** - Ajanlar kapsayıcılarda, şirket içi ortamlarda ve birden fazla farklı bulutta çalışabilir.
- **Sağlayıcıdan bağımsız olma** - Ajanlar, Azure OpenAI ve OpenAI dahil olmak üzere tercih ettiğiniz SDK ile oluşturulabilir.
- **Açık standartları tümleştirme** - Ajanlar, Agent-to-Agent gibi protokollerden(A2A) ve Model Context Protocol'den (MCP) yararlanarak diğer ajanları ve araçları keşfedebilir ve kullanabilir.
- **Eklentiler ve Bağlayıcılar** - Microsoft Fabric, SharePoint, Pinecone ve Qdrant gibi veri ve bellek hizmetlerine bağlantı kurulabilir.

Şimdi bu özelliklerin Microsoft Agent Framework'ün temel kavramlarından bazılarına nasıl uygulandığına bakalım.

Microsoft Agent Framework kodunuzu yerel olarak çalıştırabilir, barındırılan ajan olarak Microsoft Foundry'ye dağıtabilir veya bir Foundry istem ajanına bağlayabilirsiniz. İstem ajanı kullanmak, Foundry'nin bu ajanın orkestrasyonunu yürüttüğü anlamına gelir; barındırılan ajan dağıtmak ise orkestrasyonun kodunuz tarafından yönetildiği, barındırmanın ise Foundry tarafından üstlenildiği anlamına gelir. İnceleyin [Ders 02'de Microsoft ajan türlerine genel bakış](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) çerçeve seçiminizi çalışma zamanı ve barındırma tercihlerinizden ayrı değerlendirmek için.

## Microsoft Agent Framework'ün Temel Kavramları

### Ajanlar

![Agent Framework](../../../translated_images/tr/agent-components.410a06daf87b4fef.webp)

**Ajan Oluşturma**

Ajan oluşturmak için çıkarım hizmeti tanımlanır (LLM Sağlayıcısı), bir
yapay zekâ ajanının izlemesi gereken talimatlar dizisi ve atanmış bir `name`.
Kurs bağımlılıklarını yükleyin ve Microsoft Foundry projenizi yapılandırın
kullanarak [kurs kurulum kılavuzunu](../00-course-setup/README.md) çalıştırmadan önce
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

Bağımsız bir Azure OpenAI uç noktası için şuraya bakın: [Ders 2 Azure OpenAI örneği](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
OpenAI da kullanıyorsanız, ortamınızda `OPENAI_API_KEY` değerini ayarlayın. `OpenAIChatClient`
Responses API'yi kullanır ve `OpenAIChatCompletionClient` Chat Completions API'yi kullanır.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI ile uyumlu bir Chat Completions uç noktası için temel URL'yi ve modeli belirtin.
Bu [MiniMax](https://platform.minimaxi.com/) örneği ayrıca şunu gerektirir: `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A protokolünü kullanan uzak ajanlar için şuraya bakın: [Ders 11 A2A örneği](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Ajanları Çalıştırma**

kullanın `agent.run()` tam bir yanıt almak için. Güncellemeleri geldikçe almak için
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

Her ajan çalıştırması; `max_tokens` ajan tarafından kullanılan `tools` ajanın çağırabildiği araçlar ve hatta `model` ajan için kullanılan model gibi parametreleri özelleştirme seçenekleri de içerebilir.

Bu, kullanıcının görevini tamamlamak için belirli modellerin veya araçların gerektiği durumlarda yararlıdır.

**Araçlar**

Araçlar hem ajan tanımlanırken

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

hem de ajan çalıştırılırken tanımlanabilir:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Ajan Oturumları**

kullanın `agent.create_session()` ve konuşma durumunu turlar arasında korumak için her çalıştırmada aynı oturumu iletin.
Oturum olmadan yapılan bir çalıştırma, daha sonraki bir çalıştırmayla bağlamı paylaşmaz.
daha sonraki bir çalıştırmayla bağlamı paylaşmaz.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Daha sonra kullanmak üzere oturumu serileştirip depolayabilirsiniz:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Ajan Ara Yazılımı**

Ajanlar, kullanıcı görevlerini tamamlamak için araçlarla ve LLM'lerle etkileşime girer. Bazı senaryolarda bu etkileşimler arasında işlem yürütmek veya izleme yapmak isteriz. Ajan ara yazılımı bunu şu yollarla yapmamızı sağlar:

*İşlev Ara Yazılımı*

Bu ara yazılım, ajan ile çağıracağı işlev/aracı arasında bir eylem yürütmemizi sağlar. Örneğin, işlev çağrısını günlüğe kaydetmek istediğinizde kullanılabilir.

Aşağıdaki kodda `next` sonraki ara yazılımın mı yoksa işlevin kendisinin mi çağrılacağını belirler.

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

*Sohbet Ara Yazılımı*

Bu ara yazılım, ajan ile LLM'ye gönderilen istekler arasında bir eylem yürütmemizi veya günlüğe kaydetmemizi sağlar.

Bu, yapay zekâ hizmetine gönderilen `messages` gibi önemli bilgileri içerir.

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

**Ajan Belleği**

Dersinde ele alındığı gibi, bellek `Agentic Memory` ajanın farklı bağlamlarda çalışabilmesini sağlayan önemli bir unsurdur. MAF çeşitli bellek türleri sunar:

*Bellek İçi Depolama*

Bu, uygulama çalışma zamanı boyunca oturumlarda depolanan bellektir.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Kalıcı İletiler*

Bu bellek, konuşma geçmişini farklı oturumlar arasında saklamak için kullanılır. Şu kullanılarak tanımlanır: `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Dinamik Bellek*

Bu bellek, ajanlar çalıştırılmadan önce bağlama eklenir. Bu bellekler mem0 gibi harici hizmetlerde depolanabilir:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Ajan Gözlemlenebilirliği**

Gözlemlenebilirlik, güvenilir ve sürdürülebilir ajan tabanlı sistemler oluşturmak için önemlidir. MAF, daha iyi gözlemlenebilirlik sağlamak üzere izleme ve ölçümler sunmak için OpenTelemetry ile tümleşir.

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

MAF, bir görevi tamamlamak için önceden tanımlanmış adımlardan oluşan ve bu adımlarda bileşen olarak yapay zekâ ajanlarını içeren iş akışları sunar.

İş akışları, akış denetimini iyileştiren çeşitli bileşenlerden oluşur. İş akışları ayrıca şunları sağlar: **çok ajanlı orkestrasyon** ve **denetim noktaları oluşturma** ile iş akışı durumlarını kaydetme.

Bir iş akışının temel bileşenleri şunlardır:

**Yürütücüler**

Yürütücüler giriş iletilerini alır, kendilerine atanan görevleri yerine getirir ve ardından bir çıktı iletisi oluşturur. Bu, iş akışını daha büyük görevin tamamlanmasına doğru ilerletir. Yürütücüler bir yapay zekâ ajanı veya özel mantık olabilir.

**Kenarlar**

Kenarlar, iş akışındaki ileti akışını tanımlamak için kullanılır. Şunlar olabilir:

*Doğrudan Kenarlar* - Yürütücüler arasında basit bire bir bağlantılar:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Koşullu Kenarlar* - Belirli bir koşul karşılandığında etkinleştirilir. Örneğin, otel odaları müsait olmadığında bir yürütücü başka seçenekler önerebilir.

*Switch-case Kenarları* - İletileri, tanımlanmış koşullara göre farklı yürütücülere yönlendirir. Örneğin, seyahat müşterisinin öncelikli erişimi varsa görevleri başka bir iş akışı üzerinden yürütülür.

*Fan-out Kenarları* - Tek bir iletiyi birden fazla hedefe gönderir.

*Fan-in Kenarları* - Farklı yürütücülerden birden fazla ileti toplar ve tek bir hedefe gönderir.

**Olaylar**

İş akışlarının gözlemlenebilirliğini iyileştirmek için MAF, yürütme sırasında oluşan şu yerleşik olayları sunar:

- `WorkflowStartedEvent`  - İş akışı yürütmesi başlar
- `WorkflowOutputEvent` - İş akışı bir çıktı üretir
- `WorkflowErrorEvent` - İş akışında hata oluşur
- `ExecutorInvokeEvent`  - Yürütücü işlemeyi başlatır
- `ExecutorCompleteEvent`  - Yürütücü işlemeyi tamamlar
- `RequestInfoEvent` - Bir istek gönderilir

## Gelişmiş MAF Kalıpları

Yukarıdaki bölümlerde Microsoft Agent Framework'ün temel kavramları ele alındı. Daha karmaşık ajanlar oluştururken göz önünde bulundurabileceğiniz bazı gelişmiş kalıplar şunlardır:

- **Ara Yazılım Bileşimi**: Birden fazla ara yazılım işleyicisini zincirleyin (günlük kaydı, kimlik doğrulama, hız sınırlama) ajan davranışı üzerinde ayrıntılı denetim sağlamak için işlev ve sohbet ara yazılımlarını kullanarak.
- **İş Akışı Denetim Noktaları**: Uzun süren ajan süreçlerini kaydetmek ve sürdürmek için iş akışı olaylarını ve serileştirmeyi kullanın.
- **Dinamik Araç Seçimi**: Her sorguda yalnızca ilgili araçları sunmak için araç açıklamalarına yönelik RAG'i MAF'nin araç kaydıyla birleştirin.
- **Çok Ajanlı Devir**: Uzmanlaşmış ajanlar arasındaki devirleri düzenlemek için iş akışı kenarlarını ve koşullu yönlendirmeyi kullanın.

## LangChain Ajanlarını Barındırma / Microsoft Foundry'de LangGraph Ajanları

Microsoft Agent Framework **çerçeveler arasında birlikte çalışabilir** — yalnızca MAF ile yazılmış ajanlarla sınırlı değilsiniz. Zaten **LangChain** veya **LangGraph**, ile oluşturulmuş bir ajanınız varsa, onu bir **Microsoft Foundry barındırılan ajanı** olarak çalıştırabilirsiniz. Böylece ajan mantığınız LangGraph'te kalırken Foundry çalışma zamanını, oturumları, ölçeklendirmeyi, kimliği ve protokol uç noktalarını sizin için yönetir.

Bu işlem `langchain_azure_ai.agents.hosting` paketiyle yapılır. Paket, derlenmiş bir LangGraph grafiğini Foundry barındırılan ajanlarının kullandığı protokoller üzerinden sunar.

**1. Barındırma ek bileşenini yükleyin:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ek bileşeni `hosting` Foundry protokol kitaplıklarını yükler: `azure-ai-agentserver-responses` (OpenAI uyumlu `/responses` uç noktası) ve `azure-ai-agentserver-invocations` (genel `/invocations` uç noktası.).

**2. Barındırma protokolünü seçin:**

| Protokol | Barındırıcı sınıfı | Uç nokta | Kullanım durumu |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI ile uyumlu sohbet, akış, yanıt geçmişi ve konuşma iş parçacıkları istiyorsanız — konuşma ajanları için önerilen varsayılan seçenektir. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Özel bir JSON biçimine, web kancası tarzı bir uç noktaya veya konuşma tabanlı olmayan işlemeye ihtiyacınız varsa. |

Çünkü **Responses API, Foundry'de ajan geliştirme için birincil API'dir**, bu nedenle çoğu ajan için `ResponsesHostServer` ile başlayın.

**3. Ortam değişkenlerini yapılandırın** (`az login` önce, böylece `DefaultAzureCredential` kimlik doğrulaması yapabilir.):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Ajan daha sonra Foundry'de barındırılan bir ajan olarak çalıştığında platform, `FOUNDRY_PROJECT_ENDPOINT` değerini otomatik olarak ekler.

**4. Bir LangGraph ajanını Responses protokolü üzerinden sunun:**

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

Yerel olarak `python main.py`ile çalıştırın, ardından şuraya bir Responses isteği gönderin: `http://localhost:8088/responses`.

**Temel davranışlar:**

- **Konuşmalar**: İstemciler, `previous_response_id` veya bir `conversation` kimliği ileterek konuşmayı sürdürür. Grafiğiniz bir LangGraph denetim noktasıyla derlenmişse Foundry, konuşma durumunu denetim noktasına bağlar (üretimde kalıcı bir denetim noktası kullanın; `MemorySaver` yerel testler için uygundur).
- **İnsan denetimi**: Grafiğiniz LangGraph kullanıyorsa `interrupt()`, `ResponsesHostServer` bekleyen kesintiyi bir Responses `function_call` / `mcp_approval_request` öğesi olarak sunar ve istemciler eşleşen bir `function_call_output` / `mcp_approval_response`.
- **değeriyle devam eder.**: Foundry'ye dağıtma `ResponsesHostServer` Bu yerel [örneği tek başına bir Foundry dağıtım şablonu değildir. Gerçek bir dağıtım için güncel](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)barındırılan ajan hızlı başlangıç kılavuzunu izleyin, LangChain/LangGraph yolunu seçin ve bakımı yapılan [Foundry barındırılan ajan örneğini](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)kullanın. Dağıtım için **Foundry Project Manager** rolü ve ek proje ön koşulları gerekir; kaynakları sağlamadan önce şablonu inceleyin.

Bu örneğin çalıştırılabilir yerel bir sürümü [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) dosyasında bulunur. Invocations protokolü, özel istek şemaları ve sorun giderme dahil olmak üzere LangGraph barındırma sürecinin tamamını adım adım anlatan kılavuz için [LangGraph aracılarını Foundry tarafından barındırılan aracılar olarak barındırma](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) sayfasına bakın.

## Kod Örnekleri 

Microsoft Agent Framework için kod örnekleri bu depoda `xx-python-agent-framework` ve `xx-dotnet-agent-framework` dosyalarının altında bulunabilir.

## Microsoft Agent Framework Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrenenlerle tanışmak, danışma saatlerine katılmak ve yapay zeka aracılarıyla ilgili sorularınıza yanıt almak için [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) sunucusuna katılın.
## Önceki Ders

[Yapay Zeka Ajanları için Bellek](../13-agent-memory/README.md)

## Sonraki Ders

[Bilgisayar Kullanım Ajanları (CUA) Oluşturma](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->