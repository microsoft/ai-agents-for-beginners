# ឧទាហរណ៍ម៉ាស៊ីនមេ Github MCP

## ការពិពណ៌នា

នេះជាការធ្វើបង្ហាញដែលបានបង្កើតឡើងសម្រាប់ AI Agents Hackathon ដែលរៀបចំតាមរយៈ Microsoft Reactor។

ឧបករណ៍នេះត្រូវបានប្រើដើម្បីណែនាំគម្រោង hackathon ដោយផ្អែកលើឃ្លាំង Github របស់អ្នកប្រើ។
វាធ្វើដូចនេះដោយ៖

1. **ភ្នាក់ងារ Github** - ប្រើ Github MCP Server ដើម្បីទាញយកឃ្លាំង និងព័ត៌មានអំពីឃ្លាំងទាំងនោះ។
2. **ភ្នាក់ងារ Hackathon** - ទទួលទិន្នន័យពីភ្នាក់ងារ Github ហើយបង្កើតគំនិតគម្រោង hackathon ប្រកបដោយភាពច្នៃប្រឌិត ដោយផ្អែកលើគម្រោង ភាសាដែលអ្នកប្រើបានប្រើ និងប្រធានបទគម្រោងសម្រាប់ AI Agents Hackathon។
3. **ភ្នាក់ងារ Events** - ដោយផ្អែកលើការណែនាំរបស់ភ្នាក់ងារ hackathon ភ្នាក់ងារ events នឹងណែនាំព្រឹត្តិការណ៍ដែលពាក់ព័ន្ធពីស៊េរី AI Agent Hackathon។
## ដំណើរការកូដ 

### ដំឡើង dependencies

ចំណុចប្រទាក់ Chainlit UI ជាជម្រើសនេះប្រើការរួមបញ្ចូល MCP ដែលមានស្រាប់របស់ Chainlit។ Chainlit
បច្ចុប្បន្នត្រូវការ `mcp<2`ខណៈពេលដែលគំរូ MCP ផ្សេងទៀតក្នុងវគ្គសិក្សាប្រើ
MCP SDK 2.3.0។ សូមរក្សាការធ្វើបង្ហាញនេះនៅក្នុងបរិស្ថាននិម្មិតដាច់ដោយឡែករបស់វា៖

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### អថេរបរិស្ថាន

ការធ្វើបង្ហាញនេះប្រើ Microsoft Agent Framework, Azure OpenAI Service, Github MCP Server និង Azure AI Search។

ត្រូវប្រាកដថាអ្នកបានកំណត់អថេរបរិស្ថានត្រឹមត្រូវ ដើម្បីប្រើឧបករណ៍ទាំងនេះ៖

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## ដំណើរការម៉ាស៊ីនមេ Chainlit

ដើម្បីភ្ជាប់ទៅម៉ាស៊ីនមេ MCP ការធ្វើបង្ហាញនេះប្រើ Chainlit ជាចំណុចប្រទាក់ជជែក។ 

ដើម្បីដំណើរការម៉ាស៊ីនមេ សូមប្រើពាក្យបញ្ជាខាងក្រោមក្នុងស្ថានីយរបស់អ្នក៖

```bash
chainlit run app.py -w
```

វាគួរតែចាប់ផ្ដើមម៉ាស៊ីនមេ Chainlit របស់អ្នកនៅលើ `localhost:8000` ព្រមទាំងបំពេញ Azure AI Search Index របស់អ្នកដោយ `event-descriptions.md` ខ្លឹមសារ។ 

## ការតភ្ជាប់ទៅម៉ាស៊ីនមេ MCP

ដើម្បីភ្ជាប់ទៅ Github MCP Server សូមជ្រើសរូបតំណាង "plug" នៅខាងក្រោមប្រអប់ជជែក "វាយសាររបស់អ្នកនៅទីនេះ.."៖

![ការតភ្ជាប់ MCP](../../../../../translated_images/km/mcp-chainlit-1.7ed66d648e3cfb28.webp)

បន្ទាប់មក អ្នកអាចចុច "Connect an MCP" ដើម្បីបន្ថែមពាក្យបញ្ជាសម្រាប់ភ្ជាប់ទៅ Github MCP Server៖

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

ជំនួស "[YOUR PERSONAL ACCESS TOKEN]" ដោយ Personal Access Token ពិតប្រាកដរបស់អ្នក។ 

បន្ទាប់ពីភ្ជាប់រួច អ្នកគួរតែឃើញសញ្ញា (1) នៅក្បែររូបតំណាង plug ដើម្បីបញ្ជាក់ថាវាបានភ្ជាប់ហើយ។ ប្រសិនបើមិនឃើញ សូមសាកល្បងចាប់ផ្ដើមម៉ាស៊ីនមេ chainlit ឡើងវិញដោយប្រើ `chainlit run app.py -w`.

## ការប្រើប្រាស់ការធ្វើបង្ហាញ 

ដើម្បីចាប់ផ្ដើមលំហូរការងាររបស់ភ្នាក់ងារដែលណែនាំគម្រោង hackathon អ្នកអាចវាយសារដូចជា៖ 

"ណែនាំគម្រោង hackathon សម្រាប់អ្នកប្រើ Github koreyspace"

Router Agent នឹងវិភាគសំណើរបស់អ្នក ហើយកំណត់ថាការរួមបញ្ចូលភ្នាក់ងារណាខ្លះ (GitHub, Hackathon និង Events) សមស្របបំផុតសម្រាប់ដោះស្រាយសំណួររបស់អ្នក។ ភ្នាក់ងារទាំងនេះធ្វើការរួមគ្នា ដើម្បីផ្ដល់ការណែនាំដ៏ទូលំទូលាយ ដោយផ្អែកលើការវិភាគឃ្លាំង GitHub ការបង្កើតគំនិតគម្រោង និងព្រឹត្តិការណ៍បច្ចេកវិទ្យាដែលពាក់ព័ន្ធ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->