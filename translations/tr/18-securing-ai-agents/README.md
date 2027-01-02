[Ders videosunu izleyin&#58; AI Agent&#39;larını Kriptografik Makbuzlarla Güvenceye Alma](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Ders videosu ve küçük resmi, birleştirme sonrasında Microsoft içerik ekibi tarafından eklenecek; ders 14&#39;tekiyle aynı / 15 düzenine uygun&#46;)_

# AI Agent&#39;larını Kriptografik Makbuzlarla Güvenceye Alma

## Giriş

Bu derste ele alınacaklar&#58;

- Uyumluluk, hata ayıklama ve güven açısından AI agent&#39;ları için denetim izlerinin neden önemli olduğu&#46;
- Kriptografik makbuzun ne olduğu ve imzasız bir günlük satırından nasıl ayrıldığı&#46;
- Düz Python kullanarak bir agent&#39;ın araç çağrısı için imzalı makbuz oluşturma&#46;
- Makbuzu çevrimdışı doğrulama ve kurcalamayı tespit etme&#46;
- Makbuzları zincirleme; böylece birini kaldırmanın veya sıralarını değiştirmenin zinciri bozması&#46;
- Makbuzların neyi kanıtladığı ve özellikle neyi kanıtlamadığı&#46;

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz&#58;

- Agent eylemleri için kriptografik köken bilgisini gerekli kılan hata türlerini belirlemek&#46;
- Kanonik JSON yükü üzerinde Ed25519 imzalı makbuz oluşturmak&#46;
- Yalnızca imzalayanın açık anahtarını kullanarak bir makbuzu bağımsız şekilde doğrulamak&#46;
- Değiştirilmiş bir makbuzu yeniden doğrulayarak kurcalamayı tespit etmek&#46;
- Makbuzlardan hash zincirli bir dizi oluşturmak ve zincirin neden önemli olduğunu açıklamak&#46;
- Makbuzların neyi kanıtladığı ile (atıf, bütünlük, sıralama) kanıtlamadığı şeyler arasındaki sınırı kavramak&#58; (eylemin doğruluğu, politikanın sağlamlığı).

## Sorun&#58; Agent&#39;ınızın Denetim İzi

Contoso Travel için bir AI agent dağıttığınızı düşünün&#46; Agent müşteri isteklerini okuyor, seçeneklere bakmak için bir uçuş API&#39;sini çağırıyor ve müşteri adına koltuk rezervasyonu yapıyor&#46; Geçen çeyrekte agent 50&#46;000 rezervasyon işledi&#46;

Bugün bir denetçi geliyor&#46; Basit bir soru soruyor&#58; &#34;Agent&#39;ınızın ne yaptığını gösterin&#46;&#34;

Günlük dosyalarınızı teslim ediyorsunuz&#46; Denetçi dosyalara bakıp daha zor bir soru soruyor&#58; &#34;Bu günlüklerin düzenlenmediğini nereden bilebilirim?&#34;

Denetim izi sorunu budur&#46; Günümüzde agent dağıtımlarının çoğu şunlara dayanıyor&#58;

- **Uygulama günlükleri**: agent&#39;ın kendisi tarafından yazılır ve dosya sistemine erişimi olan herkes tarafından düzenlenebilir&#46;
- **Bulut günlükleme hizmetleri**: platform düzeyinde kurcalamaya karşı dayanıklıdır; ancak yalnızca denetçi platform operatörüne güveniyorsa&#46;
- **Veritabanı işlem günlükleri**: veritabanı değişiklikleri için uygundur, ancak rastgele araç çağrıları için değil&#46;

Bunların hiçbiri, denetçinin birine güvenmesini gerektirmeden sorusuna yanıt veremez&#58; (size, bulut sağlayıcınıza, veritabanı satıcınıza)&#46; Kurum içi kullanımda bu güven çoğu zaman kabul edilebilir&#46; Düzenlemeye tabi iş yüklerinde ise (finans, sağlık, AB Yapay Zeka Yasası kapsamındaki her şey)kabul edilemez&#46;

Kriptografik makbuzlar, imzalı bir beyanı bağımsız olarak doğrulanabilir hâle getirerek bu sorunu daraltır&#46;
Denetçinin yine de imzalama anahtarına ve beyanı üreten bileşene güvenmek için makbuz dışından bir gerekçeye ihtiyacı vardır&#46;
Gömülü bir anahtar, iç tutarlılığı kanıtlar;
düzenleyenin kimliğini veya uygulamanın nerede yapıldığını değil&#46;

## Kriptografik Makbuz Nedir?

Makbuz, bir agent&#39;ın ne yaptığını kaydeden ve dijital imzayla imzalanmış bir JSON nesnesidir&#46;

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

Basit bir makbuz şöyle görünür&#58;

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

İşlevi sağlayan üç özellik vardır&#58;

1. **İmza**. Makbuz, agent&#39;ın ağ geçidi tarafından Ed25519 özel anahtarıyla imzalanır&#46; Karşılık gelen açık anahtara sahip olan herkes imzayı çevrimdışı doğrulayabilir&#46; Güvenen taraf, bu anahtarı sabitlemeli veya makbuzun dışındaki güvenilir bir kayıt defterinden edinmelidir&#46; İmzalanmış herhangi bir alanın kurcalanması imzayı geçersiz kılar&#46;

2. **Kanonik kodlama**. İmzalanmadan önce makbuz, JSON Canonicalization Scheme kullanılarak serileştirilir (JCS, RFC 8785)&#46; Böylece aynı mantıksal makbuzu üreten iki uygulamanın bayt düzeyinde özdeş çıktı vermesi sağlanır&#46; Kanonikleştirme olmazsa farklı JSON serileştiricileri aynı içerik için farklı imzalar üretir&#46;

3. **Hash zincirleme**. Bu `previous_receipt_hash` alanı, her makbuzu kendisinden önceki makbuza bağlar&#46; Bir makbuzun kaldırılması veya sırasının değiştirilmesi sunulan diziyi bozar&#46; Kesilmeyi ya da imzalayanın denetimindeki yeniden yazımı tespit etmek için ayrıca sabitlenmiş güncel bir zincir başlığı, bağımsız olarak tanıklık edilmiş bir kontrol noktası veya kimliği doğrulanmış kapalı küme taahhüdü gerekir&#46;

Bu özellikler birlikte üç güvence sağlar&#58;

- **Bir anahtara atıf**: bu içerik bu anahtarla imzalandı&#46; Kurumsal veya kişisel kimlik için güvenilir bir anahtar bağlaması gerekir&#46;
- **Bütünlük**: içerik imzalandığından beri değişmedi&#46;
- **Doğrulanmış dizi içindeki sıralama**: bu makbuz söz konusu önceki makbuza bağlıdır&#46;

## Python&#39;da Makbuz Oluşturma

Makbuz oluşturmak için özel bir kütüphaneye ihtiyacınız yok&#46; Kriptografik ilkeller yaygın olarak bulunur ve mantık birkaç düzine Python satırından ibarettir&#46;

Uygulamalı alıştırmalar `code_samples/18-signed-receipts.ipynb` tüm akışı adım adım gösterir&#46; Kaynak denetimindeki `code_samples/18-signed-receipts.execution-receipt.json` en son temiz çalıştırmadaki tam not defteri hash&#39;ini, Python ortamını, hücre sayısını ve denetimleri, dersin kaydedilmiş çıktılarını değiştirmeden kaydeder&#46; Özet sürümü&#58;

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

İmzalama işlem hattının tamamı bundan ibarettir&#46; Not defterindeki alıştırmalar her adımı gösterir&#46;

## Makbuzu Doğrulama ve Kurcalamayı Tespit Etme

Doğrulama, işlemin tersidir&#58;

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

Bu işlev bir makbuzla düzenleyenin açık anahtarını alır ve `True` imza geçerliyse `False` aksi durumda, girdi hatalı biçimlendirilmiş olduğunda bile bunu döndürür&#46; Ağ çağrısı veya doğrulama hizmeti yoktur&#58; Düzenleyenin anahtarına sahip olduğunuzda doğrulama tamamen yerel ve çevrimdışıdır&#46; Ancak yine de makbuzun kendisi dışındaki bir kaynaktan edinilmiş o anahtara ihtiyaç duyar&#46;

Kurcalama tespitini uygulamada görmek için not defterinde şu adımlar izlenir&#58;

1. Geçerli bir makbuz oluşturup doğrulandığını teyit etmek&#46;
2. Bir baytını değiştirmek `tool_args_hash` alanının&#46;
3. Doğrulamayı yeniden çalıştırıp başarısız olduğunu görmek&#46;
4. Tekrar kurcalamak; ancak bu kez saldırganın oluşturduğu bir anahtarla yeniden imzalayıp bu anahtarı makbuza gömmek&#46;

Üzerinde durmaya değer adım 4&#39;tür&#46; Bu makbuz kendi içinde tutarlıdır&#58; imzası, içeriği ve taşıdığı anahtar için geçerlidir; bu nedenle içindeki anahtara göre doğrulamadan geçer&#46; Yalnızca düzenleyenin gerçek anahtarına göre denetlendiğinde başarısız olur&#46; 2&#46; ve 3&#46; adımlar yeniden imzalamaya zahmet etmeyen saldırganı yakalar; 4&#46; adım ise bunu yapanı yakalar&#46;

Bu, makbuzların kurcalamaya karşı dayanıklı olduğunun pratik gösterimidir&#58; Saldırganın sağlamadığı bir anahtara göre doğruladığınız sürece, imzalı bir alandaki her değişiklik imzayı bozar&#46; Makbuzdaki `signature` nesnesinin kendisi imzalı baytların dışında kalır; bu nedenle doğrulama için kullandığınız anahtarın makbuz dışında bir kaynaktan gelmesi gerekir&#46;

## Çok Adımlı Agent&#39;lar için Makbuzları Zincirleme

Tek bir imzalı makbuz tek bir eylemi korur&#46; Makbuz zinciri bir eylem dizisini korur&#46;

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Her makbuz, kendisinden önceki makbuzun hash&#39;ini kaydeder&#46; 2&#46; makbuzu sessizce kaldırmak isteyen bir saldırganın şunlardan birini yapması gerekir&#58;

- 3&#46; makbuzun `previous_receipt_hash` alanını değiştirmek (3&#46; makbuzun imzasını bozar)VEYA
- Değiştirilmiş 3&#46; makbuz için yeni bir imza oluşturmak (agent&#39;ın özel anahtarını gerektirir).

Özel anahtar bir donanım anahtar kasasındaysa ve doğrulayıcılar her makbuzu bağımsız olarak edinilmiş düzenleyenin açık anahtarına göre denetliyorsa (yayımlanmış bir JWK Set&#39;i veya sabitlenmiş bir yapılandırma değeri), tespit edilmeden iki saldırı da gerçekleştirilemez&#46; Anahtarı her makbuza eklemek yeterli değildir&#58; saldırgan kendi anahtarıyla yeniden imzalayıp onun yerine kendi anahtarını ekleyebilir; bu da sabitlenmiş yapılandırmadır `04_resigned_receipt.json`.

Not defterinde şu adımlar izlenir&#58;

1. Üç makbuzdan oluşan bir zincir oluşturmak&#46;
2. Her makbuzun `previous_receipt_hash` değerinin, önceki makbuzun gerçek hash&#39;iyle eşleştiğini doğrulamak&#46;
3. Ortadaki bir makbuzu kurcalayıp zincirin tam o noktada bozulduğunu görmek&#46;

Harici bir denetçinin, değiştirilebilir günlük deponuza güvenmeden,
kendi sabitlenmiş düzenleyici anahtarlarına ve zincir kontrol noktalarına göre doğrulayabileceği bir denetim izi böyle oluşturulur&#46;

## Makbuzların Kanıtladıkları (ve Kanıtlamadıkları)

Bu, dersin en önemli bölümüdür&#46; Makbuzlar güçlüdür; ancak güçlerinin sınırları vardır&#46;

**Makbuzlar üç şeyi kanıtlar:**

1. **Atıf**: belirli bir yük, belirli bir anahtarla imzalanmıştır&#46;
2. **Bütünlük**: yük imzalandığından beri değişmemiştir&#46;
3. **Sunulan ve doğrulanmış bir dizi içindeki sıralama**: bu makbuz söz konusu önceki makbuza bağlıdır&#46;

**Makbuzlar şunları KANITLAMAZ:**

1. **Doğruluk**: agent&#39;ın eyleminin doğru eylem olduğunu&#46; Bir makbuz, yanlış bir yanıt için de doğru bir yanıt kadar kolay imzalanabilir&#46;
2. **Politikaya uyumluluk**: atıfta bulunulan politikanın `policy_id` gerçekten değerlendirilmiş olduğunu veya denetlenseydi bu eyleme izin vereceğini&#46; Makbuz, neyin uygulandığını değil, neyin iddia edildiğini kaydeder&#46;
3. **Anahtarın ötesindeki kimlik**: makbuz &#34;bu içerik bu anahtarla imzalandı&#34; der&#46; &#34;Bu kişiye yetki verdi&#34; demez&#46; Bir anahtarı kişi veya kuruluşla ilişkilendirmek ayrı bir kimlik altyapısı gerektirir (dizin, açık anahtar kayıt defteri vb&#46;).
4. **Girdilerin doğruluğu**: agent manipüle edilmiş bir istem alıp buna göre hareket ederse makbuz eylemi doğru şekilde kaydeder&#46; Makbuzlar girdi doğrulamasından sonra gelir; onun yerini tutmaz&#46;
5. **Yürütme veya gerçek dünyadaki etki**: çağrı sonrası bir makbuz, düzenleyenin gerçekleştiğini iddia ettiği şeyi kaydeder&#46; Kabulü kanıtlamak veya harici bir etkiyi mutabakata bağlamak için gerçek yürütücüden ya da sağlayıcı sınırından kanıt gerekir&#46;
6. **Eksiksizlik**: bir makbuzun bulunmaması; eylemin engellendiği, atlandığı, kaybolduğu veya izlenmediği anlamına gelebilir&#46; Yokluk ancak kimliği doğrulanmış kapalı bir küme içinde kanıt olur&#46;
7. **Güvenilir zaman**: imzalı bir zaman damgası, imzalayanın bu değeri taşıdığını kanıtlar; değerin doğru olduğunu değil&#46; Güvenilir zaman için ayrı bir zaman otoritesi veya tanıklık edilmiş bir kontrol noktası gerekir&#46;

**Makbuzdaki anahtar, doğrulama için kullandığınız anahtar değildir.** Bu, 3&#46; maddeden çıkar ve anlayışınızı değil kodunuzu değiştirmeniz gereken noktadır&#46; Yukarıdaki örnekteki `public_key` kendi başına yeterli olması için yer alır&#46; Doğrulayıcı ona asla güvenmemelidir&#46; Herkes bir makbuzu alıp değiştirebilir, kendi oluşturduğu bir anahtarla imzalayabilir ve o anahtarı makbuza gömebilir; sonuç kendi kendine göre kusursuzca doğrulanır&#46; Bu, sabitlenmiş yapılandırmadır `04_resigned_receipt.json` içinde `sample_receipts/`ve bu nedenle `verify_receipt` yukarıda anahtarı makbuzdan okumak yerine bağımsız değişken olarak alır&#46; Düzenleyenin anahtarını bağımsız olarak, aşağıdaki Üretim Kontrol Listesi&#39;ndeki JWK Set&#39;inden veya önceden sabitlediğiniz başka bir güven dayanağından edinin ve doğrulamayı bu anahtara göre yapın&#46; Aynı zarfla gelen bir anahtarla denetlenen imza, yalnızca zarfın kendi içinde tutarlı olduğunu kanıtlar&#46;

Bu sınır iki nedenle önemlidir&#58;

- Makbuzların ne işe yaradığını gösterir&#58; Kurumlar arasında bile agent davranışını denetlenebilir ve kurcalamaya karşı dayanıklı kılmak&#46;
- Hâlâ ihtiyaç duyduğunuz ek katmanları gösterir&#58; girdi doğrulama (Ders 6), politika uygulaması (aşağıda kısaca ele alınmıştır)ve kimlik altyapısı (bu dersin kapsamı dışındadır).

Yaygın bir hata, &#34;makbuzlarımız var&#34; demenin &#34;yönetişimimiz var&#34; anlamına geldiğini varsaymaktır&#46; Öyle değildir&#46; Makbuzlar bir temeldir&#46; Yönetişim, bu temelin üzerine kurduğunuz sistemdir&#46;

## Onay Verenin İmzasını Tam Eyleme Bağlama

Yukarıdaki 3&#46; madde ayrı bir bölümü hak ediyor&#58; eylem makbuzu &#34;bu anahtar bu içeriği imzaladı&#34; der; asla &#34;bir insan yetki verdi&#34; demez&#46; Yüksek riskli eylemlerde (geri ödemeler, silme işlemleri, banka havaleleri), ayrı bir onay veren imzası tam eylemi bağlayabilir&#46; Bu anahtarı bir kişiyle ilişkilendirmek ve kişinin hazır bulunduğunu denetlemek ayrı sorumluluklar olmaya devam eder&#46;

Devam niteliğindeki not defteri `code_samples/human-authorization-receipts.ipynb` ikinci bir makbuz türü ekler `human.approval.v1`, dersin makbuzlarıyla aynı zarf biçiminde (kanonik JCS baytları üzerinde Ed25519 ile imzalanan türlendirilmiş bir yük; `signature` nesnesi imzalı baytların dışında kalır)&#46; Bir onay veren anahtarı şunu imzalar&#58; **eylemin tamamını kanonik biçimde ve hash&#39;ini**; bir agent anahtarı ise şu iddiayı imzalar&#58; **aynı eylem hash&#39;ini taşıyan** ve bir `parent_approval_ref`, yani `receipt_hash` onayın, `previous_receipt_hash` yukarıda oluşturduğunuz zincirdekiyle aynı kuralı izleyen&#46; Bir `verify_chain` her iki öğeyi de şu kapsamda doğrular&#58; **ayrı ayrı sabitlenmiş anahtar kayıt defterleri** (onay veren anahtarları ile agent anahtarları), böylece kod yolu ortak olur ama yetkililer asla aynı olmaz&#46;

Bunun sağladığı özellik, dikkatle ifade edilirse şudur&#58; *sabitlenmiş onay veren anahtarı, tam olarak bu
eylemi imzaladı ve agent anahtarı daha sonra aynı eylem hash&#39;ini taşıyan bir beyan imzaladı.*
Bu yararlı bir kanıttır; ancak kendi başına eylemin yürütüldüğünü kanıtlamaz&#46; Yürütmeyi
denetlemek için tam onayın gerçek yürütücü sınırında da bir kez rezerve edilip kullanılması gerekir;
sağlayıcıdan sonucu bilinmeyen durumlar körü körüne yeniden denenmek yerine bilinmez olarak kalmalıdır&#46; Not defterindeki ret senaryoları makbuz zinciri katmanını sınar&#58;
kurcalama, şaşırmış vekil, her iki tarafta sahte anahtarlar ve hatalı biçimlendirilmiş girdi;

- Eski yetki
- **sürümü geçerliliğini koruyan ancak politika sürümü değiştiği, onay verenin anahtarı sabitlenmiş kayıt defterinden çıkarıldığı veya onay, sağlanan doğrulama zamanından önce sona erdiği için yine de reddedilen bir imza;**: Hash ikamesi
- **şuna işaret eden, geçerli şekilde imzalanmış bir eylem makbuzu&#58;**: gerçek *şunu bağlayan bir onay&#58;* farklı *kanonik eylem&#46;* Her hata farklı bir nedenle reddedilir; böylece reddi inceleyen denetçi yetkinin mi eskidiğini, yoksa iddia edilen eylemin mi değiştiğini anlayabilir&#46; Doğrulama salt okunur ve tekrarlanabilirdir&#58; Onayı kullanmaz veya bir sağlayıcıyı çağırmaz&#46; Ayrı bir yürütücünün kalıcı, atomik yeniden oynatma korumasına ve açık başarı, başarısızlık ve belirsiz sonuçlara ihtiyacı vardır&#46; İnsan onayı makbuzu, bu dersin tanımladığı eğitsel bir bileşimdir; şu tanımlı bir makbuz türü değildir&#58;

Her hata farklı bir nedenle reddedilir; böylece reddi inceleyen denetçi yetkinin mi eskidiğini, yoksa iddia edilen eylemin mi değiştiğini anlayabilir&#46; Doğrulama salt okunur ve tekrarlanabilirdir&#58; Onayı kullanmaz veya bir sağlayıcıyı çağırmaz&#46; Ayrı bir yürütücünün kalıcı, atomik yeniden oynatma korumasına ve açık başarı, başarısızlık ve belirsiz sonuçlara ihtiyacı vardır&#46; İnsan onayı makbuzu, bu dersin tanımladığı eğitsel bir bileşimdir; şu tanımlı bir makbuz türü değildir&#58; `draft-farley-acta-signed-receipts`.

## Üretim Referansları

Bu dersteki Python kodu, her satırı okuyup tam olarak ne olduğunu anlayabilmeniz için kasıtlı olarak olabildiğince yalın tutulmuştur. Üretim ortamında iki seçeneğiniz vardır:

1. **Doğrudan kriptografik temel öğeler üzerine kurun.** Yukarıda gördüğünüz 50 satır birçok kullanım durumu için yeterlidir. PyNaCl (Ed25519) ve `jcs` paketi (kurallı JSON) bakımı iyi yapılan ve denetlenen kütüphanelerdir.

2. **Üretim ortamına uygun bir makbuz kütüphanesi kullanın.** Birkaç açık kaynaklı proje, aynı örüntüyü ek özelliklerle uygular (anahtar döndürme, toplu doğrulama, JWK Set dağıtımı, politika motorlarıyla entegrasyon):
   - İmzalama hattı, bağımsız bir IETF Internet-Draft'taki JCS ve imza kapsamı kurallarını kullanır ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/)revizyon 02). Bu dersteki yalın eğitim amaçlı makbuz, taslağın `{payload, signature}` zarf yapısından farklıdır ve taslağa uygun bir uygulama olarak sunulmamaktadır. Taslak, kendi tel biçimini hedefleyen uygulamalar için ortak bir uygunluk test paketi yayımlar ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) .
   - Microsoft Agent Governance Toolkit, makbuzları Cedar tabanlı politika kararlarıyla birleştirir; uçtan uca bir örnek için bu depodaki 33. Öğretici'ye bakın.
   - Şu `protect-mcp` (npm) ve `@veritasacta/verify` (npm) paketleri, makbuz imzalama ve çevrimdışı doğrulama için Node tabanlı bir uygulama sunar. Herhangi bir MCP sunucusunu, kurcalamayı belli eden bir denetim iziyle sarmalamak üzere tasarlanmıştır; buna, beklemedeki bir eylemin eylem özetiyle ilişkilendirilmiş bir onay makbuzu ürettiği, eş imza beklemeli bir akış da dahildir (masaüstü akışında WebAuthn desteklidir), yukarıdaki insan yetkilendirme not defteriyle aynı onay makbuzu örüntüsüdür.
   - Şu **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) LangChain ve CrewAI entegrasyonlarıyla aynı Ed25519 + JCS imzalama örüntüsünü Python'da sunar; yayımlanmış çapraz doğrulama test vektörleri ve [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tamamlayıcı bir kesin eylem uygulama katmanı sunar: çevrimdışı doğrulanabilir onay makbuzları, sabitlenmiş WebAuthn veya yeter sayı yetkisi, yürütücü sınırında tek seferlik kullanım ve açık bir belirsiz sonuç yolu. Çerçeve bağdaştırıcıları makbuzu, harici bir etkinin gerçekleştiğinin kanıtı değil, gerekli bir kanıt unsuru olarak ele alır.

Kendi çözümünüzü geliştirmekle bir kütüphane kullanmak arasındaki tercih, kendi JWT kütüphanenizi yazmakla test edilmiş bir kütüphane kullanmak arasındaki tercihe benzer: ikisi de makuldür; kütüphane zaman kazandırır ve denetim kapsamını daraltır; sıfırdan geliştirmek ise her temel öğeyi anlamaya zorlar. Bu ders, her iki seçeneğin de temelini oluşturmanız için sıfırdan geliştirme yolunu öğretir.

## Bilgi Kontrolü

Alıştırmaya geçmeden önce konuyu anlayıp anlamadığınızı sınayın.

**1. Bir makbuz, aracının özel Ed25519 anahtarıyla imzalanır. Denetçinin yalnızca açık anahtarı vardır. Denetçi makbuzu çevrimdışı doğrulayabilir mi?**

<details>
<summary>Yanıt</summary>

Evet, kriptografik doğrulama için yalnızca açık anahtar ve imzalanmış baytlar gerekir. Yine de
denetçinin kabul edilen açık anahtarı makbuzdan bağımsız olarak edinmesi ve sabitlemesi gerekir.
Bu güven yapılandırması oluşturulduktan sonra ağ çağrısı gerekmez.
</details>

**2. Bir saldırgan, daha izin verici bir politika tarafından yönetildiğini ileri sürmek için makbuzun `policy_id` alanını değiştirir. İmza özgün yük üzerinden hesaplanmıştır. Doğrulama sırasında ne olur?**

<details>
<summary>Yanıt</summary>

Doğrulama başarısız olur. İmza, özgün yükün kurallı baytları üzerinden hesaplanmıştır; yükteki herhangi bir alanı değiştirmek bu baytları değiştirir ve imzayı geçersiz kılar. Saldırganın yeni ve geçerli bir imza oluşturmak için özel anahtara ihtiyacı olur, ancak bu anahtar onda yoktur.
</details>

**3. Makbuz neden ham bağımsız değişkenler ve sonuç yerine bir `tool_args_hash` ve `result_hash` içerir?**

<details>
<summary>Yanıt</summary>

İki nedeni vardır. İlk olarak, ham içeriğin sızmasının sorun oluşturduğu ortamlarda makbuzun arşivlenmesi veya iletilmesi gerekebilir (kişisel olarak tanımlanabilir bilgiler, iş verileri) sorun oluşturabilir. Özetleme makbuzu küçük, içeriği de gizli tutar; denetçi, özetin ayrıca depolanan gerçek içerik kopyasıyla eşleştiğini doğrular. İkinci olarak özetlerin boyutu sabittir; özet içeren bir makbuz, girdilerin ve çıktıların boyutu ne olursa olsun sınırlı boyutta kalır.
</details>

**4. `previous_receipt_hash` alanı her makbuzu bir önceki makbuza bağlar. Bir saldırgan zincirin ortasındaki bir makbuzu sessizce silerse hangileri geçersiz olur?**

<details>
<summary>Yanıt</summary>

Silinen makbuzdan sonra gelen tüm makbuzlar. Bunların `previous_receipt_hash` alanları artık gerçek zincirle eşleşmez (çünkü başvurdukları makbuz artık mevcut değildir ya da zincir artık farklı bir öncekine işaret eder). Silme işlemini gizlemek için saldırganın sonraki tüm makbuzları yeniden imzalaması gerekir; bunun için yayıncının özel anahtarı gerekir. Başka bir anahtarla atılan yeni imza, yayıncının anahtarıyla denetlendiğinde geçersiz olur.
</details>

**5. Bir makbuz doğrulamadan başarıyla geçiyor. Bu, aracının eyleminin doğru, yerinde veya politikaya uygun olduğunu kanıtlar mı?**

<details>
<summary>Yanıt</summary>

Hayır. Sabitlenmiş bir anahtar ve zincir bağlamında geçerli bir makbuz; imzanın kime atfedildiğini,
içerik bütünlüğünü ve sunulan önceki makbuza bağlantıyı kanıtlar. Ancak
eylemin doğru olduğunu veya yürütüldüğünü, politikanın değerlendirildiğini ya da zaman damgasının
güvenilir olduğunu veya kayıt kümesinin eksiksiz olduğunu KANITLAMAZ. Bu, dersteki en önemli sınırdır.
</details>

## Alıştırma

Açın `code_samples/18-signed-receipts.ipynb` ve dört bölümün tamamını bitirin:

1. **1. Bölüm**: İlk makbuzunuzu imzalayıp doğrulayın.
2. **2. Bölüm**: Makbuzu kurcalayın ve doğrulamanın başarısız olduğunu gözlemleyin.
3. **3. Bölüm**: Üç makbuzlu bir zincir oluşturup zincir bütünlüğünü doğrulayın.
4. **4. Bölüm**: Örüntüyü Microsoft Agent Framework ile oluşturulmuş bir aracıya uygulayın: bir araç çağrısını makbuz imzalamayla sarın, ardından makbuzu bağımsız olarak doğrulayın.

**Ek görev 1:** Makbuz şemasını kendi seçeceğiniz ek bir alanla genişletin (örneğin izleme için bir istek kimliği), bu alanı içerecek şekilde kurallı imzalama mantığını güncelleyin ve makbuzun doğrulamadan geçerek hâlâ aynı biçimde geri elde edildiğini onaylayın. Ardından imzalama sonrasında alanı değiştirip doğrulamanın başarısız olduğunu onaylayın. Böylece kurallı kodlamadaki her baytın imzaya nasıl katkıda bulunduğunu anlamak zorunda kalırsınız.

**Ek görev 2:** Makbuzlarınızdan ikisinin SHA-256 özetini alın (kurallı baytlarını belirlenimci bir sırada birleştirin) ve ortaya çıkan özeti, üçüncü bir makbuza imzalamadan önce yeni bir alan olarak ekleyin. Üç makbuzun da doğrulamadan geçerek aynı biçimde geri elde edildiğini doğrulayın. Böylece tek adımlı bir dahil olma kanıtı oluşturmuş olursunuz: üçüncü makbuzu elinde bulunduran herkes, içeriklerini açıklamak zorunda kalmadan ilk iki makbuzun imzalandığı sırada mevcut olduğunu kanıtlayabilir. Ölçekli olarak seçici açıklamalı makbuzların kullandığı örüntü budur (Merkle taahhütleri, RFC 6962).

## Sonuç

Kriptografik makbuzlar, yapay zekâ aracılarına şu niteliklere sahip bir denetim izi sağlar:

- **Sabitlenmiş güven altında bağımsız olarak doğrulanabilir**: kabul edilmiş açık anahtarlara ve imzalanmış baytlara sahip bir taraf, bir hizmete bağımlı olmadan doğrulama yapabilir.
- **Kurcalama belli olur**: herhangi bir değişiklik imzayı geçersiz kılar.
- **Taşınabilir**: makbuz küçük bir JSON dosyasıdır; arşivlenebilir, iletilebilir ve her yerde doğrulanabilir.
- **Standartlarla uyumlu**: Ed25519 üzerine kuruludur (RFC 8032), JCS (RFC 8785)ve SHA-256; bunların tümü yaygın olarak kullanılan temel öğelerdir.

Bunlar girdi doğrulamanın, politika uygulamanın, yürütücü kabulünün,
sonuç kanıtlarının, eksiksizlik denetimlerinin veya kimlik altyapısının yerini tutmaz. Bu katmanların
temelini oluştururlar. Düzenlemeye tabi veya birden çok kuruluşu kapsayan iş akışlarında makbuzlar, belirli
yayıncı beyanlarının denetçinin kendi güven yapılandırması altında bağımsız olarak denetlenebilmesini sağlar.

En önemli çıkarım şudur: makbuzlar, belirli bir anahtarın belirli bir içeriği imzaladığını kanıtlar.
Taşınan bir zaman damgası, ayrıca zaman tasdiki yapılmadıkça imzalayanın beyanıdır. Bir
makbuz, içeriğinin doğru olduğunu, bir eylemin yürütüldüğünü veya
kayıt kümesinin eksiksiz olduğunu kanıtlamaz. Bu ayrımları kesin biçimde koruyun.

## Üretim Ortamı Kontrol Listesi

Bu dersten, makbuz imzalayan aracıları gerçek bir ortamda dağıtmaya geçmeye hazır olduğunuzda:

- [ ] **İmzalama anahtarını geliştiricinin dizüstü bilgisayarından çıkarın.** Azure Key Vault, AWS KMS veya bir donanım güvenlik modülü kullanın. Makbuzlarınızı imzalayan özel anahtar asla kaynak kodu deposunda veya uygulama makinelerinde düz metin olarak tutulmamalıdır.
- [ ] **Doğrulayıcı anahtar güvenini tesis edin.** Anahtarları bir JWK Set veya kayıt defteri üzerinden yayımlayın; ardından güvenen tarafların kabul edilen yayıncı kimliğini, anahtar kümesini ve döndürme politikasını her makbuzun dışında sabitlemesini sağlayın. Tek başına satır içi bir anahtar, güven çıpası değildir.
- [ ] **Zinciri harici olarak sabitleyin.** En son zincir başı özetini düzenli aralıklarla bir şeffaflık günlüğüne yazın (Sigstore Rekor, RFC 3161 zaman damgası yetkilisi veya ikinci bir dahili sistem) böylece harici bir taraf "bu zincirin şu zamanda mevcut olduğunu" doğrulayabilir.
- [ ] **Makbuzları değiştirilemez biçimde depolayın.** Yalnızca eklemeye izin veren blob depolama (değiştirilemezlik ilkelerine sahip Azure Storage, AWS S3 Object Lock) bir çalışanın depolama katmanında geçmişi yeniden yazmasını önler.
- [ ] **Saklama süresini belirleyin.** Birçok mevzuat uyumluluk rejimi, verilerin yıllarca saklanmasını gerektirir. Makbuzların büyümesini planlayın (her bir makbuz ~500 bayttır; günde 10 bin çağrı yapan bir aracı yılda ~1,8 GB veri üretir).
- [ ] **Makbuzların kapsamadığı konuları belgeleyin.** Makbuzlar atfı, bütünlüğü ve sıralamayı kanıtlar. Çalıştırma kılavuzunuz, hangi ek denetimlerin (girdi doğrulama, politika uygulama, hız sınırlama, kimlik altyapısı) yönetişim yaklaşımınızda makbuzların yanında yer aldığını açıkça listelemelidir.

### Yapay Zekâ Aracılarını Güvenli Hale Getirme Hakkında Daha Fazla Sorunuz mu Var?

Katılın: [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) diğer öğrenenlerle tanışın, danışma saatlerine katılın ve yapay zekâ aracıları hakkındaki sorularınıza yanıt alın.

## Bu Dersin Ötesinde

Bu ders, tek makbuz imzalamayı ve özet zincirli dizileri ele alır. Aynı temel öğeler, yönetişim yaklaşımınız olgunlaştıkça karşılaşabileceğiniz daha gelişmiş birkaç örüntüde bir araya getirilebilir:

- **Seçici açıklama.** Bir makbuzun alanları bağımsız olarak taahhüt altına alındığında (RFC 6962 tarzı Merkle ağacı), belirli alanları belirli denetçilere açıklayabilir ve geri kalan alanları açığa çıkarmadan değişmediklerini kanıtlayabilirsiniz. Aynı makbuzun hem kapsamlı denetimi (tamlık isteyen) hem de GDPR gibi veri minimizasyonu düzenlemelerini (denetçinin yalnızca gerekli olanı görmesini isteyen).
- **karşılaması gerektiğinde kullanışlıdır..** İmza anahtarı ele geçirilirse, o anahtarla imzalanmış tüm makbuzları belirli bir zamandan itibaren güvenilmez olarak işaretlemenin bir yoluna ihtiyacınız olur. Standart örüntüler: kısa ömürlü imzalama anahtarlarıyla yayımlanan bir iptal listesi veya iptal kayıtları içeren bir şeffaflık günlüğü.
- **İki taraflı / bölünmüş imzalı makbuzlar.** Bazı uygulamalar imzalı yükü yürütme öncesi (`authorization_*`) ve yürütme sonrası (`result_*`) bölümlere ayırır ve bu bölümleri bağımsız olarak imzalar; bu, yetkilendirme kararıyla gözlemlenen sonucun farklı aktörlerce veya farklı zamanlarda üretilmesi durumunda kullanışlıdır. Bu yaklaşım, bu derste öğretilen makbuz biçiminin üzerine eklenebilir.
- **Yük bileşimi.** Bir makbuz, içine koyduğunuz baytları mühürler `result_hash`. Gerçek dünyadaki yükler genellikle tek bir araç çağrısının sonucundan daha zengindir: karar öncesi akıl yürütme (model tahmini, değerlendirilen seçenekler, kanıt ve eksiksizliği, risk durumu, hesap verebilirlik zinciri, eşik sonucu) tek bir makbuzla mühürlenen yükün içinde yer alabilir. Böylece makbuz biçimi yalın kalırken yük şemaları alana göre gelişebilir.
- **Uygulamalar arası uygunluk.** Aynı makbuz biçiminin birbirinden bağımsız birden fazla uygulaması (Python, TypeScript, Rust, Go) ortak test vektörleriyle birbirlerini doğrular. Kendi uygulamanızı geliştiriyorsanız yayımlanmış vektörlerle doğrulama yapmak, tel uyumluluğunu teyit eder.
- **Kuantum sonrası geçiş.** Ed25519 bugün yaygın olarak kullanılır ancak kuantuma dayanıklı değildir. Bir `alg` etiketi tek başına geçiş anlamına gelmez: profil; ML-DSA anahtar kodlamasını, kurallı imzalı baytları, doğrulamayı, güvenen taraf politikasını, daha zayıf sürüme düşürmeye karşı direnci ve geçiş semantiğini tanımlamalıdır. Uyumluluk iddialarında bulunmadan önce ortak vektörlerle çift imzalı bir geçiş planlayıp test edin.

## Ek Kaynaklar

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Makineler Arası Erişim Denetimi için İmzalı Karar Makbuzları</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry için Sorumlu Yapay Zekâ</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards Eğrisi Dijital İmza Algoritması (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON Kurallılaştırma Şeması (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Sertifika Şeffaflığı</a> (Seçici açıklamalı makbuzlarda kullanılan Merkle ağacı yapısı)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Öğretici 33: Çevrimdışı Doğrulanabilir Karar Makbuzları</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Uygulamalar arası uygunluk test vektörleri</a> bu derste kullanılan makbuz biçimi için (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl belgeleri</a> (Python'da Ed25519)

## Önceki Ders

[Yerel Yapay Zekâ Ajanları Oluşturma](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->