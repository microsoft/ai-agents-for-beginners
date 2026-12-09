# 🤝 Kurumsal Çoklu Aracı İş Akışı Sistemleri (.NET)

## 📋 Öğrenme Hedefleri

Bu not defteri, Microsoft Foundry (Responses API) ile .NET'te Microsoft Agent Framework'ü kullanarak gelişmiş, kurumsal düzeyde çoklu aracı sistemlerinin nasıl oluşturulacağını gösterir. Birlikte çalışan birden fazla uzmanlaşmış aracıyı yapılandırılmış iş akışları aracılığıyla düzenlemeyi ve üretime hazır çözümler için .NET'in kurumsal özelliklerinden yararlanmayı öğreneceksiniz.

**Oluşturacağınız Kurumsal Çoklu Aracı Yetenekleri:**
- 👥 **Aracı İş Birliği**: Derleme zamanı doğrulamasıyla tür güvenli aracı koordinasyonu
- 🔄 **İş Akışı Düzenleme**: .NET'in eşzamansız kalıplarıyla bildirim temelli iş akışı tanımı
- 🎭 **Rol Uzmanlaşması**: Kesin türlendirilmiş aracı kişilikleri ve uzmanlık alanları
- 🏢 **Kurumsal Entegrasyon**: İzleme ve hata işleme içeren, üretime hazır kalıplar

## ⚙️ Ön Koşullar ve Kurulum

Bu örnekteki aracılar aynı işlem içinde çalışır. Model çıkarımı için proje Responses API'sini çağırırlar; Foundry'de kayıtlı aracı sürümleri değildirler. Sabitlenmiş SDK paketlerindeki bazı Responses ve araç türleri deneysel olarak işaretlenmiştir; örnekler bu tanılama uyarılarını açıkça etkinleştirir.

**Geliştirme Ortamı:**
- .NET 10 SDK veya üzeri
- .NET 10 desteğine sahip Visual Studio veya C# uzantılı VS Code
- Responses destekleyen bir model dağıtımına sahip Microsoft Foundry projesi; `az login` ile oturum açın

**Gerekli NuGet Paketleri:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ortam yapılandırması** (kabuk değişkenleri veya izlenmeyen bir `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kod Örneği

Bu dersin eksiksiz çalışan kodu, beraberindeki C# dosyasında mevcuttur: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Örneği çalıştırmak için:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Ya da .NET CLI kullanarak:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Bu Örneğin Gösterdikleri

Bu çoklu aracı iş akışı sistemi, iki uzmanlaşmış aracıyla bir otel seyahat öneri hizmeti oluşturur:

1. **FrontDesk Aracısı**: Etkinlik ve konum önerileri sunan bir seyahat aracısı
2. **Concierge Aracısı**: Önerileri otantik ve turist tuzağı olmayan deneyimler sunduklarından emin olmak için gözden geçirir

Aracılar, aşağıdaki iş akışında birlikte çalışır:
- FrontDesk aracısı ilk seyahat isteğini alır
- Concierge aracısı öneriyi gözden geçirip iyileştirir
- İş akışı yanıtları gerçek zamanlı olarak akış biçiminde sunar

## Temel Kavramlar

### Aracı Koordinasyonu
Örnek, derleme zamanı doğrulamasıyla Microsoft Agent Framework kullanarak tür güvenli aracı koordinasyonunu gösterir.

### İş Akışı Düzenleme
Birden fazla aracıyı bir işlem hattında birbirine bağlamak için .NET'in eşzamansız kalıplarıyla bildirim temelli iş akışı tanımını kullanır.

### Akış Yanıtları
Eşzamansız numaralandırılabilirler ve olay odaklı mimari kullanarak aracı yanıtlarının gerçek zamanlı akışını uygular.

### Kurumsal Entegrasyon
Aşağıdakiler de dahil olmak üzere üretime hazır kalıpları gösterir:
- Ortam değişkeni yapılandırması
- Güvenli kimlik bilgisi yönetimi
- Hata işleme
- Eşzamansız olay işleme

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->