# 🌍 ИИ-агент для путешествий с Microsoft Agent Framework (.NET)

## 📋 Обзор сценария

В этом примере показано, как создать интеллектуального агента для планирования путешествий с помощью Microsoft Agent Framework для .NET. Агент может автоматически создавать персонализированные маршруты однодневных поездок в случайные места по всему миру.

### Основные возможности:

- 🎲 **Выбор случайного места назначения**: Использует пользовательский инструмент для выбора мест отдыха
- 🗺️ **Интеллектуальное планирование поездки**: Создаёт подробные маршруты с планом на каждый день
- 🔄 **Потоковая передача в реальном времени**: Поддерживает как немедленные, так и потоковые ответы
- 🛠️ **Интеграция пользовательских инструментов**: Демонстрирует, как расширить возможности агента

## 🔧 Техническая архитектура

### Основные технологии

- **Microsoft Agent Framework**: Новейшая реализация .NET для разработки ИИ-агентов
- **Microsoft Foundry (Responses API)**: Использует Responses API Microsoft Foundry для выполнения вывода модели
- **Azure Identity**: Безопасный вход с помощью `AzureCliCredential` (`az login`)
- **Безопасная конфигурация**: Управление конечными точками на основе переменных среды

### Основные компоненты

1. **AIAgent**: Основной координатор агента, управляющий ходом диалога
2. **Пользовательские инструменты**: `GetRandomDestination()` функция, доступная агенту
3. **Клиент Responses**: Интерфейс диалога на основе Microsoft Foundry Responses
4. **Поддержка потоковой передачи**: Возможность генерировать ответы в реальном времени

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

Агенты в этом примере выполняются в процессе. Для вывода модели они вызывают Responses API проекта; они не являются зарегистрированными версиями агентов в Foundry. В закреплённых пакетах SDK некоторые типы Responses и инструментов помечены как экспериментальные; в примерах для этих диагностических сообщений явно включено соответствующее разрешение.

### Предварительные требования

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) или более поздней версии
- Требуется [подписка Azure](https://azure.microsoft.com/free/) с проектом Microsoft Foundry и развёрнутой моделью, поддерживающей Responses
- Используйте [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — выполните вход с помощью `az login`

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

См. [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) полный код.

## 🎓 Основные выводы

1. **Архитектура агента**: Microsoft Agent Framework обеспечивает удобный подход с проверкой типов к созданию ИИ-агентов в .NET
2. **Интеграция инструментов**: Функции, помеченные атрибутами `[Description]` становятся доступными агенту в качестве инструментов
3. **Управление конфигурацией**: Переменные среды и безопасная обработка учётных данных соответствуют рекомендациям .NET
4. **Microsoft Foundry Responses API**: Агент использует Microsoft Foundry Responses API через пакет SDK Azure.AI.Projects

## 🔗 Дополнительные ресурсы

- [Документация Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Пакеты SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Автономные приложения .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->