[![สำรวจกรอบงาน AI Agent](../../../translated_images/th/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอบทเรียนนี้)_

# สำรวจกรอบงาน AI Agent

กรอบงาน AI agent คือแพลตฟอร์มซอฟต์แวร์ที่ออกแบบมาเพื่อช่วยให้การสร้าง การปรับใช้ และการจัดการ AI agent ทำได้ง่ายขึ้น กรอบงานเหล่านี้มีคอมโพเนนต์ที่สร้างไว้ล่วงหน้า นามธรรม และเครื่องมือที่ช่วยให้การพัฒนาระบบ AI ที่ซับซ้อนเป็นไปอย่างมีประสิทธิภาพ

กรอบงานเหล่านี้ช่วยให้นักพัฒนามุ่งเน้นกับลักษณะเฉพาะของแอปพลิเคชันได้ โดยจัดเตรียมแนวทางมาตรฐานสำหรับปัญหาทั่วไปในการพัฒนา AI agent อีกทั้งยังเพิ่มความสามารถในการปรับขนาด การเข้าถึง และประสิทธิภาพในการสร้างระบบ AI

## บทนำ 

บทเรียนนี้จะครอบคลุมเรื่องต่อไปนี้:

- กรอบงาน AI Agent คืออะไร และช่วยให้นักพัฒนาทำอะไรได้บ้าง
- ทีมต่าง ๆ จะใช้กรอบงานเหล่านี้เพื่อสร้างต้นแบบ ปรับแก้ และพัฒนาความสามารถของ agent ได้อย่างรวดเร็วอย่างไร
- กรอบงานและเครื่องมือที่สร้างโดย Microsoft แตกต่างกันอย่างไรระหว่าง (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> กับ <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- ฉันสามารถผสานรวมเครื่องมือในระบบนิเวศ Azure ที่มีอยู่ได้โดยตรงหรือไม่ หรือต้องใช้โซลูชันแบบแยกต่างหาก
- Microsoft Foundry Agent Service คืออะไร และช่วยฉันได้อย่างไร
- agent ของ Microsoft ประเภทใดเหมาะกับความต้องการของคุณ และ Microsoft Copilot harness (รุ่นพรีวิว) ส่งผลต่อ runtime อย่างไร

## เป้าหมายการเรียนรู้

เป้าหมายของบทเรียนนี้คือช่วยให้คุณเข้าใจเรื่องต่อไปนี้:

- บทบาทของกรอบงาน AI Agent ในการพัฒนา AI
- วิธีใช้ประโยชน์จากกรอบงาน AI Agent เพื่อสร้าง agent อัจฉริยะ
- ความสามารถหลักที่กรอบงาน AI Agent รองรับ
- ความแตกต่างระหว่าง Microsoft Agent Framework กับ Microsoft Foundry Agent Service
- วิธีเลือกประเภท agent ของ Microsoft ตามผู้รับผิดชอบ orchestration และ runtime รวมถึงการแยกประเภท agent ออกจาก Microsoft Copilot harness (รุ่นพรีวิว).

## กรอบงาน AI Agent คืออะไร และช่วยให้นักพัฒนาทำอะไรได้บ้าง

กรอบงาน AI แบบดั้งเดิมช่วยให้คุณผสานรวม AI เข้ากับแอปและทำให้แอปเหล่านี้ดีขึ้นได้ด้วยวิธีต่อไปนี้:

- **การปรับให้เหมาะกับแต่ละบุคคล**: AI สามารถวิเคราะห์พฤติกรรมและความชอบของผู้ใช้เพื่อแนะนำเนื้อหาและประสบการณ์ที่ปรับให้เหมาะกับแต่ละบุคคลได้
ตัวอย่าง: บริการสตรีมมิงอย่าง Netflix ใช้ AI แนะนำภาพยนตร์และรายการโดยอิงจากประวัติการรับชม ซึ่งช่วยเพิ่มการมีส่วนร่วมและความพึงพอใจของผู้ใช้
- **ระบบอัตโนมัติและประสิทธิภาพ**: AI สามารถทำงานซ้ำ ๆ โดยอัตโนมัติ ปรับปรุงเวิร์กโฟลว์ให้มีประสิทธิภาพ และเพิ่มประสิทธิภาพการดำเนินงาน
ตัวอย่าง: แอปบริการลูกค้าใช้แชตบอตที่ขับเคลื่อนด้วย AI เพื่อตอบคำถามทั่วไป ลดเวลาตอบสนอง และเปิดโอกาสให้เจ้าหน้าที่ดูแลเรื่องที่ซับซ้อนมากขึ้น
- **ยกระดับประสบการณ์ผู้ใช้**: AI สามารถปรับปรุงประสบการณ์โดยรวมของผู้ใช้ด้วยฟีเจอร์อัจฉริยะ เช่น การรู้จำเสียง การประมวลผลภาษาธรรมชาติ และข้อความคาดเดา
ตัวอย่าง: ผู้ช่วยเสมือนอย่าง Siri และ Google Assistant ใช้ AI ทำความเข้าใจและตอบสนองต่อคำสั่งเสียง ทำให้ผู้ใช้โต้ตอบกับอุปกรณ์ได้ง่ายขึ้น

### ฟังดูดีทั้งหมดเลยใช่ไหม แล้วทำไมเราจึงต้องมีกรอบงาน AI Agent

กรอบงาน AI Agent มีความสามารถมากกว่ากรอบงาน AI ทั่วไป โดยออกแบบมาเพื่อสร้าง agent อัจฉริยะที่โต้ตอบกับผู้ใช้ agent อื่น และสภาพแวดล้อม เพื่อให้บรรลุเป้าหมายที่เฉพาะเจาะจง agent เหล่านี้สามารถทำงานได้อย่างอิสระ ตัดสินใจ และปรับตัวตามเงื่อนไขที่เปลี่ยนแปลง มาดูความสามารถสำคัญบางอย่างที่กรอบงาน AI Agent รองรับกัน:

- **การทำงานร่วมกันและประสานงานระหว่าง Agent**: ช่วยให้สร้าง AI agent หลายตัวที่ทำงานร่วมกัน สื่อสาร และประสานงานกันเพื่อแก้ปัญหาที่ซับซ้อนได้
- **ระบบอัตโนมัติและการจัดการงาน**: มีกลไกสำหรับทำเวิร์กโฟลว์หลายขั้นตอนให้เป็นระบบอัตโนมัติ มอบหมายงาน และจัดการงานระหว่าง agent แบบไดนามิก
- **ความเข้าใจบริบทและการปรับตัว**: ช่วยให้ agent เข้าใจบริบท ปรับตัวตามสภาพแวดล้อมที่เปลี่ยนแปลง และตัดสินใจโดยอิงจากข้อมูลแบบเรียลไทม์

สรุปคือ agent ช่วยให้คุณทำสิ่งต่าง ๆ ได้มากขึ้น ยกระดับระบบอัตโนมัติ และสร้างระบบอัจฉริยะที่ปรับตัวและเรียนรู้จากสภาพแวดล้อมได้

## จะสร้างต้นแบบ ปรับแก้ และพัฒนาความสามารถของ agent ได้อย่างรวดเร็วอย่างไร

วงการนี้เปลี่ยนแปลงรวดเร็ว แต่กรอบงาน AI Agent ส่วนใหญ่มีองค์ประกอบร่วมกันบางอย่างที่ช่วยให้คุณสร้างต้นแบบและปรับแก้ได้อย่างรวดเร็ว ได้แก่ คอมโพเนนต์แบบโมดูลาร์ เครื่องมือสำหรับการทำงานร่วมกัน และการเรียนรู้แบบเรียลไทม์ มาดูรายละเอียดกัน:

- **ใช้คอมโพเนนต์แบบโมดูลาร์**: AI SDK มีคอมโพเนนต์ที่สร้างไว้ล่วงหน้า เช่น ตัวเชื่อมต่อ AI และหน่วยความจำ การเรียกใช้ฟังก์ชันผ่านภาษาธรรมชาติหรือปลั๊กอินโค้ด เทมเพลตพรอมป์ต และอื่น ๆ
- **ใช้ประโยชน์จากเครื่องมือสำหรับการทำงานร่วมกัน**: ออกแบบ agent ให้มีบทบาทและงานเฉพาะ เพื่อให้สามารถทดสอบและปรับปรุงเวิร์กโฟลว์การทำงานร่วมกันได้
- **เรียนรู้แบบเรียลไทม์**: สร้างวงจรป้อนกลับที่ช่วยให้ agent เรียนรู้จากการโต้ตอบและปรับพฤติกรรมได้แบบไดนามิก

### ใช้คอมโพเนนต์แบบโมดูลาร์

SDK อย่าง Microsoft Agent Framework มีคอมโพเนนต์ที่สร้างไว้ล่วงหน้า เช่น ตัวเชื่อมต่อ AI นิยามเครื่องมือ และการจัดการ agent

**ทีมต่าง ๆ ใช้สิ่งเหล่านี้ได้อย่างไร**: ทีมสามารถนำคอมโพเนนต์เหล่านี้มาประกอบกันอย่างรวดเร็วเพื่อสร้างต้นแบบที่ใช้งานได้โดยไม่ต้องเริ่มจากศูนย์ จึงทดลองและปรับแก้ได้อย่างรวดเร็ว

**วิธีการทำงานในทางปฏิบัติ**: คุณสามารถใช้ตัวแยกวิเคราะห์ที่สร้างไว้ล่วงหน้าเพื่อดึงข้อมูลจากข้อมูลที่ผู้ใช้ป้อน ใช้โมดูลหน่วยความจำเพื่อจัดเก็บและเรียกข้อมูล และใช้ตัวสร้างพรอมป์ตเพื่อโต้ตอบกับผู้ใช้ โดยไม่ต้องสร้างคอมโพเนนต์เหล่านี้ขึ้นมาใหม่

**โค้ดตัวอย่าง**. มาดูตัวอย่างการใช้ Microsoft Agent Framework ร่วมกับ `FoundryChatClient` เพื่อให้โมเดลตอบสนองต่อข้อมูลที่ผู้ใช้ป้อนด้วยการเรียกใช้เครื่องมือ:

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

ตัวอย่างนี้แสดงให้เห็นว่าคุณสามารถใช้ตัวแยกวิเคราะห์ที่สร้างไว้ล่วงหน้าเพื่อดึงข้อมูลสำคัญจากข้อมูลที่ผู้ใช้ป้อน เช่น ต้นทาง ปลายทาง และวันที่ของคำขอจองเที่ยวบินได้อย่างไร แนวทางแบบโมดูลาร์นี้ช่วยให้คุณมุ่งเน้นกับตรรกะระดับสูงได้

### ใช้ประโยชน์จากเครื่องมือสำหรับการทำงานร่วมกัน

กรอบงานอย่าง Microsoft Agent Framework ช่วยอำนวยความสะดวกในการสร้าง agent หลายตัวที่ทำงานร่วมกันได้

**ทีมต่าง ๆ ใช้สิ่งเหล่านี้ได้อย่างไร**: ทีมสามารถออกแบบ agent ให้มีบทบาทและงานเฉพาะ เพื่อให้ทดสอบและปรับปรุงเวิร์กโฟลว์การทำงานร่วมกัน พร้อมเพิ่มประสิทธิภาพโดยรวมของระบบได้

**วิธีการทำงานในทางปฏิบัติ**: คุณสามารถสร้างทีม agent ที่แต่ละตัวมีหน้าที่เฉพาะทาง เช่น การดึงข้อมูล การวิเคราะห์ หรือการตัดสินใจ agent เหล่านี้สามารถสื่อสารและแบ่งปันข้อมูลเพื่อบรรลุเป้าหมายร่วมกัน เช่น ตอบคำถามของผู้ใช้หรือทำงานให้เสร็จ

**โค้ดตัวอย่าง (Microsoft Agent Framework)**:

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

โค้ดก่อนหน้าแสดงให้เห็นวิธีสร้างงานที่ให้ agent หลายตัวทำงานร่วมกันเพื่อวิเคราะห์ข้อมูล agent แต่ละตัวทำหน้าที่เฉพาะ และงานจะดำเนินการโดยประสานงานระหว่าง agent เพื่อให้ได้ผลลัพธ์ตามต้องการ การสร้าง agent เฉพาะทางที่มีบทบาทชัดเจนช่วยเพิ่มประสิทธิภาพและสมรรถนะของงานได้

### เรียนรู้แบบเรียลไทม์

กรอบงานขั้นสูงรองรับการทำความเข้าใจบริบทและการปรับตัวแบบเรียลไทม์

**ทีมต่าง ๆ ใช้สิ่งเหล่านี้ได้อย่างไร**: ทีมสามารถสร้างวงจรป้อนกลับที่ช่วยให้ agent เรียนรู้จากการโต้ตอบและปรับพฤติกรรมได้แบบไดนามิก ส่งผลให้ความสามารถได้รับการปรับปรุงและพัฒนาอย่างต่อเนื่อง

**วิธีการทำงานในทางปฏิบัติ**: agent สามารถวิเคราะห์ความคิดเห็นของผู้ใช้ ข้อมูลจากสภาพแวดล้อม และผลลัพธ์ของงาน เพื่อปรับปรุงฐานความรู้ ปรับอัลกอริทึมการตัดสินใจ และเพิ่มประสิทธิภาพเมื่อเวลาผ่านไป กระบวนการเรียนรู้แบบวนซ้ำนี้ช่วยให้ agent ปรับตัวตามเงื่อนไขและความชอบของผู้ใช้ที่เปลี่ยนแปลงไป ส่งผลให้ประสิทธิภาพโดยรวมของระบบดีขึ้น

## Microsoft Agent Framework กับ Microsoft Foundry Agent Service แตกต่างกันอย่างไร

มีหลายวิธีในการเปรียบเทียบแนวทางเหล่านี้ แต่มาดูความแตกต่างสำคัญด้านการออกแบบ ความสามารถ และกรณีการใช้งานเป้าหมายกัน:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework มี SDK สำหรับสร้าง agent และเวิร์กโฟลว์แบบหลาย agent `FoundryChatClient` เชื่อมต่อแอปพลิเคชันของคุณกับการปรับใช้โมเดลในโปรเจ็กต์ Foundry แต่ไม่ได้สร้างหรือเผยแพร่ agent ที่ Foundry จัดการ โค้ดและเครื่องมือทำงานในโปรเซสที่เรียกใช้ และ Azure identity ช่วยให้เข้าถึงได้โดยไม่ต้องใช้คีย์

**กรณีการใช้งาน**: การสร้าง AI agent ที่พร้อมใช้งานจริง พร้อมการใช้เครื่องมือ เวิร์กโฟลว์หลายขั้นตอน และการผสานรวมระดับองค์กร

แนวคิดหลักสำคัญบางประการของ Microsoft Agent Framework มีดังนี้:

- **Agent**. `FoundryChatClient` คือไคลเอ็นต์โมเดล การเรียกใช้ `provider.as_agent()` จะสร้าง agent ของ Agent Framework ในแอปพลิเคชันของคุณ โดยกำหนดชื่อ คำสั่ง และเครื่องมือ ซึ่ง agent สามารถทำสิ่งต่อไปนี้ได้:
  - **ประมวลผลข้อความจากผู้ใช้** และสร้างคำตอบโดยใช้การปรับใช้โมเดลในโปรเจ็กต์ Foundry ของคุณ
  - **เรียกใช้เครื่องมือ** โดยอัตโนมัติตามบริบทของการสนทนา
  - **สนทนาต่อเนื่อง** เมื่อแอปพลิเคชันของคุณนำ thread เดิมกลับมาใช้

  ตัวอย่างโค้ดต่อไปนี้แสดงวิธีสร้าง agent:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **เครื่องมือ**. กรอบงานรองรับการกำหนดเครื่องมือเป็นฟังก์ชัน Python ที่ agent เรียกใช้ได้โดยอัตโนมัติ เครื่องมือจะได้รับการลงทะเบียนขณะสร้าง agent:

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

- **การประสานงานแบบหลาย Agent**. คุณสามารถสร้าง agent หลายตัวที่มีความเชี่ยวชาญต่างกันและประสานงานกันได้:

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

- **การผสานรวม Azure Identity**. กรอบงานใช้ `AzureCliCredential` (หรือ `DefaultAzureCredential`) เพื่อยืนยันตัวตนอย่างปลอดภัยโดยไม่ต้องใช้คีย์ ช่วยขจัดความจำเป็นในการจัดการ API key โดยตรง

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (เดิมชื่อ Azure AI Agent Service) เป็นแพลตฟอร์มที่มีการจัดการสำหรับสร้าง ปรับใช้ และปรับขนาด agent รองรับ prompt agent, prompt agent ที่ใช้เสียง และ hosted agent พร้อมโมเดลและเครื่องมือที่ Microsoft Foundry รองรับ

Foundry มีบริการจัดการ identity การปรับขนาด และการตรวจสอบระบบ ประเภท agent ที่คุณเลือกจะเป็นตัวกำหนดว่า Foundry จะจัดการ orchestration หรือเรียกใช้โค้ด agent ของคุณเอง

โน้ตบุ๊ก Python หลักจะเรียกใช้ agent ใน kernel ของคุณและส่งคำขอไปยัง Responses API ของโปรเจ็กต์ หากต้องการเรียกใช้ agent ใน Foundry แทน ให้สร้าง managed prompt agent หรือนำโค้ดกรอบงานของคุณไปปรับใช้เป็น hosted agent

### สร้าง managed prompt agent

ต่างจาก `provider.as_agent()`, `project.agents.create_version()` ตรงที่จะบันทึกนิยามที่มีเวอร์ชันไว้ในโปรเจ็กต์ ตัวอย่างนี้ใช้การกำหนดค่าจาก [การตั้งค่าหลักสูตร](../00-course-setup/README.md)โดยให้ผู้ช่วยแนะนำเมนูตอบคำถามสองข้อในการสนทนาเดียวกัน จากนั้นจึงลบการสนทนาและเวอร์ชันที่สร้างขึ้น

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### สร้าง prompt agent ด้วย Microsoft Copilot harness (รุ่นพรีวิว)

harness เป็น runtime เสริมสำหรับ **prompt agent ใหม่**, ไม่ใช่ประเภท agent อีกประเภทหนึ่ง เรียกใช้ [ตัวอย่างการสร้างและเรียกใช้ harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) จากรากของ repository หลังจากทำ [การตั้งค่าหลักสูตร](../00-course-setup/README.md)เสร็จแล้ว ตัวอย่างนี้ใช้ project endpoint และการปรับใช้โมเดลใน `.env`เพื่อสร้าง prompt agent ที่มีชื่อไม่ซ้ำกัน เรียกใช้ผ่าน Responses client ที่กำหนดขอบเขตตาม agent จากนั้นลบการสนทนาและ agent

ตัวอย่างนี้ขอให้ harness สร้างและอ่านกำหนดการเดินทางสมมติในเวิร์กสเปซแยกต่างหาก เครื่องมือเวิร์กสเปซในตัวจะเปิดใช้งานตามค่าเริ่มต้น แต่ความพร้อมใช้งานของโมเดลและเครื่องมือขึ้นอยู่กับภูมิภาคของโปรเจ็กต์และนโยบายบริการ โปรเจ็กต์ต้องมี **Foundry User**, และโมเดลต้องรองรับ reasoning และการเรียกใช้เครื่องมือในภูมิภาคที่รองรับ harness ฟีเจอร์พรีวิวอาจเปลี่ยนแปลงได้ และ Microsoft ไม่แนะนำให้ใช้ Foundry harness รุ่นพรีวิวในระบบ production harness ต้องใช้ conversation และ endpoint ที่กำหนดขอบเขตตาม agent โดยเฉพาะ อย่าเปลี่ยนไปใช้ Responses endpoint ระดับโปรเจ็กต์หรือ `previous_response_id`.

### ปรับใช้ hosted agent

hosted agent จะเรียกใช้โค้ดกรอบงานของคุณใน Foundry ต่างจากตัวอย่าง prompt agent ข้างต้น แนวทางนี้จะจัดแพ็กเกจและปรับใช้โค้ดแอปพลิเคชัน และต้องมีบทบาท **Foundry Project Manager** โปรเจ็กต์ที่เข้ากันได้กับ/โมเดล และข้อกำหนดเบื้องต้นสำหรับ hosted agent เช่น Application Insights โปรดทำตาม [คู่มือเริ่มต้นใช้งาน hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) และ [ตัวอย่าง Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) เพื่อดูเวิร์กโฟลว์ล่าสุดตั้งแต่ต้นจนจบสำหรับการสร้าง ปรับใช้ เรียกใช้ และล้างทรัพยากร

ที่มีอยู่ [โฮสต์ LangGraph Responses ในบทเรียนที่ 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) แสดงให้เห็นว่าโค้ดกรอบงานสามารถให้บริการโปรโตคอล Responses ในเครื่องได้อย่างไร แต่การทำเช่นนี้ไม่ได้หมายความว่าเป็นการปรับใช้บน Foundry ด้วยตัวเอง ดู [บทเรียนที่ 16](../16-deploying-scalable-agents/README.md) สำหรับรูปแบบการปรับใช้ในระบบ production

### แนวคิดหลัก

- **เวอร์ชัน Agent**: โมเดล คำสั่ง และเครื่องมือที่จัดเก็บไว้ใน Foundry การอ้างอิง agent ด้วยชื่อช่วยให้บริการใช้นิยามนั้นในแต่ละรอบการสนทนา
- **การสนทนา**: ประวัติการสนทนาฝั่งบริการที่ใช้ร่วมกันในการเรียกทั้งสองครั้ง การใช้ ID เดิมช่วยให้ผู้ช่วยแนะนำเมนูเข้าใจว่า “มัน” หมายถึงอะไร
- **การตอบกลับ**: ผลลัพธ์ของการโต้ตอบหนึ่งรอบ ซึ่งอาจมีทั้งข้อความและการเรียกใช้เครื่องมือ อ่าน `output_text` เพื่อดูคำตอบที่เป็นข้อความ

ดู [คู่มือเริ่มต้นใช้งาน prompt agent ของ Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) สำหรับวงจรการทำงานของบริการและตัวอย่างในภาษาอื่น ๆ

**กรณีการใช้งาน**: Microsoft Foundry Agent Service ออกแบบมาสำหรับแอปพลิเคชันระดับองค์กรที่ต้องการปรับใช้ AI agent อย่างปลอดภัย ปรับขนาดได้ และยืดหยุ่น

## แนวทางเหล่านี้แตกต่างกันอย่างไร
 
แม้ดูเหมือนจะมีส่วนที่ทับซ้อนกัน แต่ก็มีความแตกต่างสำคัญด้านการออกแบบ ความสามารถ และกรณีการใช้งานเป้าหมาย:
 
- **Microsoft Agent Framework (MAF)**: เป็น SDK ที่พร้อมใช้งานจริงสำหรับสร้าง AI agent โดยมี API ที่ใช้งานง่ายสำหรับสร้าง agent พร้อมการเรียกใช้เครื่องมือ การจัดการการสนทนา และการผสานรวม Azure identity
- **Microsoft Foundry Agent Service**: เป็นแพลตฟอร์มและบริการปรับใช้ agent ใน Microsoft Foundry โดยมีการเชื่อมต่อในตัวกับบริการต่าง ๆ เช่น Azure OpenAI, Azure AI Search, Bing Search และการเรียกใช้โค้ด
 
ยังไม่แน่ใจว่าจะเลือกแบบไหนดีใช่ไหม

### กรณีการใช้งาน
 
มาดูว่าเราจะช่วยคุณได้หรือไม่ โดยพิจารณากรณีการใช้งานทั่วไปบางกรณี:
 
> ถาม: ฉันกำลังสร้างแอปพลิเคชัน AI agent สำหรับระบบ production และต้องการเริ่มต้นอย่างรวดเร็ว
>

>ตอบ: Microsoft Agent Framework เป็นตัวเลือกที่ดี มี API สไตล์ Python ที่เรียบง่ายผ่าน `FoundryChatClient` ซึ่งช่วยให้คุณกำหนด agent พร้อมเครื่องมือและคำสั่งได้ด้วยโค้ดเพียงไม่กี่บรรทัด

>ถาม: ฉันต้องการการปรับใช้ระดับองค์กรที่มีการผสานรวม Azure เช่น Search และการเรียกใช้โค้ด
>
> A: Microsoft Foundry Agent Service เหมาะที่สุด เป็นบริการแพลตฟอร์มที่มีความสามารถในตัวสำหรับโมเดลหลายแบบ, Azure AI Search, Bing Search และ Azure Functions ช่วยให้สร้างเอเจนต์ใน Foundry Portal และนำไปใช้งานในวงกว้างได้ง่าย
 
> Q: ฉันยังสับสนอยู่ บอกตัวเลือกเดียวมาเลย
>
> A: เริ่มด้วย Microsoft Agent Framework เพื่อสร้างเอเจนต์ แล้วใช้ Microsoft Foundry Agent Service เมื่อต้องนำไปใช้งานจริงและปรับขนาด วิธีนี้ช่วยให้คุณปรับปรุงตรรกะของเอเจนต์ได้อย่างรวดเร็ว พร้อมเส้นทางที่ชัดเจนไปสู่การนำไปใช้ในองค์กร
 
สรุปความแตกต่างที่สำคัญในตาราง:

| เฟรมเวิร์ก | จุดเน้น | แนวคิดหลัก | กรณีการใช้งาน |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK สำหรับเอเจนต์ที่คล่องตัว พร้อมการเรียกใช้เครื่องมือ | เอเจนต์, เครื่องมือ, Azure Identity | การสร้างเอเจนต์ AI, การใช้เครื่องมือ, เวิร์กโฟลว์หลายขั้นตอน |
| Microsoft Foundry Agent Service | โมเดลที่ยืดหยุ่น, ความปลอดภัยระดับองค์กร, การสร้างโค้ด, การเรียกใช้เครื่องมือ | ความเป็นโมดูล, การทำงานร่วมกัน, การประสานกระบวนการ | การนำเอเจนต์ AI ไปใช้งานอย่างปลอดภัย ปรับขนาดได้ และยืดหยุ่น |

## ประเภทเอเจนต์ของ Microsoft โดยสังเขป

Microsoft จำแนกเอเจนต์ตามแพลตฟอร์ม ดังนั้นคำเดียวกันอาจหมายถึงตัวเลือกที่แตกต่างกันได้ เริ่มจากคำถามข้อเดียว: **ใครเป็นผู้ควบคุมการประสานงานและรันไทม์ — Microsoft หรือคุณ?** การประสานงานหมายถึงการตัดสินใจว่าจะทำอะไรต่อไป: เรียกใช้โมเดล ใช้เครื่องมือ หรือมอบหมายงาน รันไทม์คือสภาพแวดล้อมที่ดำเนินการตามขั้นตอนเหล่านั้น

แยกคำถามนี้ออกจากประเภทเอเจนต์ที่อิงตามพฤติกรรมในบทเรียน 01 ผู้ช่วยวางแผนการเดินทางที่ทำงานตามเป้าหมายอาจใช้แพลตฟอร์ม Microsoft ได้หลายแบบ ในที่นี้คุณกำลังเลือกวิธีสร้างและเรียกใช้เอเจนต์ ไม่ใช่เปลี่ยนเป้าหมายของเอเจนต์ ก่อนอื่นให้ตัดสินใจว่าคุณต้องควบคุมการทำงานของเอเจนต์มากน้อยเพียงใด จากนั้นจึงเปรียบเทียบตัวเลือกแพลตฟอร์ม

### Microsoft 365 Copilot

หากผู้ใช้ของคุณทำงานใน Microsoft 365 Copilot ให้เลือกระหว่างการขยายเอนจินของ Copilot เองกับการเชื่อมต่อเอเจนต์ที่มีเอนจินของตัวเอง ทั้งสองแนวทางทำให้เอเจนต์อยู่ในที่ที่ผู้คนทำงานได้ ความแตกต่างสำคัญคือใครเป็นผู้ควบคุมโมเดลและการประสานงาน

| ประเภท | คืออะไร | ใครเป็นผู้เรียกใช้ | สร้างด้วย |
| --- | --- | --- | --- |
| เอเจนต์แบบประกาศ | เพิ่มคำสั่ง ความรู้ และการดำเนินการของคุณลงในตัวประสานงานและโมเดลของ Copilot โดยสืบทอดข้อกำหนดด้านความปลอดภัย การปฏิบัติตามข้อกำหนด และ AI ที่มีความรับผิดชอบของ Microsoft 365 | Microsoft เรียกใช้เอนจินใน Microsoft 365 ไม่ต้องโฮสต์เอเจนต์เพิ่มเติม | Agent Builder หรือ Copilot Studio; Work IQ Dev Tools เป็นคำแนะนำปัจจุบันสำหรับสถานการณ์ที่รองรับการเขียนโค้ดระดับมืออาชีพ |
| เอเจนต์เอนจินแบบกำหนดเอง | ให้คุณเลือกโมเดล การประสานงาน ความรู้ และทักษะ สำหรับสถานการณ์ที่ซับซ้อน เป็นอิสระ หรือเอเจนต์ทำงานร่วมกับเอเจนต์อื่น | เอนจินที่คุณเลือกทำงานอยู่นอกการประสานงานในตัวของ Copilot โซลูชันแบบกำหนดเองต้องโฮสต์ภายนอก Microsoft 365; Copilot Studio มีตัวเลือกแบบมีการจัดการให้ | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework |

อย่าเลือกจากแอปที่แสดงเอเจนต์เพียงอย่างเดียว ประสบการณ์ใช้งานใน Teams หรือ Outlook ไม่ได้หมายความว่าเป็นเอเจนต์แบบประกาศโดยอัตโนมัติ หากคุณต้องการใช้โมเดลและการประสานงานของตัวเองเบื้องหลังประสบการณ์นั้น ให้พิจารณาเอเจนต์เอนจินแบบกำหนดเองแทน เมื่อใช้เอนจินแบบกำหนดเอง คุณยังต้องรับผิดชอบในการตรวจสอบว่าโซลูชันของคุณเป็นไปตามข้อกำหนดด้านความปลอดภัย การปฏิบัติตามข้อกำหนด และ AI ที่มีความรับผิดชอบ

### Microsoft Foundry Agent Service

ใน Azure, Foundry Agent Service มีตัวเลือกคล้ายกันระหว่างการกำหนดค่าและการเขียนโค้ด เลือก prompt agent เมื่อคำสั่ง โมเดล และเครื่องมือตรงกับสิ่งที่คุณต้องการ เลือก hosted agent เมื่อแอปพลิเคชันของคุณจำเป็นต้องจัดหาเฟรมเวิร์กและการประสานงานเอง

| ประเภท | คืออะไร | ใครเป็นผู้เรียกใช้ | เลือกใช้เมื่อ |
| --- | --- | --- | --- |
| Prompt agent | การกำหนดค่าโมเดล คำสั่ง และเครื่องมือที่มีเวอร์ชัน ซึ่งเรียกใช้ผ่าน Responses API | Foundry จัดการการประสานงานและรันไทม์ | คุณต้องการวิธีที่รวดเร็วที่สุดโดยไม่ต้องนำโค้ดการประสานงานไปใช้งาน |
| Prompt agent ที่ใช้ Microsoft Copilot harness (พรีวิว) | prompt agent ประเภทเดิม พร้อมรันไทม์ harness แบบมีการจัดการที่เลือกใช้ได้ | Foundry เรียกใช้ harness และพื้นที่ทำงานที่แยกจากกัน | คุณต้องการการทำงานหลายขั้นตอนกับไฟล์ เครื่องมือ หรือทักษะที่รองรับ และยอมรับข้อจำกัดของพรีวิวได้ |
| Prompt agent แบบใช้เสียง | เอเจนต์เสียงแบบเรียลไทม์ที่เชื่อมต่อผ่าน Voice Live | Foundry จัดการการประสานงานเสียง | คุณต้องการการโต้ตอบด้วยเสียงโดยไม่ต้องโฮสต์การประสานงานเสียงเอง |
| Hosted agent | โค้ดและเฟรมเวิร์กของคุณ เช่น Microsoft Agent Framework หรือ LangGraph ซึ่งทำงานในคอนเทนเนอร์ | คุณเป็นเจ้าของตรรกะของเอเจนต์ ส่วน Foundry จัดหาเอ็นด์พอยต์ ข้อมูลประจำตัว การปรับขนาด และการตรวจสอบการทำงาน | คุณต้องการใช้เฟรมเวิร์ก สถานะ มิดเดิลแวร์ หรือการประสานงานหลายเอเจนต์ของตัวเอง นี่คือเส้นทางการนำโค้ด Agent Framework ของหลักสูตรไปใช้งาน |

การเรียกใช้ Foundry ไม่จำเป็นต้องมีเอเจนต์ที่บันทึกไว้ เรียกใช้ Responses API โดยตรงได้ หากแอปพลิเคชันของคุณส่งโมเดล คำสั่ง และเครื่องมือไปกับแต่ละคำขอ แยกตัวเลือกนี้ออกจาก prompt agent ที่บันทึกไว้: นิยามเอเจนต์จะอยู่ในแอปพลิเคชันของคุณ ไม่ใช่ในทรัพยากรเอเจนต์ของ Foundry ที่มีการกำหนดเวอร์ชัน

> [!NOTE]
> เวิร์กโฟลว์แบบประกาศของ Foundry (พรีวิว) เลิกใช้งานแล้วเมื่อวันที่ 1 ธันวาคม 2026 ให้ใช้การประสานงานด้วยโค้ดผ่าน Microsoft Agent Framework แทน การเลิกใช้งานนี้ไม่มีผลต่อการประสานงานด้วยโค้ดใน hosted agent ดู [คำแนะนำในการย้ายเวิร์กโฟลว์](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — รันไทม์ ไม่ใช่ประเภทเอเจนต์ใหม่

harness คือเอนจินรอบโมเดลที่เรียกใช้ลูปของเอเจนต์ ส่วน **Microsoft Copilot harness (พรีวิว)** จะตัดสินใจขั้นตอนถัดไปขณะทำงาน เรียกใช้เครื่องมือ ใช้ทักษะ ทำงานกับไฟล์ในแซนด์บ็อกซ์ และมอบหมายงานให้เอเจนต์ย่อย Microsoft เรียกใช้ลูปและแซนด์บ็อกซ์นั้น ส่วนคุณจัดหาความรู้ ทักษะ และเครื่องมือ

**ใน Foundry มีการประกาศ (พรีวิวสาธารณะ)**, เมื่อวันที่ 28 ตุลาคม 2026 harness เป็นรันไทม์เสริมสำหรับ prompt agent ทรัพยากรของคุณยังคงเป็น prompt agent และคุณยังเรียกใช้ผ่าน Responses API การเลือกรันไทม์นี้ไม่ได้เปลี่ยนเอเจนต์ของคุณให้เป็น hosted agent

เพิ่มเครื่องมือระบบไฟล์ เชลล์ ดึงข้อมูลจากเว็บ และเอเจนต์ย่อยในตัว พร้อมเครื่องมือ MCP ที่รองรับ และทักษะที่ใช้ซ้ำได้ซึ่งจัดเป็นโฟลเดอร์พร้อม `SKILL.md`. แต่ละการสนทนาจะมีพื้นที่ทำงานแบบแซนด์บ็อกซ์แยกจากกัน เชื่อมโยงแนวคิดนี้กับ [วิศวกรรมบริบทในบทเรียน 12](../12-context-engineering/README.md): ทักษะช่วยให้เอเจนต์มีขั้นตอนที่ใช้ซ้ำได้และบริบทประกอบสำหรับการทำงาน

**ใน Copilot Studio (พรีวิว)**, harness เป็นทางเลือกแทน harness มาตรฐาน อธิบายเอเจนต์ด้วยภาษาธรรมชาติแทนการเขียนหัวข้อการสนทนาอย่างชัดเจน ทักษะใช้แทนเครื่องมือพร้อมต์ hooks ใช้แทนหัวข้อ และมี code interpreter ในตัว หน่วยความจำ (พรีวิว) เพิ่มบริบทจากการโต้ตอบก่อนหน้า โปรดทบทวน [บทเรียน 13](../13-agent-memory/README.md) เพื่อดูแนวคิดพื้นฐานเกี่ยวกับหน่วยความจำ การสร้าง ทดสอบ ประเมิน และใช้เอเจนต์เหล่านี้อาจใช้ Copilot Credits ตามการเรียกเก็บเงินตามการใช้งาน

ตรวจสอบข้อจำกัดของพรีวิวก่อนเลือกใช้ ใน Foundry ให้เลือก harness เฉพาะตอนสร้างเอเจนต์เท่านั้น คุณไม่สามารถเปลี่ยนเอเจนต์ที่มีอยู่แล้วได้ และไม่รองรับการนำโมเดลของคุณเองมาใช้ ส่วนใน Copilot Studio คุณต้องเลือกตอนสร้างเช่นกัน แต่เอกสารปัจจุบันรองรับการสร้างเอเจนต์ที่ใช้ harness จากเอเจนต์ที่ใช้ standard harness; ไม่รองรับการย้ายกลับ อย่าคิดว่าทั้งสองแพลตฟอร์มมีตัวเลือกการย้ายข้อมูลเหมือนกัน Microsoft ไม่แนะนำให้ใช้พรีวิว Foundry harness กับเวิร์กโหลดระดับการผลิต

### ควรเลือกแบบใด

> Q: เอเจนต์ของฉันอยู่ใน Teams หรือ Outlook และฉันต้องการให้ Microsoft จัดการทุกอย่าง
>
> A: เลือกเอเจนต์แบบประกาศที่ใช้เอนจินของ Microsoft 365 Copilot

> Q: ฉันต้องการเอเจนต์ที่อยู่ภายใต้การกำกับดูแลใน Azure ซึ่งสร้างได้เร็วที่สุด
>
> A: เริ่มด้วย Foundry prompt agent

> Q: prompt agent ของฉันต้องทำงานหลายขั้นตอนกับไฟล์ เครื่องมือ และทักษะ และฉันยอมรับการใช้พรีวิวได้
>
> A: พิจารณา prompt agent ที่ใช้ Microsoft Copilot harness (พรีวิว).

> Q: ฉันต้องการใช้เฟรมเวิร์ก สถานะ มิดเดิลแวร์ หรือการประสานงานหลายเอเจนต์ของตัวเอง
>
> A: เลือก Foundry hosted agent

> Q: ฉันต้องการใช้โมเดลและการประสานงานของตัวเอง แต่ผู้ใช้พบเอเจนต์ผ่าน Microsoft 365 Copilot
>
> A: เลือกเอเจนต์เอนจินแบบกำหนดเอง

หลักจำง่าย: **ต้องการให้ Microsoft ควบคุมสมองหรือไม่ ใช้เอเจนต์แบบประกาศหรือ prompt agent ต้องการควบคุมสมองเองหรือไม่ ใช้เอเจนต์เอนจินแบบกำหนดเองหรือ hosted agent.** ในที่นี้ “สมอง” หมายถึงการประสานงาน ไม่ใช่แค่การเลือกโมเดล

### ทดสอบความเข้าใจ

**1. Microsoft Copilot harness เป็นประเภทเอเจนต์ใหม่หรือไม่?**

<details>
<summary>คำตอบ</summary>

ไม่ใช่ เป็นตัวเลือกของรันไทม์ โดย Foundry prompt agent ยังคงเป็น prompt agent
</details>

**2. เอเจนต์ประเภทใดของ Foundry ที่นำโค้ด Microsoft Agent Framework ไปใช้งาน?**

<details>
<summary>คำตอบ</summary>

Hosted agent
</details>

**3. เอเจนต์ประเภทใดของ Microsoft 365 ที่ใช้ตัวประสานงานของ Copilot เอง?**

<details>
<summary>คำตอบ</summary>

เอเจนต์แบบประกาศ
</details>

## ฉันสามารถผสานรวมเครื่องมือในระบบนิเวศ Azure ที่มีอยู่ได้โดยตรง หรือจำเป็นต้องใช้โซลูชันแบบแยกเดี่ยว

คำตอบคือ ได้ คุณสามารถผสานรวมเครื่องมือในระบบนิเวศ Azure ที่มีอยู่เข้ากับ Microsoft Foundry Agent Service ได้โดยตรง โดยเฉพาะอย่างยิ่งเพราะบริการนี้ออกแบบมาให้ทำงานร่วมกับบริการอื่นๆ ของ Azure ได้อย่างราบรื่น ตัวอย่างเช่น คุณสามารถผสานรวม Bing, Azure AI Search และ Azure Functions ได้ และยังผสานรวมกับ Microsoft Foundry ได้อย่างลึกซึ้งอีกด้วย

Microsoft Agent Framework ยังผสานรวมกับบริการ Azure ผ่าน `FoundryChatClient` และ Azure identity ซึ่งช่วยให้คุณเรียกใช้บริการ Azure ได้โดยตรงจากเครื่องมือของเอเจนต์

## โค้ดตัวอย่าง

สำหรับโน้ตบุ๊ก Foundry ให้ทำ [ขั้นตอนตั้งค่าหลักสูตรและตรวจสอบการลงชื่อเข้าใช้](../00-course-setup/README.md#verify-your-setup)ให้เสร็จ โน้ตบุ๊ก Azure OpenAI แยกต่างหากจะเรียกใช้โมเดลโดยตรง การเรียกใช้โน้ตบุ๊กนั้นสำเร็จไม่ได้เป็นการตรวจสอบสิทธิ์เข้าถึงโปรเจกต์ Foundry ของคุณ

- แบบฝึกหัดในพอร์ทัล: [สร้างเอเจนต์ใน Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [สร้างและเรียกใช้ Foundry prompt agent ด้วย Copilot harness (พรีวิว)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [นำ Agent Framework hosted agent ไปใช้งาน](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## มีคำถามเพิ่มเติมเกี่ยวกับเฟรมเวิร์กเอเจนต์ AI หรือไม่

เข้าร่วม [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะผู้เรียนคนอื่น เข้าร่วมเวลาตอบคำถาม และรับคำตอบสำหรับคำถามเกี่ยวกับ AI Agents ของคุณ

## เอกสารอ้างอิง

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">ภาพรวม Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">เปรียบเทียบเอเจนต์แบบประกาศและเอเจนต์เอนจินแบบกำหนดเองของ Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">ภาพรวม Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agent ใน Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">นำ hosted agent ไปใช้งาน</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">ตัวอย่าง hosted agent ของ Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">ใช้ Microsoft Copilot harness กับ prompt agent (พรีวิว)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">ประกาศ Microsoft Copilot harness ใน Foundry (28 ตุลาคม 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness ใน Copilot Studio (พรีวิว)</a>

## บทเรียนก่อนหน้า

[บทนำสู่ AI Agents และกรณีการใช้งานเอเจนต์](../01-intro-to-ai-agents/README.md)

## บทเรียนถัดไป

[ทำความเข้าใจรูปแบบการออกแบบ Agentic](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->