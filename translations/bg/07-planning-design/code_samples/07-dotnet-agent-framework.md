# 🎯 Планиране и шаблони за проектиране с Microsoft Foundry (Responses API) (.NET)

## 📋 Цели на обучението

Този бележник демонстрира шаблони за планиране и проектиране от корпоративен клас за създаване на интелигентни агенти с помощта на Microsoft Agent Framework в .NET с Microsoft Foundry (Responses API). Ще научите как да създавате агенти, които могат да разбиват сложни проблеми на части, да планират решения в няколко стъпки и да изпълняват сложни работни потоци с корпоративните функции на .NET.

## ⚙️ Предварителни изисквания и настройка

Агентите в тази примерна реализация се изпълняват в процеса. Те извикват Responses API на проекта за извод от модела; не са регистрирани версии на агенти във Foundry. Фиксираните версии на SDK пакетите отбелязват някои типове Responses и инструменти като експериментални; примерите изрично разрешават тези диагностични съобщения.

**Среда за разработка:**
- .NET 10 SDK или по-нова версия
- Visual Studio с поддръжка за .NET 10 или VS Code с разширението C# разширение
- Абонамент за Azure с проект Microsoft Foundry и внедрен модел, поддържащ Responses
- Azure CLI — влезте с `az login`

**Задължителни зависимости:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Конфигуриране на средата (файл .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Изпълнение на кода

Този урок включва имплементация на .NET Single File App. За да я изпълните:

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

## Реализация на кода

Пълната реализация е налична в `07-dotnet-agent-framework.cs`, където се демонстрират:

- Зареждане на конфигурацията на средата с DotNetEnv
- Конфигуриране на клиента на Microsoft Foundry и създаване на AI агент с помощта на `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Дефиниране на структурирани модели на данни (Plan и TravelPlan) със сериализация в JSON
- Създаване на AI агент със структуриран изход чрез JSON schema
- Изпълнение на заявки за планиране с типобезопасни отговори

## Основни концепции

### Структурирано планиране с типобезопасни модели

Агентът използва C# # класове, за да дефинира структурата на резултатите от планирането:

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

### JSON Schema за структурирани изходни данни

Агентът е конфигуриран да връща отговори, съответстващи на схемата TravelPlan:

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

### Инструкции за агента за планиране

Планировчикът получава инструкциите си за маршрутизиране чрез `ChatOptions.Instructions` и ги използва, за да възлага подзадачи на изброените по-долу агенти.

- FlightBooking: За резервиране на полети и предоставяне на информация за полети
- HotelBooking: За резервиране на хотели и предоставяне на информация за хотели
- CarRental: За резервиране на автомобили и предоставяне на информация за коли под наем
- ActivitiesBooking: За резервиране на дейности и предоставяне на информация за тях
- DestinationInfo: За предоставяне на информация за дестинации
- DefaultAgent: За обработка на общи заявки

## Очакван резултат

Когато изпълните агента със заявка за планиране на пътуване, той ще анализира заявката и ще генерира структуриран план с подходящи задачи, възложени на специализирани агенти, форматиран като JSON и съответстващ на схемата TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->