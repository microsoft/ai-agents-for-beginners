[![ភ្នាក់ងារ AI ដែលអាចទុកចិត្តបាន](../../../translated_images/km/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(ចុចលើរូបភាពខាងលើ ដើម្បីមើលវីដេអូនៃមេរៀននេះ)_

# ការបង្កើតភ្នាក់ងារ AI ដែលអាចទុកចិត្តបាន

## សេចក្តីណែនាំ

មេរៀននេះនឹងគ្របដណ្តប់លើ៖

- របៀបបង្កើត និងដាក់ឱ្យប្រើប្រាស់ភ្នាក់ងារ AI ដែលមានសុវត្ថិភាព និងប្រសិទ្ធភាព
- ការពិចារណាផ្នែកសុវត្ថិភាពសំខាន់ៗ នៅពេលអភិវឌ្ឍភ្នាក់ងារ AI។
- របៀបរក្សាភាពឯកជននៃទិន្នន័យ និងអ្នកប្រើប្រាស់ នៅពេលអភិវឌ្ឍភ្នាក់ងារ AI។

## គោលដៅនៃការសិក្សា

បន្ទាប់ពីបញ្ចប់មេរៀននេះ អ្នកនឹងដឹងពីរបៀប៖

- កំណត់អត្តសញ្ញាណ និងកាត់បន្ថយហានិភ័យ នៅពេលបង្កើតភ្នាក់ងារ AI។
- អនុវត្តវិធានការសុវត្ថិភាព ដើម្បីធានាថាទិន្នន័យ និងសិទ្ធិចូលប្រើត្រូវបានគ្រប់គ្រងយ៉ាងត្រឹមត្រូវ។
- បង្កើតភ្នាក់ងារ AI ដែលរក្សាភាពឯកជននៃទិន្នន័យ និងផ្តល់បទពិសោធន៍អ្នកប្រើប្រាស់ប្រកបដោយគុណភាព។

## សុវត្ថិភាព

ដំបូង យើងមកពិនិត្យមើលការបង្កើតកម្មវិធីបែបភ្នាក់ងារដែលមានសុវត្ថិភាព។ សុវត្ថិភាពមានន័យថា ភ្នាក់ងារ AI ដំណើរការតាមការរចនា។ ក្នុងនាមជាអ្នកបង្កើតកម្មវិធីបែបភ្នាក់ងារ យើងមានវិធីសាស្ត្រ និងឧបករណ៍ដើម្បីបង្កើនសុវត្ថិភាពឱ្យបានអតិបរមា៖

### ការបង្កើតក្របខណ្ឌសារប្រព័ន្ធ

ប្រសិនបើអ្នកធ្លាប់បង្កើតកម្មវិធី AI ដោយប្រើម៉ូដែលភាសាធំ (LLMs), អ្នកនឹងដឹងពីសារៈសំខាន់នៃការរចនាប្រអប់បញ្ចូលប្រព័ន្ធ ឬសារប្រព័ន្ធដ៏រឹងមាំ។ ប្រអប់បញ្ចូលទាំងនេះកំណត់ច្បាប់មេ សេចក្តីណែនាំ និងគោលការណ៍ណែនាំអំពីរបៀបដែល LLM នឹងធ្វើអន្តរកម្មជាមួយអ្នកប្រើប្រាស់ និងទិន្នន័យ។

ចំពោះភ្នាក់ងារ AI ប្រអប់បញ្ចូលប្រព័ន្ធកាន់តែមានសារៈសំខាន់ ព្រោះភ្នាក់ងារ AI ត្រូវការសេចក្តីណែនាំជាក់លាក់ខ្ពស់ ដើម្បីបំពេញកិច្ចការដែលយើងបានរៀបចំសម្រាប់ពួកវា។

ដើម្បីបង្កើតប្រអប់បញ្ចូលប្រព័ន្ធដែលអាចពង្រីកបាន យើងអាចប្រើក្របខណ្ឌសារប្រព័ន្ធ ដើម្បីបង្កើតភ្នាក់ងារមួយ ឬច្រើននៅក្នុងកម្មវិធីរបស់យើង៖

![ការបង្កើតក្របខណ្ឌសារប្រព័ន្ធ](../../../translated_images/km/system-message-framework.3a97368c92d11d68.webp)

#### ជំហានទី 1៖ បង្កើតសារប្រព័ន្ធមេតា 

ប្រអប់បញ្ចូលមេតានឹងត្រូវបានប្រើដោយ LLM ដើម្បីបង្កើតប្រអប់បញ្ចូលប្រព័ន្ធសម្រាប់ភ្នាក់ងារដែលយើងបង្កើត។ យើងរចនាវាជាគំរូ ដើម្បីឱ្យអាចបង្កើតភ្នាក់ងារច្រើនបានយ៉ាងមានប្រសិទ្ធភាព ប្រសិនបើចាំបាច់។

នេះជាឧទាហរណ៍នៃសារប្រព័ន្ធមេតាដែលយើងនឹងផ្តល់ឱ្យ LLM៖

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ជំហានទី 2៖ បង្កើតប្រអប់បញ្ចូលមូលដ្ឋាន

ជំហានបន្ទាប់គឺបង្កើតប្រអប់បញ្ចូលមូលដ្ឋាន ដើម្បីពណ៌នាអំពីភ្នាក់ងារ AI។ អ្នកគួរបញ្ចូលតួនាទីរបស់ភ្នាក់ងារ កិច្ចការដែលភ្នាក់ងារនឹងបំពេញ និងការទទួលខុសត្រូវផ្សេងទៀតរបស់ភ្នាក់ងារ។

នេះជាឧទាហរណ៍៖

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ជំហានទី 3៖ ផ្តល់សារប្រព័ន្ធមូលដ្ឋានទៅ LLM

ឥឡូវនេះ យើងអាចបង្កើនប្រសិទ្ធភាពសារប្រព័ន្ធនេះ ដោយផ្តល់សារប្រព័ន្ធមេតាជាសារប្រព័ន្ធ និងសារប្រព័ន្ធមូលដ្ឋានរបស់យើង។

វានឹងបង្កើតសារប្រព័ន្ធដែលត្រូវបានរចនាឡើងកាន់តែល្អ សម្រាប់ណែនាំភ្នាក់ងារ AI របស់យើង៖

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### ជំហានទី 4៖ ធ្វើម្តងទៀត និងកែលម្អ

អត្ថប្រយោជន៍នៃក្របខណ្ឌសារប្រព័ន្ធនេះ គឺអាចពង្រីកការបង្កើតសារប្រព័ន្ធសម្រាប់ភ្នាក់ងារច្រើនបានកាន់តែងាយស្រួល ព្រមទាំងកែលម្អសារប្រព័ន្ធរបស់អ្នកតាមពេលវេលា។ ជាទូទៅ សារប្រព័ន្ធដែលដំណើរការល្អសម្រាប់ករណីប្រើប្រាស់ទាំងមូលរបស់អ្នកតាំងពីលើកដំបូង គឺកម្រមានណាស់។ ការអាចធ្វើការកែសម្រួល និងកែលម្អបន្តិចបន្តួច ដោយផ្លាស់ប្តូរសារប្រព័ន្ធមូលដ្ឋាន ហើយដំណើរការវាតាមប្រព័ន្ធ នឹងអនុញ្ញាតឱ្យអ្នកប្រៀបធៀប និងវាយតម្លៃលទ្ធផល។

## ការយល់ដឹងអំពីការគំរាមកំហែង

ដើម្បីបង្កើតភ្នាក់ងារ AI ដែលអាចទុកចិត្តបាន ការយល់ដឹង និងការកាត់បន្ថយហានិភ័យ និងការគំរាមកំហែងចំពោះភ្នាក់ងារ AI របស់អ្នកគឺសំខាន់ណាស់។ សូមពិនិត្យមើលតែផ្នែកខ្លះនៃការគំរាមកំហែងផ្សេងៗចំពោះភ្នាក់ងារ AI និងរបៀបដែលអ្នកអាចរៀបចំផែនការ និងត្រៀមខ្លួនបានកាន់តែប្រសើរ។

![ការយល់ដឹងអំពីការគំរាមកំហែង](../../../translated_images/km/understanding-threats.89edeada8a97fc0f.webp)

### កិច្ចការ និងសេចក្តីណែនាំ

**ការពិពណ៌នា:** អ្នកវាយប្រហារព្យាយាមផ្លាស់ប្តូរសេចក្តីណែនាំ ឬគោលដៅរបស់ភ្នាក់ងារ AI តាមរយៈការបញ្ចូលប្រអប់បញ្ចូល ឬការបំភាន់ធាតុបញ្ចូល។

**វិធានការកាត់បន្ថយ**: អនុវត្តការត្រួតពិនិត្យសុពលភាព និងតម្រងធាតុបញ្ចូល ដើម្បីរកឃើញប្រអប់បញ្ចូលដែលអាចបង្កគ្រោះថ្នាក់ មុនពេលភ្នាក់ងារ AI ដំណើរការវា។ ដោយសារការវាយប្រហារទាំងនេះជាទូទៅតម្រូវឱ្យមានការធ្វើអន្តរកម្មញឹកញាប់ជាមួយភ្នាក់ងារ ការកំណត់ចំនួនវេនក្នុងការសន្ទនាក៏ជាវិធីមួយដើម្បីទប់ស្កាត់ការវាយប្រហារប្រភេទនេះផងដែរ។

### ការចូលប្រើប្រព័ន្ធសំខាន់ៗ

**ការពិពណ៌នា**: ប្រសិនបើភ្នាក់ងារ AI មានសិទ្ធិចូលប្រើប្រព័ន្ធ និងសេវាកម្មដែលផ្ទុកទិន្នន័យរសើប អ្នកវាយប្រហារអាចបំពានលើការទំនាក់ទំនងរវាងភ្នាក់ងារ និងសេវាកម្មទាំងនេះ។ ការវាយប្រហារទាំងនេះអាចជាការវាយប្រហារដោយផ្ទាល់ ឬការប៉ុនប៉ងដោយប្រយោល ដើម្បីទទួលបានព័ត៌មានអំពីប្រព័ន្ធទាំងនេះតាមរយៈភ្នាក់ងារ។

**វិធានការកាត់បន្ថយ**: ភ្នាក់ងារ AI គួរតែមានសិទ្ធិចូលប្រើប្រព័ន្ធតែតាមតម្រូវការចាំបាច់ប៉ុណ្ណោះ ដើម្បីទប់ស្កាត់ការវាយប្រហារប្រភេទនេះ។ ការទំនាក់ទំនងរវាងភ្នាក់ងារ និងប្រព័ន្ធក៏គួរតែមានសុវត្ថិភាពផងដែរ។ ការអនុវត្តការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងការគ្រប់គ្រងសិទ្ធិចូលប្រើ គឺជាវិធីមួយទៀតដើម្បីការពារព័ត៌មាននេះ។

### ការផ្ទុកធនធាន និងសេវាកម្មលើសកម្រិត

**ការពិពណ៌នា:** ភ្នាក់ងារ AI អាចចូលប្រើឧបករណ៍ និងសេវាកម្មផ្សេងៗ ដើម្បីបំពេញកិច្ចការ។ អ្នកវាយប្រហារអាចប្រើសមត្ថភាពនេះ ដើម្បីវាយប្រហារសេវាកម្មទាំងនេះ ដោយផ្ញើសំណើច្រើនក្នុងបរិមាណខ្ពស់តាមរយៈភ្នាក់ងារ AI ដែលអាចបណ្តាលឱ្យប្រព័ន្ធបរាជ័យ ឬចំណាយខ្ពស់។

**វិធានការកាត់បន្ថយ:** អនុវត្តគោលការណ៍ដើម្បីកំណត់ចំនួនសំណើដែលភ្នាក់ងារ AI អាចផ្ញើទៅកាន់សេវាកម្មមួយ។ ការកំណត់ចំនួនវេននៃការសន្ទនា និងសំណើទៅកាន់ភ្នាក់ងារ AI របស់អ្នក ក៏ជាវិធីមួយទៀតដើម្បីទប់ស្កាត់ការវាយប្រហារប្រភេទនេះផងដែរ។

### ការបំពុលមូលដ្ឋានចំណេះដឹង

**ការពិពណ៌នា:** ការវាយប្រហារប្រភេទនេះមិនផ្តោតលើភ្នាក់ងារ AI ដោយផ្ទាល់ទេ ប៉ុន្តែផ្តោតលើមូលដ្ឋានចំណេះដឹង និងសេវាកម្មផ្សេងទៀតដែលភ្នាក់ងារ AI នឹងប្រើ។ វាអាចពាក់ព័ន្ធនឹងការបំផ្លាញទិន្នន័យ ឬព័ត៌មានដែលភ្នាក់ងារ AI នឹងប្រើដើម្បីបំពេញកិច្ចការ ដែលនាំឱ្យមានការឆ្លើយតបលម្អៀង ឬមិនបានគ្រោងទុកចំពោះអ្នកប្រើប្រាស់។

**វិធានការកាត់បន្ថយ:** ធ្វើការផ្ទៀងផ្ទាត់ទិន្នន័យដែលភ្នាក់ងារ AI នឹងប្រើក្នុងលំហូរការងាររបស់វាជាប្រចាំ។ ត្រូវប្រាកដថាការចូលប្រើទិន្នន័យនេះមានសុវត្ថិភាព ហើយមានតែបុគ្គលដែលគួរឱ្យទុកចិត្តប៉ុណ្ណោះដែលអាចផ្លាស់ប្តូរវាបាន ដើម្បីជៀសវាងការវាយប្រហារប្រភេទនេះ។

### កំហុសបន្តជាច្រវាក់

**ការពិពណ៌នា:** ភ្នាក់ងារ AI ចូលប្រើឧបករណ៍ និងសេវាកម្មផ្សេងៗ ដើម្បីបំពេញកិច្ចការ។ កំហុសដែលបង្កឡើងដោយអ្នកវាយប្រហារអាចនាំឱ្យប្រព័ន្ធផ្សេងទៀតដែលភ្នាក់ងារ AI ភ្ជាប់ជាមួយបរាជ័យ ធ្វើឱ្យការវាយប្រហាររីករាលដាលកាន់តែខ្លាំង និងពិបាកដោះស្រាយបញ្ហា។

**វិធានការកាត់បន្ថយ**: វិធីមួយដើម្បីជៀសវាងបញ្ហានេះ គឺឱ្យភ្នាក់ងារ AI ដំណើរការក្នុងបរិស្ថានដែលមានដែនកំណត់ ដូចជាបំពេញកិច្ចការនៅក្នុង Docker container ដើម្បីទប់ស្កាត់ការវាយប្រហារដោយផ្ទាល់លើប្រព័ន្ធ។ ការបង្កើតយន្តការបម្រុង និងតក្កវិជ្ជាសាកល្បងម្តងទៀត នៅពេលប្រព័ន្ធណាមួយឆ្លើយតបដោយមានកំហុស គឺជាវិធីមួយទៀតដើម្បីទប់ស្កាត់ការបរាជ័យរីករាលដាលនៃប្រព័ន្ធ។

## មនុស្សចូលរួមក្នុងដំណើរការ

វិធីដ៏មានប្រសិទ្ធភាពមួយទៀតក្នុងការបង្កើតប្រព័ន្ធភ្នាក់ងារ AI ដែលអាចទុកចិត្តបាន គឺប្រើប្រាស់មនុស្សចូលរួមក្នុងដំណើរការ។ វាបង្កើតលំហូរការងារមួយដែលអ្នកប្រើប្រាស់អាចផ្តល់មតិកែលម្អដល់ភ្នាក់ងារនៅពេលដំណើរការ។ ជាទូទៅ អ្នកប្រើប្រាស់ដើរតួជាភ្នាក់ងារនៅក្នុងប្រព័ន្ធពហុភ្នាក់ងារ ដោយផ្តល់ការអនុម័ត ឬបញ្ឈប់ដំណើរការដែលកំពុងដំណើរការ។

![មនុស្សចូលរួមក្នុងដំណើរការ](../../../translated_images/km/human-in-the-loop.5f0068a678f62f4f.webp)

នេះជាផ្នែកកូដមួយដែលប្រើ Microsoft Agent Framework ដើម្បីបង្ហាញពីរបៀបអនុវត្តគំនិតនេះ៖

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## សេចក្តីសន្និដ្ឋាន

ការបង្កើតភ្នាក់ងារ AI ដែលអាចទុកចិត្តបាន ទាមទារឱ្យមានការរចនាយ៉ាងប្រុងប្រយ័ត្ន វិធានការសុវត្ថិភាពរឹងមាំ និងការកែលម្អជាបន្តបន្ទាប់។ តាមរយៈការអនុវត្តប្រព័ន្ធប្រអប់បញ្ចូលមេតាដែលមានរចនាសម្ព័ន្ធ ការយល់ដឹងអំពីការគំរាមកំហែងដែលអាចកើតមាន និងការប្រើយុទ្ធសាស្ត្រកាត់បន្ថយ អ្នកអភិវឌ្ឍអាចបង្កើតភ្នាក់ងារ AI ដែលមានទាំងសុវត្ថិភាព និងប្រសិទ្ធភាព។ លើសពីនេះ ការបញ្ចូលវិធីសាស្ត្រដែលមានមនុស្សចូលរួមក្នុងដំណើរការ ធានាថាភ្នាក់ងារ AI នៅតែស្របតាមតម្រូវការរបស់អ្នកប្រើប្រាស់ ខណៈពេលកាត់បន្ថយហានិភ័យ។ នៅពេល AI បន្តវិវឌ្ឍ ការរក្សាជំហរសកម្មចំពោះសុវត្ថិភាព ភាពឯកជន និងការពិចារណាផ្នែកសីលធម៌ នឹងក្លាយជាគន្លឹះក្នុងការជំរុញទំនុកចិត្ត និងភាពជឿជាក់លើប្រព័ន្ធដែលដំណើរការដោយ AI។

## គំរូកូដ

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): ការបង្ហាញជាជំហានៗអំពីក្របខណ្ឌសារប្រព័ន្ធនៃប្រអប់បញ្ចូលមេតា។
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): ច្រកអនុម័តមុនសកម្មភាព ការបែងចែកកម្រិតហានិភ័យ និងការកត់ត្រាសវនកម្ម សម្រាប់ភ្នាក់ងារដែលអាចទុកចិត្តបាន។

### មានសំណួរបន្ថែមអំពីការបង្កើតភ្នាក់ងារ AI ដែលអាចទុកចិត្តបានទេ?

ចូលរួមក្នុង [Discord របស់ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ដើម្បីជួបអ្នកសិក្សាផ្សេងទៀត ចូលរួមម៉ោងពិគ្រោះ និងទទួលចម្លើយចំពោះសំណួររបស់អ្នកអំពីភ្នាក់ងារ AI។

## ធនធានបន្ថែម

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI ប្រកបដោយការទទួលខុសត្រូវសម្រាប់ Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">ការវាយតម្លៃ និងការត្រួតពិនិត្យភាពអាចមើលឃើញក្នុង Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">សារប្រព័ន្ធសុវត្ថិភាព</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">គំរូវាយតម្លៃហានិភ័យ</a>

## មេរៀនមុន

[RAG បែបភ្នាក់ងារ](../05-agentic-rag/README.md)

## មេរៀនបន្ទាប់

[លំនាំរចនាសម្រាប់ការធ្វើផែនការ](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->