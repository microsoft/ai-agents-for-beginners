[![Multi-Agent Design](../../../translated_images/pcm/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik di image wey dey up to watch video of dis lesson)_

# Multi-agent design patterns

As soon as you start to work on project wey get plenty agents, you go need to think about di multi-agent design pattern. But e fit no clear straightaway when to switch to multi-agents and wetin di benefits be.

## Introduction

Di [multi-agent notebook](./code_samples/08-python-agent-framework.ipynb) dey use one Foundry deployment for all di agents. Complete di [course setup](../00-course-setup/README.md#verify-your-setup); you no need Bing connection for dis notebook.

For dis lesson, we wan answer di questions wey follow:

- Wetin be di situations wey multi-agents fit work for?
- Wetin be di advantages of using multi-agents instead of one agent wey dey do plenty tasks?
- Wetin be di building blocks for implementing di multi-agent design pattern?
- How we go fit see how di different agents dey interact with each other?

## Learning Goals

After dis lesson, you suppose fit:

- Identify situations wey multi-agents fit work for
- Recognize di advantages of using multi-agents instead of one agent.
- Understand di building blocks for implementing di multi-agent design pattern.

Wetin be di bigger picture?

*Multi-agents na design pattern wey allow plenty agents to work together to achieve one common goal*.

Dem dey use dis pattern plenty for different fields, including robotics, autonomous systems, and distributed computing.

## Situations Wey Multi-Agents Fit Work For

So wetin be di situations wey multi-agents fit work well for? Plenty situations fit benefit from using multiple agents, especially for di cases wey follow:

- **Big workloads**: You fit divide big workloads into smaller tasks and give dem to different agents, so dem fit process dem at di same time and finish faster. One example na big data processing task.
- **Complex tasks**: Like big workloads, you fit break complex tasks into smaller subtasks and give dem to different agents, wey each go specialize for one part of di task. One good example na autonomous vehicles, where different agents dey manage navigation, obstacle detection, and communication with other vehicles.
- **Different expertise**: Different agents fit get different areas of expertise, so dem fit handle different parts of one task better pass one agent alone. Healthcare na one good example: agents fit manage diagnosis, treatment plans, and patient monitoring.

## Advantages of Using Multi-Agents Instead of One Agent

One-agent system fit work well for simple tasks, but for more complex tasks, using plenty agents fit get several advantages:

- **Specialization**: Each agent fit specialize for one particular task. If one agent no specialize, e mean say you get agent wey fit do everything, but e fit confuse about wetin to do when e face complex task. For example, e fit end up doing task wey no suit am pass others.
- **Scalability**: E dey easier to scale systems by adding more agents instead of overloading one agent.
- **Fault Tolerance**: If one agent fail, di others fit continue to work, wey go help make di system reliable.

Make we use example: we wan book trip for one user. One-agent system go need handle every part of di trip booking process, from finding flights to booking hotels and rental cars. To do dis with one agent, di agent go need tools to handle all dis tasks. Dis fit lead to complex, monolithic system wey hard to maintain and scale. But multi-agent system fit get different agents wey specialize for finding flights, booking hotels, and rental cars. Dis go make di system more modular, easier to maintain, and easier to scale.

Compare am with travel bureau wey one family dey run, versus travel bureau wey dey run as franchise. For di family-run shop, one agent go handle every part of di trip booking process, but for di franchise, different agents go handle different parts of di process.

## Building Blocks for Implementing di Multi-Agent Design Pattern

Before you fit implement di multi-agent design pattern, you need to understand di building blocks wey make up di pattern.

Make we make dis more clear by looking again at di example of booking trip for one user. For dis case, di building blocks go include:

- **Agent Communication**: Agents wey dey find flights, book hotels, and book rental cars need to communicate and share information about wetin di user prefer and di limits wey dem get. You need to decide di protocols and methods for dis communication. For example, di agent wey dey find flights need to communicate with di agent wey dey book hotels, to make sure say di hotel dey booked for di same dates as di flight. Dis mean say di agents need to share information about di user's travel dates, so you need to decide *which agents go share information and how dem go share am*.
- **Coordination Mechanisms**: Agents need to coordinate wetin dem dey do, to make sure say dem meet wetin di user prefer and di limits wey dem get. One thing wey user fit prefer na hotel wey dey near airport, while one limit fit be say dem fit rent cars only for airport. Dis mean say di agent wey dey book hotels need to coordinate with di agent wey dey book rental cars, to make sure say dem meet wetin di user prefer and di limits wey dem get. So you need to decide *how di agents go coordinate wetin dem dey do*.
- **Agent Architecture**: Agents need to get internal structure wey go help dem make decisions and learn from how dem interact with di user. Dis mean say di agent wey dey find flights need internal structure wey go help am decide which flights to recommend to di user. So you need to decide *how di agents go make decisions and learn from how dem interact with di user*. One example of how agent fit learn and improve na di agent wey dey find flights fit use machine learning model to recommend flights to di user based on wetin dem prefer before.
- **Visibility into Multi-Agent Interactions**: You need to fit see how di different agents dey interact with each other. Dis mean say you need tools and techniques to track wetin agents dey do and how dem dey interact. You fit use logging and monitoring tools, visualization tools, and performance metrics for dis.
- **Multi-Agent Patterns**: Different patterns dey for implementing multi-agent systems, such as centralized, decentralized, and hybrid architectures. You need to decide which pattern fit your use case pass.
- **Human in the loop**: For most cases, human go dey part of di process, and you need to tell di agents when dem suppose ask human for help. For example, user fit ask for particular hotel or flight wey di agents no recommend, or ask make dem confirm before dem book flight or hotel.

## Visibility into Multi-Agent Interactions

E important make you fit see how di different agents dey interact with each other. Dis visibility dey important for debugging, optimizing, and making sure say di whole system dey work well. To do dis, you need tools and techniques to track wetin agents dey do and how dem dey interact. You fit use logging and monitoring tools, visualization tools, and performance metrics for dis.

For example, when person dey book trip, you fit get dashboard wey show di status of each agent, wetin di user prefer and di limits wey dem get, and how di agents dey interact. Di dashboard fit show di user's travel dates, di flights wey di flight agent recommend, di hotels wey di hotel agent recommend, and di rental cars wey di rental car agent recommend. Dis go show you clearly how di agents dey interact and whether dem dey meet wetin di user prefer and di limits wey dem get.

Make we look each of dis things more closely.

- **Logging and Monitoring Tools**: You go want make system dey log every action wey agent take. One log entry fit store information about di agent wey take di action, di action wey e take, when e take am, and di result. You fit use dis information for debugging, optimizing, and other things.

- **Visualization Tools**: Visualization tools fit help you see how agents dey interact in more easy-to-understand way. For example, you fit use graph wey show how information dey move between agents. Dis fit help you find bottlenecks, things wey no dey work well, and other problems for di system.

- **Performance Metrics**: Performance metrics fit help you track how well di multi-agent system dey work. For example, you fit track how long e take to finish task, how many tasks dem finish within one unit of time, and how accurate di agents' recommendations be. Dis information fit help you find areas wey need improvement and make di system work better.

## Multi-Agent Patterns

Make we look some clear patterns we fit use to create multi-agent apps. Here be some interesting patterns wey worth considering:

### Group chat

Dis pattern dey useful when you wan create group chat app where plenty agents fit communicate with each other. Common ways to use dis pattern include team collaboration, customer support, and social networking.

For dis pattern, each agent dey represent one user for di group chat, and dem dey exchange messages between agents through messaging protocol. Di agents fit send messages to di group chat, receive messages from am, and reply to messages from other agents.

You fit implement dis pattern with centralized architecture, where all messages dey pass through one central server, or decentralized architecture, where dem dey exchange messages directly.

![Group chat](../../../translated_images/pcm/multi-agent-group-chat.ec10f4cde556babd.webp)

### Hand-off

Dis pattern dey useful when you wan create app where plenty agents fit pass tasks to each other.

Common ways to use dis pattern include customer support, task management, and workflow automation.

For dis pattern, each agent dey represent one task or one step for workflow, and agents fit pass tasks to other agents based on rules wey dem set before.

![Hand off](../../../translated_images/pcm/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Collaborative filtering

Dis pattern dey useful when you wan create app where plenty agents fit work together to make recommendations to users.

You fit want plenty agents to work together because each agent fit get different expertise and contribute to di recommendation process in different ways.

Make we use example where user wan get recommendation about di best stock to buy for stock market.

- **Industry expert**:. One agent fit be expert for particular industry.
- **Technical analysis**: Another agent fit be expert for technical analysis.
- **Fundamental analysis**: And another agent fit be expert for fundamental analysis. By working together, these agents fit give di user more complete recommendation.

![Recommendation](../../../translated_images/pcm/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: Refund process

Think about situation where customer dey try to get refund for product. Plenty agents fit take part for di process, but make we divide dem into agents wey dey for dis process alone and general agents wey fit work for other processes too.

**Agents wey dey for refund process alone**:

Some agents wey fit take part for refund process na these:

- **Customer agent**: Dis agent dey represent di customer and dey responsible for starting di refund process.
- **Seller agent**: Dis agent dey represent di seller and dey responsible for processing di refund.
- **Payment agent**: Dis agent dey represent di payment process and dey responsible for refunding di customer's payment.
- **Resolution agent**: Dis agent dey represent di resolution process and dey responsible for solving any problems wey come up during di refund process.
- **Compliance agent**: Dis agent dey represent di compliance process and dey responsible for making sure say di refund process follow regulations and policies.

**General agents**:

Other parts of your business fit use these agents.

- **Shipping agent**: Dis agent dey represent di shipping process and dey responsible for sending di product back to di seller. You fit use dis agent for refund process and for general shipping of product wey person buy, for example.
- **Feedback agent**: Dis agent dey represent di feedback process and dey responsible for collecting feedback from di customer. Customer fit give feedback anytime, no be only during refund process.
- **Escalation agent**: Dis agent dey represent di escalation process and dey responsible for sending problems to higher level of support. You fit use dis kind agent for any process wey you need to escalate problem.
- **Notification agent**: Dis agent dey represent di notification process and dey responsible for sending notifications to di customer at different stages of di refund process.
- **Analytics agent**: Dis agent dey represent di analytics process and dey responsible for analyzing data wey relate to di refund process.
- **Audit agent**: Dis agent dey represent di audit process and dey responsible for auditing di refund process to make sure say dem dey carry am out correctly.
- **Reporting agent**: Dis agent dey represent di reporting process and dey responsible for creating reports about di refund process.
- **Knowledge agent**: Dis agent dey represent di knowledge process and dey responsible for keeping knowledge base of information wey relate to di refund process. Dis agent fit sabi about refunds and other parts of your business too.
- **Security agent**: Dis agent dey represent di security process and dey responsible for making sure say di refund process dey secure.
- **Quality agent**: Dis agent dey represent di quality process and dey responsible for making sure say di refund process dey good quality.

We don list quite a few agents before, both agents wey dey for refund process alone and general agents wey fit work for other parts of your business. We hope say dis don give you idea of how to decide which agents to use for your multi-agent system.

## Assignment

Design wan multi-agent system for customer support process. Identify the agents wey dey involved for the process, wetin dem do and wetin dem responsible for, and how dem dey work with each other. Think about agents wey na only for customer support process, plus general agents wey fit work for other parts of your business.

> Think am well before you read the solution wey follow; you fit need more agents pass wetin you think.

> TIP: Think about the different stages of customer support process, and also consider the agents wey any system fit need.

## Solution

[Solution](./solution/solution.md)

## Knowledge checks

### Question 1

Which situation dey fit multi-agent system pass?

- [ ] A1: One support bot dey answer common questions with one knowledge base and small number of tools.
- [ ] A2: One refund workflow need separate roles for fraud, payment, and compliance. Each role get its own tools, and dem need coordinate their results.
- [ ] A3: The same simple classification request dey come in thousands of times every hour.

### Question 2

When single agent dey usually make more sense?

- [ ] A1: One set of instructions and tools fit handle the task, without needing to hand am over to specialists.
- [ ] A2: The agent fit use more than one tool.
- [ ] A3: The workflow need separate roles wey get different permissions and independent audit trails.

[Solution quiz](./solution/solution-quiz.md)

## Summary

For this lesson, we don look the multi-agent design pattern, including the situations wey multi-agents fit work, the benefits of using multi-agents instead of one agent, the main parts for implementing the multi-agent design pattern, and how to see how the different agents dey interact with each other.

### You Get More Questions About the Multi-Agent Design Pattern?

Join [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) make you meet other learners, attend office hours, and get answers to your questions about AI Agents.

## Other resources

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework documentation</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentic design patterns</a>


## Lesson wey come before

[Planning Design](../07-planning-design/README.md)

## Next Lesson

[Metacognition for AI Agents](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->