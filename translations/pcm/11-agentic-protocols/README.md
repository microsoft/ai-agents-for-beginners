# Protocols wey AI Agents dey use (MCP, A2A and NLWeb)

[![Protocols wey AI Agents dey use](../../../translated_images/pcm/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Click di image wey dey top make you watch video of dis lesson)_

As AI agents dey increase, need for protocols wey go make things follow standard, secure, and support open innovation dey increase too. For dis lesson, we go talk about 3 protocols wey dey try meet dis need - Model Context Protocol (MCP), Agent to Agent (A2A) and Natural Language Web (NLWeb).

## Introduction

For dis lesson, we go talk about:

• How **MCP** dey allow AI Agents access external tools and data to complete wetin users ask dem to do.

• How **A2A** dey make different AI agents fit communicate and work together.

• How **NLWeb** dey bring natural language interfaces come any website, so AI Agents fit find and interact with di content.

## Wetin You Go Learn

• **Identify** di main purpose and benefits of MCP, A2A, and NLWeb when e come to AI agents.

• **Explain** how each protocol dey make LLMs, tools, and other agents communicate and interact.

• **Recognize** di different roles wey each protocol dey play for building complex agentic systems.

## Model Context Protocol

Di **Model Context Protocol (MCP)** na open standard wey dey provide standard way for applications to give LLMs context and tools. Dis one dey make am possible for one "universal adaptor" to connect AI Agents to different data sources and tools in one consistent way.

Make we look di parts of MCP, di benefits wey e get compared with direct API use, and one example of how AI agents fit use MCP server.

### Main Parts of MCP

MCP dey work wit **client-server architecture** and di main parts na:

• **Hosts** na LLM applications (for example, code editor like VSCode) wey dey start di connections to MCP Server.

• **Clients** na parts inside di host application wey dey maintain one-to-one connections wit servers.

• **Servers** na small programs wey dey provide specific abilities.

Di protocol get three main primitives, wey be di abilities of MCP Server:

• **Tools**: Na separate actions or functions wey AI agent fit call to do something. For example, weather service fit provide "get weather" tool, or e-commerce server fit provide "purchase product" tool. MCP servers dey announce each tool name, description, and input/and output schema for dia abilities list.

• **Resources**: Na read-only data items or documents wey MCP server fit provide, and clients fit collect dem anytime dem need am. Examples include file contents, database records, or log files. Resources fit be text (like code or JSON) or binary (like images or PDFs).

• **Prompts**: Na templates wey don already dey, wey dey suggest prompts and allow more complex workflows.

### Benefits of MCP

MCP get plenty benefits for AI Agents:

• **Find Tools as E Dey Available**: Agents fit get list of tools wey server get as dem dey become available, together wit description of wetin dem dey do. Dis one different from traditional APIs, wey often need static coding for integrations, meaning say any API change go need code update. MCP dey use "integrate once" approach, wey make am fit adapt better.

• **LLMs Fit Work Together**: MCP dey work wit different LLMs, so you fit change main models to check which one dey perform better.

• **Standard Security**: MCP get standard authentication method, wey dey make am easier to scale when you dey add access to more MCP servers. Dis one easier pass to manage different keys and authentication types for different traditional APIs.

### MCP Example

![MCP Diagram](../../../translated_images/pcm/mcp-diagram.e4ca1cbd551444a1.webp)

Imagine say user wan book flight wit AI assistant wey MCP dey power.

1. **Connection**: Di AI assistant (di MCP client) dey connect to MCP server wey airline provide.

2. **Find Tools**: Di client ask di airline MCP server, "Which tools una get?" Di server answer wit tools like "search flights" and "book flights".

3. **Call Tool**: You come ask di AI assistant, "Abeg find flight from Portland go Honolulu." Di AI assistant use im LLM identify say e need call di "search flights" tool, then e send di correct parameters (place wey flight go start and where e go reach) go di MCP server.

4. **Run Am and Send Answer**: Di MCP server, wey dey act like wrapper, make di real call to di airline internal booking API. E come receive di flight information (for example, JSON data) and send am back to di AI assistant.

5. **Continue Interaction**: Di AI assistant show di flight options. Once you choose flight, di assistant fit call di "book flight" tool for di same MCP server to complete di booking.

## Agent-to-Agent Protocol (A2A)

As MCP dey focus on connecting LLMs to tools, di **Agent-to-Agent (A2A) protocol** dey take am one step further by making different AI agents fit communicate and work together. A2A dey connect AI agents across different organizations, environments and tech stacks to complete one task wey dem share.

We go check di parts and benefits of A2A, plus one example of how we fit use am for our travel application.

Di [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb) dey pass messages between agents inside one Python process. E dey use di [standard course setup](../00-course-setup/README.md), no be A2A client or server.

To connect to remote A2A agent instead, install di [optional A2A requirements](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) for di same environment. From di repository root, run `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Dis one dey install Microsoft preview `agent-framework-a2a` adapter and di compatible `a2a-sdk` protocol library. See [Connect to an A2A agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) for one client example.

### Main Parts of A2A

A2A dey help agents communicate and work together to complete part of user task. Each part of di protocol dey contribute to dis:

#### Agent Card

Just like how MCP server dey share list of tools, Agent Card get:
- Di Agent Name.
- One **description of di general tasks** wey e dey complete.
- One **list of specific skills** wit descriptions to help other agents (or even human users) understand when and why dem go wan call dat agent.
- Di **current Endpoint URL** of di agent
- Di **version** and **capabilities** of di agent, like streaming responses and push notifications.

#### Agent Executor

Agent Executor na im responsibility to **pass di user chat context go di remote agent**, di remote agent need dis one to understand di task wey e suppose complete. For A2A server, agent dey use im own Large Language Model (LLM) to understand incoming requests and do tasks wit im own internal tools.

#### Artifact

Once remote agent don complete di task wey dem request, e go create di result of im work as artifact. Artifact **get di result of wetin di agent do**, one **description of wetin e complete**, and di **text context** wey dem send through di protocol. After dem don send di artifact, dem go close di connection wit di remote agent until dem need am again.

#### Event Queue

Dem dey use dis part to **handle updates and pass messages**. E dey important well-well for production agentic systems so dem no go close connection between agents before dem complete task, especially when task fit take long time to complete.

### Benefits of A2A

• **Better Collaboration**: E dey allow agents from different vendors and platforms to interact, share context, and work together, so dem fit automate things smoothly across systems wey no dey connected before.

• **Flexibility to Choose Model**: Each A2A agent fit decide which LLM e go use to handle im requests, so each agent fit get model wey dem don optimize or fine-tune for am. Dis one different from one LLM connection for some MCP situations.

• **Authentication Wey Dey Inside**: Authentication dey inside A2A protocol itself, wey dey provide strong security framework for how agents dey interact.

### A2A Example

![A2A Diagram](../../../translated_images/pcm/A2A-Diagram.8666928d648acc26.webp)

Make we add more details to our travel booking example, but dis time we go use A2A.

1. **User Request to More Than One Agent**: User dey interact wit "Travel Agent" A2A client/agent, maybe by saying, "Abeg book full trip go Honolulu for next week, including flights, hotel, and rental car."

2. **Travel Agent Dey Arrange Am**: Travel Agent receive dis complex request. E use im LLM think through di task and decide say e need interact wit other agents wey sabi specific things.

3. **Communication Between Agents**: Travel Agent come use A2A protocol connect to downstream agents, like "Airline Agent," "Hotel Agent," and "Car Rental Agent," wey different companies create.

4. **Agents Dey Do Di Tasks Dem Assign Dem**: Travel Agent dey send specific tasks go these agents wey sabi dem (for example, "Find flights to Honolulu," "Book a hotel," "Rent a car"). Each of these agents wey sabi specific things dey run dia own LLMs and dey use dia own tools (wey fit even be MCP servers demself), to do dia own part of di booking.

5. **Put All Answers Together**: Once all downstream agents don complete dia tasks, Travel Agent dey gather di results (flight details, hotel confirmation, car rental booking) and send complete answer wey look like chat back to di user.

## Natural Language Web (NLWeb)

For long time, websites don be di main way wey users dey use to access information and data across di internet.

Make we look di different parts of NLWeb, di benefits of NLWeb and one example of how our NLWeb dey work by looking at our travel application.

### Parts of NLWeb

- **NLWeb Application (Main Service Code)**: Di system wey dey process questions for natural language. E dey connect di different parts of di platform to create answers. You fit think of am as di **engine wey dey power di natural language features** of website.

- **NLWeb Protocol**: Dis na **basic set of rules for natural language interaction** wit website. E dey send answers back for JSON format (often using Schema.org). E dey provide simple foundation for di “AI Web,” just as HTML make am possible to share documents online.

- **MCP Server (Model Context Protocol Endpoint)**: Each NLWeb setup dey also work as **MCP server**. Dis mean say e fit **share tools (like “ask” method) and data** wit other AI systems. For real use, dis one dey make website content and abilities usable by AI agents, so di site fit become part of di wider “agent ecosystem.”

- **Embedding Models**: Dem dey use these models to **change website content into number-based representations wey dem call vectors** (embeddings). These vectors capture meaning in a way wey computers fit compare and search. Dem dey store dem for special database, and users fit choose which embedding model dem wan use.

- **Vector Database (Retrieval Mechanism)**: Dis database **dey store di embeddings of website content**. When person ask question, NLWeb dey check di vector database to quickly find di information wey relate pass. E dey provide quick list of possible answers, arrange dem by how similar dem be. NLWeb dey work wit different vector storage systems like Qdrant, Snowflake, Milvus, Azure AI Search, and Elasticsearch.

### NLWeb Example

![NLWeb](../../../translated_images/pcm/nlweb-diagram.c1e2390b310e5fe4.webp)

Make we look our travel booking website again, but dis time, NLWeb dey power am.

1. **Put Data Inside**: Di travel website existing product catalogs (for example, flight listings, hotel descriptions, tour packages) dem dey format wit Schema.org or load dem through RSS feeds. NLWeb tools dey collect dis organized data, create embeddings, and store dem for local or remote vector database.

2. **Natural Language Question (Human)**: User visit di website and, instead of moving through menus, type dis for chat interface: "Find me family-friendly hotel for Honolulu wey get swimming pool for next week."

3. **NLWeb Processing**: NLWeb application receive dis question. E send di question go LLM to understand am, and at di same time e search im vector database for hotel listings wey fit match.

4. **Correct Results**: LLM dey help understand di search results from di database, find di best ones based on "family-friendly," "pool," and "Honolulu" criteria, then format natural language answer. Di important thing be say, di answer dey talk about real hotels from di website catalog, so e no go make up information.

5. **AI Agent Interaction**: Because NLWeb dey work as MCP server, external AI travel agent fit also connect to di NLWeb instance of dis website. Di AI agent fit then use di `ask` MCP method to ask di website directly: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Di NLWeb instance go process dis request, using im database of restaurant information (if dem don load am), and return organized JSON response.

### You Get More Questions About MCP/A2A/NLWeb?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours and get answers to your AI Agents questions.

## Resources

- [MCP for Beginners](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP tools](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrate go MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb Repo](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lesson wey come before

[AI Agents wey dey Production](../10-ai-agents-production/README.md)

## Lesson wey follow

[Context Engineering for AI Agents](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->