# Microsoft Foundry Local ve Qwen Kullanarak Yerel Yapay Zekâ Ajanları Oluşturma

![Yerel Yapay Zekâ Ajanları Oluşturma](../../../translated_images/tr/lesson-17-thumbnail.f86434c595a408fc.webp)

Önceki derste ajanları buluta doğru *ölçeklendirdik*. Bu derste onları tek bir makineye *indiriyoruz*. Dersin sonunda akıl yürüten, araçları çağıran, dosyalarınızı okuyan ve belgelerinizde arama yapan çalışan bir mühendislik asistanınız olacak — **tek bir bulut çıkarım çağrısı bile yapmadan.**

Bunu neden isteyesiniz? Gerçek mühendislik çalışmalarında sürekli karşımıza çıkan üç neden var:

- **Gizlilik.** Kod ve belgeler makineden asla ayrılmaz. Hiçbir istem, kod parçası veya müşteri verisi ağ sınırını aşmaz.
- **Maliyet.** Yerel çıkarımda token başına ücret yoktur. Elektrik maliyeti karşılığında gün boyu denemeler yapabilirsiniz.
- **Çevrimdışı.** Uçakta, güvenli bir tesiste veya kesinti sırasında da ajan çalışmaya devam eder.

Bunun karşılığında, öncü bir bulut modelinden vazgeçip CPU'nuzda, GPU'nuzda veya NPU'nuzda çalışan bir **Küçük Dil Modeli (SLM)** kullanmanız gerekir. Bu ders, bu kısıt yokmuş gibi davranmak yerine, kısıtlar dâhilinde *iyi* çalışan ajanlar oluşturmayı ele alıyor.

## Giriş

Bu derste şunları ele alacağız:

- **Küçük Dil Modelleri (SLM'ler)** — ne olduklarını, nerelerde başarılı olduklarını ve nerelerde olmadıklarını.
- **Microsoft Foundry Local** — modelleri indirip cihaz üzerinde **OpenAI uyumlu bir API** üzerinden sunan bir çalışma zamanı.
- **Qwen işlev çağırma modelleri** — araç çağrılarını güvenilir biçimde üreten SLM'ler; yerel *ajanları* (yalnızca yerel sohbeti değil) mümkün kılan da budur.
- **Yerel araçlar, yerel RAG ve yerel MCP** — bulut olmadan ajana yetenek kazandırma.
- **Hibrit örüntüler** — işleri ne zaman yerelde tutup ne zaman buluta yönelmek gerektiği.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- SLM'lerin ödünleşimlerini açıklamak ve yerel ajanlar için uygun kullanım örneklerini seçmek.
- Foundry Local ile bir Qwen modelini yerelde sunmak ve OpenAI uyumlu uç nokta üzerinden ona bağlanmak.
- Tamamen iş istasyonunuzda çalışan bir araç çağırma ajanı oluşturmak.
- Yerel bir vektör veritabanı (Chroma) kullanarak kendi belgeleriniz üzerinde yerel RAG eklemek.
- Ajanı yerel bir MCP sunucusuna bağlamak ve hibrit yerel/bulut tasarımları üzerine düşünmek.

## Ön Koşullar

Bu ders, önceki dersleri tamamladığınızı ve aşağıdakilere aşina olduğunuzu varsayar:

- [Araç Kullanımı](../04-tool-use/README.md) (Ders 4) ve [Ajan Tabanlı RAG](../05-agentic-rag/README.md) (Ders 5).
- [Ajan Protokolleri / MCP](../11-agentic-protocols/README.md) (Ders 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Ders 14).

Ayrıca şunlara ihtiyacınız olacak:

- Bir geliştirici iş istasyonu. **8 GB RAM gerçekçi bir alt sınırdır**; 16 GB ve üzeri rahat kullanım sağlar. GPU veya NPU yardımcı olur ancak gerekli değildir.
- Yüklü **Microsoft Foundry Local** (aşağıdaki kurulum bölümüne bakın).
- Python 3.12+ ve depodaki [`requirements.txt`](../../../requirements.txt) paketleri; ayrıca bu ders için `foundry-local-sdk` (2.x), `openai` ve `chromadb`.

## Küçük Dil Modelleri: Yerel Çalışmalar İçin Doğru Araç

Öncü bir bulut modelinin arkasında yüz milyarlarca parametre ve bir veri merkezi vardır. Bir SLM'nin birkaç milyar parametresi vardır ve dizüstü bilgisayarınızın RAM'ine sığması gerekir. Bu fark, beklentileri netleştirir.

**SLM'ler şu konularda iyidir:**

- Yapılandırılmış, kapsamı sınırlı görevler — sınıflandırma, bilgi çıkarımı, bilinen bir belgenin özetlenmesi.
- **Araç çağırma** — hangi işlevin, hangi bağımsız değişkenlerle çağrılacağına karar verme.
- Kendi verileriniz üzerinde hızlı, ucuz ve gizli yinelemeler yapma.

**SLM'ler şu konularda daha zayıftır:**

- Büyük bir bağlam genelinde açık uçlu, çok adımlı akıl yürütme.
- Geniş kapsamlı dünya bilgisi (daha az bilgi görmüşlerdir ve daha fazlasını unuturlar).

Bu nedenle yerel ajanlar için en iyi strateji şudur: **SLM orkestrasyonu yapsın, ağır işleri araçlar üstlensin.** Modelin kod tabanınızı *bilmesi* gerekmez — yalnızca `read_file` ve `search_docs` işlevlerini ne zaman çağıracağını bilmesi gerekir. Bu yaklaşım, SLM'lerin güçlü yönlerinden doğrudan yararlanır.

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

**Microsoft Foundry Local**, modelleri tamamen makinenize indirip yöneten ve sunan hafif bir çalışma zamanıdır. Bizim için en önemli özelliği, **OpenAI uyumlu bir HTTP uç noktası** sunmasıdır — yani OpenAI SDK'sı ve Microsoft Agent Framework'ün OpenAI istemcisi, yalnızca `base_url` değerini değiştirerek onunla çalışır. Ajan oluşturma hakkında öğrendiğiniz her şey doğrudan geçerlidir; yalnızca uç nokta buluttan `localhost` konumuna taşınır.

Foundry Local ayrıca modelin donanımınız için en uygun derlemesini (CPU, CUDA/GPU veya NPU derlemesi) otomatik olarak seçer; böylece her makine için elle optimizasyon yapmanız gerekmez.

### Kurulum

Foundry Local'ı yükleyin (işletim sisteminize uygun [belgelere](https://learn.microsoft.com/azure/foundry-local/get-started) bakın), ardından çalıştığını doğrulayın:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Hizmet çalışmaya başladıktan sonra yerel, OpenAI uyumlu bir uç noktanız olur (genellikle `http://localhost:PORT/v1`). Not defteri, modeli indirip yüklemek ve uç noktanın kendisini başlatmak için `foundry-local-sdk` öğesini kullanır, ardından URL'yi SDK'dan okur; böylece bağlantı noktasını sabit kodlamanız gerekmez.

## Qwen İşlev Çağırma: Neden Önemli?

Bir ajan, yalnızca araçları çağırabiliyorsa gerçekten ajandır. Birçok SLM sohbet edebilir ancak güvenilmez, hatalı biçimlendirilmiş araç çağrıları üretir. **Qwen** modelleri işlev çağırma için eğitilmiştir ve düzgün biçimlendirilmiş araç çağrısı yapılarını tutarlı biçimde üretir — yerel bir sohbet modelini yerel bir *ajana* dönüştüren tam da budur.

Akış, zaten bildiğiniz standart araç çağırma döngüsüdür; yalnızca cihaz üzerinde çalışır:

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

Yerel ajanların asıl faydasını gösterdiği yer belge aramasıdır. SLM'nin çerçevenizin belgelerini ezberlediğini ummak yerine, bu belgeleri **yerel bir vektör veritabanına** gömer ve ajanın gerektiğinde ilgili parçaları getirmesini sağlarsınız.

Sunucu yönetimi gerektirmeden işlem içinde çalışan gömülü bir vektör deposu olan **Chroma**'yı kullanıyoruz. İş hattının tümü yereldir: yerel gömme modeli → yerel vektörler → yerel erişim → yerel SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Bu, Ders 5'teki Ajan Tabanlı RAG örüntüsünün aynısıdır — tek fark, tüm bileşenlerin makinenizde çalışmasıdır.

## Yerel MCP Sunucuları

[MCP](../11-agentic-protocols/README.md) bir aktarım yöntemidir, bulut hizmeti değildir. Bir MCP sunucusu `stdio` üzerinde yerel bir işlem olarak çalışıp standart protokol üzerinden ajana araçlar sunabilir. Böylece dosya sistemi erişimi, git işlemleri ve veritabanı sorguları gibi giderek büyüyen MCP sunucusu ekosistemini tamamen çevrimdışı kullanabilirsiniz.

Güvenlik yaklaşımı bulut ortamındakinden farklıdır, ancak güvenlik ortadan kalkmaz: yerel bir MCP sunucusu hâlâ kullanıcınızın izinleriyle çalışır. Bu nedenle erişebileceği kapsamı (tüm ana klasörünüz yerine bir proje dizinini) sınırlayın ve çıktılarını doğrulanması gereken girdiler olarak değerlendirin.

## Hibrit Bulut ve Yerel Kullanım Örüntüleri

Yerel öncelikli yaklaşım, yalnızca yerel kullanım anlamına gelmez. Olgun sistemler hassasiyete ve zorluğa göre yönlendirme yapar:

| Durum | Nerede çalışır |
| --- | --- |
| Hassas kod/veri veya çevrimdışı kullanım | **Yerel SLM** |
| Basit, kapsamı sınırlı görev | **Yerel SLM** (ucuz, hızlı) |
| Hassas olmayan veriler üzerinde zorlu, çok adımlı akıl yürütme | **Bulut modeli** |
| Kesinti sırasında her şey | **Yerel SLM** (sorunsuz yedekleme) |

Bu, Ders 16'daki **model yönlendirme** fikrini yansıtır — tek fark, "modellerden" birinin artık kendi makineniz olmasıdır. Sağlam bir tasarım, bulut kullanılamadığında yerel modele geçer; böylece ajan tamamen başarısız olmak yerine daha düşük kalitede çalışır.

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

## Uygulamalı Laboratuvar: Yerel Bir Mühendislik Asistanı

[`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) dosyasını açıp içindeki adımları izleyin. Tamamen iş istasyonunuzda çalışan ve şunları yapabilen **yerel bir mühendislik asistanı** oluşturacaksınız:

1. **Araçları çağırma** — Foundry Local üzerinden Qwen işlev çağırma özelliğiyle.
2. **Yerel dosya işlemleri yapma** — bir proje dizinindeki dosyaları listeleme ve okuma.
3. **Kodu analiz etme** — bir kaynak dosyasına ilişkin temel ölçümleri raporlama.
4. **Belgelerde arama yapma** — Chroma ile bir belgeler klasöründe yerel RAG.
5. **MCP kullanma** — yerel bir MCP sunucusuna bağlanma (yapılandırılmamışsa sorunsuz biçimde atlama).

Hiçbir aşamada bulut çıkarımı kullanılmaz.

### Adım Adım İnceleme

Asistan, OpenAI uyumlu uç nokta üzerinden Foundry Local'a bağlanır; bu nedenle ajan kodu bulut derslerindekine neredeyse tamamen benzer — yalnızca istemci değişir:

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

Araçlar, kapsamı bir proje diziniyle sınırlandırılmış sıradan Python işlevleridir:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Korumalı alan denetimine dikkat edin — yerel ortamda bile rastgele yolları okuyan bir araç risk oluşturur. Not defteri, her aracın kapsamını tek bir proje köküyle sınırlar.

## Bilgi Kontrolü

Ödeve geçmeden önce anlayışınızı sınayın.

**1. Bulut yerine yerel bir ajan çalıştırmak için iki somut neden belirtin.**

<details>
<summary>Yanıt</summary>

Şunlardan herhangi ikisi: **gizlilik** (kod ve veriler makineden asla ayrılmaz), **maliyet** (token başına çıkarım ücreti yoktur) ve **çevrimdışı çalışma yeteneği** (ağ olmadan — uçakta, güvenli bir tesiste veya kesinti sırasında çalışır). Verilerin cihaz dışına gönderilmesini yasaklayan düzenleyici/mevzuat uyumluluğu kısıtlamaları, gizlilik gereksiniminin yaygın nedenlerindendir.
</details>

**2. Yerel bir ajanda SLM ile araçları arasında önerilen iş bölümü nedir ve neden?**

<details>
<summary>Yanıt</summary>

**Orkestrasyonu** SLM'ye bırakın (hangi aracın, hangi bağımsız değişkenlerle çağrılacağına karar vermek), **ağır işleri** ise araçlara bırakın (dosyaları okumak, belgeleri getirmek, sonuçları hesaplamak). SLM'ler araç seçimi gibi kapsamı sınırlı kararlarda güçlü, geniş kapsamlı bilgide ve uzun, çok adımlı akıl yürütmede ise daha zayıftır; bu nedenle araçlardan yararlanmak onların güçlü yönlerine uygundur.
</details>

**3. Foundry Local ile bulut ajanı kodunu yeniden kullanmayı mümkün kılan nedir?**

<details>
<summary>Yanıt</summary>

Foundry Local, **OpenAI uyumlu bir HTTP uç noktası** sunar. OpenAI SDK'sı ve Agent Framework'ün OpenAI istemcisi, yalnızca `base_url` değerini değiştirerek (ve yerel bir yer tutucu API anahtarı kullanarak) onunla çalışır. Ajan kodunun geri kalan her şeyi aynı kalır.
</details>

**4. Neden herhangi bir SLM yerine özellikle Qwen işlev çağırma modelini kullanıyoruz?**

<details>
<summary>Yanıt</summary>

Çünkü bir ajanın güvenilir, düzgün biçimlendirilmiş **araç çağrıları** üretmesi gerekir. Birçok SLM sohbet edebilir ancak hatalı veya tutarsız araç çağrısı yapıları üretir. Qwen modelleri işlev çağırma için eğitilmiştir ve tutarlı araç çağrıları üretir; yerel bir sohbet modelini çalışan bir yerel ajana dönüştüren de budur.
</details>

**5. Yerel RAG iş hattında hangi bileşenler makinede çalışır?**

<details>
<summary>Yanıt</summary>

Tüm bileşenler: gömme modeli, vektör veritabanı (Chroma, diskte), erişim adımı ve SLM. Belgeler yerelde gömülür, yerelde saklanır, yerelde getirilir ve yerel bir model tarafından değerlendirilir — hiçbir bileşen buluta erişmez.
</details>

**6. Yerel bir MCP sunucusu makinenizde çalışıyor. Bu, onu otomatik olarak güvenli yapar mı? Yine de hangi önlemi almalısınız?**

<details>
<summary>Yanıt</summary>

Hayır. Yerel bir MCP sunucusu kullanıcınızın izinleriyle çalışır; dolayısıyla erişebildiğiniz her şeye erişebilir. Erişimini yalnızca ihtiyaç duyduğu alanla sınırlayın (örneğin tüm ana klasörünüz yerine tek bir proje diziniyle) ve çıktılarını bunlara göre işlem yapmadan önce doğrulanması gereken girdiler olarak değerlendirin.
</details>

**7. Yerel bir model içeren makul bir hibrit yönlendirme kuralı açıklayın.**

<details>
<summary>Yanıt</summary>

Hassas veya çevrimdışı istekleri yerel SLM'ye yönlendirin; hız ve maliyet için basit, kapsamı sınırlı görevleri yerel SLM'ye yönlendirin; hassas olmayan veriler üzerindeki zorlu, çok adımlı akıl yürütmeyi bir bulut modeline yönlendirin; bulut kullanılamıyorsa ajanın başarısız olmak yerine sorunsuzca daha düşük kalitede çalışması için yerel SLM'ye geçin. Bu, yerel makinenin modellerden biri olarak yer aldığı model yönlendirmesidir (Ders 16).
</details>

**8. Bu dersteki yerel ajanı çalıştırmak için gerçekçi en düşük RAM miktarı nedir ve daha fazla RAM ne sağlar?**

<details>
<summary>Yanıt</summary>

Yaklaşık **8 GB** gerçekçi bir alt sınırdır; 16 GB ve üzeri rahat kullanım sağlar. Daha fazla RAM, daha büyük ve yetenekli modeller çalıştırmanıza ve bellekte daha fazla bağlam tutmanıza olanak tanır. GPU veya NPU çıkarımı hızlandırır ancak gerekli değildir — hızlandırıcı yoksa Foundry Local bir CPU derlemesi seçer.
</details>

## Ödev

Yerel mühendislik asistanını, seçtiğiniz küçük bir proje için **yerel bir belge inceleyicisine** dönüştürün (isterseniz bu deponun ders klasörlerinden birini kullanın).

Gönderiniz şunları içermelidir:

1. **Gerçek bir belge/kod klasörünü** Chroma'ya dizinleyin (en az beş dosya).
2. **`find_todos` aracını ekleyin**; projeyi `TODO`/`FIXME` yorumları için tarasın ve bunları dosya ve satır numarasıyla birlikte döndürsün — `read_file` ile aynı korumalı alan denetimini koruyarak.
3. **Temsilciye üç soru sorun** ve onu araçları birleştirmeye zorlayın: saf bir RAG sorusu, belirli bir dosyanın okunmasını gerektiren bir soru ve TODO'ların bulunmasını gerektiren bir soru.
4. **Ölçün**: üç yanıtın her biri için süreyi ölçün ve bunları bir Markdown hücresine not edin. Gecikmenin amaçladığınız iş akışı için kabul edilebilir olup olmadığını yorumlayın.

Ardından, bu inceleyici için **neleri buluta taşıyacağınız, neleri yerel tutacağınız** ve nedenleri hakkında kısa bir paragraf yazın. Değerlendirmeniz, yerel bileşenlerin doğru şekilde birbirine bağlanıp bağlanmadığına ve hibrit akıl yürütmenizin tutarlı olup olmadığına dayanır — model kalitesine değil.

## Özet

Bu derste tamamen kendi makinenizde çalışan bir temsilci oluşturdunuz:

- **SLM'ler** gizlilik, maliyet ve çevrimdışı çalışma karşılığında kapsamdan ödün verir — ve tüm bilgiyi kendileri taşımak yerine **araçları düzenlediklerinde** öne çıkarlar.
- **Foundry Local**, modelleri cihaz üzerinde **OpenAI uyumlu bir uç nokta** aracılığıyla sunar; böylece bulut temsilcisi kodunuz tek satırlık bir değişiklikle aktarılabilir.
- **Qwen işlev çağırma modelleri**, güvenilir yerel araç çağrılarını ve dolayısıyla yerel *temsilcileri* mümkün kılar.
- **Yerel RAG** (Chroma) ve **yerel MCP**, temsilciye makineden ayrılmadan yetenek kazandırır.
- **Hibrit kalıplar**, yereli sorunsuz bir yedek seçenek olarak kullanarak hassasiyet ve zorluk düzeyine göre yönlendirme yapmanızı sağlar.

Böylece dağıtım süreci tamamlanır: 16. Ders, temsilcileri Microsoft Foundry'de ölçeklendirirken bu ders onları tek bir iş istasyonuna sığacak şekilde küçülttü. Sonraki derste, dağıtılmış temsilcileri güvende tutmaya odaklanacağız.

## Ek Kaynaklar

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local belgeleri</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry belgeleri</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen işlev çağırma belgeleri</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektör veritabanı</a>

## Önceki Ders

[Ölçeklenebilir Temsilcileri Dağıtma](../16-deploying-scalable-agents/README.md)

## Sonraki Ders

[Yapay Zekâ Temsilcilerini Güvenceye Alma](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->