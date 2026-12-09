# 🔍 Microsoft Agent Framework'ü Keşfetme - Temel Aracı (.NET)

## 📋 Öğrenme Hedefleri

Bu örnek, .NET'te temel bir aracı uygulaması aracılığıyla Microsoft Agent Framework'ün temel kavramlarını keşfeder. Temel aracı kalıplarını öğrenecek ve C# ile .NET ekosistemini kullanarak akıllı aracıların perde arkasında nasıl çalıştığını anlayacaksınız.

### Keşfedecekleriniz

- 🏗️ **Aracı Mimarisi**: .NET'teki yapay zekâ aracıların temel yapısını anlama
- 🛠️ **Araç Entegrasyonu**: Aracıların yeteneklerini genişletmek için harici işlevleri nasıl kullandığı  
- 💬 **Konuşma Akışı**: Oturum yönetimiyle çok turlu konuşmaları ve bağlamı yönetme
- 🔧 **Yapılandırma Kalıpları**: .NET'te aracı kurulumu ve yönetimi için en iyi uygulamalar

## 🎯 Ele Alınan Temel Kavramlar

### Aracı Çerçevesi İlkeleri

- **Özerklik**: Aracıların .NET AI soyutlamalarını kullanarak bağımsız kararları nasıl aldıkları
- **Tepkisellik**: Ortam değişikliklerine ve kullanıcı girdilerine yanıt verme
- **Proaktiflik**: Hedeflere ve bağlama göre inisiyatif alma
- **Sosyal Yetenek**: Aracı oturumları aracılığıyla doğal dille etkileşim kurma

### Teknik Bileşenler

- **AIAgent**: Temel aracı orkestrasyonu ve konuşma yönetimi (.NET)
- **Araç İşlevleri**: C# yöntemleri ve öznitelikleriyle aracı yeteneklerini genişletme
- **Microsoft Foundry Entegrasyonu**: Microsoft Foundry Responses API aracılığıyla dil modellerinden yararlanma
- **Güvenli Yapılandırma**: Ortam tabanlı uç nokta yönetimi

## 🔧 Teknik Yığın

### Temel Teknolojiler

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) entegrasyonu
- Azure.AI.Projects istemci kalıpları
- İşlem ortamından ortam tabanlı yapılandırma

### Aracı Yetenekleri

- Doğal dili anlama ve üretme
- C# öznitelikleriyle işlev çağırma ve araç kullanımı
- Konuşma oturumlarıyla bağlamı dikkate alan yanıtlar
- Bağımlılık ekleme kalıplarıyla genişletilebilir mimari

## 📚 Çerçeve Karşılaştırması

Bu örnek, Microsoft Agent Framework yaklaşımını diğer aracı çerçeveleriyle karşılaştırmalı olarak gösterir:

| Özellik | Microsoft Agent Framework | Diğer Çerçeveler |
|---------|-------------------------|------------------|
| **Entegrasyon** | Yerel Microsoft ekosistemi | Değişken uyumluluk |
| **Basitlik** | Sade, sezgisel API | Genellikle karmaşık kurulum |
| **Genişletilebilirlik** | Kolay araç entegrasyonu | Çerçeveye bağlı |
| **Kurumsal Kullanıma Hazır** | Üretim için tasarlandı | Çerçeveye göre değişir |

## 🚀 Başlarken

Bu örnekteki aracılar işlem içinde çalışır. Model çıkarımı için proje Responses API'sini çağırırlar; Foundry'de kayıtlı aracı sürümleri değildirler. Sabitlenmiş SDK paketleri, bazı Responses ve araç türlerini deneysel olarak işaretler; örnekler bu tanılama bildirimlerine açıkça izin verir.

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Veya dotnet CLI kullanarak:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Kodun tamamı için [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) sayfasına bakın.

## 🎓 Temel Çıkarımlar

1. **Aracı Mimarisi**: Microsoft Agent Framework, .NET'te yapay zekâ aracıları oluşturmak için temiz ve tür güvenli bir yaklaşım sunar
2. **Araç Entegrasyonu**: `[Description]` öznitelikleriyle işaretlenmiş işlevler, aracı için kullanılabilir araçlara dönüşür
3. **Konuşma Bağlamı**: Oturum yönetimi, bağlamın bütünüyle farkında olan çok turlu konuşmalar sağlar
4. **Yapılandırma Yönetimi**: Ortam değişkenleri ve güvenli kimlik bilgisi yönetimi, .NET en iyi uygulamalarını izler
5. **Microsoft Foundry Responses API**: Aracı, Azure.AI.Projects SDK'sı aracılığıyla Microsoft Foundry Responses API'sini kullanır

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