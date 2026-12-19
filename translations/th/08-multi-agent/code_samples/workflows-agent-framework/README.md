# การสร้างแอปพลิเคชันแบบหลายเอเจนต์ด้วย Microsoft Agent Framework Workflow

บทช่วยสอนนี้จะแนะนำวิธีทำความเข้าใจและสร้างแอปพลิเคชันแบบหลายเอเจนต์โดยใช้ Microsoft Agent Framework เราจะสำรวจแนวคิดหลักของระบบหลายเอเจนต์ เจาะลึกสถาปัตยกรรมของคอมโพเนนต์ Workflow ในเฟรมเวิร์ก และดูตัวอย่างการใช้งานจริงทั้งใน Python และ .NET สำหรับรูปแบบเวิร์กโฟลว์ที่แตกต่างกัน

### ข้อกำหนดเบื้องต้นของ Microsoft Foundry สำหรับเวิร์กโฟลว์แบบมีเงื่อนไข

เวิร์กโฟลว์แบบมีเงื่อนไขในบทเรียนที่ 8 ต้องใช้โปรเจ็กต์ Foundry ที่มีการปรับใช้ซึ่งรองรับ Responses API, structured output และเครื่องมือในตัวของตัวอย่าง นอกจากนี้ยังต้องใช้ทรัพยากรแบบชำระเงิน **Grounding with Bing Search** ที่เชื่อมต่อกับโปรเจ็กต์ด้วย อัตลักษณ์ที่ลงชื่อเข้าใช้ต้องมีบทบาท **Foundry User** ในโปรเจ็กต์ และมีสิทธิ์ใช้การเชื่อมต่อ Bing โปรดขอให้ผู้ดูแลโปรเจ็กต์ที่มีบทบาท **Foundry Project Manager** สร้างหรือเปลี่ยนการเชื่อมต่อ โปรดทำตาม [การตั้งค่าหลักสูตร](../../../00-course-setup/README.md) สำหรับการลงชื่อเข้าใช้ Azure และการตั้งค่าการเชื่อมต่อ

## 1\. ทำความเข้าใจระบบหลายเอเจนต์

AI Agent เป็นระบบที่มีความสามารถเกินกว่าของ Large Language Model มาตรฐาน (LLM)โดยสามารถรับรู้สภาพแวดล้อม ตัดสินใจ และดำเนินการเพื่อให้บรรลุเป้าหมายที่เฉพาะเจาะจงได้ ระบบหลายเอเจนต์ประกอบด้วยเอเจนต์หลายตัวที่ทำงานร่วมกันเพื่อแก้ปัญหาซึ่งเอเจนต์ตัวเดียวอาจจัดการได้ยากหรือไม่สามารถจัดการได้

### สถานการณ์การใช้งานทั่วไป

  * **การแก้ปัญหาที่ซับซ้อน**: การแบ่งงานขนาดใหญ่ (เช่น การวางแผนจัดงานทั่วทั้งบริษัท) ออกเป็นงานย่อยที่มีเอเจนต์เฉพาะทางรับผิดชอบ (เช่น เอเจนต์ด้านงบประมาณ โลจิสติกส์ และการตลาด).
  * **ผู้ช่วยเสมือน**: เอเจนต์ผู้ช่วยหลักมอบหมายงานต่าง ๆ เช่น การจัดตารางเวลา การค้นคว้า และการจอง ให้เอเจนต์เฉพาะทางตัวอื่น
  * **การสร้างเนื้อหาอัตโนมัติ**: เวิร์กโฟลว์ที่เอเจนต์ตัวหนึ่งร่างเนื้อหา อีกตัวตรวจสอบความถูกต้องและน้ำเสียง และตัวที่สามเผยแพร่เนื้อหา

### รูปแบบของระบบหลายเอเจนต์

ระบบหลายเอเจนต์สามารถจัดระเบียบได้หลายรูปแบบ ซึ่งกำหนดวิธีที่เอเจนต์โต้ตอบกัน:

  * **แบบลำดับ**: เอเจนต์ทำงานตามลำดับที่กำหนดไว้ล่วงหน้า คล้ายสายการผลิต ผลลัพธ์จากเอเจนต์หนึ่งจะกลายเป็นข้อมูลป้อนเข้าของเอเจนต์ถัดไป
  * **แบบพร้อมกัน**: เอเจนต์ทำงานแบบขนานในส่วนต่าง ๆ ของงาน และรวบรวมผลลัพธ์เข้าด้วยกันเมื่อเสร็จสิ้น
  * **แบบมีเงื่อนไข**: เวิร์กโฟลว์จะไปตามเส้นทางที่แตกต่างกันตามผลลัพธ์ของเอเจนต์ คล้ายคำสั่ง if-then-else

## 2\. สถาปัตยกรรม Workflow ของ Microsoft Agent Framework

ระบบเวิร์กโฟลว์ของ Agent Framework เป็นเอนจินการประสานงานขั้นสูงที่ออกแบบมาเพื่อจัดการการโต้ตอบที่ซับซ้อนระหว่างเอเจนต์หลายตัว โดยสร้างขึ้นบนสถาปัตยกรรมแบบกราฟที่ใช้ [โมเดลการดำเนินการรูปแบบ Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf)ซึ่งการประมวลผลจะเกิดขึ้นเป็นขั้นตอนที่ซิงโครไนซ์กัน เรียกว่า “superstep”

### คอมโพเนนต์หลัก

สถาปัตยกรรมนี้ประกอบด้วยสามส่วนหลัก:

1.  **ตัวดำเนินการ**: หน่วยประมวลผลพื้นฐาน ในตัวอย่างของเรา `Agent` เป็นตัวดำเนินการประเภทหนึ่ง ตัวดำเนินการแต่ละตัวมีตัวจัดการข้อความได้หลายตัว ซึ่งจะถูกเรียกใช้โดยอัตโนมัติตามชนิดของข้อความที่ได้รับ
2.  **เส้นเชื่อม**: เส้นเชื่อมเหล่านี้กำหนดเส้นทางที่ข้อความใช้ระหว่างตัวดำเนินการ และสามารถกำหนดเงื่อนไขเพื่อให้กำหนดเส้นทางข้อมูลภายในกราฟเวิร์กโฟลว์ได้แบบไดนามิก
3.  **เวิร์กโฟลว์**: คอมโพเนนต์นี้ประสานงานกระบวนการทั้งหมด โดยจัดการตัวดำเนินการ เส้นเชื่อม และลำดับการดำเนินงานโดยรวม อีกทั้งยังช่วยให้ประมวลผลข้อความตามลำดับที่ถูกต้องและสตรีมเหตุการณ์เพื่อให้ตรวจสอบการทำงานได้

*แผนภาพแสดงคอมโพเนนต์หลักของระบบเวิร์กโฟลว์.*

โครงสร้างนี้ช่วยให้สร้างแอปพลิเคชันที่แข็งแกร่งและปรับขนาดได้ โดยใช้รูปแบบพื้นฐาน เช่น การเชื่อมต่อตามลำดับ การกระจายงานออก/และรวบรวมผลลัพธ์จากการประมวลผลแบบขนาน รวมถึงตรรกะแบบ switch-case สำหรับโฟลว์ที่มีเงื่อนไข

## 3\. ตัวอย่างการใช้งานจริงและการวิเคราะห์โค้ด

ต่อไป เราจะดูวิธีนำรูปแบบเวิร์กโฟลว์ต่าง ๆ ไปใช้ด้วยเฟรมเวิร์กนี้ โดยพิจารณาโค้ดทั้งใน Python และ .NET สำหรับแต่ละตัวอย่าง

### กรณีที่ 1: เวิร์กโฟลว์ตามลำดับแบบพื้นฐาน

นี่เป็นรูปแบบที่ง่ายที่สุด โดยส่งผลลัพธ์จากเอเจนต์ตัวหนึ่งไปยังอีกตัวโดยตรง สถานการณ์ตัวอย่างของเราเกี่ยวข้องกับโรงแรมและ `FrontDesk` เอเจนต์ที่ให้คำแนะนำด้านการเดินทาง จากนั้น `Concierge` เอเจนต์จะตรวจสอบคำแนะนำนั้น

*แผนภาพเวิร์กโฟลว์ FrontDesk -\> Concierge แบบพื้นฐาน.*

#### ภูมิหลังของสถานการณ์

นักเดินทางขอคำแนะนำเกี่ยวกับสถานที่ท่องเที่ยวในปารีส

1.  เอเจนต์ `FrontDesk` ที่ออกแบบมาให้ตอบอย่างกระชับ แนะนำให้ไปเยี่ยมชมพิพิธภัณฑ์ลูฟวร์
2.  เอเจนต์ `Concierge` ซึ่งให้ความสำคัญกับประสบการณ์แบบแท้จริง ได้รับคำแนะนำนี้และตรวจสอบก่อนให้ข้อเสนอแนะ โดยแนะนำทางเลือกที่มีบรรยากาศท้องถิ่นมากกว่าและไม่เน้นนักท่องเที่ยว

#### การวิเคราะห์การใช้งานใน Python

ในตัวอย่าง Python เราจะกำหนดและสร้างเอเจนต์สองตัวก่อน โดยแต่ละตัวมีคำสั่งเฉพาะของตนเอง

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

จากนั้นใช้ `WorkflowBuilder` เพื่อสร้างกราฟ โดย `front_desk_agent` เริ่มเวิร์กโฟลว์และส่งคำตอบต่อไปยัง `reviewer_agent`คำตอบของผู้ตรวจทานจะเป็นผลลัพธ์ของเวิร์กโฟลว์

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

สุดท้าย ระบบจะเรียกใช้เวิร์กโฟลว์ด้วยพรอมต์เริ่มต้นจากผู้ใช้

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) การวิเคราะห์การใช้งาน

การใช้งานใน .NET ใช้ตรรกะที่คล้ายกันมาก ขั้นแรกจะกำหนดค่าคงที่สำหรับชื่อและคำสั่งของเอเจนต์

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

เอเจนต์ใน .NET ใช้ไคลเอ็นต์ Responses ที่ทำงานร่วมกับโมเดลร่วมกันจากโปรเจ็กต์ Microsoft Foundry `WorkflowBuilder` กำหนดเส้นทางคำแนะนำจาก FrontDesk ไปยังผู้ตรวจทาน

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

จากนั้นระบบจะเรียกใช้เวิร์กโฟลว์ด้วยข้อความของผู้ใช้และสตรีมผลลัพธ์กลับมา

### กรณีที่ 2: เวิร์กโฟลว์ตามลำดับแบบหลายขั้นตอน

รูปแบบนี้ต่อยอดจากลำดับพื้นฐานโดยเพิ่มเอเจนต์เข้ามา เหมาะสำหรับกระบวนการที่ต้องปรับปรุงหรือแปลงข้อมูลหลายขั้นตอน

#### ภูมิหลังของสถานการณ์

ผู้ใช้ขอใบเสนอราคาเฟอร์นิเจอร์ตามคำอธิบายหรือภาพห้องนั่งเล่น

1.  **Sales-Agent**: ระบุรายการเฟอร์นิเจอร์และจัดทำรายการ
2.  **Price-Agent**: รับรายการสิ่งของและจัดทำรายละเอียดราคา ซึ่งรวมถึงตัวเลือกแบบประหยัด ระดับกลาง และระดับพรีเมียม
3.  **Quote-Agent**: รับรายการที่ระบุราคาแล้วและจัดรูปแบบเป็นเอกสารใบเสนอราคาอย่างเป็นทางการใน Markdown

*แผนภาพเวิร์กโฟลว์ Sales -\> Price -\> Quote.*

#### การวิเคราะห์การใช้งานใน Python

กำหนดเอเจนต์สามตัว โดยแต่ละตัวมีบทบาทเฉพาะ เวิร์กโฟลว์สร้างขึ้นโดยใช้ `add_edge` เพื่อสร้างลำดับการทำงาน: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

ข้อมูลป้อนเข้าคือคำอธิบายห้องในรูปแบบข้อความ เอเจนต์แต่ละตัวจะส่งคำตอบต่อไปยังเอเจนต์ถัดไป คำตอบของเอเจนต์ใบเสนอราคาจะเป็นผลลัพธ์ของเวิร์กโฟลว์

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) การวิเคราะห์การใช้งาน

ตัวอย่าง .NET ทำงานสอดคล้องกับเวอร์ชัน Python โดยสร้างเอเจนต์สามตัว (`salesAgent`, `priceAgent`, `quoteAgent`) ขึ้นมา จากนั้น `WorkflowBuilder` เชื่อมโยงเอเจนต์เหล่านั้นตามลำดับ

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

ข้อความของผู้ใช้สร้างขึ้นโดยมีทั้งข้อมูลภาพ (ในรูปแบบไบต์) และพรอมต์ข้อความ เมธอด `InProcessExecution.RunStreamingAsync` เริ่มการทำงานของเวิร์กโฟลว์ และบันทึกผลลัพธ์สุดท้ายจากสตรีม

### กรณีที่ 3: เวิร์กโฟลว์แบบพร้อมกัน

ใช้รูปแบบนี้เมื่องานสามารถทำพร้อมกันได้เพื่อประหยัดเวลา โดยกระจายงานไปยังเอเจนต์หลายตัว แล้วรวบรวมผลลัพธ์เข้าด้วยกัน

#### ภูมิหลังของสถานการณ์

ผู้ใช้ขอให้วางแผนการเดินทางไปซีแอตเทิล

1.  **ตัวกระจายงาน (การกระจายงานออก)**: ส่งคำขอของผู้ใช้ไปยังเอเจนต์สองตัวพร้อมกัน
2.  **Researcher-Agent**: ค้นคว้าสถานที่ท่องเที่ยว สภาพอากาศ และข้อควรพิจารณาสำคัญสำหรับการเดินทางไปซีแอตเทิลในเดือนธันวาคม
3.  **Plan-Agent**: จัดทำแผนการเดินทางรายวันอย่างละเอียดโดยอิสระ
4.  **ตัวรวบรวมผลลัพธ์ (การรวบรวมผลลัพธ์)**: รวบรวมผลลัพธ์จากทั้งนักวิจัยและผู้วางแผน แล้วนำเสนอร่วมกันเป็นผลลัพธ์สุดท้าย

*แผนภาพเวิร์กโฟลว์แบบพร้อมกันของ Researcher และ Planner.*

#### การวิเคราะห์การใช้งานใน Python

โน้ตบุ๊กใช้ `InputDispatcher` ตัวดำเนินการเพื่อส่งคำขอเดียวกันไปยังเอเจนต์ทั้งสองตัว `WorkflowBuilder` จากนั้นจะกระจายข้อความนั้นออกไปและกำหนดเอเจนต์ทั้งสองเป็นตัวดำเนินการเอาต์พุต:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

เอเจนต์ทั้งสองได้รับคำขอต้นฉบับแยกจากกัน Planner สร้างแผนการเดินทางจากคำขอนั้น แต่ไม่สามารถใช้คำตอบจาก Researcher ในกราฟนี้ได้ สตรีมเหตุการณ์เอาต์พุตของเวิร์กโฟลว์เพื่อกำกับคำตอบแต่ละรายการด้วย `event.executor_id`ลำดับการทำงานเสร็จสิ้นอาจแตกต่างกันได้ ดังนั้นอย่าตีความความหมายจากตำแหน่งของคำตอบ

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

หาก Planner จำเป็นต้องใช้ผลการค้นคว้าของ Researcher ให้ใช้เส้นเชื่อมแบบลำดับแทนการกระจายงานออก:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

กราฟแบบลำดับจะส่งผลลัพธ์ของ Researcher ไปให้ Planner ก่อนที่ Planner จะเริ่มทำงาน ดู [ตัวอย่างเวิร์กโฟลว์ตามลำดับ](#case-2-multi-step-sequential-workflow) สำหรับรูปแบบนี้

#### .NET (C\#) การวิเคราะห์การใช้งาน

ใน .NET รูปแบบนี้ต้องกำหนดรายละเอียดอย่างชัดเจนยิ่งขึ้น โดยสร้างตัวดำเนินการแบบกำหนดเอง (`ConcurrentStartExecutor` และ `ConcurrentAggregationExecutor`) เพื่อจัดการตรรกะการกระจายงานออกและการรวบรวมผลลัพธ์

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

จากนั้น `WorkflowBuilder` ใช้ `AddFanOutEdge` และ `AddFanInBarrierEdge` เพื่อสร้างกราฟที่มีตัวดำเนินการแบบกำหนดเองและเอเจนต์เหล่านี้

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### กรณีที่ 4: เวิร์กโฟลว์แบบมีเงื่อนไข

เวิร์กโฟลว์แบบมีเงื่อนไขเพิ่มตรรกะการแยกแขนง ทำให้ระบบเลือกเส้นทางที่แตกต่างกันได้ตามผลลัพธ์ระหว่างทาง

#### ภูมิหลังของสถานการณ์

เวิร์กโฟลว์นี้ทำให้การสร้างและเผยแพร่บทช่วยสอนด้านเทคนิคเป็นไปโดยอัตโนมัติ

1.  **Evangelist-Agent**: เขียนร่างบทช่วยสอนตามโครงร่างและ URL ที่กำหนด
2.  **ContentReviewer-Agent**: ตรวจทานร่างและตรวจสอบว่ามีจำนวนคำเกิน 200 คำหรือไม่
3.  **สาขาแบบมีเงื่อนไข**:
      * **หากอนุมัติ (`Yes`)**: เวิร์กโฟลว์จะดำเนินต่อไปยัง `Publisher-Agent`.
      * **หากไม่อนุมัติ (`No`)**: เวิร์กโฟลว์จะหยุดและแสดงเหตุผลที่ไม่อนุมัติ
4.  **Publisher-Agent**: หากร่างได้รับอนุมัติ เอเจนต์นี้จะบันทึกเนื้อหาลงในไฟล์ Markdown

#### การวิเคราะห์การใช้งานใน Python

ตัวอย่างนี้ใช้ฟังก์ชันแบบกำหนดเอง `select_targets`เพื่อใช้งานตรรกะแบบมีเงื่อนไข โดยส่งฟังก์ชันนี้ไปยัง `add_multi_selection_edge_group` ซึ่งจะกำหนดเส้นทางของเวิร์กโฟลว์ตาม `review_result` ฟิลด์จากผลลัพธ์ของผู้ตรวจทาน

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

ใช้ตัวดำเนินการแบบกำหนดเอง เช่น `to_reviewer_result` เพื่อแยกวิเคราะห์ผลลัพธ์ JSON จากเอเจนต์และแปลงเป็นออบเจ็กต์ที่มีชนิดข้อมูลชัดเจน ซึ่งฟังก์ชันการเลือกสามารถตรวจสอบได้

#### .NET (C\#) การวิเคราะห์การใช้งาน

ใน .NET ผู้ร่างใช้การเชื่อมต่อ Grounding with Bing Search ของโปรเจ็กต์ คำตอบแบบมีโครงสร้างของผู้ตรวจทานจะกลายเป็น `ReviewResult`ส่วนเงื่อนไขของเส้นเชื่อมที่ระบุชนิดข้อมูลจะเลือกใช้ Code Interpreter publisher หรือประกาศให้แก้ไข

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

เฉพาะ `Yes` เท่านั้นที่ไปถึง `publishExecutor`; `No` จะส่งเหตุผลและร่างกลับไปเพื่อแก้ไข ตัวดำเนินการตรวจทานจะปฏิเสธค่าอื่นทั้งหมด

## บทสรุป

Microsoft Agent Framework Workflow เป็นรากฐานที่แข็งแกร่งและยืดหยุ่นสำหรับประสานงานระบบหลายเอเจนต์ที่ซับซ้อน นักพัฒนาสามารถออกแบบและสร้างเวิร์กโฟลว์ที่ซับซ้อนได้ทั้งใน Python และ .NET โดยใช้ประโยชน์จากสถาปัตยกรรมแบบกราฟและคอมโพเนนต์หลัก ไม่ว่าแอปพลิเคชันของคุณต้องการการประมวลผลตามลำดับอย่างง่าย การทำงานแบบขนาน หรือตรรกะแบบมีเงื่อนไขที่ปรับเปลี่ยนได้ เฟรมเวิร์กนี้ก็มีเครื่องมือสำหรับสร้างโซลูชันที่ขับเคลื่อนด้วย AI ซึ่งทรงประสิทธิภาพ ปรับขนาดได้ และปลอดภัยด้านชนิดข้อมูล

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->