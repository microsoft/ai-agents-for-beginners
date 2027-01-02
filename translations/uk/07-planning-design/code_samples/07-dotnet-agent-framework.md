# 🎯 Шаблони планування та проєктування з Microsoft Foundry (Responses API) (.NET)

## 📋 Навчальні цілі

У цьому ноутбуці демонструються шаблони планування та проєктування корпоративного рівня для створення інтелектуальних агентів за допомогою Microsoft Agent Framework у .NET із Microsoft Foundry (Responses API). Ви навчитеся створювати агентів, які можуть розбивати складні проблеми на частини, планувати багатокрокові рішення та виконувати складні робочі процеси з використанням корпоративних можливостей .NET.

## ⚙️ Попередні вимоги та налаштування

Агенти в цьому прикладі працюють у процесі. Вони звертаються до Responses API проєкту для виведення результатів моделі; це не зареєстровані версії агентів у Foundry. У закріплених пакетах SDK деякі типи Responses і засобів є експериментальними; у прикладах відповідні діагностичні повідомлення вимкнено явно.

**Середовище розробки:**
- Пакет SDK .NET 10 або новішої версії
- Visual Studio з підтримкою .NET 10 або VS Code із розширенням C# розширення
- Підписка Azure із проєктом Microsoft Foundry та розгортанням моделі, сумісної з Responses
- Azure CLI — увійдіть за допомогою `az login`

**Необхідні залежності:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Налаштування середовища (файл .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Запуск коду

Цей урок містить реалізацію .NET Single File App. Щоб запустити її:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Або скористайтеся командою dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Реалізація коду

Повна реалізація доступна у `07-dotnet-agent-framework.cs`, де демонструється:

- Завантаження конфігурації середовища за допомогою DotNetEnv
- Налаштування клієнта Microsoft Foundry та створення агента ШІ з використанням `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Визначення моделей структурованих даних (Plan і TravelPlan) із серіалізацією JSON
- Створення агента ШІ зі структурованим виводом за допомогою схеми JSON
- Виконання запитів на планування з типобезпечними відповідями

## Основні поняття

### Структуроване планування з типобезпечними моделями

Агент використовує C# класи для визначення структури результатів планування:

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

### Схема JSON для структурованих результатів

Агент налаштовано так, щоб повертати відповіді, які відповідають схемі TravelPlan:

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

### Інструкції для агента планування

Планувальник отримує інструкції щодо маршрутизації через `ChatOptions.Instructions` і використовує їх, щоб розподіляти підзавдання між наведеними нижче агентами.

- FlightBooking: для бронювання авіаквитків і надання інформації про рейси
- HotelBooking: для бронювання готелів і надання інформації про готелі
- CarRental: для оренди автомобілів і надання інформації про прокат авто
- ActivitiesBooking: для бронювання заходів і надання інформації про них
- DestinationInfo: для надання інформації про місця призначення
- DefaultAgent: для обробки загальних запитів

## Очікуваний результат

Коли ви запустите агента із запитом на планування подорожі, він проаналізує запит і створить структурований план із відповідними завданнями для спеціалізованих агентів, відформатований як JSON відповідно до схеми TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->