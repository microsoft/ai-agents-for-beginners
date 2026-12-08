# Microsoft Foundry ਵਿੱਚ ਇੱਕ ਏਜੰਟ ਬਣਾਓ

ਇਸ ਅਭਿਆਸ ਵਿੱਚ, ਤੁਸੀਂ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਇੱਕ ਪ੍ਰਾਂਪਟ ਏਜੰਟ ਬਣਾਉਂਦੇ ਹੋ ਅਤੇ ਕਾਲਪਨਿਕ ਉਡਾਣ ਜਾਣਕਾਰੀ ਨਾਲ ਇਸਦੀ ਜਾਂਚ ਕਰਦੇ ਹੋ। Foundry ਮਾਡਲ ਦਾ ਇੱਕ ਸੰਸਕਰਣ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲ ਸਟੋਰ ਕਰਦਾ ਹੈ, ਫਿਰ ਜਦੋਂ ਤੁਸੀਂ ਇਸਨੂੰ ਚਲਾਉਂਦੇ ਹੋ ਤਾਂ ਪ੍ਰਾਂਪਟ-ਏਜੰਟ ਲੂਪ ਚਲਾਉਂਦਾ ਹੈ। ਇਹ ਅਭਿਆਸ ਕਿਸੇ ਅਸਲ ਏਅਰਲਾਈਨ ਨਾਲ ਕਨੈਕਟ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਨਾ ਹੀ ਉਡਾਣਾਂ ਬੁੱਕ ਕਰਦਾ ਹੈ।

## ਪੂਰਵ-ਲੋੜਾਂ

- ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਇੱਕ ਤੈਨਾਤ ਕੀਤੇ ਚੈਟ ਮਾਡਲ ਵਾਲਾ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ।
- ਪ੍ਰੋਜੈਕਟ ਉੱਤੇ **Foundry User** ਭੂਮਿਕਾ। ਸਾਈਨ ਇਨ ਕਰਨ ਅਤੇ ਪਹੁੰਚ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ [ਕੋਰਸ ਸੈੱਟਅੱਪ](../00-course-setup/README.md) ਦੀ ਪਾਲਣਾ ਕਰੋ।
- ਤੁਹਾਡੇ ਪ੍ਰੋਜੈਕਟ ਦੇ ਖੇਤਰ ਵਿੱਚ ਉਪਲਬਧ ਮਾਡਲ ਡਿਪਲੋਇਮੈਂਟ। ਮਾਡਲ ਕਾਲਾਂ ਲਈ ਖਰਚਾ ਲੱਗ ਸਕਦਾ ਹੈ।

## ਇੱਕ ਪ੍ਰਾਂਪਟ ਏਜੰਟ ਬਣਾਓ

1. [Microsoft Foundry](https://ai.azure.com) ਖੋਲ੍ਹੋ ਅਤੇ ਆਪਣਾ ਪ੍ਰੋਜੈਕਟ ਚੁਣੋ।
2. ਪ੍ਰੋਜੈਕਟ ਦੇ ਮੁੱਖ ਪੰਨੇ ਉੱਤੇ, **ਇੱਕ ਏਜੰਟ ਬਣਾਓ** ਦੇ ਹੇਠਾਂ **ਏਜੰਟ ਬਣਾਓ** ਚੁਣੋ।
3. ਇੱਕ ਵਿਲੱਖਣ ਏਜੰਟ ਨਾਮ ਦਿਓ, ਜਿਵੇਂ ਕਿ `flight-assistant-demo`।
4. ਇੱਕ ਤੈਨਾਤ ਕੀਤਾ ਮਾਡਲ ਚੁਣੋ।
5. ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਵਰਗੀਆਂ ਹਦਾਇਤਾਂ ਸ਼ਾਮਲ ਕਰੋ:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. ਏਜੰਟ ਪਲੇਗ੍ਰਾਊਂਡ ਖੋਲ੍ਹਣ ਲਈ **ਬਣਾਓ** ਚੁਣੋ। ਜੇ ਪੁੱਛਿਆ ਜਾਵੇ ਤਾਂ ਏਜੰਟ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਇਸਨੂੰ ਸੇਵ ਕਰੋ।

## ਕਈ ਪੜਾਵਾਂ ਵਾਲੀ ਗੱਲਬਾਤ ਦੀ ਜਾਂਚ ਕਰੋ

1. ਪੁੱਛੋ: `What time does Northstar 204 depart?`
2. ਅੱਗੇਲਾ ਸਵਾਲ ਪੁੱਛੋ: `Which cities does it connect?`
3. ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਏਜੰਟ ਕਾਲਪਨਿਕ ਹਦਾਇਤਾਂ ਦੇ ਆਧਾਰ ਉੱਤੇ ਜਵਾਬ ਦਿੰਦਾ ਹੈ ਅਤੇ ਉਸੇ ਗੱਲਬਾਤ ਵਿੱਚ ਅੱਗੇਲੇ ਸਵਾਲ ਨੂੰ ਸਮਝਦਾ ਹੈ।

ਏਜੰਟ ਕੋਲ ਉਡਾਣਾਂ ਦਾ ਅਸਲ-ਸਮੇਂ ਦਾ ਡੇਟਾ ਨਹੀਂ ਹੈ। ਇਸਦੇ ਜਵਾਬ ਦਿਖਾਉਂਦੇ ਹਨ ਕਿ ਹਦਾਇਤਾਂ ਉੱਤੇ ਆਧਾਰਿਤ ਪ੍ਰਾਂਪਟ ਏਜੰਟ ਕਿਵੇਂ ਵਿਹਾਰ ਕਰਦਾ ਹੈ; ਇਹ ਯਾਤਰਾ ਸੰਬੰਧੀ ਜਾਣਕਾਰੀ ਨਹੀਂ ਹਨ।

## Microsoft Copilot harness ਪ੍ਰੀਵਿਊ ਅਜ਼ਮਾਓ

Microsoft Copilot harness ਇੱਕ **ਨਵੇਂ ਪ੍ਰਾਂਪਟ ਏਜੰਟ** ਲਈ ਵਿਕਲਪਿਕ ਰਨਟਾਈਮ ਹੈ, ਵੱਖਰੀ ਏਜੰਟ ਕਿਸਮ ਨਹੀਂ। ਪੋਰਟਲ ਵਿੱਚ ਇਸਨੂੰ ਅਜ਼ਮਾਉਣ ਲਈ, ਇੱਕ ਹੋਰ ਪ੍ਰਾਂਪਟ ਏਜੰਟ ਬਣਾਓ ਅਤੇ ਬਣਾਉਣ ਵੇਲੇ **Microsoft Copilot harness ਵਰਤੋ** ਚੁਣੋ। ਮੌਜੂਦਾ ਪ੍ਰੀਵਿਊ ਵਿੱਚ ਤੁਸੀਂ ਕਿਸੇ ਮੌਜੂਦਾ ਏਜੰਟ ਨੂੰ ਇਸ ਰਨਟਾਈਮ ਉੱਤੇ ਨਹੀਂ ਬਦਲ ਸਕਦੇ।

ਪ੍ਰੋਜੈਕਟ ਇੱਕ ਸਮਰਥਿਤ ਖੇਤਰ ਵਿੱਚ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਤਰਕ ਕਰਨ ਅਤੇ ਟੂਲ ਕਾਲ ਕਰਨ ਲਈ ਸਮਰਥਿਤ ਮਾਡਲ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਪ੍ਰੀਵਿਊ ਵਿੱਚ ਇਕਾਂਤ ਵਰਕਸਪੇਸ ਟੂਲ ਮੂਲ ਰੂਪ ਵਿੱਚ ਚਾਲੂ ਹੁੰਦੇ ਹਨ, ਜੋ ਸੇਵਾ ਅਤੇ ਸੰਗਠਨ ਦੀਆਂ ਨੀਤੀਆਂ ਦੇ ਅਧੀਨ ਹਨ। ਕਾਲਪਨਿਕ ਡੇਟਾ ਨਾਲ ਜਾਂਚ ਕਰੋ, [Copilot harness ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) ਵਿੱਚ ਪ੍ਰੀਵਿਊ ਦੀਆਂ ਸੀਮਾਵਾਂ ਵੇਖੋ, ਅਤੇ ਉਤਪਾਦਨ ਵਰਕਲੋਡਾਂ ਲਈ ਇਸ ਪ੍ਰੀਵਿਊ ਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ।

SDK ਵਾਲੇ ਤਰੀਕੇ ਲਈ, ਚੱਲਣਯੋਗ [ਪ੍ਰਾਂਪਟ-ਏਜੰਟ harness ਨਮੂਨਾ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) ਵੇਖੋ। ਇਹ ਵਿਲੱਖਣ ਨਾਮ ਵਾਲਾ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ, ਏਜੰਟ-ਸਕੋਪ ਵਾਲੇ Responses ਐਂਡਪੌਇੰਟ ਰਾਹੀਂ ਇਸਨੂੰ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਗੱਲਬਾਤ ਅਤੇ ਏਜੰਟ ਨੂੰ ਹਟਾਉਂਦਾ ਹੈ।

## ਜਦੋਂ ਤੁਹਾਨੂੰ ਆਪਣਾ ਕੋਡ ਚਾਹੀਦਾ ਹੋਵੇ ਤਾਂ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਚੁਣੋ

ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਇੱਕ ਵੱਖਰਾ ਡਿਪਲੋਇਮੈਂਟ ਤਰੀਕਾ ਹੈ: ਤੁਸੀਂ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਅਤੇ ਫਰੇਮਵਰਕ ਦਿੰਦੇ ਹੋ, ਅਤੇ Foundry ਇਸ ਤੋਂ ਬਣੀ ਸੇਵਾ ਚਲਾਉਂਦਾ ਹੈ। ਡਿਪਲੋਇਮੈਂਟ ਲਈ ਵਾਧੂ ਪ੍ਰੋਜੈਕਟ ਇਜਾਜ਼ਤਾਂ ਅਤੇ ਸੇਵਾ ਸੈੱਟਅੱਪ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ; ਇਕੱਲੀ ਪ੍ਰਾਂਪਟ-ਏਜੰਟ ਪਰਿਭਾਸ਼ਾ ਜਾਂ ਸਥਾਨਕ `ResponsesHostServer` ਕੋਡ ਨੂੰ ਤੈਨਾਤ ਨਹੀਂ ਕਰਦਾ।

ਮੌਜੂਦਾ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ਅਤੇ ਇਸਦੇ [Microsoft Agent Framework Responses ਨਮੂਨੇ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ਦੀ ਪਾਲਣਾ ਕਰੋ। ਇਸ ਵਿੱਚ ਪ੍ਰੋਜੈਕਟ ਇਜਾਜ਼ਤਾਂ, ਮਾਡਲ ਅਤੇ ਟ੍ਰੇਸਿੰਗ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ, ਡਿਪਲੋਇਮੈਂਟ, ਚਲਾਉਣ ਅਤੇ ਸਫ਼ਾਈ ਬਾਰੇ ਦੱਸਿਆ ਗਿਆ ਹੈ। ਸਥਾਨਕ ਫਰੇਮਵਰਕ ਏਜੰਟਾਂ ਅਤੇ ਤੈਨਾਤ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਅੰਤਰ ਲਈ, [ਪਾਠ 16](../16-deploying-scalable-agents/README.md) ਵੇਖੋ।

## ਸਾਫ਼-ਸਫ਼ਾਈ

ਜੇ ਹੁਣ ਲੋੜ ਨਾ ਹੋਵੇ ਤਾਂ ਸਿਰਫ਼ ਤੁਹਾਡੇ ਵੱਲੋਂ ਬਣਾਇਆ ਡੈਮੋ ਏਜੰਟ ਮਿਟਾਓ। ਸਾਂਝੇ ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਮਾਡਲ ਡਿਪਲੋਇਮੈਂਟ ਨੂੰ ਰੱਖੋ, ਜੇ ਹੋਰ ਪਾਠਾਂ ਜਾਂ ਸਿਖਿਆਰਥੀਆਂ ਵੱਲੋਂ ਉਹਨਾਂ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। SDK harness ਨਮੂਨਾ ਆਪਣੇ ਵੱਲੋਂ ਬਣਾਇਆ ਸੰਸਕਰਣ ਅਤੇ ਗੱਲਬਾਤ ਆਪਣੇ ਆਪ ਹਟਾ ਦਿੰਦਾ ਹੈ।

## ਹੋਰ ਪੜ੍ਹੋ

- [ਇੱਕ ਪ੍ਰਾਂਪਟ ਏਜੰਟ ਬਣਾਓ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry ਵਿੱਚ ਪ੍ਰਾਂਪਟ ਏਜੰਟ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [ਪ੍ਰਾਂਪਟ ਏਜੰਟਾਂ ਨਾਲ Microsoft Copilot harness ਵਰਤੋ (ਪ੍ਰੀਵਿਊ)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਤੈਨਾਤ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry ਭੂਮਿਕਾ-ਆਧਾਰਿਤ ਪਹੁੰਚ ਨਿਯੰਤਰਣ](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->