---
name: testing-course-samples
---
# अभ्यासक्रमाचे नमुने तपासणे

धड्यांची नोटबुक्स आणि कोड नमुने थेट
Microsoft Foundry / Azure OpenAI सेटअपवर चालतात याची पडताळणी करा. रेपोमध्ये यासाठी रनर उपलब्ध आहे
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) जो
प्रत्येक Python नोटबुक हेडलेस पद्धतीने चालवतो आणि PASS/FAIL मॅट्रिक्स छापतो.

## कधी वापरावे
- "सर्व नोटबुक्स आणि / नमुने माझ्या Azure सदस्यत्वावर तपासा."
- "पॅकेजेस अपग्रेड केल्यानंतर किंवा मॉडेल्स बदलल्यानंतर अभ्यासक्रमाची स्मोक टेस्ट करा."
- "कोणते धडे थेट चालतात आणि / चालत नाहीत?"

याचा **वापर** AI Smoke Test GitHub Action साठी करू नका (जी पडताळणी करते *तैनात केलेल्या*
होस्ट केलेल्या एजंट्सची — पहा [`tests/README.md`](../../../tests/README.md)). हे कौशल्य
नोटबुक्स स्थानिक पातळीवर चालवते.

## पूर्वतयारी (आधी तपासा)
Python सुरू करण्यापूर्वी किंवा अवलंबने स्थापित करण्यापूर्वी, रनर आणि तुम्ही चालवण्याची योजना असलेल्या प्रत्येक नोटबुकमधील
सामग्री तपासा. निवड `-List` Python सुरू न करता पूर्वावलोकन करण्यासाठी वापरा
पुनरावलोकन न केलेल्या PR शाखा किंवा छेडछाड केलेल्या क्लोन्स
प्रमाणपत्रे उपलब्ध असलेल्या वातावरणात चालवू नका.

1. **Python 3.12+** अभ्यासक्रमाच्या अवलंबनांसह: `python -m pip install -r requirements.txt`
   तसेच एक्झिक्युटर: `python -m pip install nbconvert ipykernel`.
2. **`.env` रेपोच्या रूटमध्ये** (यावरून प्रत बनवा [`.env.example`](../../../../../.env.example)) किमान पुढील गोष्टींसह:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry प्रोजेक्ट एंडपॉइंट
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — अप्रचलित नसलेली डिप्लॉयमेंट (उदा. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) आणि `AZURE_OPENAI_DEPLOYMENT`
     Azure OpenAI ला थेट कॉल करणाऱ्या धड्यांसाठी (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** पूर्ण — नमुने याचा वापर करून प्रमाणित होतात `AzureCliCredential` (Entra ID, कीलेस).
4. मॉडेल डिप्लॉयमेंट अस्तित्वात आहे याची पडताळणी करा:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## पडताळणी चालवणे
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
याशिवाय एक्झिक्युशन सुरक्षितपणे थांबते `-TrustSelectedNotebooks` आणि निवड
(`-Filter`, `-Only`, किंवा `-All`). `-All` निवड फिल्टर्ससोबत वापरता येत नाही.
फिल्टर्स हे सोयीचे निवड-पर्याय आहेत, सुरक्षा मर्यादा नाहीत; विस्तृत वाइल्डकार्ड्समुळे
नव्याने जोडलेल्या नोटबुक्सचा समावेश होऊ शकतो. फक्त फाइलनावे नव्हे, तर निवडलेल्या सामग्रीचे पुनरावलोकन करा.

विश्वासाची पुष्टी म्हणजे **सँडबॉक्स नाही**, स्वाक्षरी तपासणी नाही किंवा याची हमी नाही की
नोटबुक सुरक्षित आहे. नोटबुकचा कोड तुमच्या वापरकर्ता विशेषाधिकारांसह चालतो आणि त्याला प्रवेश मिळू शकतो
वाचता येणाऱ्या फाइल्सचा (यासह `.env`), वारशाने मिळालेले पर्यावरण चल, नेटवर्क
संसाधने आणि उपलब्ध Azure प्रमाणपत्रे. ट्रॅक केलेली नोटबुक किंवा स्वच्छ Git ट्री
विश्वासार्हता सिद्ध करत नाही. दुर्भावनापूर्ण बदल केलेला रनर स्वतःची सुरक्षा तपासणी काढून टाकू शकतो.
विश्वासार्ह रनर वापरा आणि खरोखरच अविश्वासार्ह कोड तपासायचा किंवा चालवायचा असल्यास, प्रमाणपत्रे नसलेले आणि संवेदनशील माउंट्सपासून वेगळे केलेले
स्वतंत्रपणे लागू केलेले विलगीकरण वापरा.

स्क्रिप्ट चालवलेल्या प्रती, प्रत्येक नोटबुकचे लॉग आणि `results.json` येथे लिहिते
`$env:TEMP\aiab-nbval` आणि अपयशांच्या संख्येइतका एक्झिट कोड देते.

तात्पुरत्या अपयशांना (सामायिक-सदस्यत्वावरील HTTP 429 दर-मर्यादा, अधूनमधून येणारी
`AzureCliCredential` टोकनची अडचण किंवा टाइमआउट) आपोआप पुन्हा प्रयत्न करून हाताळले जातात
(`-Retries`, डीफॉल्ट 2 प्रयत्नांसह आणि `-RetryDelaySeconds` बॅकऑफ, डीफॉल्ट 20). एखादी
मॉडेल डिप्लॉयमेंट वारंवार 429 त्रुटी देत असल्यास, सदस्यत्वाचा GlobalStandard
TPM कोटा (`az cognitiveservices usage list -l <region>`) — तपासा. एका
डिप्लॉयमेंटची क्षमता वाढवल्याने उपयोग होत नाही, जेव्हा *सदस्यत्वाचा* कोटा संपलेला असतो.

## निकालांचा अर्थ लावणे
- `PASS` — नोटबुक सुरुवातीपासून शेवटपर्यंत कोणत्याही सेलमधील त्रुटीशिवाय चालले.
- `FAIL` — पहिली `*Error` / `*Exception` ओळ दाखवली आहे; संपूर्ण ट्रेसबॅकसाठी आउटपुट डायरेक्टरीमधील संबंधित
  `log_*.txt` उघडा.
- एका नोटबुकचे अपयश प्रत्येक सेलसाठी `-Timeout` (मर्यादित कालावधीने नियंत्रित केले जाते), त्यामुळे अडकलेला
  human-in-the-loop सेल `StdinNotImplementedError` म्हणून दिसतो; तो अनिश्चित काळासाठी अडकत नाही.

## अतिरिक्त संसाधने आवश्यक असलेले धडे (ती नसल्यास अपयशी होणे अपेक्षित)
| धडा | अतिरिक्त आवश्यकता |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, की) — मेमरीमधील पर्यायी मार्ग उपलब्ध आहे |
| 11 MCP / GitHub | GitHub MCP server + PAT |
| 13 memory (cognee) | `cognee` मॉडेल प्रदात्यासह कॉन्फिगर केलेले |
| 15 browser-use | Playwright ब्राउझर्स स्थापित केलेले (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local रनटाइम + डाउनलोड केलेले Qwen मॉडेल (डिव्हाइसवरच, क्लाउडशिवाय) |
| `*-dotnet-*` नोटबुक्स | .NET Interactive कर्नल (डीफॉल्टनुसार वगळलेले; वापरा `-IncludeDotnet`) |

## अहवाल देणे
धड्यानुसार गटबद्ध केलेला PASS/FAIL तक्ता तयार करा. खऱ्या रिग्रेशन्स वेगळ्या दाखवा
(कोडमधील/दुरुस्त करायच्या कॉन्फिगरेशन त्रुटी) पर्यावरणातील कमतरतांपासून (Search नसणे/Foundry Local नसणे/PAT नसणे),
आणि प्रत्येक खऱ्या अपयशासाठी अपयशी ठरलेले `log_*.txt` उद्धृत करा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->