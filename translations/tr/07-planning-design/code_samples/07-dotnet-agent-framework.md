# 🎯 Microsoft Foundry ile Planlama ve Tasarım Örüntüleri (Responses API) (.NET)

## 📋 Öğrenme Hedefleri

Bu not defteri, Microsoft Foundry ile .NET'te Microsoft Agent Framework'ü kullanarak akıllı aracılar oluşturmak için kurumsal düzeyde planlama ve tasarım örüntülerini gösterir (Responses API). Karmaşık problemleri parçalara ayırabilen, çok adımlı çözümler planlayabilen ve .NET'in kurumsal özellikleriyle gelişmiş iş akışları yürütebilen aracılar oluşturmayı öğreneceksiniz.

## ⚙️ Ön Koşullar ve Kurulum

Bu örnekteki aracılar işlem içinde çalışır. Model çıkarımı için projenin Responses API'sini çağırırlar; Foundry'de kayıtlı aracı sürümleri değildirler. Sabitlenmiş SDK paketlerindeki bazı Responses ve araç türleri deneyseldir; örneklerde bu tanılama iletileri için açıkça izin verilir.

**Geliştirme Ortamı:**
- .NET 10 SDK veya üzeri
- .NET 10 desteğiyle Visual Studio veya C# uzantısı yüklü VS Code
- Microsoft Foundry projesi ve Responses destekleyen bir model dağıtımı içeren bir Azure aboneliği
- Azure CLI — şu komutla oturum açın `az login`

**Gerekli Bağımlılıklar:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Ortam Yapılandırması (.env dosyası):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodu Çalıştırma

Bu ders, .NET Tek Dosyalı Uygulama uygulamasını içerir. Çalıştırmak için:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Veya dotnet run komutunu kullanın:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Kod Uygulaması

Eksiksiz uygulama şu dosyada bulunur: `07-dotnet-agent-framework.cs`, burada aşağıdakiler gösterilir:

- DotNetEnv ile ortam yapılandırmasını yükleme
- Microsoft Foundry istemcisini yapılandırma ve şu yöntemi kullanarak bir yapay zekâ aracısı oluşturma: `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Yapılandırılmış veri modelleri tanımlama (Plan ve TravelPlan) JSON serileştirmesiyle
- JSON şeması kullanarak yapılandırılmış çıktı üreten bir yapay zekâ aracısı oluşturma
- Tür güvenli yanıtlarla planlama isteklerini yürütme

## Temel Kavramlar

### Tür Güvenli Modellerle Yapılandırılmış Planlama

Aracı C# sınıflarını kullanarak planlama çıktılarının yapısını tanımlar:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### Yapılandırılmış Çıktılar için JSON Şeması

Aracı, TravelPlan şemasıyla eşleşen yanıtlar döndürecek şekilde yapılandırılır:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Planlama Aracısı Talimatları

Planlayıcı, yönlendirme talimatlarını şu yolla alır: `ChatOptions.Instructions` ve alt görevleri aşağıda listelenen aracılara atamak için bunu kullanır.

- FlightBooking: Uçuş rezervasyonu yapmak ve uçuş bilgileri sağlamak için
- HotelBooking: Otel rezervasyonu yapmak ve otel bilgileri sağlamak için
- CarRental: Araç rezervasyonu yapmak ve araç kiralama bilgileri sağlamak için
- ActivitiesBooking: Etkinlik rezervasyonu yapmak ve etkinlik bilgileri sağlamak için
- DestinationInfo: Destinasyonlar hakkında bilgi sağlamak için
- DefaultAgent: Genel istekleri işlemek için

## Beklenen Çıktı

Aracıyı bir seyahat planlama isteğiyle çalıştırdığınızda, isteği analiz eder ve TravelPlan şemasına uygun JSON biçiminde, uygun görev atamalarını uzmanlaşmış aracılara yönlendiren yapılandırılmış bir plan oluşturur.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->