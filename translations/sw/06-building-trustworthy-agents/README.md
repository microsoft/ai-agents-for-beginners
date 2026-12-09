[![Mawakala wa AI Wanaoaminika](../../../translated_images/sw/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Bofya picha iliyo hapo juu ili kutazama video ya somo hili)_

# Kuunda Mawakala wa AI Wanaoaminika

## Utangulizi

Somo hili litashughulikia:

- Jinsi ya kuunda na kusambaza Mawakala wa AI salama na bora
- Mambo muhimu ya usalama ya kuzingatia unapotengeneza Mawakala wa AI.
- Jinsi ya kudumisha faragha ya data na watumiaji unapotengeneza Mawakala wa AI.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utajua jinsi ya:

- Kutambua na kupunguza hatari unapounda Mawakala wa AI.
- Kutekeleza hatua za usalama ili kuhakikisha data na ufikiaji vinasimamiwa ipasavyo.
- Kuunda Mawakala wa AI wanaodumisha faragha ya data na kutoa matumizi bora kwa mtumiaji.

## Usalama

Kwanza tuangalie jinsi ya kuunda programu salama za mawakala. Usalama unamaanisha kwamba wakala wa AI hufanya kazi jinsi alivyopewa jukumu. Kama waundaji wa programu za mawakala, tuna mbinu na zana za kuongeza usalama kadiri iwezekanavyo:

### Kuunda Mfumo wa Ujumbe wa Mfumo

Ikiwa umewahi kuunda programu ya AI ukitumia Miundo Mikubwa ya Lugha (LLM), unajua umuhimu wa kubuni kidokezo thabiti cha mfumo au ujumbe wa mfumo. Vidokezo hivi huweka kanuni za msingi, maagizo na miongozo ya jinsi LLM itakavyoingiliana na mtumiaji na data.

Kwa Mawakala wa AI, kidokezo cha mfumo ni muhimu zaidi kwa sababu Mawakala wa AI watahitaji maagizo mahususi sana ili kukamilisha kazi tulizowabunia.

Ili kuunda vidokezo vya mfumo vinavyoweza kupanuliwa, tunaweza kutumia mfumo wa ujumbe wa mfumo kujenga wakala mmoja au zaidi katika programu yetu:

![Kuunda Mfumo wa Ujumbe wa Mfumo](../../../translated_images/sw/system-message-framework.3a97368c92d11d68.webp)

#### Hatua ya 1: Unda Ujumbe wa Meta wa Mfumo 

Kidokezo cha meta kitatumiwa na LLM kutengeneza vidokezo vya mfumo kwa mawakala tunaowaunda. Tunakibuni kama kiolezo ili tuweze kuunda mawakala wengi kwa ufanisi ikihitajika.

Huu hapa ni mfano wa ujumbe wa meta wa mfumo ambao tungeupa LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Hatua ya 2: Unda kidokezo cha msingi

Hatua inayofuata ni kuunda kidokezo cha msingi kinachoelezea Wakala wa AI. Unapaswa kujumuisha jukumu la wakala, kazi ambazo wakala atakamilisha, na majukumu mengine yoyote ya wakala.

Huu hapa ni mfano:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Hatua ya 3: Toa Ujumbe wa Msingi wa Mfumo kwa LLM

Sasa tunaweza kuboresha ujumbe huu wa mfumo kwa kutoa ujumbe wa meta wa mfumo kama ujumbe wa mfumo, pamoja na ujumbe wetu wa msingi wa mfumo.

Hii itazalisha ujumbe wa mfumo uliobuniwa vyema zaidi ili kuwaongoza Mawakala wetu wa AI:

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

#### Hatua ya 4: Rudia na Uboreshe

Faida ya mfumo huu wa ujumbe wa mfumo ni kwamba unarahisisha kupanua uundaji wa ujumbe wa mfumo kwa mawakala wengi, na pia kuboresha ujumbe wako wa mfumo kadiri muda unavyopita. Ni nadra ujumbe wa mfumo wako kufanya kazi mara ya kwanza kwa matumizi yako yote. Uwezo wa kufanya marekebisho na maboresho madogo kwa kubadilisha ujumbe wa msingi wa mfumo na kuupitisha kwenye mfumo utakuruhusu kulinganisha na kutathmini matokeo.

## Kuelewa Vitisho

Ili kuunda Mawakala wa AI wanaoaminika, ni muhimu kuelewa na kupunguza hatari na vitisho vinavyoweza kuathiri Wakala wako wa AI. Hebu tuangalie baadhi tu ya vitisho mbalimbali kwa Mawakala wa AI na jinsi unavyoweza kuvipangia na kujiandaa navyo vizuri zaidi.

![Kuelewa Vitisho](../../../translated_images/sw/understanding-threats.89edeada8a97fc0f.webp)

### Kazi na Maagizo

**Maelezo:** Washambuliaji hujaribu kubadilisha maagizo au malengo ya wakala wa AI kupitia vidokezo au kwa kuchezea ingizo.

**Kupunguza hatari**: Tekeleza ukaguzi wa uthibitishaji na vichujio vya ingizo ili kugundua vidokezo vinavyoweza kuwa hatari kabla havijachakatwa na Wakala wa AI. Kwa kuwa mashambulizi haya kwa kawaida huhitaji mwingiliano wa mara kwa mara na Wakala, kuweka kikomo cha idadi ya zamu katika mazungumzo ni njia nyingine ya kuzuia aina hizi za mashambulizi.

### Ufikiaji wa Mifumo Muhimu

**Maelezo**: Ikiwa wakala wa AI ana ufikiaji wa mifumo na huduma zinazohifadhi data nyeti, washambuliaji wanaweza kuingilia mawasiliano kati ya wakala na huduma hizo. Mashambulizi haya yanaweza kuwa ya moja kwa moja au majaribio yasiyo ya moja kwa moja ya kupata taarifa kuhusu mifumo hiyo kupitia wakala.

**Kupunguza hatari**: Mawakala wa AI wanapaswa kupata ufikiaji wa mifumo pale tu inapohitajika ili kuzuia aina hizi za mashambulizi. Mawasiliano kati ya wakala na mfumo yanapaswa pia kuwa salama. Utekelezaji wa uthibitishaji na udhibiti wa ufikiaji ni njia nyingine ya kulinda taarifa hizi.

### Kupakia Rasilimali na Huduma Kupita Kiasi

**Maelezo:** Mawakala wa AI wanaweza kufikia zana na huduma mbalimbali ili kukamilisha kazi. Washambuliaji wanaweza kutumia uwezo huu kushambulia huduma hizo kwa kutuma maombi mengi kupitia Wakala wa AI, jambo linaloweza kusababisha hitilafu za mfumo au gharama kubwa.

**Kupunguza hatari:** Tekeleza sera za kuweka kikomo cha idadi ya maombi ambayo wakala wa AI anaweza kutuma kwa huduma. Kuweka kikomo cha idadi ya zamu za mazungumzo na maombi kwa wakala wako wa AI ni njia nyingine ya kuzuia aina hizi za mashambulizi.

### Kuharibu Msingi wa Maarifa

**Maelezo:** Aina hii ya shambulio hailengi wakala wa AI moja kwa moja, bali inalenga msingi wa maarifa na huduma nyingine ambazo wakala wa AI atatumia. Hili linaweza kuhusisha kuharibu data au taarifa ambazo wakala wa AI atatumia kukamilisha kazi, na kusababisha majibu yenye upendeleo au yasiyokusudiwa kwa mtumiaji.

**Kupunguza hatari:** Thibitisha mara kwa mara data ambayo wakala wa AI atatumia katika mtiririko wake wa kazi. Hakikisha kwamba ufikiaji wa data hii ni salama na kwamba inabadilishwa na watu wanaoaminika pekee ili kuepuka aina hii ya shambulio.

### Makosa Yanayoenea kwa Mfuatano

**Maelezo:** Mawakala wa AI hufikia zana na huduma mbalimbali ili kukamilisha kazi. Makosa yanayosababishwa na washambuliaji yanaweza kusababisha hitilafu katika mifumo mingine ambayo Wakala wa AI ameunganishwa nayo, na kufanya shambulio hilo kuenea zaidi na kuwa gumu zaidi kuchunguza na kurekebisha.

**Kupunguza hatari**: Njia moja ya kuepuka hili ni kumfanya Wakala wa AI afanye kazi katika mazingira yenye mipaka, kama vile kutekeleza kazi ndani ya kontena la Docker, ili kuzuia mashambulizi ya moja kwa moja kwenye mfumo. Kuunda mbinu za kurejea kwenye hali salama na mantiki ya kujaribu tena mifumo fulani inapojibu kwa hitilafu ni njia nyingine ya kuzuia hitilafu kubwa zaidi za mfumo.

## Binadamu katika Mchakato

Njia nyingine bora ya kuunda mifumo ya Mawakala wa AI inayoaminika ni kutumia binadamu katika mchakato. Hii huunda mtiririko ambapo watumiaji wanaweza kutoa maoni kwa Mawakala wakati wa utekelezaji. Kimsingi, watumiaji hutenda kama mawakala katika mfumo wa mawakala wengi kwa kutoa idhini au kusitisha mchakato unaoendelea.

![Binadamu katika Mchakato](../../../translated_images/sw/human-in-the-loop.5f0068a678f62f4f.webp)

Hapa kuna kipande cha msimbo kinachotumia Microsoft Agent Framework kuonyesha jinsi dhana hii inavyotekelezwa:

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

## Hitimisho

Kuunda Mawakala wa AI wanaoaminika kunahitaji usanifu makini, hatua thabiti za usalama na maboresho endelevu. Kwa kutekeleza mifumo iliyopangwa ya vidokezo vya meta, kuelewa vitisho vinavyoweza kutokea na kutumia mikakati ya kupunguza hatari, wasanidi programu wanaweza kuunda Mawakala wa AI walio salama na bora. Zaidi ya hayo, kujumuisha mbinu ya kumshirikisha binadamu katika mchakato huhakikisha kwamba Mawakala wa AI wanaendelea kuzingatia mahitaji ya watumiaji huku wakipunguza hatari. AI inapoendelea kubadilika, kudumisha msimamo thabiti kuhusu usalama, faragha na masuala ya kimaadili kutakuwa muhimu katika kukuza uaminifu na kutegemewa kwa mifumo inayoendeshwa na AI.

## Sampuli za Msimbo

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Onyesho la hatua kwa hatua la mfumo wa vidokezo vya meta na ujumbe wa mfumo.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Vizuizi vya idhini kabla ya hatua, upangaji wa viwango vya hatari na kumbukumbu za ukaguzi kwa mawakala wanaoaminika.

### Una Maswali Zaidi Kuhusu Kuunda Mawakala wa AI Wanaoaminika?

Jiunge na [Discord ya Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) ili kukutana na wanafunzi wengine, kuhudhuria vipindi vya ushauri na kupata majibu ya maswali yako kuhusu Mawakala wa AI.

## Nyenzo za Ziada

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI Inayowajibika kwa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Tathmini na ufuatiliaji katika Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Ujumbe wa mfumo wa usalama</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Kiolezo cha Tathmini ya Hatari</a>

## Somo Lililotangulia

[RAG ya Mawakala](../05-agentic-rag/README.md)

## Somo Linalofuata

[Muundo wa Upangaji](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->