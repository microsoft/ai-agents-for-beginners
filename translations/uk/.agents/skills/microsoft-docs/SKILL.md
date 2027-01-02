---
name: microsoft-docs
---
# Microsoft Docs

Дослідницька навичка для екосистеми технологій Microsoft. Охоплює learn.microsoft.com і документацію поза ним (репозиторіїв VS Code, GitHub, Aspire, Agent Framework).

---

## За замовчуванням: Microsoft Learn MCP

Використовуйте ці інструменти для **усього на learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows та іншого. Це основний інструмент для переважної більшості запитів щодо документації Microsoft.

| Інструмент | Призначення |
|------|---------|
| `microsoft_docs_search` | Пошук на learn.microsoft.com — концепції, посібники, навчальні матеріали, конфігурація |
| `microsoft_code_sample_search` | Пошук робочих фрагментів коду з документації Learn. Передайте `language` (`python`, `csharp`, тощо) для найкращих результатів |
| `microsoft_docs_fetch` | Отримання повного вмісту сторінки за певною URL-адресою (коли уривків із результатів пошуку недостатньо) |

Використовуйте `microsoft_docs_fetch` після пошуку, якщо потрібні повні навчальні матеріали, усі параметри конфігурації або якщо уривки з результатів пошуку обрізано.

---

## Винятки: коли використовувати інші інструменти

Наведені нижче категорії розміщено **поза** learn.microsoft.com. Натомість використовуйте вказаний інструмент.

### Aspire — використовуйте Aspire MCP Server (переважно) або Context7

Документація Aspire розміщена на **aspire.dev**, а не на Learn. Найкращий інструмент залежить від версії Aspire CLI:

**CLI 13.2+** (рекомендовано) — Сервер Aspire MCP містить вбудовані інструменти пошуку документації:

| Інструмент MCP | Опис |
|----------|-------------|
| `list_docs` | Перелік усієї доступної документації з aspire.dev |
| `search_docs` | Зважений лексичний пошук у вмісті aspire.dev |
| `get_doc` | Отримання певного документа за його slug |

Ці інструменти входять до Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Щоб оновити: `aspire update --self --channel daily`.

**CLI 13.1** — Сервер MCP надає засоби пошуку інтеграцій (`list_integrations`, `get_integration_docs`) але **не** пошук документації. Скористайтеся Context7:

| Ідентифікатор бібліотеки | Для чого використовувати |
|---|---|
| `/microsoft/aspire.dev` | Основне джерело — посібники, інтеграції, довідник CLI, розгортання |
| `/microsoft/aspire` | Вихідний код середовища виконання — внутрішня будова API, подробиці реалізації |
| `/communitytoolkit/aspire` | Інтеграції спільноти — Go, Java, Node.js, Ollama |

### VS Code — використовуйте Context7

Документація VS Code розміщена на **code.visualstudio.com**, а не на Learn.

| Ідентифікатор бібліотеки | Для чого використовувати |
|---|---|
| `/websites/code_visualstudio` | Документація для користувачів — параметри, функції, налагодження, віддалена розробка |
| `/websites/code_visualstudio_api` | API розширень — вебподання, TreeViews, команди, точки розширення |

### GitHub — використовуйте Context7

Документація GitHub розміщена на **docs.github.com** і **cli.github.com**.

| Ідентифікатор бібліотеки | Для чого використовувати |
|---|---|
| `/websites/github_en` | Actions, API, репозиторії, безпека, адміністрування, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) команди та прапорці |

### Agent Framework — використовуйте Learn MCP і Context7

Навчальні матеріали Agent Framework розміщено на learn.microsoft.com (використовуйте `microsoft_docs_search`), але **репозиторій GitHub** містить подробиці на рівні API, які часто випереджають опубліковану документацію, зокрема довідник REST API DevUI, параметри CLI та інтеграцію з .NET.

| Ідентифікатор бібліотеки | Для чого використовувати |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Навчальні матеріали — посібники з DevUI, трасування, оркестрація робочих процесів |
| `/microsoft/agent-framework` | Подробиці API — кінцеві точки REST DevUI, прапорці CLI, автентифікація, .NET `AddDevUI`/`MapDevUI` |

**Порада щодо DevUI:** Шукайте в джерелі вебсайту Learn інструкції, а потім у джерелі репозиторію — подробиці на рівні API (схеми кінцевих точок, конфігурація проксі, токени автентифікації).

---

## Налаштування Context7

Для будь-якого запиту Context7 спершу визначте ідентифікатор бібліотеки (один раз за сеанс):

1. Викличте `mcp_context7_resolve-library-id` із назвою технології
2. Викличте `mcp_context7_query-docs` із повернутим ідентифікатором бібліотеки та конкретним запитом

---

## Як формулювати ефективні запити

Будьте конкретними — вказуйте версію, мету й мову:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Додавайте контекст:
- **Версія** за потреби (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Мета завдання** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Мова** для документації кількома мовами (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->