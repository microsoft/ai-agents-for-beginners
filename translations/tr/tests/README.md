# Aracı Hızlı Testleri

Bu klasör, kursta oluşturduğunuz aracılar için **hızlı test kataloglarını** içerir.
Hızlı test, **dağıtılmış ve Microsoft Foundry tarafından barındırılan
bir aracının** erişilebilir ve yanıt verir durumda olduğunu ve en temel istem
beklentilerine uyduğunu doğrulayan düşük maliyetli, hızlı bir kontroldür. Bu, ilk aşamadaki bir kontroldür;
şurada öğrendiğiniz tam değerlendirme sürecinin yerini almaz: [10. Ders](../10-ai-agents-production/README.md) ve
[16. Ders](../16-deploying-scalable-agents/README.md).

Kataloglar, [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action tarafından şu iş akışı üzerinden kullanılır: [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
iş akışı.

## Nasıl çalıştırılır

1. **Dersin aracısını dağıtın** Microsoft Foundry üzerinde barındırılan bir aracı olarak (dağıtım iş akışı için
   16. Derse bakın). Şunları not edin: **aracı adı** ve
   **Foundry proje uç noktanız**.
2. Şu depo gizli anahtarlarını ekleyin (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federe
   kimlik yalnızca dağıtılmış aracıyı çağırır; **Foundry Agent Consumer**
   rolünü aracı kapsamında veya birden fazla aracıyı test ediyorsa proje kapsamında atayın. Geliştiricinin
   kullandığı **Foundry User** rolüne ihtiyacı yoktur. Bkz. [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Şu sekmeden: **Actions** şu iş akışını çalıştırın: **Smoke-test hosted agents** ve ders için şu değeri seçin:
   `tests_file` ardından eşleşen şu değerleri girin: `agent_name` ve
   `project_endpoint`.

## Katalog → ders → aracı adı

| Katalog | Ders | Aracının dağıtım adı |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI Aracılarına Giriş](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Araç Kullanımı](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Aracı Tabanlı RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Ölçeklenebilir Aracıların Dağıtımı](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Hangi derslerde hızlı testler var?

Hızlı testler, **bir aracı dağıttığınız** ve aracının metin yanıtlarının
bilinen içerikle karşılaştırılarak doğrulanabildiği dersler için geçerlidir. Kavramsal olan, yalnızca yerel olarak çalışan
veya belirlenimci olmayan yaratıcı çıktılar üreten dersler özellikle kapsam dışında bırakılmıştır:

- **17. Ders (Yerel AI Aracıları Oluşturma)** Foundry Local ile tamamen kendi iş istasyonunuzda çalışır
  ve bir Foundry Responses uç noktası **sunmaz** bu nedenle bu
  eylem uygulanamaz. Notebook'u yerel olarak çalıştırarak doğrulayın.
- Tasarım kalıpları ve teori dersleri (02, 03, 06, 07, 09, 12) tek bir
  hızlı teste uygun, dağıtılabilir aracı içermez.

## Katalog şeması (hızlı başvuru)

Her katalog, en üst düzeyde bir `tests` dizisi içeren bir JSON belgesidir. Her giriş POST ile
bir istem gönderir ve yanıtı doğrular:

| Alan | Anlamı |
|-------|---------|
| `id` | Günlüğe yazdırılan benzersiz adım tanımlayıcısı. |
| `description` | İnsan tarafından okunabilir amaç. |
| `prompt` | Aracıya gönderilen mesaj. |
| `assertions.status` | Beklenen HTTP durum kodu (varsayılan 200). |
| `assertions.contains_any` | Yanıt bu alt dizelerden herhangi birini içeriyorsa başarılı olur. |
| `assertions.contains_all` | Yanıt tüm alt dizeleri içeriyorsa başarılı olur. |
| `assertions.contains_none` | Yanıt bu alt dizelerin hiçbirini içermiyorsa başarılı olur. |
| `save_response_id_as` | Yanıt kimliğini daha sonraki çok turlu bir adım için saklar. |
| `use_previous_response_id` | Bu turu kaydedilmiş bir yanıt kimliğine zincirleyerek gönderir. |

Doğrulamalar, büyük/küçük harfe duyarsız alt dize kontrolleridir. Ayrıntılar için
[eylem belgelerine](https://github.com/marketplace/actions/ai-smoke-test) bakın:
Foundry tarafından yönetilen konuşma kaynakları dahil tam şema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->