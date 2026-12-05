# 🎯 Azure OpenAI (Responses API) ile Planlama ve Tasarım Desenleri (.NET)

## 📋 Öğrenme Hedefleri

Bu not defteri, Azure OpenAI (Responses API) ile .NET'te Microsoft Agent Framework kullanarak akıllı ajanlar oluşturmak için kurumsal düzeyde planlama ve tasarım desenlerini göstermektedir. Karmaşık sorunları parçalara ayırabilen, çok adımlı çözümler planlayabilen ve .NET'in kurumsal özellikleriyle gelişmiş iş akışlarını yürütebilen ajanlar oluşturmayı öğreneceksiniz.

## ⚙️ Önkoşullar ve Kurulum

**Geliştirme Ortamı:**
- .NET 9.0 SDK veya üzeri
- Visual Studio 2022 veya C# uzantılı VS Code
- Azure OpenAI kaynağı ve model dağıtımı olan bir Azure aboneliği
- Azure CLI — `az login` ile oturum açın

**Gerekli Bağımlılıklar:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Ortam Yapılandırması (.env dosyası):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Kodu Çalıştırmak

Bu derste bir .NET Tek Dosya Uygulaması uygulaması bulunmaktadır. Çalıştırmak için:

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

Tam uygulama `07-dotnet-agent-framework.cs` içinde mevcuttur ve şunları göstermektedir:

- DotNetEnv ile ortam yapılandırmasının yüklenmesi
- Azure OpenAI istemcisi yapılandırılması ve `GetChatClient().AsAIAgent()` kullanarak bir AI ajanı oluşturulması
- JSON serileştirmesi ile yapılandırılmış veri modellerinin (Plan ve TravelPlan) tanımlanması
- JSON şeması kullanarak yapılandırılmış çıktı veren bir AI ajanı oluşturulması
- Tür güvenli yanıtlarla planlama isteklerinin yürütülmesi

## Temel Kavramlar

### Tür Güvenli Modellerle Yapılandırılmış Planlama

Ajan, planlama çıktılarının yapısını tanımlamak için C# sınıflarını kullanır:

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

Ajan, TravelPlan şemasına uygun yanıtlar döndürmek üzere yapılandırılmıştır:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Planlama Ajanı Talimatları

Planlayıcı, rota talimatlarını `ChatOptions.Instructions` üzerinden alır ve bunları aşağıda listelenen ajanalara alt görevler atamak için kullanır.

- FlightBooking: Uçuş rezervasyonları ve uçuş bilgileri sağlamak için
- HotelBooking: Otel rezervasyonları ve otel bilgileri sağlamak için
- CarRental: Araç kiralama rezervasyonları ve araç kiralama bilgileri sağlamak için
- ActivitiesBooking: Aktiviteler için rezervasyon ve bilgi sağlamak için
- DestinationInfo: Destinasyonlar hakkında bilgi sağlamak için
- DefaultAgent: Genel istekleri işlemek için

## Beklenen Çıktı

Ajanı bir seyahat planlama talebiyle çalıştırdığınızda, isteği analiz edecek ve TravelPlan şemasına uygun JSON formatında, uzman ajanlara uygun görev atamaları içeren yapılandırılmış bir plan oluşturacaktır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->