---
name: microsoft-docs
---
# Microsoft Docs

Microsoft प्रौद्योगिकी इकोसिस्टम के लिए अनुसंधान कौशल। इसमें learn.microsoft.com और इसके बाहर मौजूद दस्तावेज़ शामिल हैं (VS Code, GitHub, Aspire, Agent Framework रिपॉज़िटरी).

---

## डिफ़ॉल्ट: Microsoft Learn MCP

इन टूल का उपयोग करें **learn.microsoft.com पर उपलब्ध सभी सामग्री के लिए** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows और अन्य। Microsoft दस्तावेज़ों से जुड़े अधिकांश प्रश्नों के लिए यह प्राथमिक टूल है।

| टूल | उद्देश्य |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com पर खोजें — अवधारणाएँ, मार्गदर्शिकाएँ, ट्यूटोरियल और कॉन्फ़िगरेशन |
| `microsoft_code_sample_search` | Learn दस्तावेज़ों से काम करने वाले कोड स्निपेट ढूँढ़ें। बेहतर परिणामों के लिए `language` (`python`, `csharp`आदि,) पास करें |
| `microsoft_docs_fetch` | किसी विशिष्ट URL से पूरे पृष्ठ की सामग्री प्राप्त करें (जब खोज के अंश पर्याप्त न हों) |

का उपयोग करें `microsoft_docs_fetch` खोज के बाद, जब आपको पूरे ट्यूटोरियल, सभी कॉन्फ़िगरेशन विकल्पों की आवश्यकता हो या खोज के अंश अधूरे हों।

---

## अपवाद: अन्य टूल कब उपयोग करें

निम्नलिखित श्रेणियों की सामग्री **के बाहर** learn.microsoft.com पर है। इसके बजाय निर्दिष्ट टूल का उपयोग करें।

### Aspire — Aspire MCP Server का उपयोग करें (प्राथमिकता वाला) या Context7

Aspire के दस्तावेज़ यहाँ उपलब्ध हैं: **aspire.dev**, Learn पर नहीं। सबसे अच्छा टूल आपके Aspire CLI संस्करण पर निर्भर करता है:

**CLI 13.2+** (अनुशंसित) — Aspire MCP सर्वर में दस्तावेज़ खोजने के लिए अंतर्निहित टूल शामिल हैं:

| MCP टूल | विवरण |
|----------|-------------|
| `list_docs` | aspire.dev पर उपलब्ध सभी दस्तावेज़ों की सूची देता है |
| `search_docs` | aspire.dev की सामग्री में भारित लेक्सिकल खोज करता है |
| `get_doc` | स्लग के आधार पर कोई विशिष्ट दस्तावेज़ प्राप्त करता है |

ये Aspire CLI 13.2 में शामिल हैं ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). अपडेट करने के लिए: `aspire update --self --channel daily`.

**CLI 13.1** — MCP सर्वर इंटीग्रेशन खोजने की सुविधा देता है (`list_integrations`, `get_integration_docs`) लेकिन **नहीं** दस्तावेज़ खोजने की। इसके बजाय Context7 का उपयोग करें:

| लाइब्रेरी ID | उपयोग |
|---|---|
| `/microsoft/aspire.dev` | प्राथमिक — मार्गदर्शिकाएँ, इंटीग्रेशन, CLI संदर्भ और परिनियोजन |
| `/microsoft/aspire` | रनटाइम स्रोत — API की आंतरिक जानकारी और कार्यान्वयन विवरण |
| `/communitytoolkit/aspire` | कम्युनिटी इंटीग्रेशन — Go, Java, Node.js, Ollama |

### VS Code — Context7 का उपयोग करें

VS Code के दस्तावेज़ यहाँ उपलब्ध हैं: **code.visualstudio.com**, Learn पर नहीं।

| लाइब्रेरी ID | उपयोग |
|---|---|
| `/websites/code_visualstudio` | उपयोगकर्ता दस्तावेज़ — सेटिंग्स, सुविधाएँ, डीबगिंग और रिमोट डेवलपमेंट |
| `/websites/code_visualstudio_api` | एक्सटेंशन API — webviews, TreeViews, कमांड और योगदान बिंदु |

### GitHub — Context7 का उपयोग करें

GitHub के दस्तावेज़ यहाँ उपलब्ध हैं: **docs.github.com** और **cli.github.com**.

| लाइब्रेरी ID | उपयोग |
|---|---|
| `/websites/github_en` | Actions, API, रिपॉज़िटरी, सुरक्षा, एडमिन और Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) कमांड और फ़्लैग |

### Agent Framework — Learn MCP + Context7 का उपयोग करें

Agent Framework के ट्यूटोरियल learn.microsoft.com पर हैं (का उपयोग करें `microsoft_docs_search`), लेकिन **GitHub रिपॉज़िटरी** में API-स्तर का ऐसा विवरण है जो अक्सर प्रकाशित दस्तावेज़ों से अधिक अद्यतन होता है — विशेष रूप से DevUI REST API संदर्भ, CLI विकल्पों और .NET इंटीग्रेशन के लिए।

| लाइब्रेरी ID | उपयोग |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | ट्यूटोरियल — DevUI मार्गदर्शिकाएँ, ट्रेसिंग और वर्कफ़्लो ऑर्केस्ट्रेशन |
| `/microsoft/agent-framework` | API विवरण — DevUI REST एंडपॉइंट, CLI फ़्लैग, प्रमाणीकरण और .NET `AddDevUI`/`MapDevUI` |

**DevUI सुझाव:** कैसे करें वाली मार्गदर्शिकाओं के लिए Learn वेबसाइट स्रोत से और API-स्तर की विशिष्ट जानकारी के लिए रिपॉज़िटरी स्रोत से पूछताछ करें (एंडपॉइंट स्कीमा, प्रॉक्सी कॉन्फ़िगरेशन, प्रमाणीकरण टोकन).

---

## Context7 सेटअप

Context7 की किसी भी क्वेरी के लिए, पहले लाइब्रेरी ID हल करें (प्रति सत्र एक बार):

1. कॉल करें `mcp_context7_resolve-library-id` तकनीक के नाम के साथ
2. कॉल करें `mcp_context7_query-docs` लौटाई गई लाइब्रेरी ID और किसी विशिष्ट क्वेरी के साथ

---

## प्रभावी क्वेरी लिखना

विशिष्ट जानकारी दें — संस्करण, उद्देश्य और भाषा शामिल करें:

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

संदर्भ शामिल करें:
- **संस्करण** जहाँ प्रासंगिक हो (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **कार्य का उद्देश्य** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **भाषा** बहुभाषी दस्तावेज़ों के लिए (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->