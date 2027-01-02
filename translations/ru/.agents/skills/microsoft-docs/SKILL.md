---
name: microsoft-docs
---
# Microsoft Docs

Навык для исследований в экосистеме технологий Microsoft. Охватывает learn.microsoft.com и документацию за его пределами (репозитории VS Code, GitHub, Aspire, Agent Framework).

---

## По умолчанию: Microsoft Learn MCP

Используйте эти инструменты для **всего содержимого на learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows и многого другого. Это основной инструмент для подавляющего большинства запросов по документации Microsoft.

| Инструмент | Назначение |
|------|---------|
| `microsoft_docs_search` | Поиск на learn.microsoft.com — концепции, руководства, учебные материалы, настройка |
| `microsoft_code_sample_search` | Поиск рабочих фрагментов кода в документации Learn. Передавайте `language` (`python`, `csharp`, и т. д.) для наилучших результатов |
| `microsoft_docs_fetch` | Получение полного содержимого страницы по указанному URL (если выдержек из результатов поиска недостаточно) |

Используйте `microsoft_docs_fetch` после поиска, если нужны полные учебные материалы, все параметры конфигурации или если выдержки из результатов поиска обрезаны.

---

## Исключения: когда использовать другие инструменты

Следующие категории находятся **за пределами** learn.microsoft.com. Вместо этого используйте указанный инструмент.

### Aspire — используйте Aspire MCP Server (предпочтительно) или Context7

Документация Aspire находится на **aspire.dev**, а не на Learn. Выбор наилучшего инструмента зависит от версии Aspire CLI:

**CLI 13.2+** (рекомендуется) — Сервер Aspire MCP включает встроенные инструменты поиска по документации:

| Инструмент MCP | Описание |
|----------|-------------|
| `list_docs` | Выводит список всей доступной документации на aspire.dev |
| `search_docs` | Полнотекстовый поиск по содержимому aspire.dev с весовыми коэффициентами |
| `get_doc` | Получение конкретного документа по его slug |

Эти инструменты входят в Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Чтобы обновить: `aspire update --self --channel daily`.

**CLI 13.1** — Сервер MCP предоставляет поиск интеграций (`list_integrations`, `get_integration_docs`) но **не** поиск по документации. Используйте Context7:

| Идентификатор библиотеки | Для чего использовать |
|---|---|
| `/microsoft/aspire.dev` | Основной источник — руководства, интеграции, справочник CLI, развертывание |
| `/microsoft/aspire` | Исходный код среды выполнения — внутреннее устройство API, детали реализации |
| `/communitytoolkit/aspire` | Интеграции сообщества — Go, Java, Node.js, Ollama |

### VS Code — используйте Context7

Документация VS Code находится на **code.visualstudio.com**, а не на Learn.

| Идентификатор библиотеки | Для чего использовать |
|---|---|
| `/websites/code_visualstudio` | Документация для пользователей — параметры настройки, функции, отладка, удаленная разработка |
| `/websites/code_visualstudio_api` | API расширений — веб-представления, TreeViews, команды, точки расширения |

### GitHub — используйте Context7

Документация GitHub находится на **docs.github.com** и **cli.github.com**.

| Идентификатор библиотеки | Для чего использовать |
|---|---|
| `/websites/github_en` | Actions, API, репозитории, безопасность, администрирование, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) команды и флаги |

### Agent Framework — используйте Learn MCP и Context7

Учебные материалы по Agent Framework находятся на learn.microsoft.com (используйте `microsoft_docs_search`), но в **репозитории GitHub** есть подробные сведения об API, которые часто опережают опубликованную документацию, — особенно справочник по DevUI REST API, параметры CLI и интеграция с .NET.

| Идентификатор библиотеки | Для чего использовать |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Учебные материалы — руководства по DevUI, трассировка, оркестрация рабочих процессов |
| `/microsoft/agent-framework` | Сведения об API — конечные точки DevUI REST, флаги CLI, аутентификация, .NET `AddDevUI`/`MapDevUI` |

**Совет по DevUI:** Ищите руководства с инструкциями в исходниках сайта Learn, а конкретные сведения об API — в исходниках репозитория (схемы конечных точек, конфигурация прокси, токены аутентификации).

---

## Настройка Context7

Для любого запроса Context7 сначала разрешите идентификатор библиотеки (один раз за сеанс):

1. Вызовите `mcp_context7_resolve-library-id` с названием технологии
2. Вызовите `mcp_context7_query-docs` с полученным идентификатором библиотеки и конкретным запросом

---

## Как составлять эффективные запросы

Будьте конкретны — указывайте версию, цель и язык:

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

Указывайте контекст:
- **Версия** если уместно (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Цель задачи** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Язык** для документации на нескольких языках (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->