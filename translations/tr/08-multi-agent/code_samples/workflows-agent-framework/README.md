# Microsoft Agent Framework Workflow ile Çok Aracılı Uygulamalar Geliştirme

Bu eğitim, Microsoft Agent Framework kullanarak çok aracılı uygulamaları anlamanız ve geliştirmeniz için size rehberlik edecektir&#46; Çok aracılı sistemlerin temel kavramlarını inceleyecek, çerçevenin Workflow bileşeninin mimarisine yakından bakacak ve farklı iş akışı örüntüleri için hem Python hem de &#46;NET&#39;te pratik örnekleri ele alacağız&#46;

### Koşullu iş akışı için Microsoft Foundry ön koşulları

8&#46; Ders&#39;teki koşullu iş akışı, Responses API&#39;yi, yapılandırılmış çıktıyı ve örnekte yerleşik araçları destekleyen bir dağıtıma sahip Foundry projesi gerektirir&#46; Ayrıca projeye bağlı ücretli bir **Bing Search ile Temellendirme** kaynağı da gereklidir&#46; Oturum açmış kimliğin projede **Foundry Kullanıcısı** rolüne ve Bing bağlantısını kullanma iznine sahip olması gerekir&#46; Bağlantıyı oluşturması veya değiştirmesi için **Foundry Proje Yöneticisi** rolündeki bir proje yöneticisinden yardım isteyin&#46; Azure&#39;da oturum açma ve bağlantı kurulumu için [Kurs Kurulumu](../../../00-course-setup/README.md) adımlarını izleyin&#46;

## 1\. Çok Aracılı Sistemleri Anlama

Yapay Zekâ Aracısı, standart bir Büyük Dil Modelinin (LLM)yeteneklerinin ötesine geçen bir sistemdir&#46; Belirli hedeflere ulaşmak için çevresini algılayabilir, kararlar alabilir ve eylemlerde bulunabilir&#46; Çok aracılı bir sistem, tek bir aracının tek başına çözmesinin zor veya imkânsız olduğu bir sorunu çözmek için iş birliği yapan bu türden birden çok aracı içerir&#46;

### Yaygın Uygulama Senaryoları

  * **Karmaşık Problem Çözme**: Büyük bir görevi (ör&#46; şirket genelinde bir etkinlik planlama) uzmanlaşmış aracılar tarafından yürütülen daha küçük alt görevlere ayırma (ör&#46; bütçe aracısı, lojistik aracısı, pazarlama aracısı).
  * **Sanal Asistanlar**: Zamanlama, araştırma ve rezervasyon gibi görevleri diğer uzmanlaşmış aracılara devreden birincil bir asistan aracısı&#46;
  * **Otomatik İçerik Oluşturma**: Bir aracının içerik taslağı hazırladığı, diğerinin doğruluk ve üslup açısından incelediği, üçüncüsünün ise yayımladığı bir iş akışı&#46;

### Çok Aracılı Örüntüler

Çok aracılı sistemler, aracılar arasındaki etkileşimi belirleyen çeşitli örüntülerle düzenlenebilir&#58;

  * **Sıralı**: Aracılar, bir montaj hattı gibi önceden tanımlanmış bir sırayla çalışır&#46; Bir aracının çıktısı, sonraki aracının girdisi olur&#46;
  * **Eşzamanlı**: Aracılar bir görevin farklı bölümleri üzerinde paralel çalışır ve sonuçları en sonunda birleştirilir&#46;
  * **Koşullu**: İş akışı, bir aracının çıktısına bağlı olarak farklı yollar izler; bu, if&#45;then&#45;else ifadesine benzer&#46;

## 2\. Microsoft Agent Framework İş Akışı Mimarisi

Agent Framework&#39;ün iş akışı sistemi, birden çok aracı arasındaki karmaşık etkileşimleri yönetmek için tasarlanmış gelişmiş bir düzenleme altyapısıdır&#46; Bu sistem, [Pregel tarzı yürütme modelini](https://kowshik.github.io/JPregel/pregel_paper.pdf)kullanan grafik tabanlı bir mimari üzerine kuruludur; işlemler &#34;süper adım&#34; adı verilen eşzamanlı adımlarda gerçekleşir&#46;

### Temel Bileşenler

Mimari üç ana bölümden oluşur&#58;

1.  **Yürütücüler**: Bunlar temel işlem birimleridir&#46; Örneklerimizde bir `Agent` bir yürütücü türüdür&#46; Her yürütücünün, alınan mesajın türüne göre otomatik olarak çağrılan birden çok mesaj işleyicisi olabilir&#46;
2.  **Kenarlar**: Bunlar, mesajların yürütücüler arasında izleyeceği yolu tanımlar&#46; Kenarlar koşullar içerebilir ve böylece iş akışı grafiğinde bilgilerin dinamik olarak yönlendirilmesine olanak tanır&#46;
3.  **İş Akışı**: Bu bileşen tüm süreci düzenler; yürütücüleri, kenarları ve genel yürütme akışını yönetir&#46; Mesajların doğru sırayla işlenmesini sağlar ve gözlemlenebilirlik için olayları akış olarak sunar&#46;

*İş akışı sisteminin temel bileşenlerini gösteren bir diyagram.*

Bu yapı, sıralı zincirler, dallanma/ve paralel işleme için dalları birleştirme ile koşullu akışlar için switch&#45;case mantığı gibi temel örüntüleri kullanarak sağlam ve ölçeklenebilir uygulamalar oluşturmayı sağlar&#46;

## 3\. Pratik Örnekler ve Kod Analizi

Şimdi, çerçeveyi kullanarak farklı iş akışı örüntülerinin nasıl uygulanacağını inceleyelim&#46; Her örnek için hem Python hem de &#46;NET kodlarına bakacağız&#46;

### Örnek 1&#58; Temel Sıralı İş Akışı

Bu, bir aracının çıktısının doğrudan başka bir aracıya aktarıldığı en basit örüntüdür&#46; Senaryomuzda, seyahat önerisinde bulunan bir otel `FrontDesk` aracısı ve ardından bu öneriyi inceleyen bir `Concierge` aracısı yer alır&#46;

*Temel Resepsiyon Görevlisi &#45;\> Konsiyerj iş akışının diyagramı.*

#### Senaryo Hakkında

Bir gezgin Paris için öneri ister&#46;

1.  Kısalık için tasarlanan `FrontDesk` aracısı, Louvre Müzesi&#39;ni ziyaret etmeyi önerir&#46;
2.  Özgün deneyimlere öncelik veren `Concierge` aracısı bu öneriyi alır&#46; Öneriyi inceler ve daha yerel, turistlerin daha az tercih ettiği bir alternatif önererek geri bildirim verir&#46;

#### Python Uygulamasının Analizi

Python örneğinde önce iki aracıyı tanımlar ve oluşturur, her birine özel yönergeler veririz&#46;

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

Ardından grafiği oluşturmak için `WorkflowBuilder` kullanılır&#46; `front_desk_agent` iş akışını başlatır ve yanıtını `reviewer_agent`aracısına aktarır&#46; İnceleme yapan aracının yanıtı iş akışının çıktısıdır&#46;

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Son olarak iş akışı, ilk kullanıcı istemiyle yürütülür&#46;

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Uygulamasının Analizi

&#46;NET uygulamasında da benzer bir mantık izlenir&#46; Önce aracıların adları ve yönergeleri için sabitler tanımlanır&#46;

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

&#46;NET aracıları, Microsoft Foundry projesinden alınan, model destekli bir Responses istemcisini paylaşır&#46; `WorkflowBuilder` resepsiyon görevlisinin önerisini inceleme aracısına yönlendirir&#46;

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

Ardından iş akışı kullanıcının mesajıyla çalıştırılır ve sonuçlar akış olarak geri gönderilir&#46;

### Örnek 2&#58; Çok Adımlı Sıralı İş Akışı

Bu örüntü, temel sıralı iş akışına daha fazla aracı ekler&#46; Birden çok iyileştirme veya dönüştürme aşaması gerektiren süreçler için idealdir&#46;

#### Senaryo Hakkında

Bir kullanıcı, oturma odasının açıklamasına veya görseline dayanarak mobilya fiyat teklifi ister&#46;

1.  **Satış Aracısı**: Mobilya ürünlerini belirler ve bir liste oluşturur&#46;
2.  **Fiyat Aracısı**: Ürün listesini alır ve bütçe, orta segment ve üst segment seçeneklerini içeren ayrıntılı bir fiyat dökümü sunar&#46;
3.  **Teklif Aracısı**: Fiyatlandırılmış listeyi alır ve Markdown biçiminde resmî bir teklif belgesine dönüştürür&#46;

*Satış &#45;\> Fiyat &#45;\> Teklif iş akışının diyagramı.*

#### Python Uygulamasının Analizi

Her biri uzmanlaşmış bir role sahip üç aracı tanımlanır&#46; İş akışı, bir zincir oluşturmak için `add_edge` kullanılarak kurulur&#58; `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

Girdi, odanın metin açıklamasıdır&#46; Her aracı yanıtını bir sonraki aracıya aktarır&#46; Teklif aracısının yanıtı iş akışının çıktısıdır&#46;

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Uygulamasının Analizi

&#46;NET örneği, Python sürümünü yansıtır&#46; Üç aracı (`salesAgent`, `priceAgent`, `quoteAgent`) oluşturulur&#46; Bunları sıralı olarak `WorkflowBuilder` birbirine bağlar&#46;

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

Kullanıcının mesajı hem görsel verisi (bayt olarak) hem de metin istemiyle oluşturulur&#46; İş akışını başlatan `InProcessExecution.RunStreamingAsync` yöntemidir; son çıktı akıştan alınır&#46;

### Örnek 3&#58; Eşzamanlı İş Akışı

Bu örüntü, zamandan tasarruf etmek için görevlerin eşzamanlı yürütülebildiği durumlarda kullanılır&#46; Birden çok aracıya &#34;dağıtma&#34; ve sonuçları bir araya getirme adımlarını içerir&#46;

#### Senaryo Hakkında

Bir kullanıcı Seattle&#39;a seyahat planlamayı ister&#46;

1.  **Dağıtıcı (Dallara Dağıtma)**: Kullanıcının isteği aynı anda iki aracıya gönderilir&#46;
2.  **Araştırmacı Aracısı**: Aralık ayında Seattle&#39;a yapılacak bir seyahat için gezilecek yerleri, hava durumunu ve önemli noktaları araştırır&#46;
3.  **Planlayıcı Aracısı**: Ayrıntılı, gün gün bir seyahat programı bağımsız olarak oluşturur&#46;
4.  **Toplayıcı (Dalları Birleştirme)**: Hem araştırmacının hem de planlayıcının çıktıları toplanır ve nihai sonuç olarak birlikte sunulur&#46;

*Araştırmacı ve Planlayıcının eşzamanlı iş akışının diyagramı.*

#### Python Uygulamasının Analizi

Not defteri bir `InputDispatcher` yürütücüsü kullanarak aynı isteği her iki aracıya da gönderir&#46; `WorkflowBuilder` daha sonra bu mesajı dallara dağıtır ve her iki aracı da çıktı yürütücüsü olarak belirler&#58;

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

Her iki aracı da özgün isteği birbirinden bağımsız olarak alır&#46; Planlayıcı bu istekten bir seyahat programı oluşturur; bu grafikte araştırmacının yanıtını kullanamaz&#46; Her yanıtı bir etiketle belirtmek için iş akışının çıktı olaylarını akış olarak işleyin&#58; `event.executor_id`yanıtların tamamlanma sırası değişebilir, bu nedenle yanıtların konumuna anlam yüklemeyin&#46;

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Planlayıcının araştırma bulgularını kullanması gerekiyorsa dallara dağıtma yerine sıralı bir kenar kullanın&#58;

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Sıralı grafik, planlayıcı çalışmadan önce araştırmacının çıktısını planlayıcıya aktarır&#46; Bu örüntü için [sıralı iş akışı örneğine](#case-2-multi-step-sequential-workflow) bakın&#46;

#### .NET (C\#) Uygulamasının Analizi

&#46;NET&#39;te bu örüntü daha açık bir tanım gerektirir&#46; Dallara dağıtma ve dalları birleştirme mantığını işlemek için özel yürütücüler (`ConcurrentStartExecutor` ve `ConcurrentAggregationExecutor`) oluşturulur&#46;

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

Ardından `WorkflowBuilder` özel yürütücüleri ve aracıları içeren grafiği oluşturmak için `AddFanOutEdge` ve `AddFanInBarrierEdge` kullanır&#46;

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Örnek 4&#58; Koşullu İş Akışı

Koşullu iş akışları dallanma mantığını devreye sokarak sistemin ara sonuçlara bağlı olarak farklı yollar izlemesini sağlar&#46;

#### Senaryo Hakkında

Bu iş akışı, teknik bir eğitimin oluşturulmasını ve yayımlanmasını otomatikleştirir&#46;

1.  **Teknik Tanıtım Aracısı**: Verilen bir ana hat ve URL&#39;lere dayanarak eğitimin taslağını yazar&#46;
2.  **İçerik İnceleme Aracısı**: Taslağı inceler&#46; Kelime sayısının 200 kelimeyi aşıp aşmadığını denetler&#46;
3.  **Koşullu Dal**:
      * **Onaylanırsa (`Yes`)**: İş akışı şu adıma geçer&#58; `Publisher-Agent`.
      * **Reddedilirse (`No`)**: İş akışı durur ve ret gerekçesini çıktı olarak verir&#46;
4.  **Yayımlama Aracısı**: Taslak onaylanırsa bu aracı içeriği bir Markdown dosyasına kaydeder&#46;

#### Python Uygulamasının Analizi

Bu örnek, koşullu mantığı uygulamak için özel bir işlev olan `select_targets`kullanır&#46; Bu işlev `add_multi_selection_edge_group` öğesine aktarılır ve iş akışını `review_result` inceleme aracısının çıktısındaki alanına göre yönlendirir&#46;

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
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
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

Şu türden özel yürütücüler&#58; `to_reviewer_result` aracıların JSON çıktısını ayrıştırmak ve seçim işlevinin inceleyebileceği güçlü türlere sahip nesnelere dönüştürmek için kullanılır&#46;

#### .NET (C\#) Uygulamasının Analizi

&#46;NET&#39;te taslak hazırlayan aracı, projenin Bing Search ile Temellendirme bağlantısını kullanır&#46; İnceleme aracısının yapılandırılmış yanıtı bir `ReviewResult`olur; türlenmiş kenar koşulları Kod Yorumlayıcısı yayımlayıcısını veya düzeltme bildirimini seçer&#46;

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

Yalnızca `Yes` şu adıma ulaşır&#58; `publishExecutor`; `No` düzeltme için gerekçeyi ve taslağı geri gönderir&#46; İnceleme yürütücüsü diğer tüm değerleri reddeder&#46;

## Sonuç

Microsoft Agent Framework Workflow, karmaşık çok aracılı sistemleri düzenlemek için sağlam ve esnek bir temel sunar&#46; Geliştiriciler, grafik tabanlı mimarisinden ve temel bileşenlerinden yararlanarak hem Python&#39;da hem de &#46;NET&#39;te gelişmiş iş akışları tasarlayıp uygulayabilir&#46; Uygulamanız ister basit sıralı işlemeyi, ister paralel yürütmeyi, ister dinamik koşullu mantığı gerektirsin, çerçeve güçlü, ölçeklenebilir ve tür güvenli yapay zekâ destekli çözümler oluşturmanız için gerekli araçları sağlar&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->