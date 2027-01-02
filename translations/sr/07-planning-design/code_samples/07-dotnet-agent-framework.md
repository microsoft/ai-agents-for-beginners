# 🎯 Планирање и обрасци дизајна уз Microsoft Foundry (Responses API) (.NET)

## 📋 Циљеви учења

Ова бележница приказује обрасце планирања и дизајна на нивоу предузећа за изградњу интелигентних агената помоћу Microsoft Agent Framework-а у .NET-у са Microsoft Foundry-јем (Responses API). Научићете како да креирате агенте који могу да разложе сложене проблеме, планирају решења у више корака и извршавају софистициране токове рада помоћу могућности .NET-а за предузећа.

## ⚙️ Предуслови и подешавање

Агенти у овом примеру покрећу се у оквиру процеса. Позивају Responses API пројекта ради закључивања модела; нису регистроване верзије агената у Foundry-ју. Закачени SDK пакети означавају неке типове Responses и алата као експерименталне; примери изричито укључују те дијагностичке поруке.

**Развојно окружење:**
- .NET 10 SDK или новији
- Visual Studio са подршком за .NET 10 или VS Code са C# екстензијом
- Azure претплата са Microsoft Foundry пројектом и применом модела који подржава Responses
- Azure CLI — пријавите се помоћу `az login`

**Обавезне зависности:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Конфигурација окружења (датотека .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Покретање кода

Ова лекција обухвата имплементацију .NET Single File App-а. Да бисте је покренули:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Или користите команду dotnet run:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Имплементација кода

Целокупна имплементација је доступна у `07-dotnet-agent-framework.cs`, где су приказани:

- Учитавање конфигурације окружења помоћу DotNetEnv
- Конфигурисање Microsoft Foundry клијента и креирање AI агента помоћу `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Дефинисање структурираних модела података (Plan и TravelPlan) уз JSON серијализацију
- Креирање AI агента са структурираним излазом помоћу JSON шеме
- Извршавање захтева за планирање уз типски безбедне одговоре

## Кључни концепти

### Структурирано планирање помоћу типски безбедних модела

Агент користи C# # класе за дефинисање структуре излаза планирања:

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

### JSON шема за структуриране излазе

Агент је конфигурисан тако да враћа одговоре који одговарају шеми TravelPlan:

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

### Упутства за агента за планирање

Планер добија упутства за усмеравање путем `ChatOptions.Instructions` и користи их за доделу подзадатака доленаведеним агентима.

- FlightBooking: за резервацију летова и пружање информација о летовима
- HotelBooking: за резервацију хотела и пружање информација о хотелима
- CarRental: за изнајмљивање аутомобила и пружање информација о изнајмљивању аутомобила
- ActivitiesBooking: за резервацију активности и пружање информација о активностима
- DestinationInfo: за пружање информација о дестинацијама
- DefaultAgent: за обраду општих захтева

## Очекивани излаз

Када покренете агента са захтевом за планирање путовања, он ће анализирати захтев и генерисати структурирани план са одговарајућим задацима додељеним специјализованим агентима, форматиран као JSON у складу са шемом TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->