# 🎯 Планиране и дизайнерски шаблони с Azure OpenAI (Responses API) (.NET)

## 📋 Цели за учене

Този бележник демонстрира корпоративни шаблони за планиране и дизайн за изграждане на интелигентни агенти с помощта на Microsoft Agent Framework в .NET с Azure OpenAI (Responses API). Ще научите как да създавате агенти, които могат да разграждат сложни проблеми, да планират многостъпкови решения и да изпълняват сложни работни потоци с корпоративните функции на .NET.

## ⚙️ Предварителни изисквания и настройка

**Среда за разработка:**
- .NET 9.0 SDK или по-нова версия
- Visual Studio 2022 или VS Code с разширение за C#
- Абонамент в Azure с ресурс Azure OpenAI и внедрена моделна инстанция
- Azure CLI — влезте с `az login`

**Необходими зависимости:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Конфигурация на средата (.env файл):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Стартиране на кода

Този урок включва имплементация на .NET еднофайлово приложение. За да го стартирате:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Или използвайте командата dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Имплементация на кода

Пълната имплементация е налична в `07-dotnet-agent-framework.cs`, която демонстрира:

- Зареждане на конфигурация на средата с DotNetEnv
- Настройване на Azure OpenAI клиента и създаване на AI агент с `GetChatClient().AsAIAgent()`
- Дефиниране на структурирани модели на данни (Plan и TravelPlan) с JSON сериализация
- Създаване на AI агент със структурирани изходни данни с използване на JSON схема
- Изпълнение на заявки за планиране с типово безопасни отговори

## Основни понятия

### Структурирано планиране с типово безопасни модели

Агентът използва C# класове, за да дефинира структурата на изходните данни на планирането:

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

### JSON схема за структурирани изходи

Агентът е конфигуриран да връща отговори, съвпадащи със схемата TravelPlan:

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

### Инструкции за планировчика

Планировчикът получава своите маршрутизиращи инструкции чрез `ChatOptions.Instructions` и ги използва за задаване на подзадачи на изброените по-долу агенти.

- FlightBooking: За резервация на полети и предоставяне на информация за полети
- HotelBooking: За резервация на хотели и предоставяне на хотелска информация
- CarRental: За резервация на автомобили и предоставяне на информация за коли под наем
- ActivitiesBooking: За резервация на активности и предоставяне на информация за активности
- DestinationInfo: За предоставяне на информация за дестинации
- DefaultAgent: За обработка на общи заявки

## Очакван изход

Когато стартирате агента с заявка за планиране на пътуване, той ще анализира заявката и ще генерира структуриран план с подходящо разпределение на задачи към специализирани агенти, форматиран като JSON, съответстващ на схемата TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->