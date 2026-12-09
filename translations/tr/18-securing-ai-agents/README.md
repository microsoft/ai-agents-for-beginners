[Ders videosunu izleyin: AI Aracılarını Kriptografik Makbuzlarla Güvence Altına Alma](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Ders videosu ve küçük resmi, 14 / 15. ders örüntüsüne uygun olarak birleştirme sonrasında Microsoft içerik ekibi tarafından eklenecektir.)_

# AI Aracılarını Kriptografik Makbuzlarla Güvence Altına Alma

## Giriş

Bu derste şunlar ele alınacaktır:

- AI aracıları için denetim izlerinin uyumluluk, hata ayıklama ve güven açısından neden önemli olduğu.
- Kriptografik makbuzun ne olduğu ve imzasız bir günlük satırından nasıl farklılaştığı.
- Python ile bir aracının araç çağrısı için imzalı makbuzun nasıl oluşturulacağı.
- Bir makbuzun çevrimdışı olarak nasıl doğrulanacağı ve kurcalamanın nasıl tespit edileceği.
- Makbuzların nasıl zincirleneceği; böylece birini kaldırmanın veya sırasını değiştirmenin zinciri bozması.
- Makbuzların neyi kanıtladığı ve özellikle neyi kanıtlamadığı.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Aracı eylemleri için kriptografik kaynak bilgisini gerekli kılan hata türlerini belirlemek.
- Kanonik bir JSON yükü üzerinde Ed25519 imzalı bir makbuz oluşturmak.
- Yalnızca imzalayanın açık anahtarını kullanarak bir makbuzu bağımsız şekilde doğrulamak.
- Değiştirilmiş bir makbuz üzerinde doğrulamayı yeniden çalıştırarak kurcalamayı tespit etmek.
- Makbuzlardan karma zincirli bir dizi oluşturmak ve zincirin neden önemli olduğunu açıklamak.
- Makbuzların kanıtladıkları (atfetme, bütünlük, sıralama) ile kanıtlamadıkları (eylemin doğruluğu, politikanın sağlamlığı) arasındaki sınırı tanımak.

## Sorun: Aracınızın Denetim İzi

Contoso Travel için bir AI aracısı devreye aldığınızı düşünün. Aracı müşteri isteklerini okuyor, seçenekleri bulmak için bir uçuş API'sini çağırıyor ve müşteri adına koltuk rezervasyonu yapıyor. Geçen çeyrekte aracı 50.000 rezervasyon gerçekleştirdi.

Bugün bir denetçi geliyor. Basit bir soru soruyor: "Aracınızın ne yaptığını gösterin."

Günlük dosyalarınızı teslim ediyorsunuz. Denetçi onlara bakıp daha zor bir soru soruyor: "Bu günlüklerin değiştirilmediğini nereden bilebilirim?"

Denetim izi sorunu budur. Günümüzdeki aracı dağıtımlarının çoğu şunlara dayanıyor:

- **Uygulama günlükleri**: aracının kendisi tarafından yazılır, dosya sistemine erişimi olan herkes tarafından düzenlenebilir.
- **Bulut günlük hizmetleri**: platform düzeyinde kurcalamaya karşı dayanıklıdır, ancak yalnızca denetçi platform işletmecisine güveniyorsa.
- **Veritabanı işlem günlükleri**: veritabanı değişiklikleri için uygundur, ancak keyfi araç çağrıları için değil.

Bunların hiçbiri, denetçinin birine (size, bulut sağlayıcınıza veya veritabanı satıcınıza) güvenmesini gerektirmeden sorusuna yanıt veremez. Dahili kullanım için bu güven çoğu zaman kabul edilebilir. Düzenlemeye tabi iş yüklerinde (finans, sağlık, AB Yapay Zekâ Yasası kapsamındaki her şey) ise kabul edilemez.

Kriptografik makbuzlar, imzalı bir beyanı bağımsız olarak
doğrulanabilir hâle getirerek bu sorunu daraltır. Denetçinin yine de imzalama anahtarına ve
beyanı üreten bileşene güvenmek için bant dışı bir gerekçeye ihtiyacı vardır. Gömülü bir anahtar,
verenin kimliğini veya uygulama noktasını değil, öz tutarlılığı kanıtlar.

## Kriptografik Makbuz Nedir?

Makbuz, bir aracının ne yaptığını kaydeden ve dijital imzayla imzalanmış bir JSON nesnesidir.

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

En basit hâliyle bir makbuz şöyle görünür:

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

İşlevi yerine getiren üç özellik vardır:

1. **İmza**. Makbuz, aracının ağ geçidi tarafından Ed25519 özel anahtarı kullanılarak imzalanır. İlgili açık anahtara sahip herkes imzayı çevrimdışı doğrulayabilir. Güvenen taraf bu anahtarı sabitlemeli veya makbuzun dışındaki güvenilir bir kayıt defterinden çözümlemelidir. İmzalı herhangi bir alanın kurcalanması imzayı geçersiz kılar.

2. **Kanonik kodlama**. Makbuz, imzalanmadan önce JSON Canonicalization Scheme (JCS, RFC 8785) kullanılarak serileştirilir. Bu, aynı mantıksal makbuzu üreten iki uygulamanın bayt düzeyinde özdeş çıktı üretmesini sağlar. Kanonikleştirme olmadan farklı JSON serileştiricileri aynı içerik için farklı imzalar üretir.

3. **Karma zincirleme**. `previous_receipt_hash` alanı her makbuzu bir öncekine bağlar. Bir makbuzun kaldırılması veya sırasının değiştirilmesi sunulan diziyi bozar. Kesilmeyi ya da imzalayan tarafından kontrol edilen bir yeniden yazımı tespit etmek için ayrıca sabitlenmiş güncel bir zincir başlığı, bağımsız olarak tanıklık edilmiş bir kontrol noktası veya kimliği doğrulanmış kapalı bir popülasyon taahhüdü gerekir.

Birlikte bu özellikler üç güvence sağlar:

- **Bir anahtara atfetme**: bu içerik bu anahtar tarafından imzalanmıştır. Kurumsal veya kişisel kimlik için güvenilir bir anahtar bağı gerekir.
- **Bütünlük**: içerik imzalandığından beri değişmemiştir.
- **Doğrulanmış dizi içindeki sıralama**: bu makbuz, belirtilen önceki makbuza bağlanır.

## Python'da Makbuz Oluşturma

Makbuz oluşturmak için özel bir kitaplığa ihtiyacınız yoktur. Kriptografik ilkeller yaygın olarak kullanılabilir ve mantık birkaç düzine Python satırından ibarettir.

`code_samples/18-signed-receipts.ipynb` içindeki uygulamalı alıştırmalar tüm akışı adım adım açıklar. Kaynak denetimindeki `code_samples/18-signed-receipts.execution-receipt.json`, dersin kayıtlı çıktılarını değiştirmeden son temiz çalıştırmadaki tam not defteri karmasını, Python ortamını, hücre sayısını ve denetimleri kaydeder. Özet sürümü:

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

İmzalama işlem hattının tamamı budur. Not defterindeki alıştırmalar her adımı açıklar.

## Makbuzu Doğrulama ve Kurcalamayı Tespit Etme

Doğrulama, işlemin tersidir:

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

Bu işlev bir makbuzla verenin açık anahtarını alır ve imza geçerliyse `True`, hatalı biçimlendirilmiş girdi dâhil diğer durumlarda `False` döndürür. Ağ çağrısı veya doğrulama hizmeti gerekmez: verenin anahtarına sahip olduğunuzda doğrulama tamamen yerel ve çevrimdışıdır. Yine de gereken, makbuzun kendisi dışındaki bir kaynaktan edinilmiş bu anahtardır.

Kurcalama tespitini iş başında görmek için not defteri şu adımları izler:

1. Geçerli bir makbuz oluşturup doğrulamadan geçtiğini onaylama.
2. `tool_args_hash` alanının bir baytını değiştirme.
3. Doğrulamayı yeniden çalıştırıp başarısız olduğunu görme.
4. Yeniden kurcalama, ancak bu kez saldırganın oluşturduğu bir anahtarla yeniden imzalayıp o anahtarı makbuza gömme.

Üzerinde durmaya değer olan 4. adımdır. Bu makbuz kendi içinde tutarlıdır: imzası hem içeriği hem de taşıdığı anahtar için gerçektir; dolayısıyla içindeki anahtara göre doğrulamadan geçer. Yalnızca verenin gerçek anahtarına göre kontrol edildiğinde başarısız olur. 2. ve 3. adımlar yeniden imzalama zahmetine girmeyen saldırganı yakalar; 4. adım ise yeniden imzalayan saldırganı yakalar.

Bu, makbuzların kurcalamaya karşı dayanıklı olduğunun pratik gösterimidir: saldırganın sağlamadığı bir anahtara göre doğrulama yaptığınız sürece imzalı bir alandaki her değişiklik imzayı bozar. `signature` nesnesinin kendisi imzalı baytların dışındadır; doğruladığınız anahtarın makbuzun kendisi dışındaki bir kaynaktan gelmesi bu yüzden gerekir.

## Çok Adımlı Aracılar için Makbuzları Zincirleme

Tek bir imzalı makbuz bir eylemi korur. Makbuz zinciri ise bir eylem dizisini korur.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Her makbuz kendisinden önceki makbuzun karmasını kaydeder. 2. makbuzu sessizce kaldırmak için saldırganın şunlardan birini yapması gerekir:

- 3. makbuzun `previous_receipt_hash` alanını değiştirmek (3. makbuzun imzasını bozar), VEYA
- Değiştirilmiş 3. makbuz için yeni bir imza üretmek (aracının özel anahtarını gerektirir).

Özel anahtar bir donanım anahtar kasasındaysa ve doğrulayıcılar her makbuzu bağımsız olarak edinilmiş verenin açık anahtarına göre kontrol ediyorsa (yayımlanmış bir JWK Set veya sabitlenmiş bir yapılandırma değeri), tespit edilmeden bu saldırıların hiçbiri gerçekleştirilemez. Anahtarı her makbuza eklemek yeterli değildir: saldırgan kendi anahtarıyla yeniden imzalayıp onun yerine bu anahtarı gömebilir; bu da `04_resigned_receipt.json` fikstürüdür.

Not defteri şu adımları izler:

1. Üç makbuzdan oluşan bir zincir oluşturma.
2. Her makbuzun `previous_receipt_hash` değerinin, önceki makbuzun gerçek karmasıyla eşleştiğini doğrulama.
3. Ortadaki makbuzlardan birini kurcalayıp zincirin tam o noktada bozulduğunu görme.

Harici bir denetçinin kendi
sabitlenmiş veren anahtarları ve zincir kontrol noktalarını kullanarak, değiştirilebilir günlük deponuza güvenmeden doğrulayabileceği bir denetim izini bu şekilde oluşturursunuz.

## Makbuzların Kanıtladıkları (ve Kanıtlamadıkları)

Bu, dersin en önemli bölümüdür. Makbuzlar güçlüdür, ancak güçlerinin sınırları vardır.

**Makbuzlar üç şeyi kanıtlar:**

1. **Atfetme**: belirli bir anahtar belirli bir yükü imzalamıştır.
2. **Bütünlük**: yük imzalandığından beri değişmemiştir.
3. **Sunulmuş, doğrulanmış bir dizi içindeki sıralama**: bu makbuz, belirtilen önceki makbuza bağlanır.

**Makbuzlar şunları kanıtlamaz:**

1. **Doğruluk**: aracının eyleminin doğru eylem olduğunu. Yanlış bir yanıt için de doğru bir yanıt kadar kolayca makbuz imzalanabilir.
2. **Politika uyumluluğu**: `policy_id` içinde belirtilen politikanın gerçekten değerlendirilmiş olduğunu veya kontrol edilseydi bu eyleme izin vereceğini. Makbuz, neyin uygulandığını değil, neyin iddia edildiğini kaydeder.
3. **Anahtarın ötesinde kimlik**: makbuz "bu anahtar bu içeriği imzaladı" der. "Bu kişiye yetki verildi" demez. Bir anahtarı kişiyle veya kuruluşla ilişkilendirmek için ayrı bir kimlik altyapısı (dizin, açık anahtar kayıt defteri vb.) gerekir.
4. **Girdilerin doğruluğu**: aracı manipüle edilmiş bir istem alıp buna göre hareket ederse makbuz eylemi doğru şekilde kaydeder. Makbuzlar girdi doğrulamasından sonra gelir; onun yerine geçmez.
5. **Gerçekleştirme veya gerçek dünyadaki etki**: çağrı sonrası bir makbuz, verenin gerçekleştiğini iddia ettiği şeyi kaydeder. Kabulü kanıtlamak veya harici bir etkiyi uzlaştırmak için gerçek yürütücüden ya da sağlayıcı sınırından kanıt gerekir.
6. **Eksiksizlik**: bir makbuzun bulunmaması eylemin engellendiği, atlandığı, kaybolduğu veya enstrümante edilmediği anlamına gelebilir. Yokluk ancak kimliği doğrulanmış kapalı bir popülasyon içinde kanıt niteliği kazanır.
7. **Güvenilir zaman**: imzalı zaman damgası, imzalayanın bu değeri taşıdığını kanıtlar; değerin doğru olduğunu değil. Güvenilir zaman için ayrı bir zaman otoritesi veya tanıklık edilmiş bir kontrol noktası gerekir.

**Makbuzdaki anahtar, doğrulama yaptığınız anahtar değildir.** Bu, 3. maddeden çıkar ve anlamanızdan ziyade kodunuzu değiştirmeniz gereken tek noktadır. Yukarıdaki örnekteki `public_key`, örneğin kendi içinde yeterli olması için bulunur. Bir doğrulayıcı ona asla güvenmemelidir. Herkes bir makbuzu alıp değiştirebilir, kendi oluşturduğu bir anahtarla imzalayabilir ve o anahtarı gömebilir; sonuç kendi içinde kusursuz biçimde doğrulanır. `04_resigned_receipt.json` içindeki `sample_receipts/` fikstürü bunu gösterir ve yukarıdaki `verify_receipt` işlevinin anahtarı makbuzdan okumak yerine bağımsız bir bağımsız değişken olarak almasının nedeni budur. Verenin anahtarını bağımsız olarak, aşağıdaki Üretim Kontrol Listesi'ndeki JWK Set'ten veya önceden sabitlediğiniz başka bir güven kökünden edinin ve doğrulamayı bu anahtara göre yapın. Aynı zarfın içinden gelen bir anahtarla kontrol edilen imza, yalnızca zarfın kendi içinde tutarlı olduğunu kanıtlar.

Bu sınır iki nedenle önemlidir:

- Makbuzların ne işe yaradığını gösterir: kurumsal sınırlar arasında bile aracı davranışını denetlenebilir ve kurcalamaya karşı dayanıklı hâle getirmek.
- Hâlâ hangi ek katmanlara ihtiyaç duyduğunuzu gösterir: girdi doğrulama (6. Ders), politika uygulama (aşağıda kısaca ele alınmıştır) ve kimlik altyapısı (bu dersin kapsamı dışındadır).

Yaygın bir hata, "makbuzlarımız var" ifadesinin "yönetişimimiz var" anlamına geldiğini varsaymaktır. Böyle değildir. Makbuzlar bir temeldir. Yönetişim, bu temel üzerine kurduğunuz sistemdir.

## Onaylayanın İmzasını Tam Eyleme Bağlama

Yukarıdaki 3. madde kendi bölümünü hak ediyor: bir eylem makbuzu "bu anahtar bu içeriği imzaladı" der; asla "bir insan yetki verdi" demez. Yüksek riskli eylemler (para iadeleri, silme işlemleri, banka havaleleri) için ayrı bir onaylayıcı imzası tam eylemi bağlayabilir. Bu anahtarı bir kişiyle ilişkilendirmek ve kişinin hazır bulunduğunu kontrol etmek ayrı sorumluluklar olmaya devam eder.

Devam niteliğindeki `code_samples/human-authorization-receipts.ipynb` not defteri, dersin makbuzlarıyla aynı zarf biçiminde ikinci bir makbuz türü olan `human.approval.v1` ekler (kanonik JCS baytları üzerinde Ed25519 ile imzalanmış, türü belirtilmiş bir yük; `signature` nesnesi imzalı baytların dışındadır). Bir onaylayıcı anahtarı **eylemin tamamını ve özetini** imzalar; bir aracı anahtarı **aynı eylem özetini** ve `parent_approval_ref`, onayın `receipt_hash` değerini taşıyan bir iddiayı imzalar; bu, yukarıda oluşturduğunuz zincirdeki `previous_receipt_hash` ile aynı kuraldır. Tek bir `verify_chain`, her iki yapıyı da **ayrı sabitlenmiş anahtar kayıt defterleri** (onaylayıcı anahtarları ve aracı anahtarları) üzerinden işler; böylece kod yolu ortaktır, ancak yetkililer asla aynı değildir.

Bunun sağladığı özellik dikkatlice ifade edilirse şöyledir: *sabitlenmiş onaylayıcı anahtarı bu tam
eylemi imzaladı ve aracı anahtarı daha sonra aynı eylem özetini taşıyan bir beyan imzaladı.*
Bu yararlı bir kanıttır, ancak tek başına eylemin gerçekleştirildiğini kanıtlamaz. Yürütmeyi
kontrol etmek için tam onay, gerçek yürütücü sınırında ayrıca ayrılmalı ve bir kez
kullanılmalıdır; sağlayıcıdan gelen bilinmeyen sonuçlar, körü körüne
yeniden denenmek yerine bilinmeyen olarak kalmalıdır. Not defterindeki ret fikstürleri, makbuz zinciri katmanını sınar:

- kurcalama, yetkileri karıştırılmış vekil, her iki taraftaki sahte anahtarlar ve hatalı biçimlendirilmiş girdi;
- **geçerliliğini yitirmiş yetki**: hâlâ doğrulamadan geçen, ancak politika sürümü değiştiği, onaylayıcı anahtarı sabitlenmiş kayıt defterinden çıkarıldığı veya sağlanan doğrulama zamanından önce onayın süresi dolduğu için yine de reddedilen imza;
- **özet ikamesi**: farklı bir kanonik eylemi bağlayan *gerçek* bir onayı işaret eden, geçerli biçimde imzalanmış bir eylem makbuzu.

Her hata, farklı bir nedenle ret yanıtı verir; böylece reddi inceleyen bir denetçi yetkinin mi geçersiz hâle geldiğini, yoksa iddia edilen eylemin mi değiştiğini anlayabilir. Doğrulama salt okunur ve tekrarlanabilirdir: onayı tüketmez veya bir sağlayıcıyı çağırmaz. Ayrı bir yürütücüde kalıcı, atomik yeniden oynatma koruması ile açık başarı, başarısızlık ve belirsizlik sonuçları gerekir. İnsan onayı makbuzu, bu dersin tanımladığı eğitsel bir bileşimdir; `draft-farley-acta-signed-receipts` tarafından tanımlanmış bir makbuz türü değildir.

## Üretim Kaynakları

Bu dersteki Python kodu, her satırı okuyup tam olarak neler olduğunu anlayabilmeniz için bilinçli olarak olabildiğince basit tutulmuştur. Üretim ortamında iki seçeneğiniz vardır:

1. **Doğrudan kriptografik temel bileşenleri kullanarak geliştirin.** Yukarıda gördüğünüz 50 satır, birçok kullanım senaryosu için yeterlidir. PyNaCl (Ed25519) ve `jcs` paketi (canonical JSON), bakımı iyi yapılan ve denetlenmiş kütüphanelerdir.

2. **Üretim ortamına uygun bir makbuz kütüphanesi kullanın.** Birkaç açık kaynaklı proje, aynı örüntüyü ek özelliklerle (anahtar döndürme, toplu doğrulama, JWK Set dağıtımı, ilke motorlarıyla entegrasyon) uygular:
   - İmzalama işlem hattı, bağımsız bir IETF Internet-Draft'taki JCS ve imza kapsamı kurallarını kullanır ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revizyon 02). Bu dersin düz, eğitsel makbuzu, taslağın `{payload, signature}` zarfından farklıdır ve taslağa uygun bir uygulama olarak sunulmamıştır. Taslak, kablo biçimini hedefleyen uygulamalar için ortak bir uygunluk test paketi ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) yayımlar.
   - Microsoft Agent Governance Toolkit, makbuzları Cedar tabanlı ilke kararlarıyla birleştirir; uçtan uca bir örnek için bu depodaki 33. Öğreticiye bakın.
   - `protect-mcp` (npm) ve `@veritasacta/verify` (npm) paketleri, herhangi bir MCP sunucusunu kurcalamaya karşı kanıt sunan bir denetim iziyle sarmalamak amacıyla tasarlanmış, Node tabanlı bir makbuz imzalama ve çevrimdışı doğrulama uygulaması sağlar. Bu, duraklatılmış bir eylemin eylem özetine bağlı bir onay makbuzu oluşturduğu, onay için bekletme akışını da kapsar (masaüstü akışında WebAuthn destekli); yukarıdaki insan yetkilendirme not defterindekiyle aynı onay makbuzu örüntüsüdür.
   - **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK'sı (`pip install nobulex`), yayımlanmış çapraz doğrulama test vektörleri ve [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) aracılığıyla katkıda bulunulan bir uyumluluk eşlemesi dâhil olmak üzere, LangChain ve CrewAI entegrasyonlarıyla aynı Ed25519 + JCS imzalama örüntüsünü Python'da sağlar.
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tamamlayıcı bir kesin eylem uygulama katmanı sunar: çevrimdışı doğrulanabilir onay makbuzları, sabitlenmiş WebAuthn veya yeter sayı yetkisi, yürütücü sınırında tek seferlik tüketim ve açıkça belirtilmiş bir belirsiz sonuç yolu. Çerçeve bağdaştırıcıları, makbuzu harici bir etkinin gerçekleştiğinin kanıtı olarak değil, gerekli bir delil olarak ele alır.

Kendi çözümünüzü yazma ile bir kütüphane kullanma arasındaki karar, kendi JWT kütüphanenizi yazma ile test edilmiş bir kütüphane kullanma arasındaki karara benzer: ikisi de makul seçeneklerdir; kütüphane zaman kazandırır ve denetim kapsamını azaltır; sıfırdan geliştirme yaklaşımı ise her temel bileşeni anlamanızı sağlar. Bu ders, her iki seçeneğin de temelini oluşturması için sıfırdan geliştirme yolunu öğretir.

## Bilgi Kontrolü

Alıştırmaya geçmeden önce anlayışınızı sınayın.

**1. Bir makbuz, aracının özel Ed25519 anahtarıyla imzalanır. Denetçinin yalnızca açık anahtarı vardır. Denetçi makbuzu çevrimdışı doğrulayabilir mi?**

<details>
<summary>Yanıt</summary>

Evet, kriptografik doğrulama için yalnızca açık anahtar ve imzalı baytlar gerekir. Denetçi
kabul edilen açık anahtarı yine de makbuzdan bağımsız olarak edinip sabitlemelidir.
Bu güven yapılandırması oluşturulduktan sonra ağ bağlantısı gerekmez.
</details>

**2. Bir saldırgan, daha izin verici bir ilkenin uygulandığını iddia etmek için makbuzun `policy_id` alanını değiştirir. İmza özgün yük üzerinden oluşturulmuştur. Doğrulama sırasında ne olur?**

<details>
<summary>Yanıt</summary>

Doğrulama başarısız olur. İmza, özgün yükün kurallı baytları üzerinden hesaplanmıştır; herhangi bir yük alanının değiştirilmesi bu baytları değiştirir ve imzayı geçersiz kılar. Saldırganın yeni ve geçerli bir imza üretmek için özel anahtara ihtiyacı olur; ancak bu anahtar elinde yoktur.
</details>

**3. Makbuzda ham bağımsız değişkenler ve sonuç yerine neden bir `tool_args_hash` ve `result_hash` bulunur?**

<details>
<summary>Yanıt</summary>

İki nedeni vardır. Birincisi, ham içeriğin (kişisel olarak tanımlanabilir bilgiler, ticari veriler) açığa çıkmasının sorun olduğu ortamlarda makbuzun arşivlenmesi veya iletilmesi gerekebilir. Özetleme, makbuzu küçük ve içeriği gizli tutar; denetçi, özetin gerçek içeriğin ayrı olarak saklanan bir kopyasıyla eşleştiğini doğrular. İkincisi, özetlerin boyutu sabittir; özet içeren bir makbuz, girdi ve çıktılar ne kadar büyük olursa olsun sınırlı boyutta kalır.
</details>

**4. `previous_receipt_hash` alanı her makbuzu önceki makbuza bağlar. Bir saldırgan zincirin ortasından bir makbuzu sessizce silerse ne geçersiz hâle gelir?**

<details>
<summary>Yanıt</summary>

Silinen makbuzdan sonra gelen her makbuz. Bunların `previous_receipt_hash` alanları artık gerçek zincirle eşleşmez (çünkü başvurdukları makbuz artık yoktur ya da zincir artık farklı bir önceki makbuza işaret eder). Silme işlemini gizlemek için saldırganın sonraki tüm makbuzları yeniden imzalaması gerekir; bunun için de düzenleyicinin özel anahtarı gerekir. Başka bir anahtarla atılan imza, düzenleyicinin anahtarıyla denetlendiğinde başarısız olur.
</details>

**5. Bir makbuz doğrulamadan başarıyla geçiyor. Bu, aracının eyleminin doğru, sağlam veya ilkeye uygun olduğunu kanıtlar mı?**

<details>
<summary>Yanıt</summary>

Hayır. Sabitlenmiş bir anahtar ve zincir bağlamı altında geçerli bir makbuz; imza atfını,
içerik bütünlüğünü ve sunulan önceki makbuza bağlantıyı kanıtlar. Eylemin doğru olduğunu veya
yürütüldüğünü, ilkenin değerlendirildiğini, zaman damgasının güvenilir olduğunu ya da
kayıt kümesinin eksiksiz olduğunu KANITLAMAZ. Dersteki en önemli sınır budur.
</details>

## Alıştırma

`code_samples/18-signed-receipts.ipynb` dosyasını açın ve dört bölümün tamamını tamamlayın:

1. **Bölüm 1**: İlk makbuzunuzu imzalayıp doğrulayın.
2. **Bölüm 2**: Makbuzda değişiklik yapın ve doğrulamanın başarısız olduğunu gözlemleyin.
3. **Bölüm 3**: Üç makbuzdan oluşan bir zincir oluşturun ve zincir bütünlüğünü doğrulayın.
4. **Bölüm 4**: Örüntüyü Microsoft Agent Framework ile oluşturulmuş bir araca uygulayın: bir araç çağrısını makbuz imzalamayla sarmalayın, ardından makbuzu bağımsız olarak doğrulayın.

**Ek çalışma 1:** Makbuz şemasını kendi seçtiğiniz ek bir alanla genişletin (örneğin izleme için bir istek kimliği), bu alanı içerecek şekilde kurallı imzalama mantığını güncelleyin ve makbuzun doğrulama sürecinden başarıyla geçip geri döndüğünü doğrulayın. Ardından imzalama sonrasında alanı değiştirin ve doğrulamanın başarısız olduğunu onaylayın. Böylece kurallı kodlamadaki her baytın imzaya nasıl katkıda bulunduğunu anlamak zorunda kalırsınız.

**Ek çalışma 2:** Makbuzlarınızdan ikisini SHA-256 ile özetleyin (kurallı baytlarını belirleyici bir sırayla birleştirerek) ve ortaya çıkan özeti imzalamadan önce üçüncü bir makbuza yeni bir alan olarak ekleyin. Üç makbuzun da doğrulama sürecinden başarıyla geçip geri döndüğünü doğrulayın. Böylece tek adımlı bir üyelik kanıtı oluşturmuş olursunuz: üçüncü makbuza sahip olan herkes, içeriklerini açıklamadan ilk ikisinin imzalandıkları sırada mevcut olduğunu kanıtlayabilir. Seçici açıklamalı makbuzların büyük ölçekte kullandığı örüntü budur (Merkle taahhütleri, RFC 6962).

## Sonuç

Kriptografik makbuzlar, yapay zekâ aracılarına şu özelliklere sahip bir denetim izi sağlar:

- **Sabitlenmiş güven altında bağımsız olarak doğrulanabilir**: kabul edilmiş açık anahtarlara ve imzalı baytlara sahip bir taraf, bir hizmete bağımlı olmadan doğrulama yapabilir.
- **Kurcalamaya karşı kanıt sunar**: herhangi bir değişiklik imzayı geçersiz kılar.
- **Taşınabilirdir**: makbuz küçük bir JSON dosyasıdır; arşivlenebilir, iletilebilir ve her yerde doğrulanabilir.
- **Standartlarla uyumludur**: Ed25519 (RFC 8032), JCS (RFC 8785) ve SHA-256 üzerine kuruludur; bunların tümü yaygın olarak kullanılan temel bileşenlerdir.

Bunlar; girdi doğrulamanın, ilke uygulamanın, yürütücü kabulünün,
sonuç kanıtlarının, eksiksizlik denetimlerinin veya kimlik altyapısının yerini tutmaz. Bu katmanlar
için bir temel oluştururlar. Düzenlemeye tabi veya birden fazla kuruluşu içeren iş akışlarında makbuzlar,
düzenleyici beyanlarının denetçinin kendi güven yapılandırması altında bağımsız olarak denetlenmesini sağlar.

En önemli çıkarım şudur: Makbuzlar, belirli bir anahtarın belirli bir içeriği imzaladığını kanıtlar.
İmzayla taşınan bir zaman damgası, ayrı olarak zaman damgası tasdikine tabi tutulmadıkça imzalayanın beyanıdır. Bir
makbuz, içeriğinin doğru olduğunu, bir eylemin yürütüldüğünü veya
kayıt kümesinin eksiksiz olduğunu kanıtlamaz. Bu ayrımları dikkatle gözetin.

## Üretim Ortamına Geçiş Kontrol Listesi

Bu dersten çıkıp makbuz imzalayan aracıları gerçek bir ortamda kullanmaya hazır olduğunuzda:

- [ ] **İmzalama anahtarını geliştirici dizüstü bilgisayarından taşıyın.** Azure Key Vault, AWS KMS veya bir donanım güvenlik modülü kullanın. Makbuzlarınızı imzalayan özel anahtar hiçbir zaman kaynak denetiminde veya uygulama makinelerinde düz metin olarak bulunmamalıdır.
- [ ] **Doğrulayıcı anahtarları için güven tesis edin.** Anahtarları bir JWK Set veya kayıt defteri aracılığıyla yayımlayın, ardından güvenen tarafların kabul edilen düzenleyici kimliğini, anahtar kümesini ve döndürme ilkesini tek tek makbuzların dışında sabitlemesini sağlayın. Tek başına satır içi bir anahtar, güven çıpası değildir.
- [ ] **Zinciri harici olarak sabitleyin.** Zincirin en güncel başlık özetini düzenli aralıklarla bir şeffaflık günlüğüne (Sigstore Rekor, RFC 3161 zaman damgası yetkilisi veya ikinci bir dahili sistem) yazın; böylece harici bir taraf “bu zincir şu tarihte mevcuttu” ifadesini doğrulayabilir.
- [ ] **Makbuzları değiştirilemez biçimde saklayın.** Yalnızca ekleme yapılabilen blob depolama (değişmezlik ilkeleriyle Azure Storage, AWS S3 Object Lock), bir içeriden kişinin depolama katmanındaki geçmişi yeniden yazmasını önler.
- [ ] **Saklama süresine karar verin.** Birçok uyumluluk rejimi, verilerin yıllarca saklanmasını gerektirir. Makbuzların artışını planlayın (her makbuz yaklaşık 500 bayttır; günde 10 bin çağrı yapan bir aracı yılda yaklaşık 1,8 GB veri üretir).
- [ ] **Makbuzların neleri kapsamadığını belgeleyin.** Makbuzlar atfı, bütünlüğü ve sıralamayı kanıtlar. Çalıştırma kılavuzunuzda, makbuzların yanında yönetim yaklaşımınızın bir parçası olan ek denetimleri (girdi doğrulama, ilke uygulama, hız sınırlama, kimlik altyapısı) açıkça listeleyin.

### Yapay Zekâ Aracılarının Güvenliğini Sağlama Hakkında Başka Sorularınız mı Var?

Diğer öğrencilerle tanışmak, ofis saatlerine katılmak ve Yapay Zekâ Aracıları hakkındaki sorularınıza yanıt almak için [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) topluluğuna katılın.

## Bu Dersin Ötesinde

Bu ders tek makbuz imzalamayı ve özet zincirleri oluşturmayı ele alır. Yönetim yaklaşımınız olgunlaştıkça karşılaşabileceğiniz daha gelişmiş birkaç örüntü, aynı temel bileşenlerin bir araya getirilmesiyle oluşturulur:

- **Seçici açıklama.** Bir makbuzun alanları bağımsız olarak taahhüt edildiğinde (RFC 6962 tarzı Merkle ağacı), belirli alanları belirli denetçilere açıklayabilir ve geri kalan alanları açığa çıkarmadan değişmediklerini kanıtlayabilirsiniz. Aynı makbuzun hem kapsamlı bir denetimi (eksiksizlik isteyen) hem de GDPR gibi, denetçinin yalnızca gerektiği kadar az şey görmesini isteyen veri minimizasyonu düzenlemelerini karşılaması gerektiğinde kullanışlıdır.
- **Makbuz iptali.** Bir imzalama anahtarı ele geçirilirse, o anahtarla imzalanmış tüm makbuzları belirli bir andan itibaren güvenilmez olarak işaretlemenin bir yoluna ihtiyacınız olur. Standart örüntüler: yayımlanmış iptal listesiyle birlikte kısa ömürlü imzalama anahtarları veya iptal girdileri içeren bir şeffaflık günlüğü.
- **İki taraflı / bölünmüş imzalı makbuzlar.** Bazı uygulamalar imzalı yükü, bağımsız imzalarla yürütme öncesi (`authorization_*`) ve yürütme sonrası (`result_*`) bölümlere ayırır. Yetkilendirme kararını ve gözlemlenen sonucu farklı aktörlerin veya farklı zamanlarda ürettiği durumlarda bu kullanışlıdır. Bu yaklaşım, bu derste öğretilen makbuz biçimine ek olarak uygulanabilir.
- **Yük bileşimi.** Bir makbuz, `result_hash` içine koyduğunuz baytları mühürler. Gerçek dünya yükleri genellikle tek bir araç çağrısının sonucundan daha zengindir: karar öncesi muhakeme (model tahmini, değerlendirilen seçenekler, kanıt ve eksiksizliği, risk duruşu, hesap verebilirlik zinciri, geçit sonucu) tek bir makbuzla mühürlenmiş olarak yükün içinde yer alabilir. Böylece makbuz biçimi yalın kalırken yük şemaları alana göre gelişebilir.
- **Uygulamalar arası uygunluk.** Aynı makbuz biçiminin birbirinden bağımsız birden fazla uygulaması (Python, TypeScript, Rust, Go), ortak test vektörlerine göre karşılıklı doğrulanır. Kendi uygulamanızı geliştiriyorsanız yayımlanmış vektörlere göre doğrulama yapmak, kablo uyumluluğunu teyit eder.
- **Kuantum sonrası geçiş.** Ed25519 bugün yaygın biçimde kullanılsa da kuantuma dayanıklı değildir. Tek başına bir `alg` etiketi geçiş anlamına gelmez: bir profil; ML-DSA anahtar kodlamasını, kurallı imzalı baytları, doğrulamayı, güvenen taraf ilkesini, sürüm düşürme direncini ve geçiş anlamlarını tanımlamalıdır. Uyumluluk iddialarında bulunmadan önce ortak vektörlere göre çift imzalı bir geçiş planlayıp test edin.

## Ek Kaynaklar

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Makineden Makineye Erişim Denetimi için İmzalı Karar Makbuzları</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Microsoft Foundry için Sorumlu Yapay Zekâ</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards Eğrisi Dijital İmza Algoritması (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON Kurallılaştırma Şeması (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Sertifika Şeffaflığı</a> (seçici açıklamalı makbuzlarda kullanılan Merkle ağacı oluşturma yöntemi)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Öğretici 33: Çevrimdışı Doğrulanabilir Karar Makbuzları</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Bu derste kullanılan makbuz biçimi için uygulamalar arası uygunluk test vektörleri</a> (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl belgeleri</a> (Python'da Ed25519)

## Önceki Ders

[Yerel Yapay Zekâ Ajanları Oluşturma](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->