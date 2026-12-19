---
name: microsoft-docs
---
# Microsoft Docs

Microsoft సాంకేతిక పర్యావరణ వ్యవస్థ కోసం పరిశోధనా నైపుణ్యం. learn.microsoft.com మరియు దాని వెలుపల ఉన్న డాక్యుమెంటేషన్‌ను కవర్ చేస్తుంది (VS Code, GitHub, Aspire, Agent Framework రిపోజిటరీలు).

---

## డిఫాల్ట్: Microsoft Learn MCP

వీటిని ఉపయోగించండి **learn.microsoft.comలోని మొత్తం కంటెంట్ కోసం** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows మరియు మరిన్నింటి కోసం. Microsoft డాక్యుమెంటేషన్‌కు సంబంధించిన చాలా ప్రశ్నలకు ఇదే ప్రాథమిక సాధనం.

| సాధనం | ప్రయోజనం |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.comలో శోధించండి — భావనలు, గైడ్‌లు, ట్యుటోరియల్‌లు, కాన్ఫిగరేషన్ |
| `microsoft_code_sample_search` | Learn డాక్యుమెంటేషన్‌లోని పనిచేసే కోడ్ స్నిపెట్‌లను కనుగొనండి. వీటిని పంపండి `language` (`python`, `csharp`మొదలైనవి.) మెరుగైన ఫలితాల కోసం |
| `microsoft_docs_fetch` | నిర్దిష్ట URLలోని పూర్తి పేజీ కంటెంట్‌ను పొందండి (శోధనలోని సారాంశాలు సరిపోనప్పుడు) |

ఉపయోగించండి `microsoft_docs_fetch` పూర్తి ట్యుటోరియల్‌లు, అన్ని కాన్ఫిగరేషన్ ఎంపికలు అవసరమైనప్పుడు లేదా శోధన సారాంశాలు కత్తిరించబడినప్పుడు శోధన తర్వాత.

---

## మినహాయింపులు: ఇతర సాధనాలను ఎప్పుడు ఉపయోగించాలి

కింది వర్గాలు ఇక్కడ ఉన్నాయి **వెలుపల** learn.microsoft.com. బదులుగా పేర్కొన్న సాధనాన్ని ఉపయోగించండి.

### Aspire — Aspire MCP Serverను ఉపయోగించండి (ప్రాధాన్యమైనది) లేదా Context7

Aspire డాక్యుమెంటేషన్ ఇక్కడ ఉంది **aspire.devలో**, Learnలో కాదు. మీ Aspire CLI సంస్కరణపై ఆధారపడి ఉత్తమ సాధనం మారుతుంది:

**CLI 13.2+** (సిఫార్సు చేయబడినది) — Aspire MCP serverలో అంతర్నిర్మిత డాక్యుమెంటేషన్ శోధన సాధనాలు ఉన్నాయి:

| MCP సాధనం | వివరణ |
|----------|-------------|
| `list_docs` | aspire.devలో అందుబాటులో ఉన్న అన్ని డాక్యుమెంటేషన్‌ను జాబితా చేస్తుంది |
| `search_docs` | aspire.dev కంటెంట్‌లో బరువుతో కూడిన లెక్సికల్ శోధన |
| `get_doc` | స్లగ్ ద్వారా నిర్దిష్ట డాక్యుమెంట్‌ను పొందుతుంది |

ఇవి Aspire CLI 13.2లో అందించబడతాయి ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). నవీకరించడానికి: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server ఇంటిగ్రేషన్ లుకప్‌ను అందిస్తుంది (`list_integrations`, `get_integration_docs`) కానీ **కాదు** డాక్యుమెంటేషన్ శోధన. ప్రత్యామ్నాయంగా Context7ను ఉపయోగించండి:

| లైబ్రరీ ID | దేనికి ఉపయోగించాలి |
|---|---|
| `/microsoft/aspire.dev` | ప్రధానమైనది — గైడ్‌లు, ఇంటిగ్రేషన్‌లు, CLI రిఫరెన్స్, డిప్లాయ్‌మెంట్ |
| `/microsoft/aspire` | రన్‌టైమ్ సోర్స్ — API అంతర్గతాలు, అమలు వివరాలు |
| `/communitytoolkit/aspire` | కమ్యూనిటీ ఇంటిగ్రేషన్‌లు — Go, Java, Node.js, Ollama |

### VS Code — Context7ను ఉపయోగించండి

VS Code డాక్యుమెంటేషన్ ఇక్కడ ఉంది **code.visualstudio.comలో**, Learnలో కాదు.

| లైబ్రరీ ID | దేనికి ఉపయోగించాలి |
|---|---|
| `/websites/code_visualstudio` | వినియోగదారు డాక్యుమెంటేషన్ — సెట్టింగ్‌లు, ఫీచర్‌లు, డీబగ్గింగ్, రిమోట్ డెవలప్‌మెంట్ |
| `/websites/code_visualstudio_api` | ఎక్స్‌టెన్షన్ API — webviewలు, TreeViewలు, ఆదేశాలు, కాంట్రిబ్యూషన్ పాయింట్లు |

### GitHub — Context7ను ఉపయోగించండి

GitHub డాక్యుమెంటేషన్ ఇక్కడ ఉంది **docs.github.comలో** మరియు **cli.github.comలో**.

| లైబ్రరీ ID | దేనికి ఉపయోగించాలి |
|---|---|
| `/websites/github_en` | Actions, API, రిపోజిటరీలు, భద్రత, అడ్మిన్, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) ఆదేశాలు మరియు ఫ్లాగ్‌లు |

### Agent Framework — Learn MCP + Context7ను ఉపయోగించండి

Agent Framework ట్యుటోరియల్‌లు learn.microsoft.comలో ఉన్నాయి (ఉపయోగించండి `microsoft_docs_search`), అయితే **GitHub రిపోజిటరీలో** ప్రచురిత డాక్యుమెంటేషన్ కంటే తరచుగా ముందుండే API-స్థాయి వివరాలు ఉన్నాయి — ముఖ్యంగా DevUI REST API రిఫరెన్స్, CLI ఎంపికలు, .NET ఇంటిగ్రేషన్.

| లైబ్రరీ ID | దేనికి ఉపయోగించాలి |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | ట్యుటోరియల్‌లు — DevUI గైడ్‌లు, ట్రేసింగ్, వర్క్‌ఫ్లో ఆర్కెస్ట్రేషన్ |
| `/microsoft/agent-framework` | API వివరాలు — DevUI REST ఎండ్‌పాయింట్‌లు, CLI ఫ్లాగ్‌లు, ఆథ్, .NET `AddDevUI`/`MapDevUI` |

**DevUI చిట్కా:** ఎలా చేయాలో తెలిపే గైడ్‌ల కోసం Learn వెబ్‌సైట్ సోర్స్‌ను, ఆపై API-స్థాయి వివరాల కోసం రిపోజిటరీ సోర్స్‌ను ప్రశ్నించండి (ఎండ్‌పాయింట్ స్కీమాలు, ప్రాక్సీ కాన్ఫిగరేషన్, ఆథ్ టోకెన్‌లు).

---

## Context7 సెటప్

ఏదైనా Context7 ప్రశ్న కోసం ముందుగా లైబ్రరీ IDను పరిష్కరించండి (ప్రతి సెషన్‌కు ఒక్కసారి):

1. కాల్ చేయండి `mcp_context7_resolve-library-id` సాంకేతికత పేరుతో
2. కాల్ చేయండి `mcp_context7_query-docs` తిరిగి వచ్చిన లైబ్రరీ IDతో పాటు నిర్దిష్ట ప్రశ్నను ఉపయోగించి

---

## సమర్థవంతమైన ప్రశ్నలు రాయడం

నిర్దిష్టంగా ఉండండి — సంస్కరణ, ఉద్దేశ్యం, భాషను చేర్చండి:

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

సందర్భాన్ని చేర్చండి:
- **సంస్కరణ** సంబంధించినప్పుడు (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **పని ఉద్దేశ్యం** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **భాష** బహుభాషా డాక్యుమెంటేషన్ కోసం (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->