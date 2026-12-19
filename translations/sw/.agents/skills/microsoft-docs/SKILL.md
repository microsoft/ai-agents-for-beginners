---
name: microsoft-docs
---
# Microsoft Docs

Ujuzi wa utafiti wa mfumo ikolojia wa teknolojia za Microsoft. Unajumuisha learn.microsoft.com na nyaraka zilizo nje yake (VS Code, GitHub, Aspire, hazina za Agent Framework).

---

## Chaguomsingi: Microsoft Learn MCP

Tumia zana hizi kwa **kila kitu kwenye learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows na mengineyo. Hii ndiyo zana kuu kwa hoja nyingi za nyaraka za Microsoft.

| Zana | Madhumuni |
|------|---------|
| `microsoft_docs_search` | Tafuta kwenye learn.microsoft.com — dhana, miongozo, mafunzo, usanidi |
| `microsoft_code_sample_search` | Pata vijisehemu vya msimbo vinavyofanya kazi kutoka kwenye nyaraka za Learn. Weka `language` (`python`, `csharp`, n.k.) ili kupata matokeo bora |
| `microsoft_docs_fetch` | Pata maudhui kamili ya ukurasa kutoka URL mahususi (wakati dondoo za utafutaji hazitoshi) |

Tumia `microsoft_docs_fetch` baada ya kutafuta unapohitaji mafunzo kamili, chaguo zote za usanidi, au dondoo za utafutaji zinapokatizwa.

---

## Vighairi: Wakati wa Kutumia Zana Nyingine

Aina zifuatazo zinapatikana **nje ya** learn.microsoft.com. Tumia zana iliyobainishwa badala yake.

### Aspire — Tumia Aspire MCP Server (unaopendekezwa) au Context7

Nyaraka za Aspire zinapatikana kwenye **aspire.dev**, si Learn. Zana bora zaidi hutegemea toleo lako la Aspire CLI:

**CLI 13.2+** (inayopendekezwa) — Seva ya Aspire MCP inajumuisha zana za kutafuta nyaraka zilizojengewa ndani:

| Zana ya MCP | Maelezo |
|----------|-------------|
| `list_docs` | Huorodhesha nyaraka zote zinazopatikana kutoka aspire.dev |
| `search_docs` | Utafutaji wa kileksika wenye uzani katika maudhui ya aspire.dev |
| `get_doc` | Hupata hati mahususi kwa kutumia slug |

Hizi zinapatikana kwenye Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Ili kusasisha: `aspire update --self --channel daily`.

**CLI 13.1** — Seva ya MCP hutoa utafutaji wa miunganisho (`list_integrations`, `get_integration_docs`) lakini **si** utafutaji wa nyaraka. Tumia Context7 badala yake:

| Kitambulisho cha maktaba | Tumia kwa |
|---|---|
| `/microsoft/aspire.dev` | Kuu — miongozo, miunganisho, rejeleo la CLI, uwekaji |
| `/microsoft/aspire` | Msimbo chanzo wa Runtime — mambo ya ndani ya API, maelezo ya utekelezaji |
| `/communitytoolkit/aspire` | Miunganisho ya jumuiya — Go, Java, Node.js, Ollama |

### VS Code — Tumia Context7

Nyaraka za VS Code zinapatikana kwenye **code.visualstudio.com**, si Learn.

| Kitambulisho cha maktaba | Tumia kwa |
|---|---|
| `/websites/code_visualstudio` | Nyaraka za mtumiaji — mipangilio, vipengele, utatuzi, uendelezaji wa mbali |
| `/websites/code_visualstudio_api` | API ya viendelezi — webviews, TreeViews, amri, sehemu za mchango |

### GitHub — Tumia Context7

Nyaraka za GitHub zinapatikana kwenye **docs.github.com** na **cli.github.com**.

| Kitambulisho cha maktaba | Tumia kwa |
|---|---|
| `/websites/github_en` | Actions, API, hazina, usalama, usimamizi, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) amri na bendera |

### Agent Framework — Tumia Learn MCP + Context7

Mafunzo ya Agent Framework yako kwenye learn.microsoft.com (tumia `microsoft_docs_search`), lakini **hazina ya GitHub** ina maelezo ya kiwango cha API ambayo mara nyingi huwa ya hivi karibuni zaidi kuliko nyaraka zilizochapishwa — hasa rejeleo la DevUI REST API, chaguo za CLI na muunganisho wa .NET.

| Kitambulisho cha maktaba | Tumia kwa |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Mafunzo — miongozo ya DevUI, ufuatiliaji, upangaji wa mtiririko wa kazi |
| `/microsoft/agent-framework` | Maelezo ya API — miisho ya DevUI REST, bendera za CLI, uthibitishaji, .NET `AddDevUI`/`MapDevUI` |

**Dokezo la DevUI:** Tafuta chanzo cha tovuti ya Learn kwa miongozo ya jinsi ya kufanya, kisha chanzo cha hazina kwa maelezo mahususi ya kiwango cha API (mifumo ya miisho, usanidi wa proksi, tokeni za uthibitishaji).

---

## Usanidi wa Context7

Kwa hoja yoyote ya Context7, kwanza tafuta kitambulisho cha maktaba (mara moja kwa kila kipindi):

1. Piga `mcp_context7_resolve-library-id` ukitumia jina la teknolojia
2. Piga `mcp_context7_query-docs` ukitumia kitambulisho cha maktaba kilichorejeshwa na hoja mahususi

---

## Kuandika Hoja Zenye Ufanisi

Kuwa mahususi — jumuisha toleo, dhamira na lugha:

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

Jumuisha muktadha:
- **Toleo** linapohusika (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Dhamira ya kazi** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Lugha** kwa nyaraka za lugha nyingi (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->