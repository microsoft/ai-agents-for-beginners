---
name: microsoft-docs
---
# Microsoft Docs

Умение за проучване на екосистемата от технологии на Microsoft. Обхваща learn.microsoft.com и документация извън него (хранилищата на VS Code, GitHub, Aspire и Agent Framework).

---

## По подразбиране: Microsoft Learn MCP

Използвайте тези инструменти за **всичко в learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows и други. Това е основният инструмент за огромното мнозинство от заявки за документацията на Microsoft.

| Инструмент | Предназначение |
|------|---------|
| `microsoft_docs_search` | Търсене в learn.microsoft.com — концепции, ръководства, уроци, конфигуриране |
| `microsoft_code_sample_search` | Намиране на работещи откъси от код в документацията на Learn. Подайте `language` (`python`, `csharp`, и т.н.) за най-добри резултати |
| `microsoft_docs_fetch` | Получаване на пълното съдържание на страница от конкретен URL адрес (когато откъсите от търсенето не са достатъчни) |

Използвайте `microsoft_docs_fetch` след търсене, когато ви трябват пълни уроци, всички опции за конфигуриране или когато откъсите от търсенето са съкратени.

---

## Изключения: кога да използвате други инструменти

Следните категории са **извън** learn.microsoft.com. Вместо това използвайте посочения инструмент.

### Aspire — използвайте Aspire MCP Server (за предпочитане) или Context7

Документацията за Aspire се намира на **aspire.dev**, а не в Learn. Най-добрият инструмент зависи от версията на Aspire CLI:

**CLI 13.2+** (препоръчва се) — Aspire MCP server включва вградени инструменти за търсене в документацията:

| Инструмент MCP | Описание |
|----------|-------------|
| `list_docs` | Извежда списък с цялата налична документация от aspire.dev |
| `search_docs` | Претеглено лексикално търсене в съдържанието на aspire.dev |
| `get_doc` | Извлича конкретен документ по неговия slug |

Тези инструменти са включени в Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). За актуализиране: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server предоставя търсене на интеграции (`list_integrations`, `get_integration_docs`) но **не** търсене в документацията. Вместо това използвайте Context7:

| ID на библиотеката | Използвайте за |
|---|---|
| `/microsoft/aspire.dev` | Основен източник — ръководства, интеграции, справочник за CLI, внедряване |
| `/microsoft/aspire` | Изходен код на средата за изпълнение — вътрешни подробности за API, подробности за реализацията |
| `/communitytoolkit/aspire` | Интеграции от общността — Go, Java, Node.js, Ollama |

### VS Code — използвайте Context7

Документацията за VS Code се намира на **code.visualstudio.com**, а не в Learn.

| ID на библиотеката | Използвайте за |
|---|---|
| `/websites/code_visualstudio` | Документация за потребители — настройки, функции, отстраняване на грешки, отдалечена разработка |
| `/websites/code_visualstudio_api` | API за разширения — webview, TreeView, команди, точки за разширяване |

### GitHub — използвайте Context7

Документацията за GitHub се намира на **docs.github.com** и **cli.github.com**.

| ID на библиотеката | Използвайте за |
|---|---|
| `/websites/github_en` | Actions, API, хранилища, сигурност, администрация, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) команди и флагове |

### Agent Framework — използвайте Learn MCP + Context7

Уроците за Agent Framework са в learn.microsoft.com (използвайте `microsoft_docs_search`), но **хранилището в GitHub** съдържа подробности на ниво API, които често изпреварват публикуваната документация — особено справочника за REST API на DevUI, опциите на CLI и интеграцията с .NET.

| ID на библиотеката | Използвайте за |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Уроци — ръководства за DevUI, проследяване, оркестриране на работни потоци |
| `/microsoft/agent-framework` | Подробности за API — крайни точки на DevUI REST, флагове на CLI, удостоверяване, .NET `AddDevUI`/`MapDevUI` |

**Съвет за DevUI:** Потърсете в изходния код на сайта Learn ръководства с инструкции, а след това в изходния код на хранилището — конкретни подробности на ниво API (схеми на крайни точки, конфигурация на прокси сървър, токени за удостоверяване).

---

## Настройване на Context7

За всяка заявка към Context7 първо намерете ID на библиотеката (веднъж за всяка сесия):

1. Извикайте `mcp_context7_resolve-library-id` с името на технологията
2. Извикайте `mcp_context7_query-docs` с върнатия ID на библиотеката и конкретна заявка

---

## Съставяне на ефективни заявки

Бъдете конкретни — посочете версия, цел и език:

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

Включете контекст:
- **Версия** когато е уместно (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Цел на задачата** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Език** за документация на няколко езика (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->