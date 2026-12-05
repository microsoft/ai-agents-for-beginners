[![ਏਆਈ ਏਜੰਟ ਫਰੇਮਵਰਕ ਦੀ ਖੋਜ](../../../translated_images/pa/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(ਇਸ ਪਾਠ ਦਾ ਵੀਡੀਓ ਵੇਖਣ ਲਈ ਉਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_

# ਏਆਈ ਏਜੰਟ ਫਰੇਮਵਰਕ ਦੀ ਖੋਜ ਕਰੋ

ਏਆਈ ਏਜੰਟ ਫਰੇਮਵਰਕ ਉਹ ਸੌਫਟਵੇਅਰ ਪਲੇਟਫਾਰਮ ਹਨ ਜੋ ਏਆਈ ਏਜੰਟ ਬਣਾਉਣ, ਲਾਂਚ ਕਰਨ ਅਤੇ ਪ੍ਰਬੰਧਨ ਨੂੰ ਆਸਾਨ ਬਣਾਉਣ ਲਈ ਬਣਾਏ ਜਾਂਦੇ ਹਨ। ਇਹ ਫਰੇਮਵਰਕ ਵਿਕਾਸਕਾਰਾਂ ਨੂੰ ਪਹਿਲਾਂ ਬਣਾਏ ਗਏ ਹਿੱਸੇ, ਅਬਸਟ੍ਰੈਕਸ਼ਨ ਅਤੇ ਸੰਦ ਮੁਹੱਈਆ ਕਰਵਾਉਂਦੇ ਹਨ ਜੋ ਜਟਿਲ ਏਆਈ ਪ੍ਰਣਾਲੀਆਂ ਦੀ ਵਿਕਾਸ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਸੁਗਮ ਬਨਾਉਂਦੇ ਹਨ।

ਇਹ ਫਰੇਮਵਰਕ ਵਿਕਾਸਕਾਰਾਂ ਨੂੰ ਆਪਣੇ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੇ ਵਿਲੱਖਣ ਪੱਖਾਂ 'ਤੇ ਧਿਆਨ ਕੇਂਦ੍ਰਿਤ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰਦੇ ਹਨ ਕਿਉਂਕਿ ਇਹ ਏਆਈ ਏਜੰਟ ਵਿਕਾਸ ਵਿੱਚ ਆਮ ਚੁਣੌਤੀਆਂ ਲਈ ਮਿਆਰੀਕ੍ਰਿਤ ਤਰੀਕੇ ਮੁਹੱਈਆ ਕਰਵਾਉਂਦੇ ਹਨ। ਇਹ ਏਆਈ ਪ੍ਰਣਾਲੀਆਂ ਦੀ ਬਣਾਟ ਵਿੱਚ ਵਧੀਕ ਸਕੇਲੈਬਿਲਟੀ, ਪਹੁੰਚਯੋਗਤਾ ਅਤੇ ਦੱਖਲ ਬਢਾਉਂਦੇ ਹਨ।

## ਪਰਿਚਯ

ਇਹ ਪਾਠ ਇਸ ਗੱਲ ਨੂੰ ਕਵਰ ਕਰੇਗਾ:

- ਏਆਈ ਏਜੰਟ ਫਰੇਮਵਰਕ ਕੀ ਹਨ ਤੇ ਇਹ ਵਿਕਾਸਕਾਰਾਂ ਨੂੰ ਕੀ ਪ੍ਰਾਪਤ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਂਦੇ ਹਨ?
- ਟੀਮਾਂ ਇਨ੍ਹਾਂ ਦੇ ਜ਼ਰੀਏ ਆਪਣੇ ਏਜੰਟ ਦੀ ਸਮਰੱਥਾ ਨੂੰ ਲੰਘੜੇ ਜਲਦੀ ਪ੍ਰੋਟੋਟਾਈਪ, ਸੰਸ਼ੋਧਿਤ ਅਤੇ ਸੁਧਾਰ ਸਕਦੀਆਂ ਹਨ ਕਿਵੇਂ?
- Microsoft ਵੱਲੋਂ ਬਣਾਏ ਗਏ ਫਰੇਮਵਰਕ ਅਤੇ ਟੂਲਜ਼ (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ਅਤੇ <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>) ਵਿੱਚ ਕੀ ਫਰਕ ਹਨ?
- ਕੀ ਮੈਂ ਆਪਣੀਆਂ ਮੌਜੂਦਾ Azure ਪਰਿਵੇਸ਼ ਟੂਲਜ਼ ਨੂੰ ਸਿੱਧਾ ਇੰਟੀਗ੍ਰੇਟ ਕਰ ਸਕਦਾ ਹਾਂ, ਜਾਂ ਮੈਨੂੰ ਸਵਤੰਤਰ ਹੱਲਾਂ ਦੀ ਲੋੜ ਹੈ?
- Microsoft Foundry Agent Service ਕੀ ਹੈ ਅਤੇ ਇਹ ਮੇਰੀ ਕਿਵੇਂ ਮਦਦ ਕਰਦਾ ਹੈ?
- ਕਿਹੜੇ Microsoft ਏਜੰਟ ਕਿਸਮਾਂ ਤੁਹਾਡੇ ਲੋੜਾਂ ਲਈ ਢੁਕਵਾਂ ਹਨ, ਅਤੇ Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ) ਰਨਟਾਈਮ ਨੂੰ ਕਿਵੇਂ ਬਦਲਦਾ ਹੈ?

## ਸਿੱਖਣ ਦੇ ਲਕੜੇ

ਇਸ ਪਾਠ ਦੇ ਲਕੜੇ ਤੁਹਾਨੂੰ ਸਮਝਣ ਵਿੱਚ ਮਦਦ ਕਰਨ ਲਈ ਹਨ:

- AI Agent Frameworks ਦਾ AI ਵਿਕਾਸ ਵਿੱਚ ਭੂਮਿਕਾ ਕੀ ਹੈ।
- ਸਿਆਣੇ ਏਜੰਟ ਬਣਾਉਣ ਲਈ AI Agent Frameworks ਨੂੰ ਕਿਵੇਂ ਵਰਤਣਾ ਹੈ।
- AI Agent Frameworks ਵੱਲੋਂ ਸੰਭਾਵਤ ਮੁੱਖ ਸਮਰਥਾਵਾਂ।
- Microsoft Agent Framework ਅਤੇ Microsoft Foundry Agent Service ਵਿੱਚ ਫਰਕ।
- Microsoft ਏਜੰਟ ਕਿਸਮਾਂ ਦੀ ਚੋਣ ਕਿਵੇਂ ਕਰਨੀਆਂ ਹਨ ਕਿ ਕੌਣ ਓਰਕੈਸਟਰੈਸ਼ਨ ਅਤੇ ਰਨਟਾਈਮ ਦੀ ਮਾਲਕੀ ਕਰਦਾ ਹੈ, ਅਤੇ Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ) ਨੂੰ ਇੱਕ ਏਜੰਟ ਕਿਸਮ ਤੋਂ ਕਿਵੇਂ ਅਲੱਗ ਕਰਨਾ ਹੈ।

## AI Agent Frameworks ਕੀ ਹਨ ਅਤੇ ਇਹ ਵਿਕਾਸਕਾਰਾਂ ਨੂੰ ਕੀ ਕਰਨ ਦੀ ਆਗਿਆ ਦਿੰਦੇ ਹਨ?

ਪਰੰਪਰਾਗਤ AI Frameworks ਤੁਹਾਡੇ ਐਪਾਂ ਵਿੱਚ AI ਨੂੰ ਸ਼ਾਮਲ ਕਰਨ ਅਤੇ ਇਹਨਾਂ ਐਪਾਂ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਵਿੱਚ ਹੇਠ ਲਿਖੇ ਤਰੀਕਿਆਂ ਨਾਲ ਮਦਦ ਕਰ ਸਕਦੇ ਹਨ:

- **ਵਿਅਕਤੀਗਤਕਰਨ**: AI ਉਪਭੋਗਤਾ ਦੇ ਵਰਤਾਰਾ ਅਤੇ ਪREFERੈਂਸੈਸ ਦੀ ਵਿਸ਼ਲੇਸ਼ਣਾ ਕਰ ਕੇ ਵਿਅਕਤੀਗਤ ਸਿਫਾਰਸ਼ਾਂ, ਸਮੱਗਰੀ, ਅਤੇ ਅਨੁਭਵ ਪ੍ਰਦਾਨ ਕਰ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਣ: Netflix ਵਰਗੀਆਂ ਸਟ੍ਰੀਮਿੰਗ ਸੇਵਾਵਾਂ AI ਨੂੰ ਵਰਤਦੀਆਂ ਹਨ ਕਿ ਜਿਹੜਾ ਫਿਲਮਾਂ ਅਤੇ ਸ਼ੋਅਜ਼ ਨੂੰ ਵੇਖਣ ਦੇ ਇਤਿਹਾਸ ਦੇ ਆਧਾਰ 'ਤੇ ਸੁਝਾਅ ਦੇ ਕੇ ਉਪਭੋਗਤਾ ਦੀ ਭਾਗੀਦਾਰੀ ਅਤੇ ਸੰਤੁਸ਼ਟੀ ਵਧਾਉਂਦਾ ਹੈ।
- **ਆਟੋਮੇਸ਼ਨ ਅਤੇ ਲਾਗਤ-ਕਾਰਗੁਜ਼ਾਰੀ**: AI ਦੋਹਰਾਉਂਦੇ ਕੰਮਾਂ ਨੂੰ ਆਟੋਮੇਟ ਕਰ ਸਕਦਾ ਹੈ, ਕਾਰਜ ਪ੍ਰਵਾਹ ਨੂੰ ਸੁਧਾਰ ਸਕਦਾ ਹੈ, ਅਤੇ ਓਪਰੇਸ਼ਨਲ ਕੁਸ਼ਲਤਾ ਵਿੱਚ ਸੁਧਾਰ ਕਰ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਣ: ਗਾਹਕ ਸੇਵਾ ਐਪਸ AI-ਚਾਲਿਤ ਚੈਟਬੋਟਸ ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ ਜੋ ਆਮ ਪੁੱਛਤ ਛਾਣਕਾਰੀਆਂ ਨੂੰ ਸੰਭਾਲਦੀਆਂ ਹਨ, ਜਵਾਬ ਦੇਣ ਦਾ ਸਮਾਂ ਘਟਾਉਂਦੀਆਂ ਹਨ ਅਤੇ ਜਟਿਲ ਮਸਲਿਆਂ ਲਈ ਮਨੁੱਖੀ ਏਜੰਟਸ ਨੂੰ ਖਾਲੀ ਛੱਡਦੀਆਂ ਹਨ।
- **ਸੁਧਰੀ ਆਮ ਉਪਭੋਗਤਾ ਅਨੁਭਵ**: AI ਸਮਾਰਟ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਜਿਵੇਂ ਕਿ ਵੌਇਸ ਰਿਕਗਨੀਸ਼ਨ, ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਪ੍ਰਕ੍ਰਿਆ, ਅਤੇ ਪੂਰਵਾਨੁਮਾਨੀ ਲਿਪੀ ਪ੍ਰਦਾਨ ਕਰਕੇ ਸਾਰਥਕ ਉਪਭੋਗਤਾ ਅਨੁਭਵ ਵਧਾ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਣ: ਵਰਚੁਅਲ ਸਹਾਇਕ ਜਿਵੇਂ Siri ਅਤੇ Google Assistant AI ਨੂੰ ਵਾਪਰਦੇ ਹਨ ਤਾਂ ਜੋ ਵੌਇਸ ਕਮਾਂਡਾਂ ਨੂੰ ਸਮਝ ਕੇ ਜਵਾਬ ਦੇ ਸਕਣ, ਜਿਸ ਨਾਲ ਉਪਭੋਗਤਾਵਾਂ ਲਈ ਉਪਕਰਨਾਂ ਨਾਲ ਵਧੀਆ ਇੰਟਰੈਕਸ਼ਨ ਬਨਦਾ ਹੈ।

### ਇਹ ਸਭ ਵਧੀਆ ਲੱਗਦਾ ਹੈ, ਤਾਂ ਫਿਰ ਸਾਨੂੰ AI Agent Framework ਕਿਉਂ ਦੀ ਲੋੜ ਹੈ?

AI Agent Frameworks ਸਿਰਫ AI ਫਰੇਮਵਰਕ ਹੀ ਨਹੀਂ ਹਨ, ਬਲਕਿ ਇਹ ਸਿਆਣੇ ਏਜੰਟ ਬਣਾਉਣ ਦੀ ਆਗਿਆ ਦਿੰਦੇ ਹਨ ਜੋ ਉਪਭੋਗਤਾਵਾਂ, ਹੋਰ ਏਜੰਟਸ ਅਤੇ ਵਾਤਾਵਰਣ ਨਾਲ ਇੰਟਰੈਕਟ ਕਰਦੇ ਹਨ ਤਾਂ ਜੋ ਵਿਸ਼ੇਸ਼ ਲਕੜੇ ਪ੍ਰਾਪਤ ਕਰ ਸਕਣ। ਇਹ ਏਜੰਟ ਆਜ਼ਾਦ ਵਿਹਾਰ ਕਰ ਸਕਦੇ ਹਨ, ਫੈਸਲੇ ਲੈ ਸਕਦੇ ਹਨ, ਅਤੇ ਬਦਲਦੇ ਹਾਲਾਤਾਂ ਦੇ ਅਨੁਸਾਰ ਢਲ ਸਕਦੇ ਹਨ। ਆਓ AI Agent Framework ਵੱਲੋਂ ਦਿੱਤੀਆਂ ਕੁਝ ਮੁੱਖ ਸਮਰਥਾਵਾਂ ਵੇਖੀਏ:

- **ਏਜੰਟ ਸਹਿਯੋਗ ਅਤੇ ਸਹਿਕਾਰ**: ਕਈ AI ਏਜੰਟਸ ਬਣਾਉਣ ਦੀ ਆਗਿਆ ਦਿੰਦੇ ਹਨ ਜੋ ਮਿਲ ਕੇ ਕੰਮ ਕਰ ਸਕਦੇ ਹਨ, ਗੱਲਬਾਤ ਕਰ ਸਕਦੇ ਹਨ ਅਤੇ ਜਟਿਲ ਕੰਮ ਹੱਲ ਕਰ ਸਕਦੇ ਹਨ।
- **ਕਾਰਜ ਆਟੋਮੇਸ਼ਨ ਅਤੇ ਪ੍ਰਬੰਧਨ**: ਬਹੁ-ਕਦਮੀ ਕਾਰਜ ਪ੍ਰਵਾਹਾਂ ਨੂੰ ਆਟੋਮੇਟ ਕਰਨ, ਕਾਰਜ ਟੇਡੇਸ਼ਨ ਅਤੇ ਏਜੰਟਾਂ ਵਿੱਚ ਗਤੀਸ਼ੀਲ ਕਾਰਜ ਪ੍ਰਬੰਧਨ ਲਈ ਮਕੈਨਿਜ਼ਮ ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ।
- **ਸੰਦਰਭ ਸਮਝ ਅਤੇ ਢਲਣ**: ਏਜੰਟਸ ਨੂੰ ਸੰਦਰਭ ਨੂੰ ਸਮਝਣ, ਬਦਲਦੇ ਵਾਤਾਵਰਣ ਨਾਲ ਢਲਣ ਅਤੇ ਰੀਅਲ-ਟਾਈਮ ਜਾਣਕਾਰੀ ਦੇ ਆਧਾਰ 'ਤੇ ਫੈਸਲੇ ਕਰਨ ਦੀ ਸਮਰੱਥਾ ਦੇਣ।

ਸਾਰ ਵਿੱਚ, ਏਜੰਟ ਤੁਹਾਨੂੰ ਵੱਧ ਕੁਝ ਕਰਨ ਦੀ ਆਗਿਆ ਦਿੰਦੇ ਹਨ, ਆਟੋਮੇਸ਼ਨ ਨੂੰ ਅਗਲੇ ਪੱਧਰ ਤੱਕ ਲੈ ਕੇ ਜਾਣ, ਅਤੇ ਬਿਹਤਰ ਸਿਆਣੇ ਪ੍ਰਣਾਲੀਆਂ ਬਣਾਉਣ ਜੋ ਆਪਣੇ ਵਾਤਾਵਰਣ ਤੋਂ ਸਿੱਖਣ ਅਤੇ ਢਲਣ ਯੋਗ ਹਨ।

## ਏਜੰਟ ਦੀ ਸਮਰੱਥਾ ਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ, ਦੁਹਰਾਈ ਅਤੇ ਸੁਧਾਰ ਕਰਨ ਦਾ ਤਰੀਕਾ ਕੀ ਹੈ?

ਇਹ ਇੱਕ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦਾ ਖੇਤਰ ਹੈ, ਪਰ ਬਹੁਤ ਸਾਰੇ AI Agent Frameworks ਵਿੱਚ ਕੁਝ ਆਮ ਗੱਲਾਂ ਹਨ ਜੋ ਤੁਹਾਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ ਅਤੇ ਦੁਹਰਾਈ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰਦੀਆਂ ਹਨ, ਜਿਸ ਵਿੱਚ ਮਾਡਿਊਲਰ ਕੰਪੋਨੈਂਟਸ, ਸਹਿਯੋਗੀ ਟੂਲਜ਼, ਅਤੇ ਰੀਅਲ-ਟਾਈਮ ਸਿੱਖਣਾ ਸ਼ਾਮਿਲ ਹਨ। ਆਓ ਇਨ੍ਹਾਂ ਨੂੰ ਵੇਖੀਏ:

- **ਮਾਡਿਊਲਰ ਕੰਪੋਨੈਂਟਸ ਦੀ ਵਰਤੋਂ ਕਰੋ**: AI SDKs ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਕੰਪੋਨੈਂਟ ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ ਜਿਵੇਂ AI ਅਤੇ ਮੈਮਰੀ ਕਨੈਕਟਰਜ਼, ਕੰਮਕਾਜੀ ਭਾਸ਼ਾ ਜਾਂ ਕੋਡ ਪਲੱਗਇਨ ਵਰਤਕੇ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ, ਪ੍ਰਾਂਪਟ ਟੈੰਪਲੇਟਸ, ਅਤੇ ਹੋਰ।
- **ਸਹਿਯੋਗੀ ਟੂਲਜ਼ ਨੂੰ ਅਪਣਾਓ**: ਵਿਸ਼ੇਸ਼ ਭੂਮਿਕਾਵਾਂ ਅਤੇ ਕਾਰਜਾਂ ਵਾਲੇ ਏਜੰਟ ਤਿਆਰ ਕਰੋ, ਤਾ ਕਿ ਉਹ ਸਹਿਯੋਗੀ ਕਾਰਜ ਪ੍ਰਵਾਹਾਂ ਦਾ ਟੈਸਟ ਅਤੇ ਸੁਧਾਰ ਕਰ ਸਕਣ।
- **ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਸਿੱਖੋ**: ਫੀਡਬੈਕ ਲੂਪ ਜਿੱਥੇ ਏਜੰਟ ਵਿਅਵਹਾਰਕਾਰੀ ਸੰਵਾਦ ਤੋਂ ਸਿੱਖਦੇ ਹਨ ਅਤੇ ਆਪਣਾ ਵਿਹਾਰ ਗਤੀਸ਼ੀਲ ਤੌਰ 'ਤੇ ਸਹੀ ਕਰਦੇ ਹਨ, ਲਾਗੂ ਕਰਨਾ।

### ਮਾਡਿਊਲਰ ਕੰਪੋਨੈਂਟਸ ਦੀ ਵਰਤੋਂ ਕਰਨਾ

Microsoft Agent Framework ਵਰਗੇ SDKs ਵਿੱਚ ਪਹਿਲਾਂ ਤਿਆਰ ਕੀਤੇ ਕੰਪੋਨੈਂਟ ਜਿਵੇਂ AI ਕਨੈਕਟਰਜ਼, ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ, ਅਤੇ ਏਜੰਟ ਪ੍ਰਬੰਧਨ ਹੁੰਦੇ ਹਨ।

**ਟੀਮਾਂ ਇਹਨਾਂ ਨੂੰ ਕਿਵੇਂ ਵਰਤ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਇਹਨਾਂ ਕੰਪੋਨੈਂਟਸ ਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਜੋੜ ਕੇ ਇਕ ਕਾਰਗੁਜ਼ਾਰ ਪ੍ਰੋਟੋਟਾਈਪ ਤਿਆਰ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਖਾਸ ਕਰਕੇ ਬਿਨਾਂ ਸਿਰੇ ਤੋਂ ਸ਼ੁਰੂ ਕੀਤੇ ਤਜਰਬੇ ਅਤੇ ਦੁਹਰਾਈ ਲਈ।

**ਵਾਸਤਵ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਤੁਸੀਂ ਯੂਜ਼ਰ ਇਨਪੁਟ ਤੋਂ ਜਾਣਕਾਰੀ ਬਾਹਰ ਕੱਢਣ ਲਈ ਪਹਿਲਾਂ ਤਿਆਰ ਕੀਤੇ ਪਾਰਸਰ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹੋ, ਡੇਟਾ ਸੰਭਾਲਣ ਲਈ ਮੈਮਰੀ ਮਾਡਿਊਲ, ਅਤੇ ਯੂਜ਼ਰ ਨਾਲ ਗੱਲਬਾਤ ਲਈ ਪ੍ਰਾਂਪਟ ਜਨਰੇਟਰ, ਬਿਨਾਂ ਕਮਪੋਨੈਂਟਸ ਬਣਾਉਣ ਦੀ ਲੋੜ ਤੋਂ।

**ਉਦਾਹਰਣ ਕੋਡ**. ਆਓ ਵੇਖੀਏ ਕਿ ਤੁਹਾਨੂੰ Microsoft Agent Framework ਨਾਲ ਕਿਵੇਂ `FoundryChatClient` ਵਰਤ ਕੇ ਮਾਡਲ ਨੂੰ ਟੂਲ ਕਾਲਿੰਗ ਨਾਲ ਯੂਜ਼ਰ ਇਨਪੁਟ ਦਾ ਜਵਾਬ ਦੇ ਸਕਦੇ ਹੋ:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

ਇਸ ਉਦਾਹਰਣ ਤੋਂ ਤੁਸੀਂ ਵੇਖ ਸਕਦੇ ਹੋ ਕਿ ਕਿਵੇਂ ਤੁਸੀਂ ਪਹਿਲਾਂ ਤਿਆਰ ਕੀਤੇ ਪਾਰਸਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਯੂਜ਼ਰ ਇਨਪੁਟ ਤੋਂ ਮੁੱਖ ਜਾਣਕਾਰੀ (ਜਿਵੇਂ ਉਦਯਾਨ, ਮੰਜ਼ਿਲ, ਅਤੇ ਉਡਾਣ ਬੁਕਿੰਗ ਦੀ ਤਾਰੀਖ) ਬਾਹਰ ਕੱਡ ਸਕਦੇ ਹੋ। ਇਹ ਮਾਡਿਊਲਰ ਪਹੁੰਚ ਤੁਹਾਨੂੰ ਉੱਚ-ਸਤਰ ਦੀ ਤਰਕੀਬ 'ਤੇ ਧਿਆਨ ਕੇਂਦਰਿਤ ਕਰਨ ਦੀ ਆਗਿਆ ਦਿੰਦੀ ਹੈ।

### ਸਹਿਯੋਗੀ ਟੂਲਜ਼ ਨੂੰ ਅਪਣਾਉਣਾ

Microsoft Agent Framework ਵਰਗੇ ਫਰੇਮਵਰਕ ਕਈ ਏਜੰਟਾਂ ਦੇ ਬਣਾਉਣ ਦੀ ਆਗਿਆ ਦਿੰਦੇ ਹਨ ਜੋ ਮਿਲ ਕੇ ਕੰਮ ਕਰ ਸਕਦੇ ਹਨ।

**ਟੀਮਾਂ ਇਹਨਾਂ ਨੂੰ ਕਿਵੇਂ ਵਰਤ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਵਿਸ਼ੇਸ਼ ਭੂਮਿਕਾਵਾਂ ਅਤੇ ਕਾਰਜਾਂ ਵਾਲੇ ਏਜੰਟ ਤਿਆਰ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਨਾਲ ਸਹਿਯੋਗੀ ਕਾਰਜ ਪ੍ਰਵਾਹ ਟੈਸਟ ਅਤੇ ਸੁਧਾਰ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ ਅਤੇ ਸਿਸਟਮ ਦੀ ਕੁੱਲ ਕੁਸ਼ਲਤਾ ਬਿਹਤਰ ਹੁੰਦੀ ਹੈ।

**ਵਾਸਤਵ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਤੁਸੀਂ ਏਜੰਟਾਂ ਦੀ ਟੀਮ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹੋ ਜਿੱਥੇ ਹਰ ਏਜੰਟ ਦਾ ਵਿਸ਼ੇਸ਼ ਫੰਕਸ਼ਨ ਹੁੰਦਾ ਹੈ, ਜਿਵੇਂ ਡੇਟਾ ਪ੍ਰਾਪਤੀ, ਵਿਸ਼ਲੇਸ਼ਣ ਜਾਂ ਫੈਸਲਾ ਲੈਣਾ। ਇਹ ਏਜੰਟ ਇਕੱਠੇ ਗੱਲਬਾਤ ਕਰਕੇ ਜਾਣਕਾਰੀ ਸਾਂਝੀ ਕਰਦੇ ਹਨ ਤਾਂ ਜੋ ਸਾਂਝਾ ਲਕੜਾ ਪ੍ਰਾਪਤ ਕੀਤਾ ਜਾ ਸਕੇ, ਜਿਵੇਂ ਕਿ ਯੂਜ਼ਰ ਦੇ ਪ੍ਰਸ਼ਨ ਦਾ ਜਵਾਬ ਦੇਣਾ ਜਾਂ ਕਾਰਜ ਪੂਰਾ ਕਰਨਾ।

**ਉਦਾਹਰਣ ਕੋਡ (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

ਪਿਛਲੇ ਕੋਡ ਵਿਚ ਤੁਸੀਂ ਵੇਖਦੇ ਹੋ ਕਿ ਕਿਵੇਂ ਤੁਸੀਂ ਕਈ ਏਜੰਟਾਂ ਨੂੰ ਸ਼ਾਮਿਲ ਕਰ ਕੇ ਡੇਟਾ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਨ ਵਾਲਾ ਕਾਰਜ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹੋ। ਹਰ ਏਜੰਟ ਇੱਕ ਵਿਸ਼ੇਸ਼ ਫੰਕਸ਼ਨ ਕਰਦਾ ਹੈ ਅਤੇ ਕਾਰਜ ਨੂੰ ਏਜੰਟਾਂ ਦੇ ਮੇਲਜੋਲ ਨਾਲ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ ਤਾਂ ਕਿ ਲੋੜੀਂਦਾ ਨਤੀਜਾ ਮਿਲ ਸਕੇ। ਵਿਸ਼ੇਸ਼ ਭੂਮਿਕਾਵਾਲੇ ਏਜੰਟ ਬਣਾ ਕੇ ਤੁਸੀਂ ਕਾਰਜ ਦੀ ਕੁਸ਼ਲਤਾ ਅਤੇ ਪ੍ਰਦਰਸ਼ਨ ਨੂੰ ਬਿਹਤਰ ਕਰ ਸਕਦੇ ਹੋ।

### ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਸਿੱਖਣਾ

ਅੱਗੇ ਵਧੇ ਹੋਏ ਫਰੇਮਵਰਕ ਰੀਅਲ-ਟਾਈਮ ਸੰਦਰਭ ਸਮਝ ਅਤੇ ਢਲਣ ਦੀ ਸਮਰੱਥਾ ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ।

**ਟੀਮਾਂ ਇਹਨਾਂ ਨੂੰ ਕਿਵੇਂ ਵਰਤ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਫੀਡਬੈਕ ਲੂਪ ਬਣਾਉਂਦੀਆਂ ਹਨ ਜਿੱਥੇ ਏਜੰਟ ਇੰਟਰੈਕਸ਼ਨਾਂ ਤੋਂ ਸਿੱਖਦੇ ਹਨ ਅਤੇ ਆਪਣਾ ਵਿਹਾਰ ਗਤੀਸ਼ੀਲ ਤੌਰ 'ਤੇ ਸੁਧਾਰਦੇ ਹਨ, ਜੋ ਸਮਰੱਥਾਵਾਂ ਦੀ ਲਗਾਤਾਰ ਸੁਧਾਰ ਅਤੇ ਸੁੱਚਤਾ ਪੈਦਾ ਕਰਦਾ ਹੈ।

**ਵਾਸਤਵ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਏਜੰਟ ਯੂਜ਼ਰ ਫੀਡਬੈਕ, ਵਾਤਾਵਰਣ ਡੇਟਾ, ਅਤੇ ਕਾਰਜ ਦੇ ਨਤੀਜਿਆਂ ਨੂੰ ਵਿਸ਼ਲੇਸ਼ਿਤ ਕਰਦੇ ਹਨ, ਆਪਣਾ ਗਿਆਨ ਅਧਾਰ ਅੱਪਡੇਟ ਕਰਦੇ ਹਨ, ਫੈਸਲਾ ਲੈਣ ਵਾਲੇ ਅਲਗੋਰਿਥਮ ਨੂੰ ਸਮਾਇਕਰਨ ਕਰਦੇ ਹਨ ਅਤੇ ਸਮੇਂ ਦੇ ਨਾਲ ਪ੍ਰਦਰਸ਼ਨ ਵਿੱਚ ਸੁਧਾਰ ਕਰਦੇ ਹਨ। ਇਹ ਤਰਤਮਿਆ ਸਿੱਖਣ ਵਾਲਾ ਪ੍ਰਕਿਰਿਆ ਏਜੰਟਸ ਨੂੰ ਬਦਲਦੇ ਹਾਲਾਤ ਅਤੇ ਯੂਜ਼ਰ ਪREFERੈਂਸਾਂ ਦੇ ਅਨੁਸਾਰ ਢਲਣ ਦੀ ਆਗਿਆ ਦਿੰਦੀ ਹੈ, ਜਿਸ ਨਾਲ ਸਿਸਟਮਕੁਲ ਕੁਸ਼ਲਤਾ ਵਧਦੀ ਹੈ।

## Microsoft Agent Framework ਅਤੇ Microsoft Foundry Agent Service ਵਿੱਚ ਕੀ ਫਰਕ ਹੈ?

ਇਨ੍ਹਾਂ ਰੁੱਖਾਂ ਦੀ ਤੁਲਨਾ ਕਰਨ ਦੇ ਕਈ ਤਰੀਕੇ ਹਨ, ਪਰ ਆਓ ਡਿਜ਼ਾਈਨ, ਸਮਰਥਾਵਾਂ ਅਤੇ ਲਕੜੇ ਦਾ ਟੀਚਾ ਸੰਦਰਭ ਵਿੱਚ ਕੁਝ ਮੁੱਖ ਫਰਕ ਵੇਖੀਏ:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਸੁਚੱਜਾ SDK ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ ਜੋ `FoundryChatClient` ਵਰਤਦਾ ਹੈ। ਇਹ ਵਿਕਾਸਕਾਰਾਂ ਨੂੰ Azure OpenAI ਮਾਡਲਜ਼ ਨਾਲ ਏਜੰਟ ਬਣਾਉਣ ਦੇ ਯੋਗ ਕਰਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਅਸਲ-ਟੂਲ ਕਾਲਿੰਗ, ਗੱਲਬਾਤ ਪ੍ਰਬੰਧਨ, ਅਤੇ Azure ਪਛਾਣ ਕੇ ਜ਼ਰੀਏ ਇੰਟਰਪ੍ਰਾਈਜ਼ ਗਰੇਡ ਸੁਰੱਖਿਆ ਸ਼ਾਮਿਲ ਹੈ।

**ਲਕੜੇ**: ਉਤਪਾਦਨ-ਤਿਆਰ AI ਏਜੰਟ ਬਣਾਉਣਾ ਜਿਹੜੇ ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ, ਕਈ ਕਦਮੀ ਕਾਰਜ ਪ੍ਰਵਾਹ ਚਲਾਉਂਦੇ ਹਨ, ਅਤੇ ਇੰਟਰਪ੍ਰਾਈਜ਼ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਮਾਮਲਿਆਂ ਲਈ।

ਇੱਥੇ Microsoft Agent Framework ਦੇ ਕੁਝ ਮਹੱਤਵਪੂਰਣ ਮੁੱਖ ਸੰਕਲਪ ਹਨ:

- **ਏਜੰਟ**. ਏਜੰਟ `FoundryChatClient` ਰਾਹੀਂ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਨਾਮ, ਹੁਕਮਾਂ, ਅਤੇ ਟੂਲਾਂ ਨਾਲ ਕਨਫਿਗਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਏਜੰਟ ਇਹ ਕਰ ਸਕਦਾ ਹੈ:
  - **ਯੂਜ਼ਰ ਸੁਨੇਹਿਆਂ ਨੂੰ ਪ੍ਰੋਸੈਸ ਕਰਨਾ** ਅਤੇ Azure OpenAI ਮਾਡਲ ਵਰਤ ਕੇ ਜਵਾਬ ਬਣਾਉਣਾ।
  - **ਗੱਲਬਾਤ ਸੰਦਰਭ ਅਨੁਸਾਰ ਟੂਲਾਂ ਨੂੰ ਆਪਣੇ-ਆਪ ਖਿੱਚਣਾ।**
  - **ਕਈ बातचीतਾਂ ਵਿੱਚ ਬਾਤਚੀਤ ਸਥਿਤੀ ਨੂੰ ਕਾਇਮ ਰੱਖਣਾ।**

  ਇੱਥੇ ਇੱਕ ਕੋਡ ਸ्नीਪੇਟ ਹੈ ਜੋ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਏਜੰਟ ਕਿਵੇਂ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **ਟੂਲ**. ਫਰੇਮਵਰਕ ਇਸ ਗੱਲ ਨੂੰ ਸਹਾਇਕ ਹੈ ਕਿ ਤੁਸੀਂ ਟੂਲਾਂ ਨੂੰ Python ਫੰਕਸ਼ਨ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰ ਸਕਦੇ ਹੋ ਜੋ ਏਜੰਟ ਆਪਣੇ ਆਪ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ। ਟੂਲਾਂ ਨੂੰ ਏਜੰਟ ਬਣਾਉਣ ਸਮੇਂ ਰਜਿਸਟਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **ਬਹੁ-ਏਜੰਟ ਸਹਿਯੋਗ**. ਤੁਸੀਂ ਵੱਖ-ਵੱਖ ਵਿਸ਼ੇਸ਼ਤਾ ਵਾਲੇ ਕਈ ਏਜੰਟ ਬਣਾ ਸਕਦੇ ਹੋ ਅਤੇ ਉਹਨਾਂ ਦੇ ਕੰਮ ਨੂੰ ਸਹਿਯੋਜਿਤ ਕਰ ਸਕਦੇ ਹੋ:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure ਪਛਾਣ ਇੰਟੀਗ੍ਰੇਸ਼ਨ**. ਫਰੇਮਵਰਕ ਸੁਰੱਖਿਅਤ, ਕੁੰਜੀ-ਮੁਕਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ `AzureCliCredential` (ਜਾਂ `DefaultAzureCredential`) ਵਰਤਦਾ ਹੈ, ਜਿਸ ਨਾਲ API ਕੁੰਜੀਆਂ ਨੂੰ ਸਿੱਧਾ ਮੈਨੇਜ ਕਰਨ ਦੀ ਲੋੜ ਖਤਮ ਹੋ ਜਾਂਦੀ ਹੈ।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (ਪਹਿਲਾਂ Azure AI Agent Service) ਏਜੰਟਸ ਬਣਾਉਣ, ਤੈਅ ਕਰਨ ਅਤੇ ਸਕੇਲ ਕਰਨ ਲਈ ਪ੍ਰਬੰਧਿਤ ਪਲੇਟਫਾਰਮ ਹੈ। ਇਹ ਪ੍ਰਾਂਪਟ ਏਜੰਟਸ, ਵੌਇਸ-ਅਧਾਰਿਤ ਪ੍ਰਾਂਪਟ ਏਜੰਟਸ, ਅਤੇ ਹੋਸਟਡ ਏਜੰਟ ਦੇ ਸਮਰਥਨ ਨਾਲ Microsoft Foundry ਤੋਂ ਮਾਡਲ ਅਤੇ ਟੂਲਾਂ ਨੂੰ ਸਹਾਇਤਾ ਦਿੰਦਾ ਹੈ।

Foundry ਪਛਾਣ, ਸਕੇਲਿੰਗ, ਅਤੇ ਨਿਰੀਖਣ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। ਤੁਹਾਡੇ ਏਜੰਟ ਕਿਸਮ ਦੇ ਚੋਣ ਤੈਅ ਕਰਦੀ ਹੈ ਕਿ Foundry ਓਰਕੈਸਟਰੈਸ਼ਨ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ ਜਾਂ ਤੁਸੀਂ ਆਪਣਾ ਏਜੰਟ ਕੋਡ ਚਲਾਉਂਦੇ ਹੋ।

ਇਹ ਕੋਰਸ Microsoft Agent Framework ਨੂੰ Foundry Agent Service V2 ਨਾਲ ਵਰਤਦਾ ਹੈ। ਜਦੋਂ ਤੁਸੀਂ Foundry-ਮੈਨੇਜਡ ਹੋਸਟਿੰਗ ਚਾਹੁੰਦੇ ਹੋ ਤਾਂ ਆਪਣਾ ਫਰੇਮਵਰਕ ਕੋਡ ਹੋਸਟਡ ਏਜੰਟ ਵਜੋਂ ਤੈਅ ਕਰੋ।

ਪ੍ਰੀਵਿਊ ਸਥਿਤੀ ਸਮਰਥਾ ਦੇ ਅਨੁਸਾਰ ਹੁੰਦੀ ਹੈ। Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ) ਇੱਕ ਵਿਕਲਪੀ ਰਨਟਾਈਮ ਹੈ, ਸੇਵਾ ਦੇ ਸਮੂਹ ਦਰਜੇ ਦੀ ਸਥਿਤੀ ਨਹੀਂ।

ਤਹਿੱਕ ਇਲਹਾਮਾਂ ਅਤੇ ਧਾਰਾ/ਦੌੜ ਸੰਕਲਪ ਹੇਠਾਂ ਦਿੱਤੇ ਗਏ ਪੁਰਾਣੇ Agent Service API ਦਾ ਉਦਾਹਰਣ ਹਨ, ਨਾ ਕਿ ਕੋਰਸ ਦੇ V2 Responses API ਸਟੈਕ ਦਾ। ਉਸ ਮਾਡਲ ਲਈ ਲਿੰਕ ਕੀਤੇ ਗਏ [ਮੌਜੂਦਾ ਪ੍ਰਾਂਪਟ-ਏਜੰਟ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) ਨੂੰ ਵਰਤੋ। ਪੁਰਾਣਾ ਉਦਾਹਰਣ ਇੱਕ ਯੂਜ਼ਰ-ਨਿਰਧਾਰਿਤ ਟੂਲ ਨਾਲ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### ਮੁੱਖ ਸੰਕਲਪ

Microsoft Foundry Agent Service ਵਿੱਚ ਹੇਠ ਲਿਖੇ ਮੁੱਖ ਸੰਕਲਪ ਹਨ:

- **ਏਜੰਟ**. Microsoft Foundry Agent Service Microsoft Foundry ਨਾਲ ਇੰਟੀਗ੍ਰੇਟ ਕਰਦਾ ਹੈ। Microsoft Foundry ਵਿੱਚ, ਇੱਕ AI ਏਜੰਟ "ਸਿਆਣਾ" ਮਾਈਕਰੋਸਰਵਿਸ ਵਜੋਂ ਕੰਮ ਕਰਦਾ ਹੈ ਜੋ ਸਵਾਲਾਂ ਦਾ ਜਵਾਬ ਦੇ ਸਕਦਾ ਹੈ (RAG), ਕਾਰਜ ਕਰ ਸਕਦਾ ਹੈ, ਜਾਂ ਪੂਰੀ ਤਰ੍ਹਾਂ ਵਰਕਫਲੋਅਜ਼ ਨੂੰ ਆਟੋਮੇਟ ਕਰ ਸਕਦਾ ਹੈ। ਇਹ ਸਮਰੱਥਾ ਜਨਰਟਿਵ AI ਮਾਡਲਜ਼ ਦੀ ਤਾਕਤ ਨੂੰ ਟੂਲਜ਼ ਨਾਲ ਮਿਲਾ ਕੇ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ ਜਿਹੜੇ ਇਸਨੂੰ ਅਸਲੀ ਦੁਨੀਆ ਦੇ ਡੇਟਾ ਸਰੋਤਾਂ ਤੱਕ ਪਹੁੰਚ ਅਤੇ ਇੰਟਰੈਕਟ ਕਰਨ ਦਿੰਦੇ ਹਨ। ਇੱਕ ਏਜੰਟ ਦਾ ਉਦਾਹਰਣ ਇੱਥੇ ਦਿੱਤਾ ਹੈ:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    ਇਸ ਉਦਾਹਰਣ ਵਿੱਚ, ਇੱਕ ਏਜੰਟ ਮਾਡਲ `gpt-5-mini`, ਇੱਕ ਨਾਮ `my-agent`, ਅਤੇ ਹੁਕਮ `You are helpful agent` ਨਾਲ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਏਜੰਟ ਕੋਡ ਵਿਵਰਣ ਕਾਰਜ ਕਰਨ ਲਈ ਟੂਲ ਅਤੇ ਸਰੋਤ ਨਾਲ ਲੈਸ ਹੈ।

- **ਥ੍ਰੈਡ ਅਤੇ ਸੁਨੇਹੇ**. ਥ੍ਰੈਡ ਇਕ ਹੋਰ ਮਹੱਤਵਪੂਰਣ ਸੰਕਲਪ ਹੈ। ਇਹ ਇੱਕ ਗੱਲਬਾਤ ਜਾਂ ਏਜੰਟ ਅਤੇ ਯੂਜ਼ਰ ਵਿਚਕਾਰ ਇੰਟਰੈਕਸ਼ਨ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ। ਥ੍ਰੈਡ ਗੱਲਬਾਤ ਦੀ ਪ੍ਰਗਤੀ ਨੂੰ ਟਰੈਕ ਕਰਨ, ਸੰਦਰਭ ਜਾਣਕਾਰੀ ਸੰਭਾਲਣ ਅਤੇ ਇੰਟਰੈਕਸ਼ਨ ਦੀ ਸਥਿਤੀ ਪ੍ਰਬੰਧਨ ਲਈ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਇੱਥੇ ਥ੍ਰੈਡ ਦਾ ਇੱਕ ਉਦਾਹਰਣ ਹੈ:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ, ਇੱਕ ਥ੍ਰੈਡ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਇਸ ਤੋਂ ਬਾਅਦ, ਥ੍ਰੈਡ ਨੂੰ ਇੱਕ ਸੁਨੇਹਾ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ। `create_and_process_run` ਕਾਲ ਕਰਕੇ, ਥ੍ਰੈਡ ਉੱਤੇ ਕੰਮ ਕਰਨ ਲਈ ਏਜੰਟ ਨੂੰ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ। ਆਖਿਰ ਵਿੱਚ, ਸੁਨੇਹਿਆਂ ਨੂੰ ਫੈਚ ਅਤੇ ਲੌਗ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਤਾਂ ਕਿ ਏਜੰਟ ਦੇ ਜਵਾਬ ਨੂੰ ਵੇਖਿਆ ਜਾ ਸਕੇ। ਇਹ ਸੁਨੇਹੇ ਗੱਲਬਾਤ ਦੀ ਪ੍ਰਗਤੀ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ ਜੋ ਯੂਜ਼ਰ ਅਤੇ ਏਜੰਟ ਵਿਚਕਾਰ ਹੋ ਰਹੀ ਹੈ। ਇਹ ਵੀ ਜਰੂਰੀ ਹੈ ਕਿ ਸਮਝੀਏ ਕਿ ਸੁਨੇਹੇ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਹੋ ਸਕਦੇ ਹਨ ਜਿਵੇਂ ਟੈਕਸਟ, ਛਵੀ, ਜਾਂ ਫਾਇਲ, ਜਿਸਦਾ ਅਰਥ ਹੈ ਕਿ ਏਜੰਟ ਦਾ ਕੰਮ ਉਦਾਹਰਣ ਵਜੋਂ ਇਕ ਛਵੀ ਜਾਂ ਟੈਕਸਟ ਜਵਾਬ ਤਿਆਰ ਕਰਨਾ ਹੋ ਸਕਦਾ ਹੈ। ਵਿਕਾਸਕਾਰ ਵਜੋਂ, ਤੁਸੀਂ ਇਹ ਜਾਣਕਾਰੀ ਅੱਗੇ ਪ੍ਰੋਸੈਸ ਕਰਨ ਜਾਂ ਯੂਜ਼ਰ ਨੂੰ ਪੇਸ਼ ਕਰਨ ਲਈ ਵਰਤ ਸਕਦੇ ਹੋ।

- **Microsoft Agent Framework ਨਾਲ ਇੰਟੀਗ੍ਰੇਟ ਹੁੰਦਾ ਹੈ**. Microsoft Foundry Agent Service Microsoft Agent Framework ਨਾਲ ਬਿਨਾ ਰੁਕਾਵਟ ਕੰਮ ਕਰਦਾ ਹੈ, ਜਿਸਦਾ ਅਰਥ ਹੈ ਕਿ ਤੁਸੀਂ `FoundryChatClient` ਵਰਤ ਕੇ ਏਜੰਟ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹੋ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ Agent Service ਰਾਹੀਂ ਉਤਪਾਦਨ ਸੰਦਰਭਾਂ ਵਿੱਚ ਤੈਅ ਕਰ ਸਕਦੇ ਹੋ।

**ਲਕੜੇ**: Microsoft Foundry Agent Service ਐਸੋ ਇੰਟਰਨੈਸ਼ਨਲ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ ਜਿਸਨੂੰ ਸੁਰੱਖਿਅਤ, ਸਕੇਲ ਕਰਨੀਯੋਗ, ਅਤੇ ਲਚਕੀਲੇ AI ਏਜੰਟ ਤੈਨਾਤੀ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

## ਇਨ੍ਹਾਂ ਰੁੱਖਾਂ ਵਿੱਚ ਕੀ ਫਰਕ ਹੈ?
 
ਇਹ ਲੱਗਦਾ ਹੈ ਕਿ ਕੁਝ ਓਵਰਲੈਪ ਹੈ, ਪਰ ਡਿਜ਼ਾਈਨ, ਸਮਰਥਾਵਾਂ, ਅਤੇ ਲਕੜੇ ਦੇ ਸਕੱਤਰ ਵਿੱਚ ਕੁਝ ਮੁੱਖ ਫਰਕ ਹਨ:
 
- **Microsoft Agent Framework (MAF)**: ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਉਤਪਾਦਨ-ਤਿਆਰ SDK ਹੈ। ਇਹ ਟੂਲ ਕਾਲਿੰਗ, ਗੱਲਬਾਤ ਪ੍ਰਬੰਧਨ, ਅਤੇ Azure ਪਛਾਣ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਲਈ ਸੁਚੱਜਾ API ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ।
- **Microsoft Foundry Agent Service**: Microsoft Foundry ਵਿੱਚ ਏਜੰਟ ਲਈ ਪਲੇਟਫਾਰਮ ਅਤੇ ਤੈਅ ਸੇਵਾ ਹੈ। ਇਹ Azure OpenAI, Azure AI Search, Bing Search, ਅਤੇ ਕੋਡ ਐਗਜ਼ੀਕਿੂਸ਼ਨ ਵਰਗੀਆਂ ਸੇਵਾਵਾਂ ਨਾਲ ਬਣੀਕੁਆ ਬਣਾਈ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ।
 
ਫਿਰ ਵੀ ਨਹੀਂ ਪਤਾ ਕਿ ਕਿਹੜਾ ਚੁਣਨਾ ਹੈ?

### ਲਕੜੇ
 
ਆਓ ਕੁਝ ਆਮ ਲਕੜੇ ਦੇਖੀਏ ਜੋ ਤੁਹਾਡੇ ਵਿੱਚ ਸਹਾਇਕ ਹੋ ਸਕਦੇ ਹਨ:
 
> ਸਵਾਲ: ਮੈਂ ਉਤਪਾਦਨ AI ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾ ਰਿਹਾ ਹਾਂ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂ ਕਰਨਾ ਚਾਹੁੰਦਾ ਹਾਂ
>

>ਜਵਾਬ: Microsoft Agent Framework ਚੰਗਾ ਵਿਕਲਪ ਹੈ। ਇਹ `FoundryChatClient` ਰਾਹੀਂ ਸਧਾਰਣ, ਪਾਈਥਾਨ-ਸ਼ੈਲੀ API ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ ਜੋ ਤੁਹਾਨੂੰ ਸਿਰਫ ਕੁਝ ਕੋਡ ਲਾਈਨਾਂ ਵਿੱਚ ਟੂਲ ਅਤੇ ਨਿਰਦੇਸ਼ਾਂ ਵਾਲੇ ਏਜੰਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਦਿੰਦਾ ਹੈ।

>ਸਵਾਲ: ਮੈਨੂੰ ਇੰਟਰਪ੍ਰਾਈਜ਼-ਗਰੇਡ ਤੈਨਾਤੀ ਦੀ ਲੋੜ ਹੈ ਜਿਸ ਵਿੱਚ Azure ਇੰਟੀਗ੍ਰੇਸ਼ਨਸ (ਜਿਵੇਂ Search ਅਤੇ ਕੋਡ ਐਗਜ਼ੀਕਿੂਸ਼ਨ) ਵੀ ਹੋਣ
>
>ਜਵਾਬ: Microsoft Foundry Agent Service ਸਭ ਤੋਂ ਵਧੀਆ ਫਿੱਟ ਹੈ। ਇਹ ਇੱਕ ਪਲੇਟਫਾਰਮ ਸੇਵਾ ਹੈ ਜੋ ਕਈ ਮਾਡਲ, Azure AI Search, Bing Search, ਅਤੇ Azure Functions ਦੀ ਬਿਲਟ-ਇਨ ਸਮਰੱਥਾ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। ਇਹ Foundry ਪੋਰਟਲ ਵਿੱਚ ਤੁਹਾਡੇ ਏਜੰਟ ਬਣਾਉਣ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਵੱਡੇ ਪੱਧਰ 'ਤੇ ਤੈਅ ਕਰਨ ਨੂੰ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ।
 
> ਸਵਾਲ: ਮੈਂ ਅਜੇ ਵੀ ਔਝਾਈ ਵਿੱਚ ਹਾਂ, ਕੁਝ ਇੱਕ ਵਿਕਲਪ ਦਿਓ
>
>ਜਵਾਬ: ਪਹਿਲਾਂ Microsoft Agent Framework ਨਾਲ ਆਪਣੇ ਏਜੰਟ ਬਣਾਓ, ਫਿਰ ਜਦੋਂ ਤੁਸੀਂ ਉਤਪਾਦਨ ਵਿੱਚ ਤੈਅ ਅਤੇ ਸਕੇਲ ਕਰਨ ਦੀ ਲੋੜ ਹੋਵੇ ਤਾਂ Microsoft Foundry Agent Service ਵਰਤੋ। ਇਸ ਤਰੀਕੇ ਨਾਲ ਤੁਸੀਂ ਆਪਣੀ ਏਜੰਟ ਤਰਕੀਬ 'ਤੇ ਤੇਜ਼ੀ ਨਾਲ ਦੁਹਰਾਈ ਕਰ ਸਕਦੇ ਹੋ ਅਤੇ ਇੰਟਰਪ੍ਰਾਈਜ਼ ਤੈਨਾਤੀ ਲਈ ਸਾਫ਼ ਰਾਹ ਪ੍ਰਾਪਤ kar sakde ho.
 
ਆਓ ਇੱਕ ਸਾਰਣੀ ਵਿੱਚ ਮੁੱਖ ਫਰਕ ਸੰਖੇਪ ਕਰੀਏ:

| ਫਰੇਮਵਰਕ | ਧਿਆਨ | ਮੁੱਖ ਸੰਕਲਪ | ਲਕੜੇ |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ਸਾਦਾ ਕੀਤਾ ਗਿਆ ਏਜੰਟ SDK ਜਿਸ ਵਿੱਚ ਟੂਲ ਕਾਲਿੰਗ ਸਮੇਤ | ਏਜੰਟ, ਟੂਲ, ਅਜ਼ੂਰ ਆਈਡੈਂਟਿਟੀ | AI ਏਜੰਟ ਬਣਾਉਣਾ, ਟੂਲ ਦੀ ਵਰਤੋਂ, ਬਹੁ-ਕਦਮੀ ਵਰਕਫਲੋਜ਼ |
| Microsoft Foundry Agent Service | ਲਚਕੀਲੇ ਮਾਡਲ, ਕਾਰੋਬਾਰੀ ਸੁਰੱਖਿਆ, ਕੋਡ ਜਨਰੇਸ਼ਨ, ਟੂਲ ਕਾਲਿੰਗ | ਮੋਡੀਊਲਾਰਿਟੀ, ਸਹਿਯੋਗ, ਪ੍ਰਕਿਰਿਆ ਦਾ ਪ੍ਰਬੰਧਨ | ਸੁਰੱਖਿਅਤ, ਸਕੇਲ ਕਰਨ ਯੋਗ, ਅਤੇ ਲਚਕੀਲਾ AI ਏਜੰਟ ਡੀਪਲੌਇਮੈਂਟ |

## ਇੱਕ ਨਜ਼ਰ ਵਿੱਚ ਮਾਇਕ੍ਰੋਸਾਫਟ ਏਜੰਟ ਕਿਸਮਾਂ

ਮਾਇਕ੍ਰੋਸਾਫਟ ਏਜੰਟਾਂ ਨੂੰ ਪਲੇਟਫਾਰਮ ਅਨੁਸਾਰ ਵਰਗੀਕ੍ਰਿਤ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕੋ ਸ਼ਬਦ ਵੱਖ-ਵੱਖ ਚੋਣਾਂ ਬਿਆਨ ਕਰ ਸਕਦਾ ਹੈ। ਇੱਕ ਸਵਾਲ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ: **ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਰਨਟਾਈਮ ਕੌਣ ਚਲਾਉਂਦਾ ਹੈ — ਮਾਇਕ੍ਰੋਸਾਫਟ ਜਾਂ ਤੁਸੀਂ?** ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦਾ ਮਤਲਬ ਹੁੰਦਾ ਹੈ ਅਗਲਾ ਕਦਮ ਕਿਸ ਤਰ੍ਹਾਂ ਲਿਆ ਜਾਵੇ: ਮਾਡਲ ਕਾਲ ਕਰਨਾ, ਟੂਲ ਦੀ ਵਰਤੋਂ ਕਰਨੀ, ਜਾਂ ਕੰਮ ਸੌਂਪਣਾ। ਰਨਟਾਈਮ ਉਹ ਵਾਤਾਵਰਨ ਹੈ ਜੋ ਉਹਨਾਂ ਕਦਮਾਂ ਨੂੰ ਅਮਲ ਕਰਦਾ ਹੈ।

ਇਸ ਸਵਾਲ ਨੂੰ ਪਾਠ 01 ਵਿੱਚ ਵਰਤੀ ਗਈ ਵਰਤਾਰਾ-ਆਧਾਰਿਤ ਏਜੰਟ ਕਿਸਮਾਂ ਤੋਂ ਵੱਖਰਾ ਰੱਖੋ। ਇੱਕ ਲਕਸ਼-ਆਧਾਰਿਤ ਯਾਤਰਾ ਸਹਾਇਕ ਕਈ ਵੱਖ-ਵੱਖ ਮਾਇਕ੍ਰੋਸਾਫਟ ਪਲੇਟਫਾਰਮਾਂ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦਾ ਹੈ। ਇੱਥੇ, ਤੁਸੀਂ ਇਹ ਚੁਣ ਰਹੇ ਹੋ ਕਿ ਇਸਨੂੰ ਕਿਵੇਂ ਬਣਾਇਆ ਅਤੇ ਚਲਾਇਆ ਜਾਵੇ, ਨਾ ਕਿ ਇਸ ਦਾ ਮਕਸਦ ਬਦਲ ਰਹੇ ਹੋ। ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਤੈਅ ਕਰੋ ਕਿ ਏਜੰਟ ਦੇ ਨਿਰਵਾਹ ਵਿੱਚ ਕਿੰਨਾ ਹਿੱਸਾ ਤੁਹਾਨੂੰ ਆਪਣਾ ਰੱਖਣਾ ਹੈ, ਫਿਰ ਪਲੇਟਫਾਰਮ ਵਿਕਲਪਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।

### Microsoft 365 Copilot

ਜੇਕਰ ਤੁਹਾਡੇ ਉਪਭੋਗੀ Microsoft 365 Copilot ਵਿੱਚ ਕੰਮ ਕਰਦੇ ਹਨ, ਤਾਂ Copilot ਦੇ ਆਪਣੇ ਇੰਜਣ ਨੂੰ ਵਧਾਉਣ ਅਤੇ ਸੁਤੰਤਰ ਏਜੰਟ ਨੂੰ ਜੋੜਨ ਵਿਚਕਾਰ ਚੁਣੋ। ਦੋਹਾਂ ਤਰੀਕੇ ਏਜੰਟ ਨੂੰ ਉਹਥੇ ਰੱਖ ਸਕਦੇ ਹਨ ਜਿੱਥੇ ਲੋਕ ਕੰਮ ਕਰਦੇ ਹਨ; ਮਹੱਤਵਪੂਰਨ ਫਰਕ ਹੈ ਕਿ ਇਸਦੇ ਮਾਡਲਾਂ ਅਤੇ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ 'ਤੇ ਕੌਣ ਨਿਯੰਤਰਣ ਰੱਖਦਾ ਹੈ।

| ਕਿਸਮ | ਇਹ ਕੀ ਹੈ | ਕੌਣ ਚਲਾਉਂਦਾ ਹੈ | ਨਾਲ ਬਣਾਓ |
| --- | --- | --- | --- |
| ਘੋਸ਼ਣਾਤਮਕ ਏਜੰਟ | Copilot ਦੇ ਅਾਰਕੇਸਟ੍ਰੇਟਰ ਅਤੇ ਮਾਡਲਾਂ ਵਿੱਚ ਤੁਹਾਡੇ ਨਿਰਦੇਸ਼, ਗਿਆਨ, ਅਤੇ ਕਿਰਿਆਵਾਂ ਜੋੜਦਾ ਹੈ। Microsoft 365 ਦੀ ਸੁਰੱਖਿਆ, ਅਨੁਕੂਲਤਾ ਅਤੇ ਰੈਪੋਨਸਿਬਲ AI ਲੋੜਾਂ ਨੂੰ ਅਵਲਬਧ ਕਰਦਾ ਹੈ। | Microsoft Microsoft 365 ਵਿੱਚ ਇੰਜਣ ਚਲਾਉਂਦਾ ਹੈ। ਕੋਈ ਵਾਧੂ ਏਜੰਟ ਹੋਸਟਿੰਗ ਨਹੀਂ। | Agent Builder ਜਾਂ Copilot Studio; Work IQ Dev Tools ਇਸ ਸਮੇਂ ਪ੍ਰੋ-ਕੋਡ ਸਹਾਇਤਕ ਸਿenarioਜ਼ ਲਈ ਸਿਫਾਰਸ਼ੀ ਹੈ। |
| ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ | ਗੁੰਝਲਦਾਰ, ਸਵੈਚਾਲਿਤ, ਜਾਂ ਏਜੰਟ-ਟੂ-ਏਜੰਟ ਮਾਮਲਿਆਂ ਲਈ ਮਾਡਲ, ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ, ਗਿਆਨ ਅਤੇ ਕੌਸ਼ਲਾਂ ਚੁਣਨ ਦੀ ਆਜ਼ਾਦੀ ਦਿੰਦਾ ਹੈ। | ਤੁਹਾਡੇ ਚੁਣੇ ਗਏ ਇੰਜਣ Copilot ਦੇ ਬਿਲਟ-ਇਨ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਤੋਂ ਬਾਹਰ ਚਲਦੇ ਹਨ। ਕਸਟਮ ਹੱਲਾਂ ਲਈ Microsoft 365 ਤੋਂ ਬਾਹਰ ਹੋਸਟਿੰਗ ਲੋੜੀਂਦੀ ਹੈ; Copilot Studio ਸੰਜਾਲਤ ਵਿਕਲਪ ਹੁੰਦਾ ਹੈ। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

ਕੇਵਲ ਉਸ ਐਪ ਦੀ ਥਾਂ ਤੇ ਨਾ ਚੁਣੋ ਜਿੱਥੇ ਏਜੰਟ ਪ੍ਰਗਟ ਹੁੰਦਾ ਹੈ। Teams ਜਾਂ Outlook ਦਾ ਅਨੁਭਵ ਆਟੋਮੈਟੀਕ ਤੌਰ 'ਤੇ ਘੋਸ਼ਣਾਤਮਕ ਏਜੰਟ ਦਾ ਸੁਚਕ ਨਹੀਂ। ਜੇ ਤੁਸੀਂ ਉਸ ਅਨੁਭਵ ਦੇ ਪਿਛੇ ਆਪਣੇ ਮਾਡਲਾਂ ਅਤੇ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਚਾਹੁੰਦੇ ਹੋ ਤਾਂ ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ ਬਾਰੇ ਸੋਚੋ। ਕਸਟਮ ਇੰਜਣ ਨਾਲ, ਤੁਸੀਂ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਦੇ ਲਿਆਬਧ ਹੋ ਕਿ ਤੁਹਾਡਾ ਹੱਲ ਇਸ ਦੀ ਸੁਰੱਖਿਆ, ਅਨੁਕੂਲਤਾ ਅਤੇ ਰੈਸਪੋਨਸਿਬਲ AI ਲੋੜਾਂ ਨੂੰ ਪੂਰਾ ਕਰਦਾ ਹੈ।

### Microsoft Foundry Agent Service

ਅਜ਼ੂਰ ਵਿੱਚ, Foundry Agent Service ਵਿਵਰਣ ਅਤੇ ਕੋਡ ਵਿੱਚ ਇੱਕੋ ਜਿਹਾ ਚੋਣ ਦਿੰਦਾ ਹੈ। ਜਦੋਂ ਤੁਹਾਡੇ ਨਿਰਦੇਸ਼, ਮਾਡਲ ਅਤੇ ਟੂਲਜ਼ ਤੁਹਾਡੀ ਲੋੜ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ, ਤਾਂ ਇੱਕ ਪ੍ਰਾਮਪਟ ਏਜੰਟ ਚੁਣੋ। ਜਦੋਂ ਤੁਹਾਡੇ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਫਰੇਮਵਰਕ ਅਤੇ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਇੱਕ ਹੋਸਟਿਡ ਏਜੰਟ ਚੁਣੋ।

| ਕਿਸਮ | ਇਹ ਕੀ ਹੈ | ਕੌਣ ਚਲਾਉਂਦਾ ਹੈ | ਇਹ ਕਦੋਂ ਚੁਣੋ |
| --- | --- | --- | --- |
| ਪ੍ਰਾਮਪਟ ਏਜੰਟ | ਮਾਡਲ, ਨਿਰਦੇਸ਼ ਅਤੇ ਟੂਲਜ਼ ਦੀ ਵਰਜਨ ਕੀਤੀ ਵਿਵਸਥਾ, Responses API ਰਾਹੀਂ ਕਾਲ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। | Foundry ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਰਨਟਾਈਮ ਚਲਾਉਂਦਾ ਹੈ। | ਤੁਸੀਂ ਸਭ ਤੋਂ ਤੇਜ਼ ਰਸਤਾ ਚਾਹੁੰਦੇ ਹੋ ਬਿਨਾਂ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਕੋਡ ਡੀਪਲੌਇ ਕੀਤੇ। |
| ਵੋਈਸ-ਆਧਾਰਿਤ ਪ੍ਰਾਮਪਟ ਏਜੰਟ | Voice Live ਰਾਹੀਂ ਜੁੜਿਆ ਇੱਕ ਅਸਲ ਸਮੇਂ ਦੀ ਵੋਈਸ ਏਜੰਟ। | Foundry ਵੋਈਸ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਨੂੰ ਸੰਭਾਲਦਾ ਹੈ। | ਤੁਸੀਂ ਬਿਨਾਂ ਵੋਈਸ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਹੋਸਟ ਕੀਤੇ ਬੋਲੀ ਜਾਨ ਵਾਲੀਆਂ ਗੱਲਬਾਤਾਂ ਦੀ ਲੋੜ ਹੈ। |
| ਹੋਸਟਿਡ ਏਜੰਟ | ਤੁਹਾਡਾ ਕੋਡ ਅਤੇ ਫਰੇਮਵਰਕ, ਜਿਵੇਂ ਕਿ Microsoft Agent Framework ਜਾਂ LangGraph, ਕੰਟੇਨਰ ਵਿੱਚ ਚਲ ਰਹੇ ਹਨ। | ਤੁਸੀਂ ਏਜੰਟ ਲੌਜਿਕ ਦੇ ਮਾਲਕ ਹੋ; Foundry ਐਂਡਪੌਇੰਟ, ਆਈਡੈਂਟਿਟੀ, ਸਕੇਲਿੰਗ ਅਤੇ ਅਭਿਨਵੇਸ਼ਤਾ ਸਪਲਾਈ ਕਰਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਆਪਣਾ ਫਰੇਮਵਰਕ, ਸਟੇਟ, ਮਿਡਲਵੇਅਰ, ਜਾਂ ਬਹੁ-ਏਜੰਟ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦਾ ਹੈ। ਇਹ ਕੋਰਸ ਦੇ Agent Framework ਕੋਡ ਲਈ ਡੀਪਲੌਇਮੈਂਟ ਰਸਤਾ ਹੈ। |

Foundry ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਇੱਕ ਸੇਵ ਕੀਤੇ ਹੋਏ ਏਜੰਟ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। ਜੇ ਤੁਹਾਡਾ ਐਪਲੀਕੇਸ਼ਨ ਹਰ ਬੇਨਤੀ 'ਤੇ ਮਾਡਲ, ਨਿਰਦੇਸ਼ ਅਤੇ ਟੂਲ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ, ਤਾਂ Responses API ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰੋ। ਇਸ ਵਿਕਲਪ ਨੂੰ ਇੱਕ ਸੇਵ ਕੀਤੇ ਪ੍ਰਾਮਪਟ ਏਜੰਟ ਤੋਂ ਵੱਖਰਾ ਰੱਖੋ: ਏਜੰਟ ਦੀ ਪਰਿਭਾਸ਼ਾ ਤੁਹਾਡੇ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ ਨਾ ਕਿ ਵਰਜਨ ਕੀਤੇ ਹੋਏ Foundry ਏਜੰਟ ਸਰੋਤ ਵਿੱਚ।

> [!NOTE]
> Foundry ਘੋਸ਼ਣਾਤਮਕ ਵਰਕਫਲੋ (ਪ੍ਰੀਵਿਊ) 1 ਦਸੰਬਰ 2026 ਨੂੰ ਬੰਦ ਹੋ ਗਏ। ਇਸ ਦੀ ਜਗ੍ਹਾ Microsoft Agent Framework ਨਾਲ ਕੋਡ-ਆਧਾਰਿਤ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਇਹ ਬੰਦ ਹੋਣਾ ਹੋਸਟਿਡ ਏਜੰਟਾਂ ਵਿੱਚ ਕੋਡ-ਆਧਾਰਿਤ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ 'ਤੇ ਪ੍ਰਭਾਵ ਨਹੀਂ ਪਾਉਂਦਾ। ਵੇਖੋ [workflow migration guidance](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code)।

### Microsoft Copilot harness — ਇੱਕ ਰਨਟਾਈਮ, ਨਵਾਂ ਏਜੰਟ ਕਿਸਮ ਨਹੀਂ

ਇੱਕ harness ਮਾਡਲ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਚਲਦਾ ਇੰਜਣ ਹੈ ਜੋ ਏਜੰਟ ਲੂਪ ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ। **Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ)** ਰਨਟਾਈਮ 'ਤੇ ਅਗਲਾ ਕਦਮ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ, ਟੂਲਾਂ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ, ਕੌਸ਼ਲਾਂ ਇੱਥੇ ਲਾਗੂ ਕਰਦਾ ਹੈ, ਸੈਂਡਬਾਕਸ ਵਿੱਚ ਫਾਈਲਾਂ ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਸਹਾਇਕ ਏਜੰਟਾਂ ਨੂੰ ਕੰਮ ਸੌਂਪਦਾ ਹੈ। ਮਾਇਕ੍ਰੋਸਾਫਟ ਉਹ ਲੂਪ ਅਤੇ ਸੈਂਡਬਾਕਸ ਚਲਾਉਂਦਾ ਹੈ; ਤੁਸੀਂ ਗਿਆਨ, ਕੌਸ਼ਲ, ਅਤੇ ਟੂਲ ਸਪਲਾਈ ਕਰਦੇ ਹੋ।

**Foundry (ਪਬਲਿਕ ਪ੍ਰੀਵਿਊ)** ਵਿੱਚ, 28 ਅਕਤੂਬਰ 2026 ਨੂੰ ਘੋਸ਼ਿਤ, harness ਪ੍ਰਾਮਪਟ ਏਜੰਟਾਂ ਲਈ ਇਕ ਵਿਕਲਪਿਕ ਰਨਟਾਈਮ ਹੈ। ਤੁਹਾਡਾ ਸਰੋਤ ਇੱਕ ਪ੍ਰਾਮਪਟ ਏਜੰਟ ਹੀ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਤੁਸੀਂ ਅਜੇ ਵੀ Responses API ਰਾਹੀਂ ਇਸ ਨੂੰ ਕਾਲ ਕਰਦੇ ਹੋ। ਇਹ ਰਨਟਾਈਮ ਚੁਣਨਾ ਤੁਹਾਡੇ ਏਜੰਟ ਨੂੰ ਹੋਸਟਿਡ ਏਜੰਟ ਵਿੱਚ ਨਹੀਂ ਬਦਲਦਾ।

ਇਹ ਬਣਾਇਆ ਹੋਇਆ ਫਾਈਲ-ਸਿਸਟਮ, ਸ਼ੈੱਲ, ਵੈੱਬ-ਫੈਚ ਅਤੇ ਸਹਾਇਕ ਏਜੰਟ ਟੂਲਾਂ ਨੂੰ ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ, ਨਾਲ ਹੀ MCP ਟੂਲਾਂ ਅਤੇ `SKILL.md` ਨਾਲ ਪੈਕ ਕੀਤੇ ਦੁਬਾਰਾ ਵਰਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਕੌਸ਼ਲਾਂ। ਹਰ ਗੱਲਬਾਤ ਨੂੰ ਵੱਖਰਾ ਸੈਂਡਬਾਕਸਡ ਵਿਸਥਾਪਨ ਮਿਲਦਾ ਹੈ। ਇਸ ਵਿਚਾਰ ਨੂੰ [ਪਾਠ 12 ਵਿੱਚ ਸੰਦਰਭ ਇੰਜੀਨੀਅਰਿੰਗ](../12-context-engineering/README.md) ਨਾਲ ਜੋੜੋ: ਕੌਸ਼ਲ ਏਜੰਟ ਨੂੰ ਦੁਬਾਰਾ ਵਰਤਣ ਯੋਗ ਕਾਰਜ ਅਤੇ ਉਸਦੇ ਕੰਮ ਲਈ ਸਹਾਇਕ ਸੰਦਰਭ ਦਿੰਦੇ ਹਨ।

**Copilot Studio (ਪ੍ਰੀਵਿਊ)** ਵਿੱਚ, harness ਸਟੈਂਡਰਡ harness ਦਾ ਬਦਲ ਹੈ। ਏਜੰਟ ਨੂੰ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਵਰਣਨ ਕਰੋ ਨਾ ਕਿ ਖਾਸ ਗੱਲਬਾਤ ਵਿਸ਼ਿਆਂ ਨੂੰ ਲਿਖੋ। ਕੌਸ਼ਲ ਪ੍ਰਾਮਪਟ ਟੂਲਾਂ ਦੀ ਥਾਂ ਲੈਂਦੇ ਹਨ, ਹੁੱਕ ਵਿਸ਼ਿਆਂ ਦੀ ਥਾਂ, ਅਤੇ ਕੋਡ ਇੰਟਰਪ੍ਰੀਟਰ ਸ਼ਾਮਲ ਹੈ। ਮੈਮ ਹੋਰੀ (ਪ੍ਰੀਵਿਊ) ਪਿਛਲੇ ਇੰਟਰਐਕਸ਼ਨਾਂ ਤੋਂ ਸੰਦਰਭ ਜੋੜਦਾ ਹੈ; ਬੁਨਿਆਦੀ ਯਾਦਦਾਸ਼ਤ ਸਿਧਾਂਤਾਂ ਲਈ [ਪਾਠ 13](../13-agent-memory/README.md) ਵੇਖੋ। ਇਹ ਏਜੰਟ ਬਣਾਉਣਾ, ਪਰਖਣਾ, ਮੁਲਾਂਕਣ ਅਤੇ ਵਰਤੋਂ ਕਰਨਾ Copilot ਸਰਟੀਫਿਕੇਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲੀ ਬਿਲਿੰਗ ਨਾਲ ਖ਼ਤਮ ਹੋ ਸਕਦਾ ਹੈ।

ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੀਵਿਊ ਸੀਮਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। Foundry ਵਿੱਚ, harness ਸਿਰਫ਼ ਏਜੰਟ ਬਣਾਉਂਦੇ ਸਮੇਂ ਚੁਣੋ; ਮੌਜੂਦਾ ਏਜੰਟ ਨੂੰ ਬਦਲ ਨਹੀਂ ਸਕਦੇ, ਅਤੇ ਆਪਣਾ ਮਾਡਲ ਲਿਆਉਣਾ ਸਹਾਇਤਿਤ ਨਹੀਂ। Copilot Studio ਵਿੱਚ ਵੀ ਤੁਸੀਂ ਬਣਾਉਂਦੇ ਸਮੇਂ ਚੁਣਦੇ ਹੋ, ਪਰ ਮੌਜੂਦਾ ਦਸਤਾਵੇਜ਼ ਸਧਾਰਣ harness ਏਜੰਟ ਤੋਂ harness-ਸਮਰਥਿਤ ਏਜੰਟ ਬਣਾਉਣ ਦੀ ਸਹਾਇਤਾ ਕਰਦਾ ਹੈ; ਵਾਪਸ ਬਦਲਣਾ ਸੰਭਵ ਨਹੀਂ। ਇਹ ਨਹੀਂ ਸਮਝੋ ਕਿ ਦੋਹਾਂ ਪਲੇਟਫਾਰਮਾਂ ਵਿੱਚ ਇੱਕੋ ਜਿਹੀਆਂ ਮਾਈਗ੍ਰੇਸ਼ਨ ਚੋਣਾਂ ਹਨ। ਮਾਇਕ੍ਰੋਸਾਫਟ Foundry harness ਪ੍ਰੀਵਿਊ ਨੂੰ ਉਤਪਾਦਕ ਵਰਕਲੋਡ ਲਈ ਸਿਫਾਰਸ਼ ਨਹੀਂ ਕਰਦਾ।

### ਮੈਂ ਕਿਹੜਾ ਚੁਣਾਂ?

> ਸਵਾਲ: ਮੇਰਾ ਏਜੰਟ Teams ਜਾਂ Outlook ਵਿੱਚ ਹੈ, ਅਤੇ ਮੈਂ ਚਾਹੁੰਦਾ ਹਾਂ ਕਿ ਮਾਇਕ੍ਰੋਸਾਫਟ ਸਾਰਾ ਕੰਮ ਚਲਾਏ।
>
> ਜਵਾਬ: Microsoft 365 Copilot ਦੇ ਇੰਜਣ ਵਾਲਾ ਇੱਕ ਘੋਸ਼ਣਾਤਮਕ ਏਜੰਟ ਚੁਣੋ।

> ਸਵਾਲ: ਮੈਨੂੰ ਅਜ਼ੂਰ ਵਿੱਚ ਸਭ ਤੋਂ ਤੇਜ਼ ਅਤੇ ਨਿਯੰਤਰਿਤ ਏਜੰਟ ਚਾਹੀਦਾ ਹੈ।
>
> ਜਵਾਬ: Foundry ਪ੍ਰਾਮਪਟ ਏਜੰਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।

> ਸਵਾਲ: ਮੇਰੇ ਪ੍ਰਾਮਪਟ ਏਜੰਟ ਨੂੰ ਬਹੁ-ਕਦਮੀ ਫਾਈਲ, ਟੂਲ, ਅਤੇ ਕੌਸ਼ਲ ਕੰਮ ਚਾਹੀਦਾ ਹੈ, ਅਤੇ ਪ੍ਰੀਵਿਊ ਠੀਕ ਹੈ।
>
> ਜਵਾਬ: Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ) ਵਾਲਾ ਪ੍ਰਾਮਪਟ ਏਜੰਟ ਵਿਚਾਰੋ।

> ਸਵਾਲ: ਮੈਨੂੰ ਆਪਣਾ ਫਰੇਮਵਰਕ, ਸਟੇਟ, ਮਿਡਲਵੇਅਰ, ਜਾਂ ਬਹੁ-ਏਜੰਟ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦਾ ਹੈ।
>
> ਜਵਾਬ: Foundry ਹੋਸਟਿਡ ਏਜੰਟ ਚੁਣੋ।

> ਸਵਾਲ: ਮੈਨੂੰ ਆਪਣੇ ਮਾਡਲ ਅਤੇ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ ਹੈ, ਪਰ ਉਪਭੋਗੀ Microsoft 365 Copilot ਵਿੱਚ ਏਜੰਟ ਨਾਲ ਮਿਲਦੇ ਹਨ।
>
> ਜਵਾਬ: ਇੱਕ ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ ਚੁਣੋ।

ਮੁੱਖ ਸਿਧਾਂਤ: **ਮਾਇਕ੍ਰੋਸਾਫਟ ਨੂੰ ਦਿਮਾਗ ਚਲਾਉਣਾ ਹੈ? ਘੋਸ਼ਣਾਤਮਕ ਜਾਂ ਪ੍ਰਾਮਪਟ ਏਜੰਟ। ਦਿਮਾਗ ਖੁਦ ਸੰਭਾਲਣਾ ਹੈ? ਕਸਟਮ ਇੰਜਣ ਜਾਂ ਹੋਸਟਿਡ ਏਜੰਟ।** ਇੱਥੇ "ਦਿਮਾਗ" ਦਾ ਮਤਲਬ ਹੈ ਅਾਰਕੇਸਟ੍ਰੇਸ਼ਨ, ਸਿਰਫ ਮਾਡਲ ਚੋਣ ਨਹੀਂ।

### ਗਿਆਨ ਚੈੱਕ

**1. ਕੀ Microsoft Copilot harness ਨਵਾਂ ਏਜੰਟ ਕਿਸਮ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

ਨਹੀਂ। ਇਹ ਰਨਟਾਈਮ ਚੋਣ ਹੈ; ਇੱਕ Foundry ਪ੍ਰਾਮਪਟ ਏਜੰਟ ਪ੍ਰਾਮਪਟ ਏਜੰਟ ਹੀ ਰਹਿੰਦਾ ਹੈ।
</details>

**2. ਕਿਹੜੀ Foundry ਏਜੰਟ ਕਿਸਮ Microsoft Agent Framework ਕੋਡ ਤਾਇਨਾਤ ਕਰਦੀ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

ਇੱਕ ਹੋਸਟਿਡ ਏਜੰਟ।
</details>

**3. ਕਿਹੜੀ Microsoft 365 ਏਜੰਟ ਕਿਸਮ Copilot ਦੇ ਆਪਣੇ ਅਾਰਕੇਸਟ੍ਰੇਟਰ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

ਇੱਕ ਘੋਸ਼ਣਾਤਮਕ ਏਜੰਟ।
</details>

## ਕੀ ਮੈਂ ਆਪਣੇ ਮੌਜੂਦਾ ਅਜ਼ੂਰ ਪਰਿਵਾਰ ਦੇ ਟੂਲਾਂ ਨੂੰ ਸਿੱਧੇ ਜੋੜ ਸਕਦਾ ਹਾਂ, ਜਾਂ ਮੈਨੂੰ ਖੁਦਮੁਖਤਿਆਰ ਹੱਲਾਂ ਦੀ ਲੋੜ ਹੈ?

ਜਵਾਬ ਹਾਂ ਹੈ, ਤੁਸੀਂ ਆਪਣੇ ਮੌਜੂਦਾ ਅਜ਼ੂਰ ਪਰਿਵਾਰ ਦੇ ਟੂਲਾਂ ਨੂੰ ਵਿਸ਼ੇਸ਼ ਤੌਰ 'ਤੇ Microsoft Foundry Agent Service ਨਾਲ ਸਿੱਧਾ ਜੋੜ ਸਕਦੇ ਹੋ, ਕਿਉਂਕਿ ਇਹ ਹੋਰ ਅਜ਼ੂਰ ਸੇਵਾਵਾਂ ਨਾਲ ਬਿਨਾਂ ਰੁਕਾਵਟ ਦੇ ਕੰਮ ਕਰਨ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਤੁਸੀਂ ਉਦਾਹਰਣ ਵਜੋਂ Bing, Azure AI Search, ਅਤੇ Azure Functions ਦਾ ਸਮੇਲ ਕਰ ਸਕਦੇ ਹੋ। Microsoft Foundry ਨਾਲ ਭੀ ਡੂੰਘਾ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਹੈ।

Microsoft Agent Framework ਵੀ Azure ਸੇਵਾਵਾਂ ਨਾਲ `FoundryChatClient` ਅਤੇ Azure ਆਈਡੈਂਟਿਟੀ ਰਾਹੀਂ ਜੁੜਦਾ ਹੈ, ਜੋ ਤੁਹਾਡੇ ਏਜੰਟ ਟੂਲਾਂ ਤੋਂ ਸਿੱਧਾ Azure ਸੇਵਾਵਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਦੀ ਆਗਿਆ ਦਿੰਦਾ ਹੈ।

## ਨਮੂਨਾ ਕੋਡ

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਹੋਰ ਲਰਣ ਵਾਲਿਆਂ ਨਾਲ ਮਿਲਣ ਲਈ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਵਿੱਚ ਸ਼ਾਮਿਲ ਹੋਵੋ, ਦਫ਼ਤਰ ਘੰਟਿਆਂ ਵਿੱਚ ਹਾਜ਼ਰੀ ਦਿਓ ਅਤੇ ਆਪਣੀਆਂ AI ਏਜੰਟ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰੋ।

## ਹਵਾਲੇ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework ਕੰਪ੍ਰਿਹੈਂਸਿਵ ਵੇਰਵਾ</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot ਘੋਸ਼ਣਾਤਮਕ ਅਤੇ ਕਸਟਮ ਇੰਜਣ ਏਜੰਟਾਂ ਦੀ ਤੁਲਨਾ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service ਵੇਰਵਾ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry ਵਿੱਚ ਪ੍ਰਾਮਪਟ ਏਜੰਟ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">ਪ੍ਰਾਂਪਟ ਏਜੰਟਾਂ ਨਾਲ ਮਾਈਕ੍ਰੋਸਾਫਟ ਕੋਪਾਇਲਟ ਹਾਰਨੈਸ ਦੀ ਵਰਤੋਂ ਕਰੋ (ਪ੍ਰੀਵਿਊ)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">ਫਾਊਂਡਰੀ ਵਿੱਚ ਮਾਈਕ੍ਰੋਸਾਫਟ ਕੋਪਾਇਲਟ ਹਾਰਨੈਸ ਦੀ ਘੋਸ਼ਣਾ (28 ਅਕਤੂਬਰ 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">ਕੋਪਾਇਲਟ ਸਟੂਡਿਓ ਵਿੱਚ ਮਾਈਕ੍ਰੋਸਾਫਟ ਕੋਪਾਇਲਟ ਹਾਰਨੈਸ (ਪ੍ਰੀਵਿਊ)</a>

## ਪਿਛਲੀ ਪਾਠ

[ਏਆਈ ਏਜੰਟਾਂ ਅਤੇ ਏਜੰਟ ਵਰਤੋਂ ਮਾਮਲਿਆਂ ਦਾ ਪਰਿਚਯ](../01-intro-to-ai-agents/README.md)

## ਅਗਲਾ ਪਾਠ

[ਏਜੰਟਿਕ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨਾਂ ਨੂੰ ਸਮਝਣਾ](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->