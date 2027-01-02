# Make one agent inside Microsoft Foundry

For dis exercise, you go create one prompt agent inside one Microsoft Foundry project, then test am wit flight information wey dem make up. Foundry dey store one version of di model, instructions and tools, then e dey run di prompt-agent loop wen you call am. Dis exercise no connect to any real airline or book flights.

## Wetin you need first

- One Azure subscription and one Microsoft Foundry project wey get deployed chat model.
- Di **Foundry User** role for di project. Follow [Course Setup](../00-course-setup/README.md) to sign in and confirm say you get access.
- One model deployment wey dey available for your project region. Model calls fit cost money.

## Create one prompt agent

1. Open [Microsoft Foundry](https://ai.azure.com) then select your project.
2. For di project homepage, under **Build one agent**, select **Create one agent**.
3. Enter one unique agent name, like `flight-assistant-demo`.
4. Choose one deployed model.
5. Add instructions like dis:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Select **Create am** to open di agent playground. Check and save di agent definition if e ask you.

## Test conversation wey get plenty turns

1. Ask: `What time does Northstar 204 depart?`
2. Ask one follow-up question: `Which cities does it connect?`
3. Confirm say di agent dey answer from di fictional instructions and e understand di follow-up for di same conversation.

Di agent no get real-time flight data. E answers dey show how prompt agent wey dey follow instructions dey behave; dem no be travel information.

## Try di Microsoft Copilot harness preview

Di Microsoft Copilot harness na optional runtime for one **new prompt agent**, e no be another kind of agent. To try am for di portal, create another prompt agent and select **Use di Microsoft Copilot harness** as you dey create am. For dis current preview, you no fit change existing agent make e use dis runtime.

Di project must dey inside one supported region and get model wey fit do reasoning and call tools. By default, di preview dey enable tools for isolated workspace, as service and organisation policy allow. Test am wit fictional data, check di preview limits for di [Copilot harness guide](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), and no use dis preview for production work.

For di SDK method, see di runnable [prompt-agent harness sample](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). E dey create one agent wit unique name, call am through one agent-scoped Responses endpoint, then remove di conversation and agent.

## Choose hosted agent wen you need use your own code

Hosted agent na another deployment method: na you go provide di application code and framework, and Foundry go run di service wey come out. Deployment need extra project permissions and service setup; prompt-agent definition or one local `ResponsesHostServer` by itself no dey deploy code.

Follow di current [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) and di [Microsoft Agent Framework Responses sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). E explain project permissions, model and tracing requirements, deployment, how to call am and cleanup. To understand di difference between local framework agents and deployed agents, see [Lesson 16](../16-deploying-scalable-agents/README.md).

## Clean up

Delete only di demo agent wey you create if you no need am again. Keep di shared project and model deployment if other lessons or learners dey use dem. Di SDK harness sample dey automatically remove di version and conversation wey e create.

## More things to read

- [Create one prompt agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Prompt agents for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Use di Microsoft Copilot harness wit prompt agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Deploy one hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry role-based access control](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->