# 🛠️ Microsoft Foundry ile Gelişmiş Araç Kullanımı (Responses API) (.NET)

## 📋 Öğrenme Hedefleri

Bu not defteri, Microsoft Foundry ile .NET'te Microsoft Agent Framework'ü kullanarak kurumsal düzeyde araç tümleştirme kalıplarını gösterir (Responses API). Birden çok özelleşmiş araca sahip gelişmiş aracıları nasıl oluşturacağınızı ve C#'nin güçlü tür denetiminden ve .NET'in kurumsal özelliklerinden nasıl yararlanacağınızı öğreneceksiniz.

### Ustalaşacağınız Gelişmiş Araç Özellikleri

- 🔧 **Çoklu Araç Mimarisi**: Birden çok özelleşmiş yeteneğe sahip aracılar oluşturma
- 🎯 **Tür Güvenli Araç Yürütme**: C#'nin derleme zamanı doğrulamasından yararlanma
- 📊 **Kurumsal Araç Kalıpları**: Üretime hazır araç tasarımı ve hata işleme
- 🔗 **Araç Bileşimi**: Karmaşık iş akışları için araçları bir araya getirme

## 🎯 .NET Araç Mimarisi Avantajları

### Kurumsal Araç Özellikleri

- **Derleme Zamanı Doğrulaması**: Güçlü tür denetimi, araç parametrelerinin doğruluğunu sağlar
- **Bağımlılık Enjeksiyonu**: Araç yönetimi için IoC kapsayıcısı tümleştirmesi
- **Asenkron/Await Kalıpları**: Uygun kaynak yönetimiyle engellemesiz araç yürütme
- **Yapılandırılmış Günlük Kaydı**: Araç yürütmesini izlemek için yerleşik günlük kaydı tümleştirmesi

### Üretime Hazır Kalıplar

- **Özel Durum İşleme**: Türlendirilmiş özel durumlarla kapsamlı hata yönetimi
- **Kaynak Yönetimi**: Uygun elden çıkarma kalıpları ve bellek yönetimi
- **Performans İzleme**: Yerleşik ölçümler ve performans sayaçları
- **Yapılandırma Yönetimi**: Doğrulama içeren tür güvenli yapılandırma

## 🔧 Teknik Mimari

### Temel .NET Araç Bileşenleri

- **Microsoft.Extensions.AI**: Birleşik araç soyutlama katmanı
- **Microsoft.Agents.AI**: Kurumsal düzeyde araç düzenleme
- **Microsoft Foundry (Responses API)**: Bağlantı havuzu kullanan yüksek performanslı API istemcisi

### Araç Yürütme İşlem Hattı

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Araç Kategorileri ve Kalıpları

### 1. **Veri İşleme Araçları**

- **Girdi Doğrulaması**: Veri ek açıklamalarıyla güçlü tür denetimi
- **Dönüştürme İşlemleri**: Tür güvenli veri dönüştürme ve biçimlendirme
- **İş Mantığı**: Etki alanına özgü hesaplama ve analiz araçları
- **Çıktı Biçimlendirme**: Yapılandırılmış yanıt oluşturma

### 2. **Tümleştirme Araçları** 

- **API Bağlayıcıları**: HttpClient ile RESTful hizmet tümleştirmesi
- **Veritabanı Araçları**: Veri erişimi için Entity Framework tümleştirmesi
- **Dosya İşlemleri**: Doğrulama içeren güvenli dosya sistemi işlemleri
- **Harici Hizmetler**: Üçüncü taraf hizmet tümleştirme kalıpları

### 3. **Yardımcı Araçlar**

- **Metin İşleme**: Dize düzenleme ve biçimlendirme yardımcı programları
- **Tarih/Saat İşlemleri**: Kültüre duyarlı tarih/ve saat hesaplamaları
- **Matematik Araçları**: Hassas hesaplamalar ve istatistiksel işlemler
- **Doğrulama Araçları**: İş kuralı doğrulaması ve veri denetimi

.NET'te güçlü, tür güvenli araç özelliklerine sahip kurumsal düzeyde aracılar oluşturmaya hazır mısınız? Profesyonel düzeyde çözümler tasarlayalım! 🏢⚡

## 🚀 Başlarken

Bu örnekteki aracılar işlem içinde çalışır. Model çıkarımı için projenin Responses API'sini çağırırlar; Foundry'de kayıtlı aracı sürümleri değildirler. Sabitlenmiş SDK paketlerindeki bazı Responses ve araç türleri deneysel olarak işaretlenmiştir; örneklerde bu tanılamalar açıkça etkinleştirilir.

### Önkoşullar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) veya üzeri
- Bir [Azure aboneliği](https://azure.microsoft.com/free/) Microsoft Foundry projesi ve Responses destekli model dağıtımı içeren
- Azure CLI [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — şu komutla oturum açın: `az login`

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Veya dotnet CLI'yi kullanarak:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Bkz. [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) tam kod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->