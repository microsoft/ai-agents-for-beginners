---
name: microsoft-docs
---
# Microsoft Docs

Microsoft प्रविधि इकोसिस्टमका लागि अनुसन्धान सीप। learn.microsoft.com र त्यसभन्दा बाहिर उपलब्ध दस्तावेज समेट्छ (VS Code, GitHub, Aspire, Agent Framework का रिपोजिटरी).

---

## पूर्वनिर्धारित: Microsoft Learn MCP

यी उपकरणहरू प्रयोग गर्नुहोस् **learn.microsoft.com मा भएका सबै सामग्रीका लागि** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows र अन्यका लागि। Microsoft दस्तावेजसम्बन्धी अधिकांश प्रश्नहरूमा यो प्राथमिक उपकरण हो।

| उपकरण | उद्देश्य |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com मा अवधारणा, मार्गदर्शिका, ट्युटोरियल र कन्फिगरेसन खोज्नुहोस् |
| `microsoft_code_sample_search` | Learn का दस्तावेजबाट काम गर्ने कोड स्निपेटहरू खोज्नुहोस्। उत्कृष्ट नतिजाका लागि `language` (`python`, `csharp`आदि) समावेश गर्नुहोस् |
| `microsoft_docs_fetch` | निर्दिष्ट URL को पूरा पृष्ठ सामग्री प्राप्त गर्नुहोस् (खोजका अंशहरू पर्याप्त नभएमा) |

प्रयोग गर्नुहोस् `microsoft_docs_fetch` खोजपछि पूरा ट्युटोरियल, सबै कन्फिगरेसन विकल्प आवश्यक हुँदा वा खोजका अंशहरू काटिएका हुँदा।

---

## अपवादहरू: अन्य उपकरण कहिले प्रयोग गर्ने

निम्न श्रेणीका सामग्रीहरू **बाहिर** learn.microsoft.com मा उपलब्ध छन्। त्यसको सट्टा निर्दिष्ट उपकरण प्रयोग गर्नुहोस्।

### Aspire — Aspire MCP Server प्रयोग गर्नुहोस् (प्राथमिकता दिइएको) वा Context7

Aspire का दस्तावेजहरू **aspire.dev मा छन्**, Learn मा होइन। तपाईंको Aspire CLI संस्करणअनुसार उत्तम उपकरण फरक पर्छ:

**CLI 13.2+** (सिफारिस गरिएको) — Aspire MCP सर्भरमा निर्मित दस्तावेज खोज्ने उपकरणहरू छन्:

| MCP उपकरण | विवरण |
|----------|-------------|
| `list_docs` | aspire.dev का सबै उपलब्ध दस्तावेजहरूको सूची दिन्छ |
| `search_docs` | aspire.dev का सामग्रीमा भारित शब्दगत खोज गर्छ |
| `get_doc` | स्लगद्वारा निर्दिष्ट दस्तावेज प्राप्त गर्छ |

यी Aspire CLI 13.2 मा समावेश छन् ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). अद्यावधिक गर्न: `aspire update --self --channel daily`.

**CLI 13.1** — MCP सर्भरले एकीकरण खोज सुविधा दिन्छ (`list_integrations`, `get_integration_docs`) तर **दस्तावेज खोज** गर्दैन। यसको सट्टा Context7 प्रयोग गर्नुहोस्:

| लाइब्रेरी ID | प्रयोग |
|---|---|
| `/microsoft/aspire.dev` | प्राथमिक — मार्गदर्शिका, एकीकरण, CLI सन्दर्भ, डिप्लोयमेन्ट |
| `/microsoft/aspire` | रनटाइम स्रोत — API का आन्तरिक पक्ष, कार्यान्वयन विवरण |
| `/communitytoolkit/aspire` | समुदायका एकीकरणहरू — Go, Java, Node.js, Ollama |

### VS Code — Context7 प्रयोग गर्नुहोस्

VS Code का दस्तावेजहरू **code.visualstudio.com मा छन्**, Learn मा होइन।

| लाइब्रेरी ID | प्रयोग |
|---|---|
| `/websites/code_visualstudio` | प्रयोगकर्ता दस्तावेज — सेटिङहरू, सुविधाहरू, डिबगिङ, रिमोट विकास |
| `/websites/code_visualstudio_api` | एक्सटेन्सन API — वेबभ्यु, TreeView, कमान्ड, योगदान बिन्दुहरू |

### GitHub — Context7 प्रयोग गर्नुहोस्

GitHub का दस्तावेजहरू **docs.github.com मा छन्** र **cli.github.com मा**.

| लाइब्रेरी ID | प्रयोग |
|---|---|
| `/websites/github_en` | Actions, API, रिपो, सुरक्षा, प्रशासन, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) कमान्ड र फ्ल्यागहरू |

### Agent Framework — Learn MCP + Context7 प्रयोग गर्नुहोस्

Agent Framework का ट्युटोरियलहरू learn.microsoft.com मा छन् (प्रयोग गर्नुहोस् `microsoft_docs_search`), तर **GitHub रिपोमा** API-स्तरको विस्तृत विवरण छ, जुन प्रायः प्रकाशित दस्तावेजभन्दा अद्यावधिक हुन्छ — विशेष गरी DevUI REST API सन्दर्भ, CLI विकल्पहरू र .NET एकीकरणका लागि।

| लाइब्रेरी ID | प्रयोग |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | ट्युटोरियलहरू — DevUI मार्गदर्शिका, ट्रेसिङ, कार्यप्रवाह संयोजन |
| `/microsoft/agent-framework` | API विवरण — DevUI REST एन्डपोइन्टहरू, CLI फ्ल्यागहरू, प्रमाणीकरण, .NET `AddDevUI`/`MapDevUI` |

**DevUI सुझाव:** कसरी गर्ने भन्ने मार्गदर्शनका लागि Learn वेबसाइट स्रोत खोज्नुहोस्, त्यसपछि API-स्तरका विशिष्ट विवरणका लागि रिपो स्रोत खोज्नुहोस् (एन्डपोइन्ट स्किमा, प्रोक्सी कन्फिगरेसन, प्रमाणीकरण टोकनहरू).

---

## Context7 सेटअप

कुनै पनि Context7 क्वेरीका लागि, पहिले लाइब्रेरी ID पत्ता लगाउनुहोस् (प्रति सत्र एक पटक):

1. कल गर्नुहोस् `mcp_context7_resolve-library-id` प्रविधिको नामसहित
2. कल गर्नुहोस् `mcp_context7_query-docs` फर्काइएको लाइब्रेरी ID र निर्दिष्ट क्वेरीसहित

---

## प्रभावकारी क्वेरीहरू लेख्ने

विशिष्ट हुनुहोस् — संस्करण, उद्देश्य र भाषा समावेश गर्नुहोस्:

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

सन्दर्भ समावेश गर्नुहोस्:
- **संस्करण** सान्दर्भिक हुँदा (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **कार्यको उद्देश्य** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **भाषा** बहुभाषिक दस्तावेजका लागि (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->