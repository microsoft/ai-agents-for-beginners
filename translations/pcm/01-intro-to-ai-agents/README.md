[![Intro to AI Agents](../../../translated_images/pcm/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik di image wey dey up to watch di video for dis lesson)_

# Introduction to AI Agents and Agent Use Cases

Welcome to di **AI Agents for Beginners** course! Dis course go give you di foundation knowledge — plus real working code — to start build AI Agents from scratch.

Come greet us for <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — e full of learners and AI builders wey go happy to answer your questions.

Before we start build, make we sure say we actually sabi wetin AI Agent *be* and wen e make sense to use one.

---

## Introduction

Dis lesson dey cover:

- Wetin AI Agents be, plus di different kind wey dey
- Which kind task AI Agents sabi do well
- Di main parts you go use when you dey design Agentic solution

## Learning Goals

By di end of dis lesson, you go fit:

- Talk wetin AI Agent be and how e different from normal AI solution
- Know wen to use AI Agent (and wen no to)
- Plan basic Agentic solution design for real-world problem

---

## Defining AI Agents and Types of AI Agents

### Wetin be AI Agents?

Dis na simple way to think am:

> **AI Agents na systems wey let Large Language Models (LLMs) really *do things* — by giving dem tools and knowledge to act for di world, no be just respond to prompt.**

Make we break am small:

- **System** — AI Agent no be just one thing. Na collection of parts wey dey work together. For inside, every agent get three parts:
  - **Environment** — Na di place wey di agent dey work. For travel booking agent, na di booking platform itself.
  - **Sensors** — How di agent dey check di current state of e environment. Our travel agent fit check hotel availability or flight prices.
  - **Actuators** — How di agent dey take action. Di travel agent fit book room, send confirmation, or cancel reservation.

![Wetn Be AI Agents?](../../../translated_images/pcm/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Agents dey before LLMs, but na LLMs make modern agents too powerful. Dem fit understand natural language, reason about context, and turn vague user request into clear plan of action.

- **Perform Actions** — Without agent system, LLM just dey generate text. For inside agent system, LLM fit really *execute* step — search database, call API, send message.

- **Access to Tools** — Wetin tools di agent fit use depend on (1) environment wey e dey run for and (2) wetin developer choose to give am. Travel agent fit search flights but e no fit edit customer records — na wetin you connect.

- **Memory + Knowledge** — Agents fit get short-term memory (di current conversation) and long-term memory (customer database, past interactions). Di travel agent fit "remember" say you like window seats.

---

### Di Different Types of AI Agents

No be all agents dey build the same way. See breakdown of di main types, use travel booking agent as example:

| **Agent Type** | **Wetin E Dey Do** | **Travel Agent Example** |
|---|---|---|
| **Simple Reflex Agents** | Follow hard-coded rules — no memory, no planning. | See complaint email → forward am to customer service. Na only dat. |
| **Model-Based Reflex Agents** | Get internal model of world and update am as thing change. | Track historical flight prices and flag routes wey price dey high suddenly. |
| **Goal-Based Agents** | Get goal and dey find step by step how to reach am. | Book full trip (flights, car, hotel) from your current location to your destination. |
| **Utility-Based Agents** | No just find *one* solution — find di *best* one by weighing tradeoffs. | Balance cost vs convenience to find trip wey score highest for your preference. |
| **Learning Agents** | Dey improve overtime by learning from feedback. | Adjust future booking recommendations based on post-trip survey results. |
| **Hierarchical Agents** | High-level agent break work into smaller tasks and give am to lower agents. | "Cancel trip" request split into: cancel flight, cancel hotel, cancel car rental — each one handled by sub-agent. |
| **Multi-Agent Systems (MAS)** | Multiple independent agents dey work together (or dey compete). | Cooperative: separate agents handle hotels, flights, and entertainment. Competitive: multiple agents dey compete to fill hotel rooms at best price. |

Microsoft platforms also dey classify agents by who dey run di orchestration — di logic wey dey decide which step go follow. These platform choices different from di behavior-based types above: your travel assistant fit use Microsoft orchestration or your own code. Compare di options for [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## When to Use AI Agents

Just because you *fit* use AI Agent no mean say you go *always* use am. Here be di situations wey agents shine well:

![When to use AI Agents?](../../../translated_images/pcm/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Open-Ended Problems** — When di steps to solve problem no fit pre-program. You need LLM to discover di path for itself.
- **Multi-Step Processes** — Tasks wey need use tools for many steps, no be just one lookup or generation.
- **Improvement Over Time** — When you want system to dey smarter based on user feedback or environment signals.

We go talk more about wen (and when *no*) to use AI Agents for **Building Trustworthy AI Agents** lesson later for dis course.

---

## Basics of Agentic Solutions

### Agent Development

Di first thing you do when you dey build agent be to define *wetin e fit do* — e tools, actions, and behaviors.

For dis course, we dey use **Microsoft Foundry Agent Service** as main platform. E dey support:

- Models from providers like OpenAI, Mistral, and Meta (Llama)
- Licensed data from providers like Tripadvisor
- Standardized OpenAPI 3.0 tool definitions

### Agentic Patterns

You dey communicate with LLMs through prompts. For agents, you no fit always craft every prompt manually — di agent need to take action across many steps. Na there **Agentic Patterns** come. Dem be reusable strategies for prompting and managing LLMs in way wey fit scale and wey reliable.

Dis course dey structured around di most common and useful agentic patterns.

### Agentic Frameworks

Agentic Frameworks dey give developers ready-made templates, tools, and infrastructure to build agents. Dem make am easier to:

- Connect tools and capabilities
- Observe wetin agent dey do (plus debug if e waka wrong)
- Collaborate across many agents

For dis course, we dey focus on **Microsoft Agent Framework (MAF)** to build production-ready agents.

---

## Code Samples

Ready to see am for action? Here be di code samples for dis lesson:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Got Questions?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to connect with other learners, attend office hours, and get your AI Agent questions answered by di community.


---

## Smoke-Testing This Agent (Optional)

Once you don learn how to deploy agents for [Lesson 16](../16-deploying-scalable-agents/README.md), you fit add fast health check after deployment for dis lesson's `TravelAgent` with di ready-made catalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). See [`tests/README.md`](../tests/README.md) to sabi how to run am.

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