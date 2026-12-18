---
name: microsoft-docs
---
# Microsoft Docs

Microsoft தொழில்நுட்பச் சூழலுக்கான ஆய்வுத் திறன். learn.microsoft.com மற்றும் அதற்கு வெளியே உள்ள ஆவணங்களை உள்ளடக்கியது (VS Code, GitHub, Aspire, Agent Framework repos).

---

## இயல்புநிலை: Microsoft Learn MCP

இவற்றைப் பயன்படுத்தவும் **learn.microsoft.com-இல் உள்ள அனைத்திற்கும்** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows மற்றும் பல. பெரும்பாலான Microsoft ஆவண வினவல்களுக்கான முதன்மைக் கருவி இதுவாகும்.

| கருவி | நோக்கம் |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com-இல் தேடுதல் — கருத்துகள், வழிகாட்டிகள், பயிற்சிகள், உள்ளமைவு |
| `microsoft_code_sample_search` | Learn ஆவணங்களில் உள்ள செயல்படும் குறியீட்டுத் துணுக்குகளைக் கண்டறியவும். சிறந்த முடிவுகளுக்கு `language` (`python`, `csharp`போன்றவற்றை அனுப்பவும்.) பயன்படுத்தவும் |
| `microsoft_docs_fetch` | குறிப்பிட்ட URL-இலிருந்து முழுப் பக்க உள்ளடக்கத்தைப் பெறவும் (தேடல் பகுதிகள் மட்டும் போதாதபோது) |

பயன்படுத்தவும் `microsoft_docs_fetch` தேடலுக்குப் பிறகு, முழுப் பயிற்சிகள், அனைத்து உள்ளமைவு விருப்பங்கள் அல்லது தேடல் பகுதிகள் துண்டிக்கப்பட்டிருக்கும் போது இதைப் பயன்படுத்தவும்.

---

## விதிவிலக்குகள்: பிற கருவிகளை எப்போது பயன்படுத்துவது

பின்வரும் வகைகள் **வெளியே** learn.microsoft.com-இல் உள்ளன. அதற்குப் பதிலாகக் குறிப்பிடப்பட்ட கருவியைப் பயன்படுத்தவும்.

### Aspire — Aspire MCP Server-ஐப் பயன்படுத்தவும் (பரிந்துரைக்கப்படுகிறது) அல்லது Context7

Aspire ஆவணங்கள் இங்கு உள்ளன **aspire.dev**, Learn-இல் இல்லை. சிறந்த கருவி உங்கள் Aspire CLI பதிப்பைப் பொறுத்தது:

**CLI 13.2+** (பரிந்துரைக்கப்படுகிறது) — Aspire MCP server-இல் உள்ளமைக்கப்பட்ட ஆவணத் தேடல் கருவிகள் உள்ளன:

| MCP கருவி | விளக்கம் |
|----------|-------------|
| `list_docs` | aspire.dev-இலிருந்து கிடைக்கும் அனைத்து ஆவணங்களையும் பட்டியலிடுகிறது |
| `search_docs` | aspire.dev உள்ளடக்கத்தில் எடையிடப்பட்ட சொற்சார் தேடல் |
| `get_doc` | slug மூலம் குறிப்பிட்ட ஆவணத்தைப் பெறுகிறது |

இவை Aspire CLI 13.2-இல் சேர்க்கப்பட்டுள்ளன ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). புதுப்பிக்க: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server ஒருங்கிணைப்புத் தேடலை வழங்குகிறது (`list_integrations`, `get_integration_docs`) ஆனால் **இல்லை** ஆவணத் தேடல். மாற்றாக Context7-ஐப் பயன்படுத்தவும்:

| நூலக ID | எதற்குப் பயன்படுத்துவது |
|---|---|
| `/microsoft/aspire.dev` | முதன்மையானது — வழிகாட்டிகள், ஒருங்கிணைப்புகள், CLI குறிப்பு, வெளியீடு |
| `/microsoft/aspire` | இயக்க நேர மூலக் குறியீடு — API உள் விவரங்கள், செயலாக்க விவரங்கள் |
| `/communitytoolkit/aspire` | சமூக ஒருங்கிணைப்புகள் — Go, Java, Node.js, Ollama |

### VS Code — Context7-ஐப் பயன்படுத்தவும்

VS Code ஆவணங்கள் இங்கு உள்ளன **code.visualstudio.com**, Learn-இல் இல்லை.

| நூலக ID | எதற்குப் பயன்படுத்துவது |
|---|---|
| `/websites/code_visualstudio` | பயனர் ஆவணங்கள் — அமைப்புகள், அம்சங்கள், பிழைத்திருத்தம், தொலைநிலை மேம்பாடு |
| `/websites/code_visualstudio_api` | Extension API — webviews, TreeViews, கட்டளைகள், பங்களிப்புப் புள்ளிகள் |

### GitHub — Context7-ஐப் பயன்படுத்தவும்

GitHub ஆவணங்கள் இங்கு உள்ளன **docs.github.com** மற்றும் **cli.github.com**.

| நூலக ID | எதற்குப் பயன்படுத்துவது |
|---|---|
| `/websites/github_en` | Actions, API, repos, பாதுகாப்பு, நிர்வாகம், Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) கட்டளைகள் மற்றும் கொடிகள் |

### Agent Framework — Learn MCP + Context7-ஐப் பயன்படுத்தவும்

Agent Framework பயிற்சிகள் learn.microsoft.com-இல் உள்ளன (பயன்படுத்தவும் `microsoft_docs_search`), ஆனால் **GitHub repo** API-நிலை விவரங்கள் உள்ளன; அவை பெரும்பாலும் வெளியிடப்பட்ட ஆவணங்களை விட முன்னிலையில் இருக்கும் — குறிப்பாக DevUI REST API குறிப்பு, CLI விருப்பங்கள், .NET ஒருங்கிணைப்பு ஆகியவற்றில்.

| நூலக ID | எதற்குப் பயன்படுத்துவது |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | பயிற்சிகள் — DevUI வழிகாட்டிகள், tracing, workflow orchestration |
| `/microsoft/agent-framework` | API விவரங்கள் — DevUI REST endpoints, CLI flags, auth, .NET `AddDevUI`/`MapDevUI` |

**DevUI குறிப்பு:** எப்படி செய்வது என்பதற்கான வழிகாட்டிகளுக்கு Learn இணையதள மூலத்தையும், API-நிலை விவரங்களுக்கு repo மூலத்தையும் வினவவும் (endpoint schemas, proxy config, auth tokens).

---

## Context7 அமைப்பு

எந்த Context7 வினவலுக்கும், முதலில் நூலக ID-ஐத் தீர்மானிக்கவும் (ஒவ்வொரு அமர்விலும் ஒருமுறை):

1. அழைக்கவும் `mcp_context7_resolve-library-id` தொழில்நுட்பத்தின் பெயருடன்
2. அழைக்கவும் `mcp_context7_query-docs` திரும்பப் பெறப்பட்ட நூலக ID மற்றும் குறிப்பிட்ட வினவலுடன்

---

## திறம்பட வினவல்களை எழுதுதல்

குறிப்பாக இருங்கள் — பதிப்பு, நோக்கம், மொழி ஆகியவற்றைச் சேர்க்கவும்:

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

சூழலைச் சேர்க்கவும்:
- **பதிப்பு** பொருத்தமானபோது (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **பணியின் நோக்கம்** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **மொழி** பல மொழிகள் உள்ள ஆவணங்களுக்கு (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->