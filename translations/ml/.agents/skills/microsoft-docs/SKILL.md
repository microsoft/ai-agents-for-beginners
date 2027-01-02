---
name: microsoft-docs
---
# Microsoft Docs

Microsoft സാങ്കേതികവിദ്യാ പരിസ്ഥിതിക്കായുള്ള ഗവേഷണ നൈപുണ്യം. learn.microsoft.com-ലെയും അതിന് പുറത്തുള്ള ഡോക്യുമെന്റേഷനിലെയും ഉള്ളടക്കം ഉൾക്കൊള്ളുന്നു (VS Code, GitHub, Aspire, Agent Framework repos).

---

## സ്ഥിരസ്ഥിതി: Microsoft Learn MCP

ഇവ ഉപയോഗിക്കുക **learn.microsoft.com-ലുള്ള എല്ലാത്തിനും** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows എന്നിവയും മറ്റും. Microsoft ഡോക്യുമെന്റേഷനെക്കുറിച്ചുള്ള മിക്ക ചോദ്യങ്ങൾക്കും ഇതാണ് പ്രധാന ഉപകരണം.

| ഉപകരണം | ഉദ്ദേശ്യം |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com-ൽ തിരയുക — ആശയങ്ങൾ, ഗൈഡുകൾ, ട്യൂട്ടോറിയലുകൾ, കോൺഫിഗറേഷൻ |
| `microsoft_code_sample_search` | Learn ഡോക്യുമെന്റുകളിൽനിന്നുള്ള പ്രവർത്തിക്കുന്ന കോഡ് സ്നിപ്പറ്റുകൾ കണ്ടെത്തുക. നൽകുക `language` (`python`, `csharp`, മുതലായവ.) മികച്ച ഫലങ്ങൾക്കായി |
| `microsoft_docs_fetch` | ഒരു നിർദ്ദിഷ്ട URL-ൽനിന്ന് മുഴുവൻ പേജ് ഉള്ളടക്കവും ലഭിക്കുക (തിരയൽ ഭാഗങ്ങൾ മതിയാകാത്തപ്പോൾ) |

ഉപയോഗിക്കുക `microsoft_docs_fetch` തിരച്ചിലിന് ശേഷം, പൂർണ്ണമായ ട്യൂട്ടോറിയലുകളോ എല്ലാ കോൺഫിഗറേഷൻ ഓപ്ഷനുകളോ ആവശ്യമുള്ളപ്പോൾ, അല്ലെങ്കിൽ തിരയൽ ഭാഗങ്ങൾ മുറിഞ്ഞിരിക്കുമ്പോൾ.

---

## ഒഴിവുകൾ: മറ്റ് ഉപകരണങ്ങൾ എപ്പോൾ ഉപയോഗിക്കണം

ഇനിപ്പറയുന്ന വിഭാഗങ്ങൾ **പുറത്താണ്** learn.microsoft.com-ന്റെ പരിധിക്ക് പുറത്തുള്ളത്. പകരം നിർദ്ദേശിച്ച ഉപകരണം ഉപയോഗിക്കുക.

### Aspire — Aspire MCP Server ഉപയോഗിക്കുക (മുൻഗണന നൽകുന്നത്) അല്ലെങ്കിൽ Context7

Aspire ഡോക്യുമെന്റേഷൻ ഇവിടെ ലഭ്യമാണ് **aspire.dev**, Learn-ൽ അല്ല. നിങ്ങളുടെ Aspire CLI പതിപ്പിനെ ആശ്രയിച്ചിരിക്കും ഏറ്റവും അനുയോജ്യമായ ഉപകരണം:

**CLI 13.2+** (ശുപാർശ ചെയ്യുന്നത്) — Aspire MCP server-ൽ ബിൽറ്റ്-ഇൻ ഡോക്യുമെന്റേഷൻ തിരയൽ ഉപകരണങ്ങളുണ്ട്:

| MCP ഉപകരണം | വിവരണം |
|----------|-------------|
| `list_docs` | aspire.dev-ൽ ലഭ്യമായ എല്ലാ ഡോക്യുമെന്റേഷനും പട്ടികപ്പെടുത്തുന്നു |
| `search_docs` | aspire.dev ഉള്ളടക്കത്തിൽ ഭാരിത ലെക്സിക്കൽ തിരയൽ നടത്തുന്നു |
| `get_doc` | സ്ലഗ് ഉപയോഗിച്ച് നിർദ്ദിഷ്ട ഡോക്യുമെന്റ് ലഭ്യമാക്കുന്നു |

ഇവ Aspire CLI 13.2-നൊപ്പം ലഭിക്കുന്നു ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). അപ്‌ഡേറ്റ് ചെയ്യാൻ: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server ഇന്റഗ്രേഷൻ തിരയൽ നൽകുന്നു (`list_integrations`, `get_integration_docs`) എന്നാൽ **അല്ല** ഡോക്യുമെന്റേഷൻ തിരയൽ. പകരം Context7 ഉപയോഗിക്കുക:

| ലൈബ്രറി ID | ഉപയോഗം |
|---|---|
| `/microsoft/aspire.dev` | പ്രധാനമായും — ഗൈഡുകൾ, ഇന്റഗ്രേഷനുകൾ, CLI റഫറൻസ്, വിന്യാസം |
| `/microsoft/aspire` | റൺടൈം സോഴ്‌സ് — API ആന്തരിക ഘടകങ്ങൾ, നിർവഹണ വിശദാംശങ്ങൾ |
| `/communitytoolkit/aspire` | കമ്മ്യൂണിറ്റി ഇന്റഗ്രേഷനുകൾ — Go, Java, Node.js, Ollama |

### VS Code — Context7 ഉപയോഗിക്കുക

VS Code ഡോക്യുമെന്റേഷൻ ഇവിടെ ലഭ്യമാണ് **code.visualstudio.com**, Learn-ൽ അല്ല.

| ലൈബ്രറി ID | ഉപയോഗം |
|---|---|
| `/websites/code_visualstudio` | ഉപയോക്തൃ ഡോക്യുമെന്റേഷൻ — ക്രമീകരണങ്ങൾ, സവിശേഷതകൾ, ഡീബഗ്ഗിംഗ്, റിമോട്ട് ഡെവ് |
| `/websites/code_visualstudio_api` | എക്സ്റ്റൻഷൻ API — വെബ്‌വ്യൂകൾ, TreeViews, കമാൻഡുകൾ, സംഭാവനാ പോയിന്റുകൾ |

### GitHub — Context7 ഉപയോഗിക്കുക

GitHub ഡോക്യുമെന്റേഷൻ ഇവിടെ ലഭ്യമാണ് **docs.github.com** കൂടാതെ **cli.github.com**.

| ലൈബ്രറി ID | ഉപയോഗം |
|---|---|
| `/websites/github_en` | Actions, API, repos, സുരക്ഷ, അഡ്മിൻ, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) കമാൻഡുകളും ഫ്ലാഗുകളും |

### Agent Framework — Learn MCP + Context7 ഉപയോഗിക്കുക

Agent Framework ട്യൂട്ടോറിയലുകൾ learn.microsoft.com-ലാണ് (ഉപയോഗിക്കുക `microsoft_docs_search`), എന്നാൽ **GitHub repo** API-തലത്തിലുള്ള വിശദാംശങ്ങൾ നൽകുന്നു; പ്രസിദ്ധീകരിച്ച ഡോക്യുമെന്റേഷനേക്കാൾ പലപ്പോഴും മുന്നിലാണ് — പ്രത്യേകിച്ച് DevUI REST API റഫറൻസ്, CLI ഓപ്ഷനുകൾ, .NET ഇന്റഗ്രേഷൻ എന്നിവയിൽ.

| ലൈബ്രറി ID | ഉപയോഗം |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | ട്യൂട്ടോറിയലുകൾ — DevUI ഗൈഡുകൾ, ട്രേസിംഗ്, വർക്ക്‌ഫ്ലോ ഓർക്കസ്ട്രേഷൻ |
| `/microsoft/agent-framework` | API വിശദാംശങ്ങൾ — DevUI REST എൻഡ്‌പോയിന്റുകൾ, CLI ഫ്ലാഗുകൾ, ഓത്ത്, .NET `AddDevUI`/`MapDevUI` |

**DevUI നുറുങ്ങ്:** എങ്ങനെ ചെയ്യാമെന്നുള്ള ഗൈഡുകൾക്കായി Learn വെബ്‌സൈറ്റ് സോഴ്‌സിൽ തിരയുക; തുടർന്ന് API-തലത്തിലുള്ള പ്രത്യേക വിവരങ്ങൾക്കായി repo സോഴ്‌സിൽ തിരയുക (എൻഡ്‌പോയിന്റ് സ്കീമകൾ, പ്രോക്സി കോൺഫിഗറേഷൻ, ഓത്ത് ടോക്കണുകൾ).

---

## Context7 സജ്ജീകരണം

ഏതൊരു Context7 ചോദ്യത്തിനും ആദ്യം ലൈബ്രറി ID കണ്ടെത്തുക (ഓരോ സെഷനിലും ഒരിക്കൽ):

1. വിളിക്കുക `mcp_context7_resolve-library-id` സാങ്കേതികവിദ്യയുടെ പേരോടെ
2. വിളിക്കുക `mcp_context7_query-docs` ലഭിച്ച ലൈബ്രറി ID-യും നിർദ്ദിഷ്ട ചോദ്യവും ഉപയോഗിച്ച്

---

## ഫലപ്രദമായ ചോദ്യങ്ങൾ എഴുതൽ

വ്യക്തമായി പറയുക — പതിപ്പ്, ഉദ്ദേശ്യം, ഭാഷ എന്നിവ ഉൾപ്പെടുത്തുക:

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

സന്ദർഭം ഉൾപ്പെടുത്തുക:
- **പതിപ്പ്** പ്രസക്തമായിടത്ത് (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **ചുമതലയുടെ ഉദ്ദേശ്യം** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **ഭാഷ** ബഹുഭാഷാ ഡോക്യുമെന്റേഷനായി (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->