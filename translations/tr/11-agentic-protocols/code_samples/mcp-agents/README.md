# MCP ile Ajanlar Arası İletişim Sistemleri Oluşturma

> Bu örnek; Streamable HTTP, ilerleme güncellemeleri, insan girdisi alma ve bellek içi olay deposunu göstermek için MCP Python SDK 2.3.0'ı kullanır. İşlem yeniden başlatıldığında istemci oturumlarını kalıcı olarak saklamaz. Sunucu tarafından başlatılan örnekleme kullanılmaz; sunucunun model tarafından oluşturulan içeriğe ihtiyacı olduğunda doğrudan bir model sağlayıcısına bağlanın.

MCP, ana makinelerin araçlara ve verilere bağlanması için standart bir yol sunar. Bu örnek, Streamable HTTP, ilerleme bildirimleri ve girdi alma için güncel SDK kalıplarına odaklanır. Agent Framework'ün güncel entegrasyon yönergeleri için [MCP SDK 2.x geçiş kılavuzuna](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x) bakın.

Bağımsız istemci, protokol düzeyindeki ilerleme ve girdi alma geri çağrılarını doğrudan göstermek için `ClientSession` kullanır. Bu, düşük seviyeli bir oturumu Agent Framework MCP aracına enjekte etmekten farklıdır; framework tarafından yönetilen MCP araçlarında, geçiş kılavuzunda açıklanan üst düzey `mcp.Client` yaşam döngüsünü kullanın.

## Ajan/Araç Yanılgısı

Daha fazla geliştirici, ajan benzeri davranışlara sahip araçları (uzun süre çalışabilen, yürütme sırasında ek girdi gerektirebilen vb.) keşfettikçe, MCP'nin uygun olmadığına dair yaygın bir yanılgı ortaya çıkıyor; bunun başlıca nedeni, araçlara ilişkin ilk örneklerin basit istek-yanıt kalıplarına odaklanmış olmasıdır.

Ana makine ve sunucu ilgili protokol özelliklerini uyguladığında MCP araçları uzun süre çalışan ajan davranışlarını destekleyebilir:

- **Akış ve Kısmi Sonuçlar**: Yürütme sırasında gerçek zamanlı ilerleme güncellemeleri
- **Olayların yeniden oynatılması**: Sunucu, desteklenen yeniden bağlanma akışları için bir olay deposu sağlayabilir; bu örnekteki depo bellek içidir ve kalıcı değildir.
- **Kalıcılık**: Kalıcı kaynaklar, kalıcı depolama ile desteklendiğinde görev durumunu sunucu yeniden başlatmaları arasında saklayabilir.
- **Çok turlu etkileşim**: Girdi alma, sunucunun insandan girdi istemesini sağlar. Model tarafından oluşturulan içerik için sunucu tarafından yeni örnekleme entegrasyonları başlatmak yerine doğrudan bir sağlayıcıyı çağırın.

Bu özellikler, tümü MCP protokolü üzerinde dağıtılan karmaşık ajan ve çok ajanlı uygulamaları mümkün kılmak için bir arada kullanılabilir.

Referans olması açısından, MCP sunucusunda kullanılabilen bir "aracı" araç olarak adlandıracağız. Bu, MCP sunucusuyla oturum kuran ve ajanı çağırabilen bir MCP istemcisi uygulayan bir ana makine uygulamasının varlığını gerektirir.

## Bir MCP Aracını "Ajan Benzeri" Yapan Nedir?

Uygulamaya geçmeden önce, uzun süre çalışan ajanları desteklemek için hangi altyapı özelliklerinin gerektiğini belirleyelim.

> Bir ajanı, uzun süreler boyunca özerk biçimde çalışabilen ve gerçek zamanlı geri bildirimlere göre birden fazla etkileşim veya ayarlama gerektirebilecek karmaşık görevleri yerine getirebilen bir varlık olarak tanımlayacağız.

### 1. Akış ve Kısmi Sonuçlar

Geleneksel istek-yanıt kalıpları uzun süre çalışan görevlerde işe yaramaz. Ajanların şunları sunması gerekir:

- Gerçek zamanlı ilerleme güncellemeleri
- Ara sonuçlar

**MCP Desteği**: Kaynak güncelleme bildirimleri kısmi sonuçların akışını sağlar; ancak bunun için JSON-RPC'nin 1:1 istek/yanıt modeliyle çakışmaları önleyecek dikkatli bir tasarım gerekir.

| Özellik                    | Kullanım Alanı                                                                                                                                                                       | MCP Desteği                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Gerçek Zamanlı İlerleme Güncellemeleri | Kullanıcı bir kod tabanı geçişi görevi ister. Ajan ilerlemeyi akış halinde iletir: "10% - Bağımlılıklar analiz ediliyor... 25% - TypeScript dosyaları dönüştürülüyor... 50% - İçeri aktarmalar güncelleniyor..."          | ✅ İlerleme bildirimleri                                                                  |
| Kısmi Sonuçlar            | "Bir kitap oluştur" görevi kısmi sonuçları akış halinde iletir; ör. 1) Hikâye akışı taslağı, 2) Bölüm listesi, 3) Tamamlanan her bölüm. Ana makine her aşamada inceleme yapabilir, iptal edebilir veya yönlendirebilir. | ✅ Bildirimler kısmi sonuçları içerecek şekilde "genişletilebilir"; PR 383 ve 776'daki önerilere bakın |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 1:</strong> Bu diyagram, MCP ajanının uzun süre çalışan bir görev sırasında gerçek zamanlı ilerleme güncellemelerini ve kısmi sonuçları ana makine uygulamasına akış halinde ileterek kullanıcının yürütmeyi gerçek zamanlı izlemesini nasıl sağladığını gösterir.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### 2. Yeniden Başlatılabilirlik

Ajanlar ağ kesintilerini sorunsuz biçimde karşılamalıdır:

- İstemci bağlantısı kesildikten sonra yeniden bağlanma
- Kaldıkları yerden devam etme (mesajların yeniden teslimi)

**MCP Desteği**: Streamable HTTP, sunucunun bir olay deposu sağlaması halinde saklanan olayları yeniden oynatabilir. Bu depodaki `SimpleEventStore` bellek içidir; dolayısıyla sunucu durduğunda içeriği kaybolur. Buradaki SDK 2.x istemci örnekleri etkin bağlantıları kapsar; istemci oturum kimliklerini kalıcı olarak saklamaz veya yeniden başlatmanın ardından istemci sürecini devam ettirmez.

| Özellik      | Kullanım Alanı                                                                                                                                                   | MCP Desteği                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Olayların yeniden oynatılması | İstemci, sunucu hâlâ çalışırken yeniden bağlanır ve saklanan bir olay kimliğinden sonraki olayları ister. | ✅ Olay deposu yapılandırıldığında Streamable HTTP olayları yeniden oynatabilir; bu örnekte bellek içi depolama kullanılır. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 2:</strong> Bu diyagram, sunucu tarafındaki olayları yeniden oynatma kalıbını gösterir. Örneğin bellek içi deposu sunucu yeniden başlatıldığında korunmaz ve istemcisi oturum durumunu kalıcı olarak saklamaz.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### 3. Kalıcılık

Uzun süre çalışan ajanların kalıcı duruma ihtiyacı vardır:

- Sonuçlar sunucu yeniden başlatmalarından etkilenmez
- Durum harici bir kanaldan alınabilir
- Oturumlar arasında ilerleme takibi yapılabilir

**MCP Desteği**: MCP artık araç çağrıları için bir Kaynak bağlantısı dönüş türünü destekliyor. Günümüzde olası bir kalıp, bir kaynak oluşturan ve hemen bir kaynak bağlantısı döndüren bir araç tasarlamaktır. Araç, arka planda görevi işlemeye devam edip kaynağı güncelleyebilir. İstemci de sunucunun sağladığı kaynak güncellemelerine bağlı olarak kısmi veya tam sonuçları almak için kaynağın durumunu sorgulamayı ya da güncelleme bildirimlerine abone olmayı seçebilir.

Buradaki bir sınırlama, kaynakları sorgulamanın veya güncellemelere abone olmanın kaynak tüketebilmesi ve bunun büyük ölçekte sonuçlar doğurabilmesidir. Sunucunun güncellemeleri istemci/ana makine uygulamasına bildirmek için çağırabileceği web kancaları veya tetikleyiciler ekleme olasılığını araştıran açık bir topluluk önerisi (#992 dâhil) bulunmaktadır.

| Özellik    | Kullanım Alanı                                                                                                                                        | MCP Desteği                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Kalıcılık | Veri geçişi görevi sırasında sunucu çöker. Sonuçlar ve ilerleme yeniden başlatma sonrasında korunur; istemci durumu denetleyebilir ve kalıcı kaynaktan devam edebilir. | ✅ Kalıcı depolama ve durum bildirimleriyle kaynak bağlantıları |

Günümüzde yaygın bir kalıp, bir kaynak oluşturan ve hemen bir kaynak bağlantısı döndüren bir araç tasarlamaktır. Araç, görevi arka planda işleyebilir, ilerleme güncellemeleri sağlayan veya kısmi sonuçları içeren kaynak bildirimleri gönderebilir ve gerektiğinde kaynaktaki içeriği güncelleyebilir.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 3:</strong> Bu diyagram, MCP ajanlarının uzun süre çalışan görevlerin sunucu yeniden başlatmalarından etkilenmemesini sağlamak için kalıcı kaynakları ve durum bildirimlerini nasıl kullandığını gösterir; böylece istemciler arızalardan sonra bile ilerlemeyi denetleyebilir ve sonuçları alabilir.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### 4. Çok Turlu Etkileşimler

Ajanların yürütme sırasında genellikle ek girdiye ihtiyacı olur:

- İnsandan açıklama veya onay
- Karmaşık kararlar için yapay zekâ desteği
- Dinamik parametre ayarlaması

**MCP Desteği**: Girdi alma, insandan girdi alınmasını sağlar. Agent Framework geçiş kılavuzu, sunucu tarafından başlatılan yeni örnekleme entegrasyonlarını kullanımdan kaldırır; yapay zekâ tarafından oluşturulan içeriğe ihtiyaç duyulduğunda sunucudan doğrudan model sağlayıcısını çağırın.

| Özellik                 | Kullanım Alanı                                                                                                                                     | MCP Desteği                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Çok Turlu Etkileşimler | Seyahat rezervasyonu ajanı, rezervasyon işlemini tamamlamadan önce kullanıcıdan fiyat onayı ister. | ✅ İnsan girdisi için girdi alma |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 4:</strong> Bu diyagram, bir MCP sunucusunun yürütme sırasında insandan nasıl girdi isteyebileceğini gösterir; model çağrıları uygulamanın/sağlayıcının sorumluluğunda kalır.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## MCP Üzerinde Uzun Süre Çalışan Ajanları Uygulama - Koda Genel Bakış

Bu örnek, Streamable HTTP ile MCP Python SDK 2.3.0'ı kullanır. İlerleme bildirimlerini ve girdi almayı gösterir; sunucuda ayrıca olayların yeniden oynatılmasını göstermek için bellek içi bir olay deposu bulunur. Etkileşimli istemci oturum kimliklerini kalıcı olarak saklamaz veya bir işlemin yeniden başlatılmasının ardından devam etmez.

Özellikle, iki temel ajan aracı içeren bir sunucu uyguluyoruz:

- **Seyahat Ajanı** - Girdi alma yoluyla fiyat onayı içeren bir seyahat rezervasyonu hizmetini simüle eder
- **Araştırma Ajanı** - Bir araştırma iş akışını simüle eder ve kaynakları veya bir modeli sorgulamadığını bildirir

Her iki araç da ilerleme güncellemelerini gösterir. Seyahat aracı ayrıca girdi alma yoluyla insandan onay ister. Araştırma aracı, sunucu tarafından başlatılan örneklemeyi özellikle kullanmaz; üretim sunucuları doğrudan model sağlayıcılarını çağırmalıdır.

### Temel Uygulama Kavramları

Aşağıdaki bölümlerde her özelliğe yönelik sunucu tarafı ajan uygulaması ve istemci tarafı ana makine işleme mantığı gösterilmektedir:

#### Akış ve İlerleme Güncellemeleri - Gerçek Zamanlı Görev Durumu

Akış, ajanların uzun süre çalışan görevler sırasında gerçek zamanlı ilerleme güncellemeleri sağlamasına olanak tanıyarak kullanıcıları görev durumu ve ara sonuçlar hakkında bilgilendirir.

**Sunucu Uygulaması (ajan ilerleme bildirimleri gönderir):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**İstemci Uygulaması (ana makine ilerleme güncellemelerini alır):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Girdi Alma - Kullanıcı Girdisi İsteme

Girdi alma, ajanların yürütme sırasında kullanıcıdan girdi istemesini sağlar. Uzun süre çalışan görevlerde onaylar, açıklamalar veya izinler için bu özellik gereklidir.

**Sunucu Uygulaması (ajan onay ister):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**İstemci Uygulaması (ana makine girdi alma geri çağrısını sağlar):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### Model çağrıları

Bu örnekteki araştırma aracı bir protokol demosudur, bir yapay zekâ araştırmacısı değildir: ilerlemeyi simüle eder ve kaynakları veya bir modeli sorgulamadığını açıkça bildirir. Bir sunucu model tarafından oluşturulan içeriğe ihtiyaç duyduğunda yapılandırılmış sağlayıcısını doğrudan çağırmalıdır. Güncel Agent Framework geçiş kılavuzu, sunucu tarafından başlatılan yeni MCP örnekleme entegrasyonlarını kullanımdan kaldırır.

#### Olay deposuyla olayları yeniden oynatma

Sunucu, taşımanın saklanan olayları yeniden oynatabilmesi için `EventStore` öğesini `MCPServer.streamable_http_app` öğesine iletir. `SimpleEventStore` bellek içidir ve yalnızca sunucu işlemi sürdüğü müddetçe saklanır. Bu örnekteki SDK 2.x istemcileri oturum kimliklerini kalıcı olarak saklamaz veya istemci işlemi yeniden başlatıldıktan sonra devam etmez.

**Olay Deposu Uygulaması (sunucu oturum durumunu tutar):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

Ana makine uygulaması, gerekli taşıma durumunu koruduğunda yeniden bağlanıp olayların yeniden oynatılmasını isteyebilir. Bu örnek, istemci tarafında durum kalıcılığını bilerek uygulamaz; üretim uygulamaları eski bir belirteç dosyası kalıbını kopyalamak yerine güncel SDK yaşam döngüsünü ve kalıcı bir görev deposunu kullanmalıdır.

### Kod Organizasyonu

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 5:</strong> MCP tabanlı ajan sistemi mimarisi
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**Temel Dosyalar:**

- **`server/server.py`** - Seyahat onayı, simüle edilmiş araştırma, ilerleme güncellemeleri ve isteğe bağlı olay depolama özelliklerine sahip MCP sunucusu
- **`client/client.py`** - Güncel Streamable HTTP, ilerleme ve girdi alma API'lerini kullanan etkileşimli MCP SDK 2.x istemcisi
- **`client/long_running_client.py`** - Etkileşimsiz ilerleme bildirimi demosu
- **`server/event_store.py`** - Bellek içi ve SQLite olay deposu uygulamaları

## MCP Üzerinde Çok Ajanlı İletişime Genişletme

Yukarıdaki uygulama, ana makine uygulamasının zekâsı ve kapsamı geliştirilerek çok ajanlı sistemlere genişletilebilir:

- **Akıllı Görev Ayrıştırma**: Ana makine karmaşık kullanıcı isteklerini analiz eder ve bunları farklı uzman ajanlara yönelik alt görevlere böler
- **Çok Sunuculu Koordinasyon**: Ana makine, her biri farklı ajan yetenekleri sunan birden çok MCP sunucusuyla bağlantıları sürdürür
- **Görev Durumu Yönetimi**: Ana makine, bağımlılıkları ve sıralamayı yöneterek birden çok eşzamanlı ajan görevindeki ilerlemeyi izler
- **Dayanıklılık ve Yeniden Denemeler**: Ana makine arızaları yönetir, yeniden deneme mantığını uygular ve ajanlar kullanılamaz olduğunda görevleri başka yöne yönlendirir
- **Sonuçların Sentezlenmesi**: Ana makine birden çok ajanın çıktılarını tutarlı nihai sonuçlar halinde birleştirir

Ana makine basit bir istemciden akıllı bir düzenleyiciye dönüşür; aynı MCP protokol temelini korurken dağıtık ajan yeteneklerini koordine eder.

## Sonuç

MCP araçları, ana makinenin model sağlayıcısına ilişkin sorumluluklarını üstlenmeden ilerlemeyi gösterebilir ve kullanıcı girdisi isteyebilir. İstemci/sunucu durumunu açıkça tanımlayın ve bir görevin işlem yeniden başlatmalarından etkilenmemesi gerektiğinde kalıcı depolama kullanın.

## Başlarken

Kendi agent2agent sisteminizi oluşturmaya hazır mısınız? Şu adımları izleyin:

### 1. Demoyu Çalıştırın

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Etkileşimli modda kullanılabilen komutlar:**

- `travel_agent` - Girdi alma yoluyla fiyat onayı alarak seyahat rezervasyonu yapın
- `research_agent` - Bir araştırma iş akışını simüle edin (hiçbir kaynak veya model sorgulanmaz)
- `list` - Kullanılabilir tüm araçları gösterin
- `help` - Ayrıntılı komut yardımını gösterin
- `quit` - İstemciden çıkın

Kısa ilerleme demosunu başka bir terminalde şu komutla çalıştırın:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Sunucu durduğunda bellek içi olay deposu kaybolur. Bu örnek, bir işlem yeniden başlatıldıktan sonra istemciyi devam ettirmez.

### 2. Keşfedin ve Genişletin

- **Örnekleri keşfedin**: Bu [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents) örneğine göz atın
- **Topluluğa katılın**: GitHub'daki MCP tartışmalarına katılın
- **Deneyin**: Basit bir araçla başlayıp ilerleme bildirimleri, girdi alma ve çok ajanlı koordinasyon ekleyin

Bu, MCP'nin araç tabanlı basitliği korurken akıllı aracı davranışlarını nasıl mümkün kıldığını gösterir.

Genel olarak MCP protokolü belirtimi hızla gelişiyor; okuyucunun en güncel güncellemeler için resmî dokümantasyon web sitesini incelemesi önerilir - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->