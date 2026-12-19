# 🌍 AI агент за пътувания с Microsoft Agent Framework (.NET)

## 📋 Общ преглед на сценария

Този пример показва как да създадете интелигентен агент за планиране на пътувания с помощта на Microsoft Agent Framework за .NET. Агентът може автоматично да генерира персонализирани маршрути за еднодневни екскурзии до случайни дестинации по света.

### Основни възможности:

- 🎲 **Избор на случайна дестинация**: Използва персонализиран инструмент за избор на места за почивка
- 🗺️ **Интелигентно планиране на пътувания**: Създава подробни маршрути ден по ден
- 🔄 **Поточно предаване в реално време**: Поддържа както незабавни, така и поточно предавани отговори
- 🛠️ **Интегриране на персонализирани инструменти**: Показва как да разширите възможностите на агента

## 🔧 Техническа архитектура

### Основни технологии

- **Microsoft Agent Framework**: Най-новата реализация за разработване на AI агенти в .NET
- **Microsoft Foundry (Responses API)**: Използва Responses API на Microsoft Foundry за извеждане на резултати от модела
- **Azure Identity**: Сигурно влизане чрез `AzureCliCredential` (`az login`)
- **Сигурна конфигурация**: Управление на крайни точки въз основа на средата

### Основни компоненти

1. **AIAgent**: Основният оркестратор на агента, който управлява потока на разговора
2. **Персонализирани инструменти**: `GetRandomDestination()` функция, достъпна за агента
3. **Клиент за Responses**: Интерфейс за разговори, базиран на Microsoft Foundry Responses
4. **Поддръжка на поточно предаване**: Възможност за генериране на отговори в реално време

### Модел на интеграция

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Първи стъпки

Агентите в този пример се изпълняват в процеса. Те извикват Responses API на проекта за извеждане на резултати от модела; те не са регистрирани версии на агенти във Foundry. Фиксираните версии на пакетите SDK маркират някои типове Responses и инструменти като експериментални; примерите изрично разрешават тези диагностични съобщения.

### Предварителни изисквания

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) или по-нова версия
- Необходим е [абонамент в Azure](https://azure.microsoft.com/free/) с проект в Microsoft Foundry и внедрен модел, поддържащ Responses
- Инструментът [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — влезте с `az login`

### Задължителни променливи на средата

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

### Примерен код

За да изпълните примерния код,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Или използвайте dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Вижте [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) за пълния код.

## 🎓 Основни изводи

1. **Архитектура на агентите**: Microsoft Agent Framework предоставя ясен, типобезопасен подход за създаване на AI агенти в .NET
2. **Интегриране на инструменти**: Функциите, декорирани с `[Description]` атрибути, стават достъпни инструменти за агента
3. **Управление на конфигурацията**: Променливите на средата и сигурното управление на идентификационни данни следват най-добрите практики за .NET
4. **Microsoft Foundry Responses API**: Агентът използва Microsoft Foundry Responses API чрез SDK Azure.AI.Projects

## 🔗 Допълнителни ресурси

- [Документация на Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK пакети на Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->