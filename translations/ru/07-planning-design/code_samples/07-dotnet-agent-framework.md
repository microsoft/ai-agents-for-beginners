# 🎯 Шаблоны планирования и проектирования с Microsoft Foundry (Responses API) (.NET)

## 📋 Цели обучения

В этой записной книжке демонстрируются шаблоны планирования и проектирования корпоративного уровня для создания интеллектуальных агентов с использованием Microsoft Agent Framework в .NET и Microsoft Foundry (Responses API). Вы научитесь создавать агентов, способных разбивать сложные задачи на части, планировать многоэтапные решения и выполнять сложные рабочие процессы с корпоративными возможностями .NET.

## ⚙️ Предварительные требования и настройка

Агенты в этом примере работают внутри процесса. Они вызывают Responses API проекта для получения выводов модели; это не зарегистрированные версии агентов в Foundry. В закреплённых версиях пакетов SDK некоторые типы Responses и инструментов помечены как экспериментальные; в примерах для этих диагностических сообщений явно включена соответствующая настройка.

**Среда разработки:**
- .NET 10 SDK или более поздняя версия
- Visual Studio с поддержкой .NET 10 или VS Code с расширением C#
- Подписка Azure с проектом Microsoft Foundry и развёртыванием модели, поддерживающей Responses API
- Azure CLI — выполните вход с помощью `az login`

**Необходимые зависимости:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Настройка окружения (файл .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Запуск кода

В этом уроке представлена реализация в виде одnofайлового приложения .NET. Чтобы запустить её:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Или воспользуйтесь командой dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Реализация кода

Полная реализация доступна в `07-dotnet-agent-framework.cs` и демонстрирует:

- Загрузку конфигурации окружения с помощью DotNetEnv
- Настройку клиента Microsoft Foundry и создание агента ИИ с помощью `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Определение структурированных моделей данных (Plan и TravelPlan) с сериализацией JSON
- Создание агента ИИ со структурированным выводом с использованием схемы JSON
- Выполнение запросов на планирование с типобезопасными ответами

## Основные понятия

### Структурированное планирование с типобезопасными моделями

Агент использует классы C# для определения структуры результатов планирования:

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

### Схема JSON для структурированных результатов

Агент настроен на возврат ответов, соответствующих схеме TravelPlan:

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

### Инструкции для агента-планировщика

Планировщик получает инструкции по маршрутизации через `ChatOptions.Instructions` и использует их, чтобы назначать подзадачи перечисленным ниже агентам.

- FlightBooking: для бронирования авиабилетов и предоставления информации о рейсах
- HotelBooking: для бронирования отелей и предоставления информации об отелях
- CarRental: для бронирования автомобилей и предоставления информации об аренде автомобилей
- ActivitiesBooking: для бронирования мероприятий и предоставления информации о мероприятиях
- DestinationInfo: для предоставления информации о направлениях
- DefaultAgent: для обработки общих запросов

## Ожидаемый результат

При запуске агента с запросом на планирование путешествия он проанализирует запрос и сформирует структурированный план с подходящими назначениями задач специализированным агентам в формате JSON, соответствующем схеме TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->