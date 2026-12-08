# Bikin agent insayda Microsoft Foundry

For dis exercise, yu go create prompt agent inside Microsoft Foundry project and test am with flight information wey no real. Foundry dey store model version, instructions and tools, den e run prompt-agent loop wen yu call am. Dis exercise no dey connect to real airline or book flight.

## Wetin yu need first

- Azure subscription and Microsoft Foundry project wey get deployed chat model.
- The **Foundry User** role for the project. Follow [Course Setup](../00-course-setup/README.md) to sign in and check say yu get access.
- Model deployment wey dey available for your project region. Model calls fit cost money.

## Create prompt agent

1. Open [Microsoft Foundry](https://ai.azure.com) and select your project.
2. For the project home page, under **Build an agent**, select **Create an agent**.
3. Enter unique agent name, like `flight-assistant-demo`.
4. Choose model wey don deploy.
5. Add instructions like dis:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Select **Create** to open agent playground. Check and save agent definition if dem ask.

## Test conversation wey get plenty turns

1. Ask: `What time does Northstar 204 depart?`
2. Ask follow-up question: `Which cities does it connect?`
3. Check say the agent answer based on the fictional instructions and understand the follow-up for the same conversation.

The agent no get flight data wey dey update in real time. The answers show how prompt agent wey follow instructions dey work; dem no be travel information.

## Try Microsoft Copilot harness preview

Microsoft Copilot harness na optional runtime for **new prompt agent**, e no be separate agent type. To try am for the portal, create another prompt agent and select **Use the Microsoft Copilot harness** as yu dey create am. For the current preview, yu no fit switch existing agent to this runtime.

The project must dey for supported region and get model wey dey support reasoning and tool calling. The preview dey enable isolated workspace tools by default, depending on service and organisation policy. Test with fictional data, check the preview limitations for [Copilot harness guide](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), and no use this preview for production workloads.

For SDK path, see the runnable [prompt-agent harness sample](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). E dey create agent wey get unique name, call am through agent-scoped Responses endpoint and remove the conversation and agent.

## Choose hosted agent wen yu need your own code

Hosted agent na different deployment path: na you dey provide the application code and framework, and Foundry dey run the service wey result from am. Deployment need extra project permissions and service setup; prompt-agent definition or local `ResponsesHostServer` by itself no dey deploy code.

Follow the current [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) and the [Microsoft Agent Framework Responses sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). E dey explain project permissions, model and tracing requirements, deployment, invocation and cleanup. To understand the difference between local framework agents and deployed agents, see [Lesson 16](../16-deploying-scalable-agents/README.md).

## Clean up

Delete only the demo agent wey yu create if yu no need am again. Keep the shared project and model deployment if other lessons or learners dey use dem. The SDK harness sample dey remove the version and conversation wey e create by itself.

## Read more

- [Create prompt agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Prompt agents for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Use Microsoft Copilot harness with prompt agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Deploy hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry role-based access control](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->