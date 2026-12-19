[![Mga Maaasahang AI Agent](../../../translated_images/tl/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(I-click ang larawan sa itaas para panoorin ang video ng araling ito)_

# Pagbuo ng mga Maaasahang AI Agent

## Panimula

Tatalakayin sa araling ito ang:

- Paano bumuo at mag-deploy ng ligtas at epektibong mga AI agent
- Mahahalagang konsiderasyon sa seguridad sa pagbuo ng mga AI agent.
- Paano panatilihin ang privacy ng data at mga user habang bumubuo ng mga AI agent.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Tukuyin at bawasan ang mga panganib sa pagbuo ng mga AI agent.
- Magpatupad ng mga hakbang sa seguridad upang matiyak na maayos na napamamahalaan ang data at access.
- Bumuo ng mga AI agent na nagpapanatili ng privacy ng data at nagbibigay ng de-kalidad na karanasan sa user.

## Kaligtasan

Tingnan muna natin kung paano bumuo ng mga ligtas na agentic application. Nangangahulugan ang kaligtasan na kumikilos ang AI agent ayon sa disenyo. Bilang mga tagabuo ng agentic application, mayroon tayong mga pamamaraan at tool para mapahusay ang kaligtasan:

### Pagbuo ng Framework para sa System Message

Kung nakabuo ka na ng AI application gamit ang malalaking modelo ng wika (LLMs), alam mo ang kahalagahan ng pagdidisenyo ng matibay na system prompt o system message. Itinatakda ng mga prompt na ito ang mga tuntunin, tagubilin, at gabay kung paano makikipag-ugnayan ang LLM sa user at sa data.

Para sa mga AI agent, mas mahalaga pa ang system prompt dahil kakailanganin nila ng napakatiyak na mga tagubilin upang makumpleto ang mga gawaing idinisenyo natin para sa kanila.

Para makagawa ng mga system prompt na madaling palawakin, maaari tayong gumamit ng framework para sa system message sa pagbuo ng isa o higit pang agent sa ating application:

![Pagbuo ng Framework para sa System Message](../../../translated_images/tl/system-message-framework.3a97368c92d11d68.webp)

#### Hakbang 1: Gumawa ng Meta System Message 

Gagamitin ng isang LLM ang meta prompt para gumawa ng mga system prompt para sa mga agent na bubuuin natin. Ididisenyo natin ito bilang template para mahusay tayong makagawa ng maraming agent kung kinakailangan.

Narito ang isang halimbawa ng meta system message na ibibigay natin sa LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Hakbang 2: Gumawa ng Pangunahing Prompt

Ang susunod na hakbang ay gumawa ng pangunahing prompt na naglalarawan sa AI agent. Dapat mong isama ang papel ng agent, ang mga gawaing gagawin nito, at anumang iba pa nitong responsibilidad.

Narito ang isang halimbawa:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Hakbang 3: Ibigay ang Pangunahing System Message sa LLM

Maaari na nating pahusayin ang system message na ito sa pamamagitan ng pagbibigay sa LLM ng meta system message bilang system message, kasama ang ating pangunahing system message.

Magbubunga ito ng system message na mas mahusay na idinisenyo para gumabay sa ating mga AI agent:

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

Ang pakinabang ng framework na ito para sa system message ay napapadali nito ang pagpapalawak ng paggawa ng mga system message para sa maraming agent, at ang patuloy na pagpapahusay sa mga ito. Bihirang gumana agad sa unang subok ang isang system message para sa lahat ng pangangailangan mo. Sa pamamagitan ng maliliit na pagbabago at pagpapahusay sa pangunahing system message at pagpapatakbo nito sa system, maihahambing at masusuri mo ang mga resulta.

## Pag-unawa sa mga Banta

Para makabuo ng mga mapagkakatiwalaang AI agent, mahalagang maunawaan at mabawasan ang mga panganib at banta sa iyong AI agent. Tingnan natin ang ilan lamang sa iba't ibang banta sa mga AI agent at kung paano ka makakapagplano at makapaghahanda nang mas mabuti para sa mga ito.

![Pag-unawa sa mga Banta](../../../translated_images/tl/understanding-threats.89edeada8a97fc0f.webp)

### Gawain at Tagubilin

**Paglalarawan:** Sinusubukan ng mga umaatake na baguhin ang mga tagubilin o layunin ng AI agent sa pamamagitan ng pag-prompt o pagmamanipula sa mga input.

**Pagbawas ng Panganib**: Magsagawa ng mga pagsusuri sa validation at gumamit ng mga filter para sa input upang matukoy ang mga posibleng mapanganib na prompt bago iproseso ng AI Agent ang mga ito. Dahil karaniwang nangangailangan ang mga pag-atakeng ito ng paulit-ulit na pakikipag-ugnayan sa Agent, isa pang paraan para maiwasan ang mga ito ang paglilimita sa bilang ng mga palitan sa isang pag-uusap.

### Access sa mga Kritikal na System

**Paglalarawan**: Kung may access ang isang AI agent sa mga system at serbisyong nag-iimbak ng sensitibong data, maaaring ikompromiso ng mga umaatake ang komunikasyon sa pagitan ng agent at ng mga serbisyong ito. Maaari itong maging mga direktang pag-atake o hindi direktang pagtatangkang kumuha ng impormasyon tungkol sa mga system na ito sa pamamagitan ng agent.

**Pagbawas ng Panganib**: Dapat magkaroon lamang ng access ang mga AI agent sa mga system na talagang kailangan nila, upang maiwasan ang mga ganitong uri ng pag-atake. Dapat ding ligtas ang komunikasyon sa pagitan ng agent at ng system. Isa pang paraan para protektahan ang impormasyong ito ang pagpapatupad ng authentication at access control.

### Pag-overload sa mga Resource at Serbisyo

**Paglalarawan:** Maaaring gumamit ang mga AI agent ng iba't ibang tool at serbisyo para makumpleto ang mga gawain. Maaaring samantalahin ng mga umaatake ang kakayahang ito para atakihin ang mga serbisyong ito sa pamamagitan ng pagpapadala ng napakaraming request sa pamamagitan ng AI Agent, na maaaring magdulot ng mga pagkabigo ng system o matataas na gastos.

**Pagbawas ng Panganib:** Magpatupad ng mga patakaran para limitahan ang bilang ng mga request na maaaring ipadala ng AI agent sa isang serbisyo. Isa pang paraan para maiwasan ang mga ganitong uri ng pag-atake ang paglilimita sa bilang ng mga palitan at request sa iyong AI agent.

### Paglasong sa Knowledge Base

**Paglalarawan:** Hindi direktang tinatarget ng ganitong uri ng pag-atake ang AI agent; sa halip, tinatarget nito ang knowledge base at iba pang serbisyong gagamitin ng AI agent. Maaaring kabilang dito ang pagsira o pagbabago sa data o impormasyong gagamitin ng AI agent para makumpleto ang isang gawain, na magdudulot ng may kinikilingan o hindi nilalayong mga tugon sa user.

**Pagbawas ng Panganib:** Regular na beripikahin ang data na gagamitin ng AI agent sa mga workflow nito. Tiyaking ligtas ang access sa data na ito at mga pinagkakatiwalaang indibidwal lamang ang maaaring magbago rito upang maiwasan ang ganitong uri ng pag-atake.

### Sunod-sunod na Pagkakamali

**Paglalarawan:** Gumagamit ang mga AI agent ng iba't ibang tool at serbisyo para makumpleto ang mga gawain. Maaaring magdulot ang mga pagkakamaling dulot ng mga umaatake ng mga pagkabigo sa iba pang system na nakakonekta sa AI agent, kaya lumalawak ang pag-atake at nagiging mas mahirap tuklasin at ayusin ang problema.

**Pagbawas ng Panganib**: Isang paraan para maiwasan ito ay patakbuhin ang AI Agent sa isang limitadong kapaligiran, gaya ng pagsasagawa ng mga gawain sa isang Docker container, upang maiwasan ang mga direktang pag-atake sa system. Isa pang paraan para maiwasan ang mas malawakang pagkabigo ng system ang paggawa ng mga fallback mechanism at retry logic kapag nagbalik ng error ang ilang system.

## Human-in-the-Loop

Isa pang epektibong paraan para bumuo ng mga mapagkakatiwalaang AI Agent system ay ang paggamit ng Human-in-the-Loop. Lumilikha ito ng daloy kung saan makakapagbigay ng feedback ang mga user sa mga Agent habang tumatakbo ang proseso. Sa madaling salita, kumikilos ang mga user bilang mga agent sa isang multi-agent system sa pamamagitan ng pag-apruba o paghinto sa prosesong isinasagawa.

![Human-in-the-Loop](../../../translated_images/tl/human-in-the-loop.5f0068a678f62f4f.webp)

Narito ang isang code snippet na gumagamit ng Microsoft Agent Framework para ipakita kung paano ipinapatupad ang konseptong ito:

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

Nangangailangan ang pagbuo ng mga mapagkakatiwalaang AI agent ng maingat na disenyo, matitibay na hakbang sa seguridad, at patuloy na pag-ulit at pagpapahusay. Sa pamamagitan ng pagpapatupad ng mga sistematikong meta-prompting system, pag-unawa sa mga posibleng banta, at paggamit ng mga estratehiya para mabawasan ang panganib, makakabuo ang mga developer ng mga AI agent na parehong ligtas at epektibo. Bukod pa rito, tinitiyak ng paggamit ng Human-in-the-Loop na naaayon ang mga AI agent sa mga pangangailangan ng user habang pinapaliit ang mga panganib. Habang patuloy na umuunlad ang AI, magiging mahalaga ang maagap na pagharap sa seguridad, privacy, at mga etikal na konsiderasyon upang mapalago ang tiwala at pagiging maaasahan ng mga sistemang pinapagana ng AI.

## Mga Halimbawa ng Code

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Sunod-sunod na pagpapakita ng framework para sa meta-prompt at system message.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Mga gate para sa pag-apruba bago kumilos, pag-uuri ayon sa antas ng panganib, at pag-log para sa audit upang maging mapagkakatiwalaan ang mga agent.

### May Iba Ka Pa Bang Tanong Tungkol sa Pagbuo ng mga Maaasahang AI Agent?

Sumali sa [Discord ng Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para makakilala ng iba pang nag-aaral, dumalo sa oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa mga AI Agent.

## Karagdagang Sanggunian

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Responsableng AI para sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Pagsusuri at pagmamasid sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Mga system message para sa kaligtasan</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Template sa Pagtatasa ng Panganib</a>

## Nakaraang Aralin

[Agentic RAG](../05-agentic-rag/README.md)

## Susunod na Aralin

[Pattern ng Disenyo para sa Pagpaplano](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->