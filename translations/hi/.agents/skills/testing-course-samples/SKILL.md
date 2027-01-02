---
name: testing-course-samples
---
# पाठ्यक्रम नमूनों का परीक्षण

सत्यापित करें कि पाठ के नोटबुक और कोड नमूने एक सक्रिय
Microsoft Foundry / Azure OpenAI सेटअप के विरुद्ध चलते हैं। रिपॉज़िटरी में एक रनर शामिल है:
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) जो
हर Python नोटबुक को हेडलेस तरीके से चलाता है और PASS/FAIL मैट्रिक्स प्रिंट करता है।

## कब उपयोग करें
- “सभी नोटबुक / नमूनों को मेरी Azure सदस्यता के विरुद्ध सत्यापित करें।”
- “पैकेज अपग्रेड करने या मॉडल बदलने के बाद पाठ्यक्रम का स्मोक-टेस्ट करें।”
- “कौन से पाठ अभी भी सफल होते हैं / या लाइव में विफल होते हैं?”

इसे **नहीं** AI Smoke Test GitHub Action के लिए उपयोग करें (जो सत्यापित करता है *तैनात*
होस्ट किए गए एजेंट — देखें [`tests/README.md`](../../../tests/README.md))। यह स्किल
नोटबुक स्थानीय रूप से चलाती है।

## पूर्वापेक्षाएँ (पहले जाँचें)
Python शुरू करने या निर्भरताएँ इंस्टॉल करने से पहले, रनर और उन
प्रत्येक नोटबुक की सामग्री की समीक्षा करें जिन्हें आप चलाने की योजना बना रहे हैं। इसका उपयोग करें `-List` चयन का पूर्वावलोकन करने के लिए
Python शुरू किए बिना। समीक्षा न की गई PR शाखाओं या छेड़े गए क्लोन को
क्रेडेंशियल वाले परिवेश में न चलाएँ।

1. **Python 3.12+** पाठ्यक्रम निर्भरताओं के साथ: `python -m pip install -r requirements.txt`
   और निष्पादक के साथ: `python -m pip install nbconvert ipykernel`.
2. **`.env` रिपॉज़िटरी के रूट पर** (इसकी प्रति लें [`.env.example`](../../../../../.env.example)) कम से कम:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry प्रोजेक्ट एंडपॉइंट
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — गैर-अप्रचलित डिप्लॉयमेंट (जैसे `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) और `AZURE_OPENAI_DEPLOYMENT`
     उन पाठों के लिए जो Azure OpenAI को सीधे कॉल करते हैं (पाठ 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** पूर्ण — नमूने प्रमाणीकरण के लिए उपयोग करते हैं `AzureCliCredential` (Entra ID, बिना कुंजी).
4. सत्यापित करें कि मॉडल डिप्लॉयमेंट मौजूद है:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## सत्यापन चलाना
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
इसके बिना निष्पादन सुरक्षित रूप से विफल हो जाता है `-TrustSelectedNotebooks` और एक चयन
(`-Filter`, `-Only`, या `-All`). `-All` चयन फ़िल्टर के साथ संयोजित नहीं किया जा सकता।
फ़िल्टर सुविधाजनक चयनकर्ता हैं, सुरक्षा सीमाएँ नहीं; व्यापक वाइल्डकार्ड
नई जोड़ी गई नोटबुक शामिल कर सकते हैं। केवल फ़ाइलनाम नहीं, चुनी गई सामग्री की समीक्षा करें।

विश्वास की स्वीकृति **सैंडबॉक्स नहीं है**, हस्ताक्षर जाँच, या इसकी गारंटी
कि नोटबुक सुरक्षित है। नोटबुक कोड आपके उपयोगकर्ता विशेषाधिकारों के साथ चलता है और पहुँच सकता है
पढ़ने योग्य फ़ाइलों तक (जिनमें शामिल हैं `.env`), विरासत में मिले पर्यावरण चर, नेटवर्क
संसाधन और उपलब्ध Azure क्रेडेंशियल। ट्रैक की गई नोटबुक या साफ़ Git ट्री
विश्वास स्थापित नहीं करते। दुर्भावनापूर्ण रूप से संशोधित रनर अपना गेट हटा सकता है।
यदि आपको वास्तव में अविश्वसनीय कोड की जाँच या निष्पादन करनी हो, तो विश्वसनीय रनर और अलग से लागू पृथक्करण का उपयोग करें, जिसमें क्रेडेंशियल या
संवेदनशील माउंट न हों।

स्क्रिप्ट निष्पादित प्रतियाँ, प्रति-नोटबुक लॉग और `results.json` लिखती है
`$env:TEMP\aiab-nbval` और विफलताओं की संख्या के साथ बाहर निकलती है।

अस्थायी विफलताएँ (साझा-सदस्यता HTTP 429 दर सीमाएँ, कभी-कभार होने वाली
`AzureCliCredential` टोकन समस्या, या टाइमआउट) स्वचालित रूप से पुनः प्रयास किए जाते हैं
(`-Retries`, डिफ़ॉल्ट 2, के साथ `-RetryDelaySeconds` बैकऑफ़, डिफ़ॉल्ट 20)। यदि कोई
मॉडल डिप्लॉयमेंट अक्सर 429 दे रहा है, तो सदस्यता का GlobalStandard
TPM कोटा (`az cognitiveservices usage list -l <region>`) — एकल
डिप्लॉयमेंट की क्षमता बढ़ाने से मदद नहीं मिलती, जब *सदस्यता का* कोटा समाप्त हो गया हो।

## परिणामों की व्याख्या
- `PASS` — नोटबुक अंत तक बिना किसी सेल त्रुटि के चला।
- `FAIL` — पहली `*Error` / `*Exception` पंक्ति दिखाई गई है; पूरा traceback देखने के लिए आउटपुट निर्देशिका में संबंधित
  `log_*.txt` खोलें।
- एकल नोटबुक की विफलता सीमित होती है `-Timeout` (प्रति सेल), इसलिए अटका हुआ
  human-in-the-loop सेल `StdinNotImplementedError` लटकने के बजाय दिखाई देता है।

## ऐसे पाठ जिन्हें अतिरिक्त संसाधनों की आवश्यकता है (उनके बिना विफल होने की अपेक्षा है)
| पाठ | अतिरिक्त आवश्यकता |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, कुंजी) — इसमें इन-मेमोरी फ़ॉलबैक पथ है |
| 11 MCP / GitHub | GitHub MCP सर्वर + PAT |
| 13 मेमोरी (cognee) | `cognee` मॉडल प्रदाता के साथ कॉन्फ़िगर किया गया |
| 15 browser-use | Playwright ब्राउज़र इंस्टॉल किए हुए (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 स्थानीय एजेंट | Foundry Local रनटाइम + डाउनलोड किया गया Qwen मॉडल (डिवाइस पर, क्लाउड नहीं) |
| `*-dotnet-*` नोटबुक | .NET Interactive कर्नेल (डिफ़ॉल्ट रूप से बाहर रखा गया; उपयोग करें `-IncludeDotnet`) |

## रिपोर्ट देना
पाठ के अनुसार समूहित PASS/FAIL तालिका के रूप में सारांश दें। वास्तविक प्रतिगमन को अलग करें
(कोड/कॉन्फ़िगरेशन बग जिन्हें ठीक करना है) परिवेश की कमियों से (अनुपलब्ध Search/Foundry Local/PAT),
और विफल `log_*.txt` को उद्धृत करें हर वास्तविक विफलता के लिए।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->