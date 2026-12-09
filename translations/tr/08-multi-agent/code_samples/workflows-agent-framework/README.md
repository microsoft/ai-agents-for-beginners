# Microsoft Agent Framework İş Akışı ile Çoklu Aracılı Uygulamalar Oluşturma

Bu öğretici, Microsoft Agent Framework'ü kullanarak çoklu aracılı uygulamaları anlamanız ve oluşturmanız için size rehberlik edecektir. Çoklu aracılı sistemlerin temel kavramlarını inceleyecek, çerçevenin Workflow bileşeninin mimarisini ele alacak ve farklı iş akışı kalıpları için hem Python hem de .NET'te uygulamalı örnekleri gözden geçireceğiz.

### Koşullu iş akışı için Microsoft Foundry önkoşulları

Ders 8'deki koşullu iş akışı; Responses API'yi, yapılandırılmış çıktıyı ve örneğin yerleşik araçlarını destekleyen bir dağıtıma sahip Foundry projesi gerektirir. Ayrıca projeye bağlı, ücretli bir **Grounding with Bing Search** kaynağı da gerekir. Oturum açmış kimliğin projede **Foundry User** rolüne ve Bing bağlantısını kullanma iznine sahip olması gerekir. Bağlantıyı oluşturması veya değiştirmesi için **Foundry Project Manager** rolüne sahip bir proje yöneticisinden yardım isteyin. Azure'da oturum açma ve bağlantı kurulumu için [Kurs Kurulumu](../../../00-course-setup/README.md) yönergelerini izleyin.

## 1\. Çoklu Aracılı Sistemleri Anlama

Bir yapay zekâ aracısı, standart bir Büyük Dil Modelinin (LLM) yeteneklerinin ötesine geçen bir sistemdir. Ortamını algılayabilir, karar verebilir ve belirli hedeflere ulaşmak için eylemlerde bulunabilir. Çoklu aracılı sistem, tek bir aracının tek başına ele almasının zor veya imkânsız olacağı bir sorunu çözmek için iş birliği yapan bu aracılardan birkaçını içerir.

### Yaygın Uygulama Senaryoları

  * **Karmaşık Problem Çözme**: Büyük bir görevi (ör. şirket genelinde bir etkinlik planlama), uzmanlaşmış aracıların üstlendiği daha küçük alt görevlere (ör. bütçe aracısı, lojistik aracısı, pazarlama aracısı) bölme.
  * **Sanal Asistanlar**: Zamanlama, araştırma ve rezervasyon gibi görevleri diğer uzmanlaşmış aracılara devreden birincil bir asistan aracısı.
  * **Otomatik İçerik Oluşturma**: Bir aracının içerik taslağı hazırladığı, başka bir aracının doğruluk ve üslup açısından gözden geçirdiği, üçüncü bir aracının ise yayımladığı iş akışı.

### Çoklu Aracılı Kalıplar

Çoklu aracılı sistemler, etkileşim biçimlerini belirleyen birkaç farklı kalıpta düzenlenebilir:

  * **Sıralı**: Aracılar, montaj hattı gibi önceden tanımlanmış bir sırayla çalışır. Bir aracının çıktısı, sıradaki aracının girdisi olur.
  * **Eşzamanlı**: Aracılar, bir görevin farklı bölümlerinde paralel çalışır ve sonuçları sonunda bir araya getirilir.
  * **Koşullu**: İş akışı, bir aracının çıktısına bağlı olarak farklı yollar izler; bu, if-then-else ifadesine benzer.

## 2\. Microsoft Agent Framework İş Akışı Mimarisi

Agent Framework'ün iş akışı sistemi, birden fazla aracı arasındaki karmaşık etkileşimleri yönetmek için tasarlanmış gelişmiş bir düzenleme altyapısıdır. İşlemlerin "süper adımlar" adı verilen eşzamanlı adımlarda gerçekleştiği, [Pregel tarzı bir yürütme modelini](https://kowshik.github.io/JPregel/pregel_paper.pdf) kullanan grafik tabanlı bir mimari üzerine kurulmuştur.

### Temel Bileşenler

Mimari üç ana bölümden oluşur:

1.  **Yürütücüler**: Bunlar temel işlem birimleridir. Örneklerimizde `Agent` bir yürütücü türüdür. Her yürütücünün birden fazla ileti işleyicisi olabilir; bu işleyiciler, alınan iletinin türüne göre otomatik olarak çağrılır.
2.  **Kenarlar**: Bunlar iletilerin yürütücüler arasında izlediği yolu tanımlar. Kenarların koşulları olabilir ve bu da iş akışı grafiğinde bilgilerin dinamik olarak yönlendirilmesini sağlar.
3.  **İş Akışı**: Bu bileşen tüm süreci düzenler; yürütücüleri, kenarları ve genel yürütme akışını yönetir. İletilerin doğru sırada işlenmesini sağlar ve gözlemlenebilirlik için olayları akış olarak sunar.

*İş akışı sisteminin temel bileşenlerini gösteren bir diyagram.*

Bu yapı; sıralı zincirler, paralel işleme için fan-out/fan-in ve koşullu akışlar için switch-case mantığı gibi temel kalıpları kullanarak sağlam ve ölçeklenebilir uygulamalar oluşturmayı sağlar.

## 3\. Uygulamalı Örnekler ve Kod Analizi

Şimdi, çerçeveyi kullanarak farklı iş akışı kalıplarının nasıl uygulanacağını inceleyelim. Her örnek için hem Python hem de .NET koduna bakacağız.

### Örnek 1: Temel Sıralı İş Akışı

Bu, bir aracının çıktısının doğrudan başka bir aracıya aktarıldığı en basit kalıptır. Senaryomuzda, seyahat önerisi sunan bir otel `FrontDesk` aracısı ve bu öneriyi gözden geçiren bir `Concierge` aracısı yer alır.

*Temel FrontDesk -\> Concierge iş akışının diyagramı.*

#### Senaryo Arka Planı

Bir gezgin Paris'te bir öneri ister.

1.  Kısa yanıtlar vermek üzere tasarlanan `FrontDesk` aracısı, Louvre Müzesi'ni ziyaret etmeyi önerir.
2.  Özgün deneyimlere öncelik veren `Concierge` aracısı bu öneriyi alır. Öneriyi gözden geçirir ve daha yerel, turistlerin daha az rağbet ettiği bir alternatif sunarak geri bildirim verir.

#### Python Uygulaması Analizi

Python örneğinde önce her biri belirli yönergelere sahip iki aracıyı tanımlayıp oluşturuyoruz.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

Ardından, grafiği oluşturmak için `WorkflowBuilder` kullanılır. Başlangıç noktası olarak `front_desk_agent` ayarlanır ve çıktısını `reviewer_agent` öğesine bağlamak için bir kenar oluşturulur.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Son olarak iş akışı, ilk kullanıcı istemiyle yürütülür.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Uygulaması Analizi

.NET uygulaması da çok benzer bir mantığı izler. Önce aracıların adları ve yönergeleri için sabitler tanımlanır.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET aracıları, Microsoft Foundry projesinden model destekli bir Responses istemcisini paylaşır. `WorkflowBuilder`, ön büro önerisini gözden geçiren aracıya yönlendirir.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

Ardından iş akışı, kullanıcının iletisiyle çalıştırılır ve sonuçlar akış olarak geri gönderilir.

### Örnek 2: Çok Adımlı Sıralı İş Akışı

Bu kalıp, temel sıralı iş akışına daha fazla aracı ekler. Birden fazla iyileştirme veya dönüştürme aşaması gerektiren süreçler için idealdir.

#### Senaryo Arka Planı

Bir kullanıcı oturma odasının görselini verir ve mobilya fiyat teklifi ister.

1.  **Sales-Agent**: Görseldeki mobilyaları belirler ve bir liste oluşturur.
2.  **Price-Agent**: Ürün listesini alır ve bütçe, orta segment ve premium seçenekleri içeren ayrıntılı bir fiyat dökümü sunar.
3.  **Quote-Agent**: Fiyatlandırılmış listeyi alır ve Markdown biçiminde resmi bir fiyat teklifi belgesine dönüştürür.

*Sales -\> Price -\> Quote iş akışının diyagramı.*

#### Python Uygulaması Analizi

Her biri özel bir role sahip üç aracı tanımlanır. Bir zincir oluşturmak için `add_edge` kullanılarak iş akışı kurulur: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Girdi, hem metni hem de görsel URI'sini içeren bir `ChatMessage` öğesidir. Çerçeve, son fiyat teklifi oluşturulana kadar her aracının çıktısını sıradaki aracıya aktarmayı yönetir.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Uygulaması Analizi

.NET örneği Python sürümünü yansıtır. Üç aracı (`salesAgent`, `priceAgent`, `quoteAgent`) oluşturulur. `WorkflowBuilder` bunları sıralı biçimde birbirine bağlar.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

Kullanıcının iletisi, hem görsel verisi (bayt olarak) hem de metin istemi kullanılarak oluşturulur. `InProcessExecution.RunStreamingAsync` yöntemi iş akışını başlatır ve son çıktı akıştan alınır.

### Örnek 3: Eşzamanlı İş Akışı

Bu kalıp, zamandan tasarruf etmek için görevlerin aynı anda gerçekleştirilebildiği durumlarda kullanılır. Birden fazla aracıya "fan-out" yapılmasını ve sonuçları bir araya getirmek için "fan-in" uygulanmasını içerir.

#### Senaryo Arka Planı

Bir kullanıcı Seattle'a bir gezi planlamak ister.

1.  **Dispatcher (Fan-Out)**: Kullanıcının isteği aynı anda iki aracıya gönderilir.
2.  **Researcher-Agent**: Aralık ayında Seattle'a yapılacak bir gezi için gezilecek yerleri, hava durumunu ve önemli hususları araştırır.
3.  **Plan-Agent**: Gün gün ayrıntılı bir gezi programını bağımsız olarak oluşturur.
4.  **Aggregator (Fan-In)**: Hem araştırmacının hem de planlayıcının çıktıları toplanır ve nihai sonuç olarak birlikte sunulur.

*Researcher ve Planner eşzamanlı iş akışının diyagramı.*

#### Python Uygulaması Analizi

Not defteri, aynı isteği her iki aracıya da göndermek için bir `InputDispatcher` yürütücüsü kullanır. `WorkflowBuilder` daha sonra bu iletiyi dallara ayırır ve her iki aracı da çıktı yürütücüsü olarak belirler:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Her iki aracı da özgün isteği birbirinden bağımsız olarak alır. Planlayıcı, bu istekten bir gezi programı oluşturur; bu grafikte araştırmacının yanıtını kullanamaz. Her yanıtı kendi `event.executor_id` değeriyle etiketlemek için iş akışının çıktı olaylarını akış olarak alın; tamamlanma sırası değişebilir, bu nedenle yanıtların sırasına göre anlam çıkarmayın.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Planlayıcının araştırmacının bulgularını kullanması gerekiyorsa fan-out yerine sıralı bir kenar kullanın:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Sıralı grafik, planlayıcı çalışmadan önce araştırmacının çıktısını planlayıcıya aktarır. Bu kalıp için [sıralı iş akışı örneğine](#case-2-multi-step-sequential-workflow) bakın.

#### .NET (C\#) Uygulaması Analizi

.NET'te bu kalıbın daha açık biçimde tanımlanması gerekir. Fan-out ve fan-in mantığını yönetmek için özel yürütücüler (`ConcurrentStartExecutor` ve `ConcurrentAggregationExecutor`) oluşturulur.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

Ardından `WorkflowBuilder`, bu özel yürütücüler ve aracıları içeren grafiği oluşturmak için `AddFanOutEdge` ve `AddFanInBarrierEdge` kullanır.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Örnek 4: Koşullu İş Akışı

Koşullu iş akışları, dallanma mantığını devreye sokarak sistemin ara sonuçlara göre farklı yollar izlemesini sağlar.

#### Senaryo Arka Planı

Bu iş akışı, teknik bir öğreticinin oluşturulmasını ve yayımlanmasını otomatikleştirir.

1.  **Evangelist-Agent**: Verilen bir taslağa ve URL'lere göre öğreticinin taslağını yazar.
2.  **ContentReviewer-Agent**: Taslağı gözden geçirir. Kelime sayısının 200'ü aşıp aşmadığını kontrol eder.
3.  **Koşullu Dal**:
      * **Onaylanırsa (`Yes`)**: İş akışı `Publisher-Agent` aşamasına ilerler.
      * **Reddedilirse (`No`)**: İş akışı durur ve ret gerekçesini çıktı olarak verir.
4.  **Publisher-Agent**: Taslak onaylanırsa bu aracı içeriği bir Markdown dosyasına kaydeder.

#### Python Uygulaması Analizi

Bu örnekte koşullu mantığı uygulamak için `select_targets` adlı özel bir işlev kullanılır. Bu işlev `add_multi_selection_edge_group` öğesine aktarılır ve gözden geçiren aracının çıktısındaki `review_result` alanına göre iş akışını yönlendirir.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

`to_reviewer_result` gibi özel yürütücüler, aracıların JSON çıktısını ayrıştırıp seçim işlevinin inceleyebileceği güçlü türlenmiş nesnelere dönüştürmek için kullanılır.

#### .NET (C\#) Uygulaması Analizi

.NET'te taslak yazarı, projedeki Grounding with Bing Search bağlantısını kullanır. Gözden geçirenin yapılandırılmış yanıtı bir `ReviewResult` olur; türlenmiş kenar koşulları, Code Interpreter yayımlayıcısını veya revizyon bildirimini seçer.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

Yalnızca `Yes`, `publishExecutor` öğesine ulaşır; `No` ise gerekçeyi ve taslağı revizyon için geri gönderir. Gözden geçirme yürütücüsü diğer tüm değerleri reddeder.

## Sonuç

Microsoft Agent Framework İş Akışı, karmaşık çoklu aracılı sistemleri düzenlemek için sağlam ve esnek bir temel sunar. Geliştiriciler, grafik tabanlı mimarisinden ve temel bileşenlerinden yararlanarak hem Python hem de .NET'te gelişmiş iş akışları tasarlayıp uygulayabilir. Uygulamanız ister basit sıralı işleme, ister paralel yürütme, ister dinamik koşullu mantık gerektirsin; çerçeve, güçlü, ölçeklenebilir ve tür güvenli yapay zekâ destekli çözümler oluşturmak için gerekli araçları sunar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->