---
name: microsoft-docs
description: Претражите званичну Microsoft документацију да бисте пронашли концепте,
  туторијале и примере кода за Azure, .NET, Agent Framework, Aspire, VS Code, GitHub
  и још много тога. Подразумевано користи Microsoft Learn MCP, а за садржај који се
  налази ван learn.microsoft.com користи Context7 и Aspire MCP.
---
# Microsoft Docs

Истраживачка вештина за екосистем Microsoft технологија. Обухвата learn.microsoft.com и документацију која се налази ван њега (VS Code, GitHub, Aspire, репозиторијуми Agent Framework-а).

---

## Подразумевано: Microsoft Learn MCP

Користите ове алате за **све на learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows и друго. Ово је примарни алат за велику већину упита о Microsoft документацији.

| Алат | Намена |
|------|---------|
| `microsoft_docs_search` | Претражује learn.microsoft.com — концепте, водиче, туторијале и конфигурацију |
| `microsoft_code_sample_search` | Проналази примере кода који функционишу у документацији Learn-а. Наведите `language` (`python`, `csharp`, итд.) за најбоље резултате |
| `microsoft_docs_fetch` | Преузима пуни садржај странице са одређене URL адресе (када исечци из претраге нису довољни) |

Користите `microsoft_docs_fetch` након претраге када су вам потребни комплетни туторијали, све опције конфигурације или када су исечци из претраге скраћени.

---

## Изузеци: када користити друге алате

Следеће категорије се налазе **ван** learn.microsoft.com. Уместо тога, користите наведени алат.

### Aspire — Користите Aspire MCP Server (препоручени) или Context7

Документација за Aspire се налази на **aspire.dev**, а не на Learn-у. Најбољи алат зависи од ваше верзије Aspire CLI-ја:

**CLI 13.2+** (препоручено) — Aspire MCP сервер има уграђене алате за претрагу документације:

| MCP алат | Опис |
|----------|-------------|
| `list_docs` | Наводи сву доступну документацију са aspire.dev |
| `search_docs` | Претражује садржај на aspire.dev пондерисаном лексичком претрагом |
| `get_doc` | Преузима одређени документ на основу његовог пужа |

Ови алати су укључени у Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Да бисте ажурирали: `aspire update --self --channel daily`.

**CLI 13.1** — MCP сервер омогућава проналажење интеграција (`list_integrations`, `get_integration_docs`) али **не** и претрагу документације. Уместо тога, користите Context7:

| ИД библиотеке | Намена |
|---|---|
| `/microsoft/aspire.dev` | Примарна документација — водичи, интеграције, референце за CLI, примена |
| `/microsoft/aspire` | Изворни код извршног окружења — интерни API-ји, детаљи имплементације |
| `/communitytoolkit/aspire` | Интеграције заједнице — Go, Java, Node.js, Ollama |

### VS Code — Користите Context7

Документација за VS Code се налази на **code.visualstudio.com**, а не на Learn-у.

| ИД библиотеке | Намена |
|---|---|
| `/websites/code_visualstudio` | Корисничка документација — подешавања, функције, отклањање грешака, удаљени развој |
| `/websites/code_visualstudio_api` | API за проширења — прикази WebView, стабла, команде, тачке за допринос |

### GitHub — Користите Context7

GitHub документација се налази на **docs.github.com** и **cli.github.com**.

| ИД библиотеке | Намена |
|---|---|
| `/websites/github_en` | Actions, API, репозиторијуми, безбедност, администрација, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) команде и заставице |

### Agent Framework — Користите Learn MCP + Context7

Туторијали за Agent Framework налазе се на learn.microsoft.com (користите `microsoft_docs_search`), али **GitHub репозиторијум** садржи детаље на нивоу API-ја који су често ажурнији од објављене документације — нарочито референцу за DevUI REST API, опције CLI-ја и интеграцију за .NET.

| ИД библиотеке | Намена |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Туторијали — водичи за DevUI, праћење, оркестрација токова рада |
| `/microsoft/agent-framework` | Детаљи API-ја — DevUI REST крајње тачке, заставице CLI-ја, потврда идентитета, .NET `AddDevUI`/`MapDevUI` |

**Савет за DevUI:** За упутства за радњу претражите извор на веб-сајту Learn-а, а затим извор у репозиторијуму за детаље специфичне за API (шеме крајњих тачака, конфигурација проксија, токени за потврду идентитета).

---

## Подешавање Context7-а

За сваки упит у Context7-у, прво разрешите ИД библиотеке (једном по сесији):

1. Позовите `mcp_context7_resolve-library-id` са именом технологије
2. Позовите `mcp_context7_query-docs` са добијеним ИД-ом библиотеке и конкретним упитом

---

## Писање ефикасних упита

Будите конкретни — наведите верзију, намеру и језик:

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

Наведите контекст:
- **Верзија** када је релевантно (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Намера задатка** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Језик** за документацију на више језика (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->