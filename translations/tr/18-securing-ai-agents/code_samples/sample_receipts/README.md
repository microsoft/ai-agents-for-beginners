# Örnek Makbuz Dosyaları

Not defterini çalıştırmadan incelemek için önceden oluşturulmuş dört makbuz dosyası.

| Dosya | Açıklama |
|---|---|
| `01_valid_receipt.json` | Bir `lookup_flights` araç çağrısı için geçerli imzalı makbuz. Doğrulama True döndürür. |
| `02_tampered_receipt.json` | İmzalandıktan sonra bir alanı değiştirilmiş aynı makbuz. Doğrulama False döndürür. |
| `03_chain_three_receipts.json` | Üç geçerli makbuzdan oluşan bir zincir (arama, bekletme, rezervasyon) ile `previous_receipt_hash` her birini bir öncekine bağlar. |
| `04_resigned_receipt.json` | Saldırgan tarafından değiştirilip yeniden imzalanmış ve saldırganın kendi açık anahtarı gömülmüş aynı makbuz. İçindeki anahtara göre doğrulanır. Makbuzu düzenleyenin anahtarına göre doğrulanamaz. |

Örnek dosyalar, yükün kanonik JCS baytlarını doğrudan Ed25519 ile imzalar.
SHA-256, içerik özetleri ve makbuz zinciri bağlantıları için kullanılmaya devam eder; imzalamadan önce ek bir
ön karma adımı olarak kullanılmaz.

## Örnekleri doğrulama

Not defterinde `18-signed-receipts.ipynb`, önce Setup'ı ve 1'den 3'e kadar olan bölümleri çalıştırın.
3. Bölüm, `verify_chain`tanımlar; yalnızca 1. ve 2. bölümler yeterli değildir.
Ardından aşağıdaki bloğu, not defterinin çalışma dizinini
olarak ayarlayarak yeni bir hücrede çalıştırın: `18-securing-ai-agents/code_samples`. Aşağıdaki örnek dosya yolları bu dizine
görelidir.

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### Jupyter olmadan örneği denetleme

Depo kök dizininden ders bağımlılıklarını yükleyip şunu çalıştırın:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Bu testler, not defterindeki Python örneklerini ve yukarıdaki README bloğunun
tamamını çalıştırır. Ayrıca, değiştirmenin ve sabitlenmemiş anahtarların
doğrulayıcılar tarafından reddedildiğini de denetler. Testler, bağımlılıklar `%pip` ayrı olarak yüklendiğinden not defterinin kurulum hücresini atlar.
Not defterini veya örnek dosyaları değiştirmezler.

## Bunlar nasıl oluşturuldu

Örnek dosyalar, bayt düzeyinde yeniden üretilebilirlik için sabit bir imzalama anahtarı
ve sabit zaman damgaları kullanarak not defteriyle aynı kod yolunu izler. Yeniden oluşturmak için:

```bash
python3 generate_fixtures.py
```

(Betik bu dizinde `generate_fixtures.py` bulunur.)

`../test_signed_receipts.py` tüm bunları otomatik olarak denetler: not defterinin kodunu çalıştırır, bu dört örnek dosyayı not defterindeki
ile doğrular
`verify_receipt` ve `verify_chain`ile yeniden oluşturulan
örnek dosyaların baytlarının birebir aynı olduğunu doğrular. Şu dizinden çalıştırın: `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Öğrencilerin ham JSON'u inceleyerek öğrendikleri

Ham makbuz biçimini okumak, not defterindeki hücrelerin her zaman sağlayamadığı
bir sezgi kazandırır. JSON'u hızlıca gözden geçiren öğrenciler genellikle şunları fark eder:

1. İmza, opak bir base64url dizesidir; diğer tüm alanlar ise okunabilir
   düz JSON'dur. İmza içeriği şifrelemez; içeriğin doğruluğunu teyit eder.
2. Makbuza `public_key` gömülüdür; bu, dosyayı
   kendi kendine yeterli kılar ancak denetçinin doğrulama için kullandığı anahtar bu değildir. Şunu
   `02_tampered_receipt.json` ile karşılaştırın `04_resigned_receipt.json`: ikisi de imzalandıktan sonra
   değiştirildi, ancak ikincisi saldırganın
   kendi anahtarıyla yeniden imzalandı; bu nedenle taşıdığı anahtara göre doğrulanır. Gömülü anahtar,
   dosyanın kendi içinde tutarlı olduğunu gösterir. Dosyayı kimin düzenlediğini yalnızca
   başka bir yerden edinilen bir anahtar gösterir.
3. Şu alanın dışındaki herhangi bir alanda tek bir karakteri değiştirmek: `signature`, ardından
   bu dosyayı `02_tampered_receipt.json`ile yeniden karşılaştırmak,
   bayt düzeyindeki mekanizmayı somutlaştırır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->