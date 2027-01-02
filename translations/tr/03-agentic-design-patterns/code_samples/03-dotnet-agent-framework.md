# 🎨 Microsoft Foundry ile Etmen Tabanlı Tasarım Kalıpları (Responses API) (.NET)

## 📋 Öğrenme Hedefleri

Bu örnek, Microsoft Foundry (Responses API) entegrasyonuyla .NET'te Microsoft Agent Framework kullanarak akıllı etmenler oluşturmak için kurumsal düzeyde tasarım kalıplarını gösterir. Etmenleri üretime hazır, bakımı kolay ve ölçeklenebilir kılan profesyonel kalıpları ve mimari yaklaşımları öğreneceksiniz.

### Kurumsal Tasarım Kalıpları

- 🏭 **Fabrika Kalıbı**: Bağımlılık enjeksiyonuyla standartlaştırılmış etmen oluşturma
- 🔧 **Oluşturucu Kalıbı**: Akıcı etmen yapılandırması ve kurulumu
- 🧵 **İş Parçacığı Güvenli Kalıplar**: Eşzamanlı konuşma yönetimi
- 📋 **Depo Kalıbı**: Düzenli araç ve yetenek yönetimi

## 🎯 .NET'e Özgü Mimari Avantajlar

### Kurumsal Özellikler

- **Güçlü Türleme**: Derleme zamanı doğrulaması ve IntelliSense desteği
- **Bağımlılık Enjeksiyonu**: Yerleşik DI kapsayıcısı tümleştirmesi
- **Yapılandırma Yönetimi**: IConfiguration ve Options kalıpları
- **Async/Await**: Birinci sınıf asenkron programlama desteği

### Üretime Hazır Kalıplar

- **Günlük Kaydı Tümleştirmesi**: ILogger ve yapılandırılmış günlük kaydı desteği
- **Durum Denetimleri**: Yerleşik izleme ve tanılama
- **Yapılandırma Doğrulaması**: Veri ek açıklamalarıyla güçlü türleme
- **Hata İşleme**: Yapılandırılmış özel durum yönetimi

## 🔧 Teknik Mimari

### Temel .NET Bileşenleri

- **Microsoft.Extensions.AI**: Birleşik yapay zekâ hizmeti soyutlamaları
- **Microsoft.Agents.AI**: Kurumsal etmen düzenleme çerçevesi
- **Microsoft Foundry (Responses API)**: Yüksek performanslı API istemcisi kalıpları
- **Yapılandırma Sistemi**: appsettings.json ve ortam tümleştirmesi

### Tasarım Kalıbı Uygulaması

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Gösterilen Kurumsal Kalıplar

### 1. **Oluşturma Kalıpları**

- **Etmen Fabrikası**: Tutarlı yapılandırmayla merkezi etmen oluşturma
- **Oluşturucu Kalıbı**: Karmaşık etmen yapılandırması için akıcı API
- **Singleton Kalıbı**: Paylaşılan kaynaklar ve yapılandırma yönetimi
- **Bağımlılık Enjeksiyonu**: Gevşek bağlılık ve test edilebilirlik

### 2. **Davranışsal Kalıplar**

- **Strateji Kalıbı**: Birbirinin yerine kullanılabilen araç yürütme stratejileri
- **Komut Kalıbı**: Geri alma desteğiyle kapsüllenmiş etmen işlemleri/yeniden yapma
- **Gözlemci Kalıbı**: Olay odaklı etmen yaşam döngüsü yönetimi
- **Şablon Yöntemi**: Standartlaştırılmış etmen yürütme iş akışları

### 3. **Yapısal Kalıplar**

- **Bağdaştırıcı Kalıbı**: Microsoft Foundry (Responses API) tümleştirme katmanı
- **Dekoratör Kalıbı**: Etmen yeteneklerini geliştirme
- **Cephe Kalıbı**: Basitleştirilmiş etmen etkileşim arayüzleri
- **Vekil Kalıbı**: Performans için tembel yükleme ve önbelleğe alma

## 📚 .NET Tasarım İlkeleri

### SOLID İlkeleri

- **Tek Sorumluluk**: Her bileşenin açıkça tanımlanmış tek bir amacı vardır
- **Açık/Kapalı**: Değişiklik yapmadan genişletilebilir
- **Liskov Yerine Geçme**: Arayüz tabanlı araç uygulamaları
- **Arayüz Ayrımı**: Odaklı, tutarlı arayüzler
- **Bağımlılığın Tersine Çevrilmesi**: Somut sınıflara değil, soyutlamalara bağımlı olun

### Temiz Mimari

- **Etki Alanı Katmanı**: Temel etmen ve araç soyutlamaları
- **Uygulama Katmanı**: Etmen düzenleme ve iş akışları
- **Altyapı Katmanı**: Microsoft Foundry (Responses API) tümleştirme ve harici hizmetler
- **Sunum Katmanı**: Kullanıcı etkileşimi ve yanıt biçimlendirme

## 🔒 Kurumsal Hususlar

### Güvenlik

- **Kimlik Bilgisi Yönetimi**: IConfiguration ile güvenli API anahtarı işleme
- **Girdi Doğrulama**: Güçlü türleme ve veri ek açıklaması doğrulaması
- **Çıktı Temizleme**: Güvenli yanıt işleme ve filtreleme
- **Denetim Günlüğü Kaydı**: Kapsamlı işlem takibi

### Performans

- **Async Kalıpları**: Engellemeyen I/O işlemleri
- **Bağlantı Havuzu Oluşturma**: Verimli HTTP istemcisi yönetimi
- **Önbelleğe Alma**: Performansı artırmak için yanıtları önbelleğe alma
- **Kaynak Yönetimi**: Doğru atma ve temizleme kalıpları

### Ölçeklenebilirlik

- **İş Parçacığı Güvenliği**: Eşzamanlı etmen yürütme desteği
- **Kaynak Havuzu Oluşturma**: Verimli kaynak kullanımı
- **Yük Yönetimi**: Hız sınırlama ve geri basınç yönetimi
- **İzleme**: Performans ölçümleri ve durum denetimleri

## 🚀 Üretim Dağıtımı

- **Yapılandırma Yönetimi**: Ortama özgü ayarlar
- **Günlük Kaydı Stratejisi**: Korelasyon kimlikleriyle yapılandırılmış günlük kaydı
- **Hata İşleme**: Uygun kurtarma mekanizmasıyla genel özel durum işleme
- **İzleme**: Application Insights ve performans sayaçları
- **Test Etme**: Birim testleri, tümleştirme testleri ve yük testi kalıpları

.NET ile kurumsal düzeyde akıllı etmenler oluşturmaya hazır mısınız? Sağlam bir mimari kuralım! 🏢✨

## 🚀 Başlarken

Bu örnekteki etmenler işlem içinde çalışır. Model çıkarımı için projenin Responses API'sini çağırırlar; Foundry'de kayıtlı etmen sürümleri değildirler. Sabitlenmiş SDK paketlerindeki bazı Responses ve araç türleri deneysel olarak işaretlenmiştir; örneklerde bu tanılara açıkça izin verilir.

### Ön Koşullar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) veya üzeri
- Bir [Azure aboneliği](https://azure.microsoft.com/free/) Microsoft Foundry projesi ve Responses destekleyen bir model dağıtımıyla
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — şu komutla oturum açın: `az login`

### Gerekli Ortam Değişkenleri

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Örnek Kod

Kod örneğini çalıştırmak için,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Ya da dotnet CLI kullanarak:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Tam kod için [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) adresine bakın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->