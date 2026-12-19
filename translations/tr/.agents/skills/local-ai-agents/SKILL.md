---
name: local-ai-agents
license: MIT
description: 'Microsoft Foundry Local ve Qwen işlev çağırma modelleriyle tamamen geliştiricinin
  iş istasyonunda çalışan, yerel öncelikli yapay zekâ ajanları oluşturun. Küçük Dil
  Modellerini (SLM''ler), OpenAI uyumlu yerel uç noktayı, korumalı alanlarda çalışan
  yerel araçları, Chroma ile yerel RAG''i, yerel MCP sunucularını, hibrit bulut/yerel
  yönlendirmeyi ve gizlilik/maliyet/çevrimdışı çalışma arasındaki ödünleşimleri kapsar.
  AI Agents for Beginners''ın 17. Dersini temel alır. ŞUNLAR İÇİN KULLANIN: bir ajanı
  yerel olarak çalıştırma, çevrimdışı ajan, cihaz üzerinde ajan, Foundry Local, Qwen
  işlev çağırma, yerel araç çağırma, yerel RAG, Chroma vektör veritabanı, yerel MCP
  sunucusu, gizliliği koruyan ajan, hibrit yerel ve bulut ajanı, küçük dil modeli
  ajanı, makinemde çalışan mühendislik asistanı. ŞUNLAR İÇİN KULLANMAYIN: ajanları
  geniş ölçekte buluta dağıtma (deploying-scalable-agents / Lesson 16 kullanın), ilk
  ajan konseptinizi oluşturma (Lesson 01), Foundry (bulut) tarafından barındırılan
  ajanlar, GPU kümesi / sunucu tarafı çıkarım sağlama.'
---
# Foundry Local ve Qwen ile Yerel Yapay Zekâ Ajanları Oluşturma

> Şunun için yardımcı beceri: [Ders 17 – Yerel Yapay Zekâ Ajanları Oluşturma](../../../17-creating-local-ai-agents/README.md).
> Bir öğrencinin yalnızca kendi makinesinde akıl yürüten, araçları çağıran ve belgelerde arama yapan bir ajan oluşturmasına yardımcı olmak için kullanın
> — bulut çıkarımı yok. Her öneriyi ders içeriğine ve çalıştırılabilir not defterine dayandırın.
> tamamen kendi makinesinde — bulut çıkarımı yok. Her öneriyi ders içeriğine ve çalıştırılabilir not defterine dayandırın.

## Tetikleyiciler

Bir öğrenci şunları yapmak istediğinde bu beceriyi etkinleştirin:
- Bir ajanı **tamamen cihaz üzerinde** gizlilik, maliyet veya çevrimdışı kullanım nedenleriyle çalıştırmak.
- Bir modeli yerel olarak **Foundry Local ile** sunmak ve OpenAI uyumlu uç nokta üzerinden bağlamak.
- Güvenilir yerel araç çağrılarını yönlendirmek için bir **Qwen işlev çağırma** modeli kullanmak.
- Bir **yerel RAG** (Chroma) veya bir **yerel MCP sunucusu**.
- Bir **hibrit** yerel/bulut yönlendirme stratejisi tasarlamak.

## Temel zihinsel model

Bir SLM, gizlilik, maliyet ve çevrimdışı çalışma karşılığında kapsamdan ödün verir. Kazandıran
strateji: **bırakın SLM orkestrasyonu yapsın, ağır işleri araçlar üstlensin.** Modelin
kod tabanını *bilmesi* gerekmez — ne zaman çağrı yapacağını bilmesi gerekir
`read_file` ve `search_docs`. Bu yaklaşım, SLM'lerin güçlü olduğu yönlerden yararlanır (sınırları belirli kararlar
örneğin araç seçimi) ve zayıf olduğu yönlerden uzak durur (geniş kapsamlı bilgi, uzun ve çok adımlı
akıl yürütme).

## Bu belirli bileşenler neden seçildi?

- **Foundry Local** bir **OpenAI uyumlu HTTP uç noktası**, sunar; böylece bulut ajanı kodu yalnızca değiştirerek aktarılabilir `base_url` (ve yerel bir yer tutucu API anahtarı kullanarak). Ayrıca makine için en uygun derlemeyi otomatik seçer (CPU/GPU/NPU) .
- **Qwen** modelleri işlev çağrısı için eğitilmiştir ve tutarlı biçimde düzgün biçimlendirilmiş araç çağrıları üretir — yerel bir *sohbet* modelini yerel bir *ajana*.
- **Chroma** işlem içinde çalışır ve vektörleri diskte depolar; böylece tüm RAG işlem hattı (göm → depola → getir → akıl yürüt) yerel kalır.
- **MCP** bir aktarım yöntemidir, bulut hizmeti değildir: bir MCP sunucusu yerel olarak şu protokol üzerinden çalışabilir: `stdio`.

## Kurulumun olmazsa olmazları

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM gerçekçi bir minimumdur; GPU/veya NPU yardımcı olur ama zorunlu değildir.

## Yeniden uygulanacak temel kalıplar

Öğrenciyi not defterine yönlendirin
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Yalıtılmış ortamdaki araçlar**: her dosya aracı yolları çözümler ve tek bir proje kökünün dışındaki her şeyi reddeder — yerel kullanımda bile bir araç, kullanıcının izinleriyle çalışır.
- **Araç çağırma döngüsü**: araçları OpenAI araç şemasıyla kaydedin, istenen araçları yerel olarak çalıştırın, sonuçları geri iletin ve nihai bir yanıt alıncaya kadar tekrarlayın.
- **Yerel RAG**: belgeleri bir Chroma koleksiyonuna ekleyin; `search_docs` en üst sıradaki k parçayı döndürür.
- **Yerel MCP**: yerel bir sunucuya şu protokol üzerinden bağlanın: `stdio`; kapsamı bir proje diziniyle sınırlayın ve çıktıları doğrulayın.

## Hibrit yönlendirme (modellerden biri olarak yerel)

| Durum | Çalıştığı yer |
|-----------|---------------|
| Hassas veriler / çevrimdışı | Yerel SLM |
| Basit, sınırları belirli görev | Yerel SLM (ucuz, hızlı) |
| Hassas olmayan verilerde zor, çok adımlı akıl yürütme | Bulut modeli |
| Bulut kesintisi | Yerel SLM (zarif bozulma) |

Bu, Ders 16'daki model yönlendirme fikrini yansıtır; iş istasyonu da rotalardan
biridir. Yerel çözüme geri dönen tasarımları tercih edin; böylece ajan tamamen başarısız olmak yerine
kalite kaybıyla çalışmayı sürdürür.

## Asistan için koruyucu önlemler

- Her dosya/aracı işlemini yalıtılmış bir proje diziniyle sınırlayın.
- Öğrencinin belirttiği hedef gizlilikse kodu veya verileri buluta göndermeyin;/çevrimdışı kullanım söz konusuysa işlem hattının tamamını yerel tutun.
- SLM kalitesiyle ilgili gerçekçi beklentiler belirleyin; modelin ezberlediği bilgilere güvenmek yerine araçlardan ve RAG'den yararlanın.
- Ders 17'de **bulunmadığını** unutmayın: Foundry Responses uç noktası yoktur; bu nedenle bulut duman testi eylemi geçerli değildir — not defterini yerel olarak çalıştırıp doğrulayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->