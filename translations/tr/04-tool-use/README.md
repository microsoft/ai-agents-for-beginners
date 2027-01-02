[![İyi Yapay Zekâ Ajanları Nasıl Tasarlanır](../../../translated_images/tr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Araç Kullanımı Tasarım Deseni

Araçlar ilgi çekicidir, çünkü yapay zekâ ajanlarının daha geniş bir yetenek yelpazesine sahip olmasını sağlar. Ajanın gerçekleştirebileceği sınırlı sayıda eylem olması yerine, bir araç ekleyerek ajanın artık çok çeşitli eylemleri gerçekleştirmesi mümkün olur. Bu bölümde, yapay zekâ ajanlarının hedeflerine ulaşmak için belirli araçları nasıl kullanabileceğini açıklayan Araç Kullanımı Tasarım Desenini inceleyeceğiz.

## Giriş

Bu derste şu soruları yanıtlamaya çalışacağız:

- Araç kullanımı tasarım deseni nedir?
- Hangi kullanım durumlarında uygulanabilir?
- Tasarım desenini uygulamak için gereken/öğeler yapı taşları nelerdir?
- Güvenilir yapay zekâ ajanları oluşturmak için Araç Kullanımı Tasarım Desenini kullanırken hangi özel noktalar göz önünde bulundurulmalıdır?

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Araç Kullanımı Tasarım Desenini ve amacını tanımlamak.
- Araç Kullanımı Tasarım Deseninin uygulanabileceği kullanım durumlarını belirlemek.
- Tasarım desenini uygulamak için gereken temel öğeleri anlamak.
- Bu tasarım desenini kullanan yapay zekâ ajanlarının güvenilirliğini sağlamak için dikkate alınması gerekenleri tanımak.

## Araç Kullanımı Tasarım Deseni nedir?

Bu **Araç Kullanımı Tasarım Deseni** LLM'lere belirli hedeflere ulaşmak için harici araçlarla etkileşim kurma olanağı sağlamaya odaklanır. Araçlar, bir ajanın eylemler gerçekleştirmek için çalıştırabileceği kodlardır. Bir araç, hesap makinesi gibi basit bir işlev veya hisse senedi fiyatı sorgulama ya da hava durumu tahmini gibi üçüncü taraf bir hizmete yapılan API çağrısı olabilir. Yapay zekâ ajanları bağlamında araçlar, ajanların şu isteklere yanıt olarak çalıştırması için tasarlanır: **model tarafından oluşturulan işlev çağrıları**.

## Hangi kullanım durumlarında uygulanabilir?

Yapay zekâ ajanları karmaşık görevleri tamamlamak, bilgi almak veya karar vermek için araçlardan yararlanabilir. Araç kullanımı tasarım deseni; veritabanları, web hizmetleri veya kod yorumlayıcıları gibi harici sistemlerle dinamik etkileşim gerektiren senaryolarda sıklıkla kullanılır. Bu özellik, aşağıdakiler de dâhil olmak üzere pek çok farklı kullanım durumu için yararlıdır:

- **Dinamik Bilgi Alma:** Ajanlar güncel verileri almak için harici API'leri veya veritabanlarını sorgulayabilir (ör. veri analizi için SQLite veritabanını sorgulama, hisse senedi fiyatlarını veya hava durumu bilgilerini alma).
- **Kod Yürütme ve Yorumlama:** Ajanlar matematik problemlerini çözmek, raporlar oluşturmak veya simülasyonlar gerçekleştirmek için kod ya da betikler çalıştırabilir.
- **İş Akışı Otomasyonu:** Görev zamanlayıcıları, e-posta hizmetleri veya veri işlem hatları gibi araçları entegre ederek yinelenen ya da çok adımlı iş akışlarını otomatikleştirme.
- **Müşteri Desteği:** Ajanlar, kullanıcı sorgularını çözümlemek için CRM sistemleriyle, bilet platformlarıyla veya bilgi tabanlarıyla etkileşime girebilir.
- **İçerik Oluşturma ve Düzenleme:** Ajanlar içerik oluşturma görevlerine yardımcı olmak için dil bilgisi denetleyicileri, metin özetleyiciler veya içerik güvenliği değerlendiricileri gibi araçlardan yararlanabilir.

## Araç kullanımı tasarım desenini uygulamak için gereken/öğeler yapı taşları nelerdir?

Bu yapı taşları, yapay zekâ ajanının çok çeşitli görevleri gerçekleştirmesini sağlar. Araç Kullanımı Tasarım Desenini uygulamak için gereken temel öğelere göz atalım:

- **İşlev/Araç Şemaları**: İşlev adı, amacı, gerekli parametreleri ve beklenen çıktıları dâhil olmak üzere kullanılabilir araçların ayrıntılı tanımları. Bu şemalar, LLM'nin hangi araçların kullanılabildiğini ve geçerli isteklerin nasıl oluşturulacağını anlamasını sağlar.

- **İşlev Yürütme Mantığı**: Kullanıcının amacına ve konuşma bağlamına göre araçların nasıl ve ne zaman çağrılacağını belirler. Buna, araç kullanımını dinamik olarak belirleyen planlayıcı modüller, yönlendirme mekanizmaları veya koşullu akışlar dâhil olabilir.

- **Mesaj İşleme Sistemi**: Kullanıcı girdileri, LLM yanıtları, araç çağrıları ve araç çıktıları arasındaki konuşma akışını yöneten bileşenler.

- **Araç Entegrasyonu Çerçevesi**: Ajanı basit işlevler veya karmaşık harici hizmetler olabilen çeşitli araçlara bağlayan altyapı.

- **Hata İşleme ve Doğrulama**: Araç yürütme hatalarını ele alan, parametreleri doğrulayan ve beklenmeyen yanıtları yöneten mekanizmalar.

- **Durum Yönetimi**: Birden çok tura yayılan etkileşimlerde tutarlılığı sağlamak için konuşma bağlamını, önceki araç etkileşimlerini ve kalıcı verileri izler.

Şimdi İşlev/Araç Çağırma konusuna daha ayrıntılı bakalım.
 
### İşlev/Araç Çağırma

İşlev çağırma, Büyük Dil Modellerinin (LLM'lerin) araçlarla etkileşim kurmasını sağlamanın başlıca yoludur. 'İşlev' ve 'Araç' terimlerinin birbirinin yerine kullanıldığını sıkça görürsünüz; çünkü 'işlevler', (yeniden kullanılabilir kod blokları) ajanların görevleri yerine getirmek için kullandığı 'araçlardır'. Bir işlevin kodunun çağrılabilmesi için LLM'nin kullanıcı isteğini işlev açıklamasıyla karşılaştırması gerekir. Bunun için kullanılabilir tüm işlevlerin açıklamalarını içeren bir şema LLM'ye gönderilir. LLM daha sonra görev için en uygun işlevi seçer ve işlevin adını ve bağımsız değişkenlerini döndürür. Seçilen işlev çağrılır; işlevin yanıtı LLM'ye geri gönderilir ve LLM bu bilgiyi kullanarak kullanıcının isteğini yanıtlar.

Geliştiricilerin ajanlar için işlev çağırmayı uygulaması için şunlar gerekir:

1. İşlev çağırmayı destekleyen bir LLM modeli
2. İşlev açıklamalarını içeren bir şema
3. Açıklanan her işlevin kodu

Örnek olarak bir şehirdeki geçerli saati bulmayı ele alalım:

1. **İşlev çağırmayı destekleyen bir LLM başlatın:**

    Tüm modeller işlev çağırmayı desteklemez; bu nedenle kullandığınız LLM'nin bunu desteklediğini kontrol etmeniz önemlidir.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> işlev çağırmayı destekler. Azure OpenAI üzerinde OpenAI istemcisini başlatarak işe başlayabiliriz: **Responses API** (kararlı `/openai/v1/` uç nokta — herhangi bir `api_version` gerekmiyor). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **İşlev Şeması Oluşturma**:

    Daha sonra işlev adını, işlevin ne yaptığının açıklamasını ve işlev parametrelerinin adlarıyla açıklamalarını içeren bir JSON şeması tanımlayacağız.
    Ardından bu şemayı, daha önce oluşturduğumuz istemciye, San Francisco'daki saati bulma isteğiyle birlikte ileteceğiz. Dikkat edilmesi gereken önemli nokta, döndürülenin bir **araç çağrısı** olduğu, **nihai yanıt** olmadığıdır. Daha önce belirtildiği gibi, LLM görev için seçtiği işlevin adını ve bu işleve aktarılacak bağımsız değişkenleri döndürür.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Görevi yerine getirmek için gereken işlev kodu:**

    LLM çalıştırılması gereken işlevi seçtiğine göre, artık görevi yerine getiren kodun uygulanması ve yürütülmesi gerekir.
    Python'da geçerli saati alacak kodu uygulayabiliriz. Ayrıca, nihai sonucu almak için response_message öğesinden adı ve bağımsız değişkenleri çıkaracak kodu da yazmamız gerekir.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

İşlev Çağırma, aracıların araç kullanım tasarımlarının çoğunun, hatta belki de tamamının temelinde yer alır; ancak bunu sıfırdan uygulamak bazen zor olabilir.
Şurada öğrendiğimiz gibi, [2. Ders](../../../02-explore-agentic-frameworks) ajan çerçeveleri, araç kullanımını uygulamak için önceden oluşturulmuş yapı taşları sunar.
 
## Ajan Çerçeveleriyle Araç Kullanımı Örnekleri

Farklı ajan çerçeveleri kullanarak Araç Kullanımı Tasarım Desenini nasıl uygulayabileceğinize ilişkin bazı örnekler:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> yapay zekâ ajanları oluşturmak için açık kaynaklı bir yapay zekâ çerçevesidir. Araçları, `@tool` dekoratörüyle Python işlevleri olarak tanımlamanıza olanak tanıyarak işlev çağırma sürecini basitleştirir. Çerçeve, model ile kodunuz arasındaki gidiş geliş iletişimini yönetir. Ayrıca `FoundryChatClient`.

aracılığıyla Dosya Arama ve Kod Yorumlayıcı gibi önceden oluşturulmuş araçlara erişim sağlar. Aşağıdaki diyagram, Microsoft Agent Framework ile işlev çağırma sürecini göstermektedir:

![işlev çağırma](../../../translated_images/tr/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework'te araçlar, dekoratörlerle işaretlenmiş işlevler olarak tanımlanır. Daha önce gördüğümüz `get_current_time` işlevini `@tool` dekoratörünü kullanarak bir araca dönüştürebiliriz. Çerçeve işlevi ve parametrelerini otomatik olarak serileştirerek LLM'ye gönderilecek şemayı oluşturur.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### MCP sunucusundaki araçlar

Araçların kendi kodunuzda işlevler olması gerekmez. Model Context Protocol'ü (MCP'yi; 11. Derste ele alınan [11. Ders](../11-agentic-protocols/README.md)) konuşan bir sunucu, araçlarını şemalarıyla birlikte yayımlar ve çerçeve bunları, dekoratörle işaretlenmiş bir işlevi serileştirdiği gibi yükleyebilir. `MCPStreamableHTTPTool` böyle bir sunucuya HTTP üzerinden bağlanır, araç şemalarını okur ve bunları yerel araçların yanında modele sunar.

Aşağıdaki örnek, <a href="https://keenable.ai" target="_blank">Keenable</a>tarafından barındırılan web arama sunucusunu kullanır. Hesap veya API anahtarı olmadan ücretsiz olarak kullanılabilir (istekler IP başına hız sınırına tabidir); bu nedenle ihtiyacınız olan tek kimlik bilgileri modelinize ait olanlardır. Her uzak araçta olduğu gibi, modelin oluşturduğu sorgular bu sunucuya gönderilir.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Sunucu iki araç yayımlar: `search_web_pages` ve `fetch_page_content`. Bir soru güncel bilgi gerektirdiğinde model `search_web_pages`çağırır, başlıkları, URL'leri ve metin parçalarını alır ve yanıtını bunlardan oluşturur; bu, yukarıdaki `get_current_time` örnektekiyle aynı döngüdür.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ikinci bir ajan çerçevesi değil, yönetilen bir hizmettir. Bir aracın nerede çalıştığı önemlidir: Foundry, Kod Yorumlayıcı gibi barındırılan araçları yürütürken uygulamanızın özel bir işlev çağrısını yürütmesi ve sonucunu döndürmesi gerekir. Bir konuşma, turlar boyunca geçmişi saklayabilir; klasik thread/run API'si gerekmez.

Contoso'da bir satış analisti olduğunu düşünün. Yerel bir işlev, yetkilendirilmiş satış rakamlarını alabilir. Ardından barındırılan bir araç, model tarafından oluşturulan kodu analistin iş istasyonunda çalıştırmadan bu rakamları analiz edebilir.

![Ajan Hizmetinin Uygulamadaki Hâli](../../../translated_images/tr/agent-service-in-action.34fb465c9a84659e.webp)

Aşağıdaki örnek, sentetik rakamlar kullanarak analiz adımını tek başına gösterir. Kalıcı bir ajan oluşturmadan projenin Responses API'sini doğrudan çağırır. [Kod Yorumlayıcı](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) desteklenen bir model ve bölge gerektirir ve ayrıca kapsayıcı ücreti doğurabilir. Bu, **gerekli** değildir; ders not defteri için gerekmez.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Güvenilir yapay zekâ ajanları oluşturmak için Araç Kullanımı Tasarım Desenini kullanırken hangi özel noktalar göz önünde bulundurulmalıdır?

LLM'ler tarafından dinamik olarak oluşturulan SQL ile ilgili yaygın bir endişe güvenliktir; özellikle SQL enjeksiyonu veya veritabanını silme ya da kurcalama gibi kötü amaçlı eylemler riski. Bu endişeler geçerli olsa da veritabanı erişim izinleri doğru yapılandırılarak etkili biçimde azaltılabilir. Çoğu veritabanında bu, veritabanının salt okunur olarak yapılandırılmasını gerektirir. PostgreSQL veya Azure SQL gibi veritabanı hizmetlerinde uygulamaya salt okunur bir (SELECT) rolü atanmalıdır.

Uygulamayı güvenli bir ortamda çalıştırmak korumayı daha da artırır. Kurumsal senaryolarda veriler genellikle operasyonel sistemlerden, kullanıcı dostu bir şemaya sahip salt okunur bir veritabanına veya veri ambarına çıkarılır ve dönüştürülür. Bu yaklaşım verilerin güvenli, performans ve erişilebilirlik açısından iyileştirilmiş olmasını ve uygulamanın kısıtlı, salt okunur erişime sahip olmasını sağlar.

## Örnek Kodlar

Tamamlayın: [Foundry not defteri kurulumu](../00-course-setup/README.md#verify-your-setup). Python not defteri yerel araç işlevlerini kullanır; uzak bir araç sunucusuna veya model API anahtarına ihtiyaç duymaz.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Araç Kullanımı Tasarım Desenleri Hakkında Başka Sorularınız mı Var?

Katılın: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) Diğer öğrencilerle tanışmak, danışma saatlerine katılmak ve yapay zekâ ajanlarıyla ilgili sorularınıza yanıt almak için.

## Ek Kaynaklar

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Atölyesi</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Çoklu Ajan Atölyesi</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework'e genel bakış</a>

## Bu Ajanı Hızlıca Test Etme (İsteğe Bağlı)

Ajanları dağıtmayı öğrendikten sonra [16. Ders](../16-deploying-scalable-agents/README.md)bu dersteki ajanı `TravelToolAgent` (araçlarını hâlâ çağırıp yanıt veriyor mu?) ile [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)hızlıca test edebilirsiniz. Nasıl çalıştırılacağını öğrenmek için bkz. [`tests/README.md`](../tests/README.md) çalıştırma yönergeleri.

## Önceki Ders

[Ajan Tabanlı Tasarım Desenlerini Anlama](../03-agentic-design-patterns/README.md)

## Sonraki Ders

[Ajan Tabanlı RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->