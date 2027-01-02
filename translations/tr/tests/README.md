# Agent Duman Testleri

## Notebook çalıştırıcısı regresyon kontrolleri

Çalıştırın `python -m unittest discover -s tests -p test_validate_notebooks.py` ile
PATH üzerinde PowerShell (`pwsh`) . Bu çevrimdışı kontroller bir taklit yorumlayıcı ve
geçici not defterleri kullanır; not defteri hücrelerini çalıştırmaz, Azure kimlik bilgilerini kullanmaz
veya kurs bağımlılıklarını gerektirir. Çalıştırmanın açıkça
güven ve seçim gerektirdiğini, buna karşılık `-List` Python'ı asla başlatmadığını doğrular. Canlı not defteri çalıştırma
ayrıdır ve önce çalıştırıcının ve seçilen not defterlerinin incelenmesini gerektirir; bkz.
doğrulama [kılavuzu](../.agents/skills/testing-course-samples/SKILL.md).

## Barındırılan aracı duman testleri

Bu klasörde **aracı duman testi katalogları** bulunur; bunlar kursta oluşturduğunuz aracılar içindir.
Duman testi, dağıtılmış bir **Microsoft Foundry barındırılan
aracının** erişilebilir olduğunu, yanıt verdiğini ve en temel istem beklentilerini karşıladığını
kontrol eden ucuz ve hızlı bir ilk adımdır; öğrendiğiniz tam değerlendirme
iş akışının yerini almaz; bu iş akışını [10. Derste](../10-ai-agents-production/README.md) ve
[16. Derste](../16-deploying-scalable-agents/README.md).

Kataloglar, [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action aracılığıyla [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
iş akışı tarafından kullanılır.

## Nasıl çalıştırılır

1. **Dersin aracısını dağıtın** Microsoft Foundry'ye barındırılan bir aracı olarak (bkz.
   dağıtım iş akışı için 16. Ders). **aracı adını** ve
   **Foundry proje uç noktanızı not edin**.
2. Bu depo gizli dizilerini ekleyin (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Federasyonlu
   kimlik yalnızca dağıtılan aracıyı çağırır; şu rolü atayın: **Foundry Agent Consumer**
   aracı kapsamına veya birden fazla aracıyı test ediyorsa proje kapsamına. Şu role
   gerek yoktur: geliştiricinin **Foundry User** . Bkz. [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. sekmesinden **Actions** çalıştırın: **Smoke-test hosted agents** ve ders için olanı seçin; ardından eşleşen
   `tests_file` değerini girin `agent_name` ve
   `project_endpoint`.

## Catalog → lesson → agent name

| Katalog | Ders | Aracıyı şu şekilde dağıt |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Yapay Zekâ Aracılarına Giriş](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Araç Kullanımı](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Aracı Tabanlı RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Ölçeklenebilir Aracıları Dağıtma](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Hangi derslerin duman testleri var?

Duman testleri, **bir aracı dağıttığınız** ve metin yanıtları
bilinen içerikle karşılaştırılarak doğrulanabilen dersler için geçerlidir. Kavramsal olan, yalnızca yerel olarak çalışan
veya belirlenimci olmayan yaratıcı çıktılar üreten dersler özellikle kapsam dışında bırakılmıştır:

- **17. Ders (Yerel Yapay Zekâ Aracıları Oluşturma)** Foundry Local kullanılarak tamamen iş istasyonunuzda çalışır ve
  Foundry Responses uç noktasını kullanıma **sunmaz;** bu nedenle bu
  eylem geçerli değildir. Not defterini yerel olarak çalıştırarak doğrulayın.
- Tasarım kalıpları ve kuram dersleri (02, 03, 06, 07, 09, 12) duman testi yapılacak tek bir
  dağıtılabilir aracı içermez.

## Katalog şeması (hızlı başvuru)

Her katalog, en üst düzeyde bir `tests` dizi içeren JSON belgesidir. Her girdi
tek bir istem gönderir ve yanıtı doğrular:

| Alan | Anlamı |
|-------|---------|
| `id` | Günlükte yazdırılan benzersiz adım tanımlayıcısı. |
| `description` | İnsan tarafından okunabilir amaç. |
| `prompt` | Aracıya gönderilen ileti. |
| `assertions.status` | Beklenen HTTP durumu (varsayılan değer 200). |
| `assertions.contains_any` | Yanıt bu alt dizelerden herhangi birini içeriyorsa başarılı sayılır. |
| `assertions.contains_all` | Yanıt bu alt dizelerin tümünü içeriyorsa başarılı sayılır. |
| `assertions.contains_none` | Yanıt bu alt dizelerin hiçbirini içermiyorsa başarılı sayılır. |
| `save_response_id_as` | Yanıt kimliğini sonraki çok turlu adım için saklar. |
| `use_previous_response_id` | Bu turu kayıtlı yanıt kimliğine zincirlenmiş olarak gönderir. |

Doğrulamalar büyük/küçük harfe duyarsız alt dize denetimleridir. Bkz.
[eylem belgeleri](https://github.com/marketplace/actions/ai-smoke-test) için
Foundry tarafından yönetilen konuşma kaynaklarını da içeren tam şema.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->