# Create an agent in Microsoft Foundry

In this exercise, you create a prompt agent in a Microsoft Foundry project and test it with fictional flight information. Foundry stores a version of the model, instructions and tools, then runs the prompt-agent loop when you invoke it. This exercise doesn't connect to a real airline or book flights.

## Prerequisites

- An Azure subscription and a Microsoft Foundry project with a deployed chat model.
- The **Foundry User** role on the project. Follow [Course Setup](../00-course-setup/README.md) to sign in and verify access.
- A model deployment available in your project's region. Model calls can incur charges.

## Create a prompt agent

1. Open [Microsoft Foundry](https://ai.azure.com) and select your project.
2. On the project home page, under **Build an agent**, select **Create an agent**.
3. Enter a unique agent name, such as `flight-assistant-demo`.
4. Choose a deployed model.
5. Add instructions such as:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Select **Create** to open the agent playground. Review and save the agent definition if prompted.

## Test a multi-turn conversation

1. Ask: `What time does Northstar 204 depart?`
2. Ask a follow-up: `Which cities does it connect?`
3. Confirm that the agent answers from the fictional instructions and understands the follow-up in the same conversation.

The agent has no real-time flight data. Its answers demonstrate how an instruction-backed prompt agent behaves; they are not travel information.

## Try the Microsoft Copilot harness preview

The Microsoft Copilot harness is an optional runtime for a **new prompt agent**, not a separate agent type. To try it in the portal, create another prompt agent and select **Use the Microsoft Copilot harness** during creation. You can't switch an existing agent to this runtime in the current preview.

The project must be in a supported region and have a model that supports reasoning and tool calling. The preview enables isolated workspace tools by default, subject to service and organisation policy. Test with fictional data, check the preview limitations in the [Copilot harness guide](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), and don't use this preview for production workloads.

For the SDK path, see the runnable [prompt-agent harness sample](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). It creates a uniquely named agent, invokes it through an agent-scoped Responses endpoint and removes the conversation and agent.

## Choose a hosted agent when you need your own code

A hosted agent is a different deployment path: you supply the application code and framework, and Foundry runs the resulting service. Deployment requires additional project permissions and service setup; a prompt-agent definition or a local `ResponsesHostServer` alone does not deploy code.

Follow the current [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) and its [Microsoft Agent Framework Responses sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). It documents project permissions, model and tracing prerequisites, deployment, invocation and cleanup. For the distinction between local framework agents and deployed agents, see [Lesson 16](../16-deploying-scalable-agents/README.md).

## Clean up

Delete only the demo agent you created if you no longer need it. Keep the shared project and model deployment if they are used by other lessons or learners. The SDK harness sample removes the version and conversation it created automatically.

## Further reading

- [Create a prompt agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Prompt agents in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Use the Microsoft Copilot harness with prompt agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Deploy a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry role-based access control](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->