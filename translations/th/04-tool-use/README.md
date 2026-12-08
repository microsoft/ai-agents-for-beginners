[![วิธีออกแบบเอเจนต์ AI ที่ดี](../../../translated_images/th/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอของบทเรียนนี้)_

# รูปแบบการออกแบบการใช้เครื่องมือ

เครื่องมือมีประโยชน์เพราะช่วยให้เอเจนต์ AI ทำสิ่งต่าง ๆ ได้หลากหลายมากขึ้น แทนที่เอเจนต์จะมีชุดการกระทำที่จำกัด เมื่อเพิ่มเครื่องมือเข้าไป เอเจนต์ก็จะสามารถทำสิ่งต่าง ๆ ได้มากมาย ในบทนี้ เราจะศึกษา รูปแบบการออกแบบการใช้เครื่องมือ ซึ่งอธิบายวิธีที่เอเจนต์ AI ใช้เครื่องมือเฉพาะเพื่อบรรลุเป้าหมาย

## บทนำ

ในบทเรียนนี้ เราจะตอบคำถามต่อไปนี้:

- รูปแบบการออกแบบการใช้เครื่องมือคืออะไร?
- สามารถนำไปใช้กับกรณีใดได้บ้าง?
- องค์ประกอบ/ส่วนประกอบที่จำเป็นสำหรับการนำรูปแบบการออกแบบไปใช้มีอะไรบ้าง?
- มีข้อควรพิจารณาพิเศษอะไรบ้างในการใช้รูปแบบการออกแบบการใช้เครื่องมือเพื่อสร้างเอเจนต์ AI ที่น่าเชื่อถือ?

## เป้าหมายการเรียนรู้

หลังจากเรียนจบบทเรียนนี้ คุณจะสามารถ:

- อธิบายรูปแบบการออกแบบการใช้เครื่องมือและจุดประสงค์ของรูปแบบนี้ได้
- ระบุกรณีการใช้งานที่เหมาะกับรูปแบบการออกแบบการใช้เครื่องมือได้
- เข้าใจองค์ประกอบสำคัญที่จำเป็นสำหรับการนำรูปแบบการออกแบบไปใช้
- ตระหนักถึงข้อควรพิจารณาเพื่อให้เอเจนต์ AI ที่ใช้รูปแบบการออกแบบนี้มีความน่าเชื่อถือ

## รูปแบบการออกแบบการใช้เครื่องมือคืออะไร?

รูปแบบ **การออกแบบการใช้เครื่องมือ** มุ่งเน้นการมอบความสามารถให้ LLM โต้ตอบกับเครื่องมือภายนอกเพื่อบรรลุเป้าหมายเฉพาะ เครื่องมือคือโค้ดที่เอเจนต์สามารถเรียกใช้เพื่อดำเนินการต่าง ๆ ได้ เครื่องมืออาจเป็นฟังก์ชันง่าย ๆ เช่น เครื่องคิดเลข หรือการเรียก API ไปยังบริการของบุคคลที่สาม เช่น การค้นหาราคาหุ้นหรือพยากรณ์อากาศ ในบริบทของเอเจนต์ AI เครื่องมือได้รับการออกแบบให้เอเจนต์เรียกใช้เพื่อตอบสนองต่อ **การเรียกใช้ฟังก์ชันที่โมเดลสร้างขึ้น**.

## สามารถนำไปใช้กับกรณีใดได้บ้าง?

เอเจนต์ AI สามารถใช้เครื่องมือเพื่อทำงานที่ซับซ้อน ดึงข้อมูล หรือช่วยในการตัดสินใจ รูปแบบการออกแบบการใช้เครื่องมือมักใช้ในสถานการณ์ที่ต้องมีการโต้ตอบแบบไดนามิกกับระบบภายนอก เช่น ฐานข้อมูล บริการเว็บ หรือตัวแปลโค้ด ความสามารถนี้มีประโยชน์กับกรณีการใช้งานหลายประเภท ได้แก่:

- **การดึงข้อมูลแบบไดนามิก:** เอเจนต์สามารถเรียกใช้ API หรือฐานข้อมูลภายนอกเพื่อดึงข้อมูลล่าสุดได้ (เช่น การค้นหาข้อมูลในฐานข้อมูล SQLite เพื่อวิเคราะห์ข้อมูล การดึงราคาหุ้น หรือข้อมูลสภาพอากาศ).
- **การเรียกใช้และแปลผลโค้ด:** เอเจนต์สามารถเรียกใช้โค้ดหรือสคริปต์เพื่อแก้ปัญหาทางคณิตศาสตร์ สร้างรายงาน หรือทำการจำลองได้
- **การทำงานอัตโนมัติ:** ทำให้เวิร์กโฟลว์ที่ทำซ้ำหรือมีหลายขั้นตอนเป็นระบบอัตโนมัติ โดยผสานรวมเครื่องมือ เช่น ตัวจัดกำหนดการงาน บริการอีเมล หรือไปป์ไลน์ข้อมูล
- **การสนับสนุนลูกค้า:** เอเจนต์สามารถโต้ตอบกับระบบ CRM แพลตฟอร์มจัดการทิกเก็ต หรือฐานความรู้ เพื่อแก้ไขข้อสงสัยของผู้ใช้ได้
- **การสร้างและแก้ไขเนื้อหา:** เอเจนต์สามารถใช้เครื่องมือ เช่น ตัวตรวจไวยากรณ์ เครื่องมือสรุปข้อความ หรือตัวประเมินความปลอดภัยของเนื้อหา เพื่อช่วยสร้างเนื้อหาได้

## องค์ประกอบ/ส่วนประกอบที่จำเป็นสำหรับการนำรูปแบบการออกแบบการใช้เครื่องมือไปใช้มีอะไรบ้าง?

ส่วนประกอบเหล่านี้ช่วยให้เอเจนต์ AI ทำงานได้หลากหลาย มาดูองค์ประกอบสำคัญที่จำเป็นสำหรับการนำรูปแบบการออกแบบการใช้เครื่องมือไปใช้กัน:

- **สคีมาฟังก์ชัน/เครื่องมือ**: คำจำกัดความโดยละเอียดของเครื่องมือที่มีให้ใช้ ซึ่งรวมถึงชื่อฟังก์ชัน จุดประสงค์ พารามิเตอร์ที่จำเป็น และผลลัพธ์ที่คาดหวัง สคีมาเหล่านี้ช่วยให้ LLM เข้าใจว่ามีเครื่องมือใดบ้างและจะสร้างคำขอที่ถูกต้องได้อย่างไร

- **ตรรกะการเรียกใช้ฟังก์ชัน**: กำหนดวิธีและเวลาที่จะเรียกใช้เครื่องมือ โดยพิจารณาจากเจตนาของผู้ใช้และบริบทของการสนทนา ซึ่งอาจรวมถึงโมดูลวางแผน กลไกกำหนดเส้นทาง หรือโฟลว์แบบมีเงื่อนไขที่ใช้กำหนดการเรียกใช้เครื่องมือแบบไดนามิก

- **ระบบจัดการข้อความ**: องค์ประกอบที่จัดการลำดับการสนทนาระหว่างข้อความจากผู้ใช้ คำตอบจาก LLM การเรียกใช้เครื่องมือ และผลลัพธ์จากเครื่องมือ

- **เฟรมเวิร์กการผสานรวมเครื่องมือ**: โครงสร้างพื้นฐานที่เชื่อมต่อเอเจนต์กับเครื่องมือต่าง ๆ ไม่ว่าจะเป็นฟังก์ชันอย่างง่ายหรือบริการภายนอกที่ซับซ้อน

- **การจัดการข้อผิดพลาดและการตรวจสอบความถูกต้อง**: กลไกสำหรับจัดการความล้มเหลวในการเรียกใช้เครื่องมือ ตรวจสอบความถูกต้องของพารามิเตอร์ และจัดการกับการตอบกลับที่ไม่คาดคิด

- **การจัดการสถานะ**: ติดตามบริบทการสนทนา การโต้ตอบกับเครื่องมือก่อนหน้า และข้อมูลถาวร เพื่อให้การโต้ตอบหลายรอบมีความสอดคล้องกัน

ต่อไป มาดูเรื่อง/การเรียกใช้ฟังก์ชันและเครื่องมือโดยละเอียดกัน
 
### การเรียกใช้ฟังก์ชัน/และเครื่องมือ

การเรียกใช้ฟังก์ชันเป็นวิธีหลักที่เราใช้ทำให้โมเดลภาษาขนาดใหญ่ (LLM) โต้ตอบกับเครื่องมือ คุณมักจะเห็นการใช้คำว่า 'ฟังก์ชัน' และ 'เครื่องมือ' สลับกัน เพราะ 'ฟังก์ชัน' (ซึ่งเป็นบล็อกโค้ดที่นำกลับมาใช้ซ้ำได้) คือ 'เครื่องมือ' ที่เอเจนต์ใช้ทำงานต่าง ๆ หากต้องการเรียกใช้โค้ดของฟังก์ชัน LLM จะต้องเปรียบเทียบคำขอของผู้ใช้กับคำอธิบายฟังก์ชันก่อน ในการดำเนินการนี้ จะส่งสคีมาที่มีคำอธิบายของฟังก์ชันทั้งหมดที่พร้อมใช้งานไปยัง LLM จากนั้น LLM จะเลือกฟังก์ชันที่เหมาะสมที่สุดกับงาน และส่งชื่อกับอาร์กิวเมนต์ของฟังก์ชันกลับมา ฟังก์ชันที่เลือกจะถูกเรียกใช้ แล้วส่งผลลัพธ์กลับไปยัง LLM ซึ่งจะนำข้อมูลนั้นไปตอบคำขอของผู้ใช้

นักพัฒนาที่ต้องการนำการเรียกใช้ฟังก์ชันมาใช้กับเอเจนต์จำเป็นต้องมี:

1. โมเดล LLM ที่รองรับการเรียกใช้ฟังก์ชัน
2. สคีมาที่มีคำอธิบายฟังก์ชัน
3. โค้ดของแต่ละฟังก์ชันที่อธิบายไว้

ลองใช้ตัวอย่างการดึงเวลาปัจจุบันในเมืองหนึ่งเพื่ออธิบาย:

1. **เริ่มต้นใช้งาน LLM ที่รองรับการเรียกใช้ฟังก์ชัน:**

    ไม่ใช่ทุกโมเดลที่รองรับการเรียกใช้ฟังก์ชัน ดังนั้นจึงควรตรวจสอบให้แน่ใจว่า LLM ที่คุณใช้อยู่รองรับความสามารถนี้     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> รองรับการเรียกใช้ฟังก์ชัน เราสามารถเริ่มต้นได้โดยเริ่มใช้ไคลเอ็นต์ OpenAI กับ Azure OpenAI **Responses API** (ซึ่งเป็น `/openai/v1/` ปลายทางแบบเสถียร โดยไม่ต้องใช้ `api_version` สิ่งใดเพิ่มเติม). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **สร้างสคีมาฟังก์ชัน**:

    ต่อไป เราจะกำหนดสคีมา JSON ที่มีชื่อฟังก์ชัน คำอธิบายการทำงานของฟังก์ชัน และชื่อพร้อมคำอธิบายของพารามิเตอร์ฟังก์ชัน
    จากนั้นเราจะนำสคีมานี้ส่งให้ไคลเอ็นต์ที่สร้างไว้ก่อนหน้านี้ พร้อมกับคำขอของผู้ใช้ให้ค้นหาเวลาใน San Francisco สิ่งสำคัญที่ควรทราบคือสิ่งที่ส่งกลับมาคือ **การเรียกใช้เครื่องมือ** ไม่ใช่ **แต่เป็น** คำตอบสุดท้ายของคำถาม ตามที่กล่าวไว้ก่อนหน้านี้ LLM จะส่งชื่อฟังก์ชันที่เลือกสำหรับงานและอาร์กิวเมนต์ที่จะส่งให้ฟังก์ชันนั้นกลับมา

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **โค้ดฟังก์ชันที่จำเป็นสำหรับดำเนินงาน:**

    เมื่อ LLM เลือกแล้วว่าจะเรียกใช้ฟังก์ชันใด ก็ต้องเขียนและเรียกใช้โค้ดเพื่อดำเนินงานนั้น
    เราสามารถเขียนโค้ด Python เพื่อดึงเวลาปัจจุบันได้ นอกจากนี้ เรายังต้องเขียนโค้ดเพื่อดึงชื่อและอาร์กิวเมนต์จาก response_message เพื่อให้ได้ผลลัพธ์สุดท้าย

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

การเรียกใช้ฟังก์ชันเป็นหัวใจสำคัญของการออกแบบการใช้เครื่องมือของเอเจนต์ส่วนใหญ่หรือทั้งหมด อย่างไรก็ตาม บางครั้งการนำไปใช้ตั้งแต่ต้นก็อาจเป็นเรื่องท้าทาย
อย่างที่เราได้เรียนรู้ใน [บทเรียนที่ 2](../../../02-explore-agentic-frameworks) เฟรมเวิร์กสำหรับเอเจนต์มีส่วนประกอบสำเร็จรูปที่ช่วยให้เรานำการใช้เครื่องมือไปใช้ได้
 
## ตัวอย่างการใช้เครื่องมือกับเฟรมเวิร์กสำหรับเอเจนต์

ต่อไปนี้เป็นตัวอย่างวิธีนำรูปแบบการออกแบบการใช้เครื่องมือไปใช้กับเฟรมเวิร์กสำหรับเอเจนต์ต่าง ๆ:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> เป็นเฟรมเวิร์ก AI แบบโอเพนซอร์สสำหรับสร้างเอเจนต์ AI ช่วยให้กระบวนการเรียกใช้ฟังก์ชันง่ายขึ้น โดยให้คุณกำหนดเครื่องมือเป็นฟังก์ชัน Python ที่มี `@tool` ตัวตกแต่ง เฟรมเวิร์กจะจัดการการสื่อสารโต้ตอบไปมาระหว่างโมเดลกับโค้ดของคุณ และยังช่วยให้ใช้เครื่องมือสำเร็จรูปอย่าง File Search และ Code Interpreter ได้ผ่าน `FoundryChatClient`.

แผนภาพต่อไปนี้แสดงกระบวนการเรียกใช้ฟังก์ชันด้วย Microsoft Agent Framework:

![การเรียกใช้ฟังก์ชัน](../../../translated_images/th/functioncalling-diagram.a84006fc287f6014.webp)

ใน Microsoft Agent Framework เครื่องมือจะถูกกำหนดเป็นฟังก์ชันที่มีตัวตกแต่ง เราสามารถเปลี่ยน `get_current_time` ฟังก์ชันที่เห็นก่อนหน้านี้ให้เป็นเครื่องมือได้โดยใช้ `@tool` ตัวตกแต่ง เฟรมเวิร์กจะจัดลำดับฟังก์ชันและพารามิเตอร์ให้เป็นรูปแบบที่ส่งต่อได้โดยอัตโนมัติ พร้อมสร้างสคีมาสำหรับส่งไปยัง LLM

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### เครื่องมือจากเซิร์ฟเวอร์ MCP

เครื่องมือไม่จำเป็นต้องเป็นฟังก์ชันในโค้ดของคุณเอง เซิร์ฟเวอร์ที่รองรับ Model Context Protocol (MCP ซึ่งกล่าวถึงใน [บทเรียนที่ 11](../11-agentic-protocols/README.md)) จะเผยแพร่เครื่องมือพร้อมสคีมาของเครื่องมือเหล่านั้น และเฟรมเวิร์กสามารถโหลดเครื่องมือได้เช่นเดียวกับการจัดลำดับฟังก์ชันที่มีตัวตกแต่ง `MCPStreamableHTTPTool` เชื่อมต่อกับเซิร์ฟเวอร์ดังกล่าวผ่าน HTTP อ่านสคีมาของเครื่องมือ และนำเสนอเครื่องมือเหล่านั้นให้โมเดลพร้อมกับเครื่องมือภายในเครื่องที่มีอยู่

ตัวอย่างด้านล่างใช้เซิร์ฟเวอร์ค้นหาเว็บที่โฮสต์โดย <a href="https://keenable.ai" target="_blank">Keenable</a>ใช้ฟรีได้โดยไม่ต้องมีบัญชีหรือคีย์ API (มีการจำกัดอัตราคำขอตาม IP)ดังนั้นข้อมูลรับรองที่คุณต้องใช้มีเพียงข้อมูลรับรองสำหรับโมเดลของคุณ เช่นเดียวกับเครื่องมือระยะไกลอื่น ๆ คำค้นหาที่โมเดลเขียนจะถูกส่งไปยังเซิร์ฟเวอร์นั้น

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

เซิร์ฟเวอร์เผยแพร่เครื่องมือสองรายการ ได้แก่ `search_web_pages` และ `fetch_page_content`เมื่อคำถามต้องการข้อมูลล่าสุด โมเดลจะเรียกใช้ `search_web_pages`รับชื่อเรื่อง URL และข้อความบางส่วนกลับมา แล้วเขียนคำตอบจากข้อมูลเหล่านั้น ซึ่งเป็นลูปเดียวกับใน `get_current_time` ตัวอย่างด้านบน
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) เป็นบริการที่มีการจัดการ ไม่ใช่เฟรมเวิร์กสำหรับเอเจนต์อีกตัวหนึ่ง ตำแหน่งที่เครื่องมือทำงานมีความสำคัญ: Foundry เรียกใช้เครื่องมือที่โฮสต์ไว้ เช่น Code Interpreter ส่วนแอปพลิเคชันของคุณต้องเรียกใช้ฟังก์ชันแบบกำหนดเองและส่งผลลัพธ์กลับมา บทสนทนาสามารถจัดเก็บประวัติข้ามการโต้ตอบหลายรอบได้ โดยไม่จำเป็นต้องใช้/API run ของ thread แบบคลาสสิก

ลองนึกถึงนักวิเคราะห์ฝ่ายขายที่ Contoso ฟังก์ชันภายในเครื่องอาจดึงตัวเลขยอดขายที่ได้รับอนุญาตให้เข้าถึงได้ จากนั้นเครื่องมือที่โฮสต์ไว้ก็สามารถวิเคราะห์ตัวเลขเหล่านั้นได้โดยไม่ต้องเรียกใช้โค้ดที่โมเดลสร้างขึ้นบนเวิร์กสเตชันของนักวิเคราะห์

![Agentic Service ในการใช้งานจริง](../../../translated_images/th/agent-service-in-action.34fb465c9a84659e.webp)

ตัวอย่างต่อไปนี้แยกขั้นตอนการวิเคราะห์ออกมาโดยใช้ตัวเลขสังเคราะห์ โดยเรียกใช้ Responses API ของโปรเจกต์โดยตรง โดยไม่สร้างเอเจนต์แบบถาวร [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) ต้องใช้โมเดลและรีเจียนที่รองรับ และอาจมีค่าบริการคอนเทนเนอร์แยกต่างหาก ทั้งนี้ **ไม่** จำเป็นสำหรับโน้ตบุ๊กของบทเรียนนี้

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## มีข้อควรพิจารณาพิเศษอะไรบ้างในการใช้รูปแบบการออกแบบการใช้เครื่องมือเพื่อสร้างเอเจนต์ AI ที่น่าเชื่อถือ?

ข้อกังวลที่พบได้ทั่วไปเกี่ยวกับ SQL ที่ LLM สร้างขึ้นแบบไดนามิกคือเรื่องความปลอดภัย โดยเฉพาะความเสี่ยงจาก SQL injection หรือการกระทำที่เป็นอันตราย เช่น การลบหรือแก้ไขฐานข้อมูล แม้ข้อกังวลเหล่านี้จะมีเหตุผล แต่ก็สามารถลดความเสี่ยงได้อย่างมีประสิทธิภาพด้วยการกำหนดสิทธิ์การเข้าถึงฐานข้อมูลอย่างเหมาะสม สำหรับฐานข้อมูลส่วนใหญ่ วิธีนี้คือการกำหนดให้ฐานข้อมูลเป็นแบบอ่านอย่างเดียว สำหรับบริการฐานข้อมูลอย่าง PostgreSQL หรือ Azure SQL ควรกำหนดให้แอปมีบทบาท (SELECT) แบบอ่านอย่างเดียว

การเรียกใช้แอปในสภาพแวดล้อมที่ปลอดภัยจะช่วยเพิ่มการป้องกันให้ดียิ่งขึ้น ในสถานการณ์ระดับองค์กร โดยทั่วไปข้อมูลจะถูกดึงและแปลงจากระบบปฏิบัติการไปไว้ในฐานข้อมูลหรือคลังข้อมูลแบบอ่านอย่างเดียวที่มีสคีมาใช้งานง่าย วิธีนี้ช่วยให้มั่นใจได้ว่าข้อมูลปลอดภัย เพิ่มประสิทธิภาพด้านการเข้าถึง และจำกัดให้แอปเข้าถึงข้อมูลได้เฉพาะแบบอ่านอย่างเดียว

## โค้ดตัวอย่าง

ทำตามขั้นตอนตั้งค่า [โน้ตบุ๊ก Foundry](../00-course-setup/README.md#verify-your-setup)ให้เสร็จสมบูรณ์ โน้ตบุ๊ก Python ใช้ฟังก์ชันเครื่องมือภายในเครื่อง จึงไม่จำเป็นต้องมีเซิร์ฟเวอร์เครื่องมือระยะไกลหรือคีย์ API ของโมเดล

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## มีคำถามเพิ่มเติมเกี่ยวกับรูปแบบการออกแบบการใช้เครื่องมือหรือไม่?

เข้าร่วม [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะกับผู้เรียนคนอื่น เข้าร่วมช่วงให้คำปรึกษา และรับคำตอบสำหรับคำถามเกี่ยวกับเอเจนต์ AI ของคุณ

## แหล่งข้อมูลเพิ่มเติม

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">เวิร์กช็อป Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">เวิร์กช็อป Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">ภาพรวม Microsoft Agent Framework</a>

## ทดสอบ Agent นี้เบื้องต้น (ไม่บังคับ)

หลังจากเรียนรู้การปรับใช้เอเจนต์ใน [บทเรียนที่ 16](../16-deploying-scalable-agents/README.md)แล้ว คุณสามารถทดสอบเบื้องต้นได้ว่า `TravelToolAgent` (ยังเรียกใช้เครื่องมือและตอบคำถามได้หรือไม่) ของบทเรียนนี้ด้วย [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)ดู [`tests/README.md`](../tests/README.md) วิธีเรียกใช้

## บทเรียนก่อนหน้า

[ทำความเข้าใจรูปแบบการออกแบบเชิงเอเจนต์](../03-agentic-design-patterns/README.md)

## บทเรียนถัดไป

[RAG เชิงเอเจนต์](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->