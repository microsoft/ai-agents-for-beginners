# 🔍 Microsoft Foundry ile Kurumsal RAG (.NET)

## 📋 Öğrenme Hedefleri

Microsoft Agent Framework’ü ve sürümlendirilmiş bir Microsoft Foundry aracısını kullanarak, sağlanan `document.md`.

- Belgeyi yükleyin ve vektör deposunda dizinlenmesi tamamlanana kadar bekleyin.
- Aracıya, kapsamı bu depoyla sınırlı bir File Search aracı verin.
- Kaynak gösteren bir yanıt isteyin. Aracının talimatı uyarınca yanıt vermeyi reddedip reddetmediğini görmek için konuyla ilgisiz bir soru sorun.
- Alıştırmadan sonra yüklenen dosyayı, depoyu ve aracı sürümünü kaldırın.

## 🎯 Kurumsal RAG Mimarisi

### Temel Kurumsal Bileşenler
- **Microsoft Foundry**: Güvenlik ve uyumluluk özelliklerine sahip yönetilen kurumsal yapay zekâ platformu
- **Sürümlendirilmiş aracılar**: Bildirimsel Foundry aracı tanımı, File Search’ü bu çalıştırmanın vektör deposuna bağlar
- **Vektör Deposu Yönetimi**: Kurumsal düzeyde belge dizinleme ve erişim
- **Kimlik Entegrasyonu**: Microsoft Entra ID kimlik doğrulaması ve rol tabanlı erişim denetimi

### .NET ile Kurumsal Avantajlar
- **Tür Güvenliği**: RAG işlemleri ve veri yapıları için derleme zamanında doğrulama
- **Asenkron Performans**: Engellemeyen belge işleme ve arama işlemleri
- **Bellek Yönetimi**: Büyük belge koleksiyonlarında verimli kaynak kullanımı
- **Entegrasyon Kalıpları**: Bağımlılık ekleme ile yerel Azure hizmeti entegrasyonu

## 🏗️ Teknik Mimari

### Kurumsal RAG İş Akışı
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Temel .NET Bileşenleri
- **Azure.AI.Projects**: Sürümlendirilmiş bir aracı oluşturun ve projeye kapsamlandırılmış dosya, vektör deposu ve Responses istemcilerini alın.
- **Azure.Identity**: kullanın `AzureCliCredential` sonrasında `az login`.
- **Microsoft Agent Framework**: Sürüme bağlı Responses istemcisini bir `AIAgent` uyarlayın ve soruyu bir `AgentSession`.

## 🔧 Kurumsal Özellikler ve Avantajlar

Güvenlik, ölçeklendirme ve dağıtım bölümleri, bu örneğin uyguladığı denetimleri değil, örneği genişletirken göz önünde bulundurulması gerekenleri açıklar.

### Güvenlik ve Uyumluluk
- **Microsoft Entra ID Entegrasyonu**: Kurumsal kimlik yönetimi ve kimlik doğrulaması
- **Rol Tabanlı Erişim**: Belge erişimi ve işlemler için ayrıntılı izinler
- **Veri Koruma**: Hassas belgeler için bekleme sırasında ve aktarım sırasında şifreleme
- **Denetim Günlüğü**: Uyumluluk gereksinimleri için kapsamlı etkinlik takibi

### Performans ve Ölçeklenebilirlik
- **Bağlantı Havuzu**: Azure hizmeti bağlantılarının verimli yönetimi
- **Asenkron İşleme**: Yüksek aktarım hızlı senaryolar için engellemeyen işlemler
- **Önbelleğe Alma Stratejileri**: Sık erişilen belgeler için akıllı önbelleğe alma
- **Yük Dengeleme**: Büyük ölçekli dağıtımlar için dağıtık işleme

### Yönetim ve İzleme
- **Sağlık Denetimleri**: RAG sistemi bileşenleri için yerleşik izleme
- **Performans Ölçümleri**: Arama kalitesi ve yanıt süreleri hakkında ayrıntılı analizler
- **Hata İşleme**: Yeniden deneme ilkeleriyle kapsamlı özel durum yönetimi
- **Yapılandırma Yönetimi**: Doğrulamalı, ortama özgü ayarlar

## ⚙️ Ön Koşullar ve Kurulum

Şu dizinden çalıştırın: `05-agentic-rag/code_samples` şunun çözümlenmesi için: `document.md` . C# (.NET Interactive) not defteri için bir kernel kullanın. Sabitlenmiş SDK paketlerindeki bazı Responses ve araç türleri deneyseldir; örnekler bu tanılama uyarılarını açıkça etkinleştirir.

**Geliştirme Ortamı:**
- .NET 10 SDK veya üzeri
- .NET 10 destekli Visual Studio veya C ile VS Code# uzantısı
- Microsoft Foundry erişimi olan Azure aboneliği

**Gerekli NuGet Paketleri:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ortam ve izinler:** Şununla oturum açın: `az login`. Kimliğinizin, aracının sürümünü oluşturmak ve File Search’ü kullanmak için projede şu **Foundry User** rolüne sahip olması gerekir. Proje erişimini doğrulamak için şu adımları izleyin: [Kurs Kurulumu](../../00-course-setup/README.md) . Bu kabuk değişkenlerini ayarlayın veya bunları izlenmeyen bir `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Dağıtım, Responses ve File Search’ü desteklemelidir. Uygulama yalnızca sağlanan `document.md`dosyasını yükler, dizinlemenin tamamlanmasını bekler ve ardından oluşturduğu sürümü sorgular. Bu sürümü, vektör deposunu ve yüklenen dosyayı silmeyi `finally`içinde dener. Çalıştırma yarıda kesilirse projede kalan öğeleri kontrol edin.

## 📊 Kurumsal RAG Kalıpları

### Belge Yönetimi Kalıpları
- **Toplu Yükleme**: Büyük belge koleksiyonlarının verimli biçimde işlenmesi
- **Artımlı Güncellemeler**: Belgelerin gerçek zamanlı eklenmesi ve değiştirilmesi
- **Sürüm Denetimi**: Belge sürümlendirme ve değişiklik takibi
- **Meta Veri Yönetimi**: Zengin belge öznitelikleri ve taksonomi

### Arama ve Erişim Kalıpları
- **Karma Arama**: En iyi sonuçlar için anlamsal arama ile anahtar sözcük aramasını birleştirme
- **Yönlü Arama**: Çok boyutlu filtreleme ve kategorilere ayırma
- **İlgililik Ayarı**: Alana özgü ihtiyaçlar için özel puanlama algoritmaları
- **Sonuç Sıralama**: İş mantığı entegrasyonuyla gelişmiş sıralama

### Güvenlik Kalıpları
- **Belge Düzeyinde Güvenlik**: Her belge için ayrıntılı erişim denetimi
- **Veri Sınıflandırma**: Otomatik hassasiyet etiketleme ve koruma
- **Denetim İzleri**: Tüm RAG işlemlerinin kapsamlı kaydı
- **Gizlilik Koruması**: Kişisel verileri (PII) algılama ve gizleme özellikleri

## 🔒 Kurumsal Güvenlik Özellikleri

### Kimlik Doğrulama ve Yetkilendirme
`AIProjectClient` Azure CLI kimliğinizi kullanır. Aracı oluşturabilecek veya yüklenen dosyaları okuyabilecek kişileri, istemdeki talimatlar değil, proje rolü atamaları belirler.

### Veri Koruma
- **Şifreleme**: Belgeler ve arama dizinleri için uçtan uca şifreleme
- **Erişim Denetimleri**: Kullanıcı ve grup izinleri için Microsoft Entra ID ile entegrasyon
- **Veri Yerleşimi**: Uyumluluk için coğrafi veri konumu denetimleri
- **Yedekleme ve Kurtarma**: Otomatik yedekleme ve olağanüstü durum kurtarma özellikleri

## 📈 Performans Optimizasyonu

### Asenkron İşleme Kalıpları
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Bellek Yönetimi
- **Akış İşleme**: Büyük belgeleri bellek sorunu yaşamadan işleyin
- **Kaynak Havuzlama**: Maliyetli kaynakları verimli biçimde yeniden kullanın
- **Çöp Toplama**: Optimize edilmiş bellek ayırma kalıpları
- **Bağlantı Yönetimi**: Azure hizmeti bağlantılarının yaşam döngüsünü doğru yönetin

### Önbelleğe Alma Stratejileri
- **Sorgu Önbelleğe Alma**: Sık çalıştırılan aramaları önbelleğe alın
- **Belge Önbelleğe Alma**: Sık kullanılan belgeler için bellek içi önbelleğe alma
- **Dizin Önbelleğe Alma**: Optimize edilmiş vektör dizini önbelleğe alma
- **Sonuç Önbelleğe Alma**: Oluşturulan yanıtları akıllı biçimde önbelleğe alma

## 📊 Kurumsal Kullanım Alanları

### Bilgi Yönetimi
- **Kurumsal Wiki**: Şirket bilgi tabanlarında akıllı arama
- **İlkeler ve Prosedürler**: Otomatik uyumluluk ve prosedür rehberliği
- **Eğitim Materyalleri**: Akıllı öğrenme ve gelişim desteği
- **Araştırma Veritabanları**: Akademik ve araştırma makalelerini analiz eden sistemler

### Müşteri Desteği
- **Destek Bilgi Tabanı**: Otomatik müşteri hizmetleri yanıtları
- **Ürün Belgeleri**: Ürün bilgilerine akıllı erişim
- **Sorun Giderme Kılavuzları**: Bağlama duyarlı sorun çözme desteği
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
- **Sağlık Panoları**: Sistem sağlığının ve performansının gerçek zamanlı görselleştirilmesi

### Ölçeklenebilirlik ve Güvenilirlik
- **Otomatik Ölçeklendirme**: Yük ve performans ölçümlerine göre otomatik ölçeklendirme
- **Yüksek Kullanılabilirlik**: Yük devretme özelliklerine sahip çok bölgeli dağıtım
- **Yük Testi**: Kurumsal yük koşullarında performans doğrulaması
- **Olağanüstü Durum Kurtarma**: Otomatik yedekleme ve kurtarma prosedürleri

Hassas belgeleri büyük ölçekte işleyebilen kurumsal düzeyde RAG sistemleri oluşturmaya hazır mısınız? Kurumlar için akıllı bilgi sistemlerini birlikte tasarlayalım! 🏢📖✨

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

1. **Paket Kurulumu**: Azure AI Agents için gerekli NuGet paketlerini yükleme
2. **Ortam Yapılandırması**: Microsoft Foundry uç noktası ve model ayarlarını yükleme
3. **Belge Yükleme**: RAG işleme için bir belge yükleme
4. **Vektör Deposu Oluşturma**: Anlamsal arama için vektör deposu oluşturma
5. **Aracı Yapılandırması**: Dosya arama özelliklerine sahip bir yapay zekâ aracısı ayarlama
6. **Sorgu Yürütme**: Yüklenen belge üzerinde sorgular çalıştırma

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->