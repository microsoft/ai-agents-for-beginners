[![Mga Mapagkakatiwalaang AI Agent](../../../translated_images/tl/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

# Pagbuo ng mga Mapagkakatiwalaang AI Agent

## Panimula

Tatalakayin sa araling ito ang:

- Paano bumuo at mag-deploy ng ligtas at epektibong mga AI Agent
- Mahahalagang konsiderasyon sa seguridad kapag bumubuo ng mga AI Agent.
- Paano pangalagaan ang privacy ng data at user kapag bumubuo ng mga AI Agent.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Tukuyin at bawasan ang mga panganib kapag gumagawa ng mga AI Agent.
- Magpatupad ng mga hakbang sa seguridad upang matiyak na maayos na pinamamahalaan ang data at access.
- Gumawa ng mga AI Agent na nangangalaga sa privacy ng data at nagbibigay ng de-kalidad na karanasan sa user.

## Kaligtasan

Tingnan muna natin kung paano bumuo ng ligtas na mga agentic application. Nangangahulugan ang kaligtasan na gumaganap ang AI agent ayon sa disenyo nito. Bilang mga tagabuo ng mga agentic application, mayroon tayong mga pamamaraan at tool upang mapakinabangan ang kaligtasan:

### Pagbuo ng Framework para sa System Message

Kung nakagawa ka na ng AI application gamit ang Large Language Models (LLM), alam mo ang kahalagahan ng pagdidisenyo ng matibay na system prompt o system message. Itinatakda ng mga prompt na ito ang mga meta rule, tagubilin, at gabay kung paano makikipag-ugnayan ang LLM sa user at data.

Para sa mga AI Agent, mas mahalaga pa ang system prompt dahil mangangailangan ang mga AI Agent ng napakatukoy na mga tagubilin upang makumpleto ang mga gawaing idinisenyo natin para sa kanila.

Upang makagawa ng mga system prompt na nasusukat, maaari tayong gumamit ng framework ng system message para bumuo ng isa o higit pang agent sa ating application:

![Pagbuo ng Framework para sa System Message](../../../translated_images/tl/system-message-framework.3a97368c92d11d68.webp)

#### Hakbang 1: Gumawa ng Meta System Message 

Gagamitin ng isang LLM ang meta prompt upang bumuo ng mga system prompt para sa mga agent na gagawin natin. Idinisenyo natin ito bilang template para mahusay tayong makagawa ng maraming agent kung kinakailangan.

Narito ang isang halimbawa ng meta system message na ibibigay natin sa LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Hakbang 2: Gumawa ng pangunahing prompt

Ang susunod na hakbang ay gumawa ng pangunahing prompt na naglalarawan sa AI Agent. Dapat mong isama ang tungkulin ng agent, mga gawaing tatapusin nito, at anumang iba pang responsibilidad nito.

Narito ang isang halimbawa:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Hakbang 3: Magbigay ng Pangunahing System Message sa LLM

Maaari na nating i-optimize ang system message na ito sa pamamagitan ng pagbibigay sa meta system message bilang system message at sa ating pangunahing system message.

Magbubunga ito ng system message na mas mahusay ang pagkakadisenyo upang gabayan ang ating mga AI agent:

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

#### Hakbang 4: Ulitin at Pagbutihin

Ang pakinabang ng framework ng system message na ito ay ang mas madaling pagpapalawak ng paggawa ng mga system message para sa maraming agent, gayundin ang pagpapahusay sa iyong mga system message sa paglipas ng panahon. Bihirang maging maayos sa unang subok ang isang system message para sa lahat ng pangangailangan mo. Kapag nakapagsasagawa ka ng maliliit na pagbabago at pagpapahusay sa pamamagitan ng pagbabago sa pangunahing system message at pagpapadaan nito sa system, maihahambing at masusuri mo ang mga resulta.

## Pag-unawa sa mga Banta

Upang makabuo ng mga mapagkakatiwalaang AI agent, mahalagang maunawaan at mabawasan ang mga panganib at banta sa iyong AI agent. Tingnan natin ang ilan lamang sa iba't ibang banta sa mga AI agent at kung paano ka makapaghahanda para sa mga ito.

![Pag-unawa sa mga Banta](../../../translated_images/tl/understanding-threats.89edeada8a97fc0f.webp)

### Gawain at Tagubilin

**Paglalarawan:** Sinusubukan ng mga umaatake na baguhin ang mga tagubilin o layunin ng AI agent sa pamamagitan ng pag-prompt o pagmamanipula sa mga input.

**Pagbawas ng Panganib**: Magsagawa ng mga pagsusuri sa pagpapatunay at mga filter ng input upang matukoy ang mga posibleng mapanganib na prompt bago iproseso ang mga ito ng AI Agent. Dahil karaniwang nangangailangan ang mga pag-atakeng ito ng madalas na pakikipag-ugnayan sa Agent, isa ring paraan upang maiwasan ang mga ganitong uri ng pag-atake ang paglilimita sa bilang ng mga turn sa isang pag-uusap.

### Access sa mga Kritikal na Sistema

**Paglalarawan**: Kung may access ang isang AI agent sa mga system at serbisyong nag-iimbak ng sensitibong data, maaaring mapasok ng mga umaatake ang komunikasyon sa pagitan ng agent at ng mga serbisyong ito. Maaaring direktang pag-atake ang mga ito o di-tuwirang mga pagtatangkang makakuha ng impormasyon tungkol sa mga sistemang ito sa pamamagitan ng agent.

**Pagbawas ng Panganib**: Dapat bigyan lamang ng access ang mga AI agent sa mga system na talagang kailangan nila upang maiwasan ang mga ganitong uri ng pag-atake. Dapat ding maging ligtas ang komunikasyon sa pagitan ng agent at ng system. Isa pang paraan upang protektahan ang impormasyong ito ang pagpapatupad ng authentication at access control.

### Sobrang Pagkarga sa mga Resource at Serbisyo

**Paglalarawan:** Makaka-access ang mga AI agent ng iba't ibang tool at serbisyo upang makumpleto ang mga gawain. Maaaring gamitin ng mga umaatake ang kakayahang ito upang atakehin ang mga serbisyong ito sa pamamagitan ng pagpapadala ng napakaraming kahilingan sa AI Agent, na maaaring magdulot ng mga pagkabigo ng system o malaking gastos.

**Pagbawas ng Panganib:** Magpatupad ng mga patakarang naglilimita sa bilang ng mga kahilingang maaaring ipadala ng AI agent sa isang serbisyo. Isa ring paraan upang maiwasan ang mga ganitong uri ng pag-atake ang paglilimita sa bilang ng mga turn sa pag-uusap at mga kahilingang ipinadadala sa iyong AI agent.

### Paglalason sa Knowledge Base

**Paglalarawan:** Hindi direktang tina-target ng ganitong uri ng pag-atake ang AI agent, kundi ang knowledge base at iba pang serbisyong gagamitin ng AI agent. Maaaring kabilang dito ang pagsira sa data o impormasyong gagamitin ng AI agent upang makumpleto ang isang gawain, na magreresulta sa mga may kinikilingan o hindi nilalayong tugon sa user.

**Pagbawas ng Panganib:** Regular na beripikahin ang data na gagamitin ng AI agent sa mga workflow nito. Tiyaking ligtas ang access sa data na ito at pinagkakatiwalaang mga indibidwal lamang ang makakapagbago nito upang maiwasan ang ganitong uri ng pag-atake.

### Sunod-sunod na mga Error

**Paglalarawan:** Nag-a-access ang mga AI agent ng iba't ibang tool at serbisyo upang makumpleto ang mga gawain. Maaaring magdulot ang mga error na dulot ng mga umaatake ng mga pagkabigo sa iba pang sistemang nakakonekta sa AI agent, kaya lalong lumalawak at nagiging mas mahirap ayusin ang pag-atake.

**Pagbawas ng Panganib**: Isang paraan upang maiwasan ito ay patakbuhin ang AI Agent sa isang limitadong kapaligiran, gaya ng pagsasagawa ng mga gawain sa isang Docker container, upang maiwasan ang mga direktang pag-atake sa system. Isa pang paraan upang maiwasan ang mas malalaking pagkabigo ng system ang paggawa ng mga mekanismong pamalit at lohika sa muling pagsubok kapag nagbalik ng error ang ilang system.

## Human-in-the-Loop

Isa pang epektibong paraan upang bumuo ng mga mapagkakatiwalaang AI Agent system ang paggamit ng Human-in-the-loop. Lumilikha ito ng daloy kung saan nakapagbibigay ang mga user ng feedback sa mga Agent habang tumatakbo ang mga ito. Sa esensya, gumaganap ang mga user bilang mga agent sa isang multi-agent system sa pamamagitan ng pag-apruba o pagwawakas sa tumatakbong proseso.

![Tao sa Loop](../../../translated_images/tl/human-in-the-loop.5f0068a678f62f4f.webp)

Narito ang isang code snippet na gumagamit sa Microsoft Agent Framework upang ipakita kung paano ipinatutupad ang konseptong ito:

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

## Konklusyon

Nangangailangan ang pagbuo ng mga mapagkakatiwalaang AI agent ng maingat na disenyo, matitibay na hakbang sa seguridad, at patuloy na pag-ulit. Sa pamamagitan ng pagpapatupad ng mga sistemang gumagamit ng nakabalangkas na meta prompting, pag-unawa sa mga posibleng banta, at paggamit ng mga estratehiya sa pagbawas ng panganib, makakagawa ang mga developer ng mga AI agent na parehong ligtas at epektibo. Bukod pa rito, tinitiyak ng pagsasama ng pamamaraang human-in-the-loop na nananatiling nakaayon ang mga AI agent sa mga pangangailangan ng user habang binabawasan ang mga panganib. Habang patuloy na umuunlad ang AI, magiging mahalaga ang maagap na paninindigan sa seguridad, privacy, at mga etikal na konsiderasyon upang mapalago ang tiwala at pagiging maaasahan sa mga sistemang pinapagana ng AI.

## Mga Halimbawa ng Code

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Sunud-sunod na pagpapakita ng framework ng meta-prompt at system-message.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Mga gate ng pag-apruba bago ang pagkilos, pagtatalaga ng antas ng panganib, at pag-log ng audit para sa mga mapagkakatiwalaang agent.

### May Iba Pa Bang Tanong Tungkol sa Pagbuo ng mga Mapagkakatiwalaang AI Agent?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa mga AI Agent.

## Mga Karagdagang Mapagkukunan

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Responsableng AI para sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Pagsusuri at pagmamasid sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Mga mensahe sa system para sa kaligtasan</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Template sa Pagtatasa ng Panganib</a>

## Nakaraang Aralin

[Agentic RAG](../05-agentic-rag/README.md)

## Susunod na Aralin

[Pattern ng Disenyo sa Pagpaplano](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->