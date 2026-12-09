---
name: deploying-scalable-agents
license: MIT
description: 'Çalışan bir ajan prototipini Microsoft Foundry üzerinde ölçeklenebilir,
  gözlemlenebilir bir üretim dağıtımına dönüştürün. Dağıtım kalıplarını (istemci tarafından
  barındırılan, barındırılan ajanlar, ajan iş akışları), ajan yaşam döngüsünü, model
  yönlendirmeyi, yanıt önbelleğe almayı, değerlendirme kapılarını, insan döngüsünde
  onayı, OpenTelemetry ile gözlemlenebilirliği, maliyet optimizasyonunu ve AI Smoke
  Test eylemiyle dağıtılan ajanların duman testini kapsar. AI Agents for Beginners
  dersinin 16. bölümüne dayanır. ŞUNLAR İÇİN KULLANIN: bir ajanı üretime dağıtma,
  bir ajanı ölçeklendirme, Microsoft Foundry barındırılan ajanı, Foundry Agent Service,
  model yönlendirme, yanıt önbelleğe alma, değerlendirme kapısı, yayın kapısı, insan
  onayı iş akışı, ajan gözlemlenebilirliği, ajan izleme, ajan maliyet optimizasyonu,
  barındırılan bir ajanı duman testine tabi tutma, üretim müşteri destek ajanı. ŞUNLAR
  İÇİN KULLANMAYIN: ilk ajanın oluşturulması (Ders 01 ile başlayın), ajanları cihazda
  yerel olarak çalıştırma (local-ai-agents / Ders 17''yi kullanın), ajanlarla ilgisiz
  Azure altyapısı sağlama, Foundry dışındaki dağıtım hedefleri.'
---
# Microsoft Foundry ile Ölçeklenebilir Ajanları Dağıtma

> Şununla birlikte kullanılan beceri: [Ders 16 – Ölçeklenebilir Ajanları Dağıtma](../../../16-deploying-scalable-agents/README.md).
> Bir öğrencinin bir ajanı prototipten ölçeklenebilir ve gözlemlenebilir
> bir üretim dağıtımına taşımasına yardımcı olmak için kullanın. Her öneriyi ders içeriğine ve
> çalıştırılabilir not defterine dayandırın; Foundry API'leri uydurmayın.

## Tetikleyiciler

Bir öğrenci şunları yapmak istediğinde bu beceriyi etkinleştirin:
- Bir ajanı Microsoft Foundry'ye **barındırılan ajan** olarak dağıtmak ve sürümlü,/gözlemlenebilir hâle getirmek.
- Şunlar arasında seçim yapmak: **istemci tarafından barındırılan, barındırılan ajan ve ajan iş akışı** dağıtım kalıpları.
- Gecikme süresini ve maliyeti kontrol etmek için **model yönlendirme**, **yanıt önbelleğe alma**, veya **sınırlandırılmış eşzamanlılık** eklemek.
- Kötü bir ajan sürümünün dağıtıma çıkmasını önlemek için bir **değerlendirme geçidi** eklemek.
- Yüksek riskli eylemler için bir **insan onayı döngüsü** adımı eklemek.
- Üretim ortamında gözlemlenebilirlik için bir ajanı **OpenTelemetry** iz sürmeyle donatmak.
- **Duman testiyle sınamak** dağıtılmış bir ajanı hızlı bir dağıtım sonrası kontrol olarak.

## Temel zihinsel model

Üretim ortamındaki bir ajan, çoğunlukla modelin *etrafındaki* operasyonel iskeletinden oluşur (~80%),
; her öneriyi şu konulardan biriyle ilişkilendirin:

| Konu | Prototip → Üretim |
|---------|------------------------|
| Barındırma | not defteri → sürümlü barındırılan hizmet |
| Kimlik | kendi `az login` → yönetilen kimlik + kapsamı belirlenmiş RBAC |
| Durum | bellek içi → harici bir ileti dizisi/bellek deposu |
| Hata | iz dökümü → yeniden denemeler, geri dönüşler, uyarılar |
| Maliyet | "birkaç sent" → izlenen, yönlendirilen, önbelleğe alınan, bütçelenen |
| Kalite | göz kararı değerlendirme → otomatik değerlendirme geçidi |
| Güven | siz onaylarsınız → ilke + insan onayı döngüsü |

## Dağıtım kalıpları (birini seçin veya birleştirin)

1. **İstemci tarafından barındırılan** — akıl yürütme döngüsü kendi sürecinizde çalışır. En fazla kontrol; ölçeklendirme ve/durum yönetimi size aittir.
2. **Barındırılan ajan (Foundry Agent Service)** — döngüyü Foundry barındırır, ileti dizilerini depolar, RBAC'yi ve/içerik güvenliğini uygular, ajanı portalda gösterir. Daha az kontrol, çok daha az operasyonel yük.
3. **Ajan iş akışı** — birden fazla ajan/dallanma, onay düğümleri ve kalıcı kontrol noktaları içeren bir grafikte birleştirilmiş araçlar.

## Yaşam döngüsü (bir ajanı dağıtıma çıkaran döngü)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Çevrimdışı değerlendirme sonradan akla gelen bir şey değil, bir geçittir** — bir sürüm dağıtıma çıkmaz
eşiği geçmediği sürece. Çevrimiçi gözlemlenebilirlik, gerçek hataları yeniden
çevrimdışı test kümesine taşır.

## Ölçeklendirme ve maliyet araçları (öncelik sırasına göre)

1. **Model boyutunu ihtiyaca göre belirleyin** — değerlendirme geçidini geçen en küçük modeli kullanın.
2. **Karmaşıklığa göre yönlendirin** — basit istekler için küçük,/hızlı bir model; gerçek akıl yürütme için büyük bir model kullanın (özel bir sınıflandırıcı veya Foundry Model Router).
3. **Önbelleğe alın** — modele çağrı yapmadan, neredeyse aynı olan istekleri yanıtlayın.
4. **Durumsuz tasarım + sınırlandırılmış eşzamanlılık** — durumu harici bir yerde tutun; artan bekleme aralıklarıyla yeniden deneyin.

## Yeniden oluşturulacak temel kalıplar

Öğrenciyi not defterindeki şu örneklere yönlendirin
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **İstek işleyicisi**: önbelleğe al → karmaşıklığa göre yönlendir → iz aralığı oluştur → çalıştır → önbelleğe al.
- **Değerlendirme geçidi**: çevrimdışı bir test kümesini puanlayın; şunu döndürün: `pass_rate >= threshold` ve yalnızca doğruysa dağıtıma alın.
- **İnsan onayı**: `@tool(approval_mode="always_require")` büyük tutarlı geri ödemeler gibi eylemler için.
- **İz sürme**: her isteği şununla sarın: `tracer.start_as_current_span(...)` ve şunlar gibi öznitelikler ayarlayın: `routed.model`, `customer.id`.

## Dağıtılmış bir ajanı duman testiyle sınama

Dağıtımdan sonra uç noktanın gerçekten yanıt verdiğini doğrulayın (yeşil bir dağıtım yine de
sessiz kalabilir). Şunu kullanın: [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
eylemini şu aracılığıyla: [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
katalog şurada olacak şekilde: [`tests/`](../../../tests/README.md). Çalıştırıcı her bir
istemini şuraya POST eder: `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
ve yanıt metnini doğrular. Şunu kullanın: **Foundry Agent Consumer** ajan üzerinde veya
birden fazla ajan için proje üzerinde. Foundry hedef kitlesi için bir belirteç isteyin.

Geçitleri katmanlandırın: **duman testi** (erişilebilir,/yanıt veriyor; her dağıtımda) → **çevrimdışı
değerlendirme** (yükseltmeden önce, dağıtıma çıkacak kadar iyi mi?) → **çevrimiçi değerlendirme** (nasıl
gerçek kullanımda performans gösteriyor, sürekli olarak).

## Kurumsal denetimler

- **RBAC**: her barındırılan ajana en az ayrıcalık ilkesiyle bir yönetilen kimlik verin.
- **Üretim ortamında MCP**: her MCP sunucusunu güvenilmeyen bir sınır olarak ele alın — sürümü sabitleyin, kimliğinin kapsamını belirleyin, çıktıları doğrulayın, hız sınırı uygulayın ve gizli bilgileri asla açığa çıkarmayın.

## Asistan için koruyucu önlemler

- Kurs boyunca kullanılan standart `FoundryChatClient(...)` + `provider.as_agent(...)` kalıbı tercih edin.
- Doğrulamadığınız canlı Azure sonuçlarını vaat etmeyin; dağıtımı doğrulamak için duman testi iş akışını önerin.
- Değerlendirme ve maliyet önerilerini birbiriyle bağlantılı tutun: değerlendirme kalite tabanını belirler; yönlendirme/ve önbelleğe alma maliyeti bu tabana yakın tutar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->