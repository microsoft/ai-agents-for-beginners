# 🔍 Microsoft Foundry ile Kurumsal RAG (.NET)

## 📋 Öğrenme Hedefleri

Sağlanan dosyadan bir seyahat sigortası sorusunu yanıtlamak için Microsoft Agent Framework'ü ve sürümlendirilmiş bir Microsoft Foundry aracısını kullanın `document.md`.

- Belgeyi yükleyin ve vektör deposunda dizinlenmesi tamamlanana kadar bekleyin.
- Aracıya bu depoyla sınırlandırılmış bir File Search aracı verin.
- Kaynak gösteren bir yanıt isteyin. Aracının talimatı doğrultusunda yanıt vermeyi reddedip etmediğini görmek için konuyla ilgisiz bir soru sorun.
- Alıştırmadan sonra yüklenen dosyayı, depoyu ve aracı sürümünü silin.

## 🎯 Kurumsal RAG Mimarisi

### Temel Kurumsal Bileşenler
- **Microsoft Foundry**: Güvenlik ve uyumluluk özelliklerine sahip yönetilen kurumsal yapay zekâ platformu
- **Sürümlendirilmiş aracılar**: Bildirimsel bir Foundry aracı tanımı, File Search'ü bu çalıştırmanın vektör deposuna bağlar
- **Vektör Deposu Yönetimi**: Kurumsal düzeyde belge dizinleme ve alma
- **Kimlik Entegrasyonu**: Microsoft Entra ID kimlik doğrulaması ve rol tabanlı erişim denetimi

### .NET'in Kurumsal Avantajları
- **Tür Güvenliği**: RAG işlemleri ve veri yapıları için derleme zamanı doğrulaması
- **Asenkron Performans**: Engellemeyen belge işleme ve arama işlemleri
- **Bellek Yönetimi**: Büyük belge koleksiyonları için verimli kaynak kullanımı
- **Entegrasyon Desenleri**: Bağımlılık ekleme ile yerel Azure hizmeti entegrasyonu

## 🏗️ Teknik Mimari

### Kurumsal RAG İş Akışı
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Temel .NET Bileşenleri
- **Azure.AI.Projects**: Sürümlendirilmiş bir aracı oluşturun ve projeye özel dosya, vektör deposu ve Responses istemcilerini alın.
- **Azure.Identity**: Kullanın `AzureCliCredential` sonrasında `az login`.
- **Microsoft Agent Framework**: Sürüme bağlı Responses istemcisini bir `AIAgent` uyarlayın ve soruyu bir `AgentSession`.

## 🔧 Kurumsal Özellikler ve Avantajlar

Güvenlik, ölçeklendirme ve dağıtımla ilgili bölümlerde, bu örneği genişletmeye yönelik hususlar açıklanmaktadır; demoda uygulanmış denetimler anlatılmamaktadır.

### Güvenlik ve Uyumluluk
- **Microsoft Entra ID Entegrasyonu**: Kurumsal kimlik yönetimi ve kimlik doğrulaması
- **Rol Tabanlı Erişim**: Belge erişimi ve işlemleri için ayrıntılı izinler
- **Veri Koruma**: Hassas belgeler için bekleme sırasında ve aktarım sırasında şifreleme
- **Denetim Günlüğü**: Uyumluluk gereksinimleri için kapsamlı etkinlik takibi

### Performans ve Ölçeklenebilirlik
- **Bağlantı Havuzu Oluşturma**: Verimli Azure hizmeti bağlantı yönetimi
- **Asenkron İşleme**: Yüksek verimli senaryolar için engellemeyen işlemler
- **Önbelleğe Alma Stratejileri**: Sık erişilen belgeler için akıllı önbelleğe alma
- **Yük Dengeleme**: Büyük ölçekli dağıtımlar için dağıtık işleme

### Yönetim ve İzleme
- **Durum Denetimleri**: RAG sistemi bileşenleri için yerleşik izleme
- **Performans Ölçümleri**: Arama kalitesi ve yanıt süreleri hakkında ayrıntılı analizler
- **Hata İşleme**: Yeniden deneme ilkeleriyle kapsamlı özel durum yönetimi
- **Yapılandırma Yönetimi**: Doğrulamalı ortama özgü ayarlar

## ⚙️ Önkoşullar ve Kurulum

Şuradan çalıştırın: `05-agentic-rag/code_samples` çözümlensin. `document.md` C kullanın# (.NET Interactive) not defteri için çekirdek. Sabitlenmiş SDK paketlerindeki bazı Responses ve araç türleri deneyseldir; örneklerde bu tanılama iletileri açıkça etkinleştirilir.

**Geliştirme Ortamı:**
- .NET 10 SDK veya üzeri
- .NET 10 desteği olan Visual Studio veya C ile VS Code# uzantısı
- Microsoft Foundry erişimi olan Azure aboneliği

**Gerekli NuGet Paketleri:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ortam ve izinler:** Şununla oturum açın: `az login`. Kimliğinizin, aracı sürümünü oluşturmak ve File Search'ü kullanmak için projede **Foundry User** rolüne ihtiyacı vardır. Proje erişimini doğrulamak için şu adımları izleyin: [Kurs Kurulumu](../../00-course-setup/README.md) Bu kabuk değişkenlerini ayarlayın veya izlenmeyen bir dosyaya koyun: `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Dağıtım, Responses ve File Search'ü desteklemelidir. Uygulama yalnızca sağlanan dosyayı yükler `document.md`, dizinleme için bekler ve ardından oluşturduğu sürümü sorgular. Bu sürümü, vektör deposunu ve yüklenen dosyayı silmeyi `finally`içinde dener. Çalıştırma kesintiye uğrarsa projede kalan öğeleri kontrol edin.

## 📊 Kurumsal RAG Desenleri

### Belge Yönetimi Desenleri
- **Toplu Yükleme**: Büyük belge koleksiyonlarının verimli işlenmesi
- **Artımlı Güncellemeler**: Belgelerin gerçek zamanlı eklenmesi ve değiştirilmesi
- **Sürüm Denetimi**: Belge sürümlendirme ve değişiklik takibi
- **Meta Veri Yönetimi**: Zengin belge öznitelikleri ve sınıflandırma sistemi

### Arama ve Alma Desenleri
- **Hibrit Arama**: En iyi sonuçlar için anlamsal arama ile anahtar sözcük aramasını birleştirme
- **Yönlü Arama**: Çok boyutlu filtreleme ve sınıflandırma
- **Alaka Düzeyini Ayarlama**: Etki alanına özgü ihtiyaçlar için özel puanlama algoritmaları
- **Sonuç Sıralama**: İş mantığı entegrasyonuyla gelişmiş sıralama

### Güvenlik Desenleri
- **Belge Düzeyinde Güvenlik**: Belge başına ayrıntılı erişim denetimi
- **Veri Sınıflandırması**: Otomatik hassasiyet etiketleme ve koruma
- **Denetim İzleri**: Tüm RAG işlemlerinin kapsamlı günlüğe kaydedilmesi
- **Gizlilik Koruması**: Kişisel verileri (PII) algılama ve sansürleme özellikleri

## 🔒 Kurumsal Güvenlik Özellikleri

### Kimlik Doğrulama ve Yetkilendirme
`AIProjectClient` Azure CLI kimliğinizi kullanır. Aracı oluşturabilecek veya yüklenen dosyaları okuyabilecek kişileri, istemdeki talimatlar değil, proje rolü atamaları belirler.

### Veri Koruma
- **Şifreleme**: Belgeler ve arama dizinleri için uçtan uca şifreleme
- **Erişim Denetimleri**: Kullanıcı ve grup izinleri için Microsoft Entra ID ile entegrasyon
- **Veri Yerleşimi**: Uyumluluk için coğrafi veri konumu denetimleri
- **Yedekleme ve Kurtarma**: Otomatik yedekleme ve olağanüstü durum kurtarma özellikleri

## 📈 Performans Optimizasyonu

### Asenkron İşleme Desenleri
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Bellek Yönetimi
- **Akış İşleme**: Büyük belgeleri bellek sorunları yaşamadan işleyin
- **Kaynak Havuzu Oluşturma**: Maliyetli kaynakların verimli biçimde yeniden kullanımı
- **Çöp Toplama**: Optimize edilmiş bellek ayırma desenleri
- **Bağlantı Yönetimi**: Azure hizmeti bağlantılarının yaşam döngüsünü doğru yönetme

### Önbelleğe Alma Stratejileri
- **Sorgu Önbelleğe Alma**: Sık yürütülen aramaları önbelleğe alın
- **Belge Önbelleğe Alma**: Sık kullanılan belgeler için bellek içi önbelleğe alma
- **Dizin Önbelleğe Alma**: Optimize edilmiş vektör dizini önbelleğe alma
- **Sonuç Önbelleğe Alma**: Oluşturulan yanıtların akıllı önbelleğe alınması

## 📊 Kurumsal Kullanım Senaryoları

### Bilgi Yönetimi
- **Kurumsal Wiki**: Şirket bilgi tabanlarında akıllı arama
- **İlkeler ve Prosedürler**: Otomatik uyumluluk ve prosedür rehberliği
- **Eğitim Materyalleri**: Akıllı öğrenme ve gelişim desteği
- **Araştırma Veritabanları**: Akademik ve araştırma makalelerini analiz sistemleri

### Müşteri Desteği
- **Destek Bilgi Tabanı**: Otomatik müşteri hizmetleri yanıtları
- **Ürün Belgeleri**: Ürün bilgilerinin akıllı biçimde alınması
- **Sorun Giderme Kılavuzları**: Bağlamı dikkate alan sorun çözme desteği
- **SSS Sistemleri**: Belge koleksiyonlarından dinamik SSS oluşturma

### Mevzuata Uygunluk
- **Hukuki Belge Analizi**: Sözleşme ve hukuki belge zekâsı
- **Uyumluluk İzleme**: Otomatik mevzuata uygunluk denetimi
- **Risk Değerlendirmesi**: Belgelere dayalı risk analizi ve raporlama
- **Denetim Desteği**: Denetimler için akıllı belge keşfi

## 🚀 Üretim Ortamına Dağıtım

### İzleme ve Gözlemlenebilirlik
- **Application Insights**: Ayrıntılı telemetri ve performans izleme
- **Özel Ölçümler**: İşletmeye özgü KPI takibi ve uyarılar
- **Dağıtık İzleme**: Hizmetler genelinde uçtan uca istek takibi
- **Durum Panoları**: Sistem durumu ve performansın gerçek zamanlı görselleştirilmesi

### Ölçeklenebilirlik ve Güvenilirlik
- **Otomatik Ölçeklendirme**: Yük ve performans ölçümlerine göre otomatik ölçeklendirme
- **Yüksek Kullanılabilirlik**: Yük devretme özelliklerine sahip çok bölgeli dağıtım
- **Yük Testi**: Kurumsal yük koşullarında performans doğrulaması
- **Olağanüstü Durum Kurtarma**: Otomatik yedekleme ve kurtarma yordamları

Hassas belgeleri büyük ölçekte işleyebilen kurumsal düzeyde RAG sistemleri geliştirmeye hazır mısınız? Kurumlar için akıllı bilgi sistemleri tasarlayalım! 🏢📖✨

## Kod Uygulaması

[Not defteri sürümü](./05-dotnet-agent-framework.ipynb) · [Dosya tabanlı uygulama](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Örneği çalıştırmak için:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Ya da doğrudan `dotnet run` kullanın:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kod şunları gösterir:

1. **Paket Yükleme**: Azure AI Agents için gerekli NuGet paketlerini yükleme
2. **Ortam Yapılandırması**: Microsoft Foundry uç noktası ve model ayarlarını yükleme
3. **Belge Yükleme**: RAG işlemi için bir belge yükleme
4. **Vektör Deposu Oluşturma**: Anlamsal arama için vektör deposu oluşturma
5. **Aracı Yapılandırması**: Dosya arama özelliklerine sahip bir yapay zekâ aracısı ayarlama
6. **Sorgu Yürütme**: Yüklenen belgeye yönelik sorguları çalıştırma

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->