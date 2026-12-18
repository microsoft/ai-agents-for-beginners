[![AI Agent wey person fit trust](../../../translated_images/pcm/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Click di image wey dey up to watch video for dis lesson)_

# How to Build AI Agents Wey Person Fit Trust

## Introduction

Dis lesson go cover:

- How to build and deploy AI Agents wey safe and dey work well
- Important security things to consider wen you dey develop AI Agents.
- How to protect data and user privacy wen you dey develop AI Agents.

## Wetin You Go Learn

After you don complete dis lesson, you go sabi how to:

- Identify and reduce risks wen you dey create AI Agents.
- Put security measures in place to make sure say dem dey manage data and access properly.
- Create AI Agents wey dey protect data privacy and give users better experience.

## Safety

Make we first look how to build safe agentic applications. Safety mean say di AI agent dey do wetin dem design am to do. As people wey dey build agentic applications, we get methods and tools to make sure say dem dey safe as much as possible:

### How to Build System Message Framework

If you don ever build AI application wey use Large Language Models (LLMs), you go know how important e be to design strong system prompt or system message. Dis prompts set di meta rules, instructions, and guidelines for how di LLM go interact wit di user and data.

For AI Agents, di system prompt even important pass because di AI Agents go need very specific instructions to complete di tasks wey we don design for dem.

To create system prompts wey fit grow as needed, we fit use system message framework to build one or more agents for our application:

![How to Build System Message Framework](../../../translated_images/pcm/system-message-framework.3a97368c92d11d68.webp)

#### Step 1: Create Meta System Message 

LLM go use di meta prompt to generate system prompts for di agents we dey create. We go design am as template so we fit create plenty agents easily if need be.

Na dis be example of meta system message we go give di LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Step 2: Create Basic Prompt

Di next step na to create basic prompt wey go describe di AI Agent. You suppose include di agent role, di tasks di agent go complete, and any oda responsibilities wey di agent get.

Na dis be example:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Step 3: Give LLM Basic System Message

Now we fit improve dis system message by giving di meta system message as di system message, plus our basic system message.

Dis go produce system message wey better for guiding our AI agents:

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

#### Step 4: Keep Improving

Wetin make dis system message framework useful na say e make am easier to create system messages for plenty agents, and to improve your system messages as time dey go. E rare to get system message wey go work perfectly for your whole use case di first time. If you fit make small changes and improvements by changing di basic system message and running am through di system, you go fit compare and check di results.

## Understanding Threats

To build AI agents wey person fit trust, e important to understand and reduce di risks and threats wey fit affect your AI agent. Make we look just some of di different threats to AI agents and how you fit plan and prepare better for dem.

![Understanding Threats](../../../translated_images/pcm/understanding-threats.89edeada8a97fc0f.webp)

### Task and Instruction

**Description:** Attackers dey try change di AI agent instructions or goals through prompting or by manipulating inputs.

**How to Reduce Risk**: Run validation checks and input filters to detect prompts wey fit dangerous before di AI Agent process dem. Since dis attacks usually need plenty interaction wit di Agent, limiting how many turns fit happen for one conversation na another way to prevent dis kind attacks.

### Access to Important Systems

**Description**: If AI agent get access to systems and services wey store sensitive data, attackers fit compromise communication between di agent and dis services. Dem fit do direct attacks or try indirectly get information about dis systems through di agent.

**How to Reduce Risk**: AI agents suppose only get access to systems wey dem need, to prevent dis kind attacks. Communication between di agent and system suppose dey secure too. Authentication and access control na another way to protect dis information.

### Too Much Use of Resources and Services

**Description:** AI agents fit access different tools and services to complete tasks. Attackers fit use dis ability to attack dis services by sending plenty requests through di AI Agent, wey fit cause system failure or high costs.

**How to Reduce Risk:** Put policies in place to limit how many requests AI agent fit make to one service. Limiting how many conversation turns and requests your AI agent fit make na another way to prevent dis kind attacks.

### Knowledge Base Poisoning

**Description:** Dis kind attack no target di AI agent directly; e target di knowledge base and oda services wey di AI agent go use. E fit involve corrupting di data or information wey di AI agent go use to complete task, wey fit make am give user biased or unintended responses.

**How to Reduce Risk:** Regularly check di data wey di AI agent go use for im workflows. Make sure say access to dis data dey secure and na only people wey you trust fit change am, to avoid dis kind attack.

### Errors Wey Spread From One System to Another

**Description:** AI agents dey access different tools and services to complete tasks. Errors wey attackers cause fit make oda systems wey di AI agent connect to fail, wey go make di attack spread further and make am harder to troubleshoot.

**How to Reduce Risk**: One way to avoid dis na to make di AI Agent work inside limited environment, like to do tasks inside Docker container, so e no go attack systems directly. To prevent bigger system failures, you fit also create fallback mechanisms and retry logic for when some systems return error.

## Human-in-the-Loop

Another effective way to build AI Agent systems wey person fit trust na to use Human-in-the-loop. Dis one create flow wey users fit give Agents feedback while dem dey run. Users basically act like agents inside multi-agent system by approving or stopping di process wey dey run.

![Human-in-the-Loop](../../../translated_images/pcm/human-in-the-loop.5f0068a678f62f4f.webp)

Na dis code snippet dey show how dem implement dis idea wit Microsoft Agent Framework:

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

To build AI agents wey person fit trust, you need careful design, strong security measures, and continuous improvement. By using structured meta prompting systems, understanding possible threats, and applying ways to reduce risk, developers fit create AI agents wey safe and dey work well. Plus, using human-in-the-loop approach make sure say AI agents dey follow wetin users need, while e dey reduce risks. As AI dey continue to change, e go important to stay ahead on security, privacy, and ethical issues to build trust and make sure say AI-driven systems dey reliable.

## Code Examples

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Step-by-step demonstration of di meta-prompt system-message framework.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Approval gates before actions, risk tiering, and audit logging for agents wey person fit trust.

### You Get More Questions About How to Build AI Agents Wey Person Fit Trust?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, attend office hours, and get answers to your AI Agents questions.

## Extra Resources

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Responsible AI for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluation and observability for Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Safety system messages</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Risk Assessment Template</a>

## Previous Lesson

[Agentic RAG](../05-agentic-rag/README.md)

## Next Lesson

[Planning Design Pattern](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->