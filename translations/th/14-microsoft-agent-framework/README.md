# สำรวจ Microsoft Agent Framework

![Agent Framework](../../../translated_images/th/lesson-14-thumbnail.90df0065b9d234ee.webp)

### บทนำ

บทเรียนนี้ครอบคลุมหัวข้อต่อไปนี้:

- ทำความเข้าใจ Microsoft Agent Framework: คุณสมบัติหลักและคุณประโยชน์  
- สำรวจแนวคิดหลักของ Microsoft Agent Framework
- รูปแบบขั้นสูงของ MAF: เวิร์กโฟลว์ มิดเดิลแวร์ และหน่วยความจำ

## เป้าหมายการเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- สร้างเอเจนต์ AI ที่พร้อมใช้งานจริงด้วย Microsoft Agent Framework
- ประยุกต์ใช้คุณสมบัติหลักของ Microsoft Agent Framework กับกรณีใช้งานเอเจนต์ของคุณ
- ใช้รูปแบบขั้นสูงที่ครอบคลุมเวิร์กโฟลว์ มิดเดิลแวร์ และการสังเกตการณ์

## ตัวอย่างโค้ด 

ตัวอย่างโค้ดสำหรับ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) อยู่ในรีโพซิทอรีนี้ในไฟล์ `xx-python-agent-framework` และ `xx-dotnet-agent-framework` ตามลำดับ

## ทำความเข้าใจ Microsoft Agent Framework

![บทนำเกี่ยวกับ Framework](../../../translated_images/th/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) เป็นเฟรมเวิร์กแบบรวมศูนย์ของ Microsoft สำหรับสร้างเอเจนต์ AI โดยมีความยืดหยุ่นในการรองรับกรณีใช้งานเอเจนต์ที่หลากหลายทั้งในสภาพแวดล้อมการใช้งานจริงและการวิจัย ได้แก่:

- **การประสานงานเอเจนต์แบบลำดับ** สำหรับสถานการณ์ที่ต้องใช้เวิร์กโฟลว์แบบทีละขั้นตอน
- **การประสานงานแบบพร้อมกัน** สำหรับสถานการณ์ที่เอเจนต์ต้องทำงานให้เสร็จพร้อมกัน
- **การประสานงานแบบแชตกลุ่ม** สำหรับสถานการณ์ที่เอเจนต์สามารถร่วมมือกันทำงานหนึ่งงาน
- **การประสานงานแบบส่งต่องาน** สำหรับสถานการณ์ที่เอเจนต์ส่งต่องานให้กันเมื่อแต่ละงานย่อยเสร็จสิ้น
- **การประสานงานแบบ Magnetic** สำหรับสถานการณ์ที่เอเจนต์ผู้จัดการสร้างและปรับเปลี่ยนรายการงาน รวมถึงประสานงานเอเจนต์ย่อยเพื่อให้งานเสร็จสิ้น

เพื่อรองรับการนำเอเจนต์ AI ไปใช้งานจริง MAF ยังมีคุณสมบัติสำหรับ:

- **การสังเกตการณ์** ผ่านการใช้ OpenTelemetry เพื่อติดตามทุกการกระทำของเอเจนต์ AI รวมถึงการเรียกใช้เครื่องมือ ขั้นตอนการประสานงาน ลำดับการให้เหตุผล และการตรวจสอบประสิทธิภาพผ่านแดชบอร์ด Microsoft Foundry
- **ความปลอดภัย** ด้วยการโฮสต์เอเจนต์โดยตรงบน Microsoft Foundry ซึ่งมีมาตรการควบคุมความปลอดภัย เช่น การเข้าถึงตามบทบาท การจัดการข้อมูลส่วนตัว และการป้องกันเนื้อหาที่ไม่ปลอดภัยในตัว
- **ความทนทาน** เนื่องจากเธรดของเอเจนต์และเวิร์กโฟลว์สามารถหยุดชั่วคราว ทำงานต่อ และกู้คืนจากข้อผิดพลาดได้ จึงรองรับกระบวนการที่ใช้เวลานานขึ้น
- **การควบคุม** เนื่องจากรองรับเวิร์กโฟลว์ที่มีมนุษย์ร่วมตัดสินใจ โดยระบุได้ว่างานใดต้องได้รับการอนุมัติจากมนุษย์

Microsoft Agent Framework ยังมุ่งเน้นการทำงานร่วมกันกับระบบอื่นด้วยวิธีต่อไปนี้:

- **ไม่จำกัดผู้ให้บริการคลาวด์** - เอเจนต์สามารถทำงานในคอนเทนเนอร์ ภายในองค์กร และบนคลาวด์หลายผู้ให้บริการ
- **ไม่จำกัดผู้ให้บริการ** - สามารถสร้างเอเจนต์ด้วย SDK ที่คุณต้องการ รวมถึง Azure OpenAI และ OpenAI
- **ผสานรวมมาตรฐานเปิด** - เอเจนต์สามารถใช้โพรโทคอล เช่น Agent-to-Agent(A2A) และ Model Context Protocol (MCP) เพื่อค้นหาและใช้เอเจนต์และเครื่องมืออื่น
- **ปลั๊กอินและตัวเชื่อมต่อ** - สามารถเชื่อมต่อกับบริการข้อมูลและหน่วยความจำ เช่น Microsoft Fabric, SharePoint, Pinecone และ Qdrant

มาดูกันว่าคุณสมบัติเหล่านี้นำไปใช้กับแนวคิดหลักบางส่วนของ Microsoft Agent Framework อย่างไร

เรียกใช้โค้ด Microsoft Agent Framework บนเครื่องของคุณ ปรับใช้กับ Microsoft Foundry เป็นเอเจนต์ที่โฮสต์ หรือเชื่อมต่อกับเอเจนต์แบบพรอมป์ต์ของ Foundry การใช้เอเจนต์แบบพรอมป์ต์หมายถึง Foundry จัดการการประสานงานของเอเจนต์นั้น ส่วนการปรับใช้เอเจนต์ที่โฮสต์หมายถึงโค้ดของคุณจัดการการประสานงาน ขณะที่ Foundry จัดการการโฮสต์ โปรดดู [ภาพรวมประเภทเอเจนต์ของ Microsoft ในบทเรียนที่ 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) เพื่อแยกการเลือกเฟรมเวิร์กออกจากการเลือกรันไทม์และการโฮสต์

## แนวคิดหลักของ Microsoft Agent Framework

### เอเจนต์

![Agent Framework](../../../translated_images/th/agent-components.410a06daf87b4fef.webp)

**การสร้างเอเจนต์**

การสร้างเอเจนต์ทำได้โดยกำหนดบริการอนุมาน (ผู้ให้บริการ LLM)ชุด
คำสั่งให้เอเจนต์ AI ปฏิบัติตาม และกำหนด `name`.
ติดตั้งแพ็กเกจที่หลักสูตรต้องใช้และกำหนดค่าโปรเจกต์ Microsoft Foundry ของคุณ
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

สำหรับ endpoint ของ Azure OpenAI แบบสแตนด์อโลน โปรดดู [ตัวอย่าง Azure OpenAI ในบทเรียนที่ 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
หากคุณใช้ OpenAI ด้วย ให้ตั้งค่า `OPENAI_API_KEY` ในสภาพแวดล้อมของคุณ `OpenAIChatClient`
ใช้ Responses API และ `OpenAIChatCompletionClient` ใช้ Chat Completions API

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

สำหรับ endpoint ของ Chat Completions ที่เข้ากันได้กับ OpenAI ให้ระบุ URL ฐานและโมเดล
ตัวอย่าง [MiniMax](https://platform.minimaxi.com/) นี้ยังต้องใช้ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

สำหรับเอเจนต์ระยะไกลที่ใช้โพรโทคอล A2A โปรดดู [ตัวอย่าง A2A ในบทเรียนที่ 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**การเรียกใช้เอเจนต์**

ใช้ `agent.run()` เพื่อรับคำตอบที่สมบูรณ์ หากต้องการรับข้อมูลอัปเดตทันทีที่มาถึง
ให้วนซ้ำผ่าน `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

การเรียกใช้เอเจนต์แต่ละครั้งยังมีตัวเลือกเพื่อปรับแต่งพารามิเตอร์ เช่น `max_tokens` ที่เอเจนต์ใช้ `tools` ที่เอเจนต์สามารถเรียกใช้ และแม้แต่ `model` ที่ใช้กับเอเจนต์เอง

สิ่งนี้มีประโยชน์ในกรณีที่ต้องใช้โมเดลหรือเครื่องมือเฉพาะเพื่อทำงานของผู้ใช้ให้เสร็จ

**เครื่องมือ**

สามารถกำหนดเครื่องมือได้ทั้งขณะกำหนดเอเจนต์:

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

และขณะเรียกใช้เอเจนต์:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**เซสชันของเอเจนต์**

ใช้ `agent.create_session()` และส่งเซสชันเดียวกันให้กับการเรียกใช้แต่ละครั้งเพื่อรักษา
สถานะการสนทนาระหว่างแต่ละรอบ การเรียกใช้โดยไม่มีเซสชันจะไม่แชร์บริบท
กับการเรียกใช้ครั้งถัดไป

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

จากนั้นคุณสามารถแปลงเซสชันเป็นรูปแบบที่จัดเก็บได้เพื่อใช้ภายหลัง:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**มิดเดิลแวร์ของเอเจนต์**

เอเจนต์โต้ตอบกับเครื่องมือและ LLM เพื่อทำงานของผู้ใช้ให้เสร็จ ในบางสถานการณ์ เราต้องการดำเนินการหรือติดตามระหว่างการโต้ตอบเหล่านี้ มิดเดิลแวร์ของเอเจนต์ช่วยให้ทำได้ผ่าน:

*มิดเดิลแวร์ฟังก์ชัน*

มิดเดิลแวร์นี้ช่วยให้เราดำเนินการระหว่างเอเจนต์กับฟังก์ชัน/เครื่องมือที่เอเจนต์จะเรียกใช้ ตัวอย่างการใช้งานคือเมื่อต้องการบันทึกข้อมูลการเรียกฟังก์ชัน

ในโค้ดด้านล่าง `next` กำหนดว่าจะเรียกมิดเดิลแวร์ถัดไปหรือฟังก์ชันจริง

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

มิดเดิลแวร์นี้ช่วยให้เราดำเนินการหรือบันทึกข้อมูลระหว่างเอเจนต์กับคำขอที่ส่งไปยัง LLM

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

**หน่วยความจำของเอเจนต์**

ตามที่กล่าวไว้ในบทเรียน `Agentic Memory` หน่วยความจำเป็นองค์ประกอบสำคัญที่ช่วยให้เอเจนต์ทำงานในบริบทต่างๆ ได้ MAF มีหน่วยความจำหลายประเภท:

*พื้นที่จัดเก็บในหน่วยความจำ*

เป็นหน่วยความจำที่จัดเก็บในเซสชันระหว่างที่แอปพลิเคชันทำงาน

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*ข้อความแบบถาวร*

หน่วยความจำนี้ใช้จัดเก็บประวัติการสนทนาข้ามเซสชัน โดยกำหนดด้วย `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*หน่วยความจำแบบไดนามิก*

หน่วยความจำนี้จะถูกเพิ่มลงในบริบทก่อนเรียกใช้เอเจนต์ โดยสามารถจัดเก็บในบริการภายนอก เช่น mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**การสังเกตการณ์เอเจนต์**

การสังเกตการณ์มีความสำคัญต่อการสร้างระบบเอเจนต์ที่เชื่อถือได้และบำรุงรักษาได้ MAF ผสานรวมกับ OpenTelemetry เพื่อให้มีการติดตามและการวัดค่าที่ช่วยให้สังเกตการณ์ได้ดียิ่งขึ้น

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

MAF มีเวิร์กโฟลว์ซึ่งเป็นขั้นตอนที่กำหนดไว้ล่วงหน้าเพื่อทำงานให้เสร็จ และมีเอเจนต์ AI เป็นองค์ประกอบในขั้นตอนเหล่านั้น

เวิร์กโฟลว์ประกอบด้วยองค์ประกอบต่างๆ ที่ช่วยให้ควบคุมลำดับการทำงานได้ดียิ่งขึ้น เวิร์กโฟลว์ยังรองรับ **การประสานงานหลายเอเจนต์** และ **การสร้างจุดตรวจ** เพื่อบันทึกสถานะของเวิร์กโฟลว์

องค์ประกอบหลักของเวิร์กโฟลว์ ได้แก่:

**ตัวดำเนินการ**

ตัวดำเนินการรับข้อความขาเข้า ทำงานที่ได้รับมอบหมาย แล้วสร้างข้อความขาออก ซึ่งช่วยให้เวิร์กโฟลว์ดำเนินต่อไปเพื่อให้งานใหญ่เสร็จสิ้น ตัวดำเนินการอาจเป็นเอเจนต์ AI หรือตรรกะที่กำหนดเองก็ได้

**เส้นเชื่อม**

เส้นเชื่อมใช้กำหนดลำดับการส่งข้อความในเวิร์กโฟลว์ โดยมีประเภทดังนี้:

*เส้นเชื่อมโดยตรง* - การเชื่อมต่อแบบหนึ่งต่อหนึ่งอย่างง่ายระหว่างตัวดำเนินการ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*เส้นเชื่อมแบบมีเงื่อนไข* - ทำงานเมื่อเป็นไปตามเงื่อนไขที่กำหนด เช่น เมื่อไม่มีห้องพักในโรงแรม ตัวดำเนินการสามารถแนะนำตัวเลือกอื่นได้

*เส้นเชื่อมแบบ Switch-case* - ส่งข้อความไปยังตัวดำเนินการต่างๆ ตามเงื่อนไขที่กำหนด เช่น เมื่อลูกค้าด้านการเดินทางมีสิทธิพิเศษ งานของลูกค้าจะได้รับการจัดการผ่านเวิร์กโฟลว์อื่น

*เส้นเชื่อมแบบ Fan-out* - ส่งข้อความหนึ่งรายการไปยังปลายทางหลายแห่ง

*เส้นเชื่อมแบบ Fan-in* - รวบรวมข้อความหลายรายการจากตัวดำเนินการต่างๆ แล้วส่งไปยังปลายทางเดียว

**เหตุการณ์**

เพื่อให้สังเกตการณ์เวิร์กโฟลว์ได้ดียิ่งขึ้น MAF จึงมีเหตุการณ์ในตัวสำหรับการดำเนินงาน ได้แก่:

- `WorkflowStartedEvent`  เริ่มดำเนินเวิร์กโฟลว์
- `WorkflowOutputEvent` เวิร์กโฟลว์สร้างผลลัพธ์
- `WorkflowErrorEvent` เวิร์กโฟลว์พบข้อผิดพลาด
- `ExecutorInvokeEvent`  ตัวดำเนินการเริ่มประมวลผล
- `ExecutorCompleteEvent`  ตัวดำเนินการประมวลผลเสร็จสิ้น
- `RequestInfoEvent` มีการส่งคำขอ

## รูปแบบขั้นสูงของ MAF

ส่วนข้างต้นครอบคลุมแนวคิดหลักของ Microsoft Agent Framework เมื่อคุณสร้างเอเจนต์ที่ซับซ้อนขึ้น ต่อไปนี้คือรูปแบบขั้นสูงที่ควรพิจารณา:

- **การประกอบมิดเดิลแวร์**: เชื่อมต่อตัวจัดการมิดเดิลแวร์หลายตัว (การบันทึกข้อมูล การยืนยันตัวตน การจำกัดอัตรา) โดยใช้มิดเดิลแวร์ฟังก์ชันและแชตเพื่อควบคุมพฤติกรรมของเอเจนต์อย่างละเอียด
- **การสร้างจุดตรวจเวิร์กโฟลว์**: ใช้เหตุการณ์ของเวิร์กโฟลว์และการแปลงข้อมูลเป็นรูปแบบที่จัดเก็บได้ เพื่อบันทึกและเรียกคืนกระบวนการของเอเจนต์ที่ทำงานเป็นเวลานาน
- **การเลือกเครื่องมือแบบไดนามิก**: ผสาน RAG ที่ใช้ค้นหาจากคำอธิบายเครื่องมือเข้ากับการลงทะเบียนเครื่องมือของ MAF เพื่อแสดงเฉพาะเครื่องมือที่เกี่ยวข้องกับแต่ละคำถาม
- **การส่งต่องานระหว่างหลายเอเจนต์**: ใช้เส้นเชื่อมของเวิร์กโฟลว์และการกำหนดเส้นทางตามเงื่อนไขเพื่อประสานการส่งต่องานระหว่างเอเจนต์ที่มีความเชี่ยวชาญเฉพาะด้าน

## การโฮสต์ LangChain / เอเจนต์ LangGraph บน Microsoft Foundry

Microsoft Agent Framework **ทำงานร่วมกับเฟรมเวิร์กอื่นได้** คุณจึงไม่จำกัดอยู่แค่เอเจนต์ที่เขียนด้วย MAF หากคุณมีเอเจนต์ที่สร้างด้วย **LangChain** หรือ **LangGraph**, อยู่แล้ว คุณสามารถเรียกใช้เป็น **เอเจนต์ที่โฮสต์บน Microsoft Foundry** เพื่อให้ Foundry จัดการรันไทม์ เซสชัน การปรับขนาด ข้อมูลประจำตัว และ endpoint ของโพรโทคอลให้คุณ ขณะที่ตรรกะของเอเจนต์ยังคงอยู่ใน LangGraph

ทำได้ด้วยแพ็กเกจ `langchain_azure_ai.agents.hosting` ซึ่งเปิดให้เข้าถึงกราฟ LangGraph ที่คอมไพล์แล้วผ่านโพรโทคอลเดียวกับที่เอเจนต์ที่โฮสต์บน Foundry ใช้

**1. ติดตั้งส่วนเสริมสำหรับการโฮสต์:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ส่วนเสริม `hosting` ติดตั้งไลบรารีโพรโทคอลของ Foundry ได้แก่ `azure-ai-agentserver-responses` (endpoint `/responses` ที่เข้ากันได้กับ OpenAI) และ `azure-ai-agentserver-invocations` (endpoint `/invocations` แบบทั่วไป).

**2. เลือกโพรโทคอลการโฮสต์:**

| โพรโทคอล | คลาสโฮสต์ | Endpoint | ใช้เมื่อ |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | คุณต้องการแชตที่เข้ากันได้กับ OpenAI การสตรีม ประวัติคำตอบ และการจัดเธรดการสนทนา ซึ่งเป็นค่าเริ่มต้นที่แนะนำสำหรับเอเจนต์สนทนา |
| **Invocations** | `InvocationsHostServer` | `/invocations` | คุณต้องการโครงสร้าง JSON แบบกำหนดเอง endpoint แบบเว็บฮุก หรือการประมวลผลที่ไม่ใช่การสนทนา |

เนื่องจาก **Responses API เป็น API หลักสำหรับการพัฒนาเอเจนต์ใน Foundry**, จึงควรเริ่มด้วย `ResponsesHostServer` สำหรับเอเจนต์ส่วนใหญ่

**3. กำหนดค่าตัวแปรสภาพแวดล้อม** (`az login` ก่อนเพื่อให้ `DefaultAzureCredential` สามารถยืนยันตัวตนได้):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

เมื่อเอเจนต์ทำงานเป็นเอเจนต์ที่โฮสต์ใน Foundry ในภายหลัง แพลตฟอร์มจะใส่ `FOUNDRY_PROJECT_ENDPOINT` ให้โดยอัตโนมัติ

**4. เปิดให้เข้าถึงเอเจนต์ LangGraph ผ่านโพรโทคอล Responses:**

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

เรียกใช้บนเครื่องด้วย `python main.py`จากนั้นส่งคำขอ Responses ไปยัง `http://localhost:8088/responses`.

**ลักษณะการทำงานสำคัญ:**

- **การสนทนา**: ไคลเอ็นต์สนทนาต่อโดยส่ง `previous_response_id` หรือ ID ของ `conversation` หากกราฟของคุณคอมไพล์ด้วย checkpointer ของ LangGraph Foundry จะผูกสถานะการสนทนาเข้ากับจุดตรวจ (ใช้ checkpointer แบบถาวรในการใช้งานจริง ส่วน `MemorySaver` เหมาะสำหรับการทดสอบบนเครื่อง).
- **การมีมนุษย์ร่วมตัดสินใจ**: หากกราฟของคุณใช้ `interrupt()`, `ResponsesHostServer` ของ LangGraph ระบบจะแสดงการขัดจังหวะที่รอดำเนินการเป็นรายการ Responses แบบ `function_call` / `mcp_approval_request` และไคลเอ็นต์จะดำเนินการต่อด้วยรายการที่ตรงกันแบบ `function_call_output` / `mcp_approval_response`.
- **ปรับใช้บน Foundry**: ตัวอย่าง `ResponsesHostServer` ที่ทำงานบนเครื่องนี้ไม่ใช่เทมเพลตการปรับใช้ Foundry ในตัวเอง สำหรับการปรับใช้จริง ให้ทำตาม [คู่มือเริ่มต้นใช้งานเอเจนต์ที่โฮสต์](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ฉบับปัจจุบัน เลือกแนวทาง LangChain/LangGraph แล้วใช้ [ตัวอย่างเอเจนต์ที่โฮสต์บน Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ซึ่งมีการดูแลรักษา การปรับใช้ต้องใช้บทบาท **Foundry Project Manager** และมีข้อกำหนดเบื้องต้นของโปรเจกต์เพิ่มเติม โปรดตรวจสอบเทมเพลตก่อนจัดเตรียมทรัพยากร

ตัวอย่างเวอร์ชันที่รันในเครื่องได้อยู่ใน [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) สำหรับคำแนะนำแบบครบถ้วนเกี่ยวกับการโฮสต์ LangGraph ซึ่งรวมถึงโปรโตคอล Invocations สคีมาคำขอแบบกำหนดเอง และการแก้ไขปัญหา โปรดดู [โฮสต์เอเจนต์ LangGraph เป็นเอเจนต์ที่โฮสต์บน Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)

## ตัวอย่างโค้ด 

สามารถดูตัวอย่างโค้ดสำหรับ Microsoft Agent Framework ได้ในที่เก็บนี้ภายใต้ไฟล์ `xx-python-agent-framework` และ `xx-dotnet-agent-framework`

## มีคำถามเพิ่มเติมเกี่ยวกับ Microsoft Agent Framework ไหม?

เข้าร่วม[Discord ของ Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะกับผู้เรียนคนอื่น ๆ เข้าร่วมช่วงเวลาปรึกษา และรับคำตอบสำหรับคำถามเกี่ยวกับ AI Agents
## บทเรียนก่อนหน้า

[หน่วยความจำสำหรับ AI Agents](../13-agent-memory/README.md)

## บทเรียนถัดไป

[การสร้างเอเจนต์ที่ใช้คอมพิวเตอร์ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->