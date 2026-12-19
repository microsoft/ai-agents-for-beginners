# 🤝 Kurumsal Çoklu Temsilci İş Akışı Sistemleri (.NET)

## 📋 Öğrenme Hedefleri

Bu not defteri, Microsoft Foundry ile Microsoft Agent Framework'ü kullanarak .NET'te gelişmiş kurumsal düzeyde çoklu temsilci sistemlerinin nasıl oluşturulacağını gösterir (Responses API). Yapılandırılmış iş akışları aracılığıyla birlikte çalışan birden fazla uzmanlaşmış temsilciyi düzenlemeyi ve üretime hazır çözümler için .NET'in kurumsal özelliklerinden yararlanmayı öğreneceksiniz.

**Oluşturacağınız Kurumsal Çoklu Temsilci Yetenekleri:**
- 👥 **Temsilci İş Birliği**: Derleme zamanında doğrulamayla tür güvenli temsilci koordinasyonu
- 🔄 **İş Akışı Düzenleme**: .NET'in eşzamansız kalıplarıyla bildirim temelli iş akışı tanımı
- 🎭 **Rol Uzmanlığı**: Güçlü tür denetimine sahip temsilci kişilikleri ve uzmanlık alanları
- 🏢 **Kurumsal Entegrasyon**: İzleme ve hata işlemeyi içeren, üretime hazır kalıplar

## ⚙️ Ön Koşullar ve Kurulum

Bu örnekteki temsilciler işlem içinde çalışır. Model çıkarımı için projenin Responses API'sini çağırırlar; Foundry'de kayıtlı temsilci sürümleri değildirler. Sabitlenmiş SDK paketleri bazı Responses ve araç türlerini deneysel olarak işaretler; örnekler bu tanılara açıkça izin verir.

**Geliştirme Ortamı:**
- .NET 10 SDK veya üzeri
- .NET 10 desteğine sahip Visual Studio veya C ile VS Code# uzantısı
- Responses destekleyen bir model dağıtımına sahip Microsoft Foundry projesi; şu hesapla oturum açın: `az login`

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

Bu dersin eksiksiz çalışan kodu, eşlik eden C# dosyası: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

## Bu Örnek Neleri Gösteriyor?

Bu çoklu temsilci iş akışı sistemi, iki uzmanlaşmış temsilciyle bir otel seyahat önerisi hizmeti oluşturur:

1. **Ön Büro Temsilcisi**: Etkinlik ve konum önerileri sunan bir seyahat temsilcisi
2. **Konsiyerj Temsilcisi**: Önerileri gözden geçirerek özgün ve turistlere yönelik olmayan deneyimler sunulmasını sağlar

Temsilciler, aşağıdaki iş akışında birlikte çalışır:
- Ön Büro temsilcisi ilk seyahat isteğini alır
- Konsiyerj temsilcisi öneriyi gözden geçirir ve iyileştirir
- İş akışı yanıtları gerçek zamanlı olarak akış biçiminde sunar

## Temel Kavramlar

### Temsilci Koordinasyonu
Örnek, derleme zamanı doğrulamasıyla Microsoft Agent Framework kullanılarak tür güvenli temsilci koordinasyonunu gösterir.

### İş Akışı Düzenleme
Birden fazla temsilciyi işlem hattında birbirine bağlamak için .NET'in eşzamansız kalıplarıyla bildirim temelli iş akışı tanımını kullanır.

### Yanıt Akışı
Eşzamansız numaralandırıcılar ve olay güdümlü mimari kullanarak temsilci yanıtlarının gerçek zamanlı akışını uygular.

### Kurumsal Entegrasyon
Aşağıdakiler dâhil üretime hazır kalıpları gösterir:
- Ortam değişkeni yapılandırması
- Güvenli kimlik bilgisi yönetimi
- Hata işleme
- Eşzamansız olay işleme

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->