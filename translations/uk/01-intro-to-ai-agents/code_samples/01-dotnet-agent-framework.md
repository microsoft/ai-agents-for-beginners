# 🌍 AI-агент для подорожей із Microsoft Agent Framework (.NET)

## 📋 Огляд сценарію

У цьому прикладі показано, як створити інтелектуального агента для планування подорожей за допомогою Microsoft Agent Framework для .NET. Агент може автоматично створювати персоналізовані маршрути одноденних поїздок до випадкових місць у світі.

### Основні можливості:

- 🎲 **Вибір випадкового місця призначення**: Використовує спеціальний інструмент для вибору місць відпочинку
- 🗺️ **Інтелектуальне планування подорожей**: Створює докладні маршрути на кожен день
- 🔄 **Потокова передача в реальному часі**: Підтримує як миттєві відповіді, так і потокову передачу
- 🛠️ **Інтеграція спеціальних інструментів**: Демонструє, як розширити можливості агента

## 🔧 Технічна архітектура

### Основні технології

- **Microsoft Agent Framework**: Найновіша реалізація для .NET для розробки AI-агентів
- **Microsoft Foundry (Responses API)**: Використовує Microsoft Foundry Responses API для отримання результатів від моделі
- **Azure Identity**: Безпечний вхід за допомогою `AzureCliCredential` (`az login`)
- **Безпечна конфігурація**: Керування кінцевими точками на основі змінних середовища

### Основні компоненти

1. **AIAgent**: Основний координатор агента, який керує перебігом розмови
2. **Спеціальні інструменти**: `GetRandomDestination()` функція, доступна агенту
3. **Клієнт Responses**: Інтерфейс розмов на основі Microsoft Foundry Responses
4. **Підтримка потокової передачі**: Можливість генерувати відповіді в реальному часі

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

Агенти в цьому прикладі працюють у процесі. Для отримання результатів від моделі вони викликають Responses API проєкту; це не зареєстровані версії агентів у Foundry. У закріплених пакетах SDK деякі типи Responses і засобів позначено як експериментальні; у прикладах ці діагностичні повідомлення вимкнено явно.

### Попередні вимоги

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) або новішої версії
- Потрібна [підписка Azure](https://azure.microsoft.com/free/) із проєктом Microsoft Foundry та розгортанням моделі, що підтримує Responses
- Скористайтеся [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — увійдіть за допомогою `az login`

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

Див. [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) повний код.

## 🎓 Основні висновки

1. **Архітектура агента**: Microsoft Agent Framework пропонує чіткий, типобезпечний підхід до створення AI-агентів у .NET
2. **Інтеграція інструментів**: Функції з атрибутами `[Description]` стають доступними агенту як інструменти
3. **Керування конфігурацією**: Змінні середовища та безпечна робота з обліковими даними відповідають рекомендаціям .NET
4. **Microsoft Foundry Responses API**: Агент використовує Microsoft Foundry Responses API через SDK Azure.AI.Projects

## 🔗 Додаткові ресурси

- [Документація Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->