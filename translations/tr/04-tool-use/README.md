[![İyi Yapay Zekâ Aracıları Nasıl Tasarlanır?](../../../translated_images/tr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın)_

# Araç Kullanımı Tasarım Deseni

Araçlar, yapay zekâ aracılarının daha geniş bir yetenek yelpazesine sahip olmasını sağladıkları için ilgi çekicidir. Bir aracının gerçekleştirebileceği sınırlı sayıda eylemle yetinmesi yerine, araç eklenerek çok çeşitli eylemler gerçekleştirmesi sağlanabilir. Bu bölümde, yapay zekâ aracılarının hedeflerine ulaşmak için belirli araçları nasıl kullanabileceğini açıklayan Araç Kullanımı Tasarım Deseni'ni inceleyeceğiz.

## Giriş

Bu derste aşağıdaki soruları yanıtlamaya çalışacağız:

- Araç kullanımı tasarım deseni nedir?
- Hangi kullanım senaryolarına uygulanabilir?
- Tasarım desenini uygulamak için gereken unsurlar/yapı taşları nelerdir?
- Güvenilir yapay zekâ aracıları oluşturmak için Araç Kullanımı Tasarım Deseni'ni kullanırken nelere özellikle dikkat edilmelidir?

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Araç Kullanımı Tasarım Deseni'ni ve amacını tanımlamak.
- Araç Kullanımı Tasarım Deseni'nin uygulanabileceği kullanım senaryolarını belirlemek.
- Tasarım desenini uygulamak için gereken temel unsurları anlamak.
- Bu tasarım desenini kullanan yapay zekâ aracılarının güvenilirliğini sağlamak için dikkat edilmesi gerekenleri belirlemek.

## Araç Kullanımı Tasarım Deseni Nedir?

Bu desende **Araç Kullanımı Tasarım Deseni** LLM'lere belirli hedeflere ulaşmak için harici araçlarla etkileşim kurma yeteneği kazandırmaya odaklanır. Araçlar, eylemleri gerçekleştirmek için bir aracı tarafından yürütülebilen kodlardır. Bir araç, hesap makinesi gibi basit bir fonksiyon veya hisse senedi fiyatı sorgulama ya da hava tahmini gibi bir üçüncü taraf hizmetine yapılan API çağrısı olabilir. Yapay zekâ aracıları bağlamında araçlar, aracılar tarafından şu çağrılara yanıt olarak yürütülmek üzere tasarlanır: **model tarafından oluşturulan fonksiyon çağrıları**.

## Hangi kullanım senaryolarına uygulanabilir?

Yapay zekâ aracıları, karmaşık görevleri tamamlamak, bilgi almak veya karar vermek için araçlardan yararlanabilir. Araç kullanımı tasarım deseni sıklıkla veritabanları, web hizmetleri veya kod yorumlayıcıları gibi harici sistemlerle dinamik etkileşim gerektiren senaryolarda kullanılır. Bu yetenek, aşağıdakiler de dâhil olmak üzere çeşitli kullanım senaryolarında yararlıdır:

- **Dinamik Bilgi Erişimi:** Aracılar güncel verileri almak için harici API'leri veya veritabanlarını sorgulayabilir (örneğin veri analizi için bir SQLite veritabanını sorgulamak, hisse senedi fiyatlarını veya hava durumu bilgilerini almak).
- **Kod Yürütme ve Yorumlama:** Aracılar matematik problemlerini çözmek, rapor oluşturmak veya simülasyonlar yapmak için kod ya da betik çalıştırabilir.
- **İş Akışı Otomasyonu:** Görev zamanlayıcıları, e-posta hizmetleri veya veri işlem hatları gibi araçları entegre ederek tekrarlanan ya da çok adımlı iş akışlarını otomatikleştirme.
- **Müşteri Desteği:** Aracılar kullanıcı sorularını çözmek için CRM sistemleri, destek talebi platformları veya bilgi tabanlarıyla etkileşim kurabilir.
- **İçerik Oluşturma ve Düzenleme:** Aracılar, içerik oluşturma görevlerine yardımcı olmak için dil bilgisi denetleyicileri, metin özetleyicileri veya içerik güvenliği değerlendiricileri gibi araçlardan yararlanabilir.

## Araç kullanımı tasarım desenini uygulamak için gereken unsurlar/yapı taşları nelerdir?

Bu yapı taşları yapay zekâ aracısının çok çeşitli görevleri yerine getirmesini sağlar. Araç Kullanımı Tasarım Deseni'ni uygulamak için gereken temel unsurlara bakalım:

- **Fonksiyon/Araç Şemaları**: Fonksiyon adı, amacı, gerekli parametreleri ve beklenen çıktıları da dâhil olmak üzere kullanılabilir araçların ayrıntılı tanımlarıdır. Bu şemalar, LLM'nin hangi araçların kullanılabilir olduğunu ve geçerli isteklerin nasıl oluşturulacağını anlamasını sağlar.

- **Fonksiyon Yürütme Mantığı**: Kullanıcının niyetine ve konuşma bağlamına göre araçların nasıl ve ne zaman çağrılacağını yönetir. Araç kullanımını dinamik olarak belirleyen planlayıcı modülleri, yönlendirme mekanizmaları veya koşullu akışlar içerebilir.

- **Mesaj Yönetim Sistemi**: Kullanıcı girdileri, LLM yanıtları, araç çağrıları ve araç çıktıları arasındaki konuşma akışını yöneten bileşenlerdir.

- **Araç Entegrasyon Çerçevesi**: Aracıyı basit fonksiyonlar veya karmaşık harici hizmetler gibi çeşitli araçlara bağlayan altyapıdır.

- **Hata Yönetimi ve Doğrulama**: Araç yürütme hatalarını ele alan, parametreleri doğrulayan ve beklenmeyen yanıtları yöneten mekanizmalardır.

- **Durum Yönetimi**: Çok turlu etkileşimlerde tutarlılığı sağlamak için konuşma bağlamını, önceki araç etkileşimlerini ve kalıcı verileri takip eder.

Şimdi fonksiyon/araç çağrısını daha ayrıntılı inceleyelim.
 
### Fonksiyon/Araç Çağrısı

Fonksiyon çağrısı, Büyük Dil Modellerinin (LLM'ler) araçlarla etkileşim kurmasını sağlamanın başlıca yoludur. 'Fonksiyon' ve 'Araç' sözcüklerinin sıklıkla birbirinin yerine kullanıldığını görürsünüz; çünkü 'fonksiyonlar' (yeniden kullanılabilir kod blokları) aracıların görevleri yerine getirmek için kullandığı 'araçlardır'. Bir fonksiyonun kodunun çağrılabilmesi için LLM'nin kullanıcı isteğini fonksiyonun açıklamasıyla karşılaştırması gerekir. Bunun için kullanılabilir tüm fonksiyonların açıklamalarını içeren bir şema LLM'ye gönderilir. LLM daha sonra görev için en uygun fonksiyonu seçer ve adını ve argümanlarını döndürür. Seçilen fonksiyon çağrılır, yanıtı LLM'ye geri gönderilir ve LLM bu bilgileri kullanarak kullanıcının isteğini yanıtlar.

Geliştiricilerin aracılar için fonksiyon çağrısını uygulaması için şunlar gerekir:

1. Fonksiyon çağrısını destekleyen bir LLM modeli
2. Fonksiyon açıklamalarını içeren bir şema
3. Açıklanan her fonksiyonun kodu

Bunu açıklamak için bir şehirdeki geçerli saati öğrenme örneğini kullanalım:

1. **Fonksiyon çağrısını destekleyen bir LLM'yi başlatın:**

    Tüm modeller fonksiyon çağrısını desteklemez; bu nedenle kullandığınız LLM'nin bunu desteklediğini kontrol etmek önemlidir.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> fonksiyon çağrısını destekler. OpenAI istemcisini Azure OpenAI üzerinde şu API'yi kullanacak şekilde başlatarak başlayabiliriz: **Responses API** (kararlı `/openai/v1/` uç noktası — `api_version` gerekli değildir). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Bir Fonksiyon Şeması Oluşturun**:

    Ardından fonksiyon adını, fonksiyonun ne yaptığını açıklayan bir metni ve fonksiyon parametrelerinin adlarını ve açıklamalarını içeren bir JSON şeması tanımlayacağız.
    Daha sonra bu şemayı, kullanıcının San Francisco'daki saati öğrenme isteğiyle birlikte daha önce oluşturulan istemciye ileteceğiz. Dikkat edilmesi gereken önemli nokta, döndürülen şeyin bir **araç çağrısı** olmasıdır; bu, **değildir** sorunun nihai yanıtı. Daha önce belirtildiği gibi LLM, görev için seçtiği fonksiyonun adını ve ona iletilecek argümanları döndürür.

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
  
1. **Görevi yerine getirmek için gereken fonksiyon kodu:**

    LLM hangi fonksiyonun çalıştırılması gerektiğini seçtiğine göre, görevi yerine getiren kodun uygulanıp yürütülmesi gerekir.
    Geçerli saati almak için kodu Python ile yazabiliriz. Ayrıca nihai sonucu elde etmek üzere response_message içinden adı ve argümanları çıkaran kodu da yazmamız gerekir.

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

Fonksiyon Çağrısı, tüm aracı araç kullanımı tasarımlarının olmasa da çoğunun merkezinde yer alır; ancak bunu sıfırdan uygulamak bazen zor olabilir.
Şurada öğrendiğimiz gibi: [Ders 2](../../../02-explore-agentic-frameworks) aracı çerçeveleri, araç kullanımını uygulamak için önceden hazırlanmış yapı taşları sunar.
 
## Aracı Çerçeveleriyle Araç Kullanımı Örnekleri

Farklı aracı çerçevelerini kullanarak Araç Kullanımı Tasarım Deseni'ni nasıl uygulayabileceğinize ilişkin bazı örnekler aşağıda verilmiştir:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> yapay zekâ aracıları oluşturmak için kullanılan açık kaynaklı bir yapay zekâ çerçevesidir. Araçları Python fonksiyonları olarak şu dekoratörle tanımlamanıza izin vererek fonksiyon çağrısı kullanımını kolaylaştırır: `@tool` Çerçeve, model ile kodunuz arasındaki karşılıklı iletişimi yönetir. Ayrıca şu yolla File Search ve Code Interpreter gibi önceden hazırlanmış araçlara erişim sağlar: `FoundryChatClient`.

Aşağıdaki diyagram, Microsoft Agent Framework ile fonksiyon çağrısı sürecini göstermektedir:

![fonksiyon çağrısı](../../../translated_images/tr/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework'te araçlar, dekoratör uygulanmış fonksiyonlar olarak tanımlanır. Daha önce gördüğümüz `get_current_time` fonksiyonunu şu dekoratörü kullanarak bir araca dönüştürebiliriz: `@tool` Çerçeve, fonksiyonu ve parametrelerini otomatik olarak serileştirerek LLM'ye gönderilecek şemayı oluşturur.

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

#### Bir MCP sunucusundan alınan araçlar

Araçların kendi kodunuzdaki fonksiyonlar olması gerekmez. Model Context Protocol kullanan bir sunucu (MCP, şu derste ele alınmıştır: [Ders 11](../11-agentic-protocols/README.md)) araçlarını şemalarıyla birlikte yayımlar ve çerçeve bunları, dekoratör uygulanmış bir fonksiyonu serileştirdiği şekilde yükleyebilir. `MCPStreamableHTTPTool` böyle bir sunucuya HTTP üzerinden bağlanır, araç şemalarını okur ve bunları yerel araçların yanında modele sunar.

Aşağıdaki örnek, şu kuruluşun barındırdığı web arama sunucusunu kullanır: <a href="https://keenable.ai" target="_blank">Keenable</a>. Hesap veya API anahtarı olmadan ücretsiz kullanılabilir (istekler IP başına hız sınırına tabidir), dolayısıyla ihtiyacınız olan tek kimlik bilgileri modelinize ait olanlardır. Her uzak araçta olduğu gibi, modelin yazdığı sorgular bu sunucuya gönderilir.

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

Sunucu iki araç yayımlar: `search_web_pages` ve `fetch_page_content`. Bir soru güncel bilgi gerektirdiğinde model şunu çağırır: `search_web_pages`, karşılığında başlıkları, URL'leri ve metin parçacıklarını alır ve yanıtını bunlardan yazar; bu, yukarıdaki `get_current_time` örneğiyle aynı döngüdür.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) yönetilen bir hizmettir, ikinci bir aracı çerçevesi değildir. Bir aracın nerede çalıştığı önemlidir: Foundry, Code Interpreter gibi barındırılan araçları yürütürken uygulamanız özel bir fonksiyon çağrısını yürütüp sonucunu döndürmelidir. Bir konuşma, turlar arasındaki geçmişi saklayabilir; klasik thread/run API'si gerekli değildir.

Contoso'da çalışan bir satış analisti düşünün. Yerel bir fonksiyon, erişimine izin verilmiş satış rakamlarını alabilir. Ardından barındırılan bir araç, analistin iş istasyonunda model tarafından üretilen kodu çalıştırmadan bu rakamları analiz edebilir.

![Aracı Hizmeti İş Başında](../../../translated_images/tr/agent-service-in-action.34fb465c9a84659e.webp)

Aşağıdaki örnek, sentetik rakamlar kullanarak analiz adımını bağımsız olarak gösterir. Kalıcı bir aracı oluşturmadan projenin Responses API'sini doğrudan çağırır. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) desteklenen bir model ve bölge gerektirir ve ayrıca konteyner ücreti doğurabilir. Ders not defteri için **gerekli değildir** ve kullanılmadan da ders tamamlanabilir.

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

## Güvenilir yapay zekâ aracıları oluşturmak için Araç Kullanımı Tasarım Deseni'ni kullanırken nelere özellikle dikkat edilmelidir?

LLM'ler tarafından dinamik olarak oluşturulan SQL ile ilgili yaygın bir endişe güvenliktir; özellikle SQL enjeksiyonu veya veritabanını silme ya da kurcalama gibi kötü amaçlı eylem riskleridir. Bu endişeler geçerli olmakla birlikte, veritabanı erişim izinleri doğru yapılandırılarak etkili biçimde azaltılabilir. Çoğu veritabanında bu, veritabanının salt okunur olarak yapılandırılmasını içerir. PostgreSQL veya Azure SQL gibi veritabanı hizmetlerinde uygulamaya salt okunur bir (SELECT) rolü atanmalıdır.

Uygulamanın güvenli bir ortamda çalıştırılması korumayı daha da artırır. Kurumsal senaryolarda veriler genellikle operasyonel sistemlerden çıkarılıp dönüştürülerek kullanıcı dostu bir şemaya sahip salt okunur bir veritabanına veya veri ambarına aktarılır. Bu yaklaşım, verilerin güvenli, performans ve erişilebilirlik açısından optimize edilmiş olmasını ve uygulamanın kısıtlı, salt okunur erişime sahip olmasını sağlar.

## Örnek Kodlar

Şu kurulumu tamamlayın: [Foundry not defteri kurulumu](../00-course-setup/README.md#verify-your-setup). Python not defteri yerel araç fonksiyonları kullanır; uzak bir araç sunucusuna veya model API anahtarına ihtiyaç duymaz.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Araç Kullanımı Tasarım Desenleri Hakkında Başka Sorularınız mı Var?

Diğer öğrencilerle tanışmak, soru-cevap saatlerine katılmak ve yapay zekâ aracıları hakkındaki sorularınıza yanıt almak için şu topluluğa katılın: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) topluluğunda sizinle buluşmayı bekliyor.

## Ek Kaynaklar

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework'e genel bakış</a>

## Bu Aracıyı Duman Testinden Geçirme (İsteğe bağlı)

Aracıları dağıtmayı şu derste öğrendikten sonra: [Ders 16](../16-deploying-scalable-agents/README.md), bu dersin şu öğesine duman testi uygulayabilirsiniz: `TravelToolAgent` (hâlâ araçlarını çağırıp yanıt veriyor mu?) kullanılacak araç: [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Nasıl çalıştırılacağı için bkz. [`tests/README.md`](../tests/README.md) buradaki açıklamalar.

## Önceki Ders

[Aracı Tasarım Desenlerini Anlamak](../03-agentic-design-patterns/README.md)

## Sonraki Ders

[Aracı RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->