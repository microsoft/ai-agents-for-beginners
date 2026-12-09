# Agent Smoke Test Dem

Dis folder get **smoke-test catalogs** for di agents wey you build for di course.
Smoke test na quick, cheap check wey show say **deployed Microsoft Foundry hosted
agent** dey reachable, dey respond, and dey follow im most basic prompt
expectations. Na di first gate — e no replace di full evaluation
pipeline wey you go learn for [Lesson 10](../10-ai-agents-production/README.md) and
[Lesson 16](../16-deploying-scalable-agents/README.md).

Di [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action dey use di catalogs through di [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow.

## How to run am

1. **Deploy di lesson agent** to Microsoft Foundry as hosted agent (see
   Lesson 16 for di deployment workflow). Note di **agent name** and your
   **Foundry project endpoint**.
2. Add these repository secrets (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Di federated
   identity dey only invoke di deployed agent; assign **Foundry Agent Consumer**
   for agent scope, or project scope if e dey test plenty agents. E no
   need di developer **Foundry User** role. See [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. From di **Actions** tab, run **Smoke-test hosted agents** and choose di
   `tests_file` for di lesson, then provide di matching `agent_name` and
   `project_endpoint`.

## Catalog → lesson → agent name

| Catalog | Lesson | Deploy agent as |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Intro to AI Agents](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tool Use](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Deploying Scalable Agents](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Which lessons get smoke tests?

Smoke tests dey apply to lessons wey you **deploy agent** wey person fit check im text replies
against known content. Lessons wey na concept only, dey run only locally,
or dey produce creative output wey no dey predictable, we intentionally leave dem out:

- **Lesson 17 (Creating Local AI Agents)** dey run completely for your workstation with
  Foundry Local and e **no** expose Foundry Responses endpoint, so dis
  action no apply. Check am by running di notebook locally.
- Design-pattern and theory lessons (02, 03, 06, 07, 09, 12) no get one
  deployable agent wey person fit smoke-test.

## Catalog schema (quick reference)

Each catalog na JSON document wey get top-level `tests` array. Each entry dey POST
one prompt and check di reply:

| Field | Meaning |
|-------|---------|
| `id` | Unique step identifier wey dey show for di log. |
| `description` | Purpose wey person fit understand. |
| `prompt` | Di message wey dem send to di agent. |
| `assertions.status` | Expected HTTP status (default 200). |
| `assertions.contains_any` | Pass if di reply get any of these substrings. |
| `assertions.contains_all` | Pass if di reply get every substring. |
| `assertions.contains_none` | Pass if di reply no get any of these substrings. |
| `save_response_id_as` | Save di reply id make dem use am for later multi-turn step. |
| `use_previous_response_id` | Send dis turn join saved reply id. |

Assertions dey check substring without minding uppercase or lowercase. See di
[action documentation](https://github.com/marketplace/actions/ai-smoke-test) for
di full schema, including conversation resources wey Foundry manage.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->