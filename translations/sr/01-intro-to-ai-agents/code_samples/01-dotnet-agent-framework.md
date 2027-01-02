# 🌍 AI туристички агент са Microsoft Agent Framework (.NET)

## 📋 Преглед сценарија

Овај пример показује како да направите интелигентног агента за планирање путовања користећи Microsoft Agent Framework за .NET. Агент може аутоматски да генерише персонализоване планове једнодневних излета на насумично изабране дестинације широм света.

### Кључне могућности:

- 🎲 **Насумичан избор дестинације**: Користи прилагођени алат за избор места за одмор
- 🗺️ **Интелигентно планирање путовања**: Прави детаљне планове путовања за сваки дан
- 🔄 **Стримовање у реалном времену**: Подржава тренутне одговоре и одговоре који се стримују
- 🛠️ **Интеграција прилагођених алата**: Показује како да проширите могућности агента

## 🔧 Техничка архитектура

### Основне технологије

- **Microsoft Agent Framework**: Најновија .NET имплементација за развој AI агената
- **Microsoft Foundry (Responses API)**: Користи Microsoft Foundry Responses API за извођење модела
- **Azure Identity**: Безбедно пријављивање помоћу `AzureCliCredential` (`az login`)
- **Безбедна конфигурација**: Управљање крајњим тачкама на основу окружења

### Кључне компоненте

1. **AIAgent**: Главни оркестратор агента који управља током разговора
2. **Прилагођени алати**: `GetRandomDestination()` функција доступна агенту
3. **Responses клијент**: Интерфејс за разговор заснован на Microsoft Foundry Responses
4. **Подршка за стримовање**: Могућност генерисања одговора у реалном времену

### Образац интеграције

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Почетак рада

Агенти у овом узорку раде унутар процеса. За извођење модела позивају API за Responses у оквиру пројекта; нису регистроване верзије агената у Foundry-ју. Верзије SDK пакета су фиксиране, а неки типови за Responses и алате су означени као експериментални; примери изричито укључују те дијагностичке поруке.

### Предуслови

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) или новији
- Потребна је [претплата за Azure](https://azure.microsoft.com/free/) са пројектом у Microsoft Foundry-ју и применом модела који подржава Responses
- Користите [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — пријавите се помоћу `az login`

### Обавезне променљиве окружења

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Пример кода

Да бисте покренули пример кода,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Или преко dotnet CLI-ја:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Погледајте [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) комплетан код.

## 🎓 Кључне поуке

1. **Архитектура агента**: Microsoft Agent Framework омогућава јасан приступ са провером типова за прављење AI агената у .NET-у
2. **Интеграција алата**: Функције означене помоћу `[Description]` атрибута постају доступне алатке за агента
3. **Управљање конфигурацијом**: Променљиве окружења и безбедно руковање акредитивима прате најбоље .NET праксе
4. **Microsoft Foundry Responses API**: Агент користи Microsoft Foundry Responses API преко SDK-а Azure.AI.Projects

## 🔗 Додатни ресурси

- [Документација за Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-ови](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET апликације у једној датотеци](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->