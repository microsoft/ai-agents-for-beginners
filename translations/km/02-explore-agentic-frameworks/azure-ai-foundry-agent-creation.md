# បង្កើតភ្នាក់ងារមួយនៅក្នុង Microsoft Foundry

ក្នុងលំហាត់នេះ អ្នកបង្កើតភ្នាក់ងារ prompt មួយនៅក្នុងគម្រោង Microsoft Foundry ហើយសាកល្បងវាជាមួយព័ត៌មានជើងហោះហើរប្រឌិត។ Foundry រក្សាទុកកំណែនៃម៉ូដែល ការណែនាំ និងឧបករណ៍ បន្ទាប់មកដំណើរការរង្វង់ prompt-agent នៅពេលអ្នកហៅប្រើវា។ លំហាត់នេះមិនភ្ជាប់ទៅក្រុមហ៊ុនអាកាសចរណ៍ពិត ឬកក់ជើងហោះហើរទេ។

## តម្រូវការជាមុន

- ការជាវ Azure និងគម្រោង Microsoft Foundry ដែលមានម៉ូដែលជជែកបានដាក់ពង្រាយ។
- តួនាទី **Foundry User** នៅលើគម្រោង។ អនុវត្តតាម [ការដំឡើងវគ្គសិក្សា](../00-course-setup/README.md) ដើម្បីចូល និងផ្ទៀងផ្ទាត់សិទ្ធិចូលប្រើ។
- ការដាក់ពង្រាយម៉ូដែលដែលមាននៅក្នុងតំបន់គម្រោងរបស់អ្នក។ ការហៅប្រើម៉ូដែលអាចនឹងមានការគិតថ្លៃ។

## បង្កើតភ្នាក់ងារ prompt

1. បើក [Microsoft Foundry](https://ai.azure.com) ហើយជ្រើសរើសគម្រោងរបស់អ្នក។
2. នៅលើទំព័រដើមគម្រោង ក្រោម **បង្កើតភ្នាក់ងារ** សូមជ្រើសរើស **បង្កើតភ្នាក់ងារ**។
3. បញ្ចូលឈ្មោះភ្នាក់ងារតែមួយគត់ ដូចជា `flight-assistant-demo`។
4. ជ្រើសរើសម៉ូដែលដែលបានដាក់ពង្រាយ។
5. បន្ថែមការណែនាំដូចជា៖

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. ជ្រើសរើស **បង្កើត** ដើម្បីបើកកន្លែងសាកល្បងភ្នាក់ងារ។ ពិនិត្យ និងរក្សាទុកនិយមន័យភ្នាក់ងារ ប្រសិនបើមានការស្នើសុំ។

## សាកល្បងការសន្ទនាច្រើនវេន

1. សួរ៖ `What time does Northstar 204 depart?`
2. សួរសំណួរបន្ត៖ `Which cities does it connect?`
3. បញ្ជាក់ថាភ្នាក់ងារឆ្លើយតបតាមការណែនាំប្រឌិត និងយល់ពីសំណួរបន្តនៅក្នុងការសន្ទនាតែមួយ។

ភ្នាក់ងារមិនមានទិន្នន័យជើងហោះហើរតាមពេលវេលាជាក់ស្តែងទេ។ ចម្លើយរបស់វាបង្ហាញពីរបៀបដែលភ្នាក់ងារ prompt ដែលមានការណែនាំដំណើរការ។ ចម្លើយទាំងនេះមិនមែនជាព័ត៌មានធ្វើដំណើរទេ។

## សាកល្បងការមើលជាមុនរបស់ Microsoft Copilot harness

Microsoft Copilot harness គឺជាបរិស្ថានដំណើរការជាជម្រើសសម្រាប់ **ភ្នាក់ងារ prompt ថ្មី** មិនមែនជាប្រភេទភ្នាក់ងារដាច់ដោយឡែកទេ។ ដើម្បីសាកល្បងវានៅក្នុងវិបផតថល សូមបង្កើតភ្នាក់ងារ prompt មួយទៀត ហើយជ្រើសរើស **ប្រើ Microsoft Copilot harness** ក្នុងអំឡុងពេលបង្កើត។ នៅក្នុងការមើលជាមុនបច្ចុប្បន្ន អ្នកមិនអាចប្តូរភ្នាក់ងារដែលមានស្រាប់ទៅប្រើបរិស្ថានដំណើរការនេះបានទេ។

គម្រោងត្រូវតែស្ថិតនៅក្នុងតំបន់ដែលគាំទ្រ និងមានម៉ូដែលដែលគាំទ្រការគិតពិចារណា និងការហៅប្រើឧបករណ៍។ ការមើលជាមុននេះបើកឧបករណ៍ workspace ដាច់ដោយឡែកតាមលំនាំដើម ដោយស្ថិតក្រោមគោលការណ៍សេវាកម្ម និងស្ថាប័ន។ សាកល្បងជាមួយទិន្នន័យប្រឌិត ពិនិត្យមើលដែនកំណត់នៃការមើលជាមុននៅក្នុង [មគ្គុទ្ទេសក៍ Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) ហើយកុំប្រើការមើលជាមុននេះសម្រាប់បន្ទុកការងារផលិតកម្ម។

សម្រាប់វិធីប្រើ SDK សូមមើល [គំរូ prompt-agent harness ដែលអាចដំណើរការបាន](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)។ វាបង្កើតភ្នាក់ងារដែលមានឈ្មោះតែមួយគត់ ហៅប្រើវាតាមរយៈចំណុចបញ្ចប់ Responses ដែលកំណត់តាមភ្នាក់ងារ ហើយលុបការសន្ទនា និងភ្នាក់ងារ។

## ជ្រើសរើសភ្នាក់ងារដែលបង្ហោះនៅពេលអ្នកត្រូវការកូដផ្ទាល់ខ្លួន

ភ្នាក់ងារដែលបង្ហោះគឺជាវិធីដាក់ពង្រាយផ្សេងមួយ៖ អ្នកផ្តល់កូដ និងក្របខ័ណ្ឌកម្មវិធី ហើយ Foundry ដំណើរការសេវាកម្មដែលបានបង្កើត។ ការដាក់ពង្រាយត្រូវការសិទ្ធិគម្រោង និងការដំឡើងសេវាកម្មបន្ថែម។ និយមន័យភ្នាក់ងារ prompt ឬ `ResponsesHostServer` ក្នុងម៉ាស៊ីនមូលដ្ឋានតែមួយ មិនអាចដាក់ពង្រាយកូដបានទេ។

អនុវត្តតាម [ការណែនាំរហ័សបច្ចុប្បន្នសម្រាប់ភ្នាក់ងារដែលបង្ហោះ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) និង [គំរូ Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) របស់វា។ ឯកសារនេះពន្យល់អំពីសិទ្ធិគម្រោង តម្រូវការជាមុនរបស់ម៉ូដែល និងការតាមដាន ការដាក់ពង្រាយ ការហៅប្រើ និងការសម្អាត។ សម្រាប់ភាពខុសគ្នារវាងភ្នាក់ងារក្របខ័ណ្ឌក្នុងម៉ាស៊ីនមូលដ្ឋាន និងភ្នាក់ងារដែលបានដាក់ពង្រាយ សូមមើល [មេរៀនទី 16](../16-deploying-scalable-agents/README.md)។

## សម្អាត

លុបតែភ្នាក់ងារសាកល្បងដែលអ្នកបានបង្កើត ប្រសិនបើអ្នកលែងត្រូវការវា។ រក្សាគម្រោងដែលបានចែករំលែក និងការដាក់ពង្រាយម៉ូដែល ប្រសិនបើមេរៀន ឬអ្នកសិក្សាផ្សេងទៀតកំពុងប្រើវា។ គំរូ SDK harness លុបកំណែ និងការសន្ទនាដែលវាបានបង្កើតដោយស្វ័យប្រវត្តិ។

## ការអានបន្ថែម

- [បង្កើតភ្នាក់ងារ prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [ភ្នាក់ងារ prompt នៅក្នុង Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [ប្រើ Microsoft Copilot harness ជាមួយភ្នាក់ងារ prompt (ការមើលជាមុន)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [ដាក់ពង្រាយភ្នាក់ងារដែលបង្ហោះ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [ការគ្រប់គ្រងការចូលប្រើតាមតួនាទីរបស់ Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->