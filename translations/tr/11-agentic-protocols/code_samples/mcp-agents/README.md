# MCP ile Aracıdan Aracıya İletişim Sistemleri Oluşturma

> Bu örnekte Streamable HTTP, ilerleme güncellemeleri, insan girdisi isteme ve bellek içi bir olay deposu gösterilmek için MCP Python SDK 2.3.0 kullanılır. İstemci oturumları işlem yeniden başlatıldığında kalıcı olmaz. Sunucu tarafından başlatılan örnekleme kullanılmaz; sunucunun model tarafından oluşturulan içeriğe ihtiyacı olduğunda doğrudan bir model sağlayıcısına bağlanın.

MCP, ana bilgisayarların araçlara ve verilere bağlanması için standart bir yol sunar. Bu örnek, Streamable HTTP, ilerleme bildirimleri ve insan girdisi isteme için güncel SDK kalıplarına odaklanır. Agent Framework ile entegrasyon hakkında güncel yönergeler için [MCP SDK 2.x geçiş kılavuzuna](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Bağımsız istemci, `ClientSession` protokol düzeyindeki ilerleme ve insan girdisi isteme geri çağrılarını doğrudan göstermek için kullanır. Bu, düşük düzeyli bir oturumu Agent Framework MCP aracına enjekte etmekten ayrıdır; çerçeve tarafından yönetilen MCP araçları için geçiş kılavuzunda açıklanan üst düzey `mcp.Client` yaşam döngüsünü kullanın.

## Aracı ve/Araç Yanılgısı

Daha fazla geliştirici aracı davranışları olan araçları keşfettikçe (uzun süre çalışabilir, yürütme sırasında ek girdi gerektirebilir vb.), MCP'nin uygun olmadığına dair yaygın bir yanılgı, esas olarak araç ilkel öğesine ilişkin ilk örneklerin basit istek-yanıt kalıplarına odaklanmasından kaynaklanır.

Ana bilgisayar ve sunucu ilgili protokol özelliklerini uyguladığında MCP araçları uzun süre çalışan aracı davranışlarını destekleyebilir:

- **Akış ve Kısmi Sonuçlar**: Yürütme sırasında gerçek zamanlı ilerleme güncellemeleri
- **Olayların yeniden oynatılması**: Sunucu, desteklenen yeniden bağlanma akışları için bir olay deposu sağlayabilir; bu örneğin deposu bellek içindedir ve kalıcı değildir.
- **Kalıcılık**: Kalıcı kaynaklar, kalıcı depolamayla desteklendiğinde görev durumunu sunucu yeniden başlatmaları boyunca saklayabilir.
- **Çok turlu etkileşim**: İnsan girdisi isteme, sunucunun insandan girdi istemesini sağlar. Model tarafından oluşturulan içerik için sunucu tarafından başlatılan yeni örnekleme entegrasyonları başlatmak yerine doğrudan bir sağlayıcıyı çağırın.

Bu özellikler, tümü MCP protokolünde dağıtılan karmaşık aracı ve çok aracılı uygulamalar oluşturmak için bir araya getirilebilir.

Referans olması için aracıyı, MCP sunucusunda kullanılabilen bir "araç" olarak adlandıracağız. Bu, MCP sunucusuyla oturum kuran ve aracıyı çağırabilen bir MCP istemcisi uygulayan bir ana bilgisayar uygulamasının varlığını gerektirir.

## Bir MCP Aracını "Aracı" Kılan Nedir?

Uygulamaya geçmeden önce, uzun süre çalışan aracıları desteklemek için gereken altyapı özelliklerini belirleyelim.

> Aracıyı, uzun süreler boyunca özerk biçimde çalışabilen ve birden fazla etkileşim ya da gerçek zamanlı geri bildirime dayalı ayarlamalar gerektirebilecek karmaşık görevleri yerine getirebilen bir varlık olarak tanımlayacağız.

### 1. Akış ve Kısmi Sonuçlar

Geleneksel istek-yanıt kalıpları uzun süre çalışan görevler için uygun değildir. Aracıların şunları sağlaması gerekir:

- Gerçek zamanlı ilerleme güncellemeleri
- Ara sonuçlar

**MCP Desteği**: Kaynak güncelleme bildirimleri kısmi sonuçların akışını sağlar; ancak bu, JSON-RPC'nin 1:1 istek-yanıt/modeliyle çakışmaları önlemek için dikkatli tasarım gerektirir.

| Özellik                    | Kullanım Alanı                                                                                                                                                                       | MCP Desteği                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Gerçek Zamanlı İlerleme Güncellemeleri | Kullanıcı bir kod tabanı geçişi görevi ister. Aracı ilerlemeyi akış olarak iletir: "%10 - Bağımlılıklar analiz ediliyor... %25 - TypeScript dosyaları dönüştürülüyor... %50 - İçeri aktarmalar güncelleniyor..."          | ✅ İlerleme bildirimleri                                                                  |
| Kısmi Sonuçlar            | "Bir kitap oluştur" görevi kısmi sonuçları akış olarak iletir; ör. 1) Hikâye örgüsünün taslağı, 2) Bölüm listesi, 3) Tamamlanan her bölüm. Ana bilgisayar, herhangi bir aşamada inceleyebilir, iptal edebilir veya yönlendirebilir. | ✅ Bildirimler, kısmi sonuçları içerecek şekilde "genişletilebilir"; PR 383 ve 776'daki önerilere bakın |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 1:</strong> Bu diyagram, uzun süre çalışan bir görev sırasında MCP aracısının gerçek zamanlı ilerleme güncellemelerini ve kısmi sonuçları ana bilgisayar uygulamasına nasıl aktardığını göstererek kullanıcının yürütmeyi gerçek zamanlı olarak izlemesini sağlar.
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

### 2. Devam Ettirilebilirlik

Aracılar ağ kesintilerini sorunsuz biçimde yönetebilmelidir:

- Yeniden bağlanma (istemcinin) bağlantısı kesildikten sonra
- Kaldıkları yerden devam etme (iletilerin yeniden teslimi)

**MCP Desteği**: Sunucu bir olay deposu sağladığında Streamable HTTP, depolanan olayları yeniden oynatabilir. Bu depodaki `SimpleEventStore` veriler bellek içindedir; dolayısıyla sunucu durduğunda kaybolur. Buradaki SDK 2.x istemci örnekleri etkin bağlantıları kapsar; istemci oturum kimliklerini kalıcı olarak saklamaz veya yeniden başlatma sonrasında istemci işlemini devam ettirmez.

| Özellik      | Kullanım Alanı                                                                                                                                                   | MCP Desteği                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Olayların yeniden oynatılması | İstemci, sunucu hâlâ çalışırken yeniden bağlanır ve depolanan bir olay kimliğinden sonraki olayları ister. | ✅ Olay deposu yapılandırıldığında Streamable HTTP olayları yeniden oynatabilir; bu örnek bellek içi depolama kullanır. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 2:</strong> Bu diyagram sunucu tarafındaki olayları yeniden oynatma kalıbını gösterir. Örneğin bellek içi deposu sunucu yeniden başlatıldığında korunmaz ve istemcisi oturum durumunu kalıcı olarak saklamaz.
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

Uzun süre çalışan aracıların kalıcı duruma ihtiyacı vardır:

- Sonuçlar sunucu yeniden başlatmalarından sonra da korunur
- Durum, ayrı bir kanaldan alınabilir
- Oturumlar arasında ilerleme takibi

**MCP Desteği**: MCP artık araç çağrıları için Kaynak bağlantısı dönüş türünü destekliyor. Günümüzde olası bir kalıp, kaynak oluşturan ve hemen bir kaynak bağlantısı döndüren araç tasarlamaktır. Araç arka planda görevi ele almaya devam edebilir ve kaynağı güncelleyebilir. Buna karşılık istemci, sunucunun sağladığı kaynak güncellemelerine (göre bu kaynağın durumunu yoklamayı) veya güncelleme bildirimleri için kaynağa abone olmayı seçebilir.

Buradaki bir sınırlama, kaynakları yoklamanın veya güncellemelere abone olmanın kaynak tüketebilmesi ve bunun ölçek büyüdükçe sonuçlarının olmasıdır. Toplulukta, sunucunun istemciyi bilgilendirmek için çağırabileceği web kancalarını veya tetikleyicileri (de içeren #992) bir öneri açık durumdadır; bu öneri, güncellemeleri bildirme olasılığını araştırıyor/ana bilgisayar uygulamasına.

| Özellik    | Kullanım Alanı                                                                                                                                        | MCP Desteği                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Kalıcılık | Veri geçişi görevi sırasında sunucu çöker. Sonuçlar ve ilerleme yeniden başlatma sonrasında korunur; istemci durumu kontrol edip kalıcı kaynaktan devam edebilir. | ✅ Kalıcı depolama ve durum bildirimleriyle kaynak bağlantıları |

Günümüzde yaygın bir kalıp, kaynak oluşturan ve hemen bir kaynak bağlantısı döndüren araç tasarlamaktır. Araç görevi arka planda ele alabilir, ilerleme güncellemeleri işlevi gören veya kısmi sonuçlar içeren kaynak bildirimleri gönderebilir ve gerektiğinde kaynaktaki içeriği güncelleyebilir.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 3:</strong> Bu diyagram, MCP aracılarının uzun süre çalışan görevlerin sunucu yeniden başlatmalarından sonra da sürmesini sağlamak için kalıcı kaynakları ve durum bildirimlerini nasıl kullandığını gösterir; böylece istemciler arızalardan sonra bile ilerlemeyi kontrol edebilir ve sonuçları alabilir.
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

Aracıların yürütme sırasında sıklıkla ek girdiye ihtiyacı olur:

- İnsandan açıklama veya onay alma
- Karmaşık kararlar için yapay zekâ desteği
- Parametreleri dinamik olarak ayarlama

**MCP Desteği**: İnsan girdisi isteme, insandan girdi alınmasını sağlar. Agent Framework geçiş kılavuzu, sunucu tarafından başlatılan yeni örnekleme entegrasyonlarının kullanımını önermez; yapay zekâ tarafından oluşturulan içerik gerektiğinde sunucudan doğrudan model sağlayıcısını çağırın.

| Özellik                 | Kullanım Alanı                                                                                                                                     | MCP Desteği                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Çok Turlu Etkileşimler | Seyahat rezervasyonu aracısı, rezervasyon işlemini tamamlamadan önce kullanıcıdan fiyatı onaylamasını ister. | ✅ İnsan girdisi için insan girdisi isteme |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 4:</strong> Bu diyagram, MCP sunucusunun yürütme sırasında insandan nasıl girdi isteyebileceğini gösterir; model çağrıları uygulamanın/sağlayıcısının sorumluluğunda kalır.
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

## MCP'de Uzun Süre Çalışan Aracıları Uygulama - Koda Genel Bakış

Bu örnekte Streamable HTTP ile MCP Python SDK 2.3.0 kullanılır. İlerleme bildirimleri ve insan girdisi isteme gösterilir; ayrıca sunucuda olayların yeniden oynatılmasını göstermek için bellek içi bir olay deposu bulunur. Etkileşimli istemci oturum kimliklerini kalıcı olarak saklamaz veya bir işlem yeniden başlatıldıktan sonra devam etmez.

Özellikle, iki temel aracı aracına sahip bir sunucu uyguluyoruz:

- **Seyahat Aracısı** - İnsan girdisi isteme yoluyla fiyat onayı alınan bir seyahat rezervasyonu hizmetini simüle eder
- **Araştırma Aracısı** - Bir araştırma iş akışını simüle eder ve kaynakları veya bir modeli sorgulamadığını bildirir

Her iki araç da ilerleme güncellemelerini gösterir. Seyahat aracı ayrıca insan girdisi isteme yoluyla insandan onay ister. Araştırma aracı, sunucu tarafından başlatılan örneklemeden özellikle kaçınır; üretim sunucuları doğrudan model sağlayıcılarını çağırmalıdır.

### Temel Uygulama Kavramları

Aşağıdaki bölümlerde her özellik için sunucu tarafındaki aracı uygulaması ve istemci tarafındaki ana bilgisayar işlemleri gösterilir:

#### Akış ve İlerleme Güncellemeleri - Gerçek Zamanlı Görev Durumu

Akış, aracıların uzun süre çalışan görevler sırasında gerçek zamanlı ilerleme güncellemeleri sağlamasını mümkün kılar; böylece kullanıcılar görev durumundan ve ara sonuçlardan haberdar olur.

**Sunucu Uygulaması (aracı ilerleme bildirimleri gönderir):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**İstemci Uygulaması (ana bilgisayar ilerleme güncellemelerini alır):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### İnsan Girdisi İsteme - Kullanıcıdan Girdi İsteme

İnsan girdisi isteme, aracıların yürütme sırasında kullanıcıdan girdi istemesini sağlar. Bu, uzun süre çalışan görevler sırasında onaylar, açıklamalar veya izinler almak için gereklidir.

**Sunucu Uygulaması (aracı onay ister):**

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

**İstemci Uygulaması (ana bilgisayar insan girdisi isteme geri çağrısı sağlar):**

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

Bu örnekteki araştırma aracı, yapay zekâ araştırmacısı değil, bir protokol demosudur: ilerlemeyi simüle eder ve kaynakları veya bir modeli sorgulamadığını açıkça bildirir. Sunucunun model tarafından oluşturulan içeriğe ihtiyacı olduğunda yapılandırılmış sağlayıcısını doğrudan çağırın. Güncel Agent Framework geçiş kılavuzu, sunucu tarafından başlatılan yeni MCP örnekleme entegrasyonlarının kullanımını önermez.

#### Olay deposuyla olayları yeniden oynatma

Sunucu bir `EventStore` öğesini `MCPServer.streamable_http_app` öğesine aktarır; böylece aktarım katmanı depolanmış olayları yeniden oynatabilir. `SimpleEventStore` bellek içindedir ve yalnızca sunucu işlemi boyunca varlığını sürdürür. Bu örnekteki SDK 2.x istemcileri oturum kimliklerini kalıcı olarak saklamaz veya istemci işlemi yeniden başlatıldığında devam etmez.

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

Ana bilgisayar uygulaması, gerekli aktarım durumunu saklıyorsa yeniden bağlanıp olayların yeniden oynatılmasını isteyebilir. Bu örnek istemci tarafında durum kalıcılığını bilerek uygulamaz; üretim uygulamaları eski bir belirteç dosyası kalıbını kopyalamak yerine güncel SDK yaşam döngüsünü ve kalıcı bir görev deposunu kullanmalıdır.

### Kodun Düzeni

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Şekil 5:</strong> MCP tabanlı aracı sistemi mimarisi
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
- **`client/client.py`** - Güncel Streamable HTTP, ilerleme ve insan girdisi isteme API'lerini kullanan etkileşimli MCP SDK 2.x istemcisi
- **`client/long_running_client.py`** - Etkileşimsiz ilerleme bildirimi demosu
- **`server/event_store.py`** - Bellek içi ve SQLite olay deposu uygulamaları

## MCP'de Çok Aracılı İletişimi Genişletme

Yukarıdaki uygulama, ana bilgisayar uygulamasının zekâsını ve kapsamını geliştirerek çok aracılı sistemlere genişletilebilir:

- **Akıllı Görev Ayrıştırma**: Ana bilgisayar, karmaşık kullanıcı isteklerini analiz eder ve farklı uzmanlaşmış aracılara yönelik alt görevlere ayırır
- **Çok Sunuculu Koordinasyon**: Ana bilgisayar, her biri farklı aracı yetenekleri sunan birden fazla MCP sunucusuna bağlantıları yönetir
- **Görev Durumu Yönetimi**: Ana bilgisayar, bağımlılıkları ve sıralamayı yöneterek birden fazla eşzamanlı aracı görevinin ilerlemesini izler
- **Dayanıklılık ve Yeniden Denemeler**: Ana bilgisayar arızaları yönetir, yeniden deneme mantığı uygular ve aracılar kullanılamaz olduğunda görevleri yeniden yönlendirir
- **Sonuçları Birleştirme**: Ana bilgisayar, birden fazla aracının çıktılarını tutarlı nihai sonuçlar hâline getirir

Ana bilgisayar, basit bir istemciden akıllı bir düzenleyiciye dönüşür; aynı MCP protokolü temelini korurken dağıtık aracı yeteneklerini koordine eder.

## Sonuç

MCP araçları, ana bilgisayarın model sağlayıcısı sorumluluklarını üstlenmeden ilerleme bilgisi sunabilir ve kullanıcı girdisi isteyebilir. İstemci/ve sunucu durumunu açıkça belirtin; görevlerin işlem yeniden başlatmalarından sonra da sürmesi gerekiyorsa kalıcı depolama kullanın.

## Başlarken

Kendi aracıdan aracıya sisteminizi oluşturmaya hazır mısınız? Şu adımları izleyin:

### 1. Demoyu Çalıştırın

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Etkileşimli modda kullanılabilir komutlar:**

- `travel_agent` - İnsan girdisi isteme yoluyla fiyat onayı alarak seyahat rezervasyonu yapın
- `research_agent` - Bir araştırma iş akışını simüle edin (hiçbir kaynak veya model sorgulanmaz)
- `list` - Kullanılabilir tüm araçları gösterin
- `help` - Ayrıntılı komut yardımını gösterin
- `quit` - İstemciden çıkın

Kısa ilerleme demosunu başka bir terminalde şu komutla çalıştırın:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Sunucu durduğunda bellek içi olay deposu kaybolur. Örnek, işlem yeniden başlatıldıktan sonra istemciyi devam ettirmez.

### 2. Keşfedin ve Genişletin

- **Örnekleri keşfedin**: Şuna göz atın: [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Topluluğa katılın**: GitHub'daki MCP tartışmalarına katılın
- **Deneyin**: Basit bir araçla başlayıp ilerleme bildirimleri, insan girdisi isteme ve çok aracılı koordinasyon ekleyin

Bu, MCP'nin araç tabanlı sadeliği korurken akıllı ajan davranışlarını nasıl mümkün kıldığını gösterir.

Genel olarak, MCP protokol spesifikasyonu hızla gelişmektedir; okuyucunun en güncel güncellemeler için resmi dokümantasyon web sitesini incelemesi önerilir - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->