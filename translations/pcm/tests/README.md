# Agent Smoke Test dem

## Notebook runner regression check dem

Run `python -m unittest discover -s tests -p test_validate_notebooks.py` wit
PowerShell for PATH. Dis offline check dem dey use stub interpreter and (`pwsh`) temporary notebook dem; dem no dey run notebook cells, use Azure credential dem,
or need course dependency dem. Dem dey check say execution need explicit
trust and selection, while
never dey start Python. Live notebook execution `-List` na separate and e need make you first review runner and notebook dem wey you select; see
the
di [validation guide](../.agents/skills/testing-course-samples/SKILL.md).

## Hosted agent smoke test dem

Dis folder get **smoke-test catalog dem** for agent dem wey you build for the course.
Smoke test na quick, low-cost check say **Microsoft Foundry hosted
agent wey you deploy** dey reachable, dey respond, and dey follow e basic prompt
expectation dem. Na first gate — no be replacement for the full evaluation
pipeline wey you go learn for [Lesson 10](../10-ai-agents-production/README.md) and
[Lesson 16](../16-deploying-scalable-agents/README.md).

The catalog dem na the [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action dey use am through the [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## How to run am

1. **Deploy the agent for the lesson** to Microsoft Foundry as hosted agent (see
   Lesson 16 for the deployment workflow). Note the **agent name** and your
   **Foundry project endpoint**.
2. Add these repository secret dem (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. The federated
   identity only dey call the agent wey you don deploy; assign **Foundry Agent Consumer**
   for agent scope, or project scope if e dey test plenty agents. E no
   need the developer **Foundry User** role. See [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. From the **Actions** tab, run **Smoke-test hosted agents** and choose the
   `tests_file` for the lesson, then provide the matching `agent_name` and
   `project_endpoint`.

## Catalog → lesson → agent name

| Catalog | Lesson | Deploy agent as |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Intro to AI Agents](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tool Use](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Deploying Scalable Agents](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Which lessons get smoke test?

Smoke test apply to lessons wey you **deploy agent** wey e text reply fit
match against content wey you sabi. Dem intentionally leave out lessons wey na concept, run only for local machine,
or dey produce creative result wey no dey deterministic:

- **Lesson 17 (Creating Local AI Agents)** dey run completely for your workstation wit
  Foundry Local and e no dey **expose** Foundry Responses endpoint, so dis
  action no apply. Validate am by running the notebook locally.
- Design-pattern and theory lessons (02, 03, 06, 07, 09, 12) no dey ship one
  agent wey you fit deploy to smoke-test.

## Catalog schema (quick reference)

Each catalog na JSON document wey get top-level `tests` array. Each entry dey POST
one prompt and check the reply:

| Field | Meaning |
|-------|---------|
| `id` | Unique step identifier wey e print for the log. |
| `description` | Purpose wey person fit understand. |
| `prompt` | The message wey dem send to the agent. |
| `assertions.status` | Expected HTTP status (default 200). |
| `assertions.contains_any` | Pass if the reply get any of these substring dem. |
| `assertions.contains_all` | Pass if the reply get every substring. |
| `assertions.contains_none` | Pass if the reply no get any of these substring dem. |
| `save_response_id_as` | Save the reply id make dem use am for later multi-turn step. |
| `use_previous_response_id` | Send this turn wey dem chain to saved reply id. |

Assertions na case-insensitive substring check. See the
[action documentation](https://github.com/marketplace/actions/ai-smoke-test) for
the full schema, including conversation resource dem wey Foundry dey manage.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->