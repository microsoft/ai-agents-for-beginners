# Memory for AI Agents 
[![Memory for Agent](../../../translated_images/pcm/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Wen people dey talk about the special benefits of creating AI Agents, dem mostly dey mention two things: the ability to call tools to complete tasks and the ability to improve over time. Memory na the foundation wey dey help create agents wey fit improve by demself and give our users better experience.

For this lesson, we go look wetin memory mean for AI Agents, how we fit manage am, and how we fit use am to benefit our applications.

## Introduction

This lesson go cover:

• **Understanding AI Agent Memory**: Wetin memory be and why e dey important for agents.

• **Implementing and Storing Memory**: Practical ways to add memory abilities to your AI agents, with focus on short-term and long-term memory.

• **Making AI Agents Self-Improving**: How memory dey help agents learn from wetin happen before and improve as time dey go.

## Available Implementations

This lesson get two complete notebook tutorials:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: E dey implement memory with Mem0 and Azure AI Search, using Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: E dey implement structured memory with Cognee, automatically build knowledge graph wey embeddings support, show the graph, and retrieve information intelligently

## Learning Goals

After you finish this lesson, you go know how to:

• **Tell the difference between different types of AI agent memory**, including working, short-term, and long-term memory, plus special types like persona and episodic memory.

• **Implement and manage short-term and long-term memory for AI agents** using Microsoft Agent Framework, and using tools like Mem0, Cognee, Whiteboard memory, and connecting with Azure AI Search.

• **Understand the ideas behind AI agents wey dey improve by demself** and how strong memory management systems dey support continuous learning and adaptation.

## Understanding AI Agent Memory

For the core of am, **memory for AI agents na the systems wey dey help dem keep and remember information**. This information fit be specific details about conversation, user preferences, things wey happen before, or even patterns wey dem learn.

Without memory, AI applications dey often forget their state, meaning say every interaction dey start from scratch. This dey cause repetitive and frustrating user experience, as the agent dey "forget" previous context or preferences.

### Why Memory Dey Important?

An agent intelligence dey depend plenty on its ability to remember and use information from before. Memory dey make agents:

• **Reflective**: Learning from actions and results wey happen before.

• **Interactive**: Keeping context throughout one ongoing conversation.

• **Proactive and Reactive**: Predicting wetin people need or responding well based on information from before.

• **Autonomous**: Working more independently by using knowledge wey dem don store.

The aim of implementing memory na to make agents more **reliable and capable**.

### Types of Memory

#### Working Memory

Think of am like small scratch paper wey agent dey use during one task or thinking process wey still dey happen. E dey hold the immediate information wey e need to work out the next step.

For AI agents, working memory dey often capture the information wey matter pass from conversation, even if the full chat history long or dem don cut am short. E dey focus on finding important things like requirements, proposals, decisions, and actions.

**Working Memory Example**

For travel booking agent, working memory fit capture wetin the user dey ask for now, like "I want to book a trip to Paris". The agent dey keep this specific need for its immediate context to guide the current interaction.

#### Short Term Memory

This kind memory dey keep information for as long as one conversation or session dey last. Na the context of the current chat, wey dey allow the agent refer to previous turns for the conversation.

For the [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK samples, this one dey map to `AgentSession`, wey dem create with `agent.create_session()`. The session na the built-in short-term memory for the framework: e dey keep conversation context available as long as dem dey reuse that same session, but e no dey save that context when the session end or the application restart. Use long-term memory for facts and preferences wey need to remain across sessions, usually through database, vector index, or another storage wey dey save information permanently.

**Short Term Memory Example**

If user ask, "How much would a flight to Paris cost?" and then ask, "What about accommodation there?", short-term memory dey make sure say the agent know "there" mean "Paris" inside that same conversation.

#### Long Term Memory

This na information wey dey remain across different conversations or sessions. E dey allow agents remember user preferences, previous interactions, or general knowledge for long time. This one dey important for personalization.

**Long Term Memory Example**

Long-term memory fit store say "Ben enjoys skiing and outdoor activities, likes coffee with a mountain view, and wants to avoid advanced ski slopes due to a past injury". This information, wey the agent learn from previous interactions, dey affect recommendations for future travel planning sessions and make dem personal well-well.

#### Persona Memory

This special kind memory dey help agent develop one consistent "personality" or "persona". E dey allow the agent remember details about itself or the role wey dem give am, making interactions flow better and stay focused.

**Persona Memory Example**
If dem design the travel agent to be an "expert ski planner," persona memory fit strengthen this role and affect its responses make dem match expert tone and knowledge.

#### Workflow/Episodic Memory

This memory dey store the order of steps wey agent take during complex task, including successes and failures. E be like remembering specific "episodes" or things wey happen before so e fit learn from dem.

**Episodic Memory Example**

If the agent try book one particular flight but e no work because no seats dey available, episodic memory fit record this failure. This go allow the agent try other flights or explain the issue to the user better the next time e try.

#### Entity Memory

This one involve finding and remembering specific entities (like people, places, or things) and events from conversations. E dey allow the agent build structured understanding of important things wey people discuss.

**Entity Memory Example**

From conversation about trip wey happen before, the agent fit find "Paris," "Eiffel Tower," and "dinner at Le Chat Noir restaurant" as entities. For future interaction, the agent fit remember "Le Chat Noir" and offer to make another reservation there.

#### Structured RAG (Retrieval Augmented Generation)

Even though RAG na wider technique, people dey point out "Structured RAG" as powerful memory technology. E dey extract plenty structured information from different sources (conversations, emails, images) and use am to make responses more accurate, complete, and fast. Unlike classic RAG wey dey rely only on semantic similarity, Structured RAG dey work with the way information naturally dey structured.

**Structured RAG Example**

Instead of only matching keywords, Structured RAG fit parse flight details (destination, date, time, airline) from email and store dem in structured way. This dey allow accurate questions like "What flight did I book to Paris on Tuesday?"

## Implementing and Storing Memory

To implement memory for AI agents, you need follow one organized process of **memory management**, wey include generating, storing, retrieving, integrating, updating, and even "forgetting" (or deleting) information. Retrieval dey especially important.

### Specialized Memory Tools

#### Mem0

One way to store and manage agent memory na to use special tools like Mem0. Mem0 dey work as memory layer wey dey save information permanently, allowing agents to remember useful interactions, store user preferences and factual context, and learn from successes and failures as time dey go. The idea here na to change agents wey no dey keep state into agents wey dey keep state.

E dey work through **two-phase memory pipeline: extraction and update**. First, dem dey send messages wey dem add to the agent thread go Mem0 service. The service dey use Large Language Model (LLM) to summarize conversation history and extract new memories. After that, one update stage wey LLM dey drive go decide whether to add, change, or delete these memories, and store dem inside hybrid data store wey fit include vector, graph, and key-value databases. This system dey support different memory types too, and fit use graph memory to manage how entities connect with each other.

#### Cognee

Another powerful way na to use **Cognee**, open-source semantic memory for AI agents wey dey turn structured and unstructured data into knowledge graphs wey embeddings support and people fit query. Cognee get **dual-store architecture** wey combine vector similarity search with graph connections, allowing agents understand not just which information dey similar, but how ideas connect with each other.

E dey do well for **hybrid retrieval** wey dey combine vector similarity, graph structure, and LLM reasoning—from finding raw chunks to answering questions with graph context. The system dey maintain **living memory** wey dey change and grow but still remain searchable as one connected graph, supporting both short-term session context and long-term memory wey dey stay saved.

The Cognee notebook tutorial ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) dey show how to build this unified memory layer, with practical examples of adding different data sources, showing the knowledge graph, and searching with different strategies wey match specific agent needs.

### Storing Memory with RAG

Apart from special memory tools like Mem0, you fit use strong search services like **Azure AI Search as backend to store and retrieve memories**, especially for structured RAG.

This dey allow you connect your agent responses to your own data, so the answers go fit the situation better and be more accurate. You fit use Azure AI Search to store travel memories for specific users, product catalogs, or any other knowledge for your particular field.

Azure AI Search dey support abilities like **Structured RAG**, wey dey do well for extracting and retrieving plenty structured information from large datasets like conversation histories, emails, or even images. Compared with traditional text chunking and embedding methods, this dey provide "superhuman precision and recall".

## Making AI Agents Improve by Demself

One common pattern for agents wey dey improve by demself na to add **"knowledge agent"**. This separate agent dey watch the main conversation between the user and the primary agent. Its work na to:

1. **Find useful information**: Decide whether any part of the conversation worth saving as general knowledge or one specific user preference.

2. **Extract and summarize**: Pick out the main thing wey the conversation teach or the preference wey e show.

3. **Store am for knowledge base**: Save this information wey dem extract, often inside vector database, so dem fit retrieve am later.

4. **Improve future queries**: When the user start new query, the knowledge agent dey retrieve useful information wey dem store and add am to the user's prompt, giving the primary agent important context (same way as RAG).

### Ways to Improve Memory

• **Managing Latency**: To avoid slowing down user interactions, dem fit first use cheaper and faster model to quickly check whether information worth storing or retrieving, and only use the more complex extraction/and retrieval process when e necessary.

• **Maintaining Knowledge Base**: If knowledge base dey grow, dem fit move information wey people no use often go "cold storage" to manage costs.

## You Get More Questions About Agent Memory?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours, and get answers to your questions about AI Agents.
## Previous Lesson

[Context Engineering for AI Agents](../12-context-engineering/README.md)

## Next Lesson

[Exploring Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->