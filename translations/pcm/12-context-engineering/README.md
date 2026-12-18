# Context Engineering fọ AI Agents

[![Context Engineering](../../../translated_images/pcm/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Klik image wey dey up to watch video of dis lesson)_

E important make you sabi how complex di application wey you dey build AI agent for be, so you fit make am reliable. We need build AI Agents wey fit manage information well to handle complex needs wey pass prompt engineering.

For dis lesson, we go look wetin context engineering be and how e dey help to build AI agents.

## Introduction

Dis lesson go cover:

• **Wetin Context Engineering be** and why e different from prompt engineering.

• **Strategies for effective Context Engineering**, including how to write, select, compress, and isolate information.

• **Common Context Failures** wey fit spoil your AI agent work and how to fix dem.

## Learning Goals

After you finish dis lesson, you go sabi understand how to:

• **Define context engineering** and know how e different from prompt engineering.

• **Identify the main parts of context** for Large Language Model (LLM) applications.

• **Use strategies to write, select, compress, and isolate context** to make agent performance better.

• **Recognize common context failures** like poisoning, distraction, confusion, and clash, and use ways to reduce dem.

## Wetin Context Engineering Be?

For AI Agents, context na wetin guide the planning wey make AI Agent take certain actions. Context Engineering na the practice of making sure say AI Agent get the correct information to complete di next step of di task. Context window get limit for size, so as agent builders, we need build systems and processes to manage how we add, remove, and reduce information inside the context window.

### Prompt Engineering vs Context Engineering

Prompt engineering focus on one set of fixed instructions to guide AI Agents well with some rules. Context engineering na how to manage information wey dey change, including di first prompt, to make sure say AI Agent get wetin e need as time dey go. Di main idea for context engineering na to make dis process repeatable and reliable.

### Types of Context

[![Types of Context](../../../translated_images/pcm/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

E important to remember say context no be just one thing. Information wey AI Agent need fit come from plenty different sources, and na our work to make sure say agent fit access dem:

Di types of context wey AI agent fit need to manage include:

• **Instructions:** Dem be like di agent's "rules" – prompts, system messages, few-shot examples (wey show AI how to do something), and descriptions of tools wey e fit use. Na here prompt engineering and context engineering join together.

• **Knowledge:** Dis one cover facts, information wey dem retrieve from databases, or long-term memories wey agent don gather. E include joining a Retrieval Augmented Generation (RAG) system if agent need access to different knowledge stores and databases.

• **Tools:** Dis na definitions of external functions, APIs and MCP Servers wey agent fit call, together with feedback (results) wey e get from using dem.

• **Conversation History:** Di conversation wey dey continue with user. As time dey go, these conversations dey long and complex, so dem dey take space for context window.

• **User Preferences:** Information wey dem learn about wetin user like or no like as time dey go. Dem fit store am and use am when dem dey make important decisions to help user.

## Strategies for Effective Context Engineering

### Planning Strategies

[![Context Engineering Best Practices](../../../translated_images/pcm/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Good context engineering start with good planning. Na one way wey go help you start to think about how to use di idea of context engineering:

1. **Define Clear Results** - Di results of di tasks wey dem go give AI Agents suppose clear. Answer di question - "How di world go be when AI Agent don finish di task?" In other words, wetin go change, wetin information or response user suppose get after e don interact with AI Agent.
2. **Map di Context** - Once you don define di results of AI Agent, you need answer di question, "Wetin information AI Agent need to complete dis task?" Dis go help you start map where dem fit find di information for context.
3. **Create Context Pipelines** - Now wey you sabi where di information dey, you need answer di question, "How Agent go get dis information?" You fit do am in plenty ways, including RAG, using MCP servers, and other tools.

### Practical Strategies

Planning important, but once information start to enter our agent's context window, we need practical strategies to manage am:

#### Managing Context

Dem go add some information to context window automatically, but context engineering mean say we go take more active role to manage dis information. We fit do am with a few strategies:

 1. **Agent Scratchpad**
 Dis one make AI Agent fit write down important information about di current tasks and user interactions during one session. E suppose dey outside context window, inside a file or runtime object wey agent fit retrieve later during dis session if e need am.

 2. **Memories**
 Scratchpads good for managing information outside context window for one session. Memories make agents fit store and retrieve important information across plenty sessions. Dis fit include summaries, user preferences and feedback to make things better in future.

 3. **Compressing Context**
  Once context window don grow and dey near di limit, dem fit use techniques like summarization and trimming. Dis mean say dem fit keep only di most important information or remove old messages.
  
 4. **Multi-Agent Systems**
  Developing multi-agent system na one form of context engineering because each agent get im own context window. How dem share dat context and pass am to different agents na another thing wey you need plan when you dey build these systems.
  
 5. **Sandbox Environments**
  If agent need run some code or process plenty information inside document, e fit take many tokens to process di results. Instead of storing all dis inside context window, agent fit use sandbox environment wey fit run di code and read only di results and other important information.
  
 6. **Runtime State Objects**
   Dem dey do dis by creating containers for information to manage situations wey Agent need access to certain information. For complex task, dis go make Agent fit store di results of each subtask step by step, so context go stay connected only to dat particular subtask.

#### Inspecting Context

After you use one of these strategies, e good to check wetin di next model call actually receive. One useful debugging question na:

> Agent load too much context, wrong context, or e miss context wey e need?

You no need log raw prompts, tool outputs, or memory contents to answer dat question. For production, e better to use small context inspection records wey capture counts, ids, hashes, and policy labels:

- **Selection:** Track how many candidate chunks, tools, or memories dem consider, how many dem select, and which rule or score make dem filter out di others.
- **Compression:** Record di source range or trace id, di summary id, estimated token count before and after compression, and whether dem exclude di raw content from di next call.
- **Isolation:** Note which subtask run inside separate agent, session, or sandbox, wetin bounded summary e return, and whether large tool output remain outside di parent agent context.
- **Memory and RAG:** Store retrieval document ids, memory ids, scores, selected ids, and redaction status instead of all di retrieved text.
- **Safety and privacy:** Use hashes, ids, token buckets, and policy labels instead of sensitive prompt text, tool arguments, tool results, or user memory bodies.

Di goal no be to keep more context. Na to leave enough evidence wey go let developer know which context strategy run and whether e change di next model call the way dem intend.

### Example of Context Engineering

Make we talk say we want AI agent to **"Book me a trip to Paris."**

• Simple agent wey use only prompt engineering fit just answer: **"Okay, when you wan go Paris?**". E only process your direct question for di time wey user ask am.

• Agent wey use di context engineering strategies wey we don cover go do plenty more. Before e even answer, im system fit:

  ◦ **Check your calendar** for dates wey dey free (by retrieving real-time data).

 ◦ **Remember past travel preferences** (from long-term memory) like your preferred airline, budget, or whether you prefer direct flights.

 ◦ **Find tools wey dey available** for booking flight and hotel.

- Den, example response fit be: "Hey [Your Name]! I see say you dey free di first week of October. Make I find direct flights to Paris for you [Preferred Airline] wey dey inside your normal budget of [Budget]?" Dis richer response wey sabi context show di power of context engineering.

## Common Context Failures

### Context Poisoning

**Wetin e be:** When hallucination (false information wey LLM generate) or error enter context and dem keep referring to am, e fit make agent pursue impossible goals or develop nonsense strategies.

**Wetin to do:** Use **context validation** and **quarantine**. Check information before dem add am to long-term memory. If dem detect possible poisoning, start fresh context threads to stop di bad information from spreading.

**Travel Booking Example:** Your agent hallucinate say e get **direct flight from small local airport go faraway international city** wey no really get international flights. Dem save dis flight detail wey no exist inside context. Later, when you ask agent to book, e dey continue to try find tickets for dis impossible route, causing repeated errors.

**Solution:** Use one step wey **check whether flight and route dey real with real-time API** _before_ dem add di flight detail to agent's working context. If di check fail, dem "quarantine" di wrong information and no use am again.

### Context Distraction

**Wetin e be:** When context don too big and model focus too much on all di history wey don gather instead of using wetin e learn during training, e fit cause repeated or unhelpful actions. Models fit start to make mistakes even before context window full.

**Wetin to do:** Use **context summarization**. From time to time, compress all di information wey don gather into shorter summaries. Keep important details and remove history wey repeat. Dis one help to "reset" di focus.

**Travel Booking Example:** You don dey discuss different dream travel destinations for long time, including detailed story about your backpacking trip wey happen two years ago. When you finally ask am to **"find me a cheap flight for** **next month****,"** agent get stuck inside old, irrelevant details and keep asking about your backpacking gear or past itineraries, instead of handling your current request.

**Solution:** After some number of turns, or when context don too big, agent suppose **summarize di latest and most relevant parts of di conversation** – focus on your current travel dates and destination – and use dat short summary for di next LLM call, while e discard less relevant old chat.

### Context Confusion

**Wetin e be:** When unnecessary context, often because too many tools dey available, make model generate bad responses or call irrelevant tools. Smaller models dey especially prone to dis.

**Wetin to do:** Use **tool loadout management** with RAG techniques. Store tool descriptions inside vector database and select _only_ di tools wey matter pass for each particular task. Research show say e better to limit tool selections to fewer than 30.

**Travel Booking Example:** Your agent fit access dozens of tools: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, and more. You ask, **"Wetin be di best way to move around Paris?"** Because tools plenty, agent get confused and try call `book_flight` _inside_ Paris, or `rent_car` even though you prefer public transport, because tool descriptions fit overlap or e simply no fit tell which one best.

**Solution:** Use **RAG on tool descriptions**. When you ask about how to move around Paris, di system go dynamically retrieve _only_ di tools wey matter pass, like `rent_car` or `public_transport_info` based on your question, and show LLM one focused "loadout" of tools.

### Context Clash

**Wetin e be:** When context get information wey dey contradict each other, e fit cause inconsistent reasoning or bad final responses. Dis one often happen when information dey come in stages, and wrong assumptions from di beginning remain inside context.

**Wetin to do:** Use **context pruning** and **offloading**. Pruning mean removing old or conflicting information as new details dey come. Offloading give model separate "scratchpad" workspace to process information without making di main context too full.

**Example of how to book travel:** You first tell your agent, **"I wan fly economy class."** Later for the conversation, you change your mind come talk say, **"Actually, for dis trip, make we fly business class."** If both instructions still dey for the context, the agent fit get search results wey dey conflict or confuse about which preference e suppose put first.

**How to solve am:** Use **context pruning**. When new instruction contradict old one, dem go remove the old instruction or clearly override am for the context. Another way, the agent fit use one **scratchpad** to make sense of preferences wey dey conflict before e decide, so na only the final, consistent instruction go guide wetin e do.

## You get more questions about Context Engineering?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) make you meet other learners, attend office hours, and get answers to your questions about AI Agents.
## Lesson wey come before

[Agentic Protocols](../11-agentic-protocols/README.md)

## Next Lesson

[Memory wey AI Agents get](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->