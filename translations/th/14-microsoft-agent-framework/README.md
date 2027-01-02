# สำรวจ Microsoft Agent Framework

![Agent Framework](../../../translated_images/th/lesson-14-thumbnail.90df0065b9d234ee.webp)

### บทนำ

บทเรียนนี้จะครอบคลุมเรื่องต่อไปนี้:

- ทำความเข้าใจ Microsoft Agent Framework: คุณสมบัติหลักและคุณค่า  
- สำรวจแนวคิดหลักของ Microsoft Agent Framework
- รูปแบบ MAF ขั้นสูง: เวิร์กโฟลว์ มิดเดิลแวร์ และหน่วยความจำ

## เป้าหมายการเรียนรู้

เมื่อเรียนจบบทเรียนนี้ คุณจะทราบวิธีต่อไปนี้:

- สร้าง AI Agent ที่พร้อมใช้งานจริงด้วย Microsoft Agent Framework
- นำคุณสมบัติหลักของ Microsoft Agent Framework ไปใช้กับกรณีการใช้งานแบบเอเจนต์ของคุณ
- ใช้รูปแบบขั้นสูง ซึ่งรวมถึงเวิร์กโฟลว์ มิดเดิลแวร์ และการสังเกตการณ์

## ตัวอย่างโค้ด 

ดูตัวอย่างโค้ดสำหรับ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ได้ในที่เก็บนี้ ภายใต้ไฟล์ `xx-python-agent-framework` และ `xx-dotnet-agent-framework` ไฟล์

## ทำความเข้าใจ Microsoft Agent Framework

![บทนำเกี่ยวกับ Framework](../../../translated_images/th/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) คือเฟรมเวิร์กแบบรวมของ Microsoft สำหรับสร้าง AI Agent โดยมอบความยืดหยุ่นในการรองรับกรณีการใช้งานแบบเอเจนต์ที่หลากหลาย ทั้งในสภาพแวดล้อมการใช้งานจริงและการวิจัย ซึ่งรวมถึง:

- **การจัดการลำดับของเอเจนต์** ในสถานการณ์ที่ต้องใช้เวิร์กโฟลว์ทีละขั้นตอน
- **การจัดการพร้อมกัน** ในสถานการณ์ที่เอเจนต์ต้องทำงานให้เสร็จพร้อมกัน
- **การจัดการแชตกลุ่ม** ในสถานการณ์ที่เอเจนต์สามารถร่วมมือกันทำงานเดียวกัน
- **การจัดการส่งต่องาน** ในสถานการณ์ที่เอเจนต์ส่งต่องานให้กันเมื่อทำงานย่อยเสร็จ
- **การจัดการแบบแม่เหล็ก** ในสถานการณ์ที่เอเจนต์ผู้จัดการสร้างและแก้ไขรายการงาน รวมถึงประสานงานเอเจนต์ย่อยให้ทำงานเสร็จ

เพื่อให้ AI Agent พร้อมใช้งานจริง MAF ยังมีคุณสมบัติต่อไปนี้:

- **การสังเกตการณ์** ผ่านการใช้ OpenTelemetry ซึ่งติดตามทุกการทำงานของ AI Agent รวมถึงการเรียกใช้เครื่องมือ ขั้นตอนการจัดการ ลำดับการให้เหตุผล และการตรวจสอบประสิทธิภาพผ่านแดชบอร์ด Microsoft Foundry
- **ความปลอดภัย** ด้วยการโฮสต์เอเจนต์โดยตรงบน Microsoft Foundry ซึ่งมีการควบคุมความปลอดภัย เช่น การเข้าถึงตามบทบาท การจัดการข้อมูลส่วนตัว และความปลอดภัยของเนื้อหาในตัว
- **ความทนทาน** เนื่องจากเธรดและเวิร์กโฟลว์ของเอเจนต์สามารถหยุดชั่วคราว ดำเนินการต่อ และกู้คืนจากข้อผิดพลาดได้ จึงรองรับกระบวนการที่ทำงานเป็นเวลานาน
- **การควบคุม** เนื่องจากรองรับเวิร์กโฟลว์ที่มีมนุษย์ร่วมในกระบวนการ ซึ่งสามารถระบุให้งานต้องได้รับการอนุมัติจากมนุษย์ได้

Microsoft Agent Framework ยังมุ่งเน้นการทำงานร่วมกันได้ โดย:

- **ไม่ยึดติดกับคลาวด์** - เอเจนต์ทำงานได้ในคอนเทนเนอร์ ภายในองค์กร และบนคลาวด์หลายประเภท
- **ไม่ยึดติดกับผู้ให้บริการ** - สร้างเอเจนต์ผ่าน SDK ที่คุณต้องการได้ รวมถึง Azure OpenAI และ OpenAI
- **ผสานรวมมาตรฐานแบบเปิด** - เอเจนต์ใช้โปรโตคอลต่าง ๆ ได้ เช่น Agent-to-Agent(A2A) และ Model Context Protocol (MCP) เพื่อค้นหาและใช้เอเจนต์กับเครื่องมืออื่น ๆ
- **ปลั๊กอินและตัวเชื่อมต่อ** - เชื่อมต่อกับบริการข้อมูลและหน่วยความจำได้ เช่น Microsoft Fabric, SharePoint, Pinecone และ Qdrant

มาดูกันว่าคุณสมบัติเหล่านี้นำไปใช้กับแนวคิดหลักบางประการของ Microsoft Agent Framework อย่างไร

เรียกใช้โค้ด Microsoft Agent Framework ในเครื่อง ปรับใช้เป็นเอเจนต์ที่โฮสต์บน Microsoft Foundry หรือเชื่อมต่อกับเอเจนต์พรอมป์ต์ของ Foundry การใช้เอเจนต์พรอมป์ต์หมายความว่า Foundry เป็นผู้จัดการการทำงานของเอเจนต์นั้น ส่วนการปรับใช้เอเจนต์ที่โฮสต์หมายความว่าโค้ดของคุณเป็นผู้จัดการการทำงาน ขณะที่ Foundry ดูแลการโฮสต์ โปรดดู [ประเภทเอเจนต์ของ Microsoft โดยสังเขปในบทเรียนที่ 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) เพื่อแยกตัวเลือกเฟรมเวิร์กออกจากตัวเลือกรันไทม์และการโฮสต์

## แนวคิดหลักของ Microsoft Agent Framework

### เอเจนต์

![Agent Framework](../../../translated_images/th/agent-components.410a06daf87b4fef.webp)

**การสร้างเอเจนต์**

การสร้างเอเจนต์ทำได้โดยกำหนดบริการอนุมาน (ผู้ให้บริการ LLM),
ชุดคำสั่งที่ AI Agent ต้องทำตาม และ `name`.
ติดตั้งทรัพยากรที่จำเป็นสำหรับหลักสูตรและกำหนดค่าโปรเจกต์ Microsoft Foundry ของคุณ
โดยใช้ [คู่มือการตั้งค่าหลักสูตร](../00-course-setup/README.md) ก่อนเรียกใช้
ตัวอย่างเหล่านี้

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

สำหรับปลายทาง Azure OpenAI แบบแยกเดี่ยว โปรดดู [ตัวอย่าง Azure OpenAI ในบทเรียนที่ 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework ยังมีไคลเอ็นต์ OpenAI สองแบบ ความแตกต่างระหว่างไคลเอ็นต์ทั้งสองอยู่ที่
API ที่เรียกใช้:

• **`OpenAIChatClient`**: ใช้ Responses API ซึ่งเป็น API รุ่นใหม่กว่าที่หลักสูตรนี้ใช้กับเอเจนต์และเครื่องมือ

• **`OpenAIChatCompletionClient`**: ใช้ Chat Completions API ซึ่งเป็น API รุ่นเก่าที่ทำงานแบบ "ส่งข้อความแล้วรับข้อความกลับ" และยังใช้ในแอปที่มีอยู่จำนวนมาก

ในหลักสูตรนี้ ไคลเอ็นต์ทั้งสองเชื่อมต่อกับการปรับใช้โมเดลใน Microsoft Foundry คุณต้องส่งค่า
ให้กับไคลเอ็นต์ทั้งสอง `azure_endpoint` และ `credential`โดยใช้ค่า `AZURE_OPENAI_ENDPOINT` และ
`AZURE_OPENAI_DEPLOYMENT` จาก [คู่มือการตั้งค่าหลักสูตร](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

หากไม่แน่ใจว่าจะเลือกแบบใด ให้เลือก `OpenAIChatClient`. ค่า `model` คือ
ชื่อการปรับใช้ Foundry ของคุณ จึงเป็นไปตาม
[กำหนดการเลิกใช้งานโมเดลของ Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ไม่ใช่ของ OpenAI

สำหรับปลายทาง Chat Completions ที่เข้ากันได้กับ OpenAI ให้ระบุ URL พื้นฐานและโมเดล
ตัวอย่าง [MiniMax](https://platform.minimaxi.com/) นี้ยังต้องใช้ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

สำหรับเอเจนต์ระยะไกลที่ใช้โปรโตคอล A2A โปรดดู [ตัวอย่าง A2A ในบทเรียนที่ 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**การเรียกใช้เอเจนต์**

ใช้ `agent.run()` เพื่อรับการตอบกลับฉบับสมบูรณ์ หากต้องการรับการอัปเดตทันทีที่มาถึง
วนซ้ำผ่าน `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

การเรียกใช้เอเจนต์แต่ละครั้งยังมีตัวเลือกสำหรับกำหนดพารามิเตอร์ เช่น `max_tokens` ที่เอเจนต์ใช้ `tools` ที่เอเจนต์สามารถเรียกใช้ได้ และแม้แต่ `model` ที่ใช้กับเอเจนต์เอง

วิธีนี้มีประโยชน์ในกรณีที่ต้องใช้โมเดลหรือเครื่องมือเฉพาะเพื่อทำงานของผู้ใช้ให้เสร็จ

**เครื่องมือ**

กำหนดเครื่องมือได้ทั้งตอนกำหนดเอเจนต์:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

และตอนเรียกใช้เอเจนต์:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**เซสชันเอเจนต์**

ใช้ `agent.create_session()` และส่งเซสชันเดียวกันให้กับการเรียกใช้แต่ละครั้ง เพื่อรักษา
สถานะการสนทนาตลอดแต่ละเทิร์น การเรียกใช้โดยไม่มีเซสชันจะไม่แชร์บริบท
กับการเรียกใช้ครั้งถัดไป

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

จากนั้นคุณสามารถซีเรียลไลซ์เซสชันเพื่อจัดเก็บไว้ใช้ภายหลังได้:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**มิดเดิลแวร์เอเจนต์**

เอเจนต์โต้ตอบกับเครื่องมือและ LLM เพื่อทำงานของผู้ใช้ให้เสร็จ ในบางสถานการณ์ เราต้องการดำเนินการหรือติดตามการโต้ตอบระหว่างขั้นตอนเหล่านี้ มิดเดิลแวร์เอเจนต์ช่วยให้ทำสิ่งนี้ได้ผ่าน:

*มิดเดิลแวร์ฟังก์ชัน*

มิดเดิลแวร์นี้ช่วยให้เราดำเนินการระหว่างเอเจนต์กับเครื่องมือฟังก์ชัน/ที่เอเจนต์จะเรียกใช้ได้ ตัวอย่างการใช้งานคือเมื่อคุณต้องการบันทึกการเรียกใช้ฟังก์ชัน

ในโค้ดด้านล่าง `next` กำหนดว่าจะเรียกมิดเดิลแวร์ถัดไปหรือเรียกฟังก์ชันจริง

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*มิดเดิลแวร์แชต*

มิดเดิลแวร์นี้ช่วยให้เราดำเนินการหรือบันทึกการทำงานระหว่างเอเจนต์กับคำขอที่ส่งไปยัง LLM

ซึ่งมีข้อมูลสำคัญ เช่น `messages` ที่ส่งไปยังบริการ AI

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**หน่วยความจำเอเจนต์**

ในบทเรียนเรื่อง [หน่วยความจำเอเจนต์](../13-agent-memory/README.md)คุณได้เห็นแล้วว่าหน่วยความจำสำคัญอย่างไร:
ช่วยให้เอเจนต์จำสิ่งที่คุณบอกได้ คุณจึงไม่ต้องพูดซ้ำ
Microsoft Agent Framework มีองค์ประกอบพื้นฐานสำหรับหน่วยความจำสามอย่าง และแต่ละอย่าง
ต่อยอดจากอย่างก่อนหน้า คุณไม่จำเป็นต้องใช้ทั้งสามอย่างพร้อมกัน เริ่มจากเซสชันก่อน แล้ว
เพิ่มส่วนอื่น ๆ เมื่อเอเจนต์ของคุณต้องการ

*หน่วยความจำระยะสั้นด้วยเซสชัน*

เซสชัน **จะเก็บประวัติของการสนทนาหนึ่งครั้ง ลองนึกภาพว่าเป็นสมุดจดที่เอเจนต์** ใช้ระหว่างพูดคุยกัน คุณได้รู้จักเซสชันแล้วในหัวข้อเซสชันเอเจนต์ด้านบน:
เก็บไว้ขณะที่คุณพูดคุย

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

ไม่ต้องตั้งค่าอะไรเพิ่มเติม Agent Framework จะเก็บข้อความไว้ในเซสชันให้
โดยใช้ **ผู้ให้บริการประวัติ** (ซึ่งเป็นคอมโพเนนต์ที่โหลดและบันทึกข้อความ)
ที่ชื่อว่า `InMemoryHistoryProvider`. สมุดจดนี้จะคงอยู่ตราบเท่าที่โปรแกรมของคุณทำงาน

*บันทึกการสนทนาไว้ใช้ภายหลัง*

หากต้องการสนทนาต่อหลังจากแอปเริ่มทำงานใหม่ ให้บันทึกเซสชันแล้วโหลดกลับมาอีกครั้ง
`to_dict()` แปลงเซสชันพร้อมประวัติให้เป็นข้อมูลธรรมดาที่จัดเก็บเป็น JSON ได้:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

เอเจนต์ตอบว่า "Lisbon" ได้ เพราะเซสชันที่กู้คืนมายังคงมีข้อความก่อนหน้าอยู่
แอปจริงมักเก็บเซสชันที่บันทึกไว้แยกตามผู้ใช้ในฐานข้อมูล
แทนการเก็บไว้ในไฟล์ภายในเครื่อง

*หน่วยความจำระยะยาวด้วยผู้ให้บริการบริบท*

บางครั้งเอเจนต์ควรจดจำข้อเท็จจริงข้าม *การสนทนา* ครั้งต่าง ๆ เช่น
ที่นั่งโปรดของนักเดินทาง ผู้ให้บริการ **บริบท** จะจัดการเรื่องนี้ โดยเป็นคลาสขนาดเล็กที่มี
ฮุกสองตัวซึ่ง Agent Framework เรียกใช้ทุกครั้งที่มีการเรียกใช้:

• **`before_run`**: ทำงานก่อนเรียกโมเดล ใช้เพิ่มสิ่งที่เอเจนต์ควรจำ เช่น "นักเดินทางคนนี้ชอบที่นั่งริมหน้าต่าง"

• **`after_run`**: ทำงานหลังจากโมเดลตอบกลับ ใช้ตรวจหาข้อเท็จจริงใหม่ที่ควรเก็บไว้

ต่อไปนี้คือตัวอย่างผู้ให้บริการขนาดเล็กที่จดจำความชอบประเภทหนึ่ง:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

หากต้องการใช้ ให้ส่งผู้ให้บริการไปยัง `as_agent()` พร้อมกับ `client` ตัวเดียวกับที่คุณสร้างไว้เมื่อ
เริ่มบทเรียนนี้:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

การเรียกใช้ครั้งที่สองเริ่มเซสชันใหม่ จึงมองไม่เห็นการสนทนาครั้งแรก แต่
เอเจนต์ยังคงแนะนำที่นั่งริมหน้าต่าง เพราะ `before_run` เพิ่มความชอบที่บันทึกไว้
ลงในคำสั่งของเอเจนต์ และเซสชันก็ยังทำงานตามเดิม: Agent Framework จะเพิ่มผู้ให้บริการประวัติในตัวโดยอัตโนมัติ
เว้นแต่คุณจะระบุผู้ให้บริการของคุณเอง

ตัวอย่างนี้เก็บความชอบไว้ในหน่วยความจำสำหรับผู้ใช้ทุกคน ซึ่งเหมาะสำหรับการเรียนรู้
ในแอปจริง คุณจะบันทึกความชอบแยกตามผู้ใช้ในฐานข้อมูล บริการหน่วยความจำสำเร็จรูปก็เชื่อมต่อ
ในลักษณะเดียวกัน ตัวอย่างเช่น แพ็กเกจเสริม `agent-framework-mem0` ชื่อ package (ซึ่งเป็นรุ่นก่อนเผยแพร่
ณ เวลาที่เขียน) มี `Mem0ContextProvider`และจัดเก็บความทรงจำไว้ใน
[Mem0](../13-agent-memory/README.md#mem0).

**การสังเกตการณ์เอเจนต์**

การสังเกตการณ์มีความสำคัญต่อการสร้างระบบเอเจนต์ที่เชื่อถือได้และบำรุงรักษาได้ MAF ผสานรวมกับ OpenTelemetry เพื่อให้มีการติดตามและมาตรวัดสำหรับการสังเกตการณ์ที่ดียิ่งขึ้น

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### เวิร์กโฟลว์

MAF มีเวิร์กโฟลว์ที่กำหนดขั้นตอนไว้ล่วงหน้าเพื่อทำงานให้เสร็จ และรวม AI Agent เป็นคอมโพเนนต์ในขั้นตอนเหล่านั้น

เวิร์กโฟลว์ประกอบด้วยคอมโพเนนต์หลายประเภทที่ช่วยให้ควบคุมโฟลว์ได้ดียิ่งขึ้น นอกจากนี้ เวิร์กโฟลว์ยังรองรับ **การจัดการเอเจนต์หลายตัว** และ **การบันทึกจุดตรวจ** เพื่อบันทึกสถานะของเวิร์กโฟลว์

คอมโพเนนต์หลักของเวิร์กโฟลว์ ได้แก่:

**ตัวดำเนินการ**

ตัวดำเนินการรับข้อความขาเข้า ทำงานที่ได้รับมอบหมาย แล้วสร้างข้อความขาออก ซึ่งจะช่วยให้เวิร์กโฟลว์ดำเนินไปสู่การทำงานโดยรวมให้เสร็จ ตัวดำเนินการอาจเป็น AI Agent หรือตรรกะแบบกำหนดเองก็ได้

**เส้นเชื่อม**

เส้นเชื่อมใช้กำหนดโฟลว์ของข้อความในเวิร์กโฟลว์ โดยมีประเภทดังนี้:

*เส้นเชื่อมโดยตรง* - การเชื่อมต่อตรงแบบหนึ่งต่อหนึ่งระหว่างตัวดำเนินการ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*เส้นเชื่อมแบบมีเงื่อนไข* - ทำงานเมื่อเป็นไปตามเงื่อนไขบางอย่าง ตัวอย่างเช่น เมื่อห้องพักโรงแรมไม่มีให้บริการ ตัวดำเนินการอาจแนะนำตัวเลือกอื่น

*เส้นเชื่อมแบบสวิตช์-เคส* - ส่งข้อความไปยังตัวดำเนินการต่าง ๆ ตามเงื่อนไขที่กำหนด ตัวอย่างเช่น หากลูกค้าที่เดินทางมีสิทธิ์พิเศษ งานของลูกค้าจะได้รับการจัดการผ่านเวิร์กโฟลว์อื่น

*เส้นเชื่อมแบบกระจายออก* - ส่งข้อความหนึ่งรายการไปยังหลายเป้าหมาย

*เส้นเชื่อมแบบรวมเข้า* - รวบรวมข้อความหลายรายการจากตัวดำเนินการต่าง ๆ แล้วส่งไปยังเป้าหมายเดียว

**เหตุการณ์**

เพื่อให้สังเกตการณ์เวิร์กโฟลว์ได้ดียิ่งขึ้น MAF มีเหตุการณ์ในตัวสำหรับการทำงาน ซึ่งรวมถึง:

- `WorkflowStartedEvent`  - เริ่มการทำงานของเวิร์กโฟลว์
- `WorkflowOutputEvent` - เวิร์กโฟลว์สร้างผลลัพธ์
- `WorkflowErrorEvent` - เวิร์กโฟลว์พบข้อผิดพลาด
- `ExecutorInvokeEvent`  - ตัวดำเนินการเริ่มประมวลผล
- `ExecutorCompleteEvent`  - ตัวดำเนินการประมวลผลเสร็จสิ้น
- `RequestInfoEvent` - มีการส่งคำขอ

## รูปแบบ MAF ขั้นสูง

หัวข้อด้านบนครอบคลุมแนวคิดหลักของ Microsoft Agent Framework เมื่อคุณสร้างเอเจนต์ที่ซับซ้อนขึ้น ต่อไปนี้คือรูปแบบขั้นสูงที่ควรพิจารณา:

- **การประกอบมิดเดิลแวร์**: เชื่อมโยงตัวจัดการมิดเดิลแวร์หลายตัว (การบันทึกข้อมูล การยืนยันตัวตน การจำกัดอัตรา) โดยใช้มิดเดิลแวร์ฟังก์ชันและแชตเพื่อควบคุมลักษณะการทำงานของเอเจนต์อย่างละเอียด
- **การบันทึกจุดตรวจของเวิร์กโฟลว์**: ใช้เหตุการณ์และการซีเรียลไลซ์ของเวิร์กโฟลว์เพื่อบันทึกและดำเนินกระบวนการเอเจนต์ที่ทำงานเป็นเวลานานต่อ
- **การเลือกเครื่องมือแบบไดนามิก**: ผสาน RAG กับคำอธิบายเครื่องมือและการลงทะเบียนเครื่องมือของ MAF เพื่อแสดงเฉพาะเครื่องมือที่เกี่ยวข้องกับแต่ละคำค้น
- **การส่งต่องานระหว่างเอเจนต์หลายตัว**: ใช้เส้นเชื่อมของเวิร์กโฟลว์และการกำหนดเส้นทางแบบมีเงื่อนไขเพื่อจัดการการส่งต่องานระหว่างเอเจนต์เฉพาะทาง

## การโฮสต์เอเจนต์ LangChain / และ LangGraph บน Microsoft Foundry

Microsoft Agent Framework คือ **ทำงานร่วมกันข้ามเฟรมเวิร์กได้** — คุณไม่ได้จำกัดอยู่แค่เอเจนต์ที่เขียนด้วย MAF หากคุณมีเอเจนต์ที่สร้างด้วย **LangChain** หรือ **LangGraph**, คุณสามารถเรียกใช้ในฐานะ **เอเจนต์ที่โฮสต์บน Microsoft Foundry** เพื่อให้ Foundry จัดการรันไทม์ เซสชัน การปรับขนาด ข้อมูลประจำตัว และปลายทางโปรโตคอลให้คุณ ขณะที่ตรรกะของเอเจนต์ยังคงอยู่ใน LangGraph

ทำได้โดยใช้ `langchain_azure_ai.agents.hosting` แพ็กเกจ ซึ่งเปิดเผยกราฟ LangGraph ที่คอมไพล์แล้วผ่านโปรโตคอลเดียวกับที่เอเจนต์ที่โฮสต์บน Foundry ใช้

**1. ติดตั้งส่วนเสริมสำหรับโฮสต์:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ส่วนเสริม `hosting` ติดตั้งไลบรารีโปรโตคอลของ Foundry ได้แก่ `azure-ai-agentserver-responses` (ปลายทางที่เข้ากันได้กับ OpenAI `/responses` ปลายทาง) และ `azure-ai-agentserver-invocations` (ปลายทางทั่วไป `/invocations` ปลายทาง).

**2. เลือกโปรโตคอลสำหรับโฮสต์:**

| โปรโตคอล | คลาสโฮสต์ | ปลายทาง | ใช้เมื่อ |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | คุณต้องการแชตที่เข้ากันได้กับ OpenAI การสตรีม ประวัติการตอบกลับ และการเชื่อมโยงบทสนทนา ซึ่งเป็นค่าเริ่มต้นที่แนะนำสำหรับเอเจนต์สนทนา |
| **Invocations** | `InvocationsHostServer` | `/invocations` | คุณต้องการรูปแบบ JSON ที่กำหนดเอง ปลายทางแบบเว็บฮุก หรือการประมวลผลที่ไม่ใช่การสนทนา |

เนื่องจาก **Responses API เป็น API หลักสำหรับการพัฒนาเอเจนต์บน Foundry**, ให้เริ่มต้นด้วย `ResponsesHostServer` สำหรับเอเจนต์ส่วนใหญ่

**3. กำหนดค่าตัวแปรสภาพแวดล้อม** (`az login` ก่อน เพื่อให้ `DefaultAzureCredential` ยืนยันตัวตนได้):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

เมื่อเอเจนต์ทำงานเป็นเอเจนต์ที่โฮสต์บน Foundry ในภายหลัง แพลตฟอร์มจะใส่ `FOUNDRY_PROJECT_ENDPOINT` ให้โดยอัตโนมัติ

**4. เปิดให้ใช้เอเจนต์ LangGraph ผ่านโปรโตคอล Responses:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

เรียกใช้ในเครื่องด้วย `python main.py`จากนั้นส่งคำขอ Responses ไปยัง `http://localhost:8088/responses`.

**พฤติกรรมสำคัญ:**

- **บทสนทนา**: ไคลเอ็นต์จะดำเนินบทสนทนาต่อโดยส่ง `previous_response_id` หรือ `conversation` ID หากกราฟของคุณคอมไพล์ด้วยตัวตรวจสอบจุดตรวจของ LangGraph Foundry จะผูกสถานะบทสนทนาเข้ากับจุดตรวจ (ให้ใช้ตัวตรวจสอบจุดตรวจแบบถาวรในระบบจริง ส่วน `MemorySaver` เหมาะสำหรับการทดสอบในเครื่อง).
- **การทำงานร่วมกับมนุษย์ในวงจร**: หากกราฟของคุณใช้ LangGraph `interrupt()`, `ResponsesHostServer` จะแสดงการขัดจังหวะที่รอดำเนินการเป็นรายการ Responses `function_call` / `mcp_approval_request` และไคลเอ็นต์จะดำเนินการต่อด้วยรายการที่ตรงกัน `function_call_output` / `mcp_approval_response`.
- **นำไปใช้บน Foundry**: ตัวอย่างในเครื่องนี้ `ResponsesHostServer` ไม่ได้เป็นเทมเพลตสำหรับนำไปใช้บน Foundry ด้วยตัวเอง หากต้องการนำไปใช้จริง ให้ทำตาม [คู่มือเริ่มต้นใช้งานเอเจนต์ที่โฮสต์ฉบับปัจจุบัน](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)แล้วเลือกเส้นทาง LangChain/เส้นทาง LangGraph และใช้ตัวอย่าง [เอเจนต์ที่โฮสต์บน Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). การนำไปใช้ต้องมีบทบาท **Foundry Project Manager** และข้อกำหนดเบื้องต้นเพิ่มเติมของโปรเจกต์ โปรดตรวจสอบเทมเพลตก่อนจัดเตรียมทรัพยากร

ตัวอย่างเวอร์ชันที่เรียกใช้ในเครื่องได้อยู่ใน [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). ดูรายละเอียดการสอนการโฮสต์ LangGraph ฉบับเต็ม ซึ่งรวมถึงโปรโตคอล Invocations สคีมาคำขอแบบกำหนดเอง และการแก้ไขปัญหาได้ที่ [โฮสต์เอเจนต์ LangGraph เป็นเอเจนต์ที่โฮสต์บน Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## ตัวอย่างโค้ด 

ดูตัวอย่างโค้ดสำหรับ Microsoft Agent Framework ได้ในที่เก็บนี้ ภายใต้ไดเรกทอรี `xx-python-agent-framework` และไฟล์ `xx-dotnet-agent-framework` ต่าง ๆ

## มีคำถามเพิ่มเติมเกี่ยวกับ Microsoft Agent Framework หรือไม่

เข้าร่วม [Discord ของ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะผู้เรียนคนอื่น ๆ เข้าร่วมช่วงเวลาตอบคำถาม และรับคำตอบสำหรับคำถามเกี่ยวกับ AI Agents ของคุณ
## บทเรียนก่อนหน้า

[หน่วยความจำสำหรับ AI Agents](../13-agent-memory/README.md)

## บทเรียนถัดไป

[การสร้างเอเจนต์ควบคุมคอมพิวเตอร์ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->