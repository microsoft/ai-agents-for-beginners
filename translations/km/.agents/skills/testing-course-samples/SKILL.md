---
name: testing-course-samples
---
# ការសាកល្បងគំរូមេរៀន

ផ្ទៀងផ្ទាត់ថា notebook មេរៀន និងគំរូកូដដំណើរការជាមួយ
Microsoft Foundry / ការរៀបចំ Azure OpenAI ដែលកំពុងដំណើរការ។ ឃ្លាំងនេះមានកម្មវិធី runner នៅ
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) ដែល
ដំណើរការ notebook Python ទាំងអស់ដោយគ្មាន UI ហើយបង្ហាញតារាង PASS/FAIL។

## ពេលណាគួរប្រើ
- «ផ្ទៀងផ្ទាត់ notebook ទាំងអស់ / និងគំរូជាមួយការជាវ Azure របស់ខ្ញុំ»។
- «សាកល្បងដំណើរការវគ្គសិក្សាបន្ទាប់ពីដំឡើងកំណែ package ឬប្ដូរ model»។
- «តើមេរៀនណាខ្លះនៅតែដំណើរការបាន / ឬបរាជ័យនៅក្នុងបរិស្ថាន live?»។

សូម **កុំ** ប្រើវាសម្រាប់ AI Smoke Test GitHub Action (ដែលផ្ទៀងផ្ទាត់ *ដែលបានដាក់ពង្រាយ*
ភ្នាក់ងារដែលបានបង្ហោះ — សូមមើល [`tests/README.md`](../../../tests/README.md))។ ជំនាញនេះ
ដំណើរការ notebook នៅលើម៉ាស៊ីនមូលដ្ឋាន។

## តម្រូវការជាមុន (ដែលត្រូវពិនិត្យជាមុន)
មុនពេលចាប់ផ្ដើម Python ឬដំឡើង dependency សូមពិនិត្យ runner និង
មាតិកានៃ notebook នីមួយៗដែលអ្នកគ្រោងនឹងដំណើរការ។ ប្រើ `-List` ដើម្បីមើលការជ្រើសរើសជាមុន
ដោយមិនចាប់ផ្ដើម Python។ កុំដំណើរការ branch របស់ PR ដែលមិនទាន់បានពិនិត្យ ឬ clone ដែលត្រូវបានកែប្រែ
នៅក្នុងបរិស្ថានដែលមានព័ត៌មានសម្គាល់សម្រាប់ចូលប្រើ។

1. **Python 3.12+** ជាមួយ dependency របស់វគ្គសិក្សា៖ `python -m pip install -r requirements.txt`
   បូករួមទាំងកម្មវិធី executor៖ `python -m pip install nbconvert ipykernel`.
2. **`.env` នៅថត root របស់ឃ្លាំង** (ចម្លងពី [`.env.example`](../../../../../.env.example)) ដែលមានយ៉ាងហោចណាស់៖
   - `AZURE_AI_PROJECT_ENDPOINT` — endpoint របស់គម្រោង Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — deployment ដែលមិនត្រូវបានលែងប្រើ (ឧទាហរណ៍ `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) និង `AZURE_OPENAI_DEPLOYMENT`
     សម្រាប់មេរៀនដែលហៅ Azure OpenAI ដោយផ្ទាល់ (មេរៀន 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** បានបញ្ចប់ — គំរូផ្ទៀងផ្ទាត់អត្តសញ្ញាណដោយប្រើ `AzureCliCredential` (Entra ID ដោយមិនប្រើសោ).
4. ផ្ទៀងផ្ទាត់ថា model deployment មានស្រាប់៖
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## ការដំណើរការការផ្ទៀងផ្ទាត់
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
ការដំណើរការនឹងបរាជ័យដោយសុវត្ថិភាព ប្រសិនបើគ្មាន `-TrustSelectedNotebooks` និងការជ្រើសរើស
(`-Filter`, `-Only`ឬ `-All`). `-All` មិនអាចប្រើរួមគ្នាជាមួយតម្រងជ្រើសរើសបានទេ។
តម្រងគ្រាន់តែជួយសម្រួលការជ្រើសរើសប៉ុណ្ណោះ មិនមែនជាព្រំដែនសុវត្ថិភាពទេ។ អក្សរជំនួសទូលំទូលាយអាច
រួមបញ្ចូល notebook ដែលទើបត្រូវបានបន្ថែម។ សូមពិនិត្យមាតិកាដែលបានជ្រើស មិនមែនត្រឹមតែឈ្មោះឯកសារទេ។

ការទទួលស្គាល់ការជឿទុកចិត្តនេះ **មិនមែនជាបរិស្ថានដាច់ដោយឡែកទេ**, ជាការពិនិត្យហត្ថលេខា ឬជាការធានាថា
notebook មានសុវត្ថិភាពទេ។ កូដក្នុង notebook ដំណើរការដោយសិទ្ធិអ្នកប្រើរបស់អ្នក ហើយអាចចូលប្រើ
ឯកសារដែលអាចអានបាន (រួមទាំង `.env`)អថេរបរិស្ថានដែលបានទទួលមកពីដំណើរការមេ ធនធានបណ្ដាញ
និងព័ត៌មានសម្គាល់ Azure ដែលមានស្រាប់។ Notebook ដែលបានតាមដាន ឬ Git tree ស្អាត
មិនមែនជាភស្តុតាងនៃការជឿទុកចិត្តទេ។ Runner ដែលត្រូវបានកែប្រែដោយចេតនាអាក្រក់ អាចដកច្រកត្រួតពិនិត្យរបស់ខ្លួនចេញបាន។
ប្រើ runner ដែលគួរឱ្យទុកចិត្ត និងការបំបែកបរិស្ថានដែលអនុវត្តដោយឡែក ដោយគ្មានព័ត៌មានសម្គាល់ ឬ
mount ដែលមានទិន្នន័យរសើប ប្រសិនបើអ្នកត្រូវពិនិត្យ ឬដំណើរការកូដដែលមិនគួរឱ្យទុកចិត្តពិតប្រាកដ។

ស្គ្រីបសរសេរច្បាប់ចម្លងដែលបានដំណើរការ កំណត់ហេតុតាម notebook និង `results.json` ទៅកាន់
`$env:TEMP\aiab-nbval` ហើយបញ្ចប់ដោយចំនួននៃការបរាជ័យ។

ការបរាជ័យបណ្ដោះអាសន្ន (ដែនកំណត់ HTTP 429 របស់ការជាវដែលប្រើរួមគ្នា ការរអាក់រអួលម្តងម្កាលនៃ
`AzureCliCredential` token ឬការអស់ពេល) នឹងត្រូវបានសាកល្បងម្ដងទៀតដោយស្វ័យប្រវត្តិ
(`-Retries`ចំនួនលំនាំដើម 2 ដង ជាមួយនឹង `-RetryDelaySeconds` ចន្លោះពេលរង់ចាំកើនឡើង ជាលំនាំដើម 20)។ ប្រសិនបើ
model deployment តែងតែជួប 429 សូមពិនិត្យកូតា GlobalStandard
TPM (`az cognitiveservices usage list -l <region>`) — ការបង្កើនសមត្ថភាពរបស់
deployment តែមួយមិនអាចជួយបានទេ នៅពេលដែលកូតា *របស់ការជាវ* បានអស់។

## ការបកស្រាយលទ្ធផល
- `PASS` — notebook ដំណើរការចប់ដោយគ្មានកំហុសក្នុង cell ណាមួយ។
- `FAIL` — បន្ទាត់ `*Error` / `*Exception` ដំបូងត្រូវបានបង្ហាញ។ បើកឯកសារដែលត្រូវគ្នានៅ
  `log_*.txt` ក្នុងថតលទ្ធផល ដើម្បីមើល traceback ពេញលេញ។
- ការបរាជ័យរបស់ notebook មួយត្រូវបានកំណត់ដោយ `-Timeout` (ក្នុងមួយ cell)ដូច្នេះ cell ដែលគាំង
  human-in-the-loop នឹងបង្ហាញជា `StdinNotImplementedError` ជំនួសឱ្យការគាំងដោយមិនបញ្ចប់។

## មេរៀនដែលត្រូវការធនធានបន្ថែម (រំពឹងថានឹងបរាជ័យ បើគ្មានធនធានទាំងនេះ)
| មេរៀន | តម្រូវការបន្ថែម |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`ដែលជាសោ) — មានផ្លូវបម្រុងដែលរក្សាទុកទិន្នន័យក្នុងអង្គចងចាំ |
| 11 MCP / GitHub | ម៉ាស៊ីនមេ GitHub MCP + PAT |
| 13 memory (cognee) | `cognee` កំណត់រចនាសម្ព័ន្ធជាមួយអ្នកផ្ដល់ model |
| 15 browser-use | បានដំឡើង browser របស់ Playwright (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local runtime + model Qwen ដែលបានទាញយក (ដំណើរការលើឧបករណ៍ ដោយមិនប្រើ cloud) |
| `*-dotnet-*` notebook | ខឺណែល .NET Interactive (ត្រូវបានដកចេញតាមលំនាំដើម; ប្រើ `-IncludeDotnet`) |

## ការរាយការណ៍លទ្ធផល
សង្ខេបជាតារាង PASS/FAIL ដោយបែងចែកតាមមេរៀន។ បំបែកការខូចខាតពិតប្រាកដ
(នៃកូដ/និងកំហុស config ដែលត្រូវកែ) ចេញពីបញ្ហាបរិស្ថានដែលខ្វះខាត (ដូចជា Search ដែលបាត់/Foundry Local/PAT),
ហើយយោងទៅកាន់ `log_*.txt` សម្រាប់ការបរាជ័យពិតប្រាកដនីមួយៗ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->