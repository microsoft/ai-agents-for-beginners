# 🎯 Планування та шаблони проєктування з Azure OpenAI (Responses API) (.NET)

## 📋 Цілі навчання

Цей блокнот демонструє корпоративні шаблони планування та проєктування для створення інтелектуальних агентів за допомогою Microsoft Agent Framework у .NET з Azure OpenAI (Responses API). Ви навчитеся створювати агентів, які можуть розкладати складні проблеми на частини, планувати багатокрокові рішення та виконувати складні робочі процеси з корпоративними функціями .NET.

## ⚙️ Вимоги та налаштування

**Середовище розробки:**
- .NET 9.0 SDK або вище
- Visual Studio 2022 або VS Code з розширенням C#
- Підписка Azure з ресурсом Azure OpenAI та розгортанням моделі
- Azure CLI — увійдіть за допомогою `az login`

**Потрібні залежності:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Конфігурація середовища (.env файл):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## Запуск коду

У цьому уроці реалізовано однорідний додаток .NET Single File App. Щоб запустити його:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Або використовуйте команду dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Реалізація коду

Повна реалізація доступна в `07-dotnet-agent-framework.cs`, яка демонструє:

- Завантаження конфігурації середовища за допомогою DotNetEnv
- Налаштування клієнта Azure OpenAI і створення AI-агента за допомогою `GetChatClient().AsAIAgent()`
- Визначення структурованих моделей даних (Plan та TravelPlan) з JSON-серіалізацією
- Створення AI-агента з структурованим виводом на основі JSON-схеми
- Виконання запитів планування з типобезпечними відповідями

## Ключові поняття

### Структуроване планування з типобезпечними моделями

Агент використовує класи C# для визначення структури вихідних даних планування:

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

### JSON-схема для структурованих результатів

Агент налаштований повертати відповіді, що відповідають схемі TravelPlan:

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

### Інструкції для агента з планування

Планувальник отримує свої маршрутизуючі інструкції через `ChatOptions.Instructions` і використовує їх для призначення підзавдань наступним агентам.

- FlightBooking: для бронювання авіарейсів та надання інформації про рейси
- HotelBooking: для бронювання готелів та надання інформації про готелі
- CarRental: для оренди автомобілів та надання інформації про оренду авто
- ActivitiesBooking: для бронювання активностей та надання інформації про них
- DestinationInfo: для надання інформації про напрямки
- DefaultAgent: для обробки загальних запитів

## Очікуваний результат

Під час запуску агента із запитом на планування подорожі він проаналізує запит і створить структурований план із відповідним призначенням завдань спеціалізованим агентам, відформатований у JSON відповідно до схеми TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->