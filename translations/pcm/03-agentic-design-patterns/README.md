[![How to Design Good AI Agents](../../../translated_images/pcm/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Click di image wey dey top to watch video of dis lesson)_
# AI Agent Design Principles

## Introduction

Plenty ways dey to think about how to build AI Agentic Systems. Since ambiguity na feature, no be bug, for Generative AI design, e fit sometimes hard for engineers to know where to even start. We don create some human-centered UX Design Principles to help developers build agentic systems wey focus on customers and solve their business needs. These design principles no be strict architecture; na starting point for teams wey dey define and build agent experiences.

Generally, Agents suppose:

- Increase and scale wetin humans fit do (brainstorming, problem-solving, automation, etc.)
- Fill knowledge gaps (help me quickly understand knowledge areas, translation, etc.)
- Make collaboration easier and support di ways we as individuals like to work with other people
- Make us become better versions of ourselves (for example, life coach/task master, wey dey help us learn how to manage emotions and mindfulness skills, build resilience, etc.)

## Wetin Dis Lesson Go Cover

- Wetin be di Agentic Design Principles
- Some guidelines to follow when you dey implement these design principles
- Some examples of how to use di design principles

## Learning Goals

After you complete dis lesson, you go fit:

1. Explain wetin di Agentic Design Principles be
2. Explain di guidelines for using di Agentic Design Principles
3. Understand how to build an agent with di Agentic Design Principles

## Di Agentic Design Principles

![Agentic Design Principles](../../../translated_images/pcm/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (Space)

Na di environment wey di agent dey work inside. These principles guide how we design agents to engage with physical and digital worlds.

- **Connect, no collapse** – help connect people to other people, events, and useful knowledge wey dem fit act on, so dem fit work together and connect.
- Agents help connect events, knowledge, and people.
- Agents bring people closer. Dem no dey designed to replace or look down on people.
- **Easy to access, but sometimes invisible** – di agent mostly dey work for background, and only nudges us when e make sense and e appropriate.
  - Authorized users fit easily find and access di Agent on any device or platform.
  - Agent supports different types of input and output (sound, voice, text, etc.).
  - Agent fit smoothly move between foreground and background, and between proactive and reactive, depending on how e sense wetin users need.
  - Agent fit work invisibly, but user fit see and control di background process and how e dey work with other Agents.

### Agent (Time)

Na how di agent dey work over time. These principles guide how we design agents wey interact with past, present, and future.

- **Past**: Think back on history wey include both state and context.
  - Agent gives more relevant results based on analysis of richer historical data, beyond just di event, people, or states.
  - Agent connects past events and actively reflects on memory to engage with situations wey dey happen now.
- **Now**: Nudge more, no just notify.
  - Agent uses a complete approach to interacting with people. When something happens, di Agent go beyond static notification or other fixed formalities. Agent fit make processes simpler or create cues on di spot to guide di user attention at di right time.
  - Agent gives information based on di environment, social and cultural changes, and wetin di user want to do.
  - Agent interaction fit happen gradually and change over time/e dey grow more complex to empower users over di long term.
- **Future**: Adapt and evolve.
  - Agent adapts to different devices, platforms, and ways of interacting.
  - Agent adapts to user behavior and accessibility needs, and users fit customize am freely.
  - Agent dey shaped by continuous user interaction and dey evolve through am.

### Agent (Core)

These na di key parts wey dey at di core of an agent design.

- **Accept uncertainty but build trust**.
  - Some level of uncertainty from Agent dey expected. Uncertainty na important part of agent design.
  - Trust and transparency na foundation layers for Agent design.
  - Humans dey control when di Agent dey on/or off, and di Agent status dey clear to see all di time.

## Guidelines for Implementing These Principles

When you dey use di design principles wey we talk about before, follow these guidelines:

1. **Transparency**: Tell di user say AI dey involved and how e dey work (including wetin e do before), and how dem fit give feedback and change di system.
2. **Control**: Let di user customize am, set preferences and make am personal, and control di system and its features (including di option to forget).
3. **Consistency**: Aim for consistent, multimodal experiences across devices and endpoints. Use familiar UI/UX elements whenever possible (for example, microphone icon for voice interaction) and reduce di customer cognitive load as much as you fit (for example, aim for short answers, visual aids, and ‘Learn More’ content).

## How to Design a Travel Agent Using These Principles and Guidelines

Imagine say you dey design a Travel Agent. Na so you fit think about using di Design Principles and Guidelines:

1. **Transparency** – Let di user know say di Travel Agent na AI-enabled Agent. Give some basic instructions on how to start (for example, a “Hello” message, sample prompts). Write dis clearly for di product page. Show di list of prompts wey user don ask before. Make am clear how to give feedback (thumbs up and down, Send Feedback button, etc.). Clearly explain if di Agent get usage or topic restrictions.
2. **Control** – Make sure e clear how di user fit change di Agent after dem don create am, using things like di System Prompt. Let di user choose how detailed di Agent go be, its writing style, and any limits on wetin di Agent no suppose talk about. Let di user view and delete any connected files or data, prompts, and past conversations.
3. **Consistency** – Make sure di icons for Share Prompt, add a file or photo, and tag someone or something dey standard and easy to recognize. Use paperclip icon to show file upload/sharing with di Agent, and image icon to show graphics upload.

## Sample Codes

Use di same CLI sign-in, Foundry project, and model deployment wey Lessons 01 and 02 use. If credential error happen, check di [tenant, subscription and project role](../00-course-setup/README.md#verify-your-setup) before you change accounts.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## You Get More Questions About AI Agentic Design Patterns?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours, and get answers to your questions about AI Agents.

## More Resources

- <a href="https://openai.com" target="_blank">Practices for Governing Agentic AI Systems | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">The HAX Toolkit Project - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Responsible AI Toolbox</a>

## Previous Lesson

[Exploring Agentic Frameworks](../02-explore-agentic-frameworks/README.md)

## Next Lesson

[Tool Use Design Pattern](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->