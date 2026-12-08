# ਤਬਦੀਲੀਆਂ ਦਾ ਲੌਗ

ਵਿੱਚ ਕੀਤੀਆਂ ਸਾਰੀਆਂ ਮਹੱਤਵਪੂਰਨ ਤਬਦੀਲੀਆਂ **AI Agents for Beginners** ਕੋਰਸ ਦੀ ਇਸ ਫ਼ਾਈਲ ਵਿੱਚ ਦਰਜ ਹਨ।

## [Released] — 2026-12-07

### ਸ਼ਾਮਲ ਕੀਤਾ

- **ਨਿੱਜੀ ਖਾਤੇ ਨਾਲ Azure ਵਿੱਚ ਸਾਈਨ-ਇਨ ਕਰਨ ਲਈ ਮਾਰਗਦਰਸ਼ਨ** ਵਿੱਚ [ਕੋਰਸ ਸੈੱਟਅੱਪ](./00-course-setup/README.md), ਜਿਸ ਵਿੱਚ ਟੈਨੈਂਟ ਚੁਣਨਾ, ਵਿਕਲਪਿਕ ਟੈਨੈਂਟ ਪਿੰਨ ਕਰਨਾ, Foundry ਪ੍ਰੋਜੈਕਟ ਤੱਕ ਪਹੁੰਚ, ਸੈੱਟਅੱਪ ਦੀ ਤਸਦੀਕ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਸਮੱਸਿਆਵਾਂ ਦਾ ਨਿਪਟਾਰਾ ਸ਼ਾਮਲ ਹਨ।
- **ਚੱਲਣਯੋਗ Foundry prompt-agent ਅਤੇ Copilot harness ਦੀਆਂ ਉਦਾਹਰਨਾਂ** ਪਾਠ 02 ਵਿੱਚ, prompt, hosted ਅਤੇ ਹੋਰ Microsoft agent ਕਿਸਮਾਂ ਦੀ ਤੁਲਨਾ ਕਰਨ ਵਾਲੇ ਮਾਰਗਦਰਸ਼ਨ ਦੇ ਨਾਲ।
- **ਵਿਕਲਪਿਕ remote A2A ਨਿਰਭਰਤਾਵਾਂ** ਵਿੱਚ [ਪਾਠ 11](./11-agentic-protocols/README.md)ਨੂੰ, ਡਿਫ਼ਾਲਟ ਕੋਰਸ ਇੰਸਟਾਲੇਸ਼ਨ ਤੋਂ ਵੱਖ ਰੱਖਿਆ ਗਿਆ ਹੈ, ਕਿਉਂਕਿ ਇਸਦੀ workflow notebook in-process ਸਹਿਯੋਗ ਦਿਖਾਉਂਦੀ ਹੈ।
- **ਪਾਠ 08 ਦੀ ਇੱਕੋ ਸਮੇਂ ਚੱਲਣ ਵਾਲੀ ਯਾਤਰਾ ਦੀ ਉਦਾਹਰਨ ਠੀਕ ਕੀਤੀ** ਤਾਂ ਜੋ planner ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਕੰਮ ਕਰੇ, ਹਰ streamed ਜਵਾਬ ਨੂੰ ਉਸਦੇ executor ID ਨਾਲ ਲੇਬਲ ਕੀਤਾ ਜਾਵੇ, ਅਤੇ ਗਾਈਡ notebook ਦੇ fan-out graph ਨਾਲ ਮੇਲ ਖਾਏ ਅਤੇ ਸਮਝਾਏ ਕਿ sequential dependency ਕਦੋਂ ਵਰਤਣੀ ਹੈ।

### ਬਦਲਿਆ

- **ਕੋਰਸ ਦਾ ਤਾਜ਼ਾ ਕੀਤਾ ਗਿਆ ਸੰਖੇਪ ਅਤੇ ਸਿੱਖਣ ਸਬੰਧੀ ਮਾਰਗਦਰਸ਼ਨ** ਮੁੱਖ README ਅਤੇ [Study Guide](./STUDY_GUIDE.md)ਵਿੱਚ, Foundry, ਸਿੱਧੇ Azure OpenAI ਅਤੇ local-provider ਦੇ ਰਾਹ ਸਪਸ਼ਟ ਕਰਦਿਆਂ ਅਤੇ ਪਾਠਾਂ ਦੀਆਂ ਪੂਰਵ-ਸ਼ਰਤਾਂ ਦੇ ਲਿੰਕ ਜੋੜਦਿਆਂ।
- **Foundry-ਆਧਾਰਿਤ Python Agent Framework notebooks ਲਈ ਪ੍ਰਮਾਣੀਕਰਨ ਮਿਆਰੀਕ੍ਰਿਤ ਕੀਤਾ** ਵਿਕਲਪਿਕ ਟੈਨੈਂਟ ਟਾਰਗੇਟਿੰਗ ਅਤੇ ਕਾਰਵਾਈਯੋਗ preflight ਜਾਂਚਾਂ ਸਮੇਤ Azure CLI credentials ਉੱਤੇ। ਕੋਈ live Azure ਸੈਟਿੰਗਾਂ ਜਾਂ credentials ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ।
- **ਡਿਫ਼ਾਲਟ SDK dependency pins ਅੱਪਡੇਟ ਕੀਤੇ** ਅਤੇ ਵਿਕਲਪਿਕ A2A adapter ਅਤੇ SDK ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਦਰਜ ਕੀਤਾ `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **ਪਾਠ 11 ਦੇ MCP server ਨੂੰ MCP SDK 2.x API ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ `MCPServer` API**, ਇਸਦੇ ਸਿੱਧੇ client ਨੂੰ ਤਾਜ਼ਾ ਕੀਤਾ `streamable_http_client`ਲਈ, ਅਤੇ Chainlit demo ਦੀ MCP 1.x dependency set ਨੂੰ ਵੱਖ ਰੱਖਿਆ। ਪ੍ਰੋਟੋਕੋਲ ਦਾ ਨਮੂਨਾ, ਪੁਰਾਣੀਆਂ server-initiated sampling ਜਾਂ logging notifications ਤੋਂ ਬਿਨਾਂ, progress ਅਤੇ elicitation ਦਿਖਾਉਂਦਾ ਹੈ।
- **smoke-test ਅਧਿਕਾਰ ਮਾਰਗਦਰਸ਼ਨ ਠੀਕ ਕੀਤਾ** workload identity ਲਈ, developer ਦੇ Foundry User role ਦੀ ਬਜਾਏ, Foundry Agent Consumer ਵਰਤਣ ਲਈ।

### ਤਸਦੀਕ ਅਤੇ ਸੀਮਾਵਾਂ

- ਮੌਜੂਦਾ root ਅਤੇ ਵੱਖਰੀ Chainlit dependency sets ਸਫ਼ਲਤਾਪੂਰਵਕ resolve ਹੋ ਗਈਆਂ `pip install --dry-run`; ਪ੍ਰਕਾਸ਼ਿਤ package indexes ਨੇ ਪੁਸ਼ਟੀ ਕੀਤੀ ਕਿ ਪਿੰਨ ਕੀਤੇ Agent Framework, Azure ਅਤੇ MCP ਵਰਜਨ ਮੌਜੂਦਾ ਹਨ।
- MCP event-store ਦੇ ਛੇ ਟੈਸਟ ਪਾਸ ਹੋਏ। MCP SDK 2.3.0 ਉੱਤੇ loopback integration run ਨੇ tools ਦੀ ਸੂਚੀ ਦਿੱਤੀ, elicitation ਸਵੀਕਾਰਿਆ, server ਦੇ ਤਿੰਨੇ tools ਚਲਾਏ ਅਤੇ progress callbacks ਪ੍ਰਾਪਤ ਕੀਤੇ; concurrent travel graph ਵੀ local test agents ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ Agent Framework Core 1.26.0 ਉੱਤੇ ਪਾਸ ਹੋਇਆ।
- ਪਹਿਲਾਂ ਦੀ live ਤਸਦੀਕ ਵਿੱਚ Python Agent Framework ਦੀਆਂ ਦਸ ਮੁੱਖ notebooks ਅਤੇ ਪਾਠ 02 ਦੇ prompt-agent ਅਤੇ harness ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਸਨ, ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਪੰਜ ਕੇਂਦ੍ਰਿਤ ਟੈਸਟ ਪਾਸ ਹੋਏ ਸਨ। ਇਹ ਮੌਜੂਦਾ dependency refresh ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਹੈ ਅਤੇ ਇਹ ਸਾਬਤ ਨਹੀਂ ਕਰਦੀ ਕਿ ਮੌਜੂਦਾ pins ਉੱਤੇ ਹਰ notebook ਪਾਸ ਹੁੰਦੀ ਹੈ।
- ਵਿਕਲਪਿਕ A2A package ਜੋੜੇ ਨੇ dependency ਜਾਂਚਾਂ ਅਤੇ local client ਬਣਾਉਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਪਾਸ ਕੀਤੀ। Remote A2A interoperability ਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ।
- ਨਿੱਜੀ ਖਾਤੇ ਨਾਲ ਸਾਈਨ-ਇਨ, hosted Foundry execution, Azure-ਆਧਾਰਿਤ notebook runs, ਪਾਠ 08 ਦਾ Bing connection workflow ਅਤੇ hosted-agent deployment ਦੀ live ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ; ਪਾਠ 08 ਦਾ workflow local test agents ਨਾਲ ਅਜ਼ਮਾਇਆ ਗਿਆ।
- ਕੋਈ live project ਸੈਟਿੰਗਾਂ ਜਾਂ credentials ਸ਼ਾਮਲ ਨਹੀਂ ਕੀਤੇ ਗਏ, ਅਤੇ ਅਨੁਵਾਦ ਫ਼ਾਈਲਾਂ ਨਹੀਂ ਬਦਲੀਆਂ ਗਈਆਂ।

## [Released] — 2026-12-02

### ਸ਼ਾਮਲ ਕੀਤਾ

- **Microsoft agent ਕਿਸਮਾਂ ਦਾ ਸੰਖੇਪ** ਵਿੱਚ [ਪਾਠ 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine agents ਅਤੇ Microsoft Foundry prompt, voice-based prompt ਅਤੇ hosted agents ਦੀਆਂ ਤੁਲਨਾ ਸਾਰਣੀਆਂ; Microsoft Copilot harness (ਪੂਰਵ-ਝਲਕ) runtime ਮਾਰਗਦਰਸ਼ਨ; ਚੋਣ ਗਾਈਡ ਅਤੇ ਸਮਝ ਦੀ ਜਾਂਚ ਲਈ ਤਿੰਨ ਸਵਾਲ।
- **ਆਪਸੀ ਲਿੰਕ** ਵੱਲੋਂ [ਪਾਠ 01](./01-intro-to-ai-agents/README.md), [ਪਾਠ 14](./14-microsoft-agent-framework/README.md), ਅਤੇ [ਪਾਠ 16](./16-deploying-scalable-agents/README.md), ਨਾਲ ਹੀ ਪਾਠ 12 ਅਤੇ 13 ਵਿੱਚ context engineering ਅਤੇ memory ਦੇ ਲਿੰਕ।

### ਬਦਲਿਆ

- **ਪਾਠ 02 ਦੀਆਂ ਸੇਵਾ-ਸਬੰਧੀ ਹਦਾਇਤਾਂ** ਹੁਣ Microsoft Foundry Agent Service ਵਰਤਦੀਆਂ ਹਨ (ਪਹਿਲਾਂ Azure AI Agent Service), blanket public-preview ਬਿਆਨ ਹਟਾਉਂਦੀਆਂ ਹਨ, ਕੋਰਸ ਦੇ V2 stack ਨੂੰ ਪੁਰਾਣੇ thread/run SDK ਉਦਾਹਰਨਾਂ ਤੋਂ ਵੱਖ ਕਰਦੀਆਂ ਹਨ ਅਤੇ ਮੌਜੂਦਾ ਦਸਤਾਵੇਜ਼ਾਂ ਦੇ ਲਿੰਕ ਜੋੜਦੀਆਂ ਹਨ।
- **ਪਾਠ 16 ਦੀ hosting ਬਾਰੇ ਹਦਾਇਤਾਂ** ਹੁਣ hosted agent ਵਿੱਚ ਆਪਣੀ orchestration ਸੰਭਾਲਣ ਅਤੇ prompt agent ਵਿੱਚ Foundry-ਵੱਲੋਂ ਸੰਭਾਲੀ orchestration ਵਿਚਕਾਰ ਫ਼ਰਕ ਦੱਸਦੀਆਂ ਹਨ। Microsoft Copilot harness preview ਦੀ production workloads ਲਈ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ ਕੀਤੀ ਜਾਂਦੀ।
- **ਮੌਜੂਦਾ ਸਰੋਤਾਂ ਮੁਤਾਬਕ ਕੀਤੀਆਂ ਤਬਦੀਲੀਆਂ** ਵਿੱਚ ਸਮਰਥਿਤ Microsoft 365 declarative-agent ਸਥਿਤੀਆਂ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ pro-code ਰਾਹ ਵਜੋਂ Work IQ Dev Tools ਅਤੇ standard-harness agent ਤੋਂ harness-powered agent ਬਣਾਉਣ ਲਈ Copilot Studio ਦਾ ਵਿਕਲਪ ਸ਼ਾਮਲ ਹਨ।

### ਨੋਟਸ ਅਤੇ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਸੀਮਾਵਾਂ

- Foundry ਦੇ declarative workflows ਦੀ (ਪੂਰਵ-ਝਲਕ) ਨੂੰ **1 ਦਸੰਬਰ 2026**; ਨੂੰ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ; ਸੰਖੇਪ ਹੁਣ Microsoft Agent Framework ਦੇ code-based orchestration ਅਤੇ migration ਮਾਰਗਦਰਸ਼ਨ ਵੱਲ ਸੰਕੇਤ ਕਰਦਾ ਹੈ।
- ਸਰੋਤਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਗਈ **2 ਦਸੰਬਰ 2026**. ਕੋਡ ਨਮੂਨੇ, notebooks, ਨਿਰਭਰਤਾਵਾਂ ਅਤੇ CI ਵਿੱਚ ਕੋਈ ਤਬਦੀਲੀ ਨਹੀਂ ਕੀਤੀ ਗਈ। ਅਨੁਵਾਦਾਂ ਅਤੇ ਅਨੁਵਾਦ ਕੀਤੀਆਂ ਤਸਵੀਰਾਂ ਦਾ ਕੰਮ merge ਤੋਂ ਬਾਅਦ Co-op Translator ਵੱਲੋਂ ਕੀਤਾ ਜਾਵੇਗਾ।

## [Released] — 2026-07-14

ਇਸ ਰਿਲੀਜ਼ ਵਿੱਚ ਕੋਰਸ ਨੂੰ ਹੁਣੇ-ਹੁਣੇ deprecated ਕੀਤੇ ਦੋ ਮਾਡਲਾਂ ਤੋਂ ਹਟਾਇਆ ਗਿਆ ਹੈ, ਬਾਕੀ ਪਾਠਾਂ ਦੀਆਂ notebooks ਨੂੰ stable Microsoft Agent Framework API ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ Python notebooks ਨੂੰ live Microsoft Foundry deployment ਨਾਲ ਤਸਦੀਕ ਕੀਤਾ ਗਿਆ ਹੈ।

### ਬਦਲਿਆ

- **deprecated ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ ਬੰਦ ਕੀਤੀ (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** ਦੋਵੇਂ `gpt-4.1` ਅਤੇ `gpt-4.1-mini` ਹੁਣ deprecated ਹਨ (ਪ੍ਰਕਾਸ਼ਿਤ ਰਿਟਾਇਰਮੈਂਟ ਮਿਤੀ **14 ਅਕਤੂਬਰ 2026**). ਕੋਰਸ ਵਿੱਚ ਹਰ ਹਵਾਲੇ ਨੂੰ ਬਦਲਿਆ (ਦਸਤਾਵੇਜ਼ਾਂ, `.env.example`, Python/.NET notebooks ਅਤੇ ਨਮੂਨਿਆਂ) ਦੇ ਨਾਲ, ਜੋ deprecated ਨਹੀਂ ਹੈ `gpt-5-mini`. ਪਾਠ 16 ਦੀ model-routing ਉਦਾਹਰਨ ਵਿੱਚ ਇੱਕ ਛੋਟਾ/ਵੱਡਾ ਫ਼ਰਕ ਕਾਇਮ ਰੱਖਿਆ ਗਿਆ ਹੈ, ਜਿਸ ਵਿੱਚ ਵਰਤੇ ਜਾਂਦੇ ਹਨ `gpt-5-nano` (ਛੋਟਾ) ਅਤੇ `gpt-5-mini` (ਵੱਡਾ). ਤੀਜੀ-ਧਿਰ ਦੀਆਂ vendored ਫ਼ਾਈਲਾਂ ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ਇਤਿਹਾਸਕ GitHub Models ਟੈਕਸਟ ਅਤੇ `azure-openai-to-responses` skill ਦੇ ਸਮਰੱਥਾ ਨੋਟ ਜਾਣਬੁੱਝ ਕੇ ਜਿਵੇਂ ਦੇ ਤਿਵੇਂ ਛੱਡੇ ਗਏ।
- **ਪਾਠ 14 ਦੀ handoff notebook ਨੂੰ stable API ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ਹੁਣ ਵਰਤਦੀ ਹੈ `agent_framework.orchestrations.HandoffBuilder` ਦੇ ਨਾਲ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-ਆਧਾਰਿਤ streaming, ਅਤੇ ਹਟਾਏ ਗਏ pre-1.0 `FoundryChatClient` (ਚਿੰਨ੍ਹਾਂ ਦੀ ਥਾਂ ਲੈਂਦੀ ਹੈ `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbols).
- **ਪਾਠ 14 ਦੀ human-in-the-loop notebook ਨੂੰ stable API ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ਹੁਣ ਰੁਕਦੀ ਹੈ `ctx.request_info(...)` + `@response_handler` (ਦੀ ਥਾਂ ਲੈਂਦਿਆਂ, ਹਟਾਏ ਗਏ `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), ਨਾਲ ਬਣਦੀ ਹੈ `WorkflowBuilder(start_executor=..., output_executors=[...])`, structured output ਨੂੰ ਚਲਾਉਂਦੀ ਹੈ `default_options={"response_format": ...}`, ਅਤੇ notebook ਨੂੰ ਬਿਨਾਂ ਨਿਗਰਾਨੀ ਚਲਾਉਣ ਲਈ scripted ਜਵਾਬ ਵਰਤਦੀ ਹੈ (ਬਿਨਾਂ ਰੁਕਾਵਟ ਦੇ `input()`).
- **ਵਾਤਾਵਰਨ ਦੀ ਸੰਰਚਨਾ** ([.env.example](../../.env.example)): ਮਾਡਲ deployment ਦੇ ਨਾਂ ਬਦਲ ਕੇ `gpt-5-mini`ਕੀਤੇ; ਸ਼ਾਮਲ ਕੀਤਾ `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (ਪਾਠ 16 ਦੀ routing) ਅਤੇ ਪਹਿਲਾਂ ਗੁੰਮ ਸੀ `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (ਪਾਠ 15 ਦੀ browser-use).
- **ਨਿਰਭਰਤਾਵਾਂ** ([requirements.txt](../../requirements.txt)): ਪਿੰਨ ਕੀਤਾ `agent-framework`, `agent-framework-foundry`, ਅਤੇ `agent-framework-openai` ਨੂੰ `~=1.10.0` ਇਕ-ਦੂਜੇ ਨਾਲ ਅਨੁਕੂਲ ਅਤੇ ਤਸਦੀਕ ਕੀਤੇ ਸਮੂਹ ਲਈ (1.11.0 ਵਿੱਚ ਉਹਨਾਂ ਸਤਹਾਂ ਲਈ ਪ੍ਰਯੋਗਾਤਮਕ ਤੋੜੂ ਤਬਦੀਲੀਆਂ ਹਨ ਜੋ ਇਹ ਪਾਠ ਵਰਤਦੇ ਹਨ).

### ਨੋਟਸ ਅਤੇ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਸੀਮਾਵਾਂ

- **live Microsoft Foundry ਨਾਲ ਤਸਦੀਕ ਕੀਤਾ.** Python notebooks ਨੂੰ ਬਿਨਾਂ UI ਦੇ ਚਲਾਇਆ ਗਿਆ `nbconvert` ਇੱਕ Microsoft Foundry project ਉੱਤੇ, ਜਿਸ ਵਿੱਚ ਵਰਤਿਆ ਗਿਆ `gpt-5-mini` (ਅਤੇ `gpt-5-nano` ਪਾਠ 16 ਦੀ routing ਲਈ). ਆਪਣੇ project ਵਿੱਚ ਇਸਦੇ ਸਮਾਨ, non-deprecated ਮਾਡਲ deploy ਕਰੋ; notebooks deployment ਦਾ ਨਾਂ ਇੱਥੋਂ ਪੜ੍ਹਦੀਆਂ ਹਨ `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **ਕੁਝ ਪਾਠਾਂ ਲਈ ਹਾਲੇ ਵੀ ਵਾਧੂ ਸਰੋਤ ਲੋੜੀਂਦੇ ਹਨ.** ਪਾਠ 05 ਲਈ Azure AI Search ਲੋੜੀਂਦਾ ਹੈ; ਪਾਠ 08 ਦੇ Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) ਲਈ Bing connection ਅਤੇ Microsoft Foundry Agent Service ਦੇ hosted tools ਚਾਹੀਦੇ ਹਨ; ਪਾਠ 13 ਦੇ (Cognee) ਅਤੇ ਪਾਠ 17 ਦੇ (Foundry Local) ਲਈ ਆਪਣੇ runtime ਲੋੜੀਂਦੇ ਹਨ।

## [Released] — 2026-07-13

ਇਸ ਰਿਲੀਜ਼ ਵਿੱਚ deployment ਦੇ ਪੂਰੇ ਪੜਾਅ ਨੂੰ ਮੁਕੰਮਲ ਕਰਨ ਵਾਲੇ ਦੋ ਨਵੇਂ ਪਾਠ ਸ਼ਾਮਲ ਹਨ — agents ਨੂੰ ਵਧਾ ਕੇ Microsoft Foundry ਤੱਕ ਲਿਜਾਣਾ ਅਤੇ ਘਟਾ ਕੇ ਇੱਕ workstation ਤੱਕ ਲਿਆਉਣਾ — ਨਾਲ ਹੀ ਇੱਕ smoke-test pipeline, ਤਾਜ਼ਾ ਕੀਤਾ ਕੋਰਸ ਨੈਵੀਗੇਸ਼ਨ, ਸਿੱਖਿਆਰਥੀਆਂ ਲਈ ਨਵੇਂ ਹੁਨਰ ਅਤੇ ਅੱਪਡੇਟ ਕੀਤੀ ਬ੍ਰਾਂਡਿੰਗ।

### ਸ਼ਾਮਲ ਕੀਤਾ

- **ਪਾਠ 16 — Microsoft Foundry ਨਾਲ ਵਧਣਯੋਗ Agents ਤੈਨਾਤ ਕਰਨਾ.** ਨਵਾਂ ਪਾਠ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ਅਤੇ ਚੱਲਣਯੋਗ notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ਇੱਕ production ਗਾਹਕ-ਸਹਾਇਤਾ agent ਬਣਾਉਣਾ (tools, RAG, memory, model routing, response caching, ਮਨੁੱਖੀ ਮਨਜ਼ੂਰੀ, evaluation gate ਅਤੇ OpenTelemetry tracing)ਦੇ ਨਾਲ, ਵਿਕਾਸ/ਤੈਨਾਤੀ/runtime ਦੇ Mermaid ਚਿੱਤਰ, ਸਮਝ ਦੀ ਜਾਂਚ, ਇੱਕ ਅਸਾਈਨਮੈਂਟ ਅਤੇ ਇੱਕ ਚੁਣੌਤੀ।
- **ਪਾਠ 17 — Foundry Local ਅਤੇ Qwen ਨਾਲ Local AI Agents ਬਣਾਉਣਾ.** ਨਵਾਂ ਪਾਠ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ਅਤੇ notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) ਪੂਰੀ ਤਰ੍ਹਾਂ ਡਿਵਾਈਸ ਉੱਤੇ ਚੱਲਣ ਵਾਲਾ engineering assistant ਬਣਾਉਣਾ (Foundry Local ਰਾਹੀਂ Qwen function calling, sandbox ਕੀਤੇ file tools, Chroma ਨਾਲ local RAG ਅਤੇ ਵਿਕਲਪਿਕ local MCP)ਦੇ ਨਾਲ, ਸਿਰਫ਼ local / local-RAG / tool-calling ਚਿੱਤਰ, ਸਮਝ ਦੀ ਜਾਂਚ, ਇੱਕ ਅਸਾਈਨਮੈਂਟ ਅਤੇ ਇੱਕ ਚੁਣੌਤੀ।
- **Smoke-test pipeline.** ਨਵਾਂ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ਦੇ ਨਾਲ, ਤੈਨਾਤ ਕੀਤੇ ਜਾ ਸਕਣ ਵਾਲੇ agents ਲਈ ਪਾਠ 01, 04, 05 ਅਤੇ 16 ਅਧੀਨ ਪ੍ਰਤੀ-ਪਾਠ catalogs। ਇੱਕ index README ਹਰ catalog ਨੂੰ ਇਸਦੇ ਪਾਠ ਅਤੇ hosted-agent ਦੇ ਨਾਂ ਨਾਲ ਜੋੜਦੀ ਹੈ। ਪਾਠ 16 ਵਿੱਚ "ਤੈਨਾਤ ਕੀਤੇ Agent ਦੀ Smoke Tests ਨਾਲ ਤਸਦੀਕ" ਭਾਗ ਸ਼ਾਮਲ ਕੀਤਾ ਗਿਆ; ਪਾਠ 01 [tests/](./tests/README.md) ਦੇ ਅਧੀਨ/04/05 ਵਿੱਚ smoke-test ਦਾ ਵਿਕਲਪਿਕ ਲਿੰਕ ਸ਼ਾਮਲ ਕੀਤਾ ਗਿਆ।
- **ਸਿੱਖਿਆਰਥੀਆਂ ਦੇ ਹੁਨਰ.** ਦੇ ਅਧੀਨ ਨਵੇਂ Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (ਪਾਠ 16 ਅਤੇ 17 ਦੇ ਮਾਰਗਦਰਸ਼ਨ ਨੂੰ ਪੈਕੇਜ ਕਰਦੇ ਹਨ), ਅਤੇ [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (live Microsoft Foundry ਦੇ ਵਿਰੁੱਧ notebook ਨਮੂਨਿਆਂ ਦੀ ਤਸਦੀਕ ਕਿਵੇਂ ਕਰਨੀ ਹੈ / Azure OpenAI ਸੈੱਟਅੱਪ).
- **Notebook ਤਸਦੀਕ runner.** ਨਵੀਂ [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ਜੋ ਹਰ Python notebook ਨੂੰ ਬਿਨਾਂ UI ਦੇ ਚਲਾਉਂਦੀ ਹੈ `nbconvert` ਅਤੇ PASS/FAIL ਮੈਟ੍ਰਿਕਸ (ਅਤੇ `results.json`)ਛਾਪਦੀ ਹੈ। ਇਹ ਆਪਣੇ-ਆਪ repo root ਅਤੇ Python ਲੱਭਦੀ ਹੈ, ਕੋਰਸ ਤੋਂ ਬਾਹਰ ਦੀਆਂ notebooks ਨੂੰ ਬਾਹਰ ਰੱਖਦੀ ਹੈ (`.venv`, `site-packages`, `translations`, skill template assets) ਅਤੇ `.NET` ਡਿਫ਼ਾਲਟ ਤੌਰ 'ਤੇ notebooks ਨੂੰ, ਅਤੇ ਸਮਰਥਨ ਕਰਦੀ ਹੈ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, ਅਤੇ `-Python`.
- **ਕੋਰਸ ਨੈਵੀਗੇਸ਼ਨ.** ਜੋੜੇ ਗਏ ਪਿਛਲੇ/ਪਾਠ 11–15 ਲਈ ਅਗਲੇ ਪਾਠ ਦੇ ਲਿੰਕ (ਜੋ ਪਹਿਲਾਂ ਗੁੰਮ ਸਨ) ਤਾਂ ਜੋ ਪੂਰਾ ਕੋਰਸ ਦੋਵੇਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ 00 → 18 ਤੱਕ ਜੁੜ ਜਾਵੇ।
- **ਨਵੇਂ thumbnails.** ਪਾਠ 16 ਅਤੇ 17 ਲਈ ਪਾਠ thumbnails, ਨਾਲ ਹੀ repository ਦੀ ਤਾਜ਼ਾ ਕੀਤੀ social image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ਹੁਣ ਦੋ ਨਵੇਂ ਪਾਠਾਂ ਦਾ ਪ੍ਰਚਾਰ ਕਰਦੀ ਹੈ ਅਤੇ `aka.ms/ai-agents-beginners` URL).
- **ਨਿਰਭਰਤਾਵਾਂ** ([requirements.txt](../../requirements.txt)): ਸ਼ਾਮਲ ਕੀਤਾ `foundry-local-sdk` ਅਤੇ `chromadb` ਪਾਠ 17 ਲਈ।

### ਬਦਲਿਆ

- **ਮੁੱਖ [README.md](./README.md)** ਪਾਠ ਸਾਰਣੀ: ਪਾਠ 16 ਅਤੇ 17 ਹੁਣ ਆਪਣੀ ਸਮੱਗਰੀ ਵੱਲ ਲਿੰਕ ਕਰਦੇ ਹਨ (ਜਿਨ੍ਹਾਂ ਲਈ ਪਹਿਲਾਂ "ਜਲਦੀ ਆ ਰਿਹਾ ਹੈ" ਲਿਖਿਆ ਸੀ); repository ਦੀ ਤਸਵੀਰ ਦਾ ਵਰਜਨ ਅੱਪਡੇਟ ਕਰਕੇ `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: ਪਾਠ-ਦਰ-ਪਾਠ ਗਾਈਡ ਅਤੇ ਸਿੱਖਣ ਦੇ ਰਾਹਾਂ ਵਿੱਚ ਪਾਠ 16 ਅਤੇ 17 ਸ਼ਾਮਲ ਕੀਤੇ, ਅਤੇ "ਤੈਨਾਤ ਕੀਤੇ Agents ਦੀ Smoke Tests ਨਾਲ ਤਸਦੀਕ" ਭਾਗ ਜੋੜਿਆ।
- **[AGENTS.md](./AGENTS.md)**: ਪਾਠਾਂ ਦੀ ਗਿਣਤੀ ਅੱਪਡੇਟ ਕੀਤੀ/ਵੇਰਵਾ (00–18), smoke-testing ਤਸਦੀਕ ਭਾਗ ਸ਼ਾਮਲ ਕੀਤਾ ਅਤੇ ਪਾਠ 16/17 ਦੇ sample-naming ਉਦਾਹਰਨਾਂ ਜੋੜੀਆਂ।
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "ਪਿਛਲਾ ਪਾਠ" ਹੁਣ ਪਾਠ 17 ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੈ (ਪਹਿਲਾਂ ਪਾਠ 15 ਸੀ), ਜਿਸ ਨਾਲ ਲੜੀ ਪੂਰੀ ਹੁੰਦੀ ਹੈ।
- **ਗੈਰ-ਬਰਤਰਫ਼ ਕੀਤੇ ਮਾਡਲਾਂ ਲਈ ਮਾਡਲ ਹਵਾਲਿਆਂ ਨੂੰ ਮਿਆਰੀ ਬਣਾਇਆ.** ਸਾਰੇ `gpt-4o` / `gpt-4o-mini` ਕੋਰਸ ਵਿੱਚਲੇ ਹਵਾਲਿਆਂ ਨੂੰ (ਦਸਤਾਵੇਜ਼ਾਂ, `.env.example`Python/.NET ਨੋਟਬੁੱਕਾਂ ਅਤੇ ਨਮੂਨਿਆਂ) ਨਾਲ `gpt-4.1-mini` — `gpt-4o` (ਸਾਰੇ ਵਰਜਨਾਂ) 2026 ਵਿੱਚ ਬੰਦ ਹੋ ਰਿਹਾ ਹੈ। ਪਾਠ 16 ਦੀ ਮਾਡਲ-ਰੂਟਿੰਗ ਉਦਾਹਰਨ ਛੋਟੇ/ਵੱਡੇ ਦੇ ਅੰਤਰ ਨੂੰ ਵਰਤਦੀ ਹੈ `gpt-4.1-mini` (ਛੋਟੇ) ਅਤੇ `gpt-4.1` (ਵੱਡੇ)। Python ਨੋਟਬੁੱਕਾਂ ਹੁਣ ਮਾਡਲ ਦਾ ਨਾਮ ਕੋਡ ਵਿੱਚ ਸਿੱਧਾ ਲਿਖਣ ਦੀ ਬਜਾਏ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਤੋਂ ਮਾਡਲ ਚੁਣਦੀਆਂ ਹਨ (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) ।

### ਨੋਟਸ ਅਤੇ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਸੀਮਾਵਾਂ

- **ਸਮੋਕ-ਟੈਸਟ ਅਧਿਕਾਰ.** Azure OIDC ਸੀਕ੍ਰੇਟਾਂ ਦੀ ਸੰਰਚਨਾ ਕਰੋ (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ਅਤੇ ਵਰਕਲੋਡ ਆਈਡੈਂਟਿਟੀ ਨੂੰ ਇਹ ਭੂਮਿਕਾ ਦਿਓ **Foundry Agent Consumer** ਹਰੇਕ ਟਾਰਗੇਟ ਏਜੰਟ ਉੱਤੇ, ਜਾਂ ਕਈ ਏਜੰਟਾਂ ਦੀ ਜਾਂਚ ਵੇਲੇ ਪ੍ਰੋਜੈਕਟ ਪੱਧਰ ਉੱਤੇ। ਵਰਕਫਲੋ ਆਈਡੈਂਟਿਟੀ ਨੂੰ ਡਿਵੈਲਪਰ ਦੀ **Foundry User** ਭੂਮਿਕਾ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। ਵੇਖੋ [ਟੈਸਟਾਂ/README.md](./tests/README.md).
- **ਪਾਠ 17 ਸਿਰਫ਼ ਲੋਕਲ ਤੌਰ 'ਤੇ ਚੱਲਦਾ ਹੈ.** ਇਸਦਾ Foundry Responses ਐਂਡਪੌਇੰਟ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਸਮੋਕ-ਟੈਸਟ ਕਾਰਵਾਈ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦੀ; ਇਸਦੀ ਪੁਸ਼ਟੀ ਆਪਣੀ ਵਰਕਸਟੇਸ਼ਨ ਉੱਤੇ ਨੋਟਬੁੱਕ ਚਲਾ ਕੇ ਕਰੋ।

## [Released] — 2026-07-06

ਇਹ ਰਿਲੀਜ਼ ਕੋਰਸ ਨੂੰ **Azure OpenAI Responses API**, ਉੱਤੇ ਉਤਪਾਦ ਦੇ ਨਾਮ ਮਿਆਰੀ ਬਣਾਉਂਦੀ ਹੈ **Microsoft Foundry** ਅਤੇ **Microsoft Agent Framework (MAF)**, ਵੱਲ ਮਾਈਗ੍ਰੇਟ ਕਰਦੀ ਹੈ, GitHub Models ਨੂੰ ਬੰਦ ਕਰਦੀ ਹੈ, SDK ਵਰਜਨ ਅੱਪਡੇਟ ਕਰਦੀ ਹੈ ਅਤੇ ਲੋਕਲ ਮਾਡਲਾਂ ਤੇ Foundry ਉੱਤੇ ਹੋਰ ਫਰੇਮਵਰਕਾਂ ਦੀ ਹੋਸਟਿੰਗ ਬਾਰੇ ਨਵੀਂ ਸਮੱਗਰੀ ਜੋੜਦੀ ਹੈ।

### ਸ਼ਾਮਲ ਕੀਤਾ

- **ਮਾਈਗ੍ਰੇਸ਼ਨ ਸਕਿੱਲ** — ਇੰਸਟਾਲ ਕੀਤਾ [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (ਤੋਂ [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ਵਿੱਚ `.agents/skills/`, ਇਸਦੇ ਹਵਾਲਿਆਂ ਅਤੇ ਸਕੈਨਰ ਸਕ੍ਰਿਪਟ ਸਮੇਤ।
- **Foundry Local (ਡਿਵਾਈਸ ਉੱਤੇ ਮਾਡਲ ਚਲਾਓ)** — "ਵਿਕਲਪੀ ਪ੍ਰਦਾਤਾ: Foundry Local" ਨਾਮ ਦਾ ਨਵਾਂ ਭਾਗ [00-course-setup/README.md](./00-course-setup/README.md) ਵਿੱਚ ਸ਼ਾਮਲ ਕੀਤਾ ਗਿਆ, ਜਿਸ ਵਿੱਚ ਇੰਸਟਾਲੇਸ਼ਨ (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`ਅਤੇ ਜੋੜਨ ਦਾ ਤਰੀਕਾ `FoundryLocalManager` Microsoft Agent Framework ਨਾਲ `OpenAIChatClient`.
- **LangChain ਏਜੰਟਾਂ ਦੀ ਹੋਸਟਿੰਗ / Microsoft Foundry ਉੱਤੇ LangGraph ਏਜੰਟਾਂ ਦੀ** — ਨਵਾਂ ਭਾਗ [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ਦੇ ਨਾਲ ਚਲਾਉਣਯੋਗ ਨਮੂਨਾ [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ਵਰਤਦਾ ਹੋਇਆ `langchain-azure-ai[hosting]` ਅਤੇ `ResponsesHostServer` (ਪ੍ਰੋਟੋਕੋਲ `/responses` ਦੇ)ਆਧਾਰ 'ਤੇ [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — "ਅਸਲ-ਦੁਨੀਆ ਦੀ ਉਦਾਹਰਨ: Microsoft Project Opal" ਨਾਮ ਦਾ ਨਵਾਂ ਭਾਗ [15-browser-use/README.md](./15-browser-use/README.md) ਵਿੱਚ, Opal ਨੂੰ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਕੰਪਿਊਟਰ-ਵਰਤੋਂ ਏਜੰਟ ਵਜੋਂ ਪੇਸ਼ ਕਰਦਾ ਅਤੇ ਇਸਨੂੰ ਕੋਰਸ ਦੇ ਸੰਕਲਪਾਂ ਨਾਲ ਜੋੜਦਾ ਹੈ (ਮਨੁੱਖ-ਵੱਲੋਂ-ਨਿਗਰਾਨੀ, ਭਰੋਸਾ/ਸੁਰੱਖਿਆ, ਯੋਜਨਾਬੰਦੀ, Skills).
- **ਪਾਠ 02 ਦਾ ਦੂਜਾ Python ਨਮੂਨਾ** — ਸ਼ਾਮਲ ਕੀਤਾ [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("ਬਦਲਾਅ" ਵੇਖੋ — ਪੁਰਾਣੀ Semantic Kernel ਨੋਟਬੁੱਕ ਤੋਂ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ ਗਿਆ) ਅਤੇ ਪਾਠ ਦੀ README ਵਿੱਚ ਇਸਦਾ ਲਿੰਕ ਜੋੜਿਆ।
- **ਮਾਡਲ ਅਤੇ ਪ੍ਰਦਾਤਾ** ਭਾਗ ਸ਼ਾਮਲ ਕੀਤਾ ਗਿਆ [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### ਬਦਲਾਅ

- **Chat Completions → Responses API (Python).** ਜਿਹੜੇ ਨਮੂਨੇ ਮਾਡਲ ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਦੇ ਸਨ, ਉਹਨਾਂ ਨੂੰ Chat Completions ਤੋਂ Responses API ਵੱਲ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ ਗਿਆ (`client.responses.create(input=..., store=False)`, `resp.output_text`), ਸਥਿਰ Azure OpenAI ਐਂਡਪੌਇੰਟ ਦੇ ਨਾਲ `OpenAI` ਕਲਾਇੰਟ ਵਰਤਦੇ ਹੋਏ `/openai/v1/` ਐਂਡਪੌਇੰਟ (ਨਹੀਂ `api_version`)। ਪ੍ਰਭਾਵਿਤ ਨਮੂਨਿਆਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ਫੰਕਸ਼ਨ-ਕਾਲਿੰਗ ਦੀ ਪੂਰੀ ਵਿਆਖਿਆ (— ਟੂਲ ਸਕੀਮਾ ਨੂੰ Responses ਫਾਰਮੈਟ ਵਿੱਚ ਸਮਤਲ ਕੀਤਾ ਗਿਆ, ਟੂਲ ਦੇ ਨਤੀਜੇ ਇਸ ਤਰ੍ਹਾਂ ਵਾਪਸ ਕੀਤੇ ਜਾਂਦੇ ਹਨ `function_call_output`, `max_output_tokens`, ਆਦਿ।).
- **GitHub Models → Azure OpenAI.** GitHub Models ਨੂੰ ਬੰਦ ਕੀਤਾ ਜਾ ਰਿਹਾ ਹੈ (ਜੋ ਜੁਲਾਈ **2026**) ਵਿੱਚ ਬੰਦ ਹੋ ਰਿਹਾ ਹੈ ਅਤੇ Responses API ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ। GitHub Models ਵਾਲੇ ਸਾਰੇ ਕੋਡ ਮਾਰਗਾਂ ਨੂੰ Azure OpenAI ਵਿੱਚ ਬਦਲਿਆ ਗਿਆ / Python ਅਤੇ .NET ਦੇ ਨਮੂਨਿਆਂ ਵਿੱਚ Microsoft Foundry ਦੇ ਨਾਲ:
  - Python: ਪਾਠ 08 ਦੇ ਵਰਕਫਲੋ ਨੋਟਬੁੱਕ (`01`–`03`), ਪਾਠ 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + ਨਾਲ ਆਉਂਦੇ `.md` ਦਸਤਾਵੇਜ਼, ਅਤੇ ਪਾਠ 08 ਦੀਆਂ dotNET ਵਰਕਫਲੋ ਨੋਟਬੁੱਕਾਂ/`.md` (`01`–`03`) ਹੁਣ ਵਰਤਦੀਆਂ ਹਨ `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ਦੇ ਨਾਲ `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** ਪੁਰਾਣੇ `02-semantic-kernel.ipynb` ਨੂੰ Azure OpenAI ਦੇ ਨਾਲ Microsoft Agent Framework ਵਰਤਣ ਲਈ ਮੁੜ ਲਿਖਿਆ ਗਿਆ (Responses API) ਅਤੇ ਇਸਦਾ ਨਾਮ ਬਦਲ ਕੇ ਇਹ ਰੱਖਿਆ ਗਿਆ `02-python-agent-framework-azure-openai.ipynb`.
- **ਇਸ ਉੱਤੇ ਮਿਆਰੀਕਰਨ ਕੀਤਾ `FoundryChatClient` + `as_agent`.** README ਅਤੇ ਨੋਟਬੁੱਕ ਕੋਡ ਵਿੱਚ ਜਿੱਥੇ ਹਵਾਲਾ ਦਿੱਤਾ ਗਿਆ ਸੀ `AzureAIProjectAgentProvider` ਉੱਥੇ ਪਾਠ 01 ਅਤੇ ਫਰੇਮਵਰਕ ਦੇ ਆਪਣੇ ਨਮੂਨਿਆਂ ਵਿੱਚ ਵਰਤੇ ਜਾਂਦੇ ਅਧਿਕਾਰਤ ਤਰੀਕੇ ਨੂੰ ਮਿਆਰੀ ਬਣਾਇਆ ਗਿਆ: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` ਦੇ ਨਾਲ `provider.as_agent(...)`। ਪਾਠ 02–14 ਦੀਆਂ README ਫ਼ਾਈਲਾਂ ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਅੱਪਡੇਟ ਕੀਤਾ ਗਿਆ (ਜਿਵੇਂ ਕਿ ਪਾਠ 13 ਦੀ ਮੈਮੋਰੀ, ਪਾਠ 14 ਦੀਆਂ ਸਾਰੀਆਂ ਨੋਟਬੁੱਕਾਂ, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ਉਤਪਾਦ ਦੇ ਨਾਮ.** ਅੰਗਰੇਜ਼ੀ ਸਮੱਗਰੀ ਵਿੱਚ ਹਰ ਥਾਂ ਬਦਲੇ ਗਏ:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (ਅਣਬਦਲੇ: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" ਅਤੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਦੇ ਨਾਮ।)
- **ਨਿਰਭਰਤਾਵਾਂ** ([requirements.txt](../../requirements.txt)):
  - ਨਿਰਧਾਰਤ ਕੀਤਾ `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - ਨਿਰਧਾਰਤ ਕੀਤਾ `openai>=1.108.1` (Responses API ਲਈ ਘੱਟੋ-ਘੱਟ ਸੰਸਕਰਣ).
  - ਹਟਾਇਆ `azure-ai-inference` (ਇਹ ਸਿਰਫ਼ ਮਾਈਗ੍ਰੇਟ ਕੀਤੇ GitHub Models ਨਮੂਨਿਆਂ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਸੀ).
- **ਵਾਤਾਵਰਣ ਸੰਰਚਨਾ** ([.env.example](../../.env.example)): GitHub Models ਵੇਰੀਏਬਲ ਹਟਾਏ (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); ਸ਼ਾਮਲ ਕੀਤੇ `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, ਅਤੇ ਵਿਕਲਪੀ `AZURE_OPENAI_API_KEY`; ਨਾਮਾਂ ਨੂੰ Microsoft Foundry ਮੁਤਾਬਕ ਅੱਪਡੇਟ ਕੀਤਾ।
- **ਦਸਤਾਵੇਜ਼** — ਅੱਪਡੇਟ ਕੀਤੇ [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), ਅਤੇ [STUDY_GUIDE.md](./STUDY_GUIDE.md) ਉਪਰੋਕਤ ਲਈ (ਸੈੱਟਅੱਪ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ, ਪੁਸ਼ਟੀਕਰਨ ਸਨਿੱਪਟ, ਪ੍ਰਦਾਤਾ ਬਾਰੇ ਹਦਾਇਤਾਂ, ਨਾਮਕਰਨ).

### ਹਟਾਇਆ

- ਸੈੱਟਅੱਪ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚੋਂ GitHub Models ਦੀ ਸ਼ੁਰੂਆਤੀ ਸੰਰਚਨਾ ਦੇ ਕਦਮ ਅਤੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ (ਜਿਨ੍ਹਾਂ ਦੀ ਥਾਂ Azure OpenAI / Microsoft Foundry).

### ਸੁਰੱਖਿਆ / ਪਰਦੇਦਾਰੀ (ਜਨਤਕ-ਸਾਂਝਾਕਰਨ ਦੀ ਸਫ਼ਾਈ)

- Jupyter ਨੋਟਬੁੱਕਾਂ ਦੇ ਚਲਾਉਣ ਦੇ ਨਤੀਜੇ ਸਾਫ਼ ਕੀਤੇ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਅਸਲੀ **Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ID**, ਰਿਸੋਰਸ-ਗਰੁੱਪ / ਰਿਸੋਰਸ ਦੇ ਨਾਮ ਅਤੇ Bing ਕਨੈਕਸ਼ਨ ID, ਨਾਲ ਹੀ ਡਿਵੈਲਪਰ ਦੇ **ਲੋਕਲ ਫ਼ਾਈਲ ਮਾਰਗ ਅਤੇ ਯੂਜ਼ਰਨਾਮ**, ਵਿੱਚੋਂ ਲੀਕ ਹੋਏ ਸਨ:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ਪੁਸ਼ਟੀ ਕੀਤੀ ਕਿ ਟ੍ਰੈਕ ਕੀਤੀ ਅੰਗਰੇਜ਼ੀ ਸਮੱਗਰੀ ਵਿੱਚ ਹੁਣ ਕੋਈ API ਕੁੰਜੀਆਂ, ਟੋਕਨ, ਸਬਸਕ੍ਰਿਪਸ਼ਨ ID ਜਾਂ ਨਿੱਜੀ ਮਾਰਗ ਨਹੀਂ ਹਨ (ਜਿਹੜੇ `GITHUB_TOKEN` ਹਵਾਲੇ ਹਾਲੇ ਬਾਕੀ ਹਨ, ਉਹ ਵਰਕਫਲੋਜ਼ ਵਿੱਚ GitHub Actions ਟੋਕਨ ਅਤੇ ਪਾਠ 11 ਦੇ ਸੈੱਟਅੱਪ ਵਿੱਚ GitHub MCP ਸਰਵਰ PAT ਹਨ — ਦੋਵੇਂ ਜਾਇਜ਼ ਹਨ ਅਤੇ GitHub Models ਨਾਲ ਸੰਬੰਧਿਤ ਨਹੀਂ ਹਨ).

### ਨੋਟਸ ਅਤੇ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਸੀਮਾਵਾਂ

- **ਚਲਾਏ ਨਹੀਂ ਗਏ/ਕੰਪਾਇਲ ਨਹੀਂ ਕੀਤੇ ਗਏ.** ਇਹ API ਅਤੇ ਨਾਮਕਰਨ ਦੀ ਸ਼ੁੱਧਤਾ ਲਈ ਅੱਪਡੇਟ ਕੀਤੇ ਗਏ ਸਿੱਖਿਆਤਮਕ ਨਮੂਨੇ ਹਨ/; ਇਨ੍ਹਾਂ ਨੂੰ ਲਾਈਵ Azure ਸਰੋਤਾਂ ਨਾਲ ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ, ਅਤੇ ਇਸ ਵਾਤਾਵਰਣ ਵਿੱਚ .NET ਨਮੂਨੇ ਕੰਪਾਇਲ ਨਹੀਂ ਕੀਤੇ ਗਏ। ਆਪਣੇ Microsoft Foundry / Azure OpenAI ਡਿਪਲੌਇਮੈਂਟ ਨਾਲ ਜਾਂਚ ਕਰੋ।
- **ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਵਿੱਚ Responses API ਦਾ ਸਮਰਥਨ ਲਾਜ਼ਮੀ ਹੈ.** ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਡਿਪਲੌਇਮੈਂਟ ਵਰਤੋ `gpt-4.1-mini`, `gpt-4.1`, ਜਾਂ ਕੋਈ `gpt-5.x` ਮਾਡਲ। ਪੁਰਾਣੇ ਮਾਡਲ Responses ਦੀਆਂ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ, ਪਰ ਹਰ ਵਿਸ਼ੇਸ਼ਤਾ ਦਾ ਨਹੀਂ।
- **ਏਜੰਟ-ਫਰੇਮਵਰਕ ਵਰਜਨ.** ਨਮੂਨੇ ਨਵੀਨਤਮ MAF ਨੂੰ ਟਾਰਗੇਟ ਕਰਦੇ ਹਨ (`>=1.10.0`)। ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਅਧਿਕਾਰਤ ਕਾਲ ਇਹ ਹੈ `client.as_agent(...)`; API ਦੀ ਪੁਸ਼ਟੀ ਫਰੇਮਵਰਕ ਦੇ ਪ੍ਰਕਾਸ਼ਿਤ ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ ਇੰਸਟਾਲ ਕੀਤੇ ਬਿਲਡ ਨਾਲ ਕੀਤੀ ਗਈ। ਜੇ ਤੁਸੀਂ ਕੋਈ ਹੋਰ ਵਰਜਨ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹੋ, ਤਾਂ ਵਿਧੀਆਂ ਦੀ ਉਪਲਬਧਤਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ (`as_agent` ਦੇ ਮੁਕਾਬਲੇ `create_agent`).
- **ਪਾਠ 08 ਦਾ ਵਰਕਫਲੋ ਨੋਟਬੁੱਕ 04** ਜਾਣ-ਬੁੱਝ ਕੇ `AzureAIAgentClient` (ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ `agent-framework-azure-ai`) ਕਿਉਂਕਿ ਇਹ Microsoft Foundry Agent Service ਦੇ ਹੋਸਟ ਕੀਤੇ ਟੂਲ ਵਰਤਦਾ ਹੈ (Bing grounding, code interpreter); ਇਹ ਪਹਿਲਾਂ ਹੀ Responses-ਆਧਾਰਿਤ ਹੈ।
- **..NET ਦਾ ਡਿਫ਼ਾਲਟ ਡਿਪਲੌਇਮੈਂਟ.** ਪਾਠ 08 ਦੇ .NET ਵਰਕਫਲੋ ਦੇ ਦੋ ਨਮੂਨਿਆਂ ਵਿੱਚ ਪਹਿਲਾਂ ਇੱਕ ਖ਼ਾਸ ਮਾਡਲ ਦਾ ਨਾਮ ਕੋਡ ਵਿੱਚ ਸਿੱਧਾ ਲਿਖਿਆ ਹੋਇਆ ਸੀ; ਹੁਣ ਉਹ ਡਿਫ਼ਾਲਟ ਵਜੋਂ ਇਹ ਵਰਤਦੇ ਹਨ `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)। ਜੇ ਕੋਈ ਨਮੂਨਾ ਮਲਟੀਮੋਡਲ/ਵਿਜ਼ਨ ਇਨਪੁੱਟ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ, ਤਾਂ `AZURE_OPENAI_DEPLOYMENT` ਨੂੰ ਢੁਕਵੇਂ ਮਾਡਲ ਉੱਤੇ ਸੈੱਟ ਕਰੋ।
- **Foundry Local** OpenAI-ਅਨੁਕੂਲ **Chat Completions** ਐਂਡਪੌਇੰਟ ਦਿੰਦਾ ਹੈ ਅਤੇ ਲੋਕਲ ਵਿਕਾਸ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ; ਪੂਰੀ Responses API ਵਿਸ਼ੇਸ਼ਤਾ-ਸੈੱਟ ਲਈ Azure OpenAI / Microsoft Foundry ਵਰਤੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->