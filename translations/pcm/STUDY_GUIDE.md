# AI Agents for Beginners - Guide Wey Go Help You Study

Use dis guide as practical companion as you dey go through di course. E
no be to replace di lessons. E go help you decide where to start, wetin to
look for inside each lesson, and how to connect di ideas into small working agent
demo.

If na your first time here, start simple:

1. Read di [Course Setup](./00-course-setup/README.md).
2. Complete Lessons 01-06 one after di other.
3. Keep one small demo idea for mind as you dey learn.
4. After each lesson, ask: "Wetin my agent fit do now wey e no fit do
   before?"

## One Simple Demo Wey You Fit Keep for Mind

One good way to learn about agents na to follow one demo idea through di course.

Example demo: **agent wey dey help with course**.

Di user ask:

> "I wan learn how agents dey use tools. Find di correct lessons, summarize wetin
> I suppose read first, and give me one short practice task."

Regular chatbot fit answer based on wetin e don already know. Agent fit do more:

1. **Read or search course files** to find di correct lessons.
2. **Use tools** to get lesson links, examples, or supporting material.
3. **Plan** short learning path instead of giving one long answer.
4. **Use context** from di current conversation to stay focused on di learner's
   goal.
5. **Remember useful preferences** if di application support memory.
6. **Show traces, citations, or logs** so di user fit understand wetin happen.
7. **Use guardrails** before e take risky actions or use sensitive data.

As you dey study each lesson, come back to dis demo and ask: wetin new ability
dis lesson go add?

## Wetin You Dey Build Toward

By di end of di course, you suppose fit explain and build agent systems
wey combine these parts:

| Part | Meaning for plain talk | For di demo |
|------|------------------------|-------------|
| Model | Di reasoning engine wey dey understand di user's request | E understand say di learner want lessons about how to use tools |
| Tools | Functions, APIs, files, browsers, or services wey di agent fit use | E search di repo or get lesson content |
| Knowledge | Documents or data wey dem dey use to ground di answer | Course README files and lesson material |
| Context | Information wey dey inside di next model call | Di user's goal and di results from tools |
| Memory | Information wey dem save to use later | Di learner prefer practical Python examples |
| Planning | Breaking big goal into smaller steps | Find lessons, summarize dem, suggest practice |
| Orchestration | Routing work across tools, steps, or agents | One planner call search tool, then summarizer |
| Trust | Safety, security, evaluation, and observability | E dey log tool calls and ask before e take actions wey get big impact |

## Models, Providers, and Sign-In

Most cloud Python examples dey use **Microsoft Agent Framework (MAF)** with
`FoundryChatClient` and model deployment for **Microsoft Foundry** project.
Di agent code and tools dey run for your application or notebook kernel; to call
`as_agent()` no dey create Foundry agent wey dem save. Some lessons call Azure
OpenAI directly through di Responses API, while Lesson 17 dey run locally with
Foundry Local. Follow di prerequisites for each lesson and di [Course Setup](./00-course-setup/README.md).

For Foundry, sign in with `az login` for di same environment as your Jupyter
kernel. Personal Microsoft account wey get Azure subscription dey supported;
you no need work or school account or new tenant. Di Foundry project
must dey inside di tenant and subscription wey dem select, and di user wey don sign in need
di **Foundry User** role (wey dem bin dey call **Azure AI User**) or similar data-plane
permissions for di project. Course Setup explain how to select tenant, optional
`AZURE_TENANT_ID`, how to assign role, and how to verify setup.

Di course lock its core SDK dependencies for [`requirements.txt`](../../requirements.txt).
Some lessons get their own prerequisites. For example, Lesson 11 workflow
show collaboration wey happen inside one process, and e no need A2A SDK; install
di separate [optional A2A requirements](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
only when you dey connect to remote A2A agent.

Choose provider based on di lesson and your environment:

- **Microsoft Foundry** — di main cloud way for agent-framework notebooks.
- **Azure OpenAI** — some samples dey use am directly; e get endpoint and deployment
  settings wey different from Foundry project settings.
- **Foundry Local** — e dey run models for your device through OpenAI-compatible API,
  without cloud project. See [Course Setup](./00-course-setup/README.md).
- **MiniMax** — optional OpenAI-compatible provider for selected samples.

Di course samples no dey use GitHub Models again, because dem retire am for July 2026 and
e no support Responses API. Old release notes fit still mention
di migration.

To compare **Foundry prompt agents**, **hosted agents**, and optional
**Microsoft Copilot harness** runtime, start with [Lesson 02 overview of agent
types](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Di harness na runtime choice for prompt agent, e no be separate agent type;
e still dey preview and dem no recommend am for production workloads.

## Choose Your Learning Path

You fit take di full course in order, or jump to path based on wetin you wan
build.

| If your goal na to... | Start with | Then study |
|-----------------------|------------|------------|
| Understand wetin agents be | 01, 02, 03 | 04, 05, 06 |
| Build agent wey dey use tools | 04 | 05, 07, 14 |
| Build agent wey use RAG | 05 | 04, 06, 12 |
| Design workflows wey get many steps | 07 | 08, 09, 14 |
| Understand multi-agent systems | 08 | 07, 09, 11 |
| Prepare agents for production | 06, 10 | 12, 13, 16, 18 |
| Deploy and scale agents on Foundry | 10, 16 | 06, 13, 18 |
| Build local / offline-first agents | 17 | 04, 05, 11 |
| Explore protocols and browser automation | 11, 15 | 10, 18 |

Tip: if you new to agents, no skip Lessons 01-06. Dem go give you di
vocabulary wey you go need for di rest of di course.

## Guide for Each Lesson

| Lesson | Wetin you go learn | Try dis after di lesson |
|--------|----------------|---------------------------|
| [01 - Intro to AI Agents](./01-intro-to-ai-agents/README.md) | Wetin make agent different from basic chatbot. | Explain your demo idea as agent, no be just chat app. |
| [02 - Agentic Frameworks](./02-explore-agentic-frameworks/README.md) | How frameworks dey help with models, tools, state, workflows, and di differences between Microsoft agent types. | Choose whether your demo need agent wey dey run inside one process, saved prompt agent, preview harness runtime, or hosted agent. |
| [03 - Agentic Design Patterns](./03-agentic-design-patterns/README.md) | Common patterns for designing how agents dey behave. | Sketch di user's journey before you write code. |
| [04 - Tool Use](./04-tool-use/README.md) | How agents dey call tools to get data or take action. | Define one tool wey your demo agent go need. |
| [05 - Agentic RAG](./05-agentic-rag/README.md) | How retrieval dey ground agent answers inside documents or data. | Decide which knowledge source your demo suppose search. |
| [06 - Trustworthy Agents](./06-building-trustworthy-agents/README.md) | How to add guardrails, oversight, and safer behavior. | Add one rule for when di agent suppose ask di user first. |
| [07 - Planning Design](./07-planning-design/README.md) | How agents dey break big goals into smaller steps. | Write three-step plan for your demo request. |
| [08 - Multi-Agent Design](./08-multi-agent/README.md) | How sequential dependencies and concurrent fan-out/fan-in workflows dey coordinate agents wey get special roles. | Decide whether agents fit work independently or whether one must receive wetin another produce. |
| [09 - Metacognition](./09-metacognition/README.md) | How agents fit review and improve their own output. | Add final self-check before di agent respond. |
| [10 - AI Agents in Production](./10-ai-agents-production/README.md) | Wetin change when agent move from demo to production. | List wetin you go monitor: quality, cost, latency, failures. |
| [11 - Agentic Protocols](./11-agentic-protocols/README.md) | How MCP, A2A, and NLWeb dey connect agents to tools, data, and other agents. Di MCP examples dey use current 2.x Python SDK; di notebook workflow dey happen inside one process, and remote A2A dependencies na optional. | Identify where standard protocol fit make integration easier, and know di difference between local collaboration and remote A2A communication. |
| [12 - Context Engineering](./12-context-engineering/README.md) | How to select, trim, isolate, and manage context. | Decide wetin belong inside prompt and wetin suppose stay outside. |
| [13 - Agent Memory](./13-agent-memory/README.md) | How agents fit save useful information across interactions. | Choose one safe preference wey your demo fit remember. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Framework-specific building blocks for agents and workflows, plus how to host LangChain/LangGraph agents on Microsoft Foundry. | Connect your demo steps to framework concepts. |
| [15 - Computer Use Agents](./15-browser-use/README.md) | How agents fit interact with browser or UI surfaces, including real-world examples like Microsoft Project Opal. | Pick one browser task wey still suppose need user confirmation. |
| [16 - Deploying Scalable Agents](./16-deploying-scalable-agents/README.md) | How to take agent from prototype to scalable, observable production deployment on Microsoft Foundry (hosted agents, model routing, caching, evaluation gates, smoke tests). | List di production concerns wey your demo still need: hosting, routing, cost, evaluation. |
| [17 - Creating Local AI Agents](./17-creating-local-ai-agents/README.md) | How to build local-first agents wey dey run completely for your machine with Foundry Local and Qwen (local tools, local RAG, local MCP). | Decide which parts of your demo suppose remain private and run locally. |
| [18 - Securing AI Agents](./18-securing-ai-agents/README.md) | How to make agent actions easier to audit and show if anybody tamper with them. | Decide which actions for your demo suppose get logs or receipts. |

## How to Check Deployed Agents with Smoke Tests

When you deploy agent (Lesson 16), **smoke test** na di cheapest first
check to confirm say di deployment dey actually answer. Dis repo get ready-to-run
catalogs under [tests/](./tests/README.md) for agents you fit deploy in Lessons
01, 04, 05, and 16, connected to di
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Run dem from **Actions** tab after you deploy di lesson's agent.
Smoke tests na di first gate — offline and online evaluation (Lessons 10 and 16)
go tell you how *good* di agent be.

## Key Ideas in Simple Language

### Tools

Tool na something wey agent fit call to do work outside di model. Good tool
get clear name, one specific job, typed inputs, predictable output, and safe way
to fail.

For di course helper demo, tool fit be:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG and Knowledge

RAG dey help agent answer based on source material instead of guess. For dis
course, di source material fit be lesson READMEs, code samples, or external
resources wey lessons link to.

Use RAG when di answer suppose dey based on documents, data, or current
project files.

### Planning

Planning dey useful when request get more than one step. Make plans short and
clear enough for developer or user to check.

For di demo, plan fit be:

1. Find lessons wey relate to tool use.
2. Summarize di lessons wey relate pass.
3. Recommend one practice task.

### Context

Context na wetin di model dey see right now. If context too small, di agent fit
miss important details. If context too plenty, di agent fit slow down, cost more,
or confuse more easily.

Good context engineering mean choosing di correct information for di next model
call.

### Memory

Memory na information wey dem save for later. No save everything. Save information
only when e useful, safe, and easy to update or delete.

For example, e fit help to remember say "di learner prefer Python examples".
To remember sensitive personal data usually no good.

### Evaluation and Observability

Evaluation dey ask: agent do the correct thing?

Observability dey ask: we fit see how e happen?

For agents wey dey production, keep track of model calls, tool calls, retrieved context,
how long e take, cost, failures, and feedback from users.

### Trust and Security

Agents wey people fit trust need pass one helpful prompt. Use tools wey get only the access dem need,
human approval for actions wey fit get big impact, hide sensitive data where e need, and logs or
receipts for actions wey people must audit.

## One 15-Minute Review Routine

Use this routine after each lesson:

1. **Summarize the lesson with one sentence.**
2. **Name the new thing wey the agent fit do.** For example: use tools, retrieve information,
   plan, use memory, observability, or security.
3. **Add am to the course helper demo.** Wetin go change for the demo now?
4. **Find the risk.** Wetin fit go wrong if person misuse this ability?
5. **Write one test question.** How you go check say the agent dey behave well?

## Quick Self-Check

Before you continue, try answer these questions:

1. Wetin agent fit do wey normal chatbot no fit do by itself?
2. Which tool your agent go need first, and why?
3. Which source of knowledge suppose support the agent answer?
4. Which context suppose dey inside the next model call?
5. Wetin the agent suppose remember, and wetin e suppose avoid to store?
6. When the agent suppose ask human for approval?
7. Which logs, traces, or receipts go help you debug or audit the agent later?

## Capstone Exercise Wey We Suggest

When the course finish, build one small agent wey go help learner find im way for this
repository.

Minimum version:

- Collect one topic from the user.
- Find the lessons wey relate pass.
- Summarize wetin the person suppose read first.
- Suggest one practical task wey person fit try by hand.
- Show which lesson files or links e use.

Stretch version:

- Remember the learner programming language wey e prefer.
- Use one simple plan before e answer.
- Add one self-check step before the final response.
- Record tool calls and sources wey e retrieve.
- Ask for confirmation before opening browser or doing UI automation tasks.

This go give you one small but realistic way to practice tools, RAG, planning,
context, memory, observability, and trust inside one project.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->