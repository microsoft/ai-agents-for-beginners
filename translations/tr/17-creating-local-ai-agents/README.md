# Microsoft Foundry Local ve Qwen Kullanarak Yerel Yapay Zekâ Aracıları Oluşturma

![Yerel Yapay Zekâ Aracıları Oluşturma](../../../translated_images/tr/lesson-17-thumbnail.f86434c595a408fc.webp)

Önceki derste aracıları ölçekleyerek *yukarı* buluta taşımıştık. Bu derste onları *aşağı* tek bir makineye indiriyoruz. Dersin sonunda akıl yürüten, araçları çağıran, dosyalarınızı okuyan ve belgelerinizde arama yapan, çalışan bir mühendislik asistanınız olacak — **tek bir bulut çıkarımı çağrısı bile yapmadan.**

Bunu neden isteyesiniz? Gerçek mühendislik işlerinde sürekli karşımıza çıkan üç neden var:

- **Gizlilik.** Kod ve belgeler makineden asla çıkmaz. Hiçbir istem, kod parçası veya müşteri verisi ağ sınırını geçmez.
- **Maliyet.** Yerel çıkarımda token başına ücret yoktur. Elektrik maliyetine gün boyu denemeler yapabilirsiniz.
- **Çevrimdışı.** Uçakta, güvenli bir tesiste veya kesinti sırasında da aracı çalışmaya devam eder.

Ancak bunun karşılığında, en gelişmiş bulut modelinden vazgeçip CPU'nuzda, GPU'nuzda veya NPU'nuzda çalışan bir **Küçük Dil Modeli (SLM)** kullanmanız gerekir. Bu ders, kısıtlamayı yok saymak yerine bu kısıtlamanın sınırları içinde *iyi* çalışan aracılar oluşturmayı anlatıyor.

## Giriş

Bu derste şunları ele alacağız:

- **Küçük Dil Modelleri (SLM'ler)** — ne oldukları, hangi konularda başarılı oldukları ve nerelerde yetersiz kaldıkları.
- **Microsoft Foundry Local** — modelleri cihaza indirip OpenAI uyumlu bir API üzerinden sunan bir çalışma zamanı **OpenAI uyumlu API**.
- **Qwen işlev çağırma modelleri** — araç çağrılarını güvenilir biçimde üreten SLM'ler; yerel *aracıları* (yalnızca yerel sohbetten ibaret olmaktan çıkaran) özellik budur.
- **Yerel araçlar, yerel RAG ve yerel MCP** — buluta ihtiyaç duymadan aracıya yetenek kazandırma.
- **Hibrit düzenler** — neleri yerelde tutacağınıza ve ne zaman buluta başvuracağınıza karar verme.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- SLM'lerin ödünleşimlerini açıklamak ve yerel aracı kullanımına uygun senaryoları seçmek.
- Foundry Local ile bir Qwen modelini yerelde sunmak ve OpenAI uyumlu uç nokta üzerinden bağlanmak.
- Tamamen iş istasyonunuzda çalışan, araç çağıran bir aracı oluşturmak.
- Yerel bir vektör veritabanıyla kendi belgeleriniz üzerinde yerel RAG eklemek (Chroma).
- Aracıyı yerel bir MCP sunucusuna bağlamak ve hibrit yerel/bulut düzenleri üzerine akıl yürütmek.

## Ön Koşullar

Bu ders, önceki dersleri tamamladığınızı ve şu konularda rahat olduğunuzu varsayar:

- [Araç Kullanımı](../04-tool-use/README.md) (Ders 4) ve [Agentic RAG](../05-agentic-rag/README.md) (Ders 5).
- [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Ders 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Ders 14).

Ayrıca şunlara ihtiyacınız olacak:

- Bir geliştirici iş istasyonu. **8 GB RAM gerçekçi bir alt sınırdır**; 16 GB ve üzeri rahat kullanım sağlar. GPU veya NPU yardımcı olur ancak zorunlu değildir.
- **Microsoft Foundry Local** kurulu (aşağıdaki kurulum bölümüne bakın).
- Python 3.12+ ve depodaki paketler [`requirements.txt`](../../../requirements.txt), ayrıca `foundry-local-sdk` (2.x), `openai`ve `chromadb` bu ders için.

## Küçük Dil Modelleri: Yerel İşler İçin Doğru Araç

En gelişmiş bulut modelinin arkasında yüz milyarlarca parametre ve bir veri merkezi vardır. Bir SLM'nin ise birkaç milyar parametresi bulunur ve dizüstü bilgisayarınızın RAM'ine sığması gerekir. Bu fark, beklentileri netleştirir.

**SLM'ler şu işlerde iyidir:**

- Yapılandırılmış, kapsamı belirli görevler — sınıflandırma, çıkarım, bilinen bir belgeyi özetleme.
- **Araç çağırma** — hangi işlevin hangi bağımsız değişkenlerle çağrılacağına karar verme.
- Kendi verileriniz üzerinde hızlı, ucuz ve gizli yinelemeler yapma.

**SLM'ler şu konularda daha zayıftır:**

- Geniş bir bağlamda açık uçlu, çok adımlı akıl yürütme.
- Kapsamlı dünya bilgisi (daha az şey gördüler ve daha çok şeyi unuturlar).

Dolayısıyla yerel aracılar için en iyi strateji şudur: **SLM'nin orkestrasyonu yapmasına, ağır işi ise araçlara bırakın.** Modelin kod tabanınızı *bilmesi* gerekmez — yalnızca ne zaman `read_file` çağıracağını `search_docs`bilmesi gerekir. Bu yaklaşım doğrudan SLM'lerin güçlü yönlerine dayanır.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** modelleri tamamen makinenize indirip yöneten ve sunan hafif bir çalışma zamanıdır. Bizim için en önemli özelliği, bir **OpenAI uyumlu HTTP uç noktası** sunmasıdır — yani OpenAI SDK'sı ve Microsoft Agent Framework'ün OpenAI istemcisi, yalnızca `base_url`değerini değiştirerek onunla çalışabilir. Aracı oluşturma konusunda öğrendiğiniz her şey doğrudan aktarılır; yalnızca uç nokta buluttan `localhost`.

Foundry Local ayrıca makineniz için en uygun model derlemesini otomatik olarak seçer — CPU, CUDA/GPU veya NPU derlemesi — böylece her makine için elle optimizasyon yapmanız gerekmez.

### Kurulum

Foundry Local'ı yükleyin (işletim sisteminize uygun [belgelere](https://learn.microsoft.com/azure/foundry-local/get-started) bakın)ve ardından çalıştığını doğrulayın:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Hizmet çalışmaya başladıktan sonra yerel, OpenAI uyumlu bir uç noktanız olur (genellikle `http://localhost:PORT/v1`). Not defteri, modeli indirip yüklemek ve uç noktanın kendisini başlatmak için `foundry-local-sdk` kullanır; ardından SDK'dan URL'yi okur, böylece bağlantı noktasını sabit kodlamanız gerekmez.

## Qwen İşlev Çağırma: Önemi

Bir aracı, ancak araçları çağırabiliyorsa aracıdır. Pek çok SLM sohbet edebilir ancak güvenilmez, hatalı biçimlendirilmiş araç çağrıları üretir. **Qwen** modelleri işlev çağırma için eğitilmiştir ve düzgün biçimlendirilmiş araç çağrısı yapıları tutarlı biçimde üretir — yerel bir sohbet modelini yerel bir *aracıya*.

dönüştüren de tam olarak budur. Akış, zaten bildiğiniz standart araç çağırma döngüsüdür; yalnızca cihazda çalışır:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Yerel RAG

Belge araması, yerel aracıların gerçek değerini gösterdiği yerdir. SLM'nin çerçevenizin belgelerini ezberlemiş olmasını ummak yerine, bu belgeleri bir **yerel vektör veritabanına** gömün ve aracının gerektiğinde ilgili parçaları getirmesini sağlayın.

Biz **Chroma**, kullanıyoruz; yönetilecek bir sunucusu olmayan, süreç içinde çalışan bir gömülü vektör deposu. İşlem hattının tamamı yereldir: yerel gömme modeli → yerel vektörler → yerel erişim → yerel SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Bu, 5. Dersteki Agentic RAG düzeninin aynısıdır — tek fark, tüm bileşenlerin makinenizde çalışmasıdır.

## Yerel MCP Sunucuları

[MCP](../11-agentic-protocols/README.md) bir aktarım protokolüdür, bulut hizmeti değildir. Bir MCP sunucusu yerel bir işlem olarak çalışıp `stdio`standart protokol üzerinden aracınıza araçlar sunabilir. Böylece giderek büyüyen MCP sunucuları ekosistemini — dosya sistemi erişimi, git işlemleri, veritabanı sorguları — tamamen çevrimdışı olarak yeniden kullanabilirsiniz.

Güvenlik yaklaşımı buluttakinden farklıdır ancak önemsiz değildir: Yerel bir MCP sunucusu yine de kullanıcınızın izinleriyle çalışır, bu yüzden erişebileceği alanı sınırlandırın (tüm ana klasörünüz yerine bir proje diziniyle) ve çıktılarını doğrulanması gereken girdiler olarak değerlendirin.

## Hibrit Bulut ve Yerel Düzenler

Önce yerel yaklaşım, yalnızca yerel anlamına gelmez. Olgun sistemler, hassasiyete ve zorluğa göre yönlendirme yapar:

| Durum | Çalıştığı yer |
| --- | --- |
| Hassas kod / veri veya çevrimdışı kullanım | **Yerel SLM** |
| Basit, kapsamı belirli görev | **Yerel SLM** (ucuz, hızlı) |
| Hassas olmayan veriler üzerinde zor, çok adımlı akıl yürütme | **Bulut modeli** |
| Kesinti sırasında her şey | **Yerel SLM** (zarif bozulma) |

Bu, 16. Dersteki **model yönlendirme** fikrini yansıtır — tek fark, “modellerden” birinin artık kendi makineniz olmasıdır. Sağlam bir tasarım, bulut kullanılamadığında yerel modele geçer; böylece aracı tümüyle başarısız olmak yerine daha düşük kalitede çalışır.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Uygulamalı Laboratuvar: Yerel Mühendislik Asistanı

Açın [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) ve üzerinde çalışın. Tamamen iş istasyonunuzda çalışan ve şunları yapabilen bir **yerel mühendislik asistanı** oluşturacaksınız:

1. **Araçları çağırma** — Foundry Local üzerinden Qwen işlev çağırma ile.
2. **Yerel dosya işlemleri yapma** — bir proje dizinindeki dosyaları listeleme ve okuma.
3. **Kodu analiz etme** — bir kaynak dosya hakkında temel ölçümleri raporlama.
4. **Belgelerde arama yapma** — Chroma ile bir belgeler klasörü üzerinde yerel RAG.
5. **MCP kullanma** — yerel bir MCP sunucusuna bağlanma (hiçbiri yapılandırılmamışsa sorunsuzca atlama).

Hiçbir aşamada bulut çıkarımı kullanılmaz.

### Adım Adım İnceleme

Asistan, OpenAI uyumlu uç nokta üzerinden Foundry Local'a bağlanır; bu nedenle aracı kodu bulut derslerindekine neredeyse tamamen benzer — yalnızca istemci değişir:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Araçlar, bir proje diziniyle sınırlandırılmış sıradan Python işlevleridir:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Korumalı alan denetimine dikkat edin — yerelde bile gelişigüzel yolları okuyan bir araç risk oluşturur. Not defteri, her aracı tek bir proje köküyle sınırlar.

## Bilgi Kontrolü

Ödeve geçmeden önce konuyu anlayıp anlamadığınızı sınayın.

**1. Bir aracıyı bulutta değil, yerelde çalıştırmak için iki somut neden belirtin.**

<details>
<summary>Yanıt</summary>

Şunlardan ikisi: **gizlilik** (kod ve veriler makineden asla çıkmaz), **maliyet** (token başına çıkarım ücreti yoktur)ve **çevrimdışı çalışma yeteneği** (ağ bağlantısı olmadan da çalışır — uçakta, güvenli bir tesiste veya kesinti sırasında). Mevzuata uygunluk/verilerin cihaz dışına gönderilmesini yasaklayan düzenlemeler, gizlilik gereksiniminin yaygın nedenlerindendir.
</details>

**2. Yerel bir aracıda SLM ile araçları nasıl paylaştırmak önerilir ve neden?**

<details>
<summary>Yanıt</summary>

SLM'nin **orkestrasyonu yapmasını** (hangi aracın, hangi bağımsız değişkenlerle çağrılacağına karar vermesini) ve **ağır işi araçlara bırakmasını** (dosyaları okuma, belgeleri getirme, sonuçları hesaplama)sağlayın. SLM'ler araç seçimi gibi kapsamı belirli kararlarda güçlü, kapsamlı bilgi ve uzun, çok adımlı akıl yürütmede ise daha zayıftır; bu nedenle araçlardan yararlanmak güçlü yönlerine dayanır.
</details>

**3. Foundry Local ile bulut aracı kodunu yeniden kullanmayı mümkün kılan nedir?**

<details>
<summary>Yanıt</summary>

Foundry Local, bir **OpenAI uyumlu HTTP uç noktası**. sunar. OpenAI SDK'sı ve Agent Framework'ün OpenAI istemcisi, yalnızca `base_url` (değerini değiştirip yerel bir yer tutucu API anahtarı kullanarak)onunla çalışabilir. Aracı kodunun geri kalanı aynı kalır.
</details>

**4. Neden herhangi bir SLM yerine özellikle Qwen işlev çağırma modelini kullanıyoruz?**

<details>
<summary>Yanıt</summary>

Çünkü bir aracı, güvenilir ve düzgün biçimlendirilmiş **araç çağrıları**. üretmelidir. Pek çok SLM sohbet edebilir ancak hatalı veya tutarsız araç çağrısı yapıları üretir. Qwen modelleri işlev çağırma için eğitilmiştir ve tutarlı araç çağrıları üretir; yerel bir sohbet modelini çalışan bir yerel aracıya dönüştüren de budur.
</details>

**5. Yerel RAG işlem hattında hangi bileşenler makinede çalışır?**

<details>
<summary>Yanıt</summary>

Hepsi: gömme modeli, vektör veritabanı (diskteki Chroma), erişim adımı ve SLM. Belgeler yerel olarak gömülür, yerelde saklanır, yerel olarak getirilir ve yerel bir model tarafından işlenir — hiçbir bileşen buluta erişmez.
</details>

**6. Yerel bir MCP sunucusu makinenizde çalışıyor. Bu, onu otomatik olarak güvenli kılar mı? Yine de hangi önlemi almalısınız?**

<details>
<summary>Yanıt</summary>

Hayır. Yerel bir MCP sunucusu kullanıcınızın izinleriyle çalıştığından, sizin erişebildiğiniz her şeye erişebilir. Erişimini yalnızca ihtiyaç duyduğu alanla sınırlayın (örneğin, tüm ana klasörünüz yerine tek bir proje diziniyle) ve harekete geçmeden önce çıktılarını doğrulanması gereken girdiler olarak değerlendirin.
</details>

**7. Yerel bir model içeren makul bir hibrit yönlendirme kuralı açıklayın.**

<details>
<summary>Yanıt</summary>

Hassas veya çevrimdışı istekleri yerel SLM'ye yönlendirin; basit ve kapsamı belirli görevleri hız ve maliyet avantajı için yerel SLM'ye verin; hassas olmayan veriler üzerinde zor, çok adımlı akıl yürütmeyi bulut modeline yönlendirin; bulut kullanılamıyorsa aracının tümüyle başarısız olmak yerine zarifçe gerilemesi için yerel SLM'ye dönün. Bu, (16. Dersteki) model yönlendirmesidir; yerel makine de modellerden biri olur.
</details>

**8. Bu dersteki yerel aracıyı çalıştırmak için gerçekçi en düşük RAM miktarı nedir ve daha fazla RAM ne kazandırır?**

<details>
<summary>Yanıt</summary>

Yaklaşık **8 GB** gerçekçi bir alt sınırdır; 16 GB ve üzeri rahat kullanım sağlar. Daha fazla RAM, daha büyük ve yetenekli modeller çalıştırmanıza ve bellekte daha fazla bağlam tutmanıza olanak verir. GPU veya NPU çıkarımı hızlandırır ancak zorunlu değildir — hızlandırıcı olmadığında Foundry Local bir CPU derlemesi seçer.
</details>

## Ödev

Yerel mühendislik asistanını, seçtiğiniz küçük bir proje için **yerel bir belge inceleyicisine** dönüştürün (isterseniz bu deponun ders klasörlerinden birini kullanın).

Tesliminiz şunları içermelidir:

1. **Gerçek bir belge/kod klasörünü** Chroma'ya (en az beş dosyayla indeksleyin).
2. **Bir `find_todos` tool** ekleyin; bu araç projeyi `TODO`/`FIXME` yorumlar için tarayıp bunları dosya ve satır numarasıyla döndürsün — aynı sandbox denetimini koruyarak `read_file`.
3. **Ajana üç soru sorun** onu araçları birlikte kullanmaya zorlayan: biri yalnızca RAG gerektiren, biri belirli bir dosyayı okumayı gerektiren, diğeri de TODO'ları bulmayı gerektiren.
4. **Ölçün**: üç yanıtın her birinin süresini ölçün ve bunları bir Markdown hücresine not edin. Gecikmenin amaçladığınız iş akışı için kabul edilebilir olup olmadığını yorumlayın.

Ardından **bu değerlendirici için buluta neleri taşıyıp neleri yerelde tutacağınız** ve nedenini anlatan kısa bir paragraf yazın. Değerlendirmeniz, yerel bileşenlerin doğru şekilde birbirine bağlanıp bağlanmadığına ve hibrit akıl yürütmenizin sağlam olup olmadığına dayanır — model kalitesine değil.

## Özet

Bu derste tamamen kendi makinenizde çalışan bir ajan oluşturdunuz:

- **SLM'ler** kapsam genişliğinden ödün vererek gizlilik, düşük maliyet ve çevrimdışı çalışma sunar; ... yaptıklarında öne çıkarlar **araçları orkestre ederken** tüm bilgiyi kendileri taşımak yerine.
- **Foundry Local** modelleri cihaz üzerinde **OpenAI uyumlu bir uç nokta**, aracılığıyla sunar; böylece bulut ajanı kodunuz tek satırlık bir değişiklikle kullanılabilir.
- **Qwen işlev çağırma modelleri** güvenilir yerel araç çağrılmasını ve dolayısıyla yerel *ajanları* mümkün kılar.
- **Yerel RAG** (Chroma) ve **yerel MCP** makineden çıkmadan ajana yetenek kazandırır.
- **Hibrit desenler** hassasiyet ve zorluk düzeyine göre yönlendirme yapmanıza, yereli de sorunsuz bir yedek seçenek olarak kullanmanıza olanak tanır.

Böylece dağıtım yolculuğu tamamlanıyor: 16. Derste ajanları Microsoft Foundry ile ölçeklendirdiniz; bu derste ise tek bir iş istasyonunda çalışacak şekilde küçülttünüz. Sonraki derste dağıtılmış ajanları güvende tutmaya geçeceğiz.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local belgeleri</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry belgeleri</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen işlev çağırma belgeleri</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektör veritabanı</a>

## Önceki Ders

[Ölçeklenebilir Ajanları Dağıtma](../16-deploying-scalable-agents/README.md)

## Sonraki Ders

[Yapay Zekâ Ajanlarını Güvence Altına Alma](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->