[![កំពុងស្វែងរកស៊ើបអង្កេតស៊ុមអ្នកប្រើប្រាស់ AI](../../../translated_images/km/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(ចុចលើរូបភាពខាងលើដើម្បីមើលវីដេអូរបស់មេរៀននេះ)_

# ស្វែងយល់អំពីស៊ុមអ្នកប្រើប្រាស់ AI

ស៊ុមអ្នកប្រើប្រាស់ AI គឺជាវេទិកាកម្មវិធីដែលរចនាឡើងដើម្បីធ្វើឲ្យការបង្កើត, ការចាក់បញ្ចូល និងការគ្រប់គ្រងអ្នកប្រើប្រាស់ AI ងាយស្រួលជាងមុន។ ស៊ុមទាំងនេះផ្តល់ឲ្យអ្នកអភិវឌ្ឍន៍ជាមួយគ្រឿងចក្រ, ការបង្ហាញច្បាស់ និងឧបករណ៍ដែលជួយបង្រួមបង្រួមការអភិវឌ្ឍន៍ប្រព័ន្ធ AI ដែលស្មុគស្មាញ។

ស៊ុមទាំងនេះជួយឲ្យអ្នកអភិវឌ្ឍន៏ផ្តោតលើមុខងារផ្ទាល់ខ្លួនក្នុងកម្មវិធីរបស់ពួកគេដោយផ្តល់វិធីសាស្ត្រតំណាងស្តង់ដារសម្រាប់បញ្ហាទូទៅក្នុងការអភិវឌ្ឍអ្នកប្រើប្រាស់ AI។ វាបង្កើនសមត្ថភាពលាយឡំ, ការចូលដំណើរការ និងប្រសិទ្ធភាពក្នុងការបង្កើតប្រព័ន្ធ AI។

## ការណែនាំ

មេរៀននេះនឹងគ្របដណ្តប់៖

- តើស៊ុមអ្នកប្រើប្រាស់ AI ជាអ្វី និងយើងអាចធ្វើអ្វីបានទាំងអស់ដោយវា?
- តើក្រុមអ្នកអភិវឌ្ឍន៍ធ្វើដូចម្តេចដើម្បីរចនាល្បឿនលឿន, លើកឡើង, និងធ្វើឲ្យសម្ថភាពរបស់អ្នកប្រើប្រាស់មានប្រសិទ្ធភាពល្អជាងមុន?
- តើមានភាពខុសគ្នាអ្វីខ្លះនៅក្នុងស៊ុម និងឧបករណ៍ដែល Microsoft បង្កើត (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> និង <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- តើខ្ញុំអាចភ្ជាប់ឧបករណ៍ Azure ដែលខ្ញុំមានស្រាប់បានទេ ឬត្រូវការជាដាច់ខាត?
- តើ Microsoft Foundry Agent Service ជាអ្វី និងវាជួយខ្ញុំដូចម្តេច?
- តើប្រភេទអ្នកប្រើប្រាស់ Microsoft ណាដែលសមជាមួយតម្រូវការរបស់អ្នក ហើយតើ Microsoft Copilot harness (ជាការមើលមុន) ផ្លាស់ប្តូរទាំងការរត់កម្មវិធីឆ្នាំងម៉ាស៊ីនដូចម្តេច?

## គោលបំណងសិក្សា

គោលបំណងនៃមេរៀននេះគឺដើម្បីជួយអ្នកយល់ពី៖

- តួនាទីស៊ុមអ្នកប្រើប្រាស់ AI ក្នុងការអភិវឌ្ឍ AI។
- របៀបប្រើស៊ុមអ្នកប្រើប្រាស់ AI ដើម្បីបង្កើតអ្នកប្រើប្រាស់ឆ្លាតវៃ។
- សមត្ថភាពសំខាន់ៗដែលស៊ុមអ្នកប្រើប្រាស់ AI ផ្តល់។
- ភាពខុសគ្នារវាង Microsoft Agent Framework និង Microsoft Foundry Agent Service។
- របៀបជ្រើសរើសប្រភេទអ្នកប្រើប្រាស់ Microsoft តាមរយៈការគ្រប់គ្រងទិន្នន័យ និង runtime ហើយបំបែកប្រភេទអ្នកប្រើប្រាស់ពី Microsoft Copilot harness (ជាការមើលមុន)។

## តើស៊ុមអ្នកប្រើប្រាស់ AI ជាអ្វី ហើយវាជួយអ្នកអភិវឌ្ឍន៍ធ្វើអ្វីបានខ្លះ?

ស៊ុម AI ដั้งเดิมអាចជួយអ្នកបញ្ចូល AI ទៅក្នុងកម្មវិធីរបស់អ្នក និងធ្វើឲ្យកម្មវិធីកាន់តែប្រសើរឡើងដោយរបៀបដូចខាងក្រោម៖

- **បម្រុងផ្ទាល់ខ្លួន**: AI អាចវិភាគអាកប្បកិរិយាអ្នកប្រើ និងចំណង់ចំណូលចិត្ត ដើម្បីផ្តល់អនុសាសន៍ផ្ទាល់ខ្លួន, មាតិកា និងបទពិសោធន៍។
ឧទាហរណ៍: គេហទំព័រកាស្ទ្រីមមីងដូចជា Netflix ប្រើ AI ដើម្បីផ្តល់អនុសាសន៍ភាពយន្ត និងកម្មវិធី ព្រមទាំងជួយបង្កើនការចាប់អារម្មណ៍ និងភាពសប្បាយចិត្តរបស់អ្នកប្រើ។
- **ស្វយ័តកម្ម និងប្រសិទ្ធភាព**: AI អាចស្វ័យប្រវត្តិកម្មបេសកកម្មរអិលៗ, សម្រួលដំណើរការនិងបង្កើនប្រសិទ្ធភាពប្រតិបត្តិការ។
ឧទាហរណ៍: កម្មវិធីសេវាកម្មអតិថិជនប្រើបូតខ័រទូរសាស្ត្រដែលគាំទ្រ AI ដើម្បីដោះស្រាយសំណួរធម្មតា ធ្វើឲ្យពេលតបស្នាក់យ៉ាងឆាប់រហ័ស ហើយអនុញ្ញាតឲ្យមនុស្សទាក់ទងជាមួយបេសកកម្មស្មុគស្មាញ។
- **បទពិសោធន៍អ្នកប្រើបង្កើនឡើង**: AI អាចបង្កើតសម្ភារឆ្លាតវៃដូចជាជំនាញទទួលសំឡេង, ការបញ្ចូលភាសាធម្មជាតិ, និងអត្ថបទផ្សាយទាយ។
ឧទាហរណ៍: ជំនួយកាន់តែឆ្លាតដូចជា Siri និង Google Assistant ប្រើ AI ដើម្បីយល់ និងឆ្លើយតបទៅនឹងបញ្ជាលើសំលេង រួមបញ្ចូលការគ្រប់គ្រងប្រព័ន្ធបានយ៉ាងងាយស្រួល។

### ទាំងនេះហាក់ដូចជាការល្អ មែនទេ? តើហេតុអ្វីបានជាយើងត្រូវការ ស៊ុមអ្នកប្រើប្រាស់ AI?

ស៊ុមអ្នកប្រើប្រាស់ AI មិនមែនត្រឹមតែស៊ុម AI ប៉ុណ្ណោះទេ។ វារចនាឡើងដើម្បីអនុញ្ញាតឲ្យបង្កើតអ្នកប្រើប្រាស់ឆ្លាតវៃដែលអាចអន្តរកម្មជាមួយអ្នកប្រើ, អ្នកប្រើផ្សេងទៀត និងបរិយាកាស ដើម្បីសម្រេចគោលបំណងជាក់លាក់។ អ្នកប្រើเหล่านี้អាចបង្ហាញអាកប្បកិរិយាឯករាជ្យ, ​​ធ្វើសេចក្ដីសម្រេចចិត្ត, និងសម្របសម្រួលទៅតាមលក្ខខណ្ឌផ្លាស់ប្ដូរ។ ចង់មើលសមត្ថភាពសំខាន់ៗដែលស៊ុមអ្នកប្រើប្រាស់ AI ផ្តល់៖

- **កិច្ចសហការនិងសម្របសម្រួលរវាងអ្នកប្រើ**: អនុញ្ញាតឲ្យបង្កើតអ្នកប្រើ AI ច្រើនរួមគ្នា ដើម្បីធ្វើការជាមួយគ្នា, ទំនាក់ទំនងនិងសម្របសម្រួលដោះស្រាយបេសកកម្មស្មុគស្មាញ។
- **ស្វយ័តកម្ម និងគ្រប់គ្រងបេសកកម្ម**: ផ្តល់មេកានិចសម្រាប់ស្វ័យប្រវត្តិកម្មលំដាប់ច្រើនជំហាន, បែងចែកបេសកកម្ម និងគ្រប់គ្រងបេសកកម្មបន្តបន្ទាប់រវាងអ្នកប្រើ។
- **ការយល់ដឹងបរិបទនិងការសម្របសម្រួល**: បំពាក់អ្នកប្រើដោយសមត្ថភាពយល់ដឹងបរិបទ, សម្របសម្រួលទៅនឹងបរិយាកាសផ្លាស់ប្ដូរ, និងធ្វើសេចក្ដីសម្រេចចិត្ត dựaលើព័ត៌មានពេលវេលាពិត។

សង្ខេបមួយក្នុងចំណោមអ្នកប្រើ អនុញ្ញាតឲ្យអ្នកធ្វើបានច្រើនជាងមុន, យកស្វយ័តកម្មទៅកម្រិតខ្ពស់, បង្កើតប្រព័ន្ធឆ្លាតវៃដែលអាចសម្របសម្រួលនិងរៀនពីបរិយាកាស។

## របៀបបង្កើតល្បឿនលឿន, លើកឡើង និងធ្វើឲ្យសមត្ថភាពអ្នកប្រើប្រាស់ប្រសើរឡើង?

វាជាវិសាលភាពចល័តយ៉ាងលឿន ប៉ុន្តែមានអ្វីៗមួយចំនួនទូទៅនៅក្នុងស៊ុមអ្នកប្រើប្រាស់ AI ជាច្រើនដែលអាចជួយអ្នកបង្កើត និងលើកឡើងល្បឿន ដូចជា គ្រឿងចក្រម៉ូឌុល, ឧបករណ៍គ្រប់គ្រងសហការនិងការសិក្សាពេលវេលាពិត។ ចង់ស្វែងរកពិចារណាអំពីគោល тези:

- **ប្រើមូឌុលគ្រឿងចក្រ**: AI SDK ផ្តល់មូឌុលរួចដែលមានភ្ជាប់ជាមួយ AI និងម៉េមូរី, ការហៅមុខងារដោយភាសាធម្មជាតិ ឬកម្មវិធី Plugin, គំរូការបញ្ចូលឆ្លើយ, និងច្រើនទៀត។
- **ប្រើឧបករណ៍សហការនិងគ្រប់គ្រង**: រចនាអ្នកប្រើជាមួយនឹងតួនាទី និងបេសកកម្មជាក់លាក់ អនុញ្ញាតដល់ពួកគេចូលរួមសាកល្បង និងបង្កើតដំណើរការសហការត្រឹមត្រូវ។
- **រៀនពេលវេលាពិត**: អនុវត្តកម្មវិធីផ្ទេរតបតងដែលអ្នកប្រើរៀនពីការអន្តរកម្ម ហើយកែសម្រួលកម្លាំងនៃអាកប្បកិរិយា។

### ប្រើមូឌុលគ្រឿងចក្រ

SDK ដូចជា Microsoft Agent Framework ផ្តល់មូឌុលដែលបានរួចរាល់ ដូចជា AI connectors, កំណត់ឧបករណ៍ និងការគ្រប់គ្រងអ្នកប្រើ។

**របៀបក្រុមអាចប្រើវា**: ក្រុមអាចជួបជុំគ្រឿងចក្រเหล่านี้យ៉ាងរហ័ស ដើម្បីបង្កើតគំរូប្រតិបត្តិការដោយមិនចាំបាច់ចាប់ផ្តើមពីគ្មានអ្វីទេ ដែលអនុញ្ញាតឲ្យវាយតម្លៃ និងលើកឡើងល្បឿនបាន។

**របៀបវាដំណើរការជាក់ស្តែង**: អ្នកអាចប្រើមូឌុលពិចារណារួចជាស្រេចដើម្បីចាប់យកព័ត៌មានពីការបញ្ចូលរបស់អ្នកប្រើ, មូឌុលម៉េមូរីសម្រាប់ផ្ទុក និងយកទិន្នន័យ, ហើយម៉ាស៊ីនបង្កើតការបញ្ចូលឆ្លើយដើម្បីផ្សព្វផ្សាយជាមួយអ្នកប្រើ, សំណុំបែបបទដែលមិនចាំបាច់បង្កើតពីដើម។

**កូដឧទាហរណ៍**។ ចង់មើលឧទាហរណ៍ពីរបៀបប្រើ Microsoft Agent Framework ជាមួយ `FoundryChatClient` ដើម្បីឲ្យម៉ូដែលឆ្លើយតបទៅនឹងការបញ្ចូលរបស់អ្នកប្រើដោយហៅឧបករណ៍៖

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

អ្វីដែលអ្នកអាចមើលឃើញពីឧទាហរណ៍នេះគឺរបៀបដែលអ្នកអាចប្រើ មូឌុលពិចារណារួចទាំងនេះ ដើម្បីយកព័ត៌មានសំខាន់ៗអំពីតំបន់ដើម ដែលគោលដៅ និងថ្ងៃដែលបានស្នើសុំពីអ្នកប្រើ។ វិធីសាស្រ្តម៉ូឌុលនេះអនុញ្ញាតឲ្យអ្នកផ្តោតលើរបៀបប្រតិបត្ដិការថ្នាក់ខ្ពស់។

### ប្រើឧបករណ៍សហការនិងគ្រប់គ្រង

ស៊ុមដូចជា Microsoft Agent Framework ជួយឲ្យបង្កើតអ្នកប្រើច្រើនរួមគ្នាបាន។

**របៀបក្រុមអាចប្រើវា**: ក្រុមអាចរចនាអ្នកប្រើជាមួយតួនាទី និងបេសកកម្មជាក់លាក់ ដើម្បីបង្កើត និងអភិវឌ្ឍដំណើរការសហការនិងលើកសមត្ថភាពសរុបរបស់ប្រព័ន្ធ។

**របៀបវាដំណើរការជាក់ស្តែង**: អ្នកអាចបង្កើតក្រុមអ្នកប្រើ ដែលនីមួយៗមានមុខងារពិសេសដូចជា ការទាញយកទិន្នន័យ, វិភាគ, ឬការធ្វើសេចក្តីសម្រេច។ អ្នកប្រើเหล่านี้អាចទំនាក់ទំនងនិងចែករំលែកព័ត៌មាន ដើម្បីសម្រេចគោលបំណងរួម ដូចជាពីរបប្រើសំណួរអ្នកប្រើ ឬបញ្ចប់បេសកកម្ម។

**កូដឧទាហរណ៍ (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

អ្វីដែលអ្នកឃើញនៅក្នុងកូដមុនគឺរបៀបដែលអ្នកអាចបង្កើតបេសកកម្មមួយដែលរួមបញ្ចូលអ្នកប្រើច្រើនជាមួយគ្នាដើម្បីវិភាគទិន្នន័យ។ អ្នកប្រើនីមួយៗអនុវត្តមុខងារពិសេស ហើយបេសកកម្មត្រូវបានអនុវត្តតាមការសម្របសម្រួលអ្នកប្រើដើម្បីសម្រេចលទ្ធផលដែលចង់បាន។ ដោយបង្កើតអ្នកប្រើដែលមានតួនាទីពិសេស អ្នកអាចបង្កើនប្រសិទ្ធភាពការងារ និងការអនុវត្ត។

### រៀនពេលវេលាពិត

ស៊ុមអភិវឌ្ឍន៍ផ្តល់សមត្ថភាពយល់ដឹងបរិបទ និងសម្របសម្រួលក្នុងពេលវេលាពិត។

**របៀបក្រុមអាចប្រើវា**: ក្រុមអាចអនុវត្តរង្វិលតបតង ដែលអ្នកប្រើរៀនពីការអន្តរកម្ម ហើយកែសម្រួលអាកប្បកិរិយារបស់ពួកគេ ដើម្បីបង្កើតប្រសិទ្ធភាពនៃសមត្ថភាពជាបន្តបន្តរនិងរក្សាទុកប្រសិទ្ធភាព។

**វាបានដំណើរការយ៉ាងដូចម្តេចនៅក្នុងការអនុវត្ត**៖ អ្នកតំណាងអាចវិភាគមតិប្រើប្រាស់, ទិន្នន័យបរិស្ថាន, និងលទ្ធផលការងារដើម្បីធ្វើបច្ចុប្បន្នភាពមូលដ្ឋានចំណេះដឹងរបស់ពួកគេ, កែប្រែអាល់ហ្គូរីធម៍សម្រេចចិត្ត, ហើយបង្កើតប្រសិទ្ធភាពល្អប្រសើរឡើងនៅក្នុងរយៈពេលវែង។ ដំណើរការសិក្សាបន្តការនេះអនុញ្ញាតឲ្យអ្នកតំណាងតម្រូវតាមលក្ខខណ្ឌផ្លាស់ប្តូរនិងចំណូលចិត្តរបស់អ្នកប្រើ, ជួយបង្កើនប្រសិទ្ធភាពសរុបនៃប្រព័ន្ធ។

## តើខុសគ្នាអ្វីខ្លះរវាង Microsoft Agent Framework និង Microsoft Foundry Agent Service?

មានវិធីជាច្រើនក្នុងការប្រៀបធៀបវិធីសាស្ត្រទាំងនេះ ប៉ុន្តា យើងមកមើលភាពខុសគ្នាសំខាន់ៗខ្លះៗទាក់ទងនឹងការរចនា, សមត្ថភាព, និងករណីប្រើប្រាស់គោលដៅ៖

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ផ្ដល់ឱ្យ SDK ដែលងាយស្រួលសម្រាប់បង្កើតអ្នកតំណាង AI ដោយប្រើ `FoundryChatClient`។ វាអនុញ្ញាតឲ្យអ្នកអភិវឌ្ឍបង្កើតអ្នកតំណាងដែលប្រើម៉ូឌែល Azure OpenAI ជាមួយការហៅឧបករណ៍ក្នុងខ្លួន ការគ្រប់គ្រងការសន្ទនា និងសុវត្ថិភាពកម្រិតសហគ្រាសតាមរយៈអត្តសញ្ញាណ Azure។

**ករណីប្រើប្រាស់**៖ ការបង្កើតអ្នកតំណាង AI ដែលទាន់សម័យសម្រាប់ផលិតកម្ម ជាមួយការប្រើឧបករណ៍, ដំណើរការបន្តជាច្រើនជំហាន, និងសេណារីយ៉ូការតភ្ជាប់សហគ្រាស។

នេះជាគំនិតសំខាន់ៗមួយចំនួននៃ Microsoft Agent Framework៖

- **Agents**។ អ្នកតំណាងត្រូវបានបង្កើតតាម `FoundryChatClient` ហើយកំណត់រចនាសម្ព័ន្ធជាមួយឈ្មោះ, សេចក្តីណែនាំ និងឧបករណ៍។ អ្នកតំណាងអាច:
  - **ដំណើរការសាររបស់អ្នកប្រើប្រាស់** ហើយបង្កើតចម្លើយដោយប្រើម៉ូឌែល Azure OpenAI។
  - **ហៅឧបករណ៍** ដោយស្វ័យប្រវត្តិក្នុងសេចក្តីរាប់សន្ទនា។
  - **ថែរក្សាភាពសុីជម្រៅនៃសន្ទនា** តាមរយៈច្រើនការប្រាស្រ័យទាក់ទង។

  នេះគឺជាឧទាហរណ៍កូដបង្ហាញពីរបៀបបង្កើតអ្នកតំណាង៖

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Tools**។ បែបបទគាំទ្រការកំណត់ឧបករណ៍ជាឧបករណ៍ Python ដែលអ្នកតំណាងអាចហៅដោយស្វ័យប្រវត្តិ។ ឧបករណ៍ត្រូវបានចុះបញ្ជីពេលបង្កើតអ្នកតំណាង។

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **ការ​សម្រប​សម្រួល​អ្នក​តំណាង​ច្រើន**។ អ្នកអាចបង្កើតអ្នកតំណាងជាច្រើនដែលមានជំនាញផ្សេងៗ ហើយ​សម្រប​សម្រួលការងាររបស់ពួកគេ។

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **ការតភ្ជាប់អត្តសញ្ញាណ Azure**។ បែបបទប្រើ `AzureCliCredential` ( ឬ `DefaultAzureCredential` ) សម្រាប់ការផ្តល់សុវត្ថិភាពដោយគ្មានកូនសោ, មិនចាំបាច់គ្រប់គ្រងកូនសោ API តាមផ្ទាល់។

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (មុននេះគេស្គាល់ថា Azure AI Agent Service) គឺជាវេទិកាគ្រប់គ្រងសម្រាប់បង្កើត, បញ្ចេញ, និងពង្រីកអ្នកតំណាង។ វាគាំទ្រអ្នកតំណាងប្រើវិចារណ័ការ, អ្នកតំណាងប្រើសំឡេង, និងអ្នកតំណាងត្រូវតែផ្ដល់សេវា ជាមួយម៉ូឌែលនិងឧបករណ៍ពី Microsoft Foundry។

Foundry ផ្ដល់សេវាអត្តសញ្ញាណ, ការពង្រីក, និងការមើលទៅមុខ។ ប្រភេទអ្នកតំណាងដែលអ្នកជ្រើសកំណត់ថា Foundry គ្រប់គ្រងកំណត់បញ្ជាឬដំណើរការកូដអ្នកតំណាងផ្ទាល់ខ្លួនរបស់អ្នក។

មេរៀននេះប្រើ Microsoft Agent Framework ជាមួយ Foundry Agent Service V2។ បញ្ចេញកូដបែបបទរបស់អ្នកជាអ្នកតំណាងអាចផ្គត់ផ្គង់ពេលអ្នកចង់មានលំនៅគ្រប់គ្រងដោយ Foundry។

ស្ថានភាពមើលជាមុនអាស្រ័យលើសមត្ថភាព។ Microsoft Copilot harness (មើលជាមុន) គឺជាកម្មវិធីរត់បន្ថែមជាជម្រើស មិនមែនជាស្ថានភាពនៃសេវាកម្មសរុបទេ។

កូដ SDK និងគំនិត thread/run ខាងក្រោមបង្ហាញ API នៃសេវា Agent ចាស់ មិនមែន API V2 Responses របស់មេរៀនទេ។ សូមប្រើឯកសារជាក់ស្ដែង [current prompt-agent documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) សម្រាប់ម៉ូឌែលនោះ។ ឧទាហរណ៍ចាស់បង្កើតអ្នកតំណាងជាមួយឧបករណ៍ដែលបានកំណត់ដោយអ្នកប្រើ៖

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### គំនិតស្នូល

Microsoft Foundry Agent Service មានគំនិតស្នូលដូចខាងក្រោម៖

- **Agent**។ Microsoft Foundry Agent Service សំរបសំរួលជាមួយ Microsoft Foundry។ ខាងក្នុង Microsoft Foundry, អ្នកតំណាង AI ដំណើរការជាមីក្រូសេវាជាឆ្លាតវៃ ដែលអាចប្រើសម្រាប់ឆ្លើយសំណួរ (RAG), ធ្វើសកម្មភាព, ឬស្វ័យប្រវត្តិដំណើរការការងារពេញលេញ។ វាធ្វើបានដោយបញ្ចូលអំណាចនៃម៉ូឌែល AI បង្កើតជាមួយឧបករណ៍ដែលអនុញ្ញាតឲ្យចូលដំណើរការទិន្នន័យពិភពលោកពិត។ នេះគឺជាឧទាហរណ៍អ្នកតំណាង៖

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    ក្នុងឧទាហរណ៍នេះ អ្នកតំណាងត្រូវបានបង្កើតជាមួយម៉ូឌែល `gpt-5-mini`, ឈ្មោះ `my-agent`, និងសេចក្តីណែនាំ `You are helpful agent`។ អ្នកតំណាងមានឧបករណ៍និងធនធានសម្រាប់អនុវត្តភាសាកូដ។

- **Thread និងសារ**។ Thread គឺជាគំនិតសំខាន់មួយទៀត។ វាទំនាក់ទំនងនឹងសន្ទនា ឬការប្រាស្រ័យមួយរវាងអ្នកតំណាង និងអ្នកប្រើប្រាស់។ Threads អាចប្រើសម្រាប់តាមដានការរីកចម្រើននៃសន្ទនា, រក្សាទុកព័ត៌មានបរិបទ, និងគ្រប់គ្រងស្ថានភាពនៃការប្រាស្រ័យទាក់ទង។ នេះគឺជាឧទាហរណ៍ thread៖

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    ក្នុងកូដមុននោះ, thread ត្រូវបានបង្កើត។ បន្ទាប់មកមានការផ្ញើសារមួយទៅ thread។ ដោយហៅ `create_and_process_run` គឺសុំឲ្យអ្នកតំណាងអនុវត្តការងារលើ thread។ ចុងក្រោយ សារត្រូវបានយកចូល និងកត់ត្រាទៅមើលចម្លើយពីអ្នកតំណាង។ សារទាំងនោះបង្ហាញពីការរីកចម្រើននៃការសន្ទនារវាងអ្នកប្រើ និងអ្នកតំណាង។ វាសំខាន់ផងដែរ ដើម្បីយល់ថាសារ អាចមានប្រភេទផ្សេងៗដូចជា អត្ថបទ រូបភាព ឬឯកសារ នេះមានន័យថាការងាររបស់អ្នកតំណាងបានបង្កើតឧទាហរណ៍ រូបភាព ឬចម្លើយអត្ថបទ។ ជាអ្នកអភិវឌ្ឍ អ្នកអាចប្រើព័ត៌មាននេះដើម្បីបរាជ័យបន្ថែមលើចម្លើយ ឬបង្ហាញវាឲ្យអ្នកប្រើ។

- **សម្របសម្រួលជាមួយ Microsoft Agent Framework**។ Microsoft Foundry Agent Service ដំណើរការឲ្យទៅល្អជាមួយ Microsoft Agent Framework ដែលមានន័យថាអ្នកអាចបង្កើតអ្នកតំណាងដោយប្រើ `FoundryChatClient` ហើយផ្សាយពាណិជ្ជកម្មតាមរយៈ Agent Service សម្រាប់សេណារីយ៉ូផលិតកម្ម។

**ករណីប្រើប្រាស់**៖ Microsoft Foundry Agent Service គឺរចនាសម្រាប់កម្មវិធីសហគ្រាសដែលតម្រូវឲ្យមានការបញ្ចេញយ៉ាងសុវត្ថិភាព, អាចពង្រីកបាន, និងផ្លាស់ប្តូរបានដោយផ្តល់អាជីវកម្ម AI agent។

## តើខុសគ្នាអ្វីចំខ្លាំងរវាងវិធីសាស្ត្រទាំងនេះ?
 
វាហាក់ដូចជាមានការអូរអំពង់គ្នា ប៉ុន្តាយើងមានភាពខុសគ្នាសំខាន់ៗផ្សេងៗតាមរយៈការរចនា, សមត្ថភាព, និងករណីប្រើប្រាស់គោលដៅ៖
 
- **Microsoft Agent Framework (MAF)**៖ ជា SDK ដែលមានភាពស្រេចសម្រាប់ផលិតកម្មក្នុងការបង្កើតអ្នកតំណាង AI។ វាបញ្ចូល API ងាយស្រួលសម្រាប់បង្កើតអ្នកតំណាងជាមួយការហៅឧបករណ៍, ការគ្រប់គ្រងសន្ទនា និងការតភ្ជាប់អត្តសញ្ញាណ Azure។
- **Microsoft Foundry Agent Service**៖ ជាវេទិកានិងសេវាកម្មបញ្ចេញក្នុង Microsoft Foundry សម្រាប់អ្នកតំណាង។ វាបញ្ជូនភាពភ្ជាប់ក្នុងក្នុងសេវាដូចជា Azure OpenAI, Azure AI Search, Bing Search និងការប្រតិបត្តិកូដ។
 
វានៅតែមិនប្រាកដថាត្រូវជ្រើសរើសនោះទេ?

### ករណីប្រើប្រាស់
 
យើងសូមជួយអ្នកដោយពិនិត្យករណីប្រើប្រាស់ធម្មតាខ្លះៗ៖
 
> សំណួរ៖ ខ្ញុំកំពុងបង្កើតកម្មវិធីអ្នកតំណាង AI សម្រាប់ផលិតកម្ម ហើយចង់ចាប់ផ្តើមបានរហ័ស
>

> ចម្លើយ៖ Microsoft Agent Framework ជាជម្រើសល្អ។ វាបញ្ចូល API ដែលសាមញ្ញ មានរចនាបថ Pythonic តាមរយៈ `FoundryChatClient` អនុញ្ញាតឲ្យអ្នកកំណត់អ្នកតំណាងជាមួយឧបករណ៍និងសេចក្តីណែនាំក្នុងបន្ទាត់កូដតិចបំផុត។

> សំណួរ៖ ខ្ញុំត្រូវការការចាក់ផ្សាយកម្រិតសហគ្រាសជាមួយការតភ្ជាប់ Azure ដូចជា Search និងប្រតិបត្តិកូដ
>
> ចម្លើយ៖ Microsoft Foundry Agent Service ត្រូវបំផុត។ វាជាសេវាវេទិកាដែលផ្ដល់សមត្ថភាពក្នុងខ្លួនសម្រាប់ម៉ូឌែលជាច្រើន, Azure AI Search, Bing Search និង Azure Functions។ វាងាយស្រួលក្នុងការបង្កើតអ្នកតំណាងនៅក្នុងស្ថានីយ Foundry ហើយបញ្ចេញពេលបន្ដិច។
 
> សំណួរ៖ ខ្ញុំនៅតែស្មើរមិនច្បាស់, សូមផ្ដល់ជ្រើសរើសតែមួយ។
>
> ចម្លើយ៖ ចាប់ផ្តើមដោយ Microsoft Agent Framework ដើម្បីបង្កើតអ្នកតំណាងរបស់អ្នក ហើយបន្ទាប់មកប្រើ Microsoft Foundry Agent Service ពេលអ្នកត្រូវការផ្សាយ និងពង្រីកក្នុងផលិតកម្ម។ វិធីសាស្ត្រនេះអនុញ្ញាតឲ្យអ្នកបន្តកែលម្អលំនាំអ្នកតំណាងឲ្យរហ័ស ខណៈពេលមានផ្លូវច្បាស់ទៅកាន់ការចាក់ផ្សាយកម្រិតសហគ្រាស។
 
យើងសង្ខេបភាពខុសគ្នាសំខាន់ៗក្នុងតារាង៖

| Framework | ចំណុចផ្ដោត | គំនិតស្នូល | ករណីប្រើប្រាស់ |
| --- | --- | --- | --- |
| Microsoft Agent Framework | អង្គភាព SDK សម្រាប់ភ្នាក់ងារដែលមានការហៅឧបករណ៍យ៉ាងរលូន | ភ្នាក់ងារ, ឧបករណ៍, អត្តសញ្ញាណ Azure | ការសាងសង់ភ្នាក់ងារ AI, ការប្រើប្រាស់ឧបករណ៍, សៀវភៅបម្រើជាច្រើនជំហាន |
| Microsoft Foundry Agent Service | ម៉ូដែលបត់បែនបាន, សុវត្ថិភាពសម្ព័ន្ធអាជីវកម្ម, ការបង្កើតកូដ, ការហៅឧបករណ៍ | ភាពចម្លែក, ការសហប្រតិបត្តិ, ការរៀបចំដំណើរការ | ការដាក់ចេញភ្នាក់ងារ AI ដែលមានសុវត្ថិភាព, អាចវែងពង្រីក និងបត់បែនបាន |

## ប្រភេទភ្នាក់ងារ Microsoft មើលតែមួយភ្នែក

Microsoft ចាត់ថ្នាក់ភ្នាក់ងារតាមវេទិកា ដូច្នេះពាក្យដូចគ្នាអាចពន្យល់ជម្រើសផ្សេងៗគ្នា។ ចាប់ផ្តើមជាមួយសំណួរមួយ៖ **តើនរណាជាម្ចាស់ការរៀបចំ និងពេលដំណើរការ — Microsoft ឬ អ្នក?** ការរៀបចំមានន័យថាការប្រាប់ថាតើអ្វីត្រូវធ្វើបន្ត៖ ហៅម៉ូដែល, ប្រើឧបករណ៍, ឬបញ្ជូនការរួមការងារ។ ពេលដំណើរការជាបរិយាកាសដែលបំពេញជំហានទាំងនោះ។

រក្សាសំណួរនេះបំបែកពីប្រភេទភ្នាក់ងារតាមរបៀបអាកប្បកិរិយាក្នុងមេរៀន ០១។ ជំនួយការធ្វើដំណើរដោយផ្អែកលើគោលបំណងអាចប្រើបណ្តាវេទិកា Microsoft ចម្រុះបាន។ នៅទីនេះ អ្នកកំពុងជ្រើសរើសវិធីសាស្រ្តសាងសង់និងដំណើរការវា មិនមែនផ្លាស់ប្តូរកោលបំណងរបស់វាទេ។ សម្រេចលើចំនួនការអនុវត្តន៍នៃភ្នាក់ងារដែលអ្នកត្រូវការជាម្ចាស់ជាមុន បន្ទាប់មកប្រៀបធៀបជម្រើសវេទិកា។

### Microsoft 365 Copilot

ប្រសិនបើអ្នកប្រើប្រាស់ធ្វើការ​ក្នុង Microsoft 365 Copilot, ជ្រើសរើសរវាងការពង្រីកម៉ាស៊ីនរបស់ Copilot ឬភ្ជាប់ភ្នាក់ងារជាមួយម៉ាស៊ីនផ្ទាល់ខ្លួន។ វិធីទាំងពីរអាចដាក់ភ្នាក់ងារជាចំណុចដែលមនុស្សធ្វើការ; ខុសគ្នាសំខាន់គឺនរណាដែលគ្រប់គ្រងម៉ូដែលនិងការរៀបចំ។

| ប្រភេទ | វាជាអ្វី | នរណាដំណើរការ | សាងសង់ជាមួយ |
| --- | --- | --- | --- |
| ភ្នាក់ងារបញ្ជាក់ | បន្ថែមបទបញ្ជា, ចំណេះដឹង និងសកម្មភាពរបស់អ្នកទៅកាន់អ្នករៀបចំនិងម៉ូដែលរបស់ Copilot។ ទទួលយកសុវត្ថិភាព Microsoft 365, ធានាប្រកបដោយគោលការណ៍ និងទាមទារវិជ្ជាជីវៈ AI។ | Microsoft ដំណើរការម៉ាស៊ីននៅ Microsoft 365។ មិនចាំបាច់ផ្ដល់ទីតាំងភ្នាក់ងារបន្ថែមទេ។ | Agent Builder ឬ Copilot Studio; Work IQ Dev Tools គឺជាការផ្តល់អនុសាសន៍បច្ចុប្បន្នសម្រាប់សេណារីយោពិធីកូដគាំទ្រ។ |
| ភ្នាក់ងារម៉ាស៊ីនផ្ទាល់ខ្លួន | អនុញ្ញាតឲ្យជ្រើសរើសម៉ូដែល, ការរៀបចំ, ចំណេះដឹង និងជំនាញសម្រាប់សេណារីយោស្មុគស្មាញ, អូតូច, ឬភ្នាក់ងារជាមួយភ្នាក់ងារ។ | ម៉ាស៊ីនដែលអ្នកជ្រើសរើសដំណើរការខាងក្រៅការរៀបចំនៅក្នុង Copilot។ ដំណោះស្រាយផ្ទាល់ខ្លួនត្រូវការចំណុះខាងក្រៅ Microsoft 365; Copilot Studio ផ្តល់ជម្រើសដែលមានការត្រួតគ្រង។ | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework។ |

កុំជ្រើសតែដោយមើលពីកម្មវិធីដែលភ្នាក់ងារ​បង្ហាញ។ បទពិសោធន៍ Teams ឫ Outlook មិនមែនមានន័យថាជាភ្នាក់ងារបញ្ជាក់ទេ។ ប្រសិនបើអ្នកត្រូវការម៉ូដែល និងការរៀបចំផ្ទាល់ខ្លួននៅពីក្រោយបទពិសោធន៍នោះ សូមពិចារណាភ្នាក់ងារម៉ាស៊ីនផ្ទាល់ខ្លួនជំនួស។ ជាមួយម៉ាស៊ីនផ្ទាល់ខ្លួន អ្នកក៏ទទួលខុសត្រូវក្នុងការធានាថាដំណោះស្រាយរបស់អ្នកបំពេញសុវត្ថិភាពការអនុវត្តតាមគោលការណ៍ និងទាមទារវិជ្ជាជីវៈ AI ផងដែរ។

### Microsoft Foundry Agent Service

នៅលើ Azure, Foundry Agent Service ផ្តល់ជម្រើសស្មើគ្នារវាងការកំណត់រចនាសម្ព័ន្ធ និងកូដ។ ជ្រើសរើសភ្នាក់ងារបញ្ជាបើចំណាំ, ម៉ូដែលនិងឧបករណ៍ពណ៌នាអ្វីដែលអ្នកត្រូវការ។ ជ្រើសរើសភ្នាក់ងារត្រូវបានផ្ដល់តំណភ្ជាប់បើកម្មវិធីរបស់អ្នកត្រូវការផ្ដល់​នូវស៊ុម​ និងការរៀបចំ។

| ប្រភេទ | វាជាអ្វី | នរណាដំណើរការ | ជ្រើសរើសពេលណា |
| --- | --- | --- | --- |
| ភ្នាក់ងារបញ្ជា | ការកំណត់រចនាសម្ព័ន្ធមានជំនាន់របស់ម៉ូដែល, បញ្ជា និងឧបករណ៍, ហៅតាម Responses API។ | Foundry ដំណើរការការរៀបចំ និងពេលដំណើរការ។ | អ្នកចង់បានមធ្យោបាយលឿនបំផុតដោយគ្មានការដាក់អំពើ​កូដរៀបចំ។ |
| ភ្នាក់ងារបញ្ជាបទសំលេង | ភ្នាក់ងារបានភ្ជាប់បន្សំតាមពេលវេលាបទសំលេងដោយ Voice Live។ | Foundry គ្រប់គ្រងការរៀបចំបទសំលេង។ | អ្នកត្រូវការការប្រាស្រ័យទាក់ទងដោយប្រើសំលេងដោយគ្មានការផ្ដល់ទីតាំងការរៀបចំបទសំលេង។ |
| ភ្នាក់ងារត្រូវបានផ្ដល់ដំណើរការ | កូដ និងស៊ុមរបស់អ្នក ដូចជា Microsoft Agent Framework ឬ LangGraph ដំណើរការនៅក្នុងកុងតឺន័រ។ | អ្នកជាម្ចាស់ហេតុផលភ្នាក់ងារ; Foundry ផ្ដល់ចំណុចចុងក្រោយ, អត្តសញ្ញាណ, ការពង្រីក និងការតាមដាន។ | អ្នកត្រូវការស៊ុមផ្ទាល់ខ្លួន, មូលដ្ឋាន, មធ្យមសេដ្ឋកិច្ច ឬការរៀបចំគ្រប់គ្រងភ្នាក់ងារជាច្រើន។ នេះជាច្រកចេញសម្រាប់កូដ Agent Framework នៃមេរៀន។ |

ការហៅ Foundry មិនតម្រូវឲ្យមានភ្នាក់ងារដែលបានរក្សាទុកទេ។ ហៅ Responses API ដោយផ្ទាល់ប្រសិនបើកម្មវិធីរបស់អ្នកផ្គត់ផ្គង់ម៉ូដែល បញ្ជា និងឧបករណ៍នៅលើសំណើរ។ រក្សាជម្រើសនេះឲ្យខុសពីភ្នាក់ងារបញ្ជារដែលបានរក្សាទុក៖ ការបញ្ជាក់ភ្នាក់ងារស្ថិតនៅក្នុងកម្មវិធីរបស់អ្នក មិនមែនជាទ្រព្យសម្បត្តិភ្នាក់ងារដែលមានជំនាន់ក្នុង Foundry ទេ។

> [!NOTE]
> ការចេញបទបញ្ជារបស់ Foundry (ក្នុងការមើលមុន) បានបញ្ឈប់នៅថ្ងៃទី ១ ធ្នូ ២០២៦។ ប្រើការរៀបចំដោយកូដជាមួយ Microsoft Agent Framework ជំនួស។ ការចេញនេះមិនមានឥទ្ធិពលលើការរៀបចំពីកូដនៅក្នុងភ្នាក់ងារត្រូវបានផ្ដល់ដំណើរការ។ មើល [មគ្គុទេសក៍បម្លែងសៀវភៅបម្រើ](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)។

### Microsoft Copilot harness — មិនមែនជាប្រភេទភ្នាក់ងារថ្មីទេ តែជាពេលដំណើរការ

Harness ជាម៉ាស៊ីននៅជុំវិញម៉ូដែលដែលដំណើរការជំណុំរបស់ភ្នាក់ងារ។ **Microsoft Copilot harness (ក្នុងការមើលមុន)** សម្រេចជំហានបន្ទាប់នៅពេលដំណើរការ, ហៅឧបករណ៍, អនុវត្តជំនាញ, ធ្វើការជាមួយឯកសារនៅក្នុង sandbox, និងផ្ដល់ភារកិច្ចដល់ភ្នាក់ងារជាប់ខ្នង។ Microsoft ដំណើរការជំនុំ និង sandbox នោះ; អ្នកផ្គត់ផ្គង់ចំណេះដឹង, ជំនាញ និងឧបករណ៍។

**នៅក្នុង Foundry (ការមើលមុនសាធារណៈ)**, ប្រកាសនៅថ្ងៃទី ២៨ តុលា ២០២៦, harness ជាពេលដំណើរការជាជម្រើសសម្រាប់ភ្នាក់ងារបញ្ជា។ ធនធានរបស់អ្នកនៅជាភ្នាក់ងារបញ្ជា ហើយអ្នកនៅតែហៅវាតាម Responses API។ ការជ្រើសរើសពេលដំណើរការនេះមិនបំឡាស់រូបរាងភ្នាក់ងាររបស់អ្នកជាភ្នាក់ងារត្រូវបានផ្ដល់ដំណើរការ។

វាបន្ថែមឧបករណ៍ប្រព័ន្ធឯកសារ, shell, web-fetch និងប្រភេទជំនួយសប៊ារ ស្របតាមឧបករណ៍ MCP និងជំនាញដែលអាចប្រើឡើងវិញបានដាក់ជាផ្នែក `SKILL.md`។ ការសន្ទនារៀងរាល់តូចៗទទួលបាន workspace sandbox បំបែកផ្សេងគ្នា។ តភ្ជាប់គំនិតនេះទៅ [context engineering ក្នុងមេរៀន 12](../12-context-engineering/README.md): ជំនាញផ្តល់នូវនីតិវិធីអាចប្រើឡើងវិញ និងបរិបទគាំទ្រសម្រាប់ការងាររបស់ភ្នាក់ងារ។

**នៅក្នុង Copilot Studio (ការមើលមុន)**, harness ជាជម្រើសមួយជំនួសសម្រាប់ harness ស្តង់ដារ។ ពណ៌នាភ្នាក់ងារជាភាសាធម្មតា មិនមែនសរសេរប្រធានបទសន្ទនា​ផ្ទាល់ខ្លួន។ ជំនាញជំនួសឧបករណ៍បញ្ជា, hooks ជំនួសប្រធានបទ, និង interpreter កូដត្រូវបានបញ្ចូល។ Memory (ការមើលមុន) បន្ថែមបរិបទពីការ​ពិភាក្សាមុន; សូមពិនិត្យ [មេរៀន 13](../13-agent-memory/README.md) សម្រាប់គំនិតអនុស្សាវរីយ៍មូលដ្ឋាន។ ការសាងសង់, ការសាកល្បង, ការវាយតម្លៃ និងការប្រើប្រាស់ភ្នាក់ងារនេះអាចប្រើប្រាស់ Copilot Credits តាមវិធីចាប់វិញផ្អែកលើការប្រើប្រាស់។

ពិនិត្យដែនកំណត់ការមើលមុនមុនពេលជ្រើសរើសវា។ នៅ Foundry ជ្រើសរើស harness នៅពេលបង្កើតភ្នាក់ងារ; អ្នកមិនអាចផ្លាស់ប្ដូរភ្នាក់ងារដែលមានស្រាប់បានទេ ហើយការយកម៉ូដែលផ្ទាល់ខ្លួនមកប្រើមិនគាំទ្រ។ នៅ Copilot Studio អ្នកក៏ជ្រើសរើសនៅពេលបង្កើតផងដែរ ប៉ុន្តែឯកសារបច្ចុប្បន្នគាំទ្រការបង្កើតភ្នាក់ងារដែលមាន harness ពីភ្នាក់ងារដែលមាន harness ស្តង់ដារ; មិនគាំទ្រការផ្ទេរត្រឡប់វិញ។ កុំយល់ឲ្យថាវេទិកាទាំងពីរមានជម្រើសបម្លែងស្មើគ្នា។ Microsoft មិនផ្តល់អនុសាសន៍ harness preview របស់ Foundry សម្រាប់ការងារផលិតទេ។

### តើខ្ញុំគួរជ្រើសរើសអ្វី?

> សំណួរ៖ ភ្នាក់ងាររបស់ខ្ញុំរស់នៅក្នុង Teams ឬ Outlook ហើយខ្ញុំចង់ឲ្យ Microsoft ដំណើរការពីរបៀបទាំងអស់។
>
> ចម្លើយ៖ ជ្រើសរើសភ្នាក់ងារបញ្ជាក់ដោយប្រើម៉ាស៊ីនរបស់ Microsoft 365 Copilot។

> សំណួរ៖ ខ្ញុំចង់បានភ្នាក់ងារដែលគ្រប់គ្រងលឿនបំផុតនៅ Azure។
>
> ចម្លើយ៖ ចាប់ផ្តើមជាមួយភ្នាក់ងារបញ្ជា Foundry។

> សំណួរ៖ ភ្នាក់ងារបញ្ជារបស់ខ្ញុំត្រូវការការងារជាច្រើន​ជំហាន, ឯកសារ, ឧបករណ៍ និងជំនាញ, និងការមើលមុនគឺយល់ព្រម។
>
> ចម្លើយ៖ ពិចារណាភ្នាក់ងារបញ្ជាជាមួយ Microsoft Copilot harness (ការមើលមុន)។

> សំណួរ៖ ខ្ញុំត្រូវការស៊ុមផ្ទាល់ខ្លួន, មូលដ្ឋាន, មធ្យមសេដ្ឋកិច្ច ឬការរៀបចំគ្រប់គ្រងភ្នាក់ងារជាច្រើន។
>
> ចម្លើយ៖ ជ្រើសរើសភ្នាក់ងារត្រូវបានផ្ដល់ដំណើរការ Foundry។

> សំណួរ៖ ខ្ញុំត្រូវការម៉ូដែល និងការរៀបចំផ្ទាល់ខ្លួន ប៉ុន្តែអ្នកប្រើប្រាស់ជួបភ្នាក់ងារនៅ Microsoft 365 Copilot។
>
> ចម្លើយ៖ ជ្រើសរើសភ្នាក់ងារម៉ាស៊ីនផ្ទាល់ខ្លួន។

ច្បាប់ក្នុងចិត្ត៖ **ចង់ឲ្យ Microsoft ដំណើរការមស្សេ? ភ្នាក់ងារបញ្ជាក់ឬបញ្ជា។ ត្រូវការជាម្ចាស់មស្សេ? ម៉ាស៊ីនផ្ទាល់ខ្លួនឬភ្នាក់ងារត្រូវបានផ្ដល់ដំណើរការ។** នៅទីនេះ "មស្សេ" មានន័យថាការរៀបចំ មិនមែនគ្រាន់តែជាជម្រើសម៉ូដែលទេ។

### ការត្រួតពិនិត្យចំណេះដឹង

**១. តើ Microsoft Copilot harness ជាប្រភេទភ្នាក់ងារថ្មីឬទេ?**

<details>
<summary>ចម្លើយ</summary>

ទេ។ វាជាជម្រើសពេលដំណើរការ; ភ្នាក់ងារបញ្ជា Foundry មិនផ្លាស់ប្ដូរទៅភ្នាក់ងារផ្សេងទេ។
</details>

**២. តើប្រភេទភ្នាក់ងារណានៃ Foundry ដែលដាក់កូដ Microsoft Agent Framework?**

<details>
<summary>ចម្លើយ</summary>

ភ្នកងារត្រូវបានផ្ដល់ដំណើរការ។
</details>

**៣. តើប្រភេទភ្នាក់ងារណានៃ Microsoft 365 ប្រើអ្នករៀបចំរបស់ Copilot?**

<details>
<summary>ចម្លើយ</summary>

ភ្នាក់ងារបញ្ជាក់។
</details>

## តើខ្ញុំអាចរួមបញ្ចូលឧបករណ៍អេកូស៊ីស្តែម Azure របស់ខ្ញុំត្រង់ៗបានទេ ឬតើខ្ញុំត្រូវការដំណោះស្រាយផ្ទាល់ខ្លួន?

ចម្លើយគឺបាទ/ចាស, អ្នកអាចរួមបញ្ចូលឧបករណ៍អេកូស៊ីស្តែម Azure របស់អ្នកដោយផ្ទាល់ជាមួយ Microsoft Foundry Agent Service ជាពិសេស ពោលគឺវាត្រូវបានសាងសង់ដើម្បីធ្វើការ​រួមគ្នានឹងសេវាកម្ម Azure ផ្សេងទៀតបានយ៉ាងរលូន។ អ្នកអាចរួមបញ្ចូល Bing, Azure AI Search, និង Azure Functions ជាឧទាហរណ៍។ មានការរួមបញ្ចូលជ្រៅជាមួយ Microsoft Foundry ផងដែរ។

Microsoft Agent Framework ក៏រួមបញ្ចូលជាមួយសេវាកម្ម Azure តាមរយៈ `FoundryChatClient` និងអត្តសញ្ញាណ Azure ដែលអនុញ្ញាតឲ្យអ្នកហៅសេវាកម្ម Azure ដោយផ្ទាល់ពីឧបករណ៍ភ្នាក់ងាររបស់អ្នក។

## លេខកូដគំរូ

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## តើអ្នកមានសំណួរបន្ថែមអំពី AI Agent Framework ដែរឬទេ?

ចូលរួម [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ដើម្បីជួបជាមួយអ្នករៀនផ្សេងទៀត, ចូលរួមម៉ោងការិយាល័យ និងទទួលបានចម្លើយសម្រាប់សំណួរអំពី AI Agents របស់អ្នក។

## ឯកសារយោង

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">មេរៀនសង្ខេប Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">ប្រៀបធៀបភ្នាក់ងារបញ្ជាក់និងម៉ាស៊ីនផ្ទាល់ខ្លួន Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">មេរៀនសង្ខេប Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">ភ្នាក់ងារបញ្ជានៅ Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">ការប្រើ Microsoft Copilot harness ជាមួយភ្នាក់ងារបញ្ជា (ក្នុងការមើលមុន)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">ការប្រកាស Microsoft Copilot harness នៅ Foundry (28 តុលា 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness នៅ Copilot Studio (ក្នុងការមើលមុន)</a>

## មេរៀនមុន

[ការណែនាំអំពី AI Agents និងករណីប្រើប្រាស់ភ្នាក់ងារ](../01-intro-to-ai-agents/README.md)

## មេរៀនបន្ទាប់

[ការយល់ដឹងអំពីរចនាប័ទ្ម Agentic](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->