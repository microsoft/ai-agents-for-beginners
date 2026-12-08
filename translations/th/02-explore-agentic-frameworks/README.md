[![สำรวจเฟรมเวิร์กเอเจนต์ AI](../../../translated_images/th/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอของบทเรียนนี้)_

# สำรวจเฟรมเวิร์กเอเจนต์ AI

เฟรมเวิร์กเอเจนต์ AI คือแพลตฟอร์มซอฟต์แวร์ที่ออกแบบมาเพื่อช่วยให้การสร้าง การนำไปใช้งาน และการจัดการเอเจนต์ AI ง่ายขึ้น เฟรมเวิร์กเหล่านี้มอบคอมโพเนนต์ การแยกส่วน และเครื่องมือที่สร้างไว้ล่วงหน้าให้แก่นักพัฒนา ซึ่งช่วยให้การพัฒนาระบบ AI ที่ซับซ้อนมีประสิทธิภาพยิ่งขึ้น

เฟรมเวิร์กเหล่านี้ช่วยให้นักพัฒนามุ่งเน้นไปที่แง่มุมเฉพาะของแอปพลิเคชันได้ โดยนำเสนอแนวทางมาตรฐานสำหรับความท้าทายทั่วไปในการพัฒนาเอเจนต์ AI ทั้งยังช่วยเพิ่มความสามารถในการปรับขนาด การเข้าถึง และประสิทธิภาพในการสร้างระบบ AI

## บทนำ 

บทเรียนนี้จะครอบคลุมเรื่องต่อไปนี้:

- เฟรมเวิร์กเอเจนต์ AI คืออะไร และช่วยให้นักพัฒนาทำอะไรได้บ้าง
- ทีมต่าง ๆ จะใช้เฟรมเวิร์กเหล่านี้เพื่อสร้างต้นแบบ ปรับปรุงซ้ำ และเพิ่มขีดความสามารถของเอเจนต์ได้อย่างรวดเร็วอย่างไร
- เฟรมเวิร์กและเครื่องมือที่สร้างโดย Microsoft แตกต่างกันอย่างไร (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">บริการเอเจนต์ Microsoft Foundry</a> และ <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)
- ฉันสามารถผสานรวมเครื่องมือในระบบนิเวศ Azure ที่มีอยู่ได้โดยตรงหรือไม่ หรือต้องใช้โซลูชันแบบสแตนด์อโลน
- Microsoft Foundry Agent Service คืออะไร และช่วยฉันได้อย่างไร
- เอเจนต์ประเภทใดของ Microsoft ที่เหมาะกับความต้องการของคุณ และ Microsoft Copilot harness (พรีวิว) เปลี่ยนรันไทม์อย่างไร

## เป้าหมายการเรียนรู้

เป้าหมายของบทเรียนนี้คือช่วยให้คุณเข้าใจเรื่องต่อไปนี้:

- บทบาทของเฟรมเวิร์กเอเจนต์ AI ในการพัฒนา AI
- วิธีใช้ประโยชน์จากเฟรมเวิร์กเอเจนต์ AI เพื่อสร้างเอเจนต์อัจฉริยะ
- ความสามารถหลักที่เฟรมเวิร์กเอเจนต์ AI ช่วยให้ทำได้
- ความแตกต่างระหว่าง Microsoft Agent Framework และ Microsoft Foundry Agent Service
- วิธีเลือกประเภทเอเจนต์ของ Microsoft ตามผู้รับผิดชอบการประสานงานและรันไทม์ รวมถึงวิธีแยกแยะประเภทเอเจนต์ออกจาก Microsoft Copilot harness (พรีวิว)

## เฟรมเวิร์กเอเจนต์ AI คืออะไร และช่วยให้นักพัฒนาทำอะไรได้บ้าง

เฟรมเวิร์ก AI แบบดั้งเดิมช่วยให้คุณผสานรวม AI เข้ากับแอปและทำให้แอปเหล่านี้ดีขึ้นได้ด้วยวิธีต่อไปนี้:

- **การปรับให้เหมาะกับแต่ละบุคคล**: AI สามารถวิเคราะห์พฤติกรรมและความชอบของผู้ใช้ เพื่อนำเสนอคำแนะนำ เนื้อหา และประสบการณ์ที่เหมาะกับแต่ละบุคคล
ตัวอย่าง: บริการสตรีมมิงอย่าง Netflix ใช้ AI แนะนำภาพยนตร์และรายการต่าง ๆ โดยอิงจากประวัติการรับชม ซึ่งช่วยเพิ่มการมีส่วนร่วมและความพึงพอใจของผู้ใช้
- **การทำงานอัตโนมัติและประสิทธิภาพ**: AI สามารถทำงานซ้ำ ๆ โดยอัตโนมัติ ปรับปรุงเวิร์กโฟลว์ให้มีประสิทธิภาพ และเพิ่มประสิทธิภาพการดำเนินงาน
ตัวอย่าง: แอปบริการลูกค้าใช้แชตบอตที่ขับเคลื่อนด้วย AI เพื่อจัดการคำถามทั่วไป ช่วยลดเวลาตอบกลับและเปิดโอกาสให้เจ้าหน้าที่ได้จัดการปัญหาที่ซับซ้อนกว่า
- **ประสบการณ์ผู้ใช้ที่ดียิ่งขึ้น**: AI สามารถปรับปรุงประสบการณ์ผู้ใช้โดยรวมด้วยการมอบฟีเจอร์อัจฉริยะ เช่น การรู้จำเสียง การประมวลผลภาษาธรรมชาติ และข้อความคาดเดา
ตัวอย่าง: ผู้ช่วยเสมือนอย่าง Siri และ Google Assistant ใช้ AI เพื่อทำความเข้าใจและตอบสนองต่อคำสั่งเสียง ทำให้ผู้ใช้โต้ตอบกับอุปกรณ์ได้ง่ายขึ้น

### ฟังดูดีทั้งหมดเลยใช่ไหม แล้วทำไมเราถึงต้องใช้เฟรมเวิร์กเอเจนต์ AI

เฟรมเวิร์กเอเจนต์ AI มีความสามารถมากกว่าเฟรมเวิร์ก AI ทั่วไป โดยออกแบบมาเพื่อช่วยให้สร้างเอเจนต์อัจฉริยะที่โต้ตอบกับผู้ใช้ เอเจนต์อื่น ๆ และสภาพแวดล้อมเพื่อบรรลุเป้าหมายที่กำหนดได้ เอเจนต์เหล่านี้สามารถแสดงพฤติกรรมที่ทำงานได้อย่างอิสระ ตัดสินใจ และปรับตัวให้เข้ากับสภาวะที่เปลี่ยนแปลง มาดูความสามารถหลักบางอย่างที่เฟรมเวิร์กเอเจนต์ AI ช่วยให้ทำได้กัน:

- **การทำงานร่วมกันและการประสานงานของเอเจนต์**: ช่วยให้สร้างเอเจนต์ AI หลายตัวที่ทำงานร่วมกัน สื่อสาร และประสานงานกันเพื่อแก้ไขงานที่ซับซ้อนได้
- **การทำงานอัตโนมัติและการจัดการงาน**: มีกลไกสำหรับทำเวิร์กโฟลว์หลายขั้นตอนให้เป็นอัตโนมัติ มอบหมายงาน และจัดการงานระหว่างเอเจนต์อย่างยืดหยุ่น
- **การทำความเข้าใจบริบทและการปรับตัว**: ทำให้เอเจนต์เข้าใจบริบท ปรับตัวเข้ากับสภาพแวดล้อมที่เปลี่ยนแปลง และตัดสินใจโดยอิงจากข้อมูลแบบเรียลไทม์ได้

สรุปคือ เอเจนต์ช่วยให้คุณทำอะไรได้มากขึ้น ยกระดับระบบอัตโนมัติไปอีกขั้น และสร้างระบบอัจฉริยะที่ปรับตัวและเรียนรู้จากสภาพแวดล้อมได้

## วิธีสร้างต้นแบบ ปรับปรุงซ้ำ และเพิ่มขีดความสามารถของเอเจนต์ได้อย่างรวดเร็ว

แม้ว่าวงการนี้จะเปลี่ยนแปลงอย่างรวดเร็ว แต่เฟรมเวิร์กเอเจนต์ AI ส่วนใหญ่ก็มีสิ่งที่เหมือนกัน ซึ่งช่วยให้คุณสร้างต้นแบบและปรับปรุงซ้ำได้อย่างรวดเร็ว ได้แก่ คอมโพเนนต์แบบโมดูล เครื่องมือสำหรับการทำงานร่วมกัน และการเรียนรู้แบบเรียลไทม์ มาดูรายละเอียดกัน:

- **ใช้คอมโพเนนต์แบบโมดูล**: AI SDK มีคอมโพเนนต์ที่สร้างไว้ล่วงหน้า เช่น ตัวเชื่อมต่อ AI และหน่วยความจำ การเรียกใช้ฟังก์ชันผ่านภาษาธรรมชาติหรือปลั๊กอินโค้ด เทมเพลตพรอมป์ต และอื่น ๆ
- **ใช้ประโยชน์จากเครื่องมือสำหรับการทำงานร่วมกัน**: ออกแบบเอเจนต์ให้มีบทบาทและงานที่เฉพาะเจาะจง เพื่อให้สามารถทดสอบและปรับปรุงเวิร์กโฟลว์การทำงานร่วมกันได้
- **เรียนรู้แบบเรียลไทม์**: นำวงจรป้อนกลับมาใช้ เพื่อให้เอเจนต์เรียนรู้จากการโต้ตอบและปรับเปลี่ยนพฤติกรรมได้แบบไดนามิก

### ใช้คอมโพเนนต์แบบโมดูล

SDK อย่าง Microsoft Agent Framework มีคอมโพเนนต์ที่สร้างไว้ล่วงหน้า เช่น ตัวเชื่อมต่อ AI นิยามเครื่องมือ และการจัดการเอเจนต์

**ทีมต่าง ๆ นำสิ่งเหล่านี้ไปใช้ได้อย่างไร**: ทีมสามารถนำคอมโพเนนต์เหล่านี้มาประกอบกันอย่างรวดเร็วเพื่อสร้างต้นแบบที่ใช้งานได้โดยไม่ต้องเริ่มจากศูนย์ จึงทดลองและปรับปรุงซ้ำได้อย่างรวดเร็ว

**การทำงานจริงเป็นอย่างไร**: คุณสามารถใช้ตัวแยกวิเคราะห์ที่สร้างไว้ล่วงหน้าเพื่อดึงข้อมูลจากอินพุตของผู้ใช้ ใช้โมดูลหน่วยความจำเพื่อจัดเก็บและเรียกใช้ข้อมูล และใช้ตัวสร้างพรอมป์ตเพื่อโต้ตอบกับผู้ใช้ โดยไม่ต้องสร้างคอมโพเนนต์เหล่านี้ขึ้นมาเองทั้งหมด

**โค้ดตัวอย่าง** มาดูตัวอย่างวิธีใช้ Microsoft Agent Framework ร่วมกับ `FoundryChatClient` เพื่อให้โมเดลตอบสนองต่ออินพุตของผู้ใช้ด้วยการเรียกใช้เครื่องมือ:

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

จากตัวอย่างนี้ คุณจะเห็นวิธีใช้ประโยชน์จากตัวแยกวิเคราะห์ที่สร้างไว้ล่วงหน้าเพื่อดึงข้อมูลสำคัญจากอินพุตของผู้ใช้ เช่น ต้นทาง ปลายทาง และวันที่ของคำขอจองเที่ยวบิน แนวทางแบบโมดูลนี้ช่วยให้คุณมุ่งเน้นไปที่ตรรกะระดับสูงได้

### ใช้ประโยชน์จากเครื่องมือสำหรับการทำงานร่วมกัน

เฟรมเวิร์กอย่าง Microsoft Agent Framework ช่วยให้สร้างเอเจนต์หลายตัวที่ทำงานร่วมกันได้

**ทีมต่าง ๆ นำสิ่งเหล่านี้ไปใช้ได้อย่างไร**: ทีมสามารถออกแบบเอเจนต์ให้มีบทบาทและงานที่เฉพาะเจาะจง เพื่อทดสอบและปรับปรุงเวิร์กโฟลว์การทำงานร่วมกัน รวมถึงเพิ่มประสิทธิภาพโดยรวมของระบบ

**การทำงานจริงเป็นอย่างไร**: คุณสามารถสร้างทีมเอเจนต์ที่แต่ละตัวมีหน้าที่เฉพาะทาง เช่น การดึงข้อมูล การวิเคราะห์ หรือการตัดสินใจ เอเจนต์เหล่านี้สามารถสื่อสารและแบ่งปันข้อมูลเพื่อบรรลุเป้าหมายร่วมกัน เช่น การตอบคำถามของผู้ใช้หรือทำงานให้เสร็จสมบูรณ์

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

โค้ดก่อนหน้านี้แสดงวิธีสร้างงานที่มีเอเจนต์หลายตัวทำงานร่วมกันเพื่อวิเคราะห์ข้อมูล เอเจนต์แต่ละตัวทำหน้าที่เฉพาะ และงานจะดำเนินการโดยประสานงานระหว่างเอเจนต์เพื่อให้ได้ผลลัพธ์ตามต้องการ การสร้างเอเจนต์เฉพาะทางที่มีบทบาทเฉพาะจะช่วยเพิ่มประสิทธิภาพและความรวดเร็วในการทำงานได้

### เรียนรู้แบบเรียลไทม์

เฟรมเวิร์กขั้นสูงมีความสามารถในการทำความเข้าใจบริบทและปรับตัวแบบเรียลไทม์

**ทีมต่าง ๆ นำสิ่งเหล่านี้ไปใช้ได้อย่างไร**: ทีมสามารถนำวงจรป้อนกลับมาใช้ เพื่อให้เอเจนต์เรียนรู้จากการโต้ตอบและปรับเปลี่ยนพฤติกรรมได้แบบไดนามิก ซึ่งนำไปสู่การพัฒนาและปรับปรุงความสามารถอย่างต่อเนื่อง

**การทำงานจริงเป็นอย่างไร**: เอเจนต์สามารถวิเคราะห์ความคิดเห็นของผู้ใช้ ข้อมูลจากสภาพแวดล้อม และผลลัพธ์ของงาน เพื่ออัปเดตฐานความรู้ ปรับอัลกอริทึมการตัดสินใจ และเพิ่มประสิทธิภาพเมื่อเวลาผ่านไป กระบวนการเรียนรู้แบบปรับปรุงซ้ำนี้ช่วยให้เอเจนต์ปรับตัวเข้ากับสภาวะและความชอบของผู้ใช้ที่เปลี่ยนแปลงไป ซึ่งช่วยเพิ่มประสิทธิผลโดยรวมของระบบ

## Microsoft Agent Framework กับ Microsoft Foundry Agent Service แตกต่างกันอย่างไร

มีหลายวิธีในการเปรียบเทียบแนวทางเหล่านี้ แต่มาดูความแตกต่างที่สำคัญบางประการในแง่ของการออกแบบ ความสามารถ และกรณีการใช้งานเป้าหมายกัน:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework มี SDK สำหรับสร้างเอเจนต์และเวิร์กโฟลว์แบบหลายเอเจนต์ `FoundryChatClient` เชื่อมต่อแอปพลิเคชันของคุณกับการปรับใช้โมเดลในโปรเจกต์ Foundry แต่ไม่ได้สร้างหรือเผยแพร่เอเจนต์ที่ Foundry จัดการ โค้ดและเครื่องมือจะทำงานในกระบวนการที่เรียกใช้ และ Azure identity ช่วยให้เข้าถึงได้โดยไม่ต้องใช้คีย์

**กรณีการใช้งาน**: สร้างเอเจนต์ AI ที่พร้อมใช้งานจริง ซึ่งใช้เครื่องมือ เวิร์กโฟลว์หลายขั้นตอน และรองรับสถานการณ์การผสานรวมระดับองค์กร

ต่อไปนี้คือแนวคิดหลักที่สำคัญของ Microsoft Agent Framework:

- **เอเจนต์** `FoundryChatClient` คือไคลเอ็นต์โมเดล การเรียกใช้ `provider.as_agent()` จะสร้างเอเจนต์ของ Agent Framework ในแอปพลิเคชันของคุณ โดยกำหนดค่าชื่อ คำสั่ง และเครื่องมือไว้ เอเจนต์สามารถ:
  - **ประมวลผลข้อความของผู้ใช้** และสร้างคำตอบโดยใช้การปรับใช้โมเดลในโปรเจกต์ Foundry ของคุณ
  - **เรียกใช้เครื่องมือ** โดยอัตโนมัติตามบริบทของการสนทนา
  - **สนทนาต่อเนื่อง** เมื่อแอปพลิเคชันของคุณนำเธรดเดิมกลับมาใช้ซ้ำ

ต่อไปนี้คือตัวอย่างโค้ดที่แสดงวิธีสร้างเอเจนต์:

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

- **เครื่องมือ** เฟรมเวิร์กรองรับการกำหนดเครื่องมือเป็นฟังก์ชัน Python ที่เอเจนต์สามารถเรียกใช้โดยอัตโนมัติ เครื่องมือจะได้รับการลงทะเบียนเมื่อสร้างเอเจนต์:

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

- **การประสานงานหลายเอเจนต์** คุณสามารถสร้างเอเจนต์หลายตัวที่มีความเชี่ยวชาญต่างกัน และประสานงานการทำงานของเอเจนต์เหล่านั้นได้:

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

- **การผสานรวม Azure Identity** เฟรมเวิร์กใช้ `AzureCliCredential` (หรือ `DefaultAzureCredential`) เพื่อการรับรองความถูกต้องที่ปลอดภัยโดยไม่ต้องใช้คีย์ จึงไม่จำเป็นต้องจัดการคีย์ API โดยตรง

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (เดิมชื่อ Azure AI Agent Service) เป็นแพลตฟอร์มที่มีการจัดการสำหรับสร้าง นำไปใช้งาน และปรับขนาดเอเจนต์ โดยรองรับ prompt agent, prompt agent ที่ใช้เสียง และ hosted agent พร้อมโมเดลและเครื่องมือที่รองรับจาก Microsoft Foundry

Foundry มีบริการจัดการข้อมูลระบุตัวตน การปรับขนาด และการสังเกตการณ์ ทางเลือกประเภทเอเจนต์ของคุณจะเป็นตัวกำหนดว่า Foundry จะจัดการการประสานงาน หรือเรียกใช้โค้ดเอเจนต์ของคุณเอง

โน้ตบุ๊ก Python หลักจะเรียกใช้เอเจนต์ในเคอร์เนลของคุณและส่งคำขอไปยัง Responses API ของโปรเจกต์ หากต้องการเรียกใช้เอเจนต์ใน Foundry ให้สร้าง managed prompt agent หรือนำโค้ดเฟรมเวิร์กของคุณไปใช้เป็น hosted agent

### สร้าง managed prompt agent

ต่างจาก `provider.as_agent()`, `project.agents.create_version()` จะบันทึกข้อกำหนดฉบับที่มีเวอร์ชันไว้ในโปรเจกต์ของคุณ ตัวอย่างนี้ใช้การกำหนดค่าจาก [การตั้งค่าหลักสูตร](../00-course-setup/README.md) โดยจะถามผู้ช่วยเมนูสองคำถามในการสนทนาเดียวกัน จากนั้นลบการสนทนาและเวอร์ชันที่สร้างขึ้น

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

### สร้าง prompt agent ด้วย Microsoft Copilot harness (พรีวิว)

harness เป็นรันไทม์เสริมสำหรับ **prompt agent ใหม่** ไม่ใช่ประเภทเอเจนต์อีกประเภทหนึ่ง เรียกใช้ [ตัวอย่างการสร้างและเรียกใช้ harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) จากรูทของที่เก็บหลังจากทำ [การตั้งค่าหลักสูตร](../00-course-setup/README.md) เสร็จแล้ว โดยตัวอย่างนี้ใช้ปลายทางของโปรเจกต์และการปรับใช้โมเดลใน `.env` สร้าง prompt agent ที่มีชื่อไม่ซ้ำกัน เรียกใช้ผ่านไคลเอ็นต์ Responses ที่กำหนดขอบเขตไว้กับเอเจนต์ แล้วลบการสนทนาและเอเจนต์

ตัวอย่างนี้ขอให้ harness สร้างและอ่านแผนการเดินทางสมมติในพื้นที่ทำงานที่แยกออกมา เครื่องมือพื้นที่ทำงานในตัวจะเปิดใช้งานเป็นค่าเริ่มต้น แต่ความพร้อมใช้งานของโมเดลและเครื่องมือขึ้นอยู่กับภูมิภาคของโปรเจกต์และนโยบายบริการ โปรเจกต์ต้องมีบทบาท **Foundry User** และโมเดลต้องรองรับการให้เหตุผลและการเรียกใช้เครื่องมือในภูมิภาคที่รองรับ harness ฟีเจอร์พรีวิวอาจเปลี่ยนแปลงได้ และ Microsoft ไม่แนะนำให้ใช้พรีวิว Foundry harness ในระบบที่ใช้งานจริง harness ต้องใช้การสนทนาแบบระบุชัดเจนและปลายทางที่กำหนดขอบเขตไว้กับเอเจนต์ อย่าใช้ปลายทาง Responses ระดับโปรเจกต์หรือ `previous_response_id` แทน

### นำ hosted agent ไปใช้งาน

hosted agent จะเรียกใช้โค้ดเฟรมเวิร์กของคุณใน Foundry เส้นทางนี้ต่างจากตัวอย่าง prompt agent ด้านบน เพราะจะจัดแพ็กเกจและนำโค้ดแอปพลิเคชันไปใช้งาน และต้องมีบทบาท **Foundry Project Manager** โปรเจกต์/โมเดลที่เข้ากันได้ และข้อกำหนดเบื้องต้นสำหรับ hosted agent เช่น Application Insights ทำตาม [คู่มือเริ่มต้นใช้งาน hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) และ [ตัวอย่าง Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) เพื่อดูเวิร์กโฟลว์ล่าสุดแบบครบวงจร ตั้งแต่การสร้าง การนำไปใช้งาน การเรียกใช้ ไปจนถึงการล้างข้อมูล

[โฮสต์ LangGraph Responses ในบทเรียนที่ 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ที่มีอยู่ แสดงให้เห็นว่าโค้ดเฟรมเวิร์กสามารถให้บริการโปรโตคอล Responses ในเครื่องได้อย่างไร แต่เพียงเท่านี้ยังไม่ถือเป็นการนำไปใช้งานบน Foundry ดู [บทเรียนที่ 16](../16-deploying-scalable-agents/README.md) สำหรับรูปแบบการนำไปใช้งานจริง

### แนวคิดหลัก

- **เวอร์ชันของเอเจนต์**: โมเดล คำสั่ง และเครื่องมือที่จัดเก็บไว้ใน Foundry การอ้างอิงเอเจนต์ด้วยชื่อช่วยให้บริการใช้ข้อกำหนดนั้นในแต่ละรอบการสนทนา
- **การสนทนา**: ประวัติการสนทนาฝั่งบริการที่ใช้ร่วมกันในการเรียกทั้งสองครั้ง การนำ ID กลับมาใช้ซ้ำช่วยให้ผู้ช่วยเมนูเข้าใจว่า “มัน” หมายถึงอะไร
- **การตอบกลับ**: ผลลัพธ์ของการสนทนาหนึ่งรอบ ซึ่งอาจมีข้อความและการเรียกใช้เครื่องมือ อ่าน `output_text` เพื่อรับคำตอบที่เป็นข้อความ

ดู [คู่มือเริ่มต้นใช้งาน prompt agent ของ Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) เพื่อดูวงจรการทำงานของบริการและตัวอย่างในภาษาอื่น ๆ

**กรณีการใช้งาน**: Microsoft Foundry Agent Service ออกแบบมาสำหรับแอปพลิเคชันระดับองค์กรที่ต้องการนำเอเจนต์ AI ไปใช้งานอย่างปลอดภัย ปรับขนาดได้ และยืดหยุ่น

## แนวทางเหล่านี้แตกต่างกันอย่างไร
 
ดูเหมือนว่าทั้งสองแนวทางจะมีส่วนที่ทับซ้อนกัน แต่ก็มีความแตกต่างที่สำคัญในแง่ของการออกแบบ ความสามารถ และกรณีการใช้งานเป้าหมาย:
 
- **Microsoft Agent Framework (MAF)**: เป็น SDK ที่พร้อมใช้งานจริงสำหรับสร้างเอเจนต์ AI โดยมี API ที่ใช้งานง่าย เพื่อสร้างเอเจนต์ที่เรียกใช้เครื่องมือ จัดการการสนทนา และผสานรวม Azure Identity ได้
- **Microsoft Foundry Agent Service**: เป็นแพลตฟอร์มและบริการนำเอเจนต์ไปใช้งานใน Microsoft Foundry โดยมีการเชื่อมต่อกับบริการต่าง ๆ ในตัว เช่น Azure OpenAI, Azure AI Search, Bing Search และการเรียกใช้โค้ด
 
ยังตัดสินใจไม่ได้ว่าจะเลือกแบบไหนดี

### กรณีการใช้งาน
 
มาดูกันว่าเราจะช่วยคุณได้ไหม โดยพิจารณากรณีการใช้งานทั่วไปบางประการ:
 
> ถาม: ฉันกำลังสร้างแอปพลิเคชันเอเจนต์ AI สำหรับใช้งานจริง และอยากเริ่มต้นได้อย่างรวดเร็ว
>

>ตอบ: Microsoft Agent Framework เป็นตัวเลือกที่ยอดเยี่ยม โดยมี API แบบ Pythonic ที่เรียบง่ายผ่าน `FoundryChatClient` ซึ่งช่วยให้คุณกำหนดเอเจนต์พร้อมเครื่องมือและคำสั่งได้ในโค้ดเพียงไม่กี่บรรทัด

>ถาม: ฉันต้องการการนำไปใช้งานระดับองค์กรพร้อมการผสานรวมกับ Azure เช่น Search และการเรียกใช้โค้ด
>
> A: Microsoft Foundry Agent Service เหมาะที่สุด เป็นบริการแพลตฟอร์มที่มีความสามารถในตัวสำหรับโมเดลหลายตัว, Azure AI Search, Bing Search และ Azure Functions ช่วยให้สร้างเอเจนต์ใน Foundry Portal และปรับใช้ในวงกว้างได้อย่างง่ายดาย
 
> Q: ฉันยังสับสนอยู่ บอกตัวเลือกเดียวมาเลย
>
> A: เริ่มต้นด้วย Microsoft Agent Framework เพื่อสร้างเอเจนต์ของคุณ จากนั้นใช้ Microsoft Foundry Agent Service เมื่อคุณต้องการปรับใช้และปรับขนาดเอเจนต์เหล่านั้นในระบบจริง แนวทางนี้ช่วยให้คุณปรับปรุงตรรกะของเอเจนต์ได้อย่างรวดเร็ว พร้อมกับมีเส้นทางที่ชัดเจนสำหรับการปรับใช้ในองค์กร
 
มาสรุปความแตกต่างที่สำคัญในตารางกัน:

| เฟรมเวิร์ก | จุดเน้น | แนวคิดหลัก | กรณีการใช้งาน |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK สำหรับเอเจนต์ที่ใช้งานง่าย พร้อมการเรียกใช้เครื่องมือ | เอเจนต์, เครื่องมือ, Azure Identity | การสร้างเอเจนต์ AI, การใช้เครื่องมือ, เวิร์กโฟลว์หลายขั้นตอน |
| Microsoft Foundry Agent Service | โมเดลที่ยืดหยุ่น, ความปลอดภัยระดับองค์กร, การสร้างโค้ด, การเรียกใช้เครื่องมือ | ความเป็นโมดูล, การทำงานร่วมกัน, การประสานงานกระบวนการ | การปรับใช้เอเจนต์ AI ที่ปลอดภัย ปรับขนาดได้ และยืดหยุ่น |

## ประเภทเอเจนต์ของ Microsoft โดยสังเขป

Microsoft จัดประเภทเอเจนต์ตามแพลตฟอร์ม ดังนั้นคำเดียวกันอาจหมายถึงตัวเลือกที่แตกต่างกันได้ เริ่มด้วยคำถามข้อเดียว: **ใครเป็นเจ้าของการประสานงานและรันไทม์ — Microsoft หรือคุณ?** การประสานงานหมายถึงการตัดสินใจว่าจะทำอะไรต่อไป: เรียกใช้โมเดล ใช้เครื่องมือ หรือมอบหมายงาน รันไทม์คือสภาพแวดล้อมที่ดำเนินการตามขั้นตอนเหล่านั้น

แยกคำถามนี้ออกจากประเภทเอเจนต์ตามพฤติกรรมในบทเรียน 01 ผู้ช่วยวางแผนการเดินทางแบบมีเป้าหมายอาจใช้แพลตฟอร์ม Microsoft ได้หลายแบบ ในที่นี้ คุณกำลังเลือกวิธีสร้างและเรียกใช้เอเจนต์ ไม่ใช่เปลี่ยนเป้าหมายของเอเจนต์ ก่อนอื่นให้ตัดสินใจว่าคุณต้องการเป็นเจ้าของการดำเนินการของเอเจนต์มากเพียงใด แล้วจึงเปรียบเทียบตัวเลือกแพลตฟอร์ม

### Microsoft 365 Copilot

หากผู้ใช้ของคุณทำงานใน Microsoft 365 Copilot ให้เลือกระหว่างการขยายเอนจินของ Copilot เองกับการเชื่อมต่อเอเจนต์ที่มีเอนจินของตัวเอง ทั้งสองแนวทางสามารถนำเอเจนต์ไปไว้ในที่ที่ผู้คนทำงานได้ ความแตกต่างสำคัญคือใครเป็นผู้ควบคุมโมเดลและการประสานงาน

| ประเภท | คืออะไร | ใครเป็นผู้เรียกใช้ | สร้างด้วย |
| --- | --- | --- | --- |
| เอเจนต์แบบประกาศ | เพิ่มคำสั่ง ความรู้ และการดำเนินการของคุณลงในตัวประสานงานและโมเดลของ Copilot สืบทอดข้อกำหนดด้านความปลอดภัย การปฏิบัติตามข้อกำหนด และ AI ที่มีความรับผิดชอบของ Microsoft 365 | Microsoft เรียกใช้เอนจินใน Microsoft 365 ไม่ต้องโฮสต์เอเจนต์เพิ่มเติม | Agent Builder หรือ Copilot Studio; Work IQ Dev Tools เป็นคำแนะนำปัจจุบันสำหรับสถานการณ์การพัฒนาโค้ดระดับมืออาชีพที่รองรับ |
| เอเจนต์เอนจินแบบกำหนดเอง | ให้คุณเลือกโมเดล การประสานงาน ความรู้ และทักษะสำหรับสถานการณ์ที่ซับซ้อน เป็นอิสระ หรือระหว่างเอเจนต์กับเอเจนต์ | เอนจินที่คุณเลือกจะทำงานภายนอกการประสานงานในตัวของ Copilot โซลูชันแบบกำหนดเองต้องโฮสต์ภายนอก Microsoft 365; Copilot Studio มีตัวเลือกแบบมีการจัดการให้ | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework |

อย่าเลือกจากแอปที่เอเจนต์ปรากฏอยู่เพียงอย่างเดียว ประสบการณ์ใช้งานใน Teams หรือ Outlook ไม่ได้หมายความว่าเป็นเอเจนต์แบบประกาศโดยอัตโนมัติ หากคุณต้องการใช้โมเดลและการประสานงานของตัวเองอยู่เบื้องหลังประสบการณ์นั้น ให้พิจารณาเอเจนต์เอนจินแบบกำหนดเองแทน เมื่อใช้เอนจินแบบกำหนดเอง คุณยังต้องรับผิดชอบในการตรวจสอบให้แน่ใจว่าโซลูชันของคุณเป็นไปตามข้อกำหนดด้านความปลอดภัย การปฏิบัติตามข้อกำหนด และ AI ที่มีความรับผิดชอบ

### Microsoft Foundry Agent Service

ใน Azure, Foundry Agent Service มีตัวเลือกที่คล้ายกันระหว่างการกำหนดค่าและโค้ด เลือก prompt agent เมื่อคำสั่ง โมเดล และเครื่องมืออธิบายสิ่งที่คุณต้องการได้ เลือก hosted agent เมื่อแอปพลิเคชันของคุณจำเป็นต้องจัดหาเฟรมเวิร์กและการประสานงาน

| ประเภท | คืออะไร | ใครเป็นผู้เรียกใช้ | เลือกเมื่อ |
| --- | --- | --- | --- |
| Prompt agent | การกำหนดค่าโมเดล คำสั่ง และเครื่องมือแบบมีเวอร์ชัน ซึ่งเรียกใช้ผ่าน Responses API | Foundry จัดการการประสานงานและรันไทม์ | คุณต้องการเส้นทางที่รวดเร็วที่สุดโดยไม่ต้องปรับใช้โค้ดการประสานงาน |
| Prompt agent ที่ใช้ Microsoft Copilot harness (พรีวิว) | prompt agent ประเภทเดียวกัน พร้อมรันไทม์ harness แบบมีการจัดการเป็นตัวเลือก | Foundry เรียกใช้ harness และพื้นที่ทำงานแบบแยก | คุณต้องการการทำงานหลายขั้นตอนที่รองรับกับไฟล์ เครื่องมือ หรือทักษะ และยอมรับข้อจำกัดของพรีวิวได้ |
| Prompt agent แบบเสียง | เอเจนต์เสียงแบบเรียลไทม์ที่เชื่อมต่อผ่าน Voice Live | Foundry จัดการการประสานงานเสียง | คุณต้องการการโต้ตอบด้วยเสียงโดยไม่ต้องโฮสต์การประสานงานเสียง |
| Hosted agent | โค้ดและเฟรมเวิร์กของคุณ เช่น Microsoft Agent Framework หรือ LangGraph ซึ่งทำงานในคอนเทนเนอร์ | คุณเป็นเจ้าของตรรกะของเอเจนต์ ส่วน Foundry จัดเตรียมปลายทาง ข้อมูลประจำตัว การปรับขนาด และการสังเกตการณ์ | คุณต้องการเฟรมเวิร์ก สถานะ มิดเดิลแวร์ หรือการประสานงานหลายเอเจนต์ของตัวเอง นี่คือเส้นทางการปรับใช้สำหรับโค้ด Agent Framework ในหลักสูตร |

การเรียกใช้ Foundry ไม่จำเป็นต้องมีเอเจนต์ที่บันทึกไว้ เรียกใช้ Responses API โดยตรงได้ หากแอปพลิเคชันของคุณส่งโมเดล คำสั่ง และเครื่องมือไปกับคำขอแต่ละครั้ง แยกตัวเลือกนี้ออกจาก prompt agent ที่บันทึกไว้: นิยามเอเจนต์จะอยู่ในแอปพลิเคชันของคุณ แทนที่จะอยู่ในทรัพยากรเอเจนต์ของ Foundry ที่มีเวอร์ชัน

> [!NOTE]
> เวิร์กโฟลว์แบบประกาศของ Foundry (พรีวิว) ยุติการให้บริการเมื่อวันที่ 1 ธันวาคม 2026 ใช้การประสานงานแบบใช้โค้ดด้วย Microsoft Agent Framework แทน การยุติการให้บริการนี้ไม่มีผลต่อการประสานงานแบบใช้โค้ดใน hosted agent ดู[คำแนะนำในการย้ายเวิร์กโฟลว์](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)

### Microsoft Copilot harness — รันไทม์ ไม่ใช่ประเภทเอเจนต์ใหม่

harness คือเอนจินที่อยู่รอบโมเดลและเรียกใช้ลูปของเอเจนต์ **Microsoft Copilot harness (พรีวิว)** ตัดสินใจขั้นตอนถัดไปขณะรัน เรียกใช้เครื่องมือ ใช้ทักษะ ทำงานกับไฟล์ในแซนด์บ็อกซ์ และมอบหมายงานให้เอเจนต์ย่อย Microsoft เรียกใช้ลูปและแซนด์บ็อกซ์นั้น ส่วนคุณจัดเตรียมความรู้ ทักษะ และเครื่องมือ

**ใน Foundry (พรีวิวสาธารณะ)** ซึ่งประกาศเมื่อวันที่ 28 ตุลาคม 2026 harness เป็นรันไทม์เสริมสำหรับ prompt agent ทรัพยากรของคุณยังคงเป็น prompt agent และคุณยังคงเรียกใช้ผ่าน Responses API การเลือกรันไทม์นี้ไม่ได้เปลี่ยนเอเจนต์ของคุณให้เป็น hosted agent

มีเครื่องมือระบบไฟล์ เชลล์ การดึงข้อมูลจากเว็บ และเอเจนต์ย่อยในตัว รวมถึงเครื่องมือ MCP ที่รองรับและทักษะที่นำกลับมาใช้ใหม่ได้ซึ่งจัดแพ็กเกจเป็นโฟลเดอร์พร้อม `SKILL.md` การสนทนาแต่ละครั้งจะได้รับพื้นที่ทำงานแบบแซนด์บ็อกซ์แยกต่างหาก เชื่อมโยงแนวคิดนี้กับ[วิศวกรรมบริบทในบทเรียน 12](../12-context-engineering/README.md): ทักษะช่วยให้เอเจนต์มีขั้นตอนที่นำกลับมาใช้ใหม่ได้และบริบทประกอบสำหรับการทำงาน

**ใน Copilot Studio (พรีวิว)** harness เป็นอีกทางเลือกหนึ่งแทน harness มาตรฐาน อธิบายเอเจนต์ด้วยภาษาธรรมชาติแทนการสร้างหัวข้อการสนทนาอย่างชัดเจน ทักษะใช้แทนเครื่องมือพรอมป์ต hooks ใช้แทนหัวข้อ และมี code interpreter มาให้ในตัว Memory (พรีวิว) เพิ่มบริบทจากการโต้ตอบก่อนหน้า ดู[บทเรียน 13](../13-agent-memory/README.md) สำหรับแนวคิดพื้นฐานเกี่ยวกับหน่วยความจำ การสร้าง ทดสอบ ประเมิน และใช้งานเอเจนต์เหล่านี้อาจใช้ Copilot Credits ผ่านการเรียกเก็บเงินตามการใช้งาน

ตรวจสอบข้อจำกัดของพรีวิวก่อนเลือกใช้ ใน Foundry ให้เลือก harness เฉพาะตอนสร้างเอเจนต์เท่านั้น คุณไม่สามารถสลับเอเจนต์ที่มีอยู่แล้วได้ และไม่รองรับการนำโมเดลของคุณเองมาใช้ ใน Copilot Studio คุณก็เลือกตอนสร้างเช่นกัน แต่เอกสารปัจจุบันรองรับการสร้างเอเจนต์ที่ใช้ harness จากเอเจนต์ที่ใช้ harness มาตรฐาน ส่วนการโอนกลับยังไม่รองรับ อย่าคิดว่าทั้งสองแพลตฟอร์มมีตัวเลือกการย้ายข้อมูลเหมือนกัน Microsoft ไม่แนะนำให้ใช้พรีวิว Foundry harness กับเวิร์กโหลดจริง

### ฉันควรเลือกแบบใด?

> Q: เอเจนต์ของฉันอยู่ใน Teams หรือ Outlook และฉันต้องการให้ Microsoft จัดการทุกอย่าง
>
> A: เลือกเอเจนต์แบบประกาศที่ใช้เอนจินของ Microsoft 365 Copilot

> Q: ฉันต้องการเอเจนต์ที่มีการกำกับดูแลใน Azure ซึ่งสร้างได้รวดเร็วที่สุด
>
> A: เริ่มต้นด้วย Foundry prompt agent

> Q: prompt agent ของฉันต้องทำงานหลายขั้นตอนกับไฟล์ เครื่องมือ และทักษะ และฉันยอมรับพรีวิวได้
>
> A: พิจารณา prompt agent ที่ใช้ Microsoft Copilot harness (พรีวิว)

> Q: ฉันต้องการเฟรมเวิร์ก สถานะ มิดเดิลแวร์ หรือการประสานงานหลายเอเจนต์ของตัวเอง
>
> A: เลือก Foundry hosted agent

> Q: ฉันต้องการใช้โมเดลและการประสานงานของตัวเอง แต่ผู้ใช้พบกับเอเจนต์ผ่าน Microsoft 365 Copilot
>
> A: เลือกเอเจนต์เอนจินแบบกำหนดเอง

หลักจำง่ายๆ: **ต้องการให้ Microsoft จัดการส่วนสมองใช่ไหม? เลือกเอเจนต์แบบประกาศหรือ prompt agent ต้องการเป็นเจ้าของส่วนสมองเองใช่ไหม? เลือกเอเจนต์เอนจินแบบกำหนดเองหรือ hosted agent** ในที่นี้ “สมอง” หมายถึงการประสานงาน ไม่ใช่แค่การเลือกโมเดล

### ทดสอบความเข้าใจ

**1. Microsoft Copilot harness เป็นประเภทเอเจนต์ใหม่หรือไม่?**

<details>
<summary>คำตอบ</summary>

ไม่ใช่ แต่เป็นตัวเลือกรันไทม์ ส่วน Foundry prompt agent ยังคงเป็น prompt agent
</details>

**2. Foundry agent ประเภทใดที่ปรับใช้โค้ด Microsoft Agent Framework?**

<details>
<summary>คำตอบ</summary>

Hosted agent
</details>

**3. เอเจนต์ Microsoft 365 ประเภทใดที่ใช้ตัวประสานงานของ Copilot เอง?**

<details>
<summary>คำตอบ</summary>

เอเจนต์แบบประกาศ
</details>

## ฉันสามารถผสานรวมเครื่องมือในระบบนิเวศ Azure ที่มีอยู่ได้โดยตรง หรือต้องใช้โซลูชันแบบแยกต่างหาก?

คำตอบคือได้ คุณสามารถผสานรวมเครื่องมือในระบบนิเวศ Azure ที่มีอยู่กับ Microsoft Foundry Agent Service ได้โดยตรง โดยเฉพาะอย่างยิ่ง เนื่องจากบริการนี้ได้รับการสร้างขึ้นให้ทำงานร่วมกับบริการ Azure อื่นๆ ได้อย่างราบรื่น ตัวอย่างเช่น คุณสามารถผสานรวม Bing, Azure AI Search และ Azure Functions ได้ นอกจากนี้ยังผสานรวมกับ Microsoft Foundry ได้อย่างลึกซึ้งอีกด้วย

Microsoft Agent Framework ยังผสานรวมกับบริการ Azure ผ่าน `FoundryChatClient` และ Azure identity ซึ่งช่วยให้คุณเรียกใช้บริการ Azure ได้โดยตรงจากเครื่องมือของเอเจนต์

## โค้ดตัวอย่าง

สำหรับโน้ตบุ๊ก Foundry ให้ทำ[การตั้งค่าหลักสูตรและตรวจสอบการลงชื่อเข้าใช้](../00-course-setup/README.md#verify-your-setup)ให้เสร็จ โน้ตบุ๊ก Azure OpenAI แยกต่างหากจะเรียกใช้โมเดลโดยตรง การเรียกใช้โน้ตบุ๊กนั้นสำเร็จไม่ได้ตรวจสอบการเข้าถึงโปรเจ็กต์ Foundry ของคุณ

- แบบฝึกหัดในพอร์ทัล: [สร้างเอเจนต์ใน Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [สร้างและเรียกใช้ Foundry prompt agent ด้วย Copilot harness (พรีวิว)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [ปรับใช้เอเจนต์ Agent Framework แบบ hosted](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## ยังมีคำถามเกี่ยวกับเฟรมเวิร์กเอเจนต์ AI อีกไหม?

เข้าร่วม[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะผู้เรียนคนอื่นๆ เข้าร่วมเวลาทำการให้คำปรึกษา และรับคำตอบสำหรับคำถามเกี่ยวกับ AI Agents ของคุณ

## ข้อมูลอ้างอิง

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">ภาพรวม Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">เปรียบเทียบเอเจนต์แบบประกาศและเอเจนต์เอนจินแบบกำหนดเองของ Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">ภาพรวม Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agent ใน Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">ปรับใช้ hosted agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">ตัวอย่าง Microsoft Agent Framework hosted agent</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">ใช้ Microsoft Copilot harness กับ prompt agent (พรีวิว)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">ประกาศ Microsoft Copilot harness ใน Foundry (28 ตุลาคม 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness ใน Copilot Studio (พรีวิว)</a>

## บทเรียนก่อนหน้า

[รู้เบื้องต้นเกี่ยวกับเอเจนต์ AI และกรณีการใช้งานเอเจนต์](../01-intro-to-ai-agents/README.md)

## บทเรียนถัดไป

[ทำความเข้าใจรูปแบบการออกแบบเชิงเอเจนต์](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->