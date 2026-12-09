# 🌍 AI туристички агент са Microsoft Agent Framework (.NET)

## 📋 Преглед сценарија

Овај пример показује како да направите интелигентног агента за планирање путовања помоћу Microsoft Agent Framework-а за .NET. Агент може аутоматски да генерише персонализоване планове једнодневних излета за насумично одабране дестинације широм света.

### Кључне могућности:

- 🎲 **Избор насумичне дестинације**: Користи прилагођени алат за избор места за одмор
- 🗺️ **Интелигентно планирање путовања**: Прави детаљне планове путовања по данима
- 🔄 **Стримовање у реалном времену**: Подржава и тренутне и стримоване одговоре
- 🛠️ **Интеграција прилагођених алата**: Показује како да проширите могућности агента

## 🔧 Техничка архитектура

### Кључне технологије

- **Microsoft Agent Framework**: Најновија .NET имплементација за развој AI агената
- **Microsoft Foundry (Responses API)**: Користи Microsoft Foundry Responses API за закључивање модела
- **Azure Identity**: Безбедно пријављивање путем `AzureCliCredential` (`az login`)
- **Безбедна конфигурација**: Управљање крајњим тачкама засновано на окружењу

### Кључне компоненте

1. **AIAgent**: Главни оркестратор агента који управља током разговора
2. **Прилагођени алати**: Функција `GetRandomDestination()` доступна агенту
3. **Responses Client**: Интерфејс за разговоре заснован на Microsoft Foundry Responses
4. **Подршка за стримовање**: Могућности генерисања одговора у реалном времену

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

Агенти у овом примеру покрећу се у оквиру процеса. Позивају пројектни Responses API за закључивање модела; они нису регистроване верзије агената у Foundry-ју. Закачени SDK пакети означавају неке типове Responses и алата као експерименталне; примери изричито прихватају те дијагностичке поруке.

### Предуслови

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) или новији
- [Azure претплата](https://azure.microsoft.com/free/) са Microsoft Foundry пројектом и применом модела који подржава Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — пријавите се помоћу `az login`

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

Или помоћу dotnet CLI-ја:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Погледајте [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) за комплетан код.

## 🎓 Кључне поуке

1. **Архитектура агента**: Microsoft Agent Framework пружа јасан приступ са провером типова за прављење AI агената у .NET-у
2. **Интеграција алата**: Функције означене атрибутима `[Description]` постају доступни алати за агента
3. **Управљање конфигурацијом**: Променљиве окружења и безбедно руковање акредитивима у складу су са најбољим праксама за .NET
4. **Microsoft Foundry Responses API**: Агент користи Microsoft Foundry Responses API путем Azure.AI.Projects SDK-а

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