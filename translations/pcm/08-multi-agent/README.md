[![Multi-Agent Design](../../../translated_images/pcm/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Click di image wey dey up to watch video of dis lesson)_

# Multi-agent design patterns

As soon as you start to work on project wey involve plenty agents, you go need consider di multi-agent design pattern. But e fit no clear immediately when to switch to multi-agents and wetin be di advantages.

## Introduction

Di [multi-agent notebook](./code_samples/08-python-agent-framework.ipynb) dey use one Foundry deployment for all agents. Complete di [course setup](../00-course-setup/README.md#verify-your-setup); you no need Bing connection for dis notebook.

For dis lesson, we dey try answer dese questions:

- Wetin be di scenarios wey multi-agents fit work for?
- Wetin be di advantages of using multi-agents instead of just one agent wey dey do plenty tasks?
- Wetin be di building blocks for implementing di multi-agent design pattern?
- How we fit see how di plenty agents dey interact wit each oda?

## Learning Goals

After dis lesson, you suppose fit:

- Identify scenarios wey multi-agents fit work for
- Recognize di advantages of using multi-agents instead of one agent.
- Understand di building blocks for implementing di multi-agent design pattern.

Wetin be di bigger picture?

*Multi agents na design pattern wey allow plenty agents to work together to achieve one common goal*.

Dem dey use dis pattern plenty for different fields, including robotics, autonomous systems, and distributed computing.

## Scenarios Where Multi-Agents Are Applicable

So, which scenarios dey make sense to use multi-agents? Di answer be say plenty scenarios dey where using multiple agents get benefit, especially for dese cases:

- **Large workloads**: You fit divide big workloads into smaller tasks and assign dem to different agents, so dem fit process am at di same time and finish faster. One example na big data processing task.
- **Complex tasks**: You fit break complex tasks, like big workloads, into smaller subtasks and assign dem to different agents, wey each go specialize for one particular part of di task. One good example na autonomous vehicles, where different agents dey manage navigation, obstacle detection, and communication wit other vehicles.
- **Diverse expertise**: Different agents fit get different kind expertise, so dem fit handle different parts of one task better pass one agent. For dis case, one good example na healthcare, where agents fit manage diagnostics, treatment plans, and patient monitoring.

## Advantages of Using Multi-Agents Over a Singular Agent

One single-agent system fit work well for simple tasks, but for more complex tasks, using plenty agents fit provide several advantages:

- **Specialization**: Each agent fit specialize for one particular task. If one agent no specialize, e mean say you get one agent wey fit do everything, but e fit confuse about wetin e suppose do when e face complex task. For example, e fit end up doing task wey no suit am best.
- **Scalability**: E dey easier to scale systems by adding more agents instead of overloading one agent.
- **Fault Tolerance**: If one agent fail, oda ones fit continue to work, so di system go remain reliable.

Make we use example: make we book trip for one user. One single-agent system go need to handle every part of di trip booking process, from finding flights to booking hotels and rental cars. To do all dis wit one agent, di agent go need tools to handle all dese tasks. Dis fit lead to one complex, monolithic system wey go hard to maintain and scale. But multi-agent system fit get different agents wey specialize for finding flights, booking hotels, and rental cars. Dis go make di system more modular, easier to maintain, and scalable.

Compare am to travel bureau wey one family dey run as small shop, against travel bureau wey dey run as franchise. Di small family shop go get one agent wey dey handle every part of di trip booking process, while di franchise go get different agents wey dey handle different parts of di trip booking process.

## Building Blocks of Implementing the Multi-Agent Design Pattern

Before you fit implement di multi-agent design pattern, you need understand di building blocks wey make up di pattern.

Make we make dis clearer by looking again at di example of booking trip for one user. For dis case, di building blocks go include:

- **Agent Communication**: Agents wey dey find flights, book hotels, and book rental cars need to communicate and share information about wetin di user prefer and di limits. You need decide di protocols and methods for dis communication. Wetin dis mean for real life be say di agent wey dey find flights need to communicate wit di agent wey dey book hotels, to make sure say dem book di hotel for di same dates as di flight. Dat mean say di agents need to share information about di user's travel dates, so you need decide *which agents dey share information and how dem dey share am*.
- **Coordination Mechanisms**: Agents need to coordinate wetin dem dey do to make sure say dem meet wetin di user prefer and di limits. One user preference fit be say dem want hotel wey dey near di airport, while one limit fit be say dem fit only get rental cars for di airport. Dis mean say di agent wey dey book hotels need to coordinate wit di agent wey dey book rental cars, to make sure say dem meet wetin di user prefer and di limits. Dis mean say you need decide *how di agents dey coordinate wetin dem dey do*.
- **Agent Architecture**: Agents need get internal structure wey go help dem make decisions and learn from how dem interact wit di user. Dis mean say di agent wey dey find flights need get internal structure to make decisions about which flights to recommend to di user. Dis mean say you need decide *how di agents dey make decisions and learn from how dem interact wit di user*. One example of how agent dey learn and improve be say di agent wey dey find flights fit use machine learning model to recommend flights to di user based on wetin dem prefer before.
- **Visibility into Multi-Agent Interactions**: You need fit see how di plenty agents dey interact wit each oda. Dis mean say you need tools and techniques to track wetin agents dey do and how dem dey interact. Dis fit include logging and monitoring tools, visualization tools, and performance metrics.
- **Multi-Agent Patterns**: Different patterns dey for implementing multi-agent systems, like centralized, decentralized, and hybrid architectures. You need decide which pattern go work best for your use case.
- **Human in the loop**: For most cases, human go dey involved, and you need tell di agents when dem suppose ask human to step in. Dis fit happen when user ask for particular hotel or flight wey di agents never recommend, or ask dem to confirm before dem book flight or hotel.

## Visibility into Multi-Agent Interactions

E important make you fit see how di plenty agents dey interact wit each oda. Dis visibility dey important for debugging, optimizing, and making sure say di whole system dey work well. To achieve dis, you need tools and techniques to track wetin agents dey do and how dem dey interact. Dis fit include logging and monitoring tools, visualization tools, and performance metrics.

For example, if you dey book trip for one user, you fit get dashboard wey show di status of each agent, wetin di user prefer and di limits, and how di agents dey interact. Dis dashboard fit show di user's travel dates, di flights wey di flight agent recommend, di hotels wey di hotel agent recommend, and di rental cars wey di rental car agent recommend. Dis go give you clear view of how di agents dey interact wit each oda and whether dem dey meet wetin di user prefer and di limits.

Make we look each of dese parts more closely.

- **Logging and Monitoring Tools**: You go want make dem log every action wey agent take. One log entry fit store information about di agent wey take di action, di action wey e take, di time wey e take am, and di result. You fit use dis information for debugging, optimizing, and more.

- **Visualization Tools**: Visualization tools fit help you see how agents dey interact in a way wey easy to understand. For example, you fit get graph wey show how information dey flow between agents. Dis fit help you identify bottlenecks, inefficiencies, and other problems for di system.

- **Performance Metrics**: Performance metrics fit help you track how well di multi-agent system dey work. For example, you fit track how long e take to complete task, how many tasks dem complete per unit of time, and how accurate di recommendations wey agents make be. Dis information fit help you find areas wey need improvement and make di system work better.

## Multi-Agent Patterns

Make we look some clear patterns we fit use to create multi-agent apps. Na some interesting patterns be dese, and e worth considering dem:

### Group chat

Dis pattern dey useful when you want create group chat application where plenty agents fit communicate wit each oda. Common ways people dey use dis pattern include team collaboration, customer support, and social networking.

For dis pattern, each agent represent one user for di group chat, and agents dey exchange messages using messaging protocol. Di agents fit send messages to di group chat, receive messages from di group chat, and reply to messages from other agents.

You fit implement dis pattern wit centralized architecture, where dem dey route all messages through one central server, or decentralized architecture, where dem dey exchange messages directly.

![Group chat](../../../translated_images/pcm/multi-agent-group-chat.ec10f4cde556babd.webp)

### Hand-off

Dis pattern dey useful when you want create application where plenty agents fit hand off tasks to each oda.

Common ways people dey use dis pattern include customer support, task management, and workflow automation.

For dis pattern, each agent represent one task or one step for workflow, and agents fit hand off tasks to other agents based on rules wey dem set before.

![Hand off](../../../translated_images/pcm/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Collaborative filtering

Dis pattern dey useful when you want create application where plenty agents fit work together to make recommendations to users.

You go want make plenty agents work together because each agent fit get different expertise and fit contribute to di recommendation process in different ways.

Make we use example where one user want recommendation for di best stock to buy for stock market.

- **Industry expert**:. One agent fit be expert for one particular industry.
- **Technical analysis**: Another agent fit be expert for technical analysis.
- **Fundamental analysis**: and another agent fit be expert for fundamental analysis. When dese agents work together, dem fit give di user recommendation wey cover more.

![Recommendation](../../../translated_images/pcm/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenario: Refund process

Think about one scenario where customer dey try get refund for product. Plenty agents fit dey involved for dis process, but make we divide dem into agents wey dey work specifically for dis process and general agents wey fit work for other processes too.

**Agents wey dey work specifically for di refund process**:

Na some agents be dis wey fit dey involved for di refund process:

- **Customer agent**: Dis agent represent di customer and na e dey responsible for starting di refund process.
- **Seller agent**: Dis agent represent di seller and na e dey responsible for processing di refund.
- **Payment agent**: Dis agent represent di payment process and na e dey responsible for refunding di customer's payment.
- **Resolution agent**: Dis agent represent di resolution process and na e dey responsible for sorting out any problems wey happen during di refund process.
- **Compliance agent**: Dis agent represent di compliance process and na e dey responsible for making sure say di refund process follow regulations and policies.

**General agents**:

Other parts of your business fit use dese agents.

- **Shipping agent**: Dis agent represent di shipping process and na e dey responsible for shipping di product back to di seller. You fit use dis agent for di refund process and also for general shipping of product wey person buy, for example.
- **Feedback agent**: Dis agent represent di feedback process and na e dey responsible for collecting feedback from di customer. Person fit collect feedback anytime, no be only during di refund process.
- **Escalation agent**: Dis agent represent di escalation process and na e dey responsible for sending problems to higher level of support. You fit use dis kind agent for any process where you need to escalate problem.
- **Notification agent**: Dis agent represent di notification process and na e dey responsible for sending notifications to di customer at different stages of di refund process.
- **Analytics agent**: Dis agent represent di analytics process and na e dey responsible for analyzing data wey relate to di refund process.
- **Audit agent**: Dis agent represent di audit process and na e dey responsible for auditing di refund process to make sure say dem dey carry am out correctly.
- **Reporting agent**: Dis agent represent di reporting process and na e dey responsible for creating reports about di refund process.
- **Knowledge agent**: Dis agent represent di knowledge process and na e dey responsible for maintaining knowledge base of information wey relate to di refund process. Dis agent fit sabi about refunds and other parts of your business too.
- **Security agent**: Dis agent represent di security process and na e dey responsible for making sure say di refund process secure.
- **Quality agent**: Dis agent represent di quality process and na e dey responsible for making sure say di refund process dey good quality.

Plenty agents dey for di list above, both for di refund process itself and for general use in other parts of your business. Hopefully, dis go give you idea of how you fit decide which agents to use for your multi-agent system.

## Assignment

Design one multi-agent system for customer support process. Identify di agents wey dey involved for di process, dia roles and responsibilities, and how dem dey work wit each oda. Consider both agents wey dey specific to di customer support process and general agents wey fit dey used for oda parts of your business.

> Think am well before you read di solution wey dey follow; you fit need more agents pass wetin you think.

> TIP: Think about di different stages of di customer support process, and also consider agents wey any system need.

## Solution

[Solution](./solution/solution.md)

## Knowledge checks

### Question 1

Which scenario dey fit multi-agent system pass?

- [ ] A1: One support bot dey answer common questions wit one knowledge base and small set of tools.
- [ ] A2: One refund workflow need separate fraud, payment, and compliance roles, each wit im own tools, and dem must coordinate dia results.
- [ ] A3: Di same simple classification request dey come in thousands of times every hour.

### Question 2

When one agent dey usually make more sense?

- [ ] A1: One set of instructions and tools fit handle di task, without handoffs to specialists.
- [ ] A2: Di agent get access to more than one tool.
- [ ] A3: Di workflow need separate roles wit different permissions and independent audit trails.

[Solution quiz](./solution/solution-quiz.md)

## Summary

For dis lesson, we don look di multi-agent design pattern, including di situations wey multi-agents fit work, di advantages of using multi-agents instead of one agent, di building blocks for implementing di multi-agent design pattern, and how to see how di different agents dey interact wit each oda.

### You Get More Questions About di Multi-Agent Design Pattern?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet oda learners, attend office hours, and get answers to your AI Agents questions.

## Extra resources

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework documentation</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentic design patterns</a>


## Lesson Before Dis One

[Planning Design](../07-planning-design/README.md)

## Lesson Wey Dey Next

[Metacognition in AI Agents](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->