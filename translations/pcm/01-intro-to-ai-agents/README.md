[![Introduction to AI Agents](../../../translated_images/pcm/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Click di image wey dey top make you watch di video for dis lesson)_

# Introduction to AI Agents and Agent Use Cases

Welcome to di **AI Agents for Beginners** course! Dis course go give you di basic knowledge — plus real code wey dey work — to start to build AI Agents from scratch.

Come greet us for di <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — e full of people wey dey learn and people wey dey build AI, wey go glad to answer your questions.

Before we start to build, make we make sure say we really understand wetin AI Agent *be* and when e make sense to use am.

---

## Introduction

Dis lesson go cover:

- Wetin AI Agents be, and di different types wey dey
- Wetin kind tasks AI Agents fit do pass
- Di main building blocks wey you go use when you dey design Agentic solution

## Learning Goals

By di time you finish dis lesson, you suppose fit:

- Explain wetin AI Agent be and how e different from normal AI solution
- Know when to use AI Agent (and when not to use am)
- Draw basic design for Agentic solution to solve real-world problem

---

## Defining AI Agents and Types of AI Agents

### Wetin be AI Agents?

Na so you fit understand am well:

> **AI Agents na systems wey make Large Language Models (LLMs) fit *do things* — dem give dem tools and knowledge to act for di world, no be only to answer prompts.**

Make we explain am small:

- **System** — AI Agent no be just one thing. Na different parts wey dey work together. For di center of every agent, three parts dey:
  - **Environment** — Di place wey di agent dey work. For travel booking agent, na di booking platform itself.
  - **Sensors** — How di agent dey read di current state of its environment. Our travel agent fit check hotel availability or flight prices.
  - **Actuators** — How di agent dey take action. Di travel agent fit book room, send confirmation, or cancel reservation.

![Wetin Be AI Agents?](../../../translated_images/pcm/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Agents dey before LLMs, but na LLMs make modern agents strong reach. Dem fit understand normal language, reason about context, and turn user request wey no clear into real plan of action.

- **Perform Actions** — If agent system no dey, LLM go just generate text. Inside agent system, LLM fit actually *carry out* steps — search database, call API, send message.

- **Access to Tools** — Di tools wey agent fit use depend on (1) di environment wey e dey run inside and (2) wetin di developer choose to give am. Travel agent fit search for flights but e no fit edit customer records — na wetin you connect am to fit decide.

- **Memory + Knowledge** — Agents fit get short-term memory (di current conversation) and long-term memory (customer database, past interactions). Di travel agent fit "remember" say you prefer window seats.

---

### Di Different Types of AI Agents

No be every agent dem build the same way. Na breakdown of di main types be dis, using travel booking agent as our example:

| **Agent Type** | **Wetin E Dey Do** | **Travel Agent Example** |
|---|---|---|
| **Simple Reflex Agents** | E dey follow rules wey dem hard-code — no memory, no planning. | E see complaint email → e forward am go customer service. Na so. |
| **Model-Based Reflex Agents** | E dey keep internal model of di world and update am as things change. | E dey track old flight prices and flag routes wey suddenly cost plenty. |
| **Goal-Based Agents** | E get goal and e dey figure out how to reach am one step after another. | E book complete trip (flights, car, hotel) from where you dey now so you fit reach where you dey go. |
| **Utility-Based Agents** | E no just find *any* solution — e find di *best* one by weighing di different tradeoffs. | E balance cost and convenience to find di trip wey match your preferences pass. |
| **Learning Agents** | E dey improve as time dey go by learning from feedback. | E dey adjust future booking recommendations based on survey results after trip. |
| **Hierarchical Agents** | High-level agent dey break work into small tasks and give dem to lower-level agents. | Dem fit break "cancel trip" request into: cancel flight, cancel hotel, cancel car rental — each one na sub-agent go handle am. |
| **Multi-Agent Systems (MAS)** | Different independent agents dey work together (or compete). | Cooperation: different agents dey handle hotels, flights, and entertainment. Competition: different agents dey compete to fill hotel rooms with di best price. |

Microsoft platforms still classify agents based on who dey run di orchestration — di logic wey decide wetin step go happen next. Dis platform choices different from di types above wey depend on behavior: your travel assistant fit use Microsoft's orchestration or your own code. Compare di options for [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## When to Use AI Agents

Even if you *fit* use AI Agent, e no mean say you *suppose* use am every time. Na the situations wey agents dey really shine:

![When to Use AI Agents?](../../../translated_images/pcm/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Open-Ended Problems** — When person no fit program di steps to solve problem from before. You need LLM to figure out di way as e dey go.
- **Multi-Step Processes** — Tasks wey need tools across different turns, no be just one lookup or generation.
- **Improvement Over Time** — When you want di system to get smarter based on user feedback or signs from di environment.

We go explain more about when (and when *not*) to use AI Agents for di **Building Trustworthy AI Agents** lesson later for di course.

---

## Basics of Agentic Solutions

### Agent Development

Di first thing wey you go do when you dey build agent na to define *wetin e fit do* — its tools, actions, and behaviors.

For dis course, we dey use **Microsoft Foundry Agent Service** as our main platform. E support:

- Models from providers like OpenAI, Mistral, and Meta (Llama)
- Licensed data from providers like Tripadvisor
- Standardized OpenAPI 3.0 tool definitions

### Agentic Patterns

You dey communicate with LLMs through prompts. For agents, you no fit always write every prompt by hand — di agent need to take action across plenty steps. Na there **Agentic Patterns** come in. Dem na strategies wey you fit use again for prompting and orchestrating LLMs in a way wey fit scale and dey reliable.

Dis course dey follow di common and useful agentic patterns pass.

### Agentic Frameworks

Agentic Frameworks dey give developers ready-made templates, tools, and infrastructure to build agents. Dem make am easier to:

- Connect tools and capabilities
- See wetin di agent dey do (and debug am if e go wrong)
- Work together across different agents

For dis course, we focus on **Microsoft Agent Framework (MAF)** to build agents wey ready for production.

---

## Code Samples

Before you run di Python notebook, complete di [course setup and sign-in checks](../00-course-setup/README.md#verify-your-setup). Personal Microsoft account wey fit access di Foundry project dey okay.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## You Get Questions?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours, and make di community answer your AI Agent questions.


---

## Smoke-Test Dis Agent (Optional)

Once you learn how to deploy agents for [Lesson 16](../16-deploying-scalable-agents/README.md), you fit add quick health check after deployment for dis lesson `TravelAgent` with di ready-made catalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). See [`tests/README.md`](../tests/README.md) to learn how to run am.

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