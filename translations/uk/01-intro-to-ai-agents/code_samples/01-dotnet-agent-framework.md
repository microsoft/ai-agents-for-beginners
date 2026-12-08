# 🌍 AI-агент для подорожей із Microsoft Agent Framework (.NET)

## 📋 Огляд сценарію

У цьому прикладі показано, як створити інтелектуального агента для планування подорожей за допомогою Microsoft Agent Framework для .NET. Агент може автоматично створювати персоналізовані маршрути одноденних поїздок до випадкових місць по всьому світу.

### Основні можливості:

- 🎲 **Вибір випадкового місця призначення**: використовує спеціальний інструмент для вибору місць відпочинку
- 🗺️ **Інтелектуальне планування подорожей**: створює докладні маршрути на кожен день
- 🔄 **Потокова передача в реальному часі**: підтримує як миттєві відповіді, так і відповіді з потоковою передачею
- 🛠️ **Інтеграція спеціальних інструментів**: демонструє, як розширювати можливості агента

## 🔧 Технічна архітектура

### Основні технології

- **Microsoft Agent Framework**: найновіша реалізація для .NET для розробки агентів ШІ
- **Microsoft Foundry (Responses API)**: використовує Microsoft Foundry Responses API для виконання інференсу моделі
- **Azure Identity**: безпечний вхід за допомогою `AzureCliCredential` (`az login`)
- **Безпечна конфігурація**: керування кінцевими точками на основі середовища

### Основні компоненти

1. **AIAgent**: основний координатор агента, який керує перебігом розмови
2. **Спеціальні інструменти**: функція `GetRandomDestination()` доступна агенту
3. **Клієнт Responses**: інтерфейс для розмов на основі Microsoft Foundry Responses
4. **Підтримка потокової передачі**: можливість генерувати відповіді в реальному часі

### Шаблон інтеграції

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Початок роботи

Агенти в цьому прикладі працюють у процесі. Для інференсу моделі вони викликають Responses API проєкту; це не зареєстровані версії агентів у Foundry. У закріплених пакетах SDK деякі типи Responses та інструментів позначені як експериментальні; у прикладах для цих діагностичних повідомлень явно надано дозвіл.

### Попередні вимоги

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) або новішої версії
- [Передплата Azure](https://azure.microsoft.com/free/) із проєктом Microsoft Foundry та розгортанням моделі з підтримкою Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — увійдіть за допомогою `az login`

### Обов’язкові змінні середовища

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

### Приклад коду

Щоб запустити приклад коду,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Або за допомогою dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Повний код див. у файлі [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Основні висновки

1. **Архітектура агентів**: Microsoft Agent Framework забезпечує зручний підхід із контролем типів для створення агентів ШІ в .NET
2. **Інтеграція інструментів**: функції, позначені атрибутами `[Description]`, стають доступними інструментами для агента
3. **Керування конфігурацією**: використання змінних середовища та безпечне керування обліковими даними відповідають найкращим практикам .NET
4. **Microsoft Foundry Responses API**: агент використовує Microsoft Foundry Responses API через SDK Azure.AI.Projects

## 🔗 Додаткові ресурси

- [Документація Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Пакети SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Однофайлові програми .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->