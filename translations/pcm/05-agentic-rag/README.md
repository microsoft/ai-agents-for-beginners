[![Agentic RAG](../../../translated_images/pcm/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Click di image wey dey up to watch video of dis lesson)_

# Agentic RAG

Dis lesson give full overview of Agentic Retrieval-Augmented Generation (Agentic RAG), one new AI way wey large language models (LLMs) dey plan dia next steps by demsef as dem dey collect information from outside sources. E no be like static retrieval-then-read patterns; Agentic RAG dey involve repeated calls to di LLM, with tool or function calls and structured outputs in between. Di system dey check di results, improve di queries, call more tools if e need am, and continue dis cycle until e get answer wey satisfy.

## Introduction

For di [Python notebook](./code_samples/05-python-agent-framework.ipynb), complete di [Foundry notebook setup](../00-course-setup/README.md#verify-your-setup). E get knowledge base wey dey memory: no need for Azure AI Search service, index or key.

Dis lesson go cover

- **Understand Agentic RAG:**  Learn about di new AI way wey large language models (LLMs) dey plan dia next steps by demsef as dem dey collect information from outside data sources.
- **Understand Iterative Maker-Checker Style:** Understand di loop of repeated calls to di LLM, with tool or function calls and structured outputs in between, wey dem design to improve correctness and handle queries wey no correct.
- **Explore Practical Applications:** Find situations wey Agentic RAG dey work well, like places wey correctness come first, complex database interactions, and long workflows.

## Learning Goals

After you finish dis lesson, you go sabi how to/understand:

- **Understanding Agentic RAG:** Learn about di new AI way wey large language models (LLMs) dey plan dia next steps by demsef as dem dey collect information from outside data sources.
- **Iterative Maker-Checker Style:** Understand di idea of a loop of repeated calls to di LLM, with tool or function calls and structured outputs in between, wey dem design to improve correctness and handle queries wey no correct.
- **Owning the Reasoning Process:** Understand how di system fit manage im own reasoning process, and decide how to handle problems without depending on paths wey dem define before.
- **Workflow:** Understand how an agentic model dey decide by imsef to collect market trend reports, identify competitor data, compare internal sales figures, bring di findings together, and check di strategy.
- **Iterative Loops, Tool Integration, and Memory:** Learn say di system dey depend on an interaction pattern wey repeat, and e dey keep state and memory across steps so e no go repeat loops and fit make better decisions.
- **Handling Failure Modes and Self-Correction:** Explore di system strong ways to correct imsef, including repeating and asking again, using diagnostic tools, and asking human beings to oversee am if needed.
- **Boundaries of Agency:** Understand di limits of Agentic RAG, especially autonomy wey dey depend on di domain, infrastructure, and following guardrails.
- **Practical Use Cases and Value:** Find situations wey Agentic RAG dey work well, like places wey correctness come first, complex database interactions, and long workflows.
- **Governance, Transparency, and Trust:** Learn why governance and transparency important, including reasoning wey people fit explain, bias control, and human oversight.

## Wetin Be Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) na one new AI way wey large language models (LLMs) dey plan dia next steps by demsef as dem dey collect information from outside sources. E no be like static retrieval-then-read patterns; Agentic RAG dey involve repeated calls to di LLM, with tool or function calls and structured outputs in between. Di system dey check di results, improve di queries, call more tools if e need am, and continue dis cycle until e get answer wey satisfy. Dis repeated “maker-checker” style dey improve correctness, handle queries wey no correct, and make sure say results high quality.

Di system dey manage im own reasoning process, rewrite queries wey fail, choose different ways to retrieve information, and join different tools together—like vector search in Azure AI Search, SQL databases, or custom APIs—before e give im final answer. Wetin make an agentic system different na say e fit manage im own reasoning process. Traditional RAG implementations dey follow paths wey dem define before, but an agentic system dey decide di order of steps by imsef, based on how good di information wey e find be.

## Defining Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) na one new way for AI development wey LLMs no just collect information from outside data sources, but dem still dey plan dia next steps by demsef. E no be like static retrieval-then-read patterns or prompt sequences wey dem script carefully; Agentic RAG dey involve one loop of repeated calls to di LLM, with tool or function calls and structured outputs in between. Every time, di system dey check di results wey e get, decide whether to improve im queries, call more tools if e need am, and continue dis cycle until e get answer wey satisfy.

Dis repeated “maker-checker” style of work dey aim to improve correctness, handle queries to structured databases wey no correct (e.g. NL2SQL), and make sure say results dey balanced and high quality. Instead of depending only on prompt chains wey dem carefully design, di system dey manage im own reasoning process. E fit rewrite queries wey fail, choose different ways to retrieve information, and join different tools together—like vector search in Azure AI Search, SQL databases, or custom APIs—before e give im final answer. Dis one remove di need for orchestration frameworks wey too complex. Instead, one fairly simple loop of “LLM call → tool use → LLM call → …” fit produce advanced results wey get good support.

![Agentic RAG Core Loop](../../../translated_images/pcm/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Managing the Reasoning Process

Di quality wey make system “agentic” different na say e fit manage im own reasoning process. Traditional RAG implementations often dey depend on humans to define path for di model before: one chain-of-thought wey show wetin to retrieve and when.
But when system truly be agentic, e dey decide inside imsef how to handle di problem. E no just dey run script; e dey decide di order of steps by imsef, based on how good di information wey e find be.
For example, if person ask am to create product launch strategy, e no go depend only on prompt wey explain di full research and decision-making workflow. Instead, di agentic model dey decide by imsef to:

1. Collect current market trend reports using Bing Web Grounding
2. Find competitor data wey matter using Azure AI Search.
3.	Compare historical internal sales figures using Azure SQL Database.
4. Bring di findings together into one complete strategy wey Azure OpenAI Service dey coordinate.
5.	Check di strategy for gaps or things wey no agree, and start another round of retrieval if e need am.
Na di model dey decide all dis steps—improving queries, choosing sources, and repeating until e “satisfy” with di answer—not human being wey script am before.

## Repeated Loops, Tool Integration, and Memory

![Tool Integration Architecture](../../../translated_images/pcm/tool-integration.0f569710b5c17c10.webp)

Agentic system dey depend on interaction pattern wey repeat:

- **First Call:** Dem dey give di user goal (aka. user prompt) to di LLM.
- **Tool Invocation:** If di model notice say information dey miss or instructions no clear, e dey choose tool or retrieval method—like query to vector database (e.g. Azure AI Search Hybrid search over private data) or structured SQL call—to collect more context.
- **Assessment & Refinement:** After e check di data wey come back, di model dey decide whether di information don do. If e never do, e dey improve di query, try another tool, or change how e dey handle am.
- **Repeat Until Satisfied:** Dis cycle go continue until di model decide say e get enough clarity and evidence to give final answer wey get good reasoning.
- **Memory & State:** As di system dey keep state and memory across steps, e fit remember wetin e try before and wetin happen, so e no go repeat loops and e fit make better decisions as e dey continue.

As time dey go, dis one dey make am seem like di model dey understand more and more, and e fit handle complex tasks wey get many steps without human being needing to always enter or change di prompt.

## Handling Failure and Correcting Imsef

Agentic RAG autonomy still involve strong ways to correct imsef. When di system reach dead end—like when e retrieve documents wey no relate or e meet queries wey no correct—e fit:

- **Try Again and Ask Again:** Instead of giving answer wey no get much value, di model dey try new search methods, rewrite database queries, or check other data sets.
- **Use Diagnostic Tools:** Di system fit call extra functions wey dem design to help am find and fix problems in im reasoning steps or confirm say retrieved data correct. Tools like Azure AI Tracing go important to make strong observability and monitoring possible.
- **Ask Human Being to Oversee Am:** For serious situations or when e dey fail again and again, di model fit show say e no sure and ask human being for guidance. After di human give feedback to correct am, di model fit use wetin e learn from then.

Dis repeated and flexible way of working dey help di model improve steady, so e no be just one-shot system; e dey learn from im mistakes during one session.

![Self Correction Mechanism](../../../translated_images/pcm/self-correction.da87f3783b7f174b.webp)

## Limits of Agency

Even though e fit work by imsef inside one task, Agentic RAG no be the same thing as Artificial General Intelligence. Im “agentic” abilities dey limited to di tools, data sources, and policies wey human developers provide. E no fit invent im own tools or go outside di domain limits wey dem set. Instead, e dey good at coordinating di resources wey dey available in flexible ways.
Main differences between am and more advanced forms of AI include:

1. **Autonomy for One Domain:** Agentic RAG systems dey focus on meeting goals wey users define inside one known domain, using methods like rewriting queries or choosing tools to improve results.
2. **E Depend on Infrastructure:** Wetin di system fit do dey depend on di tools and data wey developers connect. E no fit pass dis limits unless human being involved.
3. **Respect for Guardrails:** Ethical guidelines, compliance rules, and business policies still matter well-well. Safety measures and oversight mechanisms always dey limit wetin di agent fit do (we hope?)

## Practical Ways to Use Am and Im Value

Agentic RAG dey work well for situations wey need repeated improvement and precision:

1. **Places Wey Correctness Come First:** For compliance checks, regulatory analysis, or legal research, di agentic model fit keep checking facts, consult different sources, and rewrite queries until e produce answer wey dem don check well-well.
2. **Complex Database Interactions:** When e dey handle structured data wey queries fit often fail or need adjustment, di system fit improve im queries by imsef using Azure SQL or Microsoft Fabric OneLake, to make sure say di final retrieval match wetin di user mean.
3. **Long Workflows:** Longer sessions fit change as new information show. Agentic RAG fit keep adding new data, and change im strategy as e dey learn more about di problem area.

## Governance, Transparency, and Trust

As dis systems dey become more able to reason by demsef, governance and transparency dey very important:

- **Reasoning Wey People Fit Explain:** Di model fit give record wey show di queries wey e make, di sources wey e check, and di reasoning steps wey e take to reach im conclusion. Tools like Azure AI Content Safety and Azure AI Tracing / GenAIOps fit help keep things transparent and reduce risks.
- **Bias Control and Balanced Retrieval:** Developers fit adjust retrieval methods to make sure say dem consider balanced sources of data wey represent different people or things, and check outputs often to find bias or patterns wey lean one side, using custom models for advanced data science organizations wey dey use Azure Machine Learning.
- **Human Oversight and Compliance:** For sensitive tasks, human review still essential. Agentic RAG no replace human judgment for decisions wey get serious consequences—it dey support am by giving choices wey dem check more carefully.

E important to get tools wey dey give clear record of actions. If dem no dey, e fit hard well-well to find problem for process wey get many steps. See dis example of Agent run from Literal AI (company wey make Chainlit):

![AgentRunExample](../../../translated_images/pcm/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusion

Agentic RAG na natural next step for how AI systems dey handle complex tasks wey need plenty data. As di system dey use interaction pattern wey repeat, choose tools by imsef, and improve queries until e get result wey high quality, e dey move pass static prompt-following to become decision-maker wey fit adapt and understand context. Even though infrastructure wey humans define and ethical guidelines still limit am, dis agentic abilities dey make AI interactions richer, more flexible, and finally more useful for businesses and people wey use am.

### You Get More Questions About Agentic RAG?

Join [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours and get answers to your AI Agents questions.

## More Resources

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implement Retrieval Augmented Generation (RAG) with Azure OpenAI Service: Learn how to use your own data with Azure OpenAI Service. Dis Microsoft Learn module give full guide on how to implement RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluation and observability for Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Wetin Be Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Full Guide to Agent-Based Retrieval Augmented Generation – News from generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: make your RAG work better with query reformulation and self-query! Hugging Face Open-Source AI Cookbook</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Adding Agentic Layers to RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">The Future of Knowledge Assistants: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">How to Build Agentic RAG Systems</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">How to use Microsoft Foundry Agent Service make your AI agents work for plenty people</a>

### Academic Papers

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: How to make amends again and again with feedback from yourself</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Language Agents wey dey learn through verbal reinforcement</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Large Language Models fit correct themselves with tool-interactive critique</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: Survey about Agentic RAG</a>

## Smoke-Test This Agent (If You Want)

After you learn how to deploy agents for [Lesson 16](../16-deploying-scalable-agents/README.md), you fit smoke-test this lesson `TravelRAGAgent` — check say e still dey use knowledge base give answers — with [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). See [`tests/README.md`](../tests/README.md) to know how to run am.

## Lesson Wey Come Before

[Tool Use Design Pattern](../04-tool-use/README.md)

## Lesson Wey Come Next

[Building Trustworthy AI Agents](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->