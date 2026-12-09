# How to Use Agentic Protocols (MCP, A2A and NLWeb)

[![Agentic Protocols](../../../translated_images/pcm/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Click di image wey dey up to watch video of dis lesson)_

As people dey use AI agents more, need for protocols wey go make sure say dem dey follow standard, dey secure, and support open innovation dey increase too. For dis lesson, we go cover 3 protocols wey dey try meet dis need - Model Context Protocol (MCP), Agent to Agent (A2A) and Natural Language Web (NLWeb).

## Introduction

For dis lesson, we go cover:

• How **MCP** dey allow AI Agents access external tools and data to complete wetin users ask dem to do.

•  How **A2A** dey make different AI agents fit communicate and work together.

• How **NLWeb** dey bring natural language interfaces come any website, so AI Agents fit find and interact with the content.

## Wetin You Go Learn

• **Identify** the main purpose and benefits of MCP, A2A, and NLWeb when dem dey work with AI agents.

• **Explain** how each protocol dey make LLMs, tools, and other agents fit communicate and interact.

• **Recognize** the different roles wey each protocol dey play for building complex agentic systems.

## Model Context Protocol

The **Model Context Protocol (MCP)** na open standard wey dey provide standard way for applications to give LLMs context and tools. Dis one dey make am possible to get one "universal adaptor" wey fit connect to different data sources and tools wey AI Agents fit use for the same consistent way.

Make we look the components of MCP, the benefits wey e get compared to using API directly, and one example of how AI agents fit use MCP server.

### Main Components of MCP

MCP dey work with **client-server architecture**, and the main components na:

• **Hosts** na LLM applications (for example, code editor like VSCode) wey dey start the connection to MCP Server.

• **Clients** na components inside the host application wey dey maintain one-to-one connections with servers.

• **Servers** na small programs wey dey provide specific abilities.

The protocol get three main primitives wey be the abilities of MCP Server:

• **Tools**: Na separate actions or functions wey AI agent fit call to do something. For example, weather service fit provide "check weather" tool, or e-commerce server fit provide "buy product" tool. MCP servers dey list each tool's name, description, and input/output schema as part of the list of wetin dem fit do.

• **Resources**: Na data items or documents wey MCP server fit provide for reading only, and clients fit collect dem anytime wey dem need am. Examples include file contents, database records, or log files. Resources fit be text (like code or JSON) or binary (like images or PDFs).

• **Prompts**: Na templates wey dem prepare before, wey dey suggest prompts and make more complex workflows possible.

### Benefits of MCP

MCP get plenty benefits for AI Agents:

• **Finding Tools Anytime**: Agents fit collect list of tools wey server get anytime, together with description of wetin dem dey do. Dis one different from traditional APIs, wey plenty times need person to write fixed code for integrations, meaning say any API change go need code updates. MCP dey use "integrate once" approach, wey make am fit adapt better.

• **Works Across Different LLMs**: MCP dey work across different LLMs, so person fit change the main models and test which one dey perform better.

• **Standard Security**: MCP get standard authentication method, wey dey make am easier to grow when dem dey add access to more MCP servers. E simpler pass to manage different keys and authentication types for different traditional APIs.

### MCP Example

![MCP Diagram](../../../translated_images/pcm/mcp-diagram.e4ca1cbd551444a1.webp)

Imagine say user wan book flight with AI assistant wey MCP dey power.

1. **Connection**: The AI assistant (the MCP client) connect to MCP server wey airline provide.

2. **Finding Tools**: The client ask the airline's MCP server, "Wetin be the tools wey una get?" The server reply with tools like "search flights" and "book flights".

3. **Calling Tool**: You come ask the AI assistant, "Abeg find flight from Portland go Honolulu." The AI assistant, as e dey use im LLM, understand say e need call the "search flights" tool and send the correct parameters (where flight dey start, where e dey go) to the MCP server.

4. **Doing the Work and Replying**: The MCP server, as e dey act like wrapper, make the real call to the airline's internal booking API. E come receive the flight information (for example, JSON data) and send am back to the AI assistant.

5. **Continue the Interaction**: The AI assistant show the flight options. Once you choose flight, the assistant fit call the "book flight" tool for the same MCP server to complete the booking.

## Agent-to-Agent Protocol (A2A)

While MCP dey focus on connecting LLMs to tools, the **Agent-to-Agent (A2A) protocol** dey carry am go further by making different AI agents fit communicate and work together.  A2A dey connect AI agents across different organizations, environments and tech stacks to complete one task wey dem share.

We go check the components and benefits of A2A, together with one example of how person fit use am for our travel application.

The [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb) dey pass messages between agents inside one Python process. E dey use the [standard course setup](../00-course-setup/README.md), no be A2A client or server.

To connect to remote A2A agent instead, install the [optional A2A requirements](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) for the same environment. From the repository root, run `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Dis one dey install Microsoft's preview `agent-framework-a2a` adapter and the compatible `a2a-sdk` protocol library. Check [Connect to an A2A agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) for client example.

### Main Components of A2A

A2A dey focus on making agents fit communicate and work together to complete part of user's task. Each component of the protocol dey help make dis one happen:

#### Agent Card

Just as MCP server dey share list of tools, Agent Card get:
- The Agent name .
- **Description of the general tasks** wey e dey complete.
- **List of specific skills** with descriptions to help other agents (or even human users) understand when and why dem fit want to call dat agent.
- The agent's **current Endpoint URL**
- The agent's **version** and **capabilities**, like streaming responses and push notifications.

#### Agent Executor

Agent Executor dey responsible for **passing the context of the user's chat to the remote agent**. The remote agent need am to understand the task wey e need complete. For A2A server, agent dey use im own Large Language Model (LLM) to understand incoming requests and do tasks with im own internal tools.

#### Artifact

Once remote agent don complete the task wey person ask am to do, e go create artifact from the work wey e do.  Artifact **get the result of the agent's work**, **description of wetin e complete**, and the **text context** wey dem send through the protocol. After dem send the artifact, dem go close the connection with the remote agent until dem need am again.

#### Event Queue

Dem dey use dis component to **handle updates and pass messages**. E dey especially important for production agentic systems to stop the connection between agents from closing before dem complete task, especially when e fit take long time to complete am.

### Benefits of A2A

• **Better Collaboration**: E dey allow agents from different vendors and platforms to interact, share context, and work together, so dem fit automate things easily across systems wey before no dey connect.

• **Flexibility to Choose Model**: Each A2A agent fit decide which LLM e go use to handle im requests. Dis one dey allow dem choose model wey don optimize or fine-tune for each agent, unlike one LLM connection for some MCP situations.

• **Authentication Weh Don Already Dey Inside**: Authentication dey inside the A2A protocol itself, and e dey provide strong security framework for how agents dey interact.

### A2A Example

![A2A Diagram](../../../translated_images/pcm/A2A-Diagram.8666928d648acc26.webp)

Make we add more details to our travel booking example, but dis time make we use A2A.

1. **User Request to Multi-Agent**: User dey interact with "Travel Agent" A2A client/agent, maybe by saying, "Abeg book complete trip to Honolulu for next week, including flights, hotel, and rental car".

2. **Travel Agent Dey Organize the Work**: Travel Agent receive dis complex request. E use im LLM to think about the task and decide say e need interact with other agents wey sabi special things.

3. **Communication Between Agents**: Travel Agent come use A2A protocol to connect to other agents, like "Airline Agent," "Hotel Agent," and "Car Rental Agent" wey different companies create.

4. **Give Agents Tasks to Do**: Travel Agent send specific tasks to these agents wey sabi special things (for example, "Find flights to Honolulu," "Book hotel," "Rent car"). Each of these agents, as dem dey use their own LLMs and their own tools (wey fit even be MCP servers themselves), dey do their own part of the booking.

5. **One Full Reply**: Once all the other agents don complete their tasks, Travel Agent gather the results (flight details, hotel confirmation, car rental booking) and send full chat-style reply back to the user.

## Natural Language Web (NLWeb)

For long time, websites na the main way wey users dey use to access information and data across the internet.

Make we look the different components of NLWeb, the benefits of NLWeb and one example of how our NLWeb dey work by checking our travel application.

### Components of NLWeb

- **NLWeb Application (Core Service Code)**: Na the system wey dey process questions wey people ask with natural language. E dey connect the different parts of the platform to create replies. You fit think of am as the **engine wey dey power the natural language features** of website.

- **NLWeb Protocol**: Na **basic set of rules for natural language interaction** with website. E dey send replies back in JSON format (wey dey often use Schema.org). The purpose na to create simple foundation for the “AI Web,” just as HTML make am possible to share documents online.

- **MCP Server (Model Context Protocol Endpoint)**: Every NLWeb setup dey also work as **MCP server**. Dis one mean say e fit **share tools (like “ask” method) and data** with other AI systems. For real life, dis one dey make website content and abilities useful to AI agents, so the website fit become part of the bigger “agent ecosystem.”

- **Embedding Models**: Dem dey use these models to **change website content to number-based representations wey dem dey call vectors** (embeddings). These vectors dey hold meaning for way wey computers fit compare and search. Dem dey store dem for special database, and users fit choose which embedding model dem wan use.

- **Vector Database (Retrieval Mechanism)**: Dis database **dey store the embeddings of the website content**. When person ask question, NLWeb check the vector database to quickly find the information wey relate pass. E dey provide quick list of possible answers, arranged by how similar dem be. NLWeb dey work with different vector storage systems like Qdrant, Snowflake, Milvus, Azure AI Search, and Elasticsearch.

### NLWeb Example

![NLWeb](../../../translated_images/pcm/nlweb-diagram.c1e2390b310e5fe4.webp)

Make we look our travel booking website again, but dis time, make NLWeb dey power am.

1. **Put Data Inside**: The travel website's product lists wey don already dey there (for example, flight lists, hotel descriptions, tour packages) dey use Schema.org format or dem load am through RSS feeds. NLWeb's tools dey bring in dis organized data, create embeddings, and store dem for local or remote vector database.

2. **Natural Language Question (Human)**: User visit the website and, instead of moving through menus, type inside chat interface: "Find family-friendly hotel in Honolulu with swimming pool for next week".

3. **NLWeb Dey Process Am**: NLWeb application receive dis question. E send the question to LLM to understand am and at the same time search im vector database for hotel listings wey fit relate.

4. **Correct Results**: LLM dey help understand the search results from the database, find the best matches based on "family-friendly," "pool," and "Honolulu" criteria, and then put the answer in natural language. The important thing be say the reply dey refer to real hotels wey dey the website's catalog, so e no go make up information.

5. **AI Agent Interaction**: Because NLWeb dey work as MCP server, outside AI travel agent fit also connect to this website's NLWeb instance. The AI agent fit then use the `ask` MCP method to ask the website directly: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. The NLWeb instance go process am, use im restaurant information database (if dem don load am), and return organized JSON reply.

### You Get More Questions About MCP/A2A/NLWeb?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours and get answers to your AI Agents questions.

## Resources

- [MCP for Beginners](https://aka.ms/mcp-for-beginners)  
- [MCP tools wey Agent Framework dey use](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Move go MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb Repo](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lesson Wey Come Before

[AI Agents wey dey Production](../10-ai-agents-production/README.md)

## Lesson Wey Follow

[Context Engineering wey AI Agents Need](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->