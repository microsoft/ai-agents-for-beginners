# 🌍 ИИ-агент для планирования путешествий с Microsoft Agent Framework (.NET)

## 📋 Обзор сценария

В этом примере показано, как создать интеллектуального агента для планирования путешествий с помощью Microsoft Agent Framework для .NET. Агент может автоматически составлять персонализированные маршруты однодневных поездок в случайные места по всему миру.

### Ключевые возможности:

- 🎲 **Выбор случайного места назначения**: использует пользовательский инструмент для выбора мест отдыха
- 🗺️ **Интеллектуальное планирование поездок**: составляет подробные маршруты на каждый день
- 🔄 **Потоковая передача в реальном времени**: поддерживает как немедленные ответы, так и потоковую передачу ответов
- 🛠️ **Интеграция пользовательских инструментов**: демонстрирует, как расширить возможности агента

## 🔧 Техническая архитектура

### Основные технологии

- **Microsoft Agent Framework**: новейшая реализация для разработки ИИ-агентов на .NET
- **Microsoft Foundry (Responses API)**: использует Microsoft Foundry Responses API для выполнения инференса модели
- **Azure Identity**: безопасный вход с помощью `AzureCliCredential` (`az login`)
- **Безопасная конфигурация**: управление конечными точками на основе переменных среды

### Ключевые компоненты

1. **AIAgent**: основной оркестратор агента, управляющий ходом диалога
2. **Пользовательские инструменты**: функция `GetRandomDestination()`, доступная агенту
3. **Клиент Responses**: интерфейс диалога на основе Microsoft Foundry Responses
4. **Поддержка потоковой передачи**: возможности генерации ответов в реальном времени

### Шаблон интеграции

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Начало работы

Агенты в этом примере выполняются в процессе. Для инференса модели они вызывают Responses API проекта; они не зарегистрированы в Foundry как версии агента. В закреплённых пакетах SDK некоторые типы Responses и инструментов помечены как экспериментальные; в примерах для этих диагностических сообщений явно разрешено отображение.

### Предварительные требования

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) или более поздней версии
- [Подписка Azure](https://azure.microsoft.com/free/) с проектом Microsoft Foundry и развёрнутой моделью, поддерживающей Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — выполните вход с помощью `az login`

### Обязательные переменные среды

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

Чтобы запустить пример кода,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Или с помощью dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Полный код см. в [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Основные выводы

1. **Архитектура агента**: Microsoft Agent Framework предлагает простой и типобезопасный подход к созданию ИИ-агентов на .NET
2. **Интеграция инструментов**: функции с атрибутами `[Description]` становятся доступными агенту инструментами
3. **Управление конфигурацией**: переменные среды и безопасная обработка учётных данных соответствуют рекомендациям .NET
4. **Microsoft Foundry Responses API**: агент использует Microsoft Foundry Responses API через пакет SDK Azure.AI.Projects

## 🔗 Дополнительные ресурсы

- [Документация Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Пакеты SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Однофайловые приложения .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->