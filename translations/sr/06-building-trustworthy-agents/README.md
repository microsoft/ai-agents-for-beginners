[![Поуздани AI агенти](../../../translated_images/sr/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Кликните на слику изнад да бисте погледали видео о овој лекцији)_

# Израда поузданих AI агената

## Увод

У овој лекцији обрадићемо:

- Како да изградите и примените безбедне и ефикасне AI агенте
- Важна безбедносна разматрања при развоју AI агената.
- Како да заштитите приватност података и корисника при развоју AI агената.

## Циљеви учења

По завршетку ове лекције знаћете како да:

- Препознате и ублажите ризике при креирању AI агената.
- Примените безбедносне мере како бисте обезбедили правилно управљање подацима и приступом.
- Креирате AI агенте који штите приватност података и пружају квалитетно корисничко искуство.

## Безбедност

Најпре ћемо погледати како се израђују безбедне агентске апликације. Безбедност значи да AI агент ради онако како је замишљено. Као креатори агентских апликација, на располагању су нам методе и алатке за максимално повећање безбедности:

### Израда оквира за системску поруку

Ако сте икада правили AI апликацију користећи велике језичке моделе (LLM-ове), знате колико је важно осмислити робустан системски упит или системску поруку. Ови упити дефинишу метаправила, упутства и смернице за интеракцију LLM-а са корисником и подацима.

Код AI агената, системски упит је још важнији, јер ће AI агентима бити потребна веома конкретна упутства да би обавили задатке које смо за њих осмислили.

Да бисмо креирали скалабилне системске упите, у апликацији можемо да користимо оквир за системске поруке како бисмо изградили једног или више агената:

![Израда оквира за системску поруку](../../../translated_images/sr/system-message-framework.3a97368c92d11d68.webp)

#### 1. корак: Креирајте метасистемску поруку 

Метапорука ће се користити у LLM-у за генерисање системских упита за агенте које креирамо. Осмишљавамо је као шаблон како бисмо, ако буде потребно, могли ефикасно да креирамо више агената.

Ево примера метасистемске поруке коју бисмо дали LLM-у:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2. корак: Креирајте основни упит

Следећи корак је креирање основног упита који описује AI агента. Требало би да наведете улогу агента, задатке које ће обављати и све друге обавезе агента.

Ево примера:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3. корак: Проследите LLM-у основну системску поруку

Сада можемо да оптимизујемо ову системску поруку тако што ћемо као системску поруку проследити метасистемску поруку и нашу основну системску поруку.

Тиме ћемо добити системску поруку која је боље осмишљена за усмеравање наших AI агената:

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

#### 4. корак: Понављајте и побољшавајте

Предност овог оквира за системске поруке је у томе што олакшава проширивање и креирање системских порука за више агената, као и постепено побољшавање системских порука. Ретко ће се десити да системска порука одговара вашем целом случају употребе већ из првог покушаја. Могућност да унесете мање измене и побољшања мењањем основне системске поруке и њеним прослеђивањем кроз систем омогућава вам да упоредите и процените резултате.

## Разумевање претњи

Да бисте изградили поуздане AI агенте, важно је да разумете и ублажите ризике и претње којима је ваш AI агент изложен. Погледајмо само неке од различитих претњи за AI агенте и начине на које можете боље да их предвидите и припремите се за њих.

![Разумевање претњи](../../../translated_images/sr/understanding-threats.89edeada8a97fc0f.webp)

### Задаци и упутства

**Опис:** Нападачи покушавају да измене упутства или циљеве AI агента помоћу упита или манипулисањем улазним подацима.

**Ублажавање**: Извршавајте провере ваљаности и филтрирајте улазне податке да бисте открили потенцијално опасне упите пре него што их AI агент обради. Пошто ови напади обично захтевају честу интеракцију са агентом, ограничавање броја порука у разговору је још један начин да се спрече овакви напади.

### Приступ критичним системима

**Опис**: Ако AI агент има приступ системима и услугама у којима се чувају осетљиви подаци, нападачи могу да компромитују комуникацију између агента и тих услуга. То могу бити директни напади или индиректни покушаји да се путем агента дође до информација о тим системима.

**Ублажавање**: AI агенти би требало да имају приступ системима само када је то неопходно, како би се спречили овакви напади. Комуникација између агента и система такође би требало да буде безбедна. Примена потврде идентитета и контроле приступа је још један начин да се ове информације заштите.

### Преоптерећење ресурса и услуга

**Опис:** AI агенти могу да приступе различитим алаткама и услугама ради обављања задатака. Нападачи могу да искористе ову могућност за напад на те услуге слањем великог броја захтева преко AI агента, што може довести до отказивања система или великих трошкова.

**Ублажавање:** Примените смернице за ограничавање броја захтева које AI агент може да упути некој услузи. Ограничавање броја порука у разговору и захтева упућених вашем AI агенту је још један начин да се спрече овакви напади.

### Тровање базе знања

**Опис:** Ова врста напада није усмерена директно на AI агента, већ на базу знања и друге услуге које ће AI агент користити. То може да подразумева оштећивање података или информација које ће AI агент користити за обављање задатка, што доводи до пристрасних или ненамераваних одговора кориснику.

**Ублажавање:** Редовно проверавајте податке које ће AI агент користити у својим токовима рада. Обезбедите да приступ тим подацима буде заштићен и да их мењају само особе од поверења како бисте избегли ову врсту напада.

### Ланчане грешке

**Опис:** AI агенти приступају различитим алаткама и услугама ради обављања задатака. Грешке које изазову нападачи могу да доведу до отказивања других система са којима је AI агент повезан, због чега се напад може проширити и постати тежи за отклањање.

**Ублажавање**: Један од начина да се ово избегне јесте да AI агент ради у ограниченом окружењу, на пример обављањем задатака у Docker контејнеру, како би се спречили директни напади на систем. Увођење резервних механизама и логике за поновно покретање када одређени системи врате грешку је још један начин да се спрече већи откази система.

## Човек у петљи

Још један ефикасан начин за изградњу поузданих система AI агената јесте коришћење човека у петљи. Тиме се успоставља ток рада у којем корисници могу да дају повратне информације агентима током извршавања. Корисници у суштини делују као агенти у систему са више агената тако што одобравају или прекидају процес који је у току.

![Човек у петљи](../../../translated_images/sr/human-in-the-loop.5f0068a678f62f4f.webp)

Ево исечка кода који користи Microsoft Agent Framework и показује како се овај концепт примењује:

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

## Закључак

Изградња поузданих AI агената захтева пажљиво осмишљавање, робусне безбедносне мере и стално усавршавање. Применом структурираних система метаупита, разумевањем потенцијалних претњи и стратегијама за њихово ублажавање, програмери могу да креирају AI агенте који су истовремено безбедни и ефикасни. Поред тога, приступ са човеком у петљи обезбеђује да AI агенти остану усклађени са потребама корисника, а да се ризици сведу на минимум. Како AI наставља да се развија, проактиван приступ безбедности, приватности и етичким разматрањима биће кључан за изградњу поверења у системе засноване на AI-ју и осигуравање њихове поузданости.

## Примери кода

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Детаљан приказ оквира за системске поруке са метаупитом.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Контролне тачке за одобравање пре радње, разврставање ризика и евидентирање ревизије за поуздане агенте.

### Имате још питања о изградњи поузданих AI агената?

Придружите се серверу [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) да бисте упознали друге полазнике, присуствовали терминима за консултације и добили одговоре на питања о AI агентима.

## Додатни ресурси

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Одговорна AI решења за Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Евалуација и уочљивост у Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Системске поруке за безбедност</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Шаблон за процену ризика</a>

## Претходна лекција

[Агентски RAG](../05-agentic-rag/README.md)

## Следећа лекција

[Образац дизајна планирања](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->