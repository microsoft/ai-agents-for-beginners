# Sorun Giderme, Risk Tablosu ve Dikkat Edilmesi Gerekenler

## 400 Hatalarını Giderme

| Hata | Çözüm |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Araç tanımı eski Chat Completions iç içe biçimini kullanıyor | Şu biçimden düzleştirin: `{"type": "function", "function": {"name": ...}}` şu biçime `{"type": "function", "name": ..., "parameters": ...}` — name, description ve parameters üst düzeyde olmalı |
| `unknown_parameter: input[N].tool_calls` | Çok turlu araç sonuçları eski Chat Completions biçimini kullanıyor | Şunu `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` şununla değiştirin: `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool eksik `required` dizisi | Şu durumda `strict: true`, tüm özellikler şurada listelenmeli: `required` ve `additionalProperties: false` şu değere ayarlanmalı |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool eksik `additionalProperties: false` | Şunu ekleyin: `"additionalProperties": false` parameters nesnesine |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID yanlış öneke sahip | İşlev çağrısı ID'leri şu şekilde başlamalıdır: `fc_` (ör. `fc_example1`), değil `call_` |
| `missing_required_parameter: text.format.name` | Şunu ekleyin: `"name"` format sözlüğüne anahtarı (ör. `"name": "Output"`) |
| `invalid_type: text.format` | Şunun `text.format` şu anahtarlarla bir sözlük olduğundan emin olun: `type`, `name`, `strict`, `schema` — bir dize değil |
| `invalid input content type` | Şunu kullanın: `input_text`/`output_text` Chat yerine içerik türleri `text` |
| `invalid input content type` (image) | Görüntü içeriği hâlâ şunu kullanıyor: `"type": "image_url"` | Şununla değiştirin: `"type": "input_image"` |
| `Expected object, got string` üzerindeki `image_url` | `image_url` hâlâ iç içe bir nesne `{"url": "..."}` | Düz bir dizeye düzleştirin: `"image_url": "https://..."` veya `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` için `max_output_tokens` | En düşük değer **16** Azure OpenAI'da. Testler için 50+, üretim için 1000+ kullanın. |
| `429 Too Many Requests` akış sırasında | Hız sınırına takıldı. Akış işlemini şu yapıya alın: `try/except`, ön yüze hata JSON'u gönderin ve yeniden deneme gecikmesini uygulayın/yeniden dene. |
| `KeyError: 'innererror'` içerik filtresi hatasında | Responses API'de içerik filtresi hata gövdesinin yapısı değişti | Chat Completions şunu kullanıyordu: `error.body["innererror"]["content_filter_result"]`; Responses API şunu kullanıyor: `error.body["content_filters"][0]["content_filter_results"]` (çoğul biçimde, bir dizi içinde). Tüm `innererror` erişimlerini yeniden yazın. |

---

## Geçiş Risk Tablosu

| Belirti | Olası Hata | Çözüm |
|---------|---------------|-----|
| Boş `output_text` / kesilmiş yanıt | `max_output_tokens` reasoning modelleri için çok düşük | Şunu ayarlayın: `max_output_tokens=1000` veya daha yüksek — reasoning token'ları sınıra dahildir |
| `400 invalid_type: text.format` | Şu aktarıldı: `response_format` dize yerine `text.format` sözlük | Şunu kullanın: `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` üzerinde `/openai/v1/responses` | Yanlış `base_url` — şu son ek eksik: `/openai/v1/` son eki | Şunun bulunduğundan emin olun: `base_url=f"{endpoint}/openai/v1/"` (sonunda eğik çizgiyle) |
| `401 Unauthorized` şuna geçtikten sonra: `OpenAI()` | `api_key` ayarlanmamış veya token sağlayıcısı doğru aktarılmamış | EntraID için: `api_key=token_provider` (çağrılabilir nesneyi). API anahtarı için: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model şunu döndürüyor: `deployment not found` | `model` parametresi Azure dağıtım adınızla eşleşmiyor | Şunu kullanın: `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — bu model adı değil, dağıtım adıdır |
| `json.loads(resp.output_text)` şunu oluşturuyor: `JSONDecodeError` | Şema uygulanmıyor veya model strict JSON'ı desteklemiyor | Şunun bulunduğundan emin olun: `"strict": True` şemada ve modelin yapılandırılmış çıktıyı desteklediğini doğrulayın |
| Akış hiçbir `delta` olayı üretmiyor | Yanlış olay türü denetleniyor | Şuna göre filtreleyin: `event.type == "response.output_text.delta"`, Chat'in kullandığına değil: `chat.completion.chunk` |
| `400` geçişten sonra görüntü girdisinde hata | Görüntü içerik türü güncellenmemiş | Şunu değiştirin: `"type": "image_url"` → `"type": "input_image"` ve düzleştirin: `"image_url": {"url": "..."}` → `"image_url": "..."` (düz dize) |
| Araç çağrıları sonsuz döngüye giriyor | Takip isteğinde araç sonucu eksik `input` | Bir aracı çalıştırdıktan sonra bir `{"type": "function_call_output", "call_id": ..., "output": ...}` öğesini şuna ekleyin: `input` sonraki istekte |
| `temperature` GPT-5 veya o-serisi ile hata | Açıkça belirtilmiş `temperature` 1 dışında bir değer | Kaldırın: `temperature` veya şuna ayarlayın: `1` GPT-5 ve o-serisi modeller için (o1, o3-mini, o3, o4-mini) |
| `top_p` o-serisi ile hata | `top_p` desteklenmiyor | Kaldırın: `top_p` o-serisi modeller hedeflenirken |
| `max_completion_tokens` tanınmadı | Azure'a özgü parametre kullanılıyor | Şununla değiştirin: `max_completion_tokens` şununla: `max_output_tokens`. o-serisi için 4096+ olarak ayarlayın (reasoning token'ları sınıra dahildir). |
| Boş/o-serisi için kesilmiş çıktı | `max_output_tokens` çok düşük | O-serisi, reasoning token'larını dahili olarak kullanır. Şunu ayarlayın: `max_output_tokens=4096` veya daha yüksek — 500–1000 değil. |
| `400 integer_below_min_value` için `max_output_tokens` | Değer 16'nın altında | Azure OpenAI şu değeri zorunlu kılar: `max_output_tokens >= 16`. Duman testleri için 50+, üretim için 1000+ kullanın. |
| `429 Too Many Requests` akış ortasında | Azure OpenAI hız sınırı uyguladı | Hata işleme olmadan akış sessizce kesilir. Her zaman şunu bir yapıya alın: `async for event in await coroutine:` ve `try/except` gönderin: `{"error": str(e)}` ön yüze. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Yanlış kiracı veya oturum açılmamış | Şunu açıkça aktarın: `tenant_id=os.getenv("AZURE_TENANT_ID")` Açıkça aktarın. Şunu yerel olarak çalıştırın: `azd auth login --tenant <tenant-id>` yerel olarak. |
| `404 Not Found` GitHub Models kullanılıyor (`models.github.ai`) | GitHub Models, Responses API'yi desteklemiyor | GitHub Models kod yolunu tamamen kaldırın. Azure OpenAI, OpenAI veya uyumlu bir yerel uç nokta kullanın (ör. Responses desteği olan Ollama). |
| MAF `OpenAIChatCompletionClient` hâlâ Chat Completions kullanıyor | 1.0.0+ sürümünde eski MAF istemcisi kullanılıyor | MAF 1.0.0+ sürümünde, `OpenAIChatClient` varsayılan olarak Responses API'yi kullanır. Şunu şununla değiştirin: `OpenAIChatCompletionClient` şununla `OpenAIChatClient`. 1.0.0 öncesi sürümler için şu sürüme yükseltin: `agent-framework-openai>=1.0.0`. |
| LangChain aracısı boş dönüyor veya araç çağrılarında başarısız oluyor | `ChatOpenAI` Responses API'yi kullanmıyor | Şunu ekleyin: `use_responses_api=True` şuna `ChatOpenAI(...)`. Ayrıca şunu değiştirin: `.content` → `.text` yanıt iletilerinde. |
| `KeyError: 'innererror'` içerik filtresi hata işleyicisinde | Responses API'de hata gövdesinin yapısı değişti | Şunu yeniden yazın: `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` sarmalayıcısı kaldırıldı; içerik filtresi ayrıntıları artık üst düzey bir `content_filters` dizisinde `content_filter_results` (çoğul biçimde) her girdinin içinde. |
| Şuna yapılan ham HTTP çağrısı: `/openai/deployments/.../chat/completions` 404 döndürüyor | Eski Chat Completions REST uç noktası | URL'yi şu şekilde yeniden yazın: `/openai/v1/responses`. İstek gövdesini değiştirin: `messages` → `input`, şunu ekleyin: `max_output_tokens` + `store: false`, şunu kaldırın: `api-version` sorgu parametresi. Yanıt ayrıştırmasını değiştirin: `choices[0].message.content` → `output[0].content[0].text` (not: `output_text` bir SDK kolaylık özelliğidir, ham REST JSON'unda bulunmaz). |

---

## Dikkat Edilmesi Gerekenler

1. Daha önce konuşma durumu için Chat Completions kullandıysanız, durumu Responses ile kendiniz açıkça yönetin.
2. Şunu tercih edin: `max_output_tokens` eski sürüme göre `max_tokens`.
3. Şuna geçiş yaparken: `gpt-5`, şunun `temperature` belirtilmediğinden veya şu değere ayarlandığından emin olun: `1`.
4. Chat'i şununla değiştirin: `content[].type: "text"` Responses ile `content[].type: "input_text"` kullanıcı/sistem girdileri için.
5. Şunun için: `text.format`uygun bir sözlük sağlayın (ör. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), düz bir dize değil.
6. Şu `seed` parametre Responses'ta desteklenmiyor; isteklerden kaldırın.
7. **Reasoning**: Yalnızca şunu ekleyin: `reasoning` özgün kodda zaten kullanılıyorsa. Şunu eklemeyin: `reasoning` bu parametreye sahip olmayan API çağrılarına — reasoning kullanmayan birçok model bu parametreyi desteklemez.
8. **`max_output_tokens` boyutlandırma**: Reasoning modellerinde (GPT-5-mini, GPT-5, o-serisi), şunu kullanın: `max_output_tokens=4096` veya daha yüksek — 50–1000 değil. Model, görünür çıktıyı oluşturmadan önce dahili olarak reasoning token'ları kullanır; çok düşük sınırlar yanıtların kesilmesine veya boş olmasına neden olur.
9. **O-serisi `max_completion_tokens`**: Özgün kod şunu kullandıysa: `max_completion_tokens` (o-serisi için Azure'a özgü), şununla değiştirin: `max_output_tokens`. Responses API şunu kabul etmez: `max_completion_tokens`.
10. **O-serisi `reasoning_effort`**: Özgün kod şunu kullanıyorsa: `reasoning_effort` (low/medium/high), bunu Responses API çağrısında şuna geçirin: `reasoning={"effort": "<value>"}` Responses API çağrısında.
11. **O-serisi akış gecikmesi**: O-serisi modeller çıktıyı oluşturmadan önce dahili reasoning işlemi yapar. Akış sırasında ilk `response.output_text.delta` olaydan önce daha uzun bir gecikme bekleyin. Bu normaldir — model takılmamış, reasoning yapıyordur.
9. **`_azure_ad_token_provider` kaldırıldı**: `AsyncOpenAI` / `OpenAI` şuna sahip değil: `_azure_ad_token_provider` özniteliği. Bu özniteliğe erişen testler veya kodlar `AttributeError`hatası verir. Token sağlayıcısı şu şekilde aktarılır: `api_key` ve istemci nesnesinden incelenemez.
10. **Snapshot / altın dosyaları**: Test paketi snapshot testi kullanıyorsa, **tüm** Chat Completions akış biçimlerini içeren snapshot dosyaları (`choices[0]`, `content_filter_results`, `function_call`vb.) yeni Responses biçimine güncellenmelidir. Bunu gözden kaçırmak kolaydır ve snapshot onaylama hatalarına neden olur.
11. **Mock monkeypatch yolu**: Monkeypatch hedefi şuradan değişir: `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (veya `Responses.create` senkron için). Eski yolu kullanmak hiçbir etki yaratmaz — mock araya girmez ve testler gerçek API'ye gider veya başarısız olur.
12. **`input` değil `messages`**: Mock işlevleri şunu okumalıdır: `kwargs.get("input")` değil `kwargs.get("messages")`. Responses API şunu kullanır: `input` konuşma geçmişi için.
13. **Ortam değişkeni adlandırması**: Azure Identity SDK şunu kullanır: `AZURE_CLIENT_ID` (şunu değil: `AZURE_OPENAI_CLIENT_ID`) için `ManagedIdentityCredential(client_id=...)`. Testlerde yeniden adlandırın, `.env` dosyalarında, uygulama ayarlarında ve Bicep/altyapısında.
14. **`max_output_tokens` en düşük değer 16'dır**: Azure OpenAI, 16'nın altındaki değerleri şu hatayla reddeder: `400 integer_below_min_value`. Şunu kullanın: `50` duman testleri için, `1000`+ üretim için. Eski `max_tokens` böyle bir alt sınıra sahip değildi.
15. **`tenant_id` için `AzureDeveloperCliCredential`**: Azure OpenAI kaynağı farklı bir kiracıdaysa, **mutlaka** şunu açıkça aktarın: `tenant_id` — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Bunu yapmazsanız kimlik bilgisi sessizce yanlış kiracıyı kullanır ve şu hatayı döndürür: `401`.
16. **Akışta hız sınırı hataları farklı şekilde ortaya çıkar**: Chat Completions'ta 429 hatası genellikle akışın başlamasını engellerdi. Responses API akışında ise 429 hatası **akış ortasında** oluşabilir — eşzamansız yineleyici bir istisna üretir. Akış döngüsünü her zaman şu yapıya alın: `try/except` ve ön yüze hatayı uygun şekilde işleyebilmesi için bir hata JSON satırı gönderin.
17. **Web uygulamalarında akış hata işleme zorunludur**: Şu düzen `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` kritiktir. Bu olmadan SSE/JSONL akışı sunucu tarafındaki herhangi bir hatada sessizce kesilir ve ön yüz beklemede kalır.
18. **Araç tanımları düz biçimi kullanmalıdır**: Responses API şu biçimi bekler: `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions'ın iç içe biçimi değil `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Bu, işlev çağırma kodlarında en sık karşılaşılan geçiş hatasıdır.
19. **`pydantic_function_tool()` uyumsuzdur**: Şu `openai.pydantic_function_tool()` yardımcı işlevi hâlâ eski iç içe biçimi oluşturur. Şunu `responses.create()`ile kullanmayın. Araç şemalarını elle tanımlayın veya çıktıyı düzleştirin.
20. **Araç sonuçları için doğru gösterim `function_call_output`; yanlış gösterim `role: tool`**: Bir aracı çalıştırdıktan sonra şunu ekleyin `{"type": "function_call_output", "call_id": ..., "output": ...}` — `{"role": "tool", "tool_call_id": ..., "content": ...}`. Asistanın araç isteği için şunu kullanın `messages.extend(response.output)` — elle oluşturulmuş bir `{"role": "assistant", "tool_calls": [...]}` sözlük değil.
21. **`strict: true` gerektirir `required` + `additionalProperties: false`**: Bir araçta `strict: true` kullanırken her özellik `required` dizisinde listelenmeli ve `additionalProperties` değerine `false`sahip olmalıdır. Bunlardan herhangi birinin eksik olması 400 hatasına neden olur.
22. **Fonksiyon çağrısı kimliklerinin belirli önekleri vardır**: few-shot `function_call` öğelerini `input`içinde sunarken, `id` alanı `fc_` ve `call_id` alanı `call_` (örneğin, `"id": "fc_example1", "call_id": "call_example1"`). Eski Chat Completions `call_` önekini `id` için kullanmak reddedilir.
23. **GitHub Models, Responses API'yi desteklemez**: Uygulamada GitHub Models için bir kod yolu varsa (`base_url` işaret eden `models.github.ai` veya `models.inference.ai.azure.com`)bu yolu tamamen kaldırın. Geçiş yolu yoktur — Azure OpenAI, OpenAI ya da uyumlu bir yerel uç noktaya geçin.
24. **İçerik filtresi hata gövdesinin yapısı değişti**: Chat Completions hatalarında `error.body["innererror"]["content_filter_result"]` (tekil biçim). Responses API hatalarında `error.body["content_filters"][0]["content_filter_results"]` (çoğul biçim, bir dizi içinde). `innererror` anahtarı artık yok. Doğrudan `innererror` erişen kod, çalışma zamanında hata verir `KeyError` — geçiş sırasında bunu gözden kaçırmak kolaydır; çünkü bu yalnızca içerik filtresi gerçekten devreye girdiğinde ortaya çıkar. Geçiş sırasında `innererror` için her zaman grep kullanın.
25. **Ham HTTP çağrıları URL'nin ve gövdenin yeniden yazılmasını gerektirir**: Azure OpenAI REST API'sini doğrudan çağıran uygulamalar (üzerinden `requests`, `httpx`, `aiohttp`) kullanarak `/openai/deployments/{name}/chat/completions?api-version=...` şuna geçmelidir `/openai/v1/responses`. İstek gövdesi `input` yerine `messages`gerektirir `max_output_tokens` ve `store`, ayrıca `api-version` sorgu parametresi kaldırılmıştır. Yanıt gövdesindeki metin `output[0].content[0].text` — **değil** `output_text`, ham REST JSON'unda bulunmayan bir SDK kolaylık özelliğidir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->