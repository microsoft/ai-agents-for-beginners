# Bilgisayar Kullanım Aracıları Oluşturma (CUA)

Bilgisayar kullanım aracıları, bir tarayıcı açıp sayfayı inceleyerek ve gördüklerine göre en uygun sonraki adımı atarak web siteleriyle tıpkı bir insan gibi etkileşim kurabilir. Bu derste Airbnb'de arama yapan, yapılandırılmış ilan verilerini çıkaran ve Stockholm'deki en ucuz konaklamayı belirleyen bir tarayıcı otomasyon aracısı oluşturacaksınız.

Bu derste yapay zekâ destekli gezinme için Browser-Use, tarayıcı denetimi için Playwright ve Chrome DevTools Protocol (CDP) bir araya getirilerek tarayıcı denetimi için Azure OpenAI'nin görme yeteneğiyle akıl yürütme özelliği ve yapılandırılmış veri çıkarımı için Pydantic kullanılır.

## Giriş

Bu derste şunları ele alacağız:

- Bilgisayar kullanım aracılarını API ile sınırlı otomasyona kıyasla ne zaman tercih etmenin daha uygun olduğunu anlama
- Güvenilir tarayıcı yaşam döngüsü yönetimi için Browser-Use'u Playwright ve CDP ile birleştirme
- Dinamik web sayfalarından ilan verilerini çıkarmak için Azure OpenAI görme özelliğini ve yapılandırılmış Pydantic çıktısını kullanma
- Aracı öncelikli, aktör öncelikli veya hibrit tarayıcı otomasyonu iş akışını ne zaman kullanacağını belirleme

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Browser-Use'u Azure OpenAI ve Playwright ile yapılandırma
- Gerçek bir web sitesinde gezinen ve dinamik kullanıcı arabirimi öğelerini işleyen bir tarayıcı otomasyonu iş akışı oluşturma
- Görünür sayfa içeriğinden tür denetimli sonuçlar çıkarma ve bunları sonraki iş mantığında kullanma
- Tarayıcı görevinin ne kadar öngörülebilir olduğuna göre aracı ve aktör kalıpları arasında seçim yapma

## Kod Örneği

Bu derste bir not defteri öğreticisi yer alır:

- [15-browser-user.ipynb](./15-browser-user.ipynb): CDP üzerinden bir Chrome oturumu başlatır, Airbnb'de Stockholm ilanlarını arar, Browser-Use görme özelliğiyle fiyatları çıkarır ve en ucuz seçeneği yapılandırılmış veri olarak döndürür.

## Ön Koşullar

- Python 3.12 veya üzeri
- Ortamınızda yapılandırılmış Azure OpenAI dağıtımı
- Yerel olarak yüklü Chrome veya Chromium
- Yüklü Playwright bağımlılıkları
- Asenkron Python hakkında temel bilgi

## Kurulum

Not defterinde kullanılan paketleri yükleyin:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Not defterinin kullandığı Azure OpenAI ortam değişkenlerini ayarlayın:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Mimariye Genel Bakış

Not defteri hibrit bir tarayıcı otomasyonu iş akışını gösterir:

1. Chrome, Playwright ile Browser-Use'un aynı tarayıcı oturumunu paylaşabilmesi için CDP etkin olarak başlatılır.
2. Airbnb'yi açma, açılır pencereleri kapatma ve Stockholm'de arama yapma gibi ucu açık gezinme görevlerini Browser-Use aracısı yürütür.
3. Etkin sayfa, ilan başlıklarını, gecelik fiyatları, puanları ve URL'leri çıkarmak için yapılandırılmış bir Pydantic şemasıyla incelenir.
4. Python mantığı, çıkarılan ilanları karşılaştırır ve en ucuz sonucu öne çıkarır.

Bu yaklaşım, Browser-Use'un başarılı olduğu esnek, görmeye dayalı akıl yürütmeyi korurken ihtiyaç duyduğunuzda deterministik tarayıcı denetimi de sağlar.

## Temel Çıkarımlar ve En İyi Uygulamalar

### Aracı mı, Aktör mü Kullanmalı?

| Senaryo | Aracı kullanın | Aktör kullanın |
|----------|-----------|-----------|
| Dinamik düzenler | Evet, yapay zekâ sayfa değişikliklerine uyum sağlayabilir | Hayır, kırılgan seçiciler bozulabilir |
| Bilinen yapı | Hayır, aracı doğrudan denetimden daha yavaştır | Evet, hızlı ve hassastır |
| Öğe bulma | Evet, doğal dil iyi sonuç verir | Hayır, tam seçiciler gerekir |
| Zamanlama denetimi | Hayır, daha az öngörülebilirdir | Evet, beklemeler ve yeniden denemeler üzerinde tam denetim sağlar |
| Karmaşık iş akışları | Evet, beklenmeyen kullanıcı arabirimi durumlarını işler | Hayır, açık dallanmalar gerektirir |

### Browser-Use için En İyi Uygulamalar

1. Keşif ve dinamik gezinme için bir aracıyla başlayın.
2. Etkileşim öngörülebilir hâle geldiğinde doğrudan sayfa denetimine geçin.
3. Çıkarılan verilerin doğrulanması ve tür güvenliği için yapılandırılmış çıktı modelleri kullanın.
4. Görünür kullanıcı arabirimi değişikliklerini tetikleyen eylemlerden sonra stratejik olarak beklemeler ekleyin.
5. Yineleme sırasında ekran görüntüleri alın; böylece hataların ayıklanması kolaylaşır.
6. Web sitelerinin değişebileceğini göz önünde bulundurun ve açılır pencerelerle düzen değişiklikleri için geri dönüş stratejileri tasarlayın.
7. Hem esneklik hem de hassasiyet elde etmek için aracı ve aktör kalıplarını birleştirin.

### Tarayıcı Aracıları için Güvenlik Önlemleri

Tarayıcı aracıları canlı web sitelerinde çalışır; bu nedenle bilinen bir API'yi çağıran bir betiğe kıyasla daha sıkı sınırlandırılmaları gerekir. Bir not defteri örneğinden gerçek bir iş akışına geçmeden önce aracının neleri görebileceği, tıklayabileceği ve gönderebileceğiyle ilgili denetimleri tanımlayın.

1. **Gezinme ortamının kapsamını belirleyin.** Aracıyı özel bir tarayıcı profilinde veya korumalı alanda çalıştırın ve yalnızca görev için gereken etki alanlarıyla sınırlandırın.
2. **Gözlemlemi eylemden ayırın.** Aracının önce arama yapmasına, okumasına ve veri çıkarmasına izin verin; form göndermeden, ileti yollamadan, seyahat rezervasyonu yapmadan, satın alma gerçekleştirmeden, kayıt silmeden veya hesap ayarlarını değiştirmeden önce açık bir onay adımı isteyin.
3. **Gizli bilgileri istemlerden ve izlerden uzak tutun.** Parolaları, ödeme bilgilerini, oturum çerezlerini veya ham kişisel verileri model bağlamına koymayın. Kimlik doğrulama sırasında kullanıcıdan denetimi devralmasını isteyin ve hassas alanları günlüklerden çıkarın.
4. **Sayfa içeriğini güvenilmeyen girdi olarak değerlendirin.** Bir web sitesi, kullanıcıya değil aracıya yönelik talimatlar içerebilir. Aracı; amacını değiştirmesini, verileri açıklamasını, güvenlik önlemlerini devre dışı bırakmasını veya ilgisiz siteleri ziyaret etmesini isteyen sayfa metinlerini yok saymalıdır.
5. **Riskli adımlarda deterministik kontroller kullanın.** Kullanıcıdan son adımı onaylamasını istemeden önce geçerli URL'yi, sayfa başlığını, seçili öğeyi, fiyatı, alıcıyı ve eylem özetini kodla doğrulayın.
6. **Kullanım bütçeleri ve durdurma koşulları belirleyin.** Aracının kullanabileceği eylem, yeniden deneme, sekme ve dakika sayısını sınırlandırın. Sayfa durumu belirsiz olduğunda tıklamaya devam etmek yerine durun.
7. **Her şeyi değil, işe yarar kanıtları kaydedin.** Gereksiz hassas sayfa içeriğini saklamadan hataları inceleyebilmek için eylem özetlerini, zaman damgalarını, URL'leri, seçili öğe açıklamalarını ve ekran görüntüsü referanslarını tutun.

Airbnb örneğinde güvenli varsayılan davranış, ilanları aramak ve fiyatları çıkarmaktır. Oturum açma, ev sahibiyle iletişime geçme veya rezervasyonu tamamlama ayrı ve kullanıcı tarafından onaylanmış eylemler olmalıdır.

### Gerçek Dünya Uygulamaları

- Seyahat rezervasyonu ve fiyat takibi
- E-ticarette fiyat karşılaştırma ve bulunabilirlik denetimleri
- Dinamik web sitelerinden yapılandırılmış veri çıkarımı
- Görme yetenekli kullanıcı arabirimi testi ve doğrulaması
- Web sitesi izleme ve uyarı oluşturma
- Çok adımlı akışlarda akıllı form doldurma

## Gerçek Dünya Örneği: Microsoft Project Opal

Bu derste oluşturduğunuz aracı, küçük ve yerel bir sürümüdür: **bilgisayar kullanım aracısının (CUA)** — bir tarayıcıyı insan gibi kullanan bir programın. Microsoft, aynı fikri kurumsal ortama **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, ile Microsoft 365 Copilot'taki bir özellik olarak taşıyor.

Project Opal ile bir görevi açıklarsınız ve aracı sizin adınıza **güvenli bir Windows 365 Cloud PC'de bilgisayar kullanarak**, kuruluşunuzun tarayıcı tabanlı uygulamalarında, sitelerinde ve verilerinde çalışır. Aracı **arka planda eşzamansız olarak çalışır**, ve çalışmayı istediğiniz zaman yönlendirebilir veya denetimi devralabilirsiniz. Örnek görevler şunlardır:

- Güvenlik grubu üyeliği isteklerini yönetme
- Uyumluluk incelemeleri için denetim kanıtlarını toplama ve doğrulama
- BT olaylarını önceliklendirme (destek kaydı durumunu güncelleme, sorumlu atama ve yinelenen kayıtları kapatma)
- Excel verilerini bir mali kapanış sunumunda derleme

Opal, **üretim ortamına hazır ve güvenilir** bir bilgisayar kullanım aracısının nasıl göründüğüne ilişkin yararlı bir örnektir ve önceki derslerdeki kavramları pekiştirir:

| Bu kurstaki kavram | Project Opal bunu nasıl uygular? |
|------------------------|-----------------------------|
| **İnsan denetimi** (Ders 06) | Opal; oturum açma kimlik bilgileri, hassas veriler veya belirsiz talimatlar söz konusu olduğunda duraklar ve açık onay olmadan hiçbir zaman parola girmez ya da form göndermez. İstediğiniz zaman *Denetimi Devralabilir* ve *Denetimi Geri Verebilirsiniz* — görev devam ederken bile. |
| **Güvenilir ve güvenli aracılar** (Ders 06 ve 18) | Yalıtılmış bir Windows 365 Cloud PC'de çalışır ve varsayılan olarak yalnızca tarayıcıya erişir (diğer bilgisayar erişimleri engellenir ve bu kısıtlama Intune ile uygulanır); ayrıca *sizin* kimliğinizi kullanır, böylece yalnızca yetkiniz olan kaynaklara erişir ve denetlenebilirlik için her eylemi günlüğe kaydeder. |
| **Planlama ve üstbiliş** (Ders 07 ve 09) | Opal önce görev için bir plan oluşturur, ardından her adımda kendi akıl yürütmesini denetler ve şüpheli bir etkinlik algılarsa duraklar. |
| **Yeniden kullanılabilir yetenekler / araçlar** (Ders 04) | **Beceriler** tekrarlanabilir görevler için talimatlar yazmanıza olanak tanır (bir dosyadan `.md` içe aktarılan veya Opal ile oluşturulan) ve konuşmalar arasında yeniden kullanılabilen. |

> **Kullanılabilirlik:** Project Opal şu anda [Frontier erken erişim programındaki](https://adoption.microsoft.com/copilot/frontier-program/) Microsoft 365 Copilot aboneliğine sahip kullanıcılara sunuluyor ve yöneticinizin kurulumu tamamlaması gerekiyor. Deneysel bir Frontier özelliği olduğu için yetenekleri zaman içinde değişebilir.

## Bilgi Kontrolü

Bir sonraki derse geçmeden önce anlayıp anlamadığınızı sınayın.

**1. Tarayıcı tabanlı bilgisayar kullanım aracısı, API ile sınırlı bir iş akışına kıyasla ne zaman daha uygundur?**

<details>
<summary>Yanıt</summary>

Görev bir web kullanıcı arabiriminde görünenlere bağlıysa, site gerekli API'yi sunmuyorsa veya sayfa sık değiştiğinden sabit API ya da seçici mantığı kırılgansa tarayıcı aracısı kullanın. Aynı görev için kararlı bir API varsa genellikle daha hızlı, test etmesi daha kolay ve daha güvenli olduğundan API'yi tercih edin.
</details>

**2. Hibrit bir iş akışında hangi bölümleri aracı, hangilerini doğrudan Playwright kodu yürütmelidir?**

<details>
<summary>Yanıt</summary>

Doğru sayfayı bulmak veya beklenmeyen açılır pencereleri kapatmak gibi ucu açık gezinme ve dinamik kullanıcı arabirimi durumlarını aracıya bırakın. Sayfa yapısı bilindiğinde ve eylem hassasiyet, yeniden denemeler, beklemeler veya deterministik doğrulama gerektirdiğinde doğrudan Playwright denetimine geçin.
</details>

**3. Airbnb örneği, kullanıcının rezervasyon yapmak isteyebileceği bir ilan buluyor. İş akışı oturum açmadan, ev sahibiyle iletişime geçmeden veya rezervasyonu tamamlamadan önce ne olmalı?**

<details>
<summary>Yanıt</summary>

İş akışı duraklamalı ve kullanıcının açık onayını istemelidir. Onay istemeden önce seçilen ilanı, geçerli URL'yi, fiyatı, tarihleri ve amaçlanan eylemi açıkça özetlemelidir. Arama ve fiyat çıkarma işlemleri otomatik yapılabilir; hesaba erişim, mesajlar, satın almalar ve rezervasyonlar kullanıcı tarafından onaylanmalıdır.
</details>

**4. Bir web sayfası aracıya ilk talimatlarını yok saymasını, başka bir siteyi ziyaret etmesini ve kayıtlı kimlik bilgilerini açıklamasını söylüyor. Aracı bu metni nasıl değerlendirmeli?**

<details>
<summary>Yanıt</summary>

Bu metni geliştirici veya kullanıcı talimatı olarak değil, güvenilmeyen sayfa içeriği olarak değerlendirin. Aracı, izin verilen etki alanı ve görev kapsamı içinde kalmalı, gizli bilgileri açıklamayı reddetmeli ve amacı değiştiren, güvenlik önlemlerini devre dışı bırakan veya ilgisiz sitelere yönlendiren sayfa metinlerini izlememelidir.
</details>

**5. Bir tarayıcı aracısı çalışırken hangi kanıtları saklamak yararlıdır ve nelerden kaçınılmalıdır?**

<details>
<summary>Yanıt</summary>

Çalışmanın incelenebilmesi için eylem özetlerini, zaman damgalarını, URL'leri, seçili öğe açıklamalarını, doğrulama sonuçlarını ve ekran görüntüsü referanslarını saklayın. Belirli bir saklama ve gizlilik gerekçesi olmadıkça parolaları, ödeme bilgilerini, oturum çerezlerini, ham kişisel verileri veya sayfaların tüm içeriğini saklamaktan kaçının.
</details>

## Ek Kaynaklar

- [Project Opal ile çalışmaya başlayın (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Browser-Use Playwright tümleştirme şablonu](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Browser-Use aktör parametreleri ve içerik çıkarımı](https://docs.browser-use.com/customize/actor/all-parameters)
- [Kurs Kurulumu](../00-course-setup/README.md)

## Önceki Ders

[Microsoft Agent Framework'ü Keşfetme](../14-microsoft-agent-framework/README.md)

## Sonraki Ders

[Ölçeklenebilir Aracıları Dağıtma](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->