# Microsoft Foundry ਵਿੱਚ ਇੱਕ ਏਜੰਟ ਬਣਾਓ

ਇਸ ਅਭਿਆਸ ਵਿੱਚ, ਤੁਸੀਂ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਇੱਕ ਪ੍ਰੋਂਪਟ ਏਜੰਟ ਬਣਾਉਂਦੇ ਹੋ ਅਤੇ ਕਾਲਪਨਿਕ ਉਡਾਣ ਜਾਣਕਾਰੀ ਨਾਲ ਇਸ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹੋ। Foundry ਮਾਡਲ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲਾਂ ਦਾ ਇੱਕ ਸੰਸਕਰਣ ਸੰਭਾਲਦਾ ਹੈ, ਫਿਰ ਤੁਹਾਡੇ ਇਸਨੂੰ ਚਲਾਉਣ 'ਤੇ ਪ੍ਰੋਂਪਟ-ਏਜੰਟ ਲੂਪ ਚਲਾਉਂਦਾ ਹੈ। ਇਹ ਅਭਿਆਸ ਕਿਸੇ ਅਸਲੀ ਏਅਰਲਾਈਨ ਨਾਲ ਕਨੈਕਟ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਨਾ ਹੀ ਉਡਾਣਾਂ ਬੁੱਕ ਕਰਦਾ ਹੈ।

## ਪੂਰਵ-ਲੋੜਾਂ

- ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਤੈਨਾਤ ਕੀਤੇ ਚੈਟ ਮਾਡਲ ਵਾਲਾ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ।
- ਪ੍ਰੋਜੈਕਟ ਦੀ **Foundry User** ਭੂਮਿਕਾ। ਸਾਈਨ ਇਨ ਕਰਨ ਅਤੇ ਪਹੁੰਚ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ [ਕੋਰਸ ਸੈਟਅੱਪ](../00-course-setup/README.md) ਦੀ ਪਾਲਣਾ ਕਰੋ।
- ਤੁਹਾਡੇ ਪ੍ਰੋਜੈਕਟ ਦੇ ਖੇਤਰ ਵਿੱਚ ਉਪਲਬਧ ਮਾਡਲ ਤੈਨਾਤੀ। ਮਾਡਲ ਕਾਲਾਂ ਲਈ ਖਰਚਾ ਲੱਗ ਸਕਦਾ ਹੈ।

## ਇੱਕ ਪ੍ਰੋਂਪਟ ਏਜੰਟ ਬਣਾਓ

1. ਖੋਲ੍ਹੋ [Microsoft Foundry](https://ai.azure.com) ਅਤੇ ਆਪਣਾ ਪ੍ਰੋਜੈਕਟ ਚੁਣੋ।
2. ਪ੍ਰੋਜੈਕਟ ਦੇ ਮੁੱਖ ਪੰਨੇ 'ਤੇ, **ਇੱਕ ਏਜੰਟ ਬਣਾਓ**, ਚੁਣੋ **ਏਜੰਟ ਬਣਾਓ**.
3. ਇੱਕ ਵਿਲੱਖਣ ਏਜੰਟ ਨਾਮ ਦਰਜ ਕਰੋ, ਜਿਵੇਂ `flight-assistant-demo`.
4. ਇੱਕ ਤੈਨਾਤ ਮਾਡਲ ਚੁਣੋ।
5. ਇਸ ਤਰ੍ਹਾਂ ਦੀਆਂ ਹਦਾਇਤਾਂ ਸ਼ਾਮਲ ਕਰੋ:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. ਚੁਣੋ **ਬਣਾਓ** ਏਜੰਟ ਪਲੇਗ੍ਰਾਊਂਡ ਖੋਲ੍ਹਣ ਲਈ। ਜੇ ਪੁੱਛਿਆ ਜਾਵੇ, ਤਾਂ ਏਜੰਟ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਇਸਨੂੰ ਸੇਵ ਕਰੋ।

## ਬਹੁ-ਵਾਰੀ ਗੱਲਬਾਤ ਦੀ ਜਾਂਚ ਕਰੋ

1. ਪੁੱਛੋ: `What time does Northstar 204 depart?`
2. ਅਗਲਾ ਸਵਾਲ ਪੁੱਛੋ: `Which cities does it connect?`
3. ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਏਜੰਟ ਕਾਲਪਨਿਕ ਹਦਾਇਤਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਜਵਾਬ ਦਿੰਦਾ ਹੈ ਅਤੇ ਉਸੇ ਗੱਲਬਾਤ ਵਿੱਚ ਅਗਲੇ ਸਵਾਲ ਨੂੰ ਸਮਝਦਾ ਹੈ।

ਏਜੰਟ ਕੋਲ ਉਡਾਣਾਂ ਦੀ ਰੀਅਲ-ਟਾਈਮ ਜਾਣਕਾਰੀ ਨਹੀਂ ਹੈ। ਇਸਦੇ ਜਵਾਬ ਦਿਖਾਉਂਦੇ ਹਨ ਕਿ ਹਦਾਇਤਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਚੱਲਣ ਵਾਲਾ ਪ੍ਰੋਂਪਟ ਏਜੰਟ ਕਿਵੇਂ ਵਿਹਾਰ ਕਰਦਾ ਹੈ; ਇਹ ਯਾਤਰਾ ਸੰਬੰਧੀ ਜਾਣਕਾਰੀ ਨਹੀਂ ਹਨ।

## Microsoft Copilot harness ਦੇ ਪੂਰਵਦਰਸ਼ਨ ਨੂੰ ਅਜ਼ਮਾਓ

Microsoft Copilot harness ਇੱਕ ਵਿਕਲਪਿਕ ਰਨਟਾਈਮ ਹੈ, ਜੋ **ਨਵੇਂ ਪ੍ਰੋਂਪਟ ਏਜੰਟ**, ਲਈ ਹੈ; ਇਹ ਏਜੰਟ ਦੀ ਕੋਈ ਵੱਖਰੀ ਕਿਸਮ ਨਹੀਂ ਹੈ। ਪੋਰਟਲ ਵਿੱਚ ਇਸਨੂੰ ਅਜ਼ਮਾਉਣ ਲਈ, ਇੱਕ ਹੋਰ ਪ੍ਰੋਂਪਟ ਏਜੰਟ ਬਣਾਓ ਅਤੇ **Microsoft Copilot harness ਵਰਤੋ** ਨੂੰ ਬਣਾਉਣ ਵੇਲੇ ਚੁਣੋ। ਮੌਜੂਦਾ ਪੂਰਵਦਰਸ਼ਨ ਵਿੱਚ ਤੁਸੀਂ ਕਿਸੇ ਮੌਜੂਦਾ ਏਜੰਟ ਨੂੰ ਇਸ ਰਨਟਾਈਮ 'ਤੇ ਨਹੀਂ ਬਦਲ ਸਕਦੇ।

ਪ੍ਰੋਜੈਕਟ ਇੱਕ ਸਮਰਥਿਤ ਖੇਤਰ ਵਿੱਚ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਅਜਿਹਾ ਮਾਡਲ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਜੋ ਤਰਕ ਕਰਨ ਅਤੇ ਟੂਲ ਕਾਲ ਕਰਨ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੋਵੇ। ਪੂਰਵਦਰਸ਼ਨ ਵਿੱਚ ਮੂਲ ਰੂਪ ਵਿੱਚ ਅਲੱਗ ਕੀਤੇ ਵਰਕਸਪੇਸ ਟੂਲ ਚਾਲੂ ਹੁੰਦੇ ਹਨ, ਜੋ ਸੇਵਾ ਅਤੇ ਸੰਸਥਾ ਦੀਆਂ ਨੀਤੀਆਂ ਦੇ ਅਧੀਨ ਹਨ। ਕਾਲਪਨਿਕ ਡੇਟਾ ਨਾਲ ਜਾਂਚ ਕਰੋ, ਪੂਰਵਦਰਸ਼ਨ ਦੀਆਂ ਸੀਮਾਵਾਂ ਬਾਰੇ [Copilot harness ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)ਵਿੱਚ ਪੜ੍ਹੋ, ਅਤੇ ਇਸ ਪੂਰਵਦਰਸ਼ਨ ਨੂੰ ਉਤਪਾਦਨ ਵਰਕਲੋਡਾਂ ਲਈ ਨਾ ਵਰਤੋ।

SDK ਵਾਲੇ ਤਰੀਕੇ ਲਈ, ਚਲਾਉਣਯੋਗ [ਪ੍ਰੋਂਪਟ-ਏਜੰਟ harness ਨਮੂਨਾ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)ਵੇਖੋ। ਇਹ ਵਿਲੱਖਣ ਨਾਮ ਵਾਲਾ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ, ਏਜੰਟ-ਸਕੋਪ ਵਾਲੇ Responses ਐਂਡਪੌਇੰਟ ਰਾਹੀਂ ਇਸਨੂੰ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਗੱਲਬਾਤ ਤੇ ਏਜੰਟ ਨੂੰ ਹਟਾ ਦਿੰਦਾ ਹੈ।

## ਜਦੋਂ ਤੁਹਾਨੂੰ ਆਪਣਾ ਕੋਡ ਚਾਹੀਦਾ ਹੋਵੇ, ਤਾਂ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਚੁਣੋ

ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਤੈਨਾਤੀ ਦਾ ਇੱਕ ਵੱਖਰਾ ਤਰੀਕਾ ਹੈ: ਤੁਸੀਂ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਅਤੇ ਫਰੇਮਵਰਕ ਦਿੰਦੇ ਹੋ, ਅਤੇ Foundry ਨਤੀਜੇ ਵਜੋਂ ਬਣੀ ਸੇਵਾ ਚਲਾਉਂਦਾ ਹੈ। ਤੈਨਾਤੀ ਲਈ ਵਾਧੂ ਪ੍ਰੋਜੈਕਟ ਅਨੁਮਤੀਆਂ ਅਤੇ ਸੇਵਾ ਸੈੱਟਅੱਪ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ; ਪ੍ਰੋਂਪਟ-ਏਜੰਟ ਪਰਿਭਾਸ਼ਾ ਜਾਂ ਸਥਾਨਕ `ResponsesHostServer` ਇਕੱਲਾ ਕੋਡ ਤੈਨਾਤ ਨਹੀਂ ਕਰਦਾ।

ਮੌਜੂਦਾ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ਅਤੇ ਇਸਦੇ [Microsoft Agent Framework Responses ਨਮੂਨੇ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ਦੀ ਪਾਲਣਾ ਕਰੋ। ਇਸ ਵਿੱਚ ਪ੍ਰੋਜੈਕਟ ਅਨੁਮਤੀਆਂ, ਮਾਡਲ ਅਤੇ ਟ੍ਰੇਸਿੰਗ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ, ਤੈਨਾਤੀ, ਚਲਾਉਣ ਅਤੇ ਸਫ਼ਾਈ ਬਾਰੇ ਦੱਸਿਆ ਗਿਆ ਹੈ। ਸਥਾਨਕ ਫਰੇਮਵਰਕ ਏਜੰਟਾਂ ਅਤੇ ਤੈਨਾਤ ਕੀਤੇ ਏਜੰਟਾਂ ਵਿਚਲੇ ਫ਼ਰਕ ਲਈ ਵੇਖੋ [ਪਾਠ 16](../16-deploying-scalable-agents/README.md).

## ਸਫ਼ਾਈ ਕਰੋ

ਜੇ ਹੁਣ ਲੋੜ ਨਾ ਹੋਵੇ, ਤਾਂ ਸਿਰਫ਼ ਆਪਣੇ ਵੱਲੋਂ ਬਣਾਏ ਡੈਮੋ ਏਜੰਟ ਨੂੰ ਮਿਟਾਓ। ਸਾਂਝੇ ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਮਾਡਲ ਤੈਨਾਤੀ ਨੂੰ ਰੱਖੋ, ਜੇ ਹੋਰ ਪਾਠਾਂ ਜਾਂ ਸਿੱਖਣ ਵਾਲਿਆਂ ਵੱਲੋਂ ਉਹਨਾਂ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। SDK harness ਨਮੂਨਾ ਆਪਣੇ ਵੱਲੋਂ ਬਣਾਏ ਸੰਸਕਰਣ ਅਤੇ ਗੱਲਬਾਤ ਨੂੰ ਆਪਣੇ ਆਪ ਹਟਾ ਦਿੰਦਾ ਹੈ।

## ਹੋਰ ਪੜ੍ਹੋ

- [ਇੱਕ ਪ੍ਰੋਂਪਟ ਏਜੰਟ ਬਣਾਓ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry ਵਿੱਚ ਪ੍ਰੋਂਪਟ ਏਜੰਟ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [ਪ੍ਰੋਂਪਟ ਏਜੰਟਾਂ ਨਾਲ Microsoft Copilot harness ਵਰਤੋ (ਪੂਰਵਦਰਸ਼ਨ)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਤੈਨਾਤ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry ਭੂਮਿਕਾ-ਆਧਾਰਿਤ ਪਹੁੰਚ ਨਿਯੰਤਰਣ](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->