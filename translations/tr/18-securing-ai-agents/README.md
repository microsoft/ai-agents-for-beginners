[Ders videosunu izleyin&#58; Yapay Zekâ Aracılarını Kriptografik Makbuzlarla Güvenceye Alma](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Ders videosu ve küçük resmi, birleştirme sonrasında Microsoft içerik ekibi tarafından 14 / 15&#46; ders düzenine uygun olarak eklenecektir&#46;)_

# Yapay Zekâ Aracılarını Kriptografik Makbuzlarla Güvenceye Alma

## Giriş

Bu derste şunlar ele alınacaktır&#58;

- Yapay zekâ aracılarının denetim izlerinin uyumluluk, hata ayıklama ve güven açısından neden önemli olduğu&#46;
- Kriptografik makbuzun ne olduğu ve imzasız bir günlük satırından nasıl farklılaştığı&#46;
- Bir aracının araç çağrısı için yalnızca Python kullanarak imzalı makbuzun nasıl üretileceği&#46;
- Bir makbuzun çevrimdışı olarak nasıl doğrulanacağı ve kurcalamanın nasıl tespit edileceği&#46;
- Bir makbuzun kaldırılması veya sırasının değiştirilmesi zinciri bozacak şekilde makbuzların nasıl zincirleneceği&#46;
- Makbuzların neyi kanıtladığı ve açıkça neyi kanıtlamadığı&#46;

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları nasıl yapacağınızı bileceksiniz&#58;

- Aracı eylemleri için kriptografik kaynak doğrulamasını gerekli kılan hata türlerini belirlemek&#46;
- Kanonik bir JSON yükü üzerinde Ed25519 ile imzalanmış bir makbuz üretmek&#46;
- Yalnızca imzalayanın açık anahtarını kullanarak bir makbuzu bağımsız olarak doğrulamak&#46;
- Değiştirilmiş bir makbuz üzerinde doğrulamayı yeniden çalıştırarak kurcalamayı tespit etmek&#46;
- Karma değerleriyle zincirlenmiş bir makbuz dizisi oluşturmak ve zincirin neden önemli olduğunu açıklamak&#46;
- Makbuzların kanıtladıkları (anahtara atıf, bütünlük, sıralama) ile kanıtlamadıkları arasındaki sınırı tanımak (eylemin doğruluğu, politikanın sağlamlığı).

## Sorun&#58; Aracınızın Denetim İzi

Contoso Travel için bir yapay zekâ aracısı dağıttığınızı düşünün&#46; Aracı müşteri taleplerini okur, seçenekleri aramak için bir uçuş API&#39;sini çağırır ve müşteri adına koltuk rezervasyonu yapar&#46; Geçen çeyrekte aracı 50&#46;000 rezervasyon işledi&#46;

Bugün bir denetçi geliyor&#46; Basit bir soru soruyor&#58; &#34;Aracınızın ne yaptığını gösterin&#46;&#34;

Günlük dosyalarınızı teslim ediyorsunuz&#46; Denetçi bunlara bakıp daha zor bir soru soruyor&#58; &#34;Bu günlüklerin değiştirilmediğini nereden bileceğim?&#34;

Denetim izi sorunu budur&#46; Günümüzde dağıtılan aracıların çoğu şunlara dayanır&#58;

- **Uygulama günlükleri**: aracının kendisi tarafından yazılır ve dosya sistemine erişimi olan herkes tarafından değiştirilebilir&#46;
- **Bulut günlükleme hizmetleri**: platform düzeyinde kurcalamayı belli eder, ancak yalnızca denetçi platform işletmecisine güveniyorsa&#46;
- **Veritabanı işlem günlükleri**: veritabanı değişiklikleri için uygundur, ancak rastgele araç çağrıları için uygun değildir&#46;

Bunların hiçbiri, denetçinin birine güvenmesini gerektirmeden sorusunu yanıtlayamaz (size, bulut sağlayıcınıza veya veritabanı tedarikçinize)&#46; Kurum içi kullanımda bu güven çoğu zaman kabul edilebilir&#46; Düzenlemeye tabi iş yüklerinde ise (finans, sağlık hizmetleri, AB Yapay Zekâ Yasası kapsamındaki her şey)kabul edilemez&#46;

Kriptografik makbuzlar, imzalı bir ifadenin bağımsız olarak
doğrulanabilmesini sağlayarak bu sorunun kapsamını daraltır&#46; Denetçinin yine de imzalama anahtarına ve
ifadeyi üreten bileşene güvenmek için bant dışı bir nedene ihtiyacı vardır&#46; Gömülü bir anahtar, ihraççının kimliğini veya
uygulama mekanizmasının konumunu değil, yalnızca iç tutarlılığı kanıtlar&#46;

## Kriptografik Makbuz Nedir?

Makbuz, bir aracının ne yaptığını kaydeden ve dijital imzayla imzalanmış bir JSON nesnesidir&#46;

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

Asgari bir makbuz şöyle görünür&#58;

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

Bunu üç özellik sağlar&#58;

1. **İmza**. Makbuz, aracının ağ geçidi tarafından bir Ed25519 özel anahtarı kullanılarak imzalanır&#46; Karşılık gelen açık anahtara sahip herkes imzayı çevrimdışı doğrulayabilir&#46; Doğrulamaya dayanan taraf, bu anahtarı sabitlemeli veya makbuzun dışındaki güvenilir bir kayıt sisteminden edinmelidir&#46; İmzalanmış herhangi bir alanın kurcalanması imzayı geçersiz kılar&#46;

2. **Kanonik kodlama**. Makbuz, imzalanmadan önce JSON Canonicalization Scheme kullanılarak serileştirilir (JCS, RFC 8785)&#46; Bu, mantıksal olarak aynı makbuzu üreten iki uygulamanın bayt düzeyinde aynı çıktıyı üretmesini sağlar&#46; Kanonikleştirme yapılmazsa farklı JSON serileştiricileri aynı içerik için farklı imzalar üretir&#46;

3. **Karma zincirleme**. Her makbuzu kendisinden öncekine bağlayan alan `previous_receipt_hash` alanıdır&#46; Bir makbuzun kaldırılması veya sırasının değiştirilmesi sunulan diziyi bozar&#46; Dizinin sonunun kesilmesini veya imzalayanın kontrolündeki bir yeniden yazımı tespit etmek için ayrıca sabitlenmiş bir güncel zincir başı, bağımsız olarak tanıklık edilmiş bir kontrol noktası veya kimliği doğrulanmış bir kapalı küme taahhüdü gerekir&#46;

Bu özellikler birlikte üç güvence sağlar&#58;

- **Anahtara atıf**: bu anahtar, bu içeriği imzalamıştır&#46; Kurumsal veya insan kimliği için güvenilir bir anahtar eşleştirmesi gerekir&#46;
- **Bütünlük**: içerik imzalandığından beri değişmemiştir&#46;
- **Doğrulanmış dizi içinde sıralama**: bu makbuz, belirtilen önceki makbuza bağlanır&#46;

## Python&#39;da Makbuz Üretme

Makbuz üretmek için özel bir kitaplığa ihtiyacınız yoktur&#46; Kriptografik temel işlemler yaygın olarak kullanılabilir ve mantık birkaç düzine Python satırından ibarettir&#46;

Şuradaki uygulamalı alıştırmalar&#58; `code_samples/18-signed-receipts.ipynb` tüm akışı adım adım gösterir&#46; Kaynak kontrolündeki `code_samples/18-signed-receipts.execution-receipt.json` dersin kaydedilmiş çıktılarını değiştirmeden, son temiz çalıştırmanın tam not defteri karma değerini, Python ortamını, hücre sayısını ve kontrollerini kaydeder&#46; Özet sürüm&#58;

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

İmzalama işlem hattının tamamı bundan ibarettir&#46; Not defterindeki alıştırmalar her adımı açıklar&#46;

## Makbuzu Doğrulama ve Kurcalamayı Tespit Etme

Doğrulama, ters işlemdir&#58;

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

Bu işlev bir makbuz ve ihraççının açık anahtarını alır; imza geçerliyse `True` geçersizse `False` döndürür; hatalı biçimlendirilmiş girdi de buna dahildir&#46; Ağ çağrısı veya doğrulama hizmeti gerekmez&#58; İhraççının anahtarına sahip olduğunuzda doğrulama tamamen yerel ve çevrimdışıdır&#46; Yine de gereken şey, makbuzun kendisi dışındaki bir yerden edinilmiş bu anahtardır&#46;

Kurcalama tespitini çalışırken görmek için not defterinde şu adımlar gösterilir&#58;

1. Geçerli bir makbuz üretmek ve doğrulandığını teyit etmek&#46;
2. Şu alanın bir baytını değiştirmek&#58; `tool_args_hash` alanı&#46;
3. Doğrulamayı yeniden çalıştırmak ve başarısız olduğunu görmek&#46;
4. Yeniden kurcalamak, ancak bu kez saldırganın oluşturduğu bir anahtarla tekrar imzalayıp bu anahtarı makbuza gömmek&#46;

Üzerinde düşünülmesi gereken adım 4&#46; adımdır&#46; Bu makbuz kendi içinde tutarlıdır&#58; İmzası, içeriği ve taşıdığı anahtar için gerçektir; dolayısıyla içindeki anahtarla doğrulanır&#46; Yalnızca ihraççının gerçek anahtarıyla kontrol edildiğinde doğrulama başarısız olur&#46; 2&#46; ve 3&#46; adımlar yeniden imzalama zahmetine girmeyen saldırganı, 4&#46; adım ise bunu yapanı yakalar&#46;

Bu, makbuzların kurcalamayı belli ettiğinin pratik gösterimidir&#58; Saldırganın sağlamadığı bir anahtarla doğrulama yaptığınız sürece imzalı bir alandaki her değişiklik imzayı bozar&#46; Şu nesne&#58; `signature` nesnenin kendisi imzalanan baytların dışındadır; bu nedenle doğrulamada kullandığınız anahtarın makbuz dışındaki bir yerden gelmesi gerekir&#46;

## Çok Adımlı Aracılar için Makbuzları Zincirleme

Tek bir imzalı makbuz bir eylemi korur&#46; Bir makbuz zinciri ise bir diziyi korur&#46;

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Her makbuz, kendisinden önceki makbuzun karma değerini kaydeder&#46; Saldırganın 2&#46; makbuzu fark edilmeden kaldırmak için şunlardan birini yapması gerekir&#58;

- 3&#46; makbuzun şu alanını değiştirmek&#58; `previous_receipt_hash` alanı (3&#46; makbuzun imzasını geçersiz kılar)VEYA
- Değiştirilmiş 3&#46; makbuz için yeni bir imza sahtelemek (aracının özel anahtarını gerektirir).

Özel anahtar bir donanım anahtar kasasındaysa ve doğrulayıcılar her makbuzu bağımsız olarak edinilmiş ihraççının açık anahtarıyla kontrol ediyorsa (yayımlanmış bir JWK Set veya sabitlenmiş bir yapılandırma değeri)bu saldırıların hiçbiri tespit edilmeden gerçekleştirilemez&#46; Anahtarı her makbuzun içinde yayımlamak yeterli değildir&#58; Saldırgan kendi anahtarıyla yeniden imzalayıp onun yerine bu anahtarı gömebilir; bu da şu test örneğidir&#58; `04_resigned_receipt.json`.

Not defterinde şu adımlar gösterilir&#58;

1. Üç makbuzdan oluşan bir zincir oluşturmak&#46;
2. Her makbuzun şu değerinin&#58; `previous_receipt_hash` önceki makbuzun gerçek karma değeriyle eşleştiğini doğrulamak&#46;
3. Ortadaki makbuzlardan birini kurcalamak ve zincirin tam o noktada koptuğunu görmek&#46;

Dış bir denetçinin, değiştirilebilir günlük deponuza güvenmeden kendi
sabitlediği ihraççı anahtarları ve zincir kontrol noktalarıyla doğrulayabileceği bir denetim izi bu şekilde üretilir&#46;

## Makbuzların Kanıtladıkları (ve Kanıtlamadıkları)

Bu, dersin en önemli bölümüdür&#46; Makbuzlar güçlüdür, ancak güçlerinin sınırları vardır&#46;

**Makbuzlar üç şeyi kanıtlar:**

1. **Atıf**: belirli bir anahtar belirli bir yükü imzalamıştır&#46;
2. **Bütünlük**: yük imzalandığından beri değişmemiştir&#46;
3. **Sunulan ve doğrulanan bir dizi içinde sıralama**: bu makbuz, belirtilen önceki makbuza bağlanır&#46;

**Makbuzların kanıtlamadıkları:**

1. **Doğruluk**: aracının eyleminin doğru eylem olduğu&#46; Yanlış bir yanıt için de doğru bir yanıt için olduğu kadar sorunsuz bir şekilde makbuz imzalanabilir&#46;
2. **Politikaya uyum**: şurada başvurulan politikanın&#58; `policy_id` gerçekten değerlendirildiği veya kontrol edilseydi bu eyleme izin vereceği&#46; Makbuz, neyin uygulandığını değil, neyin iddia edildiğini kaydeder&#46;
3. **Anahtarın ötesindeki kimlik**: makbuz &#34;bu anahtar bu içeriği imzaladı&#34; der&#46; &#34;Bu insan buna yetki verdi&#34; demez&#46; Bir anahtarı bir kişiye veya kuruluşa bağlamak ayrı bir kimlik altyapısı gerektirir (bir dizin, açık anahtar kayıt sistemi vb&#46;).
4. **Girdilerin doğruluğu**: aracı manipüle edilmiş bir istem alıp buna göre hareket ederse makbuz eylemi aslına sadık biçimde kaydeder&#46; Makbuzlar girdi doğrulamasından sonra gelir; onun yerine geçmez&#46;
5. **Yürütme veya gerçek dünyadaki etki**: çağrı sonrası makbuz, ihraççısının gerçekleştiğini iddia ettiği şeyi kaydeder&#46; İşleme kabulü kanıtlamak veya dış bir etkiyi doğrulamak, gerçek yürütücüden veya sağlayıcı sınırından kanıt gerektirir&#46;
6. **Eksiksizlik**: eksik bir makbuz, işlemin engellendiği, atlandığı, kaybolduğu veya izleme kapsamına alınmadığı anlamına gelebilir&#46; Yokluk, yalnızca kimliği doğrulanmış kapalı bir küme içinde kanıt hâline gelir&#46;
7. **Güvenilir zaman**: imzalı bir zaman damgası, değerin doğru olduğunu değil, imzalayanın bu değeri taşıdığını kanıtlar&#46; Güvenilir zaman, ayrı bir zaman otoritesi veya tanıklık edilmiş bir kontrol noktası gerektirir&#46;

**Makbuzdaki anahtar, doğrulamada kullanacağınız anahtar değildir.** Bu, 3&#46; maddeden çıkar ve ayrımın yalnızca anlayışınızı değil, kodunuzu da değiştirmesi gereken tek yerdir&#46; Yukarıdaki örnekteki `public_key` örneğin kendi kendine yeterli olması için bulunur&#46; Doğrulayıcı buna asla güvenmemelidir&#46; Herkes bir makbuzu alıp değiştirebilir, kendi oluşturduğu bir anahtarla imzalayabilir ve bu anahtarı makbuza gömebilir; sonuç kendi içindeki anahtarla kusursuz biçimde doğrulanır&#46; Bu, şu test örneğidir&#58; `04_resigned_receipt.json` şu dosyada&#58; `sample_receipts/`ve bu nedenle `verify_receipt` yukarıda anahtarı makbuzdan okumak yerine argüman olarak alır&#46; İhraççının anahtarını aşağıdaki Üretim Kontrol Listesi&#39;ndeki JWK Set&#39;ten veya önceden sabitlediğiniz başka bir güven dayanağından bağımsız olarak edinin ve doğrulamayı bununla yapın&#46; Aynı zarfın içinde gelen bir anahtarla kontrol edilen imza, yalnızca zarfın kendi içinde tutarlı olduğunu kanıtlar&#46;

Bu sınır iki nedenle önemlidir&#58;

- Makbuzların ne işe yaradığını gösterir&#58; Aracı davranışını, kuruluş sınırları arasında bile denetlenebilir ve kurcalamayı belli eder hâle getirmek&#46;
- Hâlâ hangi ek katmanlara ihtiyacınız olduğunu gösterir&#58; girdi doğrulama (Ders 6), politika uygulaması (aşağıda kısaca ele alınmıştır)ve kimlik altyapısı (bu dersin kapsamı dışındadır).

&#34;Makbuzlarımız var&#34; ifadesinin &#34;yönetişimimiz var&#34; anlamına geldiğini varsaymak yaygın bir hatadır&#46; Öyle değildir&#46; Makbuzlar bir temeldir&#46; Yönetişim, bunun üzerine kurduğunuz sistemdir&#46;

## Onaylayıcının İmzasını Tam Eyleme Bağlama

Yukarıdaki 3&#46; madde kendi başına bir bölümü hak ediyor&#58; Bir eylem makbuzu &#34;bu anahtar bu içeriği imzaladı&#34; der, asla &#34;bir insan buna yetki verdi&#34; demez&#46; Yüksek riskli eylemler için (para iadeleri, silme işlemleri, banka havaleleri)ayrı bir onaylayıcı imzası tam eylemi bağlayabilir&#46; Bu anahtarı bir insana bağlamak ve insanın varlığını kontrol etmek ayrı sorumluluklar olmaya devam eder&#46;

Devam niteliğindeki şu not defteri&#58; `code_samples/human-authorization-receipts.ipynb` ikinci bir makbuz türü ekler&#58; `human.approval.v1`bu tür, dersin makbuzlarıyla aynı zarf biçimini kullanır (kanonik JCS baytları üzerinde Ed25519 ile imzalanmış, türü belirtilmiş bir yük; şu nesne&#58; `signature` nesnesi imzalanan baytların dışındadır)&#46; Bir onaylayıcı anahtarı şunları imzalar&#58; **kanonik eylemin tamamı ve onun özeti**; bir aracı anahtarı ise şunu taşıyan bir iddiayı imzalar&#58; **aynı eylem özeti** ve şu değer&#58; `parent_approval_ref`, yani onayın `receipt_hash` yukarıda oluşturduğunuz zincirdeki şu değerle aynı kurala göre&#58; `previous_receipt_hash` &#46; Tek bir `verify_chain` her iki yapıyı da şu kayıt sistemleriyle inceler&#58; **ayrı ayrı sabitlenmiş anahtar kayıt sistemleri** (onaylayıcı anahtarları ve aracı anahtarları)böylece kod yolu ortak kullanılır, ancak yetkiler hiçbir zaman ortak kullanılmaz&#46;

Bunun sağladığı özellik, dikkatle ifade edilirse şudur&#58; *sabitlenmiş onaylayıcı anahtarı tam olarak bu
eylemi imzalamış ve aracı anahtarı daha sonra aynı eylem özetini taşıyan bir ifade imzalamıştır.*
Bu yararlı bir kanıttır, ancak tek başına eylemin yürütüldüğünün kanıtı değildir&#46;
Yürütmeyi kontrol etmek için tam onay ayrıca gerçek yürütücü sınırında
ayrılmalı ve bir kez kullanılmalıdır; sağlayıcının bilinmeyen sonuçları,
körlemesine yeniden denenmek yerine bilinmeyen olarak kalmalıdır&#46; Not defterindeki ret test örnekleri makbuz zinciri katmanını sınar&#58;

- kurcalama, şaşkın vekil, her iki tarafta sahte anahtarlar ve hatalı biçimlendirilmiş girdi;
- **geçerliliğini yitirmiş yetki**: politika sürümü değiştiği, onaylayıcı anahtarı sabitlenmiş kayıt sisteminden çıkarıldığı veya onayın süresi verilen doğrulama zamanından önce dolduğu için hâlâ doğrulanan bir imzanın yine de reddedilmesi;
- **özet değiştirme**: şunu gösteren, geçerli şekilde imzalanmış bir eylem makbuzu&#58; *gerçek* ancak şu tür bir onayı bağlayan&#58; *farklı* kanonik eylem&#46;

Her başarısızlık farklı bir nedenle reddedilir; böylece bir reddi okuyan denetçi, yetkinin geçerliliğini mi yitirdiğini yoksa iddia edilen eylemin mi değiştiğini anlayabilir&#46; Doğrulama salt okunurdur ve tekrarlanabilir&#58; Onayı kullanmaz veya bir sağlayıcıyı çağırmaz&#46; Ayrı bir yürütücü, kalıcı ve atomik tekrar oynatma korumasına ve açık başarı, başarısızlık ve belirsiz sonuçlara ihtiyaç duyar&#46; İnsan onayı makbuzu, bu ders tarafından tanımlanan eğitsel bir bileşimdir; şu sistemin tanımladığı bir makbuz türü değildir&#58; `draft-farley-acta-signed-receipts`.

## Üretim Referansları

Bu dersteki Python kodu, her satırı okuyup tam olarak neler olduğunu anlayabilmeniz için bilerek olabildiğince yalın tutulmuştur. Üretim ortamında iki seçeneğiniz var:

1. **Doğrudan kriptografik ilkelleri kullanarak geliştirin.** Yukarıda gördüğünüz 50 satır birçok kullanım senaryosu için yeterlidir. PyNaCl (Ed25519) ve `jcs` paketi (kanonik JSON) bakımı iyi yapılan ve denetlenmiş kütüphanelerdir.

2. **Üretime hazır bir makbuz kütüphanesi kullanın.** Açık kaynaklı birkaç proje, anahtar rotasyonu, toplu doğrulama, JWK Set dağıtımı ve ilke motorlarıyla entegrasyon gibi ek özelliklerle aynı modeli uygular:
   - İmzalama hattı, bağımsız bir IETF İnternet Taslağı'ndaki JCS ve imza kapsamı kurallarını kullanır ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), 02. sürüm). Bu dersteki yalın eğitim amaçlı makbuz, taslağın `{payload, signature}` zarfından farklıdır ve taslağa uygun bir uygulama olarak sunulmamaktadır. Taslak, kablo biçimini hedefleyen uygulamalar için ortak bir uygunluk test paketi ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) yayımlar.
   - Microsoft Agent Governance Toolkit, makbuzları Cedar tabanlı ilke kararlarıyla birleştirir; uçtan uca bir örnek için bu depodaki 33. Öğretici'ye bakın.
   - `protect-mcp` (npm) ve `@veritasacta/verify` (npm) paketleri, herhangi bir MCP sunucusunu kurcalamaya karşı kanıt sunan bir denetim iziyle sarmalamak üzere, makbuz imzalama ve çevrimdışı doğrulama için Node tabanlı bir uygulama sunar. Buna, duraklatılmış bir eylemin eylem özetiyle ilişkilendirilmiş bir onay makbuzu oluşturduğu bekletmeli ortak imza akışı (masaüstü akışında WebAuthn destekli) da dahildir; bu, yukarıdaki insan yetkilendirme not defterindeki onay makbuzu modeliyle aynıdır.
   - **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK'sı (`pip install nobulex`), yayımlanmış çapraz doğrulama test vektörleri ve [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) aracılığıyla katkı sunulan bir uyumluluk eşlemesi de dahil olmak üzere, LangChain ve CrewAI entegrasyonlarıyla aynı Ed25519 + JCS imzalama modelini Python'da sunar.
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tamamlayıcı ve kesin eylem uygulama katmanı sunar: çevrimdışı doğrulanabilir onay makbuzları, sabitlenmiş WebAuthn veya eşik yeter sayısı yetkisi, yürütücü sınırında tek seferlik tüketim ve açık bir belirsiz sonuç yolu. Çerçeve bağdaştırıcıları makbuzu, harici bir etkinin gerçekleştiğinin kanıtı olarak değil, gerekli bir delil olarak ele alır.

Kendi çözümünüzü geliştirmekle bir kütüphane kullanmak arasındaki karar, kendi JWT kütüphanenizi yazmakla test edilmiş bir kütüphane kullanmak arasındaki karara benzer: ikisi de makuldür; kütüphane zaman kazandırır ve denetim kapsamını daraltır; sıfırdan geliştirme yaklaşımı ise her ilkel yapıyı anlamanızı sağlar. Bu ders, her iki seçeneğin de temelini oluşturabilmeniz için sıfırdan geliştirme yolunu öğretir.

## Bilgi Kontrolü

Alıştırmaya geçmeden önce anlayışınızı sınayın.

**1. Bir makbuz, aracının Ed25519 özel anahtarıyla imzalanır. Denetçinin yalnızca açık anahtarı vardır. Denetçi makbuzu çevrimdışı doğrulayabilir mi?**

<details>
<summary>Yanıt</summary>

Evet, kriptografik doğrulama için yalnızca açık anahtar ve imzalanmış baytlar gerekir. Denetçi,
kabul edilen açık anahtarı makbuzdan bağımsız olarak edinmeli ve sabitlemelidir.
Bu güven yapılandırması oluşturulduktan sonra ağ çağrısı gerekmez.
</details>

**2. Bir saldırgan, daha izin verici bir ilkenin geçerli olduğunu öne sürmek için makbuzun `policy_id` alanını değiştiriyor. İmza özgün yük üzerinden oluşturulmuş. Doğrulama sırasında ne olur?**

<details>
<summary>Yanıt</summary>

Doğrulama başarısız olur. İmza, özgün yükün kanonik baytları üzerinden hesaplanmıştır; yükteki herhangi bir alanın değiştirilmesi bu baytları değiştirir ve imzayı geçersiz kılar. Saldırganın yeni ve geçerli bir imza oluşturmak için özel anahtara ihtiyacı vardır; ancak bu anahtar onda yoktur.
</details>

**3. Makbuzda, ham bağımsız değişkenler ve sonuç yerine neden `tool_args_hash` ve `result_hash` bulunur?**

<details>
<summary>Yanıt</summary>

İki nedeni var. Birincisi, ham içeriğin (kişisel olarak tanımlanabilir bilgiler, iş verileri) açığa çıkmasının sorun yaratacağı ortamlarda makbuzun arşivlenmesi veya iletilmesi gerekebilir. Özetleme, makbuzu küçük ve içeriği gizli tutar; denetçi, özetin gerçek içeriğin ayrı olarak saklanan bir kopyasıyla eşleştiğini doğrular. İkincisi, özetlerin boyutu sabittir; özet içeren bir makbuzun boyutu, girdi ve çıktıların ne kadar büyük olduğundan bağımsız olarak sınırlı kalır.
</details>

**4. `previous_receipt_hash` alanı her makbuzu bir önceki makbuza bağlar. Bir saldırgan zincirin ortasındaki bir makbuzu sessizce silerse ne geçersiz hâle gelir?**

<details>
<summary>Yanıt</summary>

Silinen makbuzdan sonraki tüm makbuzlar. `previous_receipt_hash` alanları artık gerçek zincirle eşleşmez (başvurdukları makbuz artık mevcut olmadığından veya zincir artık farklı bir önceki makbuza bağlandığından). Silme işlemini gizlemek için saldırganın sonraki her makbuzu yeniden imzalaması gerekir; bunun için düzenleyenin özel anahtarı gerekir. Başka bir anahtarla atılan imza, düzenleyenin anahtarıyla denetlendiğinde başarısız olur.
</details>

**5. Bir makbuz doğrulamayı başarıyla geçiyor. Bu, aracının eyleminin doğru, sağlam veya ilkeye uygun olduğunu kanıtlar mı?**

<details>
<summary>Yanıt</summary>

Hayır. Sabitlenmiş bir anahtar ve zincir bağlamı altında geçerli bir makbuz; imzanın kime atfedildiğini,
içeriğin bütünlüğünü ve sunulan önceki makbuza bağlantıyı kanıtlar. Eylemin doğru olduğunu veya yürütüldüğünü,
ilkenin değerlendirildiğini, zaman damgasının güvenilir olduğunu ya da kayıt kümesinin
eksiksiz olduğunu KANITLAMAZ. Bu, dersteki en önemli sınırdır.
</details>

## Alıştırma

`code_samples/18-signed-receipts.ipynb` dosyasını açın ve dört bölümün tamamını bitirin:

1. **Bölüm 1**: İlk makbuzunuzu imzalayıp doğrulayın.
2. **Bölüm 2**: Makbuzu kurcalayın ve doğrulamanın başarısız olduğunu gözlemleyin.
3. **Bölüm 3**: Üç makbuzdan oluşan bir zincir oluşturup zincirin bütünlüğünü doğrulayın.
4. **Bölüm 4**: Bu modeli Microsoft Agent Framework ile oluşturulmuş bir araca uygulayın: bir araç çağrısını makbuz imzalamayla sarmalayın ve ardından makbuzu bağımsız olarak doğrulayın.

**Ek zorluk 1:** Makbuz şemasını kendi seçeceğiniz ek bir alanla genişletin (örneğin izleme için bir istek kimliği), bu alanı da içerecek şekilde kanonik imzalama mantığını güncelleyin ve makbuzun doğrulama sürecinden geçerken hâlâ gidiş dönüş yapabildiğini onaylayın. Ardından imzalama sonrasında alanı değiştirip doğrulamanın başarısız olduğunu onaylayın. Böylece kanonik kodlamadaki her baytın imzaya nasıl katkıda bulunduğunu anlamanız gerekir.

**Ek zorluk 2:** Makbuzlarınızdan ikisini SHA-256 ile özetleyin (kanonik baytlarını belirleyici bir sırayla birleştirerek) ve ortaya çıkan özeti imzalamadan önce üçüncü bir makbuza yeni bir alan olarak ekleyin. Üç makbuzun da doğrulama sürecinden hâlâ gidiş dönüş yapabildiğini doğrulayın. Az önce tek adımlı bir dahil edilme kanıtı oluşturdunuz: üçüncü makbuza sahip olan herkes, içeriklerini açıklamadan ilk iki makbuzun imzalandığı sırada mevcut olduğunu kanıtlayabilir. Seçici açıklama yapan makbuzların büyük ölçekte kullandığı model budur (Merkle taahhütleri, RFC 6962).

## Sonuç

Kriptografik makbuzlar, yapay zekâ aracılarına şu özelliklere sahip bir denetim izi sağlar:

- **Sabitlenmiş güven altında bağımsız olarak doğrulanabilir**: Kabul edilen açık anahtarlara ve imzalanmış baytlara sahip bir taraf, bir hizmete bağlı olmadan doğrulama yapabilir.
- **Kurcalamaya karşı kanıt sunar**: Herhangi bir değişiklik imzayı geçersiz kılar.
- **Taşınabilirdir**: Makbuz küçük bir JSON dosyasıdır; arşivlenebilir, iletilebilir ve her yerde doğrulanabilir.
- **Standartlarla uyumludur**: Ed25519 (RFC 8032), JCS (RFC 8785) ve SHA-256 üzerine kuruludur; bunların tümü yaygın olarak kullanılan ilkel yapılardır.

Bunlar girdi doğrulamanın, ilke uygulamasının, yürütücü kabulünün,
sonuç kanıtlarının, eksiksizlik denetimlerinin veya kimlik altyapısının yerini tutmaz. Bu katmanlar
için bir temel oluştururlar. Düzenlemeye tabi veya birden çok kuruluşu kapsayan iş akışlarında makbuzlar,
belirli düzenleyici beyanlarının denetçinin kendi güven yapılandırması altında bağımsız olarak denetlenebilmesini sağlar.

En önemli çıkarım şudur: Makbuzlar, belirli bir anahtarın belirli bir
içeriği imzaladığını kanıtlar. Ayrı olarak zaman tasdiki yapılmadıkça, makbuzdaki zaman damgası imzalayanın beyanıdır. Bir
makbuz, içeriğinin doğru olduğunu, bir eylemin yürütüldüğünü veya
kayıt kümesinin eksiksiz olduğunu kanıtlamaz. Bu ayrımları kesinlikle göz önünde bulundurun.

## Üretim Kontrol Listesi

Bu dersten çıkıp gerçek bir ortamda makbuz imzalayan aracıları kullanıma almaya hazır olduğunuzda:

- [ ] **İmzalama anahtarını geliştirici dizüstü bilgisayarından çıkarın.** Azure Key Vault, AWS KMS veya bir donanım güvenlik modülü kullanın. Makbuzlarınızı imzalayan özel anahtar asla kaynak denetiminde veya uygulama makinelerinde açık metin olarak bulunmamalıdır.
- [ ] **Doğrulayıcı anahtarlarına yönelik güveni tesis edin.** Anahtarları bir JWK Set veya kayıt defteri üzerinden yayımlayın; ardından güvenen tarafların kabul edilen düzenleyici kimliğini, anahtar kümesini ve rotasyon ilkesini tek tek makbuzların dışında sabitlemesini sağlayın. Tek başına satır içi bir anahtar, güven kökü değildir.
- [ ] **Zinciri harici olarak sabitleyin.** Harici bir tarafın "bu zincir bu zamanda vardı" bilgisini doğrulayabilmesi için en son zincir başlığı özetini belirli aralıklarla bir şeffaflık günlüğüne (Sigstore Rekor, RFC 3161 zaman damgası yetkilisi veya ikinci bir iç sistem) yazın.
- [ ] **Makbuzları değiştirilemez şekilde saklayın.** Yalnızca sona eklemeye izin veren blob depolama (değiştirilemezlik ilkeleriyle Azure Storage, AWS S3 Object Lock), içeriden birinin depolama katmanında geçmişi yeniden yazmasını önler.
- [ ] **Saklama süresine karar verin.** Birçok uyumluluk rejimi, verilerin yıllarca saklanmasını gerektirir. Makbuz sayısındaki artışı planlayın (her makbuz ~500 bayttır; günde 10 bin çağrı yapan bir aracı yılda ~1,8 GB veri üretir).
- [ ] **Makbuzların neleri kapsamadığını belgeleyin.** Makbuzlar atfı, bütünlüğü ve sıralamayı kanıtlar. Operasyon kılavuzunuzda, yönetişim yaklaşımınızda makbuzların yanında yer alan ek denetimleri (girdi doğrulama, ilke uygulama, hız sınırlama, kimlik altyapısı) açıkça listeleyin.

### Yapay Zekâ Ajanlarının Güvenliğini Sağlama Hakkında Daha Fazla Sorunuz mu Var?

Diğer öğrenenlerle tanışmak, çevrim içi danışma saatlerine katılmak ve yapay zekâ aracıları hakkındaki sorularınıza yanıt almak için [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) sunucusuna katılın.

## Bu Dersin Ötesinde

Bu ders, tekil makbuz imzalamayı ve özetlerle zincirlenmiş dizileri ele alır. Yönetişim yaklaşımınız olgunlaştıkça karşılaşabileceğiniz daha gelişmiş birkaç modelde de aynı ilkel yapılar bir araya getirilebilir:

- **Seçici açıklama.** Bir makbuzun alanları bağımsız olarak taahhüt edildiğinde (RFC 6962 tarzı Merkle ağacı), belirli alanları belirli denetçilere açıklayabilir ve diğer alanları ifşa etmeden bunların değişmediğini kanıtlayabilirsiniz. Aynı makbuzun hem kapsamlı bir denetimi (eksiksizlik isteyen) hem de GDPR gibi veri minimizasyonu düzenlemelerini (denetçinin yalnızca gerektiği kadarını görmesini isteyen) karşılaması gerektiğinde kullanışlıdır.
- **Makbuz iptali.** Bir imzalama anahtarı ele geçirilirse, bu anahtarla imzalanan tüm makbuzları belirli bir zamandan itibaren güvenilmez olarak işaretlemenin bir yoluna ihtiyacınız olur. Yaygın modeller: yayımlanmış bir iptal listesiyle birlikte kısa ömürlü imzalama anahtarları veya iptal kayıtları içeren bir şeffaflık günlüğü.
- **İkili / bölünmüş imzalı makbuzlar.** Bazı uygulamalar imzalı yükü, bağımsız imzalara sahip yürütme öncesi (`authorization_*`) ve yürütme sonrası (`result_*`) bölümlere ayırır. Bu, yetkilendirme kararının ve gözlemlenen sonucun farklı aktörler tarafından veya farklı zamanlarda üretildiği durumlarda kullanışlıdır. Bu model, bu derste öğretilen makbuz biçiminin üzerine eklenebilir.
- **Yük bileşimi.** Makbuz, `result_hash` içine koyduğunuz tüm baytları mühürler. Gerçek dünya yükleri genellikle tek bir araç çağrısının sonucundan daha zengindir: karar öncesi akıl yürütme (model tahmini, değerlendirilen seçenekler, kanıt ve eksiksizliği, risk duruşu, hesap verebilirlik zinciri, eşik sonucu) tek bir makbuzla mühürlenerek yükün içinde yer alabilir. Bu, yük şemalarının alana göre gelişmesine olanak tanırken makbuz biçimini yalın tutar.
- **Uygulamalar arası uygunluk.** Aynı makbuz biçiminin birden çok bağımsız uygulaması (Python, TypeScript, Rust, Go), ortak test vektörleriyle birbirlerini doğrular. Kendi uygulamanızı geliştiriyorsanız, yayımlanmış vektörlerle doğrulama yapmak kablo biçimiyle uyumluluğu teyit eder.
- **Kuantu sonrası geçiş.** Ed25519 bugün yaygın olarak kullanılmaktadır ancak kuantum saldırılarına dayanıklı değildir. Tek başına bir `alg` etiketi geçiş anlamına gelmez: bir profil, ML-DSA anahtar kodlamasını, kanonik imzalı baytları, doğrulamayı, güvenen taraf ilkelerini, geriye düşürme saldırılarına karşı korumayı ve geçiş semantiğini tanımlamalıdır. Uyumluluk iddialarında bulunmadan önce ortak vektörlerle ikili imza geçişini planlayıp test edin.

## Ek Kaynaklar

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF İnternet Taslağı: Makineler Arası Erişim Denetimi için İmzalı Karar Makbuzları</a>
- <a href="https://learn.microsoft.com/azure/ai-studio/responsible-use-of-ai-overview" target="_blank">Sorumlu Yapay Zekâ'ya Genel Bakış (Azure AI)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards Eğrisi Dijital İmza Algoritması (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON Kanonikleştirme Şeması (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Sertifika Şeffaflığı</a> (seçici açıklama yapan makbuzlarda kullanılan Merkle ağacı yapısı)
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