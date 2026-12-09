[![เอเจนต์ AI ที่น่าเชื่อถือ](../../../translated_images/th/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอของบทเรียนนี้)_

# การสร้างเอเจนต์ AI ที่น่าเชื่อถือ

## บทนำ

บทเรียนนี้ครอบคลุมเรื่องต่อไปนี้:

- วิธีสร้างและปรับใช้เอเจนต์ AI ที่ปลอดภัยและมีประสิทธิภาพ
- ข้อควรพิจารณาด้านความปลอดภัยที่สำคัญเมื่อพัฒนาเอเจนต์ AI
- วิธีดูแลรักษาความเป็นส่วนตัวของข้อมูลและผู้ใช้เมื่อพัฒนาเอเจนต์ AI

## เป้าหมายการเรียนรู้

หลังจากเรียนจบบทเรียนนี้ คุณจะทราบวิธี:

- ระบุและลดความเสี่ยงเมื่อสร้างเอเจนต์ AI
- ใช้มาตรการรักษาความปลอดภัยเพื่อให้แน่ใจว่ามีการจัดการข้อมูลและสิทธิ์การเข้าถึงอย่างเหมาะสม
- สร้างเอเจนต์ AI ที่รักษาความเป็นส่วนตัวของข้อมูลและมอบประสบการณ์ผู้ใช้ที่มีคุณภาพ

## ความปลอดภัย

ก่อนอื่นมาดูการสร้างแอปพลิเคชันแบบเอเจนต์ที่ปลอดภัยกัน ความปลอดภัยหมายถึงเอเจนต์ AI ทำงานตามที่ออกแบบไว้ ในฐานะผู้สร้างแอปพลิเคชันแบบเอเจนต์ เรามีวิธีการและเครื่องมือที่จะช่วยเพิ่มความปลอดภัยให้สูงสุด:

### การสร้างเฟรมเวิร์กข้อความระบบ

หากคุณเคยสร้างแอปพลิเคชัน AI โดยใช้ Large Language Models (LLMs) คุณย่อมทราบถึงความสำคัญของการออกแบบพรอมต์ระบบหรือข้อความระบบที่รัดกุม พรอมต์เหล่านี้กำหนดกฎระดับเมตา คำสั่ง และแนวทางในการโต้ตอบระหว่าง LLM กับผู้ใช้และข้อมูล

สำหรับเอเจนต์ AI พรอมต์ระบบยิ่งมีความสำคัญมากขึ้น เนื่องจากเอเจนต์ AI จำเป็นต้องได้รับคำสั่งที่เฉพาะเจาะจงอย่างยิ่งเพื่อทำงานที่เราออกแบบไว้ให้สำเร็จ

ในการสร้างพรอมต์ระบบที่ปรับขนาดได้ เราสามารถใช้เฟรมเวิร์กข้อความระบบเพื่อสร้างเอเจนต์หนึ่งตัวหรือหลายตัวในแอปพลิเคชันของเรา:

![การสร้างเฟรมเวิร์กข้อความระบบ](../../../translated_images/th/system-message-framework.3a97368c92d11d68.webp)

#### ขั้นตอนที่ 1: สร้างข้อความระบบเมตา

LLM จะใช้พรอมต์เมตาเพื่อสร้างพรอมต์ระบบสำหรับเอเจนต์ที่เราสร้าง เราออกแบบพรอมต์นี้เป็นเทมเพลตเพื่อให้สร้างเอเจนต์หลายตัวได้อย่างมีประสิทธิภาพเมื่อต้องการ

ต่อไปนี้เป็นตัวอย่างข้อความระบบเมตาที่เราจะส่งให้ LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### ขั้นตอนที่ 2: สร้างพรอมต์พื้นฐาน

ขั้นตอนต่อไปคือการสร้างพรอมต์พื้นฐานเพื่ออธิบายเอเจนต์ AI คุณควรระบุบทบาทของเอเจนต์ งานที่เอเจนต์จะทำให้สำเร็จ และความรับผิดชอบอื่นๆ ของเอเจนต์

ตัวอย่าง:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### ขั้นตอนที่ 3: ส่งข้อความระบบพื้นฐานให้ LLM

ตอนนี้เราสามารถปรับข้อความระบบนี้ให้เหมาะสมยิ่งขึ้นได้ โดยกำหนดให้ข้อความระบบเมตาเป็นข้อความระบบ และใช้ข้อความระบบพื้นฐานของเรา

ผลลัพธ์ที่ได้จะเป็นข้อความระบบที่ออกแบบมาเพื่อใช้ชี้แนะแนวทางให้เอเจนต์ AI ของเราได้ดียิ่งขึ้น:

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

#### ขั้นตอนที่ 4: ทำซ้ำและปรับปรุง

ข้อดีของเฟรมเวิร์กข้อความระบบนี้คือช่วยให้สร้างข้อความระบบสำหรับเอเจนต์หลายตัวได้ง่ายขึ้น และยังปรับปรุงข้อความระบบของคุณได้อย่างต่อเนื่อง โดยทั่วไปแล้ว ข้อความระบบที่ใช้ได้ผลกับกรณีการใช้งานทั้งหมดของคุณตั้งแต่ครั้งแรกนั้นหาได้ยาก การปรับแก้และปรับปรุงเล็กๆ น้อยๆ โดยเปลี่ยนข้อความระบบพื้นฐานแล้วเรียกใช้ผ่านระบบ จะช่วยให้คุณเปรียบเทียบและประเมินผลลัพธ์ได้

## ทำความเข้าใจภัยคุกคาม

ในการสร้างเอเจนต์ AI ที่น่าเชื่อถือ สิ่งสำคัญคือการทำความเข้าใจและลดความเสี่ยงและภัยคุกคามที่มีต่อเอเจนต์ AI ของคุณ มาดูภัยคุกคามบางประเภทที่อาจเกิดขึ้นกับเอเจนต์ AI และวิธีวางแผนและเตรียมรับมือให้ดียิ่งขึ้น

![ทำความเข้าใจภัยคุกคาม](../../../translated_images/th/understanding-threats.89edeada8a97fc0f.webp)

### งานและคำสั่ง

**คำอธิบาย:** ผู้โจมตีพยายามเปลี่ยนคำสั่งหรือเป้าหมายของเอเจนต์ AI ผ่านการป้อนพรอมต์หรือการปรับเปลี่ยนอินพุต

**การลดความเสี่ยง**: ดำเนินการตรวจสอบความถูกต้องและใช้ตัวกรองอินพุตเพื่อตรวจจับพรอมต์ที่อาจเป็นอันตรายก่อนที่เอเจนต์ AI จะประมวลผล เนื่องจากการโจมตีเหล่านี้มักต้องโต้ตอบกับเอเจนต์หลายครั้ง การจำกัดจำนวนรอบการสนทนาจึงเป็นอีกวิธีหนึ่งในการป้องกันการโจมตีประเภทนี้

### การเข้าถึงระบบสำคัญ

**คำอธิบาย**: หากเอเจนต์ AI เข้าถึงระบบและบริการที่จัดเก็บข้อมูลที่ละเอียดอ่อนได้ ผู้โจมตีอาจเจาะการสื่อสารระหว่างเอเจนต์กับบริการเหล่านี้ได้ ซึ่งอาจเป็นการโจมตีโดยตรงหรือความพยายามทางอ้อมในการรับข้อมูลเกี่ยวกับระบบเหล่านี้ผ่านเอเจนต์

**การลดความเสี่ยง**: เอเจนต์ AI ควรเข้าถึงระบบเท่าที่จำเป็นเท่านั้นเพื่อป้องกันการโจมตีประเภทนี้ การสื่อสารระหว่างเอเจนต์กับระบบก็ควรมีความปลอดภัยเช่นกัน การใช้การรับรองความถูกต้องและการควบคุมการเข้าถึงเป็นอีกวิธีหนึ่งในการปกป้องข้อมูลนี้

### การใช้ทรัพยากรและบริการเกินกำลัง

**คำอธิบาย:** เอเจนต์ AI สามารถเข้าถึงเครื่องมือและบริการต่างๆ เพื่อทำงานให้สำเร็จได้ ผู้โจมตีสามารถใช้ความสามารถนี้โจมตีบริการเหล่านี้ โดยส่งคำขอจำนวนมากผ่านเอเจนต์ AI ซึ่งอาจทำให้ระบบล้มเหลวหรือเกิดค่าใช้จ่ายสูง

**การลดความเสี่ยง:** ใช้นโยบายเพื่อจำกัดจำนวนคำขอที่เอเจนต์ AI สามารถส่งไปยังบริการได้ การจำกัดจำนวนรอบการสนทนาและคำขอที่ส่งไปยังเอเจนต์ AI ของคุณเป็นอีกวิธีหนึ่งในการป้องกันการโจมตีประเภทนี้

### การทำให้ฐานความรู้เป็นพิษ

**คำอธิบาย:** การโจมตีประเภทนี้ไม่ได้มุ่งเป้าไปที่เอเจนต์ AI โดยตรง แต่มุ่งเป้าไปที่ฐานความรู้และบริการอื่นๆ ที่เอเจนต์ AI จะใช้ ซึ่งอาจเกี่ยวข้องกับการทำให้ข้อมูลที่เอเจนต์ AI จะใช้ทำงานเสียหาย ส่งผลให้ตอบสนองผู้ใช้ด้วยอคติหรือโดยไม่ตั้งใจ

**การลดความเสี่ยง:** ตรวจสอบข้อมูลที่เอเจนต์ AI จะใช้ในเวิร์กโฟลว์เป็นประจำ ตรวจสอบให้แน่ใจว่าการเข้าถึงข้อมูลนี้มีความปลอดภัย และมีเพียงบุคคลที่เชื่อถือได้เท่านั้นที่เปลี่ยนแปลงข้อมูลได้ เพื่อหลีกเลี่ยงการโจมตีประเภทนี้

### ข้อผิดพลาดต่อเนื่องเป็นลูกโซ่

**คำอธิบาย:** เอเจนต์ AI เข้าถึงเครื่องมือและบริการต่างๆ เพื่อทำงานให้สำเร็จ ข้อผิดพลาดที่เกิดจากผู้โจมตีอาจทำให้ระบบอื่นๆ ที่เชื่อมต่อกับเอเจนต์ AI ล้มเหลว ส่งผลให้การโจมตีแพร่กระจายเป็นวงกว้างขึ้นและแก้ไขปัญหาได้ยากขึ้น

**การลดความเสี่ยง**: วิธีหนึ่งในการหลีกเลี่ยงปัญหานี้คือให้เอเจนต์ AI ทำงานในสภาพแวดล้อมที่มีข้อจำกัด เช่น ทำงานในคอนเทนเนอร์ Docker เพื่อป้องกันการโจมตีระบบโดยตรง การสร้างกลไกสำรองและตรรกะการลองใหม่เมื่อระบบบางระบบตอบกลับด้วยข้อผิดพลาดเป็นอีกวิธีหนึ่งในการป้องกันระบบล้มเหลวในวงกว้าง

## การมีมนุษย์ร่วมในกระบวนการ

อีกวิธีที่มีประสิทธิภาพในการสร้างระบบเอเจนต์ AI ที่น่าเชื่อถือคือการให้มนุษย์ร่วมในกระบวนการ วิธีนี้สร้างโฟลว์ที่ผู้ใช้สามารถให้ข้อเสนอแนะแก่เอเจนต์ระหว่างการทำงานได้ โดยพื้นฐานแล้ว ผู้ใช้จะทำหน้าที่เป็นเอเจนต์ในระบบหลายเอเจนต์ ด้วยการอนุมัติหรือยุติกระบวนการที่กำลังทำงาน

![มนุษย์ร่วมในกระบวนการ](../../../translated_images/th/human-in-the-loop.5f0068a678f62f4f.webp)

ต่อไปนี้คือตัวอย่างโค้ดที่ใช้ Microsoft Agent Framework เพื่อแสดงวิธีนำแนวคิดนี้ไปใช้:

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

## สรุป

การสร้างเอเจนต์ AI ที่น่าเชื่อถือต้องอาศัยการออกแบบอย่างรอบคอบ มาตรการรักษาความปลอดภัยที่รัดกุม และการปรับปรุงอย่างต่อเนื่อง การนำระบบพรอมต์เมตาที่มีโครงสร้างมาใช้ ทำความเข้าใจภัยคุกคามที่อาจเกิดขึ้น และใช้กลยุทธ์ลดความเสี่ยง จะช่วยให้นักพัฒนาสร้างเอเจนต์ AI ที่ทั้งปลอดภัยและมีประสิทธิภาพได้ นอกจากนี้ การให้มนุษย์ร่วมในกระบวนการยังช่วยให้เอเจนต์ AI สอดคล้องกับความต้องการของผู้ใช้ พร้อมลดความเสี่ยงให้น้อยที่สุด เมื่อ AI พัฒนาอย่างต่อเนื่อง การให้ความสำคัญเชิงรุกกับความปลอดภัย ความเป็นส่วนตัว และข้อพิจารณาด้านจริยธรรม จะเป็นกุญแจสำคัญในการส่งเสริมความไว้วางใจและความน่าเชื่อถือในระบบที่ขับเคลื่อนด้วย AI

## ตัวอย่างโค้ด

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): การสาธิตเฟรมเวิร์กข้อความระบบพรอมต์เมตาทีละขั้นตอน
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): จุดตรวจสอบการอนุมัติก่อนดำเนินการ การจัดระดับความเสี่ยง และการบันทึกการตรวจสอบสำหรับเอเจนต์ที่น่าเชื่อถือ

### มีคำถามเพิ่มเติมเกี่ยวกับการสร้างเอเจนต์ AI ที่น่าเชื่อถือหรือไม่?

เข้าร่วม [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะผู้เรียนคนอื่นๆ เข้าร่วมช่วงเวลาปรึกษา และรับคำตอบสำหรับคำถามเกี่ยวกับเอเจนต์ AI ของคุณ

## แหล่งข้อมูลเพิ่มเติม

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI ที่มีความรับผิดชอบสำหรับ Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">การประเมินและการสังเกตการณ์ใน Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">ข้อความระบบด้านความปลอดภัย</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">เทมเพลตการประเมินความเสี่ยง</a>

## บทเรียนก่อนหน้า

[RAG แบบเอเจนต์](../05-agentic-rag/README.md)

## บทเรียนถัดไป

[รูปแบบการออกแบบการวางแผน](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->