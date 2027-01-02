---
name: deploying-scalable-agents
license: MIT
---
# Microsoft Foundry ile Ölçeklenebilir Aracıları Dağıtma

> Şunun için yardımcı beceri: [Ders 16 – Ölçeklenebilir Aracıları Dağıtma](../../../16-deploying-scalable-agents/README.md).
> Öğrenenin bir aracıyı prototipten ölçeklenebilir ve gözlemlenebilir bir
> üretim dağıtımına taşımasına yardımcı olmak için kullanın. Her öneriyi ders içeriğine ve
> çalıştırılabilir not defterine dayandırın; Foundry API'leri uydurmayın.

## Tetikleyiciler

Öğrenen şunları yapmak istediğinde bu beceriyi etkinleştirin:
- Bir aracıyı Microsoft Foundry'ye **barındırılan aracı** olarak dağıtmak ve sürümlenmiş,/gözlemlenebilir hâle getirmek.
- Şunlar arasında seçim yapmak: **istemci tarafından barındırılan, barındırılan aracı ve aracı iş akışı** dağıtım modelleri.
- Gecikme süresini ve maliyeti denetlemek için **model yönlendirme**, **yanıt önbelleğe alma**, veya **sınırlandırılmış eşzamanlılık** eklemek.
- Kötü bir aracı sürümünün yayımlanmasını önlemek için bir **değerlendirme eşiği** eklemek.
- Yüksek riskli eylemler için bir **insan denetimli onay** adımı eklemek.
- Üretim ortamında gözlemlenebilirlik için aracı **OpenTelemetry** izlemesiyle donatmak.
- **Dağıtım sonrasında hızlı bir kontrol noktası olarak dağıtılmış aracıyı** duman testiyle sınamak.

## Temel zihinsel model

Üretim ortamındaki bir aracı, çoğunlukla modelin *etrafındaki* operasyonel iskelettir (~80%),
; modelin kendisi değil. Her öneriyi şu konulardan biriyle eşleştirin:

| Konu | Prototip → Üretim |
|---------|------------------------|
| Barındırma | not defteri → sürümlenmiş barındırılan hizmet |
| Kimlik | kendi `az login` → yönetilen kimlik + kapsamı belirlenmiş RBAC |
| Durum | bellek içi → harici iş parçacığı/bellek deposu |
| Hatalar | geri izleme → yeniden denemeler, yedek seçenekler, uyarılar |
| Maliyet | "birkaç sent" → izlenen, yönlendirilen, önbelleğe alınan, bütçelenen |
| Kalite | göz kararı değerlendirme → otomatik değerlendirme eşiği |
| Güven | siz onaylarsınız → ilke + insan denetimi |

## Dağıtım modelleri (birini seçin veya birleştirin)

1. **İstemci tarafından barındırılan** — akıl yürütme döngüsü sizin sürecinizde çalışır. En fazla denetim; ölçeklendirme ve/durum yönetimi size aittir.
2. **Barındırılan aracı (Foundry Agent Service)** — döngüyü Foundry barındırır, iş parçacıklarını depolar, RBAC'yi ve/içerik güvenliğini uygular, aracıyı portalda gösterir. Denetim daha az, operasyonel yük çok daha azdır.
3. **Aracı iş akışı** — birden çok aracının/araçları dallanma, onay düğümleri ve kalıcı kontrol noktaları içeren bir grafikte birleştirilir.

## Yaşam döngüsü (bir aracıyı yayımlayan döngü)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Çevrimdışı değerlendirme sonradan akla gelen bir şey değil, bir geçiş koşuludur** — bir sürüm yayımlanmaz,
eşiği geçmediği sürece. Çevrimiçi gözlemlenebilirlik, gerçek hataları yeniden
çevrimdışı test kümesine aktarır.

## Ölçeklendirme ve maliyet araçları (öncelik sırasına göre)

1. **Model boyutunu ihtiyaca göre belirleyin** — değerlendirme eşiğini geçen en küçük modeli kullanın.
2. **Karmaşıklığa göre yönlendirin** — basit istekler için küçük,/hızlı bir model; gerçek akıl yürütme için büyük bir model kullanın (kendi sınıflandırıcınız veya Foundry Model Router).
3. **Önbelleğe alın** — modele çağrı yapmadan birbirine çok benzeyen istekleri yanıtlayın.
4. **Durumsuz tasarım + sınırlandırılmış eşzamanlılık** — durumu harici hâle getirin; artan bekleme süresiyle yeniden deneyin.

## Yeniden oluşturulacak temel kalıplar

Öğreneni not defterindeki şu örneklere yönlendirin
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **İstek işleyicisi**: önbellek → karmaşıklığa göre yönlendir → izleme aralığı → çalıştır → önbelleğe al.
- **Değerlendirme eşiği**: çevrimdışı bir test kümesini puanlayın; `pass_rate >= threshold` değerini döndürün ve yalnızca true ise dağıtın.
- **İnsan onayı**: `@tool(approval_mode="always_require")` büyük tutarlı iadeler gibi eylemler için.
- **İzleme**: her isteği `tracer.start_as_current_span(...)` ile sarmalayın ve aşağıdaki gibi öznitelikler ayarlayın: `routed.model`, `customer.id`.

## Dağıtılmış bir aracıyı duman testiyle sınama

Dağıtımdan sonra uç noktanın gerçekten yanıt verdiğini doğrulayın (başarılı görünen bir dağıtım yine de
sessiz)kalabilir. Şunu kullanın: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
eylemini şu yolla: [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
katalog ile [`tests/`](../../../tests/README.md). Çalıştırıcı her
istemini şuraya POST eder: `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
ve yanıt metnini doğrular. Aracı üzerinde **Foundry Agent Consumer** kullanın veya birden çok aracı için proje üzerinde
kullanın. Foundry hedef kitlesi için bir belirteç isteyin.

Kontrol noktalarını katmanlandırın: **duman testi** (erişilebilir ve/yanıt veriyor olmalı; her dağıtımda) → **çevrimdışı
değerlendirme** (yayımlanacak kadar iyi olmalı; yükseltme öncesinde) → **çevrimiçi değerlendirme** (gerçek dünyada
nasıl performans gösteriyor; sürekli olarak).

## Kurumsal denetimler

- **RBAC**: her barındırılan aracıya en az ayrıcalıkla bir yönetilen kimlik verin.
- **Üretimde MCP**: her MCP sunucusunu güvenilmeyen bir sınır olarak değerlendirin — sürümü sabitleyin, kimliğinin kapsamını belirleyin, çıktıları doğrulayın, hız sınırı uygulayın ve gizli bilgileri asla açığa çıkarmayın.

## Asistan için güvenlik önlemleri

- Kanonik olanı tercih edin: `FoundryChatClient(...)` + `provider.as_agent(...)` kurs genelinde kullanılan kalıp.
- Doğrulamadığınız canlı Azure sonuçlarını vaat etmeyin; dağıtımı doğrulamak için duman testi iş akışını önerin.
- Değerlendirme ve maliyet önerilerini birlikte ele alın: değerlendirme kalite tabanını belirler; yönlendirme/ve önbelleğe alma maliyeti bu tabana yakın tutar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->