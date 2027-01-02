# สำรวจ Microsoft Agent Framework

![Agent Framework](../../../translated_images/th/lesson-14-thumbnail.90df0065b9d234ee.webp)

### บทนำ

บทเรียนนี้จะครอบคลุมเรื่อง:

- ทำความเข้าใจ Microsoft Agent Framework: คุณสมบัติสำคัญและคุณค่า  
- สำรวจแนวคิดหลักของ Microsoft Agent Framework
- รูปแบบขั้นสูงของ MAF: เวิร์กโฟลว์ มิดเดิลแวร์ และหน่วยความจำ

## เป้าหมายการเรียนรู้

หลังจากเรียนบทเรียนนี้จบ คุณจะทราบวิธี:

- สร้างเอเจนต์ AI ที่พร้อมใช้งานจริงโดยใช้ Microsoft Agent Framework
- นำคุณสมบัติหลักของ Microsoft Agent Framework ไปใช้กับกรณีการใช้งานแบบเอเจนต์ของคุณ
- ใช้รูปแบบขั้นสูง ซึ่งรวมถึงเวิร์กโฟลว์ มิดเดิลแวร์ และการสังเกตการณ์

## ตัวอย่างโค้ด 

ตัวอย่างโค้ดสำหรับ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) อยู่ในที่เก็บนี้ภายใต้ไฟล์ `xx-python-agent-framework` และ `xx-dotnet-agent-framework`

## ทำความเข้าใจ Microsoft Agent Framework

![Framework Intro](../../../translated_images/th/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) เป็นเฟรมเวิร์กแบบรวมของ Microsoft สำหรับสร้างเอเจนต์ AI โดยมีความยืดหยุ่นเพื่อรองรับกรณีการใช้งานแบบเอเจนต์ที่หลากหลาย ทั้งในสภาพแวดล้อมการใช้งานจริงและการวิจัย ซึ่งรวมถึง:

- **การประสานงานเอเจนต์แบบลำดับ** ในสถานการณ์ที่ต้องใช้เวิร์กโฟลว์แบบทีละขั้นตอน
- **การประสานงานแบบทำงานพร้อมกัน** ในสถานการณ์ที่เอเจนต์ต้องทำงานให้เสร็จพร้อมกัน
- **การประสานงานแบบแชตกลุ่ม** ในสถานการณ์ที่เอเจนต์สามารถร่วมมือกันทำงานเดียว
- **การประสานงานแบบส่งต่องาน** ในสถานการณ์ที่เอเจนต์ส่งต่องานให้กันเมื่อทำงานย่อยเสร็จ
- **การประสานงานแบบแม่เหล็ก** ในสถานการณ์ที่เอเจนต์ผู้จัดการสร้างและปรับเปลี่ยนรายการงาน พร้อมจัดการประสานงานเอเจนต์ย่อยเพื่อทำงานให้เสร็จ

เพื่อให้ใช้งานเอเจนต์ AI ในสภาพแวดล้อมการใช้งานจริงได้ MAF ยังมีคุณสมบัติสำหรับ:

- **การสังเกตการณ์** ผ่านการใช้ OpenTelemetry ซึ่งติดตามทุกการทำงานของเอเจนต์ AI รวมถึงการเรียกใช้เครื่องมือ ขั้นตอนการประสานงาน ลำดับการให้เหตุผล และการตรวจสอบประสิทธิภาพผ่านแดชบอร์ด Microsoft Foundry
- **ความปลอดภัย** โดยโฮสต์เอเจนต์บน Microsoft Foundry โดยตรง ซึ่งมีการควบคุมความปลอดภัย เช่น การเข้าถึงตามบทบาท การจัดการข้อมูลส่วนตัว และระบบความปลอดภัยของเนื้อหาในตัว
- **ความทนทาน** เนื่องจากเธรดและเวิร์กโฟลว์ของเอเจนต์สามารถหยุดชั่วคราว ทำงานต่อ และกู้คืนจากข้อผิดพลาดได้ ซึ่งช่วยให้รองรับกระบวนการที่ทำงานเป็นเวลานาน
- **การควบคุม** โดยรองรับเวิร์กโฟลว์ที่มีมนุษย์ร่วมในกระบวนการ ซึ่งสามารถระบุให้งานต้องได้รับการอนุมัติจากมนุษย์

Microsoft Agent Framework ยังให้ความสำคัญกับการทำงานร่วมกันได้ โดย:

- **ไม่ยึดติดกับผู้ให้บริการคลาวด์รายใดรายหนึ่ง** - เอเจนต์สามารถทำงานในคอนเทนเนอร์ ภายในองค์กร และบนคลาวด์หลายแห่ง
- **ไม่ยึดติดกับผู้ให้บริการรายใดรายหนึ่ง** - สามารถสร้างเอเจนต์ผ่าน SDK ที่คุณต้องการ รวมถึง Azure OpenAI และ OpenAI
- **ผสานรวมมาตรฐานเปิด** - เอเจนต์สามารถใช้โปรโตคอล เช่น Agent-to-Agent(A2A) และ Model Context Protocol (MCP) เพื่อค้นหาและใช้เอเจนต์และเครื่องมืออื่น ๆ
- **ปลั๊กอินและตัวเชื่อมต่อ** - สามารถเชื่อมต่อกับบริการข้อมูลและหน่วยความจำ เช่น Microsoft Fabric, SharePoint, Pinecone และ Qdrant

มาดูกันว่าคุณสมบัติเหล่านี้นำไปใช้กับแนวคิดหลักบางส่วนของ Microsoft Agent Framework อย่างไร

เรียกใช้โค้ด Microsoft Agent Framework ในเครื่องของคุณ ปรับใช้เป็นเอเจนต์ที่โฮสต์บน Microsoft Foundry หรือเชื่อมต่อกับเอเจนต์พรอมป์ต์ของ Foundry การใช้เอเจนต์พรอมป์ต์หมายความว่า Foundry เป็นผู้ดำเนินการประสานงานของเอเจนต์นั้น ส่วนการปรับใช้เอเจนต์ที่โฮสต์หมายความว่าโค้ดของคุณเป็นผู้ดูแลการประสานงาน ขณะที่ Foundry จัดการการโฮสต์ อ่าน [ประเภทเอเจนต์ของ Microsoft โดยสังเขปในบทเรียน 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) เพื่อแยกตัวเลือกเฟรมเวิร์กออกจากตัวเลือกรันไทม์และการโฮสต์

## แนวคิดหลักของ Microsoft Agent Framework

### เอเจนต์

![Agent Framework](../../../translated_images/th/agent-components.410a06daf87b4fef.webp)

**การสร้างเอเจนต์**

การสร้างเอเจนต์ทำได้โดยกำหนดบริการอนุมาน (ผู้ให้บริการ LLM) และ
ชุดคำสั่งที่เอเจนต์ AI ต้องปฏิบัติตาม พร้อมกำหนด `name` ให้
ติดตั้งการขึ้นต่อกันของหลักสูตรและกำหนดค่าโปรเจ็กต์ Microsoft Foundry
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

สำหรับจุดเชื่อมต่อ Azure OpenAI แบบแยกต่างหาก ดู [ตัวอย่าง Azure OpenAI ในบทเรียน 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb)

Agent Framework ยังมีไคลเอนต์ OpenAI สองแบบ ความแตกต่างระหว่างไคลเอนต์ทั้งสองคือ API ที่
เรียกใช้:

• **`OpenAIChatClient`**: ใช้ Responses API ซึ่งเป็น API รุ่นใหม่ที่หลักสูตรนี้ใช้กับเอเจนต์และเครื่องมือ

• **`OpenAIChatCompletionClient`**: ใช้ Chat Completions API ซึ่งเป็น API รุ่นเก่าแบบ "ส่งข้อความ แล้วรับข้อความตอบกลับ" ที่แอปที่มีอยู่จำนวนมากยังคงใช้

ในหลักสูตรนี้ ไคลเอนต์ทั้งสองเชื่อมต่อกับการปรับใช้โมเดลใน Microsoft Foundry คุณส่ง
`azure_endpoint` และ `credential` ให้ไคลเอนต์ โดยใช้ค่า `AZURE_OPENAI_ENDPOINT` และ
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

หากไม่แน่ใจว่าจะเลือกแบบใด ให้เลือก `OpenAIChatClient` ค่า `model` คือ
ชื่อการปรับใช้ Foundry ของคุณ ดังนั้นจึงเป็นไปตามกำหนดการเลิกใช้งานโมเดลของ
[Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
แทนที่จะเป็นของ OpenAI

สำหรับจุดเชื่อมต่อ Chat Completions ที่เข้ากันได้กับ OpenAI ให้ระบุ URL พื้นฐานและโมเดล
ตัวอย่าง [MiniMax](https://platform.minimaxi.com/) นี้ยังต้องใช้ `MINIMAX_API_KEY` ด้วย

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

สำหรับเอเจนต์ระยะไกลที่ใช้โปรโตคอล A2A ดู [ตัวอย่าง A2A ในบทเรียน 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb)

**การเรียกใช้เอเจนต์**

ใช้ `agent.run()` เพื่อรับคำตอบฉบับสมบูรณ์ หากต้องการรับการอัปเดตทันทีที่มี
เข้ามา ให้ทำซ้ำวนไปกับ `agent.run(..., stream=True)`

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

การเรียกใช้เอเจนต์แต่ละครั้งยังสามารถกำหนดตัวเลือกเพื่อปรับแต่งพารามิเตอร์ต่าง ๆ เช่น `max_tokens` ที่เอเจนต์ใช้, `tools` ที่เอเจนต์สามารถเรียกใช้ และแม้แต่ `model` ที่ใช้กับเอเจนต์เอง

สิ่งนี้มีประโยชน์ในกรณีที่ต้องใช้โมเดลหรือเครื่องมือเฉพาะเพื่อทำงานของผู้ใช้ให้เสร็จ

**เครื่องมือ**

สามารถกำหนดเครื่องมือได้ทั้งในขณะที่กำหนดเอเจนต์:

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

และในขณะที่เรียกใช้เอเจนต์ด้วย:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**เซสชันของเอเจนต์**

ใช้ `agent.create_session()` และส่งเซสชันเดียวกันไปยังการเรียกใช้แต่ละครั้ง เพื่อเก็บ
สถานะการสนทนาต่อเนื่องข้ามแต่ละช่วง การเรียกใช้ที่ไม่มีเซสชันจะไม่แบ่งปันบริบท
กับการเรียกใช้ครั้งถัดไป

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

จากนั้นคุณสามารถแปลงเซสชันเป็นข้อมูลเพื่อจัดเก็บไว้ใช้ภายหลังได้:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**มิดเดิลแวร์ของเอเจนต์**

เอเจนต์โต้ตอบกับเครื่องมือและ LLM เพื่อทำงานของผู้ใช้ให้เสร็จ ในบางสถานการณ์ เราต้องการเรียกใช้หรือติดตามการทำงานระหว่างขั้นตอนเหล่านี้ มิดเดิลแวร์ของเอเจนต์ช่วยให้เราทำเช่นนี้ได้ผ่าน:

*มิดเดิลแวร์ของฟังก์ชัน*

มิดเดิลแวร์นี้ช่วยให้เราเรียกใช้การดำเนินการระหว่างเอเจนต์กับฟังก์ชัน/เครื่องมือที่เอเจนต์จะเรียกใช้ ตัวอย่างการใช้งานคือกรณีที่คุณต้องการบันทึกข้อมูลการเรียกใช้ฟังก์ชัน

ในโค้ดด้านล่าง `next` ใช้กำหนดว่าจะเรียกมิดเดิลแวร์ถัดไปหรือเรียกใช้ฟังก์ชันจริง

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*มิดเดิลแวร์ของแชต*

มิดเดิลแวร์นี้ช่วยให้เราเรียกใช้หรือบันทึกการดำเนินการระหว่างเอเจนต์กับคำขอที่ส่งไปยัง LLM

ซึ่งมีข้อมูลสำคัญ เช่น `messages` ที่ส่งไปยังบริการ AI

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**หน่วยความจำของเอเจนต์**

ใน [บทเรียนเรื่องหน่วยความจำของเอเจนต์](../13-agent-memory/README.md) คุณได้เรียนรู้ว่าทำไมหน่วยความจำจึงสำคัญ:
เพราะช่วยให้เอเจนต์จดจำสิ่งที่คุณบอกไว้ได้ คุณจึงไม่ต้องพูดซ้ำ
Microsoft Agent Framework มีองค์ประกอบพื้นฐานสำหรับหน่วยความจำให้คุณสามอย่าง โดยแต่ละอย่าง
ต่อยอดจากอย่างก่อนหน้า คุณไม่จำเป็นต้องใช้ทั้งสามอย่างพร้อมกัน เริ่มจากเซสชันก่อน แล้ว
เพิ่มส่วนอื่นเมื่อเอเจนต์ของคุณต้องการ

*หน่วยความจำระยะสั้นด้วยเซสชัน*

**เซสชัน** เก็บประวัติการสนทนาหนึ่งครั้ง ลองนึกภาพว่าเป็นสมุดจดที่เอเจนต์
ใช้ระหว่างพูดคุยกัน คุณได้พบกับเซสชันในหัวข้อเซสชันของเอเจนต์ด้านบนแล้ว:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

ไม่ต้องตั้งค่าอะไรเพิ่มเติม Agent Framework จะเก็บข้อความไว้ในเซสชันให้
โดยใช้ **ผู้ให้บริการประวัติ** ในตัว (องค์ประกอบที่โหลดและบันทึกข้อความ)
ชื่อ `InMemoryHistoryProvider` สมุดจดนี้จะอยู่ได้ตราบเท่าที่โปรแกรมของคุณยังทำงาน

*บันทึกการสนทนาไว้ใช้ภายหลัง*

หากต้องการสนทนาต่อหลังจากแอปเริ่มทำงานใหม่ ให้บันทึกเซสชันแล้วโหลดกลับมาอีกครั้ง
`to_dict()` แปลงเซสชัน รวมถึงประวัติ ให้เป็นข้อมูลธรรมดาที่คุณจัดเก็บเป็น JSON ได้:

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

เอเจนต์ตอบว่า "ลิสบอน" ได้ เพราะเซสชันที่กู้คืนยังมีข้อความก่อนหน้า
อยู่ แอปจริงมักจะเก็บเซสชันที่บันทึกไว้ของผู้ใช้แต่ละคนในฐานข้อมูล แทนที่จะเก็บ
ไว้ในไฟล์ภายในเครื่อง

*หน่วยความจำระยะยาวด้วยผู้ให้บริการบริบท*

บางครั้งเอเจนต์ควรจดจำข้อเท็จจริงข้ามการสนทนา *คนละครั้ง* เช่น
ที่นั่งโปรดของนักเดินทาง **ผู้ให้บริการบริบท** ทำหน้าที่นี้ โดยเป็นคลาสขนาดเล็กที่มี
ฮุกสองรายการ ซึ่ง Agent Framework เรียกใช้ทุกครั้งที่มีการเรียกใช้:

• **`before_run`**: ทำงานก่อนเรียกใช้โมเดล ใช้เพิ่มสิ่งที่เอเจนต์ควรจดจำ เช่น "นักเดินทางคนนี้ชอบที่นั่งริมหน้าต่าง"

• **`after_run`**: ทำงานหลังโมเดลตอบ ใช้ค้นหาข้อเท็จจริงใหม่ที่ควรเก็บไว้

ตัวอย่างผู้ให้บริการขนาดเล็กที่จดจำความชอบประเภทหนึ่งมีดังนี้:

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

หากต้องการใช้ ให้ส่งผู้ให้บริการไปยัง `as_agent()` พร้อมกับ `client` เดียวกันกับที่คุณสร้างไว้ตอน
เริ่มต้นบทเรียนนี้:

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

การเรียกใช้ครั้งที่สองเริ่มเซสชันใหม่ จึงไม่เห็นการสนทนาครั้งแรก แต่
เอเจนต์ยังคงแนะนำที่นั่งริมหน้าต่าง เพราะ `before_run` เพิ่มความชอบที่บันทึกไว้
ลงในคำสั่งของเอเจนต์ เซสชันก็ยังทำงานเหมือนเดิมด้วย: Agent Framework เพิ่ม
ผู้ให้บริการประวัติในตัวโดยอัตโนมัติ เว้นแต่คุณจะระบุผู้ให้บริการของคุณเอง

ตัวอย่างนี้เก็บความชอบไว้ในหน่วยความจำสำหรับผู้ใช้ทุกคน ซึ่งเหมาะสำหรับการเรียนรู้
ในแอปจริง คุณจะบันทึกข้อมูลแยกตามผู้ใช้ไว้ในฐานข้อมูล บริการหน่วยความจำสำเร็จรูปสามารถ
เสียบใช้งานได้ในลักษณะเดียวกัน ตัวอย่างเช่น แพ็กเกจเสริม `agent-framework-mem0` (ซึ่งยังเป็นรุ่นก่อนเผยแพร่
ในขณะที่เขียน) มี `Mem0ContextProvider` ที่จัดเก็บหน่วยความจำใน
[Mem0](../13-agent-memory/README.md#mem0)

**การสังเกตการณ์เอเจนต์**

การสังเกตการณ์มีความสำคัญต่อการสร้างระบบเอเจนต์ที่เชื่อถือได้และบำรุงรักษาได้ MAF ผสานรวมกับ OpenTelemetry เพื่อให้การติดตามและเมตริก ซึ่งช่วยให้สังเกตการณ์ได้ดียิ่งขึ้น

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

MAF มีเวิร์กโฟลว์ที่ประกอบด้วยขั้นตอนที่กำหนดไว้ล่วงหน้าเพื่อทำงานให้เสร็จ และรวมเอเจนต์ AI เป็นองค์ประกอบหนึ่งในขั้นตอนเหล่านั้น

เวิร์กโฟลว์ประกอบด้วยองค์ประกอบต่าง ๆ ที่ช่วยควบคุมลำดับการทำงานได้ดียิ่งขึ้น นอกจากนี้ เวิร์กโฟลว์ยังรองรับ **การประสานงานหลายเอเจนต์** และ **การบันทึกจุดตรวจสอบ** เพื่อบันทึกสถานะของเวิร์กโฟลว์

องค์ประกอบหลักของเวิร์กโฟลว์มีดังนี้:

**ตัวประมวลผล**

ตัวประมวลผลรับข้อความอินพุต ทำงานที่ได้รับมอบหมาย แล้วสร้างข้อความเอาต์พุต ซึ่งจะขับเคลื่อนเวิร์กโฟลว์ไปข้างหน้าเพื่อให้งานโดยรวมเสร็จสมบูรณ์ ตัวประมวลผลอาจเป็นเอเจนต์ AI หรือตรรกะแบบกำหนดเองก็ได้

**เส้นเชื่อม**

ใช้เส้นเชื่อมเพื่อกำหนดทิศทางการไหลของข้อความในเวิร์กโฟลว์ ซึ่งมีประเภทดังนี้:

*เส้นเชื่อมโดยตรง* - การเชื่อมต่อแบบหนึ่งต่อหนึ่งอย่างง่ายระหว่างตัวประมวลผล:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*เส้นเชื่อมแบบมีเงื่อนไข* - ทำงานเมื่อเป็นไปตามเงื่อนไขบางอย่าง เช่น เมื่อห้องพักในโรงแรมไม่มีให้บริการ ตัวประมวลผลสามารถแนะนำตัวเลือกอื่นได้

*เส้นเชื่อมแบบสวิตช์เคส* - กำหนดเส้นทางข้อความไปยังตัวประมวลผลต่าง ๆ ตามเงื่อนไขที่ระบุ เช่น หากลูกค้าผู้เดินทางมีสิทธิ์ระดับพิเศษ งานของลูกค้าก็จะได้รับการจัดการผ่านเวิร์กโฟลว์อีกชุดหนึ่ง

*เส้นเชื่อมแบบกระจายงาน* - ส่งข้อความหนึ่งรายการไปยังหลายเป้าหมาย

*เส้นเชื่อมแบบรวมงาน* - รวบรวมข้อความหลายรายการจากตัวประมวลผลต่าง ๆ แล้วส่งไปยังเป้าหมายเดียว

**เหตุการณ์**

ตรวจสอบ `event.type` ในแต่ละ `WorkflowEvent` เพื่อดูว่าเกิดอะไรขึ้น:

- `started` - การทำงานของเวิร์กโฟลว์เริ่มต้น
- `output` - เวิร์กโฟลว์สร้างเอาต์พุตใน `event.data`
- `failed` - เวิร์กโฟลว์สิ้นสุดลงพร้อมข้อผิดพลาด
- `executor_invoked` - ตัวประมวลผลเริ่มประมวลผล
- `executor_completed` - ตัวประมวลผลประมวลผลเสร็จ
- `request_info` - ตัวประมวลผลร้องขออินพุต ใช้ `event.request_id` เพื่อส่งคำตอบ

## รูปแบบ MAF ขั้นสูง

หัวข้อด้านบนครอบคลุมแนวคิดหลักของ Microsoft Agent Framework เมื่อคุณสร้างเอเจนต์ที่ซับซ้อนยิ่งขึ้น ต่อไปนี้คือรูปแบบขั้นสูงที่ควรพิจารณา:

- **การประกอบมิดเดิลแวร์**: เชื่อมต่อตัวจัดการมิดเดิลแวร์หลายตัว (การบันทึกข้อมูล การตรวจสอบสิทธิ์ การจำกัดอัตรา) โดยใช้มิดเดิลแวร์ของฟังก์ชันและแชต เพื่อควบคุมพฤติกรรมของเอเจนต์ได้อย่างละเอียด
- **การบันทึกจุดตรวจสอบของเวิร์กโฟลว์**: ใช้เหตุการณ์ของเวิร์กโฟลว์และการแปลงเป็นข้อมูลเพื่อบันทึกและทำงานต่อในกระบวนการเอเจนต์ที่ใช้เวลานาน
- **การเลือกเครื่องมือแบบไดนามิก**: ผสานการทำ RAG กับคำอธิบายเครื่องมือและการลงทะเบียนเครื่องมือของ MAF เพื่อแสดงเฉพาะเครื่องมือที่เกี่ยวข้องกับแต่ละคำถาม
- **การส่งต่องานระหว่างหลายเอเจนต์**: ใช้เส้นเชื่อมของเวิร์กโฟลว์และการกำหนดเส้นทางแบบมีเงื่อนไขเพื่อประสานการส่งต่องานระหว่างเอเจนต์เฉพาะทาง

## การโฮสต์เอเจนต์ LangChain / LangGraph บน Microsoft Foundry

Microsoft Agent Framework เป็น **รองรับการทำงานร่วมกันระหว่างเฟรมเวิร์ก** — คุณไม่ได้จำกัดอยู่แค่เอเจนต์ที่เขียนด้วย MAF หากคุณมีเอเจนต์ที่สร้างด้วย **LangChain** หรือ **LangGraph**, คุณสามารถเรียกใช้เอเจนต์นั้นเป็น **เอเจนต์ที่โฮสต์บน Microsoft Foundry** เพื่อให้ Foundry จัดการรันไทม์ เซสชัน การปรับขนาด ข้อมูลประจำตัว และเอนด์พอยต์ของโปรโตคอลให้ ขณะที่ตรรกะของเอเจนต์ยังคงอยู่ใน LangGraph

ดำเนินการได้ด้วย `langchain_azure_ai.agents.hosting` แพ็กเกจ ซึ่งเปิดเผยกราฟ LangGraph ที่คอมไพล์แล้วผ่านโปรโตคอลเดียวกับที่เอเจนต์ซึ่งโฮสต์บน Foundry ใช้

**1. ติดตั้งส่วนเสริมสำหรับการโฮสต์:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ส่วนเสริม `hosting` ติดตั้งไลบรารีโปรโตคอลของ Foundry: `azure-ai-agentserver-responses` (เอนด์พอยต์ที่เข้ากันได้กับ OpenAI `/responses` เอนด์พอยต์) และ `azure-ai-agentserver-invocations` (เอนด์พอยต์ทั่วไป `/invocations` เอนด์พอยต์).

**2. เลือกโปรโตคอลสำหรับการโฮสต์:**

| โปรโตคอล | คลาสโฮสต์ | เอนด์พอยต์ | ใช้เมื่อ |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | คุณต้องการแชตที่เข้ากันได้กับ OpenAI การสตรีม ประวัติการตอบกลับ และการจัดชุดข้อความสนทนา ซึ่งเป็นค่าเริ่มต้นที่แนะนำสำหรับเอเจนต์สนทนา |
| **Invocations** | `InvocationsHostServer` | `/invocations` | คุณต้องการรูปแบบ JSON แบบกำหนดเอง เอนด์พอยต์ลักษณะเว็บฮุก หรือการประมวลผลที่ไม่ใช่การสนทนา |

เนื่องจาก **Responses API เป็น API หลักสำหรับการพัฒนาในรูปแบบเอเจนต์บน Foundry**, ให้เริ่มต้นด้วย `ResponsesHostServer` สำหรับเอเจนต์ส่วนใหญ่

**3. กำหนดค่าตัวแปรสภาพแวดล้อม** (`az login` ก่อน เพื่อให้ `DefaultAzureCredential` สามารถยืนยันตัวตนได้):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

เมื่อเอเจนต์ทำงานเป็นเอเจนต์ที่โฮสต์บน Foundry ในภายหลัง แพลตฟอร์มจะฉีดค่า `FOUNDRY_PROJECT_ENDPOINT` ให้อัตโนมัติ

**4. เปิดเผยเอเจนต์ LangGraph ผ่านโปรโตคอล Responses:**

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

**ลักษณะการทำงานสำคัญ:**

- **การสนทนา**: ไคลเอ็นต์ดำเนินการสนทนาต่อโดยส่ง `previous_response_id` หรือ `conversation` ID หากกราฟของคุณคอมไพล์ด้วยตัวตรวจสอบจุดตรวจของ LangGraph ทาง Foundry จะผูกสถานะการสนทนาเข้ากับจุดตรวจ (ควรใช้ตัวตรวจสอบจุดตรวจแบบถาวรในสภาพแวดล้อมการใช้งานจริง ส่วน `MemorySaver` เหมาะสำหรับการทดสอบในเครื่อง).
- **การทำงานร่วมกับมนุษย์**: หากกราฟของคุณใช้ LangGraph `interrupt()`, `ResponsesHostServer` จะแสดงการหยุดชะงักที่รอดำเนินการเป็นรายการ Responses `function_call` / `mcp_approval_request` และไคลเอ็นต์จะดำเนินการต่อด้วย `function_call_output` / `mcp_approval_response`.
- **การปรับใช้กับ Foundry**: ตัวอย่างในเครื่องนี้ `ResponsesHostServer` ไม่ได้เป็นเทมเพลตการปรับใช้กับ Foundry โดยตัวมันเอง หากต้องการปรับใช้จริง ให้ทำตาม [คู่มือเริ่มต้นใช้งานเอเจนต์ที่โฮสต์](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)เลือกเส้นทาง LangChain/เส้นทาง LangGraph แล้วใช้ [ตัวอย่างเอเจนต์ที่โฮสต์บน Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)การปรับใช้ต้องมีบทบาท **Foundry Project Manager** และข้อกำหนดเบื้องต้นเพิ่มเติมของโปรเจกต์ โปรดตรวจสอบเทมเพลตก่อนจัดเตรียมทรัพยากร

เวอร์ชันที่เรียกใช้ได้ในเครื่องของตัวอย่างนี้อยู่ใน [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)สำหรับคำแนะนำการโฮสต์ LangGraph ฉบับเต็ม ซึ่งรวมถึงโปรโตคอล Invocations สคีมาคำขอแบบกำหนดเอง และการแก้ไขปัญหา โปรดดูที่ [โฮสต์เอเจนต์ LangGraph เป็นเอเจนต์ที่โฮสต์บน Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## ตัวอย่างโค้ด 

ดูตัวอย่างโค้ดสำหรับ Microsoft Agent Framework ได้ในที่เก็บนี้ ภายใต้โฟลเดอร์ `xx-python-agent-framework` และไฟล์ `xx-dotnet-agent-framework` ต่าง ๆ

## ยังมีคำถามเกี่ยวกับ Microsoft Agent Framework อีกไหม

เข้าร่วม [Discord ของ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะกับผู้เรียนคนอื่น ๆ เข้าร่วมช่วงให้คำปรึกษา และรับคำตอบสำหรับคำถามเกี่ยวกับ AI Agents
## บทเรียนก่อนหน้า

[หน่วยความจำสำหรับ AI Agents](../13-agent-memory/README.md)

## บทเรียนถัดไป

[การสร้างเอเจนต์สำหรับใช้งานคอมพิวเตอร์ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->