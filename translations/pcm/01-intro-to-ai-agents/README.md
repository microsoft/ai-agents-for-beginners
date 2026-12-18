[![Introduction to AI Agents](../../../translated_images/pcm/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Click di image wey dey top to watch di video for dis lesson)_

# Introduction to AI Agents and Agent Use Cases

Welcome to di **AI Agents for Beginners** course! Dis course go give you di basic knowledge — and real working code — to start building AI Agents from scratch.

Come greet us for di <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — e full of learners and AI builders wey go glad to answer your questions.

Before we start building, make we make sure say we really understand wetin AI Agent *be* and when e make sense to use one.

---

## Introduction

Dis lesson go cover:

- Wetin AI Agents be, and di different types wey dey
- Di kinds of tasks wey AI Agents fit handle pass
- Di main building blocks wey you go use wen you dey design Agentic solution

## Learning Goals

By di time dis lesson finish, you suppose fit:

- Explain wetin AI Agent be and how e different from ordinary AI solution
- Know when to use AI Agent (and when make you no use am)
- Sketch basic Agentic solution design for real-world problem

---

## Defining AI Agents and Types of AI Agents

### Wetin AI Agents be?

Na so you fit think about am simply:

> **AI Agents na systems wey make Large Language Models (LLMs) really *do things* — by giving dem tools and knowledge to act for di real world, no be just to reply prompts.**

Make we explain am small:

- **System** — AI Agent no be just one thing. Na collection of parts wey dey work together. For di center of every agent, three parts dey:
  - **Environment** — Di space wey di agent dey work inside. For travel booking agent, na di booking platform itself.
  - **Sensors** — How di agent dey read di current state of its environment. Our travel agent fit check hotel availability or flight prices.
  - **Actuators** — How di agent dey take action. Di travel agent fit book room, send confirmation, or cancel reservation.

![Wetin AI Agents Be?](../../../translated_images/pcm/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Agents don dey before LLMs, but na LLMs make modern agents powerful well-well. Dem fit understand natural language, reason about context, and turn vague user request into clear plan of action.

- **Perform Actions** — Without agent system, LLM just dey generate text. Inside agent system, LLM fit really *execute* steps — search database, call API, send message.

- **Access to Tools** — Di tools wey agent fit use depend on (1) di environment wey e dey run inside and (2) wetin di developer choose to give am. Travel agent fit search flights but e no fit edit customer records — na wetin you connect am to fit do.

- **Memory + Knowledge** — Agents fit get short-term memory (di current conversation) and long-term memory (customer database, past interactions). Di travel agent fit “remember” say you prefer window seats.

---

### Di Different Types of AI Agents

No be all agents dem build the same way. Na so di main types be, using travel booking agent as di example throughout:

| **Agent Type** | **Wetin E Dey Do** | **Travel Agent Example** |
|---|---|---|
| **Simple Reflex Agents** | E dey follow rules wey dem hard-code — no memory, no planning. | E see complaint email → e forward am go customer service. Na so e be. |
| **Model-Based Reflex Agents** | E dey keep internal model of di world and update am as things dey change. | E dey track old flight prices and flag routes wey suddenly cost pass before. |
| **Goal-Based Agents** | E get goal for mind and figure out how to reach am step by step. | E book full trip (flights, car, hotel) starting from where you dey now so e fit carry you reach where you dey go. |
| **Utility-Based Agents** | E no just find *one* solution — e find di *best* one by weighing di tradeoffs. | E balance cost and convenience to find di trip wey score highest for your preferences. |
| **Learning Agents** | E dey improve as time dey go by learning from feedback. | E dey adjust future booking recommendations based on results from survey after di trip. |
| **Hierarchical Agents** | High-level agent dey break work into smaller tasks and give dem to lower-level agents. | Dem dey split “cancel trip” request into: cancel flight, cancel hotel, cancel car rental — each one handled by sub-agent. |
| **Multi-Agent Systems (MAS)** | Several independent agents wey dey work together (or compete). | Cooperative: different agents handle hotels, flights, and entertainment. Competitive: several agents compete to fill hotel rooms at di best price. |

Microsoft platforms dey also classify agents based on who dey run di orchestration — di logic wey decide which step go happen next. These platform choices no depend on di behavior-based types above: your travel assistant fit use Microsoft orchestration or your own code. Compare di options for [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## When to Use AI Agents

Just because you *fit* use AI Agent no mean say you always *suppose*. Here na di situations wey agents really shine:

![When to use AI Agents?](../../../translated_images/pcm/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Open-Ended Problems** — When dem no fit program di steps to solve problem beforehand. You need LLM to figure out di way by itself as e dey go.
- **Multi-Step Processes** — Tasks wey need tools across several turns, no be just one lookup or generation.
- **Improvement Over Time** — When you want di system to become smarter based on user feedback or signals from di environment.

We go explain more about when (and when *not*) to use AI Agents for di **Building Trustworthy AI Agents** lesson later for di course.

---

## Basics of Agentic Solutions

### Agent Development

Di first thing wey you go do wen you dey build agent na to define *wetin e fit do* — its tools, actions, and behaviors.

For dis course, we dey use di **Microsoft Foundry Agent Service** as our main platform. E support:

- Models from providers like OpenAI, Mistral, and Meta (Llama)
- Licensed data from providers like Tripadvisor
- Standardized OpenAPI 3.0 tool definitions

### Agentic Patterns

You dey communicate with LLMs through prompts. With agents, you no fit always write every prompt by hand — di agent need to take action across plenty steps. Na there **Agentic Patterns** come in. Dem na strategies wey you fit reuse to prompt and orchestrate LLMs in way wey fit scale better and dey reliable.

Dis course dey follow di most common and useful agentic patterns.

### Agentic Frameworks

Agentic Frameworks give developers ready-made templates, tools, and infrastructure to build agents. Dem make am easier to:

- Connect tools and capabilities
- See wetin di agent dey do (and debug am when e get problem)
- Work together across multiple agents

For dis course, we go focus on di **Microsoft Agent Framework (MAF)** to build agents wey ready for production.

---

## Code Samples

Before you run di Python notebook, complete di [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup). Personal Microsoft account wey fit access di Foundry project dey enough.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## You Get Questions?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to connect with other learners, join office hours, and make di community answer your AI Agent questions.


---

## Smoke-Testing Dis Agent (Optional)

Once you learn how to deploy agents for [Lesson 16](../16-deploying-scalable-agents/README.md), you fit add quick health check after deployment for dis lesson `TravelAgent` with di ready-made catalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). See [`tests/README.md`](../tests/README.md) how to run am.

---

## Previous Lesson

[Course Setup](../00-course-setup/README.md)

## Next Lesson

[Exploring Agentic Frameworks](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->