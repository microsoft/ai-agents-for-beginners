# 🛠️ Microsoft Foundry ile Gelişmiş Araç Kullanımı (Responses API) (.NET)

## 📋 Öğrenme Hedefleri

Bu not defteri, Microsoft Foundry (Responses API) ile .NET'te Microsoft Agent Framework kullanarak kurumsal düzeyde araç tümleştirme kalıplarını gösterir. C#'ın güçlü tür sisteminden ve .NET'in kurumsal özelliklerinden yararlanarak birden fazla uzmanlaşmış araca sahip gelişmiş aracıları nasıl oluşturacağınızı öğreneceksiniz.

### Ustalaşacağınız Gelişmiş Araç Yetenekleri

- 🔧 **Çok Araçlı Mimari**: Birden fazla uzmanlaşmış yeteneğe sahip aracılar oluşturma
- 🎯 **Tür Güvenli Araç Yürütme**: C#'ın derleme zamanı doğrulamasından yararlanma
- 📊 **Kurumsal Araç Kalıpları**: Üretime hazır araç tasarımı ve hata işleme
- 🔗 **Araç Bileşimi**: Karmaşık iş akışları için araçları birleştirme

## 🎯 .NET Araç Mimarisinin Avantajları

### Kurumsal Araç Özellikleri

- **Derleme Zamanı Doğrulaması**: Güçlü tür sistemi, araç parametrelerinin doğruluğunu güvence altına alır
- **Bağımlılık Ekleme**: Araç yönetimi için IoC kapsayıcısı tümleştirmesi
- **Async/Await Kalıpları**: Uygun kaynak yönetimiyle engelleyici olmayan araç yürütme
- **Yapılandırılmış Günlük Kaydı**: Araç yürütme izlemesi için yerleşik günlük kaydı tümleştirmesi

### Üretime Hazır Kalıplar

- **Özel Durum İşleme**: Türlendirilmiş özel durumlarla kapsamlı hata yönetimi
- **Kaynak Yönetimi**: Uygun kaynakları serbest bırakma kalıpları ve bellek yönetimi
- **Performans İzleme**: Yerleşik ölçümler ve performans sayaçları
- **Yapılandırma Yönetimi**: Doğrulamalı, tür güvenli yapılandırma

## 🔧 Teknik Mimari

### Temel .NET Araç Bileşenleri

- **Microsoft.Extensions.AI**: Birleşik araç soyutlama katmanı
- **Microsoft.Agents.AI**: Kurumsal düzeyde araç düzenleme
- **Microsoft Foundry (Responses API)**: Bağlantı havuzlamasıyla yüksek performanslı API istemcisi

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

- **Girdi Doğrulama**: Veri ek açıklamalarıyla güçlü tür sistemi
- **Dönüştürme İşlemleri**: Tür güvenli veri dönüştürme ve biçimlendirme
- **İş Mantığı**: Etki alanına özgü hesaplama ve analiz araçları
- **Çıktı Biçimlendirme**: Yapılandırılmış yanıt oluşturma

### 2. **Tümleştirme Araçları** 

- **API Bağlayıcıları**: HttpClient ile RESTful hizmet tümleştirmesi
- **Veritabanı Araçları**: Veri erişimi için Entity Framework tümleştirmesi
- **Dosya İşlemleri**: Doğrulamayla güvenli dosya sistemi işlemleri
- **Dış Hizmetler**: Üçüncü taraf hizmet tümleştirme kalıpları

### 3. **Yardımcı Araçlar**

- **Metin İşleme**: Dize işleme ve biçimlendirme yardımcı programları
- **Tarih/Saat İşlemleri**: Kültüre duyarlı tarih/saat hesaplamaları
- **Matematik Araçları**: Hassas hesaplamalar ve istatistiksel işlemler
- **Doğrulama Araçları**: İş kurallarını doğrulama ve verileri doğrulama

.NET'te güçlü, tür güvenli araç yeteneklerine sahip kurumsal düzeyde aracılar oluşturmaya hazır mısınız? Profesyonel düzeyde çözümler tasarlayalım! 🏢⚡

## 🚀 Başlangıç

Bu örnekteki aracılar süreç içinde çalışır. Model çıkarımı için projenin Responses API'sini çağırırlar; Foundry'de kayıtlı aracı sürümleri değildirler. Sabitlenmiş SDK paketleri, bazı Responses ve araç türlerini deneysel olarak işaretler; örnekler bu tanılamaları açıkça etkinleştirir.

### Ön Koşullar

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Veya dotnet CLI'yi kullanarak:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Kodun tamamı için [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) bölümüne bakın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->