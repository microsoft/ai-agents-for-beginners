# 🎨 Microsoft Foundry (Responses API) ile Ajan Tabanlı Tasarım Kalıpları (.NET)

## 📋 Öğrenme Hedefleri

Bu örnek, Microsoft Foundry (Responses API) entegrasyonuyla .NET'te Microsoft Agent Framework kullanarak akıllı ajanlar oluşturmaya yönelik kurumsal düzeyde tasarım kalıplarını gösterir. Ajanları üretime hazır, bakımı kolay ve ölçeklenebilir hâle getiren profesyonel kalıpları ve mimari yaklaşımları öğreneceksiniz.

### Kurumsal Tasarım Kalıpları

- 🏭 **Factory Pattern**: Bağımlılık ekleme ile standartlaştırılmış ajan oluşturma
- 🔧 **Builder Pattern**: Akıcı ajan yapılandırması ve kurulumu
- 🧵 **Thread-Safe Patterns**: Eşzamanlı konuşma yönetimi
- 📋 **Repository Pattern**: Düzenli araç ve yetenek yönetimi

## 🎯 .NET'e Özgü Mimari Avantajlar

### Kurumsal Özellikler

- **Strong Typing**: Derleme zamanında doğrulama ve IntelliSense desteği
- **Dependency Injection**: Yerleşik DI kapsayıcısı entegrasyonu
- **Configuration Management**: IConfiguration ve Options kalıpları
- **Async/Await**: Birinci sınıf asenkron programlama desteği

### Üretime Hazır Kalıplar

- **Logging Integration**: ILogger ve yapılandırılmış günlük kaydı desteği
- **Health Checks**: Yerleşik izleme ve tanılama
- **Configuration Validation**: Veri açıklamalarıyla güçlü tür denetimi
- **Error Handling**: Yapılandırılmış özel durum yönetimi

## 🔧 Teknik Mimari

### Temel .NET Bileşenleri

- **Microsoft.Extensions.AI**: Birleşik yapay zekâ hizmeti soyutlamaları
- **Microsoft.Agents.AI**: Kurumsal ajan orkestrasyon çerçevesi
- **Microsoft Foundry (Responses API)**: Yüksek performanslı API istemcisi kalıpları
- **Configuration System**: appsettings.json ve ortam entegrasyonu

### Tasarım Kalıbı Uygulaması

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Gösterilen Kurumsal Kalıplar

### 1. **Creational Patterns**

- **Agent Factory**: Tutarlı yapılandırmayla merkezi ajan oluşturma
- **Builder Pattern**: Karmaşık ajan yapılandırması için akıcı API
- **Singleton Pattern**: Paylaşılan kaynaklar ve yapılandırma yönetimi
- **Dependency Injection**: Gevşek bağlılık ve test edilebilirlik

### 2. **Behavioral Patterns**

- **Strategy Pattern**: Birbirinin yerine kullanılabilen araç yürütme stratejileri
- **Command Pattern**: Geri alma/yineleme özelliğine sahip kapsüllenmiş ajan işlemleri
- **Observer Pattern**: Olay odaklı ajan yaşam döngüsü yönetimi
- **Template Method**: Standartlaştırılmış ajan yürütme iş akışları

### 3. **Structural Patterns**

- **Adapter Pattern**: Microsoft Foundry (Responses API) entegrasyon katmanı
- **Decorator Pattern**: Ajan yeteneklerini geliştirme
- **Facade Pattern**: Basitleştirilmiş ajan etkileşim arabirimleri
- **Proxy Pattern**: Performans için tembel yükleme ve önbelleğe alma

## 📚 .NET Tasarım İlkeleri

### SOLID İlkeleri

- **Single Responsibility**: Her bileşenin tek ve açık bir amacı vardır
- **Open/Closed**: Değişiklik yapmadan genişletilebilir
- **Liskov Substitution**: Arabirim tabanlı araç uygulamaları
- **Interface Segregation**: Odaklı, uyumlu arabirimler
- **Dependency Inversion**: Somut uygulamalara değil, soyutlamalara bağımlı olun

### Temiz Mimari

- **Domain Layer**: Temel ajan ve araç soyutlamaları
- **Application Layer**: Ajan orkestrasyonu ve iş akışları
- **Infrastructure Layer**: Microsoft Foundry (Responses API) entegrasyonu ve harici hizmetler
- **Presentation Layer**: Kullanıcı etkileşimi ve yanıt biçimlendirme

## 🔒 Kurumsal Hususlar

### Güvenlik

- **Credential Management**: IConfiguration ile güvenli API anahtarı işleme
- **Input Validation**: Güçlü tür denetimi ve veri açıklamalarıyla doğrulama
- **Output Sanitization**: Güvenli yanıt işleme ve filtreleme
- **Audit Logging**: Kapsamlı işlem izleme

### Performans

- **Async Patterns**: Engellemeyen G/Ç işlemleri
- **Connection Pooling**: Verimli HTTP istemcisi yönetimi
- **Caching**: Performansı artırmak için yanıtları önbelleğe alma
- **Resource Management**: Uygun kaynakları serbest bırakma ve temizleme kalıpları

### Ölçeklenebilirlik

- **Thread Safety**: Eşzamanlı ajan yürütme desteği
- **Resource Pooling**: Verimli kaynak kullanımı
- **Load Management**: Hız sınırlama ve geri basınç yönetimi
- **Monitoring**: Performans ölçümleri ve sistem durumu denetimleri

## 🚀 Üretim Ortamına Dağıtım

- **Configuration Management**: Ortama özgü ayarlar
- **Logging Strategy**: İlişkilendirme kimlikleriyle yapılandırılmış günlük kaydı
- **Error Handling**: Uygun kurtarma mekanizmalarıyla genel özel durum yönetimi
- **Monitoring**: Application Insights ve performans sayaçları
- **Testing**: Birim testleri, tümleştirme testleri ve yük testi kalıpları

.NET ile kurumsal düzeyde akıllı ajanlar oluşturmaya hazır mısınız? Sağlam bir mimari kuralım! 🏢✨

## 🚀 Başlarken

Bu örnekteki ajanlar işlem içinde çalışır. Model çıkarımı için proje Responses API'sini çağırırlar; Foundry'de kayıtlı ajan sürümleri değildirler. Sabitlenmiş SDK paketleri, bazı Responses ve araç türlerini deneysel olarak işaretler; örnekler bu tanılamalara açıkça izin verir.

### Önkoşullar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) veya üzeri
- Microsoft Foundry projesi ve Responses destekli model dağıtımı içeren bir [Azure aboneliği](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` ile oturum açın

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

Veya dotnet CLI'yi kullanarak:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Kodun tamamı için [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) bölümüne bakın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->