[![Agentic RAG](../../../translated_images/pcm/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik di atas piksa make yu fit watch video wey show dis lesson)_

# Agentic RAG

Dis lesson go give complete overview of Agentic Retrieval-Augmented Generation (Agentic RAG), na new AI way wey large language models (LLMs) de plan wetin dem go do next by demsef as dem dey collect information from outside sources. E no be like static retrieval-then-read pattern; Agentic RAG dey involve repeated calls to LLM, wey tool or function calls and structured outputs dey inside. Di system dey check results, improve queries, call extra tools if e need am, and continue dis cycle until e get solution wey satisfy am.

## Introduction

For di [Python notebook](./code_samples/05-python-agent-framework.ipynb), complete di [Foundry notebook setup](../00-course-setup/README.md#verify-your-setup). E get knowledge base for memory: no Azure AI Search service, index or key dey needed.

Dis lesson go cover

- **Understand Agentic RAG:**  Learn about di new AI way wey large language models (LLMs) de plan wetin dem go do next by demsef as dem dey collect information from outside data sources.
- **Understand Iterative Maker-Checker Style:** Understand di loop of repeated calls to LLM, wey tool or function calls and structured outputs dey inside, wey dem design to improve correctness and handle queries wey no well form.
- **Explore Practical Applications:** Identify situations wey Agentic RAG dey work well, like places wey correctness come first, complex database interactions, and long workflows.

## Learning Goals

After yu don complete dis lesson, yu go sabi how to/understand:

- **Understanding Agentic RAG:** Learn about di new AI way wey large language models (LLMs) de plan wetin dem go do next by demsef as dem dey collect information from outside data sources.
- **Iterative Maker-Checker Style:** Understand di idea of loop of repeated calls to LLM, wey tool or function calls and structured outputs dey inside, wey dem design to improve correctness and handle queries wey no well form.
- **Owning the Reasoning Process:** Understand how di system fit manage im own reasoning process, and decide how to handle problems without depending on paths wey dem don define before.
- **Workflow:** Understand how agentic model fit decide by itself to collect market trend reports, identify competitor data, compare am with internal sales figures, bring findings together, and evaluate di strategy.
- **Iterative Loops, Tool Integration, and Memory:** Learn about how di system depend on repeated interaction pattern, and keep state and memory across steps so e no go repeat loops and fit make decisions with better information.
- **Handling Failure Modes and Self-Correction:** Explore di strong self-correction methods wey di system get, including repeating steps and asking queries again, using diagnostic tools, and falling back on human oversight.
- **Boundaries of Agency:** Understand di limits of Agentic RAG, with focus on autonomy for specific areas, dependence on infrastructure, and respect for guardrails.
- **Practical Use Cases and Value:** Identify situations wey Agentic RAG dey work well, like places wey correctness come first, complex database interactions, and long workflows.
- **Governance, Transparency, and Trust:** Learn why governance and transparency dey important, including reasoning wey people fit explain, bias control, and human oversight.

## Wetin be Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) na new AI way wey large language models (LLMs) de plan wetin dem go do next by demsef as dem dey collect information from outside sources. E no be like static retrieval-then-read pattern; Agentic RAG dey involve repeated calls to LLM, wey tool or function calls and structured outputs dey inside. Di system dey check results, improve queries, call extra tools if e need am, and continue dis cycle until e get solution wey satisfy am. Dis repeated “maker-checker” style dey improve correctness, handle queries wey no well form, and make sure say results get high quality.

Di system dey manage im own reasoning process actively, rewrite queries wey fail, choose different ways to retrieve information, and combine different tools—like vector search for Azure AI Search, SQL databases, or custom APIs—before e finalize im answer. Wetin make agentic system different na say e fit manage im own reasoning process. Traditional RAG implementations dey depend on paths wey dem don define before, but agentic system dey decide di order of steps by itself based on di quality of information wey e find.

## Defining Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) na new way for AI development wey LLMs no just collect information from outside data sources, dem still dey plan wetin dem go do next by demsef. E no be like static retrieval-then-read patterns or prompt sequences wey dem script carefully; Agentic RAG dey involve loop of repeated calls to LLM, wey tool or function calls and structured outputs dey inside. Every time, di system dey check di results wey e don get, decide whether to improve im queries, call extra tools if e need am, and continue dis cycle until e get solution wey satisfy am.

Dem design dis repeated “maker-checker” way of working to improve correctness, handle queries wey no well form for structured databases (for example, NL2SQL), and make sure say results balanced and get high quality. Instead of depending only on prompt chains wey dem engineer carefully, di system dey manage im own reasoning process actively. E fit rewrite queries wey fail, choose different ways to retrieve information, and combine different tools—like vector search for Azure AI Search, SQL databases, or custom APIs—before e finalize im answer. Dis one remove need for orchestration frameworks wey too complex. Instead, one simple-enough loop of “LLM call → tool use → LLM call → …” fit produce sophisticated outputs wey get strong evidence behind dem.

![Agentic RAG Core Loop](../../../translated_images/pcm/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Owning the Reasoning Process

Wetin make system “agentic” na say e fit manage im own reasoning process. Traditional RAG implementations often depend on people to define path for di model before: chain-of-thought wey show wetin to retrieve and when.
But when system truly be agentic, e dey decide inside itself how to handle di problem. E no just dey follow script; e dey decide di order of steps by itself based on di quality of information wey e find.
For example, if dem ask am to create product launch strategy, e no go depend only on prompt wey explain di whole research and decision-making workflow. Instead, di agentic model go decide by itself to:

1. Retrieve current market trend reports using Bing Web Grounding
2. Identify competitor data wey matter using Azure AI Search.
3.	Compare old internal sales figures using Azure SQL Database.
4. Bring di findings together into strategy wey Azure OpenAI Service coordinate.
5.	Evaluate di strategy to find gaps or things wey no match, then start another round of retrieval if e need am.
Di model dey decide all dis steps—improving queries, choosing sources, and repeating until e “satisfied” with di answer—not person wey don script dem before.

## Iterative Loops, Tool Integration, and Memory

![Tool Integration Architecture](../../../translated_images/pcm/tool-integration.0f569710b5c17c10.webp)

Agentic system dey depend on repeated interaction pattern:

- **Initial Call:** Wetin user wan achieve (wey be user prompt) na wetin dem show to LLM.
- **Tool Invocation:** If di model notice say information dey miss or instructions no clear, e go choose tool or retrieval method—like query to vector database (for example, Azure AI Search Hybrid search over private data) or structured SQL call—to gather more context.
- **Assessment & Refinement:** After e don check di data wey come back, di model go decide whether di information don reach. If e no reach, e go improve di query, try another tool, or change im approach.
- **Repeat Until Satisfied:** Dis cycle go continue until di model decide say e don get enough clarity and evidence to give final answer wey get good reasoning behind am.
- **Memory & State:** Because di system dey keep state and memory across steps, e fit remember wetin e try before and di results, avoid repeating loops, and make better-informed decisions as e dey continue.

As time dey go, dis one dey create feeling say understanding dey grow, and e help di model handle complex tasks wey get many steps without needing person to dey interfere or change di prompt all di time.

## Handling Failure Modes and Self-Correction

Di autonomy wey Agentic RAG get still include strong self-correction methods. When di system reach dead end—like when e retrieve documents wey no matter or meet queries wey no well form—e fit:

- **Iterate and Re-Query:** Instead of giving answer wey no get much value, di model go try new search methods, rewrite database queries, or check other data sets.
- **Use Diagnostic Tools:** Di system fit call extra functions wey dem design to help am debug im reasoning steps or confirm say di retrieved data correct. Tools like Azure AI Tracing go dey important to support strong observability and monitoring.
- **Fallback on Human Oversight:** For situations wey get serious consequences or dey fail again and again, di model fit flag say e no sure and ask person for guidance. Once person give corrective feedback, di model fit use dat lesson going forward.

Dis repeated and flexible approach dey allow di model to improve all di time, so e no go just be system wey try once; instead, e go learn from im mistakes during one session.

![Self Correction Mechanism](../../../translated_images/pcm/self-correction.da87f3783b7f174b.webp)

## Boundaries of Agency

Even though e get autonomy inside task, Agentic RAG no be like Artificial General Intelligence. Di “agentic” abilities dey limited to di tools, data sources, and policies wey human developers provide. E no fit invent im own tools or go outside di area dem don set. Instead, e good at arranging di resources wey dey available in different ways.
Important differences between am and more advanced AI forms include:

1. **Domain-Specific Autonomy:** Agentic RAG systems dey focus on achieving goals wey users define inside known area, and dem dey use methods like rewriting queries or choosing tools to improve results.
2. **Infrastructure-Dependent:** Wetin di system fit do depend on di tools and data wey developers connect. E no fit pass dis limits without human help.
3. **Respect for Guardrails:** Ethical guidelines, compliance rules, and business policies still matter well-well. Safety measures and oversight mechanisms dey limit di agent freedom every time (hopefully?)

## Practical Use Cases and Value

Agentic RAG dey work well for situations wey need repeated improvement and precision:

1. **Correctness-First Environments:** For compliance checks, regulatory analysis, or legal research, di agentic model fit check facts again and again, consult plenty sources, and rewrite queries until e produce answer wey dem don check thoroughly.
2. **Complex Database Interactions:** When e dey handle structured data wey queries fit often fail or need adjustment, di system fit improve im queries by itself using Azure SQL or Microsoft Fabric OneLake, to make sure say di final retrieval match wetin user mean.
3. **Extended Workflows:** Long sessions fit change as new information dey show. Agentic RAG fit continue to add new data and change strategy as e dey learn more about di problem area.

## Governance, Transparency, and Trust

As dis systems dey get more autonomy for how dem dey reason, governance and transparency dey very important:

- **Explainable Reasoning:** Di model fit provide record wey people fit audit, showing di queries wey e make, di sources wey e check, and di reasoning steps wey e take reach conclusion. Tools like Azure AI Content Safety and Azure AI Tracing / GenAIOps fit help maintain transparency and reduce risks.
- **Bias Control and Balanced Retrieval:** Developers fit adjust retrieval methods so say dem go consider balanced and representative data sources, and dey audit outputs regularly to detect bias or patterns wey lean one side, using custom models for advanced data science organizations wey dey use Azure Machine Learning.
- **Human Oversight and Compliance:** For sensitive tasks, human review still dey essential. Agentic RAG no dey replace human judgment for decisions wey get serious consequences—it dey support am by providing options wey dem don check more thoroughly.

E dey important to get tools wey provide clear record of actions. Without dem, e fit hard well-well to debug process wey get many steps. See dis example from Literal AI (company wey dey behind Chainlit) for Agent run:

![AgentRunExample](../../../translated_images/pcm/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusion

Agentic RAG na natural next step for how AI systems dey handle complex tasks wey depend on plenty data. As di system dey use repeated interaction pattern, choose tools by itself, and improve queries until e get result wey high-quality, e dey move beyond static prompt-following to become decision-maker wey fit adapt and understand context. Even though human-defined infrastructure and ethical guidelines still limit am, dis agentic abilities dey support richer, more flexible, and finally more useful AI interactions for both businesses and end users.

### Yu Get More Questions about Agentic RAG?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, attend office hours, and get answers to your AI Agents questions.

## Extra Resources

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implement Retrieval Augmented Generation (RAG) with Azure OpenAI Service: Learn how to use your own data with Azure OpenAI Service. Dis Microsoft Learn module give complete guide on how to implement RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluation and observability in Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Wetin be Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Complete Guide to Agent-Based Retrieval Augmented Generation – News from generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: make your RAG run faster with query reformulation and self-query! Hugging Face Open-Source AI Cookbook</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Adding Agentic Layers to RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">The Future of Knowledge Assistants: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">How to Build Agentic RAG Systems</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Using Microsoft Foundry Agent Service to scale your AI agents</a>

### Academic Papers

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterative Refinement with Self-Feedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Language Agents with Verbal Reinforcement Learning</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG</a>

## Smoke-Testing This Agent (Optional)

After you learn how to deploy agents inside [Lesson 16](../16-deploying-scalable-agents/README.md), you fit smoke-test this lesson `TravelRAGAgent` — to check say the answers still dey grounded for the knowledge base — with [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). See [`tests/README.md`](../tests/README.md) to learn how to run am.

## Previous Lesson

[Tool Use Design Pattern](../04-tool-use/README.md)

## Next Lesson

[Building Trustworthy AI Agents](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->