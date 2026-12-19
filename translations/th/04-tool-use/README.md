[![วิธีออกแบบ AI Agent ที่ดี](../../../translated_images/th/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอของบทเรียนนี้)_

# รูปแบบการออกแบบการใช้เครื่องมือ

เครื่องมือน่าสนใจเพราะช่วยให้ AI Agent มีความสามารถที่หลากหลายขึ้น แทนที่ Agent จะมีชุดการกระทำให้เลือกทำได้อย่างจำกัด การเพิ่มเครื่องมือจะช่วยให้ Agent สามารถดำเนินการต่าง ๆ ได้อย่างหลากหลาย ในบทนี้ เราจะมาดูรูปแบบการออกแบบการใช้เครื่องมือ ซึ่งอธิบายวิธีที่ AI Agent ใช้เครื่องมือเฉพาะเพื่อบรรลุเป้าหมาย

## บทนำ

ในบทเรียนนี้ เราจะหาคำตอบสำหรับคำถามต่อไปนี้:

- รูปแบบการออกแบบการใช้เครื่องมือคืออะไร
- สามารถนำไปใช้ในกรณีใดได้บ้าง
- องค์ประกอบ/ส่วนประกอบพื้นฐานใดบ้างที่จำเป็นต่อการนำรูปแบบการออกแบบไปใช้
- มีข้อควรพิจารณาพิเศษใดบ้างในการใช้รูปแบบการออกแบบการใช้เครื่องมือเพื่อสร้าง AI Agent ที่น่าเชื่อถือ

## เป้าหมายการเรียนรู้

หลังจากเรียนบทเรียนนี้จบ คุณจะสามารถ:

- นิยามรูปแบบการออกแบบการใช้เครื่องมือและจุดประสงค์ของรูปแบบนี้ได้
- ระบุกรณีใช้งานที่เหมาะกับรูปแบบการออกแบบการใช้เครื่องมือได้
- เข้าใจองค์ประกอบสำคัญที่จำเป็นต่อการนำรูปแบบการออกแบบไปใช้
- ตระหนักถึงข้อควรพิจารณาเพื่อให้ AI Agent ที่ใช้รูปแบบการออกแบบนี้มีความน่าเชื่อถือ

## รูปแบบการออกแบบการใช้เครื่องมือคืออะไร

รูปแบบ **การออกแบบการใช้เครื่องมือ** มุ่งเน้นการทำให้ LLM สามารถโต้ตอบกับเครื่องมือภายนอกเพื่อบรรลุเป้าหมายเฉพาะได้ เครื่องมือคือโค้ดที่ Agent สามารถเรียกใช้เพื่อดำเนินการต่าง ๆ เครื่องมืออาจเป็นฟังก์ชันง่าย ๆ เช่น เครื่องคิดเลข หรือการเรียก API ของบริการจากบุคคลที่สาม เช่น การค้นหาราคาหุ้นหรือพยากรณ์อากาศ ในบริบทของ AI Agent เครื่องมือได้รับการออกแบบให้ Agent เรียกใช้เพื่อตอบสนองต่อ **การเรียกใช้ฟังก์ชันที่สร้างโดยโมเดล**.

## สามารถนำไปใช้ในกรณีใดได้บ้าง

AI Agent สามารถใช้เครื่องมือเพื่อทำงานที่ซับซ้อน ดึงข้อมูล หรือช่วยตัดสินใจได้ รูปแบบการออกแบบการใช้เครื่องมือมักใช้ในสถานการณ์ที่ต้องโต้ตอบกับระบบภายนอกแบบไดนามิก เช่น ฐานข้อมูล บริการเว็บ หรือตัวแปลโค้ด ความสามารถนี้มีประโยชน์ในกรณีใช้งานหลายรูปแบบ ได้แก่:

- **การดึงข้อมูลแบบไดนามิก:** Agent สามารถสอบถาม API หรือฐานข้อมูลภายนอกเพื่อดึงข้อมูลล่าสุดได้ (เช่น การสอบถามฐานข้อมูล SQLite เพื่อวิเคราะห์ข้อมูล การดึงราคาหุ้น หรือข้อมูลสภาพอากาศ).
- **การเรียกใช้และแปลผลโค้ด:** Agent สามารถเรียกใช้โค้ดหรือสคริปต์เพื่อแก้โจทย์คณิตศาสตร์ สร้างรายงาน หรือทำการจำลองสถานการณ์
- **การทำงานเวิร์กโฟลว์ให้เป็นอัตโนมัติ:** ทำเวิร์กโฟลว์ที่ทำซ้ำหรือมีหลายขั้นตอนให้เป็นอัตโนมัติ โดยผสานรวมเครื่องมือต่าง ๆ เช่น ตัวจัดกำหนดการงาน บริการอีเมล หรือไปป์ไลน์ข้อมูล
- **การสนับสนุนลูกค้า:** Agent สามารถโต้ตอบกับระบบ CRM แพลตฟอร์มจัดการคำร้อง หรือฐานความรู้ เพื่อแก้ไขข้อสงสัยของผู้ใช้
- **การสร้างและแก้ไขเนื้อหา:** Agent สามารถใช้เครื่องมือต่าง ๆ เช่น เครื่องมือตรวจไวยากรณ์ เครื่องมือสรุปข้อความ หรือตัวประเมินความปลอดภัยของเนื้อหา เพื่อช่วยสร้างเนื้อหา

## องค์ประกอบ/ส่วนประกอบพื้นฐานใดบ้างที่จำเป็นต่อการนำรูปแบบการออกแบบการใช้เครื่องมือไปใช้

ส่วนประกอบพื้นฐานเหล่านี้ช่วยให้ AI Agent ทำงานได้หลากหลาย มาดูองค์ประกอบสำคัญที่จำเป็นต่อการนำรูปแบบการออกแบบการใช้เครื่องมือไปใช้กัน:

- **สคีมาฟังก์ชัน/เครื่องมือ**: คำจำกัดความโดยละเอียดของเครื่องมือที่พร้อมใช้งาน ซึ่งประกอบด้วยชื่อฟังก์ชัน จุดประสงค์ พารามิเตอร์ที่จำเป็น และผลลัพธ์ที่คาดหวัง สคีมาเหล่านี้ช่วยให้ LLM เข้าใจว่ามีเครื่องมือใดให้ใช้บ้าง และจะสร้างคำขอที่ถูกต้องได้อย่างไร

- **ตรรกะการเรียกใช้ฟังก์ชัน**: กำหนดวิธีและเวลาที่จะเรียกใช้เครื่องมือโดยพิจารณาจากเจตนาของผู้ใช้และบริบทของบทสนทนา ซึ่งอาจรวมถึงโมดูลวางแผน กลไกกำหนดเส้นทาง หรือขั้นตอนแบบมีเงื่อนไขที่กำหนดการใช้เครื่องมือแบบไดนามิก

- **ระบบจัดการข้อความ**: องค์ประกอบที่จัดการลำดับการสนทนาระหว่างอินพุตจากผู้ใช้ คำตอบจาก LLM การเรียกใช้เครื่องมือ และเอาต์พุตจากเครื่องมือ

- **เฟรมเวิร์กการผสานรวมเครื่องมือ**: โครงสร้างพื้นฐานที่เชื่อมต่อ Agent กับเครื่องมือต่าง ๆ ไม่ว่าจะเป็นฟังก์ชันง่าย ๆ หรือบริการภายนอกที่ซับซ้อน

- **การจัดการข้อผิดพลาดและการตรวจสอบความถูกต้อง**: กลไกสำหรับจัดการความล้มเหลวในการเรียกใช้เครื่องมือ ตรวจสอบความถูกต้องของพารามิเตอร์ และจัดการกับการตอบกลับที่ไม่คาดคิด

- **การจัดการสถานะ**: ติดตามบริบทของบทสนทนา การโต้ตอบกับเครื่องมือก่อนหน้า และข้อมูลถาวร เพื่อให้การโต้ตอบหลายรอบมีความสอดคล้องกัน

ต่อไป มาดู/การเรียกใช้ฟังก์ชัน/เครื่องมือโดยละเอียดกัน
 
### ฟังก์ชัน/การเรียกใช้เครื่องมือ

การเรียกใช้ฟังก์ชันเป็นวิธีหลักที่เราใช้เพื่อให้โมเดลภาษาขนาดใหญ่ (LLM) โต้ตอบกับเครื่องมือ คุณมักจะเห็นการใช้คำว่า 'ฟังก์ชัน' และ 'เครื่องมือ' แทนกันได้ เพราะ 'ฟังก์ชัน' (ซึ่งเป็นโค้ดที่นำกลับมาใช้ซ้ำได้) ก็คือ 'เครื่องมือ' ที่ Agent ใช้ทำงานต่าง ๆ หากต้องการเรียกใช้โค้ดของฟังก์ชัน LLM จะต้องเปรียบเทียบคำขอของผู้ใช้กับคำอธิบายของฟังก์ชัน ในการทำเช่นนี้ จะส่งสคีมาที่มีคำอธิบายของฟังก์ชันที่พร้อมใช้งานทั้งหมดให้ LLM จากนั้น LLM จะเลือกฟังก์ชันที่เหมาะกับงานที่สุด แล้วส่งชื่อและอาร์กิวเมนต์กลับมา ฟังก์ชันที่เลือกจะถูกเรียกใช้ จากนั้นส่งผลลัพธ์กลับไปยัง LLM ซึ่งจะใช้ข้อมูลดังกล่าวเพื่อตอบคำขอของผู้ใช้

นักพัฒนาที่ต้องการใช้การเรียกฟังก์ชันกับ Agent จำเป็นต้องมีสิ่งต่อไปนี้:

1. โมเดล LLM ที่รองรับการเรียกใช้ฟังก์ชัน
2. สคีมาที่มีคำอธิบายฟังก์ชัน
3. โค้ดสำหรับแต่ละฟังก์ชันที่อธิบายไว้

ลองใช้ตัวอย่างการดูเวลาปัจจุบันในเมืองหนึ่งเพื่ออธิบาย:

1. **เริ่มต้นใช้งาน LLM ที่รองรับการเรียกใช้ฟังก์ชัน:**

    โมเดลบางตัวไม่รองรับการเรียกใช้ฟังก์ชัน ดังนั้นจึงควรตรวจสอบว่า LLM ที่คุณใช้รองรับหรือไม่     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> รองรับการเรียกใช้ฟังก์ชัน เราสามารถเริ่มต้นด้วยการสร้างอินสแตนซ์ของไคลเอ็นต์ OpenAI ที่เชื่อมต่อกับ Azure OpenAI **Responses API** (ซึ่งเป็น `/openai/v1/` เอนด์พอยต์ — ไม่จำเป็นต้องใช้ `api_version` สิ่งนี้). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **สร้างสคีมาฟังก์ชัน**:

    ต่อไป เราจะกำหนดสคีมา JSON ที่มีชื่อฟังก์ชัน คำอธิบายสิ่งที่ฟังก์ชันทำ รวมถึงชื่อและคำอธิบายของพารามิเตอร์ฟังก์ชัน
    จากนั้น เราจะนำสคีมานี้ส่งให้ไคลเอ็นต์ที่สร้างไว้ก่อนหน้านี้ พร้อมกับคำขอของผู้ใช้ที่ต้องการค้นหาเวลาในซานฟรานซิสโก สิ่งสำคัญที่ควรทราบคือ **การเรียกใช้เครื่องมือ** คือสิ่งที่ส่งกลับมา **ไม่ใช่** คำตอบสุดท้ายของคำถาม ดังที่กล่าวไปก่อนหน้านี้ LLM จะส่งชื่อฟังก์ชันที่เลือกสำหรับงานนั้นและอาร์กิวเมนต์ที่จะส่งให้ฟังก์ชันกลับมา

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
  
1. **โค้ดฟังก์ชันที่จำเป็นต่อการทำงานให้สำเร็จ:**

    เมื่อ LLM เลือกฟังก์ชันที่จะเรียกใช้แล้ว ก็ต้องเขียนและเรียกใช้โค้ดที่ทำงานนั้น
    เราสามารถเขียนโค้ดเพื่อดูเวลาปัจจุบันด้วย Python นอกจากนี้ เรายังต้องเขียนโค้ดเพื่อดึงชื่อและอาร์กิวเมนต์จาก response_message เพื่อให้ได้ผลลัพธ์สุดท้าย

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

การเรียกใช้ฟังก์ชันเป็นหัวใจสำคัญของการออกแบบการใช้เครื่องมือของ Agent เกือบทั้งหมดหรือทั้งหมด อย่างไรก็ตาม บางครั้งการนำไปใช้ตั้งแต่ต้นก็อาจเป็นเรื่องท้าทาย
ดังที่เราได้เรียนรู้ใน [บทเรียนที่ 2](../../../02-explore-agentic-frameworks) เฟรมเวิร์กสำหรับ Agent มีส่วนประกอบพื้นฐานที่สร้างไว้ล่วงหน้าเพื่อช่วยนำการใช้เครื่องมือไปใช้
 
## ตัวอย่างการใช้เครื่องมือกับเฟรมเวิร์กสำหรับ Agent

ต่อไปนี้เป็นตัวอย่างวิธีนำรูปแบบการออกแบบการใช้เครื่องมือไปใช้ด้วยเฟรมเวิร์กสำหรับ Agent ต่าง ๆ:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> เป็นเฟรมเวิร์ก AI แบบโอเพนซอร์สสำหรับสร้าง AI Agent ซึ่งช่วยให้การเรียกใช้ฟังก์ชันง่ายขึ้น โดยให้คุณกำหนดเครื่องมือเป็นฟังก์ชัน Python ที่ใช้ `@tool` เดคอเรเตอร์ เฟรมเวิร์กจะจัดการการสื่อสารโต้ตอบไปมาระหว่างโมเดลกับโค้ดของคุณ นอกจากนี้ยังมีเครื่องมือที่สร้างไว้ล่วงหน้าให้ใช้งาน เช่น File Search และ Code Interpreter ผ่าน `FoundryChatClient`.

แผนภาพต่อไปนี้แสดงกระบวนการเรียกใช้ฟังก์ชันด้วย Microsoft Agent Framework:

![การเรียกใช้ฟังก์ชัน](../../../translated_images/th/functioncalling-diagram.a84006fc287f6014.webp)

ใน Microsoft Agent Framework เครื่องมือจะกำหนดเป็นฟังก์ชันที่ตกแต่งด้วยเดคอเรเตอร์ เราสามารถแปลง `get_current_time` ฟังก์ชันที่เห็นก่อนหน้านี้ให้เป็นเครื่องมือได้โดยใช้ `@tool` เดคอเรเตอร์ เฟรมเวิร์กจะซีเรียลไลซ์ฟังก์ชันและพารามิเตอร์ของฟังก์ชันโดยอัตโนมัติ แล้วสร้างสคีมาเพื่อส่งให้ LLM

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

เครื่องมือไม่จำเป็นต้องเป็นฟังก์ชันในโค้ดของคุณเอง เซิร์ฟเวอร์ที่รองรับ Model Context Protocol (MCP ซึ่งกล่าวถึงใน [บทเรียนที่ 11](../11-agentic-protocols/README.md)) จะเผยแพร่เครื่องมือพร้อมกับสคีมาของเครื่องมือ และเฟรมเวิร์กสามารถโหลดเครื่องมือเหล่านั้นได้เช่นเดียวกับการซีเรียลไลซ์ฟังก์ชันที่ตกแต่งด้วยเดคอเรเตอร์ `MCPStreamableHTTPTool` เชื่อมต่อกับเซิร์ฟเวอร์ดังกล่าวผ่าน HTTP อ่านสคีมาของเครื่องมือ และนำเสนอเครื่องมือเหล่านั้นให้โมเดลพร้อมกับเครื่องมือในเครื่อง

ตัวอย่างด้านล่างใช้เซิร์ฟเวอร์ค้นหาเว็บที่โฮสต์โดย <a href="https://keenable.ai" target="_blank">Keenable</a>ใช้งานได้ฟรีโดยไม่ต้องมีบัญชีหรือคีย์ API (จำนวนคำขอจะถูกจำกัดตาม IP)ดังนั้นข้อมูลรับรองเพียงอย่างเดียวที่คุณต้องใช้คือข้อมูลสำหรับโมเดล เช่นเดียวกับเครื่องมือระยะไกลอื่น ๆ คำค้นหาที่โมเดลสร้างขึ้นจะถูกส่งไปยังเซิร์ฟเวอร์นั้น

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

เซิร์ฟเวอร์เผยแพร่เครื่องมือสองรายการ ได้แก่ `search_web_pages` และ `fetch_page_content`เมื่อคำถามต้องใช้ข้อมูลล่าสุด โมเดลจะเรียกใช้ `search_web_pages`แล้วรับชื่อเรื่อง URL และข้อความบางส่วนกลับมา จากนั้นจึงเขียนคำตอบจากข้อมูลเหล่านั้น ซึ่งเป็นวงจรเดียวกับใน `get_current_time` ตัวอย่างข้างต้น
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) เป็นบริการที่มีการจัดการ ไม่ใช่เฟรมเวิร์ก Agent อีกตัวหนึ่ง ตำแหน่งที่เรียกใช้เครื่องมือมีความสำคัญ: Foundry เรียกใช้เครื่องมือที่โฮสต์ไว้ เช่น Code Interpreter ขณะที่แอปพลิเคชันของคุณต้องเรียกใช้การเรียกฟังก์ชันแบบกำหนดเองและส่งผลลัพธ์กลับ คุณสามารถจัดเก็บประวัติการสนทนาข้ามรอบได้ โดยไม่จำเป็นต้องใช้/API run ของ thread แบบคลาสสิก

ลองนึกถึงนักวิเคราะห์ฝ่ายขายของ Contoso ฟังก์ชันในเครื่องสามารถดึงตัวเลขยอดขายที่ได้รับอนุญาตให้เข้าถึงได้ จากนั้นเครื่องมือที่โฮสต์ไว้สามารถวิเคราะห์ตัวเลขเหล่านั้นได้ โดยไม่ต้องเรียกใช้โค้ดที่โมเดลสร้างขึ้นบนเวิร์กสเตชันของนักวิเคราะห์

![Agentic Service ในการใช้งานจริง](../../../translated_images/th/agent-service-in-action.34fb465c9a84659e.webp)

ตัวอย่างต่อไปนี้แยกขั้นตอนการวิเคราะห์โดยใช้ตัวเลขจำลอง โดยเรียก Responses API ของโปรเจกต์โดยตรง และไม่สร้าง Agent แบบถาวร [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) ต้องใช้โมเดลและรีเจียนที่รองรับ และอาจมีค่าใช้จ่ายสำหรับคอนเทนเนอร์แยกต่างหาก ซึ่ง **ไม่** จำเป็นสำหรับโน้ตบุ๊กของบทเรียนนี้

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

## มีข้อควรพิจารณาพิเศษใดบ้างในการใช้รูปแบบการออกแบบการใช้เครื่องมือเพื่อสร้าง AI Agent ที่น่าเชื่อถือ

ข้อกังวลที่พบบ่อยเกี่ยวกับ SQL ที่ LLM สร้างขึ้นแบบไดนามิกคือเรื่องความปลอดภัย โดยเฉพาะความเสี่ยงจาก SQL injection หรือการกระทำที่เป็นอันตราย เช่น การลบหรือแก้ไขฐานข้อมูล แม้ข้อกังวลเหล่านี้จะมีเหตุผล แต่สามารถลดความเสี่ยงได้อย่างมีประสิทธิภาพด้วยการกำหนดสิทธิ์การเข้าถึงฐานข้อมูลอย่างเหมาะสม สำหรับฐานข้อมูลส่วนใหญ่ วิธีนี้หมายถึงการกำหนดค่าฐานข้อมูลให้เป็นแบบอ่านอย่างเดียว สำหรับบริการฐานข้อมูลอย่าง PostgreSQL หรือ Azure SQL ควรกำหนด (SELECT) role แบบอ่านอย่างเดียวให้กับแอป

การเรียกใช้แอปในสภาพแวดล้อมที่ปลอดภัยจะช่วยเพิ่มการป้องกันให้ดียิ่งขึ้น ในสถานการณ์ระดับองค์กร โดยทั่วไปข้อมูลจะถูกดึงและแปลงจากระบบปฏิบัติการไปยังฐานข้อมูลหรือคลังข้อมูลแบบอ่านอย่างเดียวที่มีสคีมาใช้งานง่าย วิธีนี้ช่วยให้มั่นใจได้ว่าข้อมูลปลอดภัย ปรับให้เหมาะกับประสิทธิภาพและการเข้าถึง และแอปมีสิทธิ์เข้าถึงแบบอ่านอย่างเดียวอย่างจำกัด

## โค้ดตัวอย่าง

ดำเนินการ [ตั้งค่าโน้ตบุ๊ก Foundry](../00-course-setup/README.md#verify-your-setup)ให้เสร็จสมบูรณ์ โน้ตบุ๊ก Python ใช้ฟังก์ชันเครื่องมือในเครื่อง จึงไม่ต้องใช้เซิร์ฟเวอร์เครื่องมือระยะไกลหรือคีย์ API ของโมเดล

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## มีคำถามเพิ่มเติมเกี่ยวกับรูปแบบการออกแบบการใช้เครื่องมือหรือไม่

เข้าร่วม [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) เพื่อพบปะกับผู้เรียนคนอื่น ๆ เข้าร่วมช่วงเวลาสอบถามผู้เชี่ยวชาญ และรับคำตอบสำหรับคำถามเกี่ยวกับ AI Agent ของคุณ

## แหล่งข้อมูลเพิ่มเติม

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">เวิร์กช็อป Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">เวิร์กช็อป Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">ภาพรวม Microsoft Agent Framework</a>

## ทดสอบ Agent นี้เบื้องต้น (ไม่บังคับ)

หลังจากเรียนรู้วิธีปรับใช้ Agent ใน [บทเรียนที่ 16](../16-deploying-scalable-agents/README.md)แล้ว คุณสามารถทดสอบเบื้องต้นกับ `TravelToolAgent` (ยังคงเรียกใช้เครื่องมือและตอบคำถามได้หรือไม่) ของบทเรียนนี้ด้วย [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)ดู [`tests/README.md`](../tests/README.md) วิธีเรียกใช้ได้ที่นี่

## บทเรียนก่อนหน้า

[ทำความเข้าใจรูปแบบการออกแบบ Agentic](../03-agentic-design-patterns/README.md)

## บทเรียนถัดไป

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->