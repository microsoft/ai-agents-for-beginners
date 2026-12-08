[![AI Agent Wey Person Fit Trust](../../../translated_images/pcm/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Click di image wey dey up to watch video of dis lesson)_

# How to Build AI Agents Wey Person Fit Trust

## Introduction

Dis lesson go cover:

- How to build and deploy safe and effective AI Agents
- Important security tins to think about when developing AI Agents.
- How to protect data and user privacy when developing AI Agents.

## Wetin You Go Learn

After you don finish dis lesson, you go sabi how to:

- Identify and reduce risks when you dey create AI Agents.
- Use security measures to make sure say dem dey manage data and access well.
- Create AI Agents wey dey protect data privacy and give users good experience.

## Safety

Make we first look how to build safe agentic applications. Safety mean say the AI agent dey work as dem design am. As people wey dey build agentic applications, we get methods and tools wey fit help us make sure say dem safe:

### How to Build System Message Framework

If you don ever build AI application wey dey use Large Language Models (LLMs), you go sabi how important e be to design strong system prompt or system message. These prompts set the main rules, instructions, and guidelines for how the LLM go interact with the user and data.

For AI Agents, system prompt dey even more important because the AI Agents go need very specific instructions to finish the tasks wey we design for dem.

To create system prompts wey fit grow well, we fit use system message framework to build one or more agents for our application:

![How to Build System Message Framework](../../../translated_images/pcm/system-message-framework.3a97368c92d11d68.webp)

#### Step 1: Create Meta System Message 

We go use the meta prompt make LLM generate the system prompts for the agents wey we create. We go design am as template so we fit quickly create plenty agents if we need am.

Na dis be example of meta system message we go give the LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Step 2: Create basic prompt

The next step na to create basic prompt to describe the AI Agent. You suppose include the agent role, the tasks wey the agent go finish, and any other work wey the agent dey responsible for.

Na dis be example:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Step 3: Give LLM Basic System Message

Now we fit make dis system message better by giving am the meta system message as the system message, plus our basic system message.

Dis go produce system message wey dem design better to guide our AI agents:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Step 4: Try Am Again and Make Am Better

The good thing about dis system message framework na say e make am easier to create system messages for plenty agents, and to improve your system messages as time dey go. E rare to get system message wey go work for your whole use case the first time. If you fit make small changes and improvements to the basic system message, then run am through the system, you go fit compare and check the results.

## Understand Threats

To build AI agents wey person fit trust, e important to understand and reduce the risks and threats wey fit affect your AI agent. Make we look some of the different threats to AI agents, and how you fit plan and prepare better for dem.

![Understand Threats](../../../translated_images/pcm/understanding-threats.89edeada8a97fc0f.webp)

### Task and Instruction

**Description:** People wey dey attack fit try change the AI agent instructions or goals through prompts or by manipulating inputs.

**Mitigation**: Run validation checks and input filters to detect prompts wey fit cause wahala before the AI Agent process dem. Since these attacks usually need plenty interaction with the Agent, you fit also prevent dem by limiting how many turns conversation fit get.

### Access to Important Systems

**Description**: If AI agent fit access systems and services wey dey store sensitive data, attackers fit compromise the communication between the agent and these services. Dem fit attack directly or try use the agent to get information about these systems.

**Mitigation**: AI agents suppose only get access to systems wey dem really need, to prevent these kind attacks. Communication between the agent and system suppose dey secure too. You fit also protect this information by setting up authentication and access control.

### Too Much Load on Resources and Services

**Description:** AI agents fit access different tools and services to finish tasks. Attackers fit use dis ability to attack these services by sending plenty requests through the AI Agent, wey fit cause system failure or high costs.

**Mitigation:** Set policies to limit how many requests AI agent fit make to a service. You fit also prevent these kind attacks by limiting how many conversation turns and requests your AI agent fit make.

### Poisoning Knowledge Base

**Description:** Dis kind attack no target the AI agent directly; e target the knowledge base and other services wey the AI agent go use. E fit involve spoiling the data or information wey the AI agent go use to finish task, wey fit make am give user biased or unintended answers.

**Mitigation:** Regularly check the data wey the AI agent go use for its workflows. Make sure say access to this data dey secure and na only people wey you trust fit change am, so this kind attack no go happen.

### Errors Wey Dey Spread

**Description:** AI agents dey access different tools and services to finish tasks. Errors wey attackers cause fit make other systems wey the AI agent connect to fail, make the attack spread more and hard to troubleshoot.

**Mitigation**: One way to prevent dis na to make the AI Agent work inside limited environment, like doing tasks inside Docker container, so e no go attack systems directly. You fit also prevent bigger system failures by creating fallback methods and retry logic for when some systems respond with error.

## Human-in-the-Loop

Another good way to build AI Agent systems wey person fit trust na to use Human-in-the-loop. E create process wey users fit give feedback to Agents while dem dey run. Users basically act as agents inside multi-agent system by approving or stopping the process wey dey run.

![Human Wey Dey Inside the Process](../../../translated_images/pcm/human-in-the-loop.5f0068a678f62f4f.webp)

Na dis be code example wey use Microsoft Agent Framework to show how dem take use dis idea:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Conclusion

To build AI agents wey person fit trust, you need careful design, strong security measures, and continuous improvements. If developers use well-planned meta prompting systems, understand possible threats, and apply ways to reduce dem, dem fit create AI agents wey safe and effective. Also, if dem include human-in-the-loop approach, e go make sure say AI agents still follow wetin users need while reducing risks. As AI dey continue to change, e go important to stay ahead on security, privacy, and ethical issues to build trust and reliability for systems wey AI dey power.

## Code Samples

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Step-by-step example of meta-prompt system-message framework.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Approval checks before actions, risk levels, and audit logs for agents wey person fit trust.

### You Get More Questions About How to Build AI Agents Wey Person Fit Trust?

Join [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours, and get answers to your AI Agents questions.

## More Resources

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Responsible AI for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluation and observability in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Safety system messages</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Risk Assessment Template</a>

## Lesson Wey Come Before

[Agentic RAG](../05-agentic-rag/README.md)

## Lesson Wey Come Next

[Planning Design Pattern](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->