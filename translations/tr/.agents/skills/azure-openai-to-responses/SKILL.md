---
name: azure-openai-to-responses
license: MIT
---
# Python Uygulamalarını Azure OpenAI Chat Completions'tan Responses API'ye Geçirme

> **KESİN TALİMATLAR — AYNEN UYUN**
>
> Bu beceri, Azure OpenAI Chat Completions kullanan Python kod tabanlarını
> birleşik Responses API'ye geçirir. Bu talimatları eksiksiz uygulayın.
> Parametre eşlemeleri konusunda doğaçlama yapmayın veya API biçimleri uydurmayın.

---

## Tetikleyiciler

Kullanıcı şunları istediğinde bu beceriyi etkinleştirin:
- Bir Python uygulamasını Azure OpenAI Chat Completions'tan Responses API'ye geçirme
- Azure OpenAI'ye karşı en güncel API biçimini kullanacak şekilde Python OpenAI SDK kullanımını yükseltme
- Azure'da Responses gerektiren GPT-5 veya daha yeni modeller için Python kodu hazırlama
- Şundan geçiş yapma: `AzureOpenAI`/`AsyncAzureOpenAI` standart `OpenAI`/`AsyncOpenAI` istemcisine, v1 uç noktasıyla
- Şunlarla ilgili kullanımdan kaldırılma uyarılarını düzeltme: `AzureOpenAI` oluşturucular veya `api_version`

---

## ⚠️ Model Uyumluluğu — ÖNCE KONTROL EDİN

> **Geçiş yapmadan önce Azure OpenAI dağıtımınızın Responses API'yi desteklediğini doğrulayın.**

### 1. Dağıtımınızda hızlı test yapın (en hızlı yöntem)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Not**: `max_output_tokens` şunun **minimumu 16'dır** Azure OpenAI'de. 16'nın altındaki değerler 400 hatası döndürür. Hızlı testlerde 50+ kullanın.

Bu işlem 404 döndürürse dağıtımın modeli henüz Responses'ı desteklemiyordur — aşağıdaki başvuruyu kontrol edin veya desteklenen bir modelle yeniden dağıtın.

### 2. Bölgenizdeki kullanılabilir modelleri kontrol edin (önerilen)

Belirli bölgenizde Responses API desteği bulunan modelleri görmek için yerleşik model uyumluluk aracını çalıştırın:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Bu işlem Azure ARM'i canlı olarak sorgular ve bir uyumluluk matrisi gösterir — hangi modellerin Responses'ı, yapılandırılmış çıktıyı, araçları vb. desteklediğini görürsünüz. Sonuçları daraltmak için `--filter gpt-5.1,gpt-5.2` kullanın veya `--json` betik yazmak için kullanın.

### 3. Model desteğine ilişkin başvurunun tamamı

- **Canlı sorgu**: `python migrate.py models` (yukarıya bakın — bölgeye özeldir ve her zaman günceldir)
- **Kullanılabilirliğe göz atın**: [Model özeti tablosu ve bölge kullanılabilirliği](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Hızlı başlangıç ve yönergeler**: **https://aka.ms/openai/start**

### ⚠️ Eski modellerin sınırlamaları

> **UYARI**: Eski modeller (şundan önceki modeller `gpt-4.1`) Responses API özelliklerinin tümünü tam olarak desteklemeyebilir.
>
> Eski modellerle ilgili bilinen sınırlamalar:
> - **`reasoning` parametresi**: Akıl yürütme yapmayan birçok modelde desteklenmez. Yalnızca `reasoning` özgün kodda zaten varsa geçiş sırasında koruyun.
> - **`seed` parametresi**: Responses API'de hiç desteklenmez — tüm isteklerden kaldırın.
> - **Yapılandırılmış çıktı, `text.format`**: üzerinden eski modeller JSON şemalarını güvenilir biçimde uygulamayabilir. `strict: true` JSON şemalarını güvenilir biçimde uygulamayabilir.
> - **Araç düzenleme**: GPT-5+ araç çağrılarını iç akıl yürütmenin bir parçası olarak düzenler. Responses kullanan eski modeller çalışmaya devam eder, ancak bu derin tümleştirmeye sahip değildir.
> - **Sıcaklık kısıtlamaları**: Şuna geçiş yaparken `gpt-5`, temperature parametresi atlanmalı veya `1`olarak ayarlanmalıdır. Eski modellerde böyle bir kısıtlama yoktur.

### O serisi akıl yürütme modelleri (o1, o3-mini, o3, o4-mini)

O serisi modellerin kendine özgü parametre kısıtlamaları vardır. O serisi modelleri hedefleyen uygulamaları geçirirken:

- **`temperature`**: Şu olmalıdır: `1` (veya atlanmalıdır). O serisi modeller başka değerleri kabul etmez.
- **`max_completion_tokens` → `max_output_tokens`**: Azure'a özgü `max_completion_tokens` kullanan uygulamalar şuna geçmelidir: `max_output_tokens`. Yüksek değerler ayarlayın (4096+) çünkü akıl yürütme belirteçleri sınıra dahildir.
- **`reasoning_effort`**: Uygulama şunu kullanıyorsa: `reasoning_effort` (düşük/orta/yüksek), koruyun — Responses API, O serisi modeller için bu parametreyi destekler.
- **Akış davranışı**: O serisi modeller, metin delta etkinliklerini göndermeden önce akıl yürütme tamamlanana kadar çıktıyı arabelleğe alabilir. Akış yine de çalışır, ancak ilk `response.output_text.delta` GPT modellerine kıyasla daha uzun bir gecikmeyle gelebilir.
- **`top_p`**: O serisinde desteklenmez — varsa kaldırın.
- **Araç kullanımı**: O serisi modeller, Responses API üzerinden GPT modelleriyle aynı şekilde araçları destekler; ancak araç çağrısı düzenleme kalitesi modele göre değişir.

**Eylem — model hakkında proaktif bilgilendirme**: Tarama aşamasında uygulamanın hangi modeli hedeflediğini kontrol edin (dağıtım adları, ortam değişkenleri, yapılandırma). Model şu tarihten önceyse: `gpt-4.1` (gpt-4.1+ değil), kullanıcıya proaktif olarak şunları bildirin:
- Geçiş, mevcut modellerinde temel metin, sohbet, akış ve araçlar için çalışacaktır.
- Daha yeni modeller (`gpt-5.1`, `gpt-5.2`) daha iyi araç düzenleme, yapılandırılmış çıktı uygulama, akıl yürütme ve bölgeler arası kullanılabilirlik sunar.
- Hazır olduklarında dağıtımlarını yükseltmeyi değerlendirmeliler — bu, geçişi engellemez.

Model sürümüne bağlı olarak geçişi engellemeyin veya reddetmeyin. Bilgilendirme amaçlıdır.

### GitHub Models Responses API'yi DESTEKLEMEZ

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API'yi desteklemez.**

Kod tabanında GitHub Models için bir kod yolu varsa (şunu arayın: `base_url` şuna işaret eden `models.github.ai` veya `models.inference.ai.azure.com`), **geçiş sırasında tamamen kaldırın. Responses API için Azure OpenAI, OpenAI veya uyumlu bir yerel uç nokta gerekir** geçiş sırasında tamamen kaldırın. Responses API için Azure OpenAI, OpenAI veya uyumlu bir yerel uç nokta gerekir (ör. Responses desteği olan Ollama).

Tarama sırasında yapılacaklar:
- Kaldırılacak GitHub Models kod yollarını işaretleyin.

---

## Çerçeve Geçişi

Birçok uygulama OpenAI'nin üzerinde daha üst düzey çerçeveler kullanır. Bunları geçirirken yalnızca temel OpenAI çağrıları değil, çerçevenin kendi API'si de değişir.

### Microsoft Agent Framework (MAF)

**Önce MAF sürümünüzü kontrol edin** — geçiş, MAF 1.0.0+ mı yoksa 1.0.0 öncesi beta/rc sürümünde mi olduğunuza bağlıdır.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **zaten Responses API'yi kullanır** — geçiş gerekmez. Kod tabanı eski sürümü `OpenAIChatCompletionClient` (kullanıyorsa, bu sürüm `chat.completions.create`)kullanır; bunu şununla değiştirin: `OpenAIChatClient`.

| Önce | Sonra |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Sürümünüzü kontrol etmek için: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 öncesi (beta/rc sürümleri)

MAF'ın 1.0.0 öncesi sürümlerinde, `OpenAIChatClient` Chat Completions kullanıyordu. Şuna yükseltin: `agent-framework-openai>=1.0.0` ; burada `OpenAIChatClient` varsayılan olarak Responses API'yi kullanır.

Başka değişiklik gerekmez — `Agent` ve araç API'leri aynı kalır.

### LangChain (`langchain-openai`)

Ekle `use_responses_api=True` şuna `ChatOpenAI()`. Ayrıca yanıt erişimini şundan şuna güncelleyin: `.content` şuna `.text`.

| Önce | Sonra |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Öncesi ve sonrası için eksiksiz/kod örnekleri için şuraya bakın: [cheat-sheet.md](./references/cheat-sheet.md).

---

## Ön Uç Geçişi Yönergeleri

> **Responses API sunucu tarafıyla ilgilidir.** Python arka ucunuzu geçirin; arka ucunuz yalnızca ince bir aktarma katmanı değilse ön ucun HTTP sözleşmesi değişmeden kalmalıdır — böyle bir durumda çeviri katmanını ortadan kaldırmak için Responses istek biçimini benimsemeyi değerlendirin. Ön uç OpenAI'yi doğrudan istemci tarafı anahtarıyla çağırıyorsa, bu çağrıları önce bir arka uca taşıyın.

### `@microsoft/ai-chat-protocol` kullanımdan kaldırılma

Şu `@microsoft/ai-chat-protocol` npm paketi kullanımdan kaldırılmıştır ve şununla değiştirilmelidir: [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Ön uçta bununla karşılaşırsanız:

1. CDN script etiketini değiştirin:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Şunu kaldırın: `AIChatProtocolClient` örneklemesini (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Şunu değiştirin: `client.getStreamedCompletion(messages)` arka uca doğrudan `fetch()` çağrıyla.
4. Şunu değiştirin: `for await (const response of result)` şununla `for await (const chunk of readNDJSONStream(response.body))`.
5. Özellik erişimini şundan şuna güncelleyin: `response.delta.content` / `response.error` şuna `chunk.delta.content` / `chunk.error`.

---

## Hedefler

- Azure OpenAI'ye karşı Chat Completions veya eski Completions kullanan tüm Python çağrı noktalarını belirleyin.
- Python kod tabanı için bir geçiş planı ve sıralaması önerin.
- Responses API'ye geçmek için güvenli ve asgari değişiklikleri uygulayın.
- Çağıranları Responses çıktı şemasını kullanacak şekilde güncelleyin; geriye dönük uyumluluk sarmalayıcıları kullanmayın.
- Testleri çalıştırın/ve lint kontrollerini yapın; geçişin yol açtığı önemsiz sorunları düzeltin.
- Küçük, gözden geçirilebilir değişiklik kümeleri hazırlayın ve farkları içeren bir son özet sunun (commit etmeyin).

---

## Güvenlik Sınırları

- Yalnızca git çalışma alanı içindeki dosyaları değiştirin. Dışarıya asla yazmayın.
- Geriye dönük uyumluluk geçici çözümlerini korumayın; kodu yeni API biçimine geçirin.
- Eski sürüme ait/geçiş yorumları veya yedek dosyalar bırakmayın.
- Daha önce akış kullanılıyorsa akış semantiğini koruyun; aksi durumda akışsız kullanın.
- Onay modundaysa komutları veya ağ çağrılarını çalıştırmadan önce onay isteyin.
- Şunu çalıştırmayın: `git add`/`git commit`/`git push`; yalnızca çalışma ağacında düzenlemeler yapın.

---

## Adım 0: Azure OpenAI İstemci Geçişi (Ön koşul)

Kod tabanı şunları kullanıyorsa: `AzureOpenAI` veya `AsyncAzureOpenAI` oluşturucularını, önce standart `OpenAI` / `AsyncOpenAI` oluşturucularına geçin. Azure'a özgü oluşturucular kullanımdan kaldırılmıştır; `openai>=1.108.1`.

### Neden v1 API yolu?

Yeni `/openai/v1` uç noktası standart `OpenAI()` istemcisini kullanır; `AzureOpenAI()`yerine geçer, `api_version` parametresi gerektirmez ve OpenAI ile Azure OpenAI'de aynı şekilde çalışır. Aynı istemci kodu geleceğe hazırdır — sürüm yönetimi gerekmez.

### Temel değişiklikler

| Önce | Sonra |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Tamamen kaldır |

### Temizlik kontrol listesi

- Şunu kaldırın: `api_version` istemci oluşturma işlemindeki bağımsız değişkeni.
- Şunu kaldırın: `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` ortam değişkenlerini `.env`uygulama ayarlarından ve Bicep/altyapı dosyalarından.
- Şunu yeniden adlandırın: `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` şurada `.env`uygulama ayarlarında, Bicep'te/altyapıda ve test fikstürlerinde (standart Azure Identity SDK kuralı).
- Şunların `openai>=1.108.1` içinde `requirements.txt` veya `pyproject.toml`.

### Ortam değişkeni geçişi

| Eski ortam değişkeni | İşlem | Notlar |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Kaldır** | Hayır `api_version` v1 uç noktasıyla gerekmez |
| `AZURE_OPENAI_API_VERSION` | **Kaldır** | Yukarıdakiyle aynı |
| `AZURE_OPENAI_CLIENT_ID` | **Yeniden adlandır** → `AZURE_CLIENT_ID` | Şunun için standart Azure Identity SDK kuralı: `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Koru** | Oluşturma için hâlâ gerekli: `base_url` oluşturma |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Koru** | Şu şekilde kullanılır: `model` parametresi olarak `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Koru** | Şu şekilde kullanılır: `api_key` anahtar tabanlı kimlik doğrulaması için |

İstemci kurulum kodu örnekleri için (senkron, asenkron, EntraID, API anahtarı, çok kiracılı), şuraya bakın: [cheat-sheet.md](./references/cheat-sheet.md).

---

## Adım 1: Eski Çağrı Noktalarını Bulma

Şunu çalıştırın: [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) geçiş gerektiren tüm çağrı noktalarını bulmak için betik:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Ya da bu aramaları elle yapın — bulunan her eşleşme bir geçiş hedefidir:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Sezgisel kurallar (tespit etme ve yeniden yazma)

- **Chat Completions istemcisi**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure istemci oluşturucuları**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Araçlar**: iç içe biçimdeki işlev çağrısı aracı tanımlarını (`{"type": "function", "function": {"name": ...}}`) düz Responses biçimine dönüştürün (`{"type": "function", "name": ...}`); şunu kullanın: `tool_choice`; araç sonuçlarını şu şekilde döndürün: `{"type": "function_call_output", "call_id": ..., "output": ...}` öğeleri (değil `{"role": "tool", ...}`).
- **Araç çağrısı gidiş-dönüşleri**: model işlev çağrıları döndürdüğünde, konuşmaya `response.output` öğelerini (elle hazırlanmış bir `{"role": "assistant", "tool_calls": [...]}` sözlük), ardından her sonuç için `function_call_output` öğelerini ekleyin.
- **Few-shot araç örnekleri**: konuşma sabit kodlanmış araç çağrısı örnekleri içeriyorsa bunları `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` öğelerine dönüştürün. Kimlikler şu değerle başlamalıdır `fc_`.
- **`pydantic_function_tool()`**: bu yardımcı yine de eski iç içe biçimi oluşturur ve **uyumlu değildir** ile `responses.create()`. Elle araç tanımlarıyla veya düzleştirme sarmalayıcısıyla değiştirin.
- **Çok turlu**: uygulamada konuşma geçmişini koruyun; önceki turları şu yolla aktarın: `input` öğeleri.
- **Biçimlendirme**: Chat'in üst düzey `response_format` alanını `text.format` Responses'ta kullanın. Kanonik biçim: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **İçerik öğeleri**: Chat'teki `content[].type: "text"` öğelerini Responses'taki `content[].type: "input_text"` kullanıcı/ve sistem turları için değiştirin.
- **Görüntü içerik öğeleri**: Chat'teki `content[].type: "image_url"` öğelerini Responses'taki `content[].type: "input_image"`ile değiştirin. Değişen `image_url` alanı, iç içe bir nesneden `{"url": "..."}` düz bir dizeye dönüşür. Önce/sonra/örnekleri için kısa başvuruya bakın.
- **Akıl yürütme çabası**: **yalnızca `reasoning` özgün kodda zaten varsa taşıyın**.
- **İçerik filtresi hatalarının işlenmesi**: hata gövdesinin yapısı değişti. Chat Completions `error.body["innererror"]["content_filter_result"]` (tekil)kullanırken Responses API `error.body["content_filters"][0]["content_filter_results"]` (bir dizi içinde çoğul)kullanır. Şuna erişen kod `innererror` hatası verir `KeyError`. Yeni yolu kullanacak şekilde yeniden yazın.
- **Ham HTTP çağrıları**: uygulama Azure OpenAI REST API'sini doğrudan çağırıyorsa (şunlar üzerinden `requests`, `httpx`vb.) şunu kullanarak `/openai/deployments/{name}/chat/completions?api-version=...`şuna göre yeniden yazın `/openai/v1/responses`. İstek gövdesi değişir: `messages` → `input`ekleyin `max_output_tokens` ve `store: false`kaldırın `api-version` sorgu parametresini. Yanıt gövdesi değişir: `choices[0].message.content` → `output[0].content[0].text` (not: `output_text` ham REST JSON'da bulunmayan, SDK'nın sağladığı bir kolaylık özelliğidir).

---

## 2. Adım: Geçişi Uygulayın

### Geçiş notları (Chat Completions → Responses)

- **Geçiş nedeni**: Responses, metin, araçlar ve akış için birleştirilmiş API'dir; Chat Completions eski bir API'dir. GPT-5 ile en iyi performans için Responses gereklidir.
- **HTTP**: Azure uç noktası şundan `/openai/deployments/{name}/chat/completions` şuna geçer: `/openai/v1/responses`.
- **Alanlar**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` değişmeden kalır.
- **Biçimlendirme**: `response_format` → `text.format` uygun bir nesneyle
- **İçerik öğeleri**: Chat'teki `content[].type: "text"` öğelerini Responses'taki `content[].type: "input_text"` sistem/ve kullanıcı turları için değiştirin.
- **Görüntü içerik öğeleri**: Chat'teki `content[].type: "image_url"` öğelerini Responses'taki `content[].type: "input_image"`ile değiştirin. Şunu düzleştirin: `image_url` alanını `{"image_url": {"url": "..."}}` şuna dönüştürün: `{"image_url": "..."}` (düz bir dize — HTTPS URL'si veya `data:image/...;base64,...` data URI).

### Parametre eşleme başvurusu

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (öğe dizisi) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (nesne) |
| `temperature` | `temperature` (değişmeden) |
| `stop` | `stop` (değişmeden) |
| `frequency_penalty` | `frequency_penalty` (değişmeden) |
| `presence_penalty` | `presence_penalty` (değişmeden) |
| `tools` / işlev çağırma | `tools` (değişmeden) |
| `seed` | **Kaldır** (desteklenmiyor) |
| `store` | `store` (şuna ayarlanır: `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (düz dize) |

Önce/sonra eksiksiz kod/örnekleri için bkz. [cheat-sheet.md](./references/cheat-sheet.md).

Test altyapısı geçişi (sahte nesneler, anlık görüntüler, doğrulamalar)için bkz. [test-migration.md](./references/test-migration.md).

Sorun giderme ve dikkat edilmesi gereken noktalar için bkz. [troubleshooting.md](./references/troubleshooting.md).

---

## Veri Saklama ve Durum

- Şunu ayarlayın: `store: false` tüm Responses isteklerinde.
- Önceki ileti kimliklerine veya sunucuda saklanan bağlama güvenmeyin; durumu istemci tarafında yönetin ve meta verileri en aza indirin.

---

## Kabul Ölçütleri

### Kod düzeyindeki geçiş koşulları (tümünün geçmesi gerekir)

- [ ] Şu ifade için sıfır eşleşme: `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` geçiş yapılan dosyalarda.
- [ ] Şu ifade için sıfır eşleşme: `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — tüm oluşturucular şunu kullanır: `OpenAI`/`AsyncOpenAI` v1 uç noktasıyla.
- [ ] Şu ifade için sıfır eşleşme: `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models kod yolları kaldırıldı.
- [ ] Şu ifade için sıfır eşleşme: `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ kodu şunu kullanır: `OpenAIChatClient` (Responses API kullanan). 1.0.0 öncesi sürümlerde şuna yükseltin: `agent-framework-openai>=1.0.0`.
- [ ] Tüm `ChatOpenAI(...)` çağrıları şunları içerir: `use_responses_api=True`.
- [ ] Şu ifade için sıfır eşleşme: `rg "choices\[0\]"` — tüm yanıt erişimleri şunu kullanır: `resp.output_text` veya Responses çıktı şemasını.
- [ ] Üst düzeyde `response_format` bulunmaz; tüm yapılandırılmış çıktılar şunları kullanır: `text={"format": {...}}`.
- [ ] `openai>=1.108.1` ve `azure-identity` içinde `requirements.txt` veya `pyproject.toml`; bağımlılıklar yeniden yüklendi.
- [ ] `store=False` her `responses.create` çağrısında ayarlanır.
- [ ] İstemci oluşturulurken `api_version` bulunmaz; `AZURE_OPENAI_API_VERSION` ortam dosyalarından ve altyapıdan kaldırıldı.

### Test altyapısı geçiş koşulları (tümünün geçmesi gerekir)

- [ ] Şu ifade için sıfır eşleşme: `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Şu ifade için sıfır eşleşme: `rg "_azure_ad_token_provider" tests/` — doğrulamalar şunu denetleyecek şekilde güncellendi: `isinstance(client, AsyncOpenAI)` veya `base_url`.
- [ ] Şu ifade için sıfır eşleşme: `rg "prompt_filter_results|content_filter_results" tests/` — Azure'a özgü filtre sahte nesneleri kaldırıldı.
- [ ] Sahte nesne fikstürleri şunu kullanır: `kwargs.get("input")` şunu değil: `kwargs.get("messages")`.
- [ ] Anlık görüntü / altın dosyaları Responses akış biçimine göre güncellendi (yok `choices[0]`, `function_call`, `logprobs`vb.).
- [ ] `pytest` tüm test güncellemelerinden sonra sıfır hatayla geçer.

### Davranışsal geçiş koşulları (elle veya test düzeneği aracılığıyla doğrulayın)

- [ ] **Temel tamamlama**: akışsız `responses.create` boş olmayan bir değer döndürür `output_text`.
- [ ] **Akış eşliği**: özgün kod akış kullandıysa, geçirilmiş kod da akış kullanır ve boş olmayan delta içeren `response.output_text.delta` olaylar üretir.
- [ ] **Yapılandırılmış çıktı**: kullanılıyorsa `text.format` ile `json_schema`, `json.loads(resp.output_text)` başarılı olur ve şemayla eşleşir.
- [ ] **Araç çağrısı döngüsü**: araçlar kullanılıyorsa model araç çağrıları gönderir, uygulama bunları yürütür ve takip isteği nihai bir `output_text` (sonsuz döngü olmadan).
- [ ] **Eşzamansızlık eşliği**: kullanıldıysa, `AsyncAzureOpenAI` eşdeğeri `AsyncOpenAI` ile çalışır `await`.
- [ ] **Hata oranı**: ön geçiş temel değerine kıyasla yeni 400 veya/401/404 hatası yoktur.

### Teslimatlar

- Özet; düzenlenen dosyaları, eski çağrı noktalarının önceki/ve sonraki sayılarını ve sonraki adımları içerir.
- Değişiklikler yalnızca çalışma ağacındaki düzenlemelerdir (commit yoktur).

---

## SDK Sürüm Gereksinimleri

| Paket | En Düşük Sürüm |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | En son (EntraID kimlik doğrulaması için) |

---

## Kaynaklar

- [Kısa Başvuru — tüm kod parçacıkları](./references/cheat-sheet.md)
- [Test Geçişi — sahte nesneler, anlık görüntüler, doğrulamalar](./references/test-migration.md)
- [Sorun Giderme — hatalar, risk tablosu, dikkat edilmesi gerekenler](./references/troubleshooting.md)
- [detect_legacy.py — otomatik tarayıcı](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Başlangıç Seti](https://aka.ms/openai/start)
- [Azure OpenAI Responses API belgeleri](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API sürüm yaşam döngüsü](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API başvurusu](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->