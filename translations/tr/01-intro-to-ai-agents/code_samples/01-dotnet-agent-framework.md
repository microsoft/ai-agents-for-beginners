# 🌍 Microsoft Agent Framework ile Yapay Zekâ Seyahat Ajanı (.NET)

## 📋 Senaryoya Genel Bakış

Bu örnek, .NET için Microsoft Agent Framework'ü kullanarak akıllı bir seyahat planlama ajanının nasıl oluşturulacağını gösterir. Ajan, dünyanın dört bir yanındaki rastgele destinasyonlar için kişiselleştirilmiş günübirlik gezi programlarını otomatik olarak oluşturabilir.

### Temel Yetenekler:

- 🎲 **Rastgele Destinasyon Seçimi**: Tatil yerlerini seçmek için özel bir araç kullanır
- 🗺️ **Akıllı Gezi Planlama**: Gün gün ayrıntılı gezi programları oluşturur
- 🔄 **Gerçek Zamanlı Akış**: Hem anında hem de akış yanıtlarını destekler
- 🛠️ **Özel Araç Tümleştirmesi**: Ajanın yeteneklerinin nasıl genişletileceğini gösterir

## 🔧 Teknik Mimari

### Temel Teknolojiler

- **Microsoft Agent Framework**: Yapay zekâ ajanı geliştirme için en yeni .NET uygulaması
- **Microsoft Foundry (Responses API)**: Model çıkarımı için Microsoft Foundry Responses API'yi kullanır
- **Azure Identity**: Güvenli oturum açma yöntemi: `AzureCliCredential` (`az login`)
- **Güvenli Yapılandırma**: Ortam tabanlı uç nokta yönetimi

### Temel Bileşenler

1. **AIAgent**: Konuşma akışını yöneten ana ajan düzenleyicisi
2. **Özel Araçlar**: `GetRandomDestination()` ajanın kullanımına sunulan function
3. **Responses İstemcisi**: Microsoft Foundry Responses tabanlı konuşma arabirimi
4. **Akış Desteği**: Gerçek zamanlı yanıt oluşturma özellikleri

### Tümleştirme Deseni

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Başlarken

Bu örnekteki ajanlar işlem içinde çalışır. Model çıkarımı için projenin Responses API'sini çağırırlar; Foundry'de kayıtlı ajan sürümleri değildirler. Sabitlenmiş SDK paketlerindeki bazı Responses ve araç türleri deneyseldir; örnekler bu tanılamalara açıkça izin verir.

### Önkoşullar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) veya üzeri
- Bir [Azure aboneliği](https://azure.microsoft.com/free/) Microsoft Foundry projesi ve Responses destekleyen bir model dağıtımı içeren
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

Kod örneğini çalıştırmak için

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Veya dotnet CLI kullanarak:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Tam kod için [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) dosyasına bakın.

## 🎓 Önemli Çıkarımlar

1. **Ajan Mimarisi**: Microsoft Agent Framework, .NET'te yapay zekâ ajanları oluşturmak için temiz ve tür güvenli bir yaklaşım sunar
2. **Araç Tümleştirmesi**: Şu özniteliklerle işaretlenmiş işlevler `[Description]` ajanın kullanabileceği araçlara dönüşür
3. **Yapılandırma Yönetimi**: Ortam değişkenleri ve güvenli kimlik bilgisi yönetimi, .NET en iyi uygulamalarına uygundur
4. **Microsoft Foundry Responses API**: Ajan, Azure.AI.Projects SDK aracılığıyla Microsoft Foundry Responses API'sini kullanır

## 🔗 Ek Kaynaklar

- [Microsoft Agent Framework Belgeleri](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK'ları](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Tek Dosyalı Uygulamalar](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->