---
name: testing-course-samples
---
# कोर्सका नमुनाहरू परीक्षण गर्दै

पाठका नोटबुकहरू र कोड नमुनाहरू सक्रिय
Microsoft Foundry / Azure OpenAI सेटअपमा चल्छन् कि भनी प्रमाणीकरण गर्नुहोस्। यस रिपोजिटरीमा यस्तो रनर उपलब्ध छ
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) जसले
हरेक Python नोटबुकलाई बिना देखिने अन्तरक्रिया चलाउँछ र PASS/FAIL म्याट्रिक्स छाप्छ।

## कहिले प्रयोग गर्ने
- “सबै नोटबुकहरू प्रमाणीकरण गर्नुहोस् / मेरो Azure सदस्यताविरुद्ध नमुनाहरू।”
- “प्याकेजहरू अपग्रेड गरेपछि वा मोडेलहरू परिवर्तन गरेपछि कोर्सको द्रुत परीक्षण गर्नुहोस्।”
- “कुन पाठहरू अझै पास हुन्छन् / वा लाइभ वातावरणमा असफल हुन्छन्?”

यो **प्रयोग नगर्नुहोस्** AI Smoke Test GitHub Action का लागि (जसले प्रमाणीकरण गर्छ *डिप्लोय गरिएका*
होस्ट गरिएका एजेन्टहरू — हेर्नुहोस् [`tests/README.md`](../../../tests/README.md))। यो सीपले
नोटबुकहरू स्थानीय रूपमा चलाउँछ।

## पूर्वापेक्षाहरू (पहिले जाँच गर्नुहोस्)
Python सुरु गर्न वा निर्भरताहरू स्थापना गर्नुअघि, रनर र तपाईंले चलाउने योजना बनाएका हरेक नोटबुकको
सामग्री समीक्षा गर्नुहोस्। चयनको पूर्वावलोकन गर्न `-List` प्रयोग गर्नुहोस्
Python सुरु नगरीकन। प्रमाणहरू भएको वातावरणमा समीक्षा नगरिएका PR शाखाहरू वा छेडछाड गरिएका क्लोनहरू नचलाउनुहोस्
।

1. **Python 3.12+** कोर्सका निर्भरतासहित: `python -m pip install -r requirements.txt`
   र एक्जिक्युटर: `python -m pip install nbconvert ipykernel`.
2. **`.env` रिपोजिटरीको मूल डाइरेक्टरीमा** (बाट प्रतिलिपि गर्नुहोस् [`.env.example`](../../../../../.env.example)) कम्तीमा यी कुरासहित:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry प्रोजेक्टको endpoint
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — अप्रचलित नभएको डिप्लोयमेन्ट (जस्तै `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) र `AZURE_OPENAI_DEPLOYMENT`
     Azure OpenAI लाई सिधै कल गर्ने पाठहरूका लागि (पाठ 06, 02-azure-openai, 14 handoff/मानव-लूप).
3. **`az login`** पूरा भयो — नमुनाहरूले प्रमाणीकरणका लागि `AzureCliCredential` (Entra ID, keyless).
4. मोडेल डिप्लोयमेन्ट उपलब्ध छ कि भनी जाँच गर्नुहोस्:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## प्रमाणीकरण चलाउँदै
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
यसविना कार्यान्वयन अघि बढ्दैन `-TrustSelectedNotebooks` र चयन
(`-Filter`, `-Only`, वा `-All`). `-All` चयन फिल्टरहरूसँग संयोजन गर्न सकिँदैन।
फिल्टरहरू छनोटलाई सहज बनाउने माध्यम हुन्, सुरक्षा सीमा होइनन्; व्यापक वाइल्डकार्डहरूले
नयाँ थपिएका नोटबुकहरू पनि समेट्न सक्छन्। फाइलनाम मात्र होइन, चयन गरिएका सामग्री समीक्षा गर्नुहोस्।

विश्वासको स्वीकृति **स्यान्डबक्स होइन**, हस्ताक्षर जाँच वा यस कुराको प्रत्याभूति होइन कि
नोटबुक सुरक्षित छ। नोटबुकको कोड तपाईंको प्रयोगकर्ता विशेषाधिकारमा चल्छ र पहुँच गर्न सक्छ
पढ्न मिल्ने फाइलहरू (सहित `.env`), वंशानुगत वातावरणीय चरहरू, नेटवर्क
स्रोतहरू र उपलब्ध Azure प्रमाणहरू। ट्र्याक गरिएको नोटबुक वा सफा Git ट्रीले
विश्वास स्थापित गर्दैन। दुर्भावनापूर्ण रूपमा परिमार्जित रनरले आफ्नै सुरक्षा रोक हटाउन सक्छ।
विश्वसनीय रनर प्रयोग गर्नुहोस् र साँच्चिकै अविश्वसनीय कोड जाँच्न वा चलाउनुपरेमा प्रमाण वा
संवेदनशील माउन्टहरू नभएको, छुट्टै लागू गरिएको आइसोलेसन प्रयोग गर्नुहोस्।

स्क्रिप्टले चलाइएका प्रतिलिपिहरू, प्रत्येक नोटबुकका लगहरू र `results.json` मा लेख्छ
`$env:TEMP\aiab-nbval` र असफलताहरूको संख्यालाई exit code का रूपमा फर्काउँछ।

अस्थायी असफलताहरू (साझा सदस्यतामा HTTP 429 दर-सीमा, कहिलेकाहीँ हुने
`AzureCliCredential` टोकनसम्बन्धी समस्या वा समयसीमा समाप्ति) स्वतः पुनः प्रयास गरिन्छ
(`-Retries`, पूर्वनिर्धारित रूपमा 2 पटक, `-RetryDelaySeconds` पुनः प्रयासबीचको पर्खाइ, पूर्वनिर्धारित रूपमा 20)। यदि कुनै
मोडेल डिप्लोयमेन्टमा बारम्बार 429 त्रुटि आउँछ भने, सदस्यताको GlobalStandard
TPM कोटा (`az cognitiveservices usage list -l <region>`) — एउटा मात्र
डिप्लोयमेन्टको क्षमता बढाउँदा सदस्यताको *सदस्यता* कोटा सकिएको अवस्थामा मद्दत हुँदैन।

## नतिजाहरूको व्याख्या
- `PASS` — नोटबुक सुरुदेखि अन्त्यसम्म कुनै सेल त्रुटिविना चल्यो।
- `FAIL` — पहिलो `*Error` / `*Exception` लाइन देखाइएको छ; पूरा ट्रेसब्याकका लागि आउटपुट डाइरेक्टरीमा रहेको मिल्दो
  `log_*.txt` खोल्नुहोस्।
- एउटै नोटबुकको असफलता प्रत्येक सेलका लागि `-Timeout` (निर्धारित समयसीमाभित्र सीमित हुन्छ)त्यसैले अड्किएको
  मानव-लूप सेललाई `StdinNotImplementedError` का रूपमा देखाइन्छ, र कार्यान्वयन अनिश्चित समयसम्म अड्किँदैन।

## थप स्रोतसाधन चाहिने पाठहरू (ती स्रोतसाधनविना असफल हुने अपेक्षा गरिन्छ)
| पाठ | थप आवश्यकता |
|--------|-------------------|
| 05 एजेन्टिक RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, कुञ्जी) — मेमोरीमा आधारित वैकल्पिक मार्ग छ |
| 11 MCP / GitHub | GitHub MCP सर्भर + PAT |
| 13 मेमोरी (cognee) | `cognee` मोडेल प्रदायकसहित कन्फिगर गरिएको |
| 15 ब्राउजर-प्रयोग | Playwright ब्राउजरहरू स्थापना गरिएका (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 स्थानीय एजेन्ट | Foundry Local रनटाइम + डाउनलोड गरिएको Qwen मोडेल (डिभाइसमा चल्ने, क्लाउड आवश्यक नपर्ने) |
| `*-dotnet-*` नोटबुकहरू | .NET Interactive कर्नेल (पूर्वनिर्धारित रूपमा समावेश हुँदैन; प्रयोग गर्नुहोस् `-IncludeDotnet`) |

## नतिजा रिपोर्ट गर्ने
पाठअनुसार समूहबद्ध PASS/FAIL तालिकाका रूपमा सारांश दिनुहोस्। वास्तविक रिग्रेसनहरूलाई
(कोड/वा समाधान गर्नुपर्ने कन्फिगरेसन त्रुटिहरूबाट) वातावरणीय स्रोतको अभावबाट अलग राख्नुहोस् (Search/Foundry Local/PAT),
नभएका अवस्थाहरू छुट्टै उल्लेख गर्नुहोस् र प्रत्येक वास्तविक असफलताका लागि असफल भएको `log_*.txt` उद्धृत गर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->