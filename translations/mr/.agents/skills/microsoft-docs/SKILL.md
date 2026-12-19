---
name: microsoft-docs
---
# Microsoft Docs

Microsoft तंत्रज्ञान परिसंस्थेसाठी संशोधन कौशल्य. learn.microsoft.com आणि त्याबाहेरील दस्तऐवजांचा समावेश (VS Code, GitHub, Aspire, Agent Framework रेपो).

---

## डीफॉल्ट: Microsoft Learn MCP

ही साधने वापरा **learn.microsoft.com वरील सर्व गोष्टींसाठी** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows आणि बरेच काही. Microsoft दस्तऐवजांशी संबंधित बहुतांश प्रश्नांसाठी हे प्राथमिक साधन आहे.

| साधन | उद्देश |
|------|---------|
| `microsoft_docs_search` | learn.microsoft.com वर शोधा — संकल्पना, मार्गदर्शक, ट्यूटोरियल्स, कॉन्फिगरेशन |
| `microsoft_code_sample_search` | Learn दस्तऐवजांमधील कार्यरत कोड स्निपेट्स शोधा. पाठवा `language` (`python`, `csharp`, इत्यादी.) उत्तम परिणामांसाठी |
| `microsoft_docs_fetch` | विशिष्ट URL वरील संपूर्ण पृष्ठाची सामग्री मिळवा (शोधातील उतारे पुरेसे नसतील तेव्हा) |

वापरा `microsoft_docs_fetch` शोधानंतर संपूर्ण ट्यूटोरियल्स, कॉन्फिगरेशनचे सर्व पर्याय हवे असतील किंवा शोधातील उतारे अपूर्ण असतील तेव्हा.

---

## अपवाद: इतर साधने कधी वापरावीत

खालील श्रेणी **च्या बाहेर** learn.microsoft.com वर उपलब्ध आहेत. त्याऐवजी निर्दिष्ट साधन वापरा.

### Aspire — Aspire MCP Server वापरा (प्राधान्याने) किंवा Context7

Aspire दस्तऐवज उपलब्ध आहेत **aspire.dev वर**, Learn वर नाहीत. तुमच्या Aspire CLI आवृत्तीनुसार सर्वोत्तम साधन ठरते:

**CLI 13.2+** (शिफारस केलेले) — Aspire MCP server मध्ये अंगभूत दस्तऐवज शोध साधने आहेत:

| MCP साधन | वर्णन |
|----------|-------------|
| `list_docs` | aspire.dev वरील सर्व उपलब्ध दस्तऐवजांची यादी देते |
| `search_docs` | aspire.dev वरील मजकुरात भारित शब्दाधारित शोध करते |
| `get_doc` | स्लगनुसार विशिष्ट दस्तऐवज मिळवते |

ही साधने Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028))मध्ये समाविष्ट आहेत. अद्ययावत करण्यासाठी: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server एकत्रीकरण शोध उपलब्ध करून देतो (`list_integrations`, `get_integration_docs`) पण **नाही** दस्तऐवज शोध. Context7 वापरा:

| लायब्ररी ID | वापर |
|---|---|
| `/microsoft/aspire.dev` | प्राथमिक — मार्गदर्शक, एकत्रीकरणे, CLI संदर्भ, तैनाती |
| `/microsoft/aspire` | रनटाइम स्रोत — API अंतर्गत तपशील, अंमलबजावणीचे तपशील |
| `/communitytoolkit/aspire` | समुदाय एकत्रीकरणे — Go, Java, Node.js, Ollama |

### VS Code — Context7 वापरा

VS Code दस्तऐवज उपलब्ध आहेत **code.visualstudio.com वर**, Learn वर नाहीत.

| लायब्ररी ID | वापर |
|---|---|
| `/websites/code_visualstudio` | वापरकर्ता दस्तऐवज — सेटिंग्ज, वैशिष्ट्ये, डीबगिंग, रिमोट डेव्हलपमेंट |
| `/websites/code_visualstudio_api` | Extension API — webviews, TreeViews, आदेश, योगदान बिंदू |

### GitHub — Context7 वापरा

GitHub दस्तऐवज उपलब्ध आहेत **docs.github.com वर** आणि **cli.github.com वर**.

| लायब्ररी ID | वापर |
|---|---|
| `/websites/github_en` | Actions, API, रेपो, सुरक्षा, प्रशासन, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) आदेश आणि फ्लॅग्ज |

### Agent Framework — Learn MCP + Context7 वापरा

Agent Framework ची ट्यूटोरियल्स learn.microsoft.com वर आहेत (वापरा `microsoft_docs_search`), परंतु **GitHub रेपोमध्ये** API-स्तरीय तपशील आहेत, जे प्रकाशित दस्तऐवजांपेक्षा अनेकदा अधिक अद्ययावत असतात — विशेषतः DevUI REST API संदर्भ, CLI पर्याय आणि .NET एकत्रीकरण यांसाठी.

| लायब्ररी ID | वापर |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | ट्यूटोरियल्स — DevUI मार्गदर्शक, ट्रेसिंग, वर्कफ्लो ऑर्केस्ट्रेशन |
| `/microsoft/agent-framework` | API तपशील — DevUI REST एंडपॉइंट्स, CLI फ्लॅग्ज, प्रमाणीकरण, .NET `AddDevUI`/`MapDevUI` |

**DevUI टीप:** कसे करावे यासाठीच्या मार्गदर्शकांसाठी Learn वेबसाइटचा स्रोत विचारा, आणि API-स्तरीय तपशीलांसाठी रेपोचा स्रोत विचारा (एंडपॉइंट स्कीमा, प्रॉक्सी कॉन्फिगरेशन, प्रमाणीकरण टोकन्स).

---

## Context7 सेटअप

कोणत्याही Context7 क्वेरीसाठी, आधी लायब्ररी ID शोधा (प्रति सत्र एकदाच):

1. कॉल करा `mcp_context7_resolve-library-id` तंत्रज्ञानाच्या नावासह
2. कॉल करा `mcp_context7_query-docs` मिळालेला लायब्ररी ID आणि विशिष्ट क्वेरी देऊन

---

## प्रभावी क्वेरी लिहिणे

विशिष्ट तपशील द्या — आवृत्ती, हेतू आणि भाषा समाविष्ट करा:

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

संदर्भ समाविष्ट करा:
- **आवृत्ती** लागू असल्यास (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **कार्याचा हेतू** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **भाषा** बहुभाषिक दस्तऐवजांसाठी (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->