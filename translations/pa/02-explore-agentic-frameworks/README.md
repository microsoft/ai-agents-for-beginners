[![AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਦੀ ਪੜਚੋਲ](../../../translated_images/pa/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(ਇਸ ਪਾਠ ਦਾ ਵੀਡੀਓ ਦੇਖਣ ਲਈ ਉੱਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_

# AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਦੀ ਪੜਚੋਲ

AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਸਾਫਟਵੇਅਰ ਪਲੇਟਫਾਰਮ ਹਨ, ਜੋ AI ਏਜੰਟ ਬਣਾਉਣ, ਤੈਨਾਤ ਕਰਨ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਸਰਲ ਬਣਾਉਣ ਲਈ ਤਿਆਰ ਕੀਤੇ ਗਏ ਹਨ। ਇਹ ਫ੍ਰੇਮਵਰਕ ਡਿਵੈਲਪਰਾਂ ਨੂੰ ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਕੰਪੋਨੈਂਟ, ਐਬਸਟ੍ਰੈਕਸ਼ਨ ਅਤੇ ਟੂਲ ਦਿੰਦੇ ਹਨ, ਜੋ ਜਟਿਲ AI ਸਿਸਟਮਾਂ ਦਾ ਵਿਕਾਸ ਸੁਚਾਰੂ ਬਣਾਉਂਦੇ ਹਨ।

ਇਹ ਫ੍ਰੇਮਵਰਕ AI ਏਜੰਟ ਵਿਕਾਸ ਦੀਆਂ ਆਮ ਚੁਣੌਤੀਆਂ ਲਈ ਮਿਆਰੀ ਤਰੀਕੇ ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ, ਤਾਂ ਜੋ ਡਿਵੈਲਪਰ ਆਪਣੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੇ ਵਿਲੱਖਣ ਪਹਿਲੂਆਂ 'ਤੇ ਧਿਆਨ ਦੇ ਸਕਣ। ਇਹ AI ਸਿਸਟਮ ਬਣਾਉਣ ਵਿੱਚ ਸਕੇਲੇਬਿਲਟੀ, ਪਹੁੰਚਯੋਗਤਾ ਅਤੇ ਕਾਰਜਕੁਸ਼ਲਤਾ ਵਧਾਉਂਦੇ ਹਨ।

## ਜਾਣ-ਪਛਾਣ 

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇ ਸ਼ਾਮਲ ਹੋਣਗੇ:

- AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਕੀ ਹਨ ਅਤੇ ਇਹ ਡਿਵੈਲਪਰਾਂ ਨੂੰ ਕੀ ਹਾਸਲ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਂਦੇ ਹਨ?
- ਟੀਮਾਂ ਆਪਣੇ ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ ਕਰਨ, ਦੁਹਰਾਉਣ ਅਤੇ ਸੁਧਾਰਨ ਲਈ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰ ਸਕਦੀਆਂ ਹਨ?
- Microsoft ਵੱਲੋਂ ਬਣਾਏ ਫ੍ਰੇਮਵਰਕਾਂ ਅਤੇ ਟੂਲਾਂ ਵਿੱਚ ਕੀ ਫ਼ਰਕ ਹੈ (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ਅਤੇ <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- ਕੀ ਮੈਂ ਆਪਣੇ ਮੌਜੂਦਾ Azure ਇਕੋਸਿਸਟਮ ਟੂਲਾਂ ਨੂੰ ਸਿੱਧਾ ਜੋੜ ਸਕਦਾ ਹਾਂ, ਜਾਂ ਮੈਨੂੰ ਵੱਖਰੇ ਹੱਲਾਂ ਦੀ ਲੋੜ ਹੈ?
- Microsoft Foundry Agent Service ਕੀ ਹੈ ਅਤੇ ਇਹ ਮੇਰੀ ਕਿਵੇਂ ਮਦਦ ਕਰਦੀ ਹੈ?
- Microsoft ਏਜੰਟ ਦੀਆਂ ਕਿਹੜੀਆਂ ਕਿਸਮਾਂ ਤੁਹਾਡੀਆਂ ਲੋੜਾਂ ਮੁਤਾਬਕ ਹਨ, ਅਤੇ Microsoft Copilot harness ਦਾ (ਪ੍ਰੀਵਿਊ) ਰਨਟਾਈਮ ਨੂੰ ਕਿਵੇਂ ਬਦਲਦਾ ਹੈ?

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਟੀਚੇ ਤੁਹਾਨੂੰ ਇਹ ਸਮਝਣ ਵਿੱਚ ਮਦਦ ਕਰਨਾ ਹਨ:

- AI ਵਿਕਾਸ ਵਿੱਚ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਦੀ ਭੂਮਿਕਾ।
- ਬੁੱਧੀਮਾਨ ਏਜੰਟ ਬਣਾਉਣ ਲਈ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਦਾ ਲਾਭ ਕਿਵੇਂ ਲੈਣਾ ਹੈ।
- AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਰਾਹੀਂ ਮਿਲਣ ਵਾਲੀਆਂ ਮੁੱਖ ਸਮਰੱਥਾਵਾਂ।
- Microsoft Agent Framework ਅਤੇ Microsoft Foundry Agent Service ਵਿਚਕਾਰ ਫ਼ਰਕ।
- ਇਹ ਫ਼ੈਸਲਾ ਕਿਵੇਂ ਕਰਨਾ ਹੈ ਕਿ orchestration ਅਤੇ runtime ਦਾ ਮਾਲਕ ਕੌਣ ਹੈ, ਉਸ ਅਨੁਸਾਰ Microsoft ਏਜੰਟ ਦੀਆਂ ਕਿਸਮਾਂ ਕਿਵੇਂ ਚੁਣਨੀਆਂ ਹਨ, ਅਤੇ ਏਜੰਟ ਦੀ ਕਿਸਮ ਤੇ Microsoft Copilot harness ਵਿੱਚ ਫ਼ਰਕ ਕਿਵੇਂ ਪਛਾਣਨਾ ਹੈ (ਪ੍ਰੀਵਿਊ).

## AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਕੀ ਹਨ ਅਤੇ ਇਹ ਡਿਵੈਲਪਰਾਂ ਨੂੰ ਕੀ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਂਦੇ ਹਨ?

ਰਵਾਇਤੀ AI ਫ੍ਰੇਮਵਰਕ AI ਨੂੰ ਤੁਹਾਡੀਆਂ ਐਪਾਂ ਵਿੱਚ ਜੋੜਨ ਅਤੇ ਹੇਠਾਂ ਦਿੱਤੇ ਤਰੀਕਿਆਂ ਨਾਲ ਉਨ੍ਹਾਂ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੇ ਹਨ:

- **ਵਿਅਕਤੀਗਤਕਰਨ**: AI ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਵਿਹਾਰ ਅਤੇ ਪਸੰਦਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਕੇ ਵਿਅਕਤੀਗਤ ਸਿਫ਼ਾਰਸ਼ਾਂ, ਸਮੱਗਰੀ ਅਤੇ ਅਨੁਭਵ ਦੇ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਨ: Netflix ਵਰਗੀਆਂ ਸਟ੍ਰੀਮਿੰਗ ਸੇਵਾਵਾਂ ਦੇਖਣ ਦੇ ਇਤਿਹਾਸ ਦੇ ਆਧਾਰ 'ਤੇ ਫ਼ਿਲਮਾਂ ਅਤੇ ਸ਼ੋਅ ਸੁਝਾਉਣ ਲਈ AI ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਵਰਤੋਂਕਾਰਾਂ ਦੀ ਸ਼ਮੂਲੀਅਤ ਅਤੇ ਸੰਤੁਸ਼ਟੀ ਵਧਦੀ ਹੈ।
- **ਆਟੋਮੇਸ਼ਨ ਅਤੇ ਕਾਰਜਕੁਸ਼ਲਤਾ**: AI ਦੁਹਰਾਏ ਜਾਣ ਵਾਲੇ ਕੰਮਾਂ ਨੂੰ ਸਵੈਚਾਲਿਤ ਕਰ ਸਕਦਾ ਹੈ, ਵਰਕਫਲੋ ਨੂੰ ਸੁਚਾਰੂ ਬਣਾ ਸਕਦਾ ਹੈ ਅਤੇ ਸੰਚਾਲਨ ਦੀ ਕਾਰਜਕੁਸ਼ਲਤਾ ਸੁਧਾਰ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਨ: ਗਾਹਕ ਸੇਵਾ ਐਪਾਂ ਆਮ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਲਈ AI-ਸੰਚਾਲਿਤ ਚੈਟਬੋਟ ਵਰਤਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਜਵਾਬ ਦੇਣ ਦਾ ਸਮਾਂ ਘਟਦਾ ਹੈ ਅਤੇ ਮਨੁੱਖੀ ਏਜੰਟਾਂ ਨੂੰ ਹੋਰ ਜਟਿਲ ਮੁੱਦਿਆਂ ਲਈ ਸਮਾਂ ਮਿਲਦਾ ਹੈ।
- **ਬਿਹਤਰ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ**: AI ਆਵਾਜ਼ ਦੀ ਪਛਾਣ, ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਦੀ ਪ੍ਰਕਿਰਿਆ ਅਤੇ ਅਗਾਊਂ ਲਿਖਤ ਵਰਗੀਆਂ ਬੁੱਧੀਮਾਨ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੇ ਕੇ ਸਮੁੱਚਾ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ ਬਿਹਤਰ ਬਣਾ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਨ: Siri ਅਤੇ Google Assistant ਵਰਗੇ ਵਰਚੁਅਲ ਸਹਾਇਕ ਆਵਾਜ਼ੀ ਕਮਾਂਡਾਂ ਨੂੰ ਸਮਝਣ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਲਈ AI ਵਰਤਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਵਰਤੋਂਕਾਰਾਂ ਲਈ ਆਪਣੇ ਡਿਵਾਈਸਾਂ ਨਾਲ ਸੰਪਰਕ ਕਰਨਾ ਆਸਾਨ ਹੋ ਜਾਂਦਾ ਹੈ।

### ਇਹ ਸਭ ਵਧੀਆ ਲੱਗਦਾ ਹੈ, ਹੈ ਨਾ? ਫਿਰ ਸਾਨੂੰ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਦੀ ਲੋੜ ਕਿਉਂ ਹੈ?

AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ, ਸਿਰਫ਼ AI ਫ੍ਰੇਮਵਰਕਾਂ ਤੋਂ ਵੱਧ ਹਨ। ਇਹ ਅਜਿਹੇ ਬੁੱਧੀਮਾਨ ਏਜੰਟ ਬਣਾਉਣ ਦੇ ਯੋਗ ਬਣਾਉਣ ਲਈ ਤਿਆਰ ਕੀਤੇ ਗਏ ਹਨ, ਜੋ ਖ਼ਾਸ ਟੀਚੇ ਹਾਸਲ ਕਰਨ ਲਈ ਵਰਤੋਂਕਾਰਾਂ, ਹੋਰ ਏਜੰਟਾਂ ਅਤੇ ਵਾਤਾਵਰਣ ਨਾਲ ਸੰਪਰਕ ਕਰ ਸਕਦੇ ਹਨ। ਇਹ ਏਜੰਟ ਖ਼ੁਦਮੁਖਤਿਆਰ ਢੰਗ ਨਾਲ ਵਿਹਾਰ ਕਰ ਸਕਦੇ ਹਨ, ਫ਼ੈਸਲੇ ਲੈ ਸਕਦੇ ਹਨ ਅਤੇ ਬਦਲਦੀਆਂ ਸਥਿਤੀਆਂ ਮੁਤਾਬਕ ਢਲ ਸਕਦੇ ਹਨ। ਆਓ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਰਾਹੀਂ ਮਿਲਣ ਵਾਲੀਆਂ ਕੁਝ ਮੁੱਖ ਸਮਰੱਥਾਵਾਂ ਵੇਖੀਏ:

- **ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਸਹਿਯੋਗ ਅਤੇ ਤਾਲਮੇਲ**: ਕਈ AI ਏਜੰਟ ਬਣਾਉਣ ਦੇ ਯੋਗ ਬਣਾਉਂਦੇ ਹਨ, ਜੋ ਜਟਿਲ ਕੰਮ ਹੱਲ ਕਰਨ ਲਈ ਇਕੱਠੇ ਕੰਮ ਕਰ ਸਕਦੇ ਹਨ, ਸੰਚਾਰ ਕਰ ਸਕਦੇ ਹਨ ਅਤੇ ਤਾਲਮੇਲ ਬਿਠਾ ਸਕਦੇ ਹਨ।
- **ਕੰਮਾਂ ਦੀ ਆਟੋਮੇਸ਼ਨ ਅਤੇ ਪ੍ਰਬੰਧਨ**: ਕਈ ਪੜਾਵਾਂ ਵਾਲੇ ਵਰਕਫਲੋ ਨੂੰ ਸਵੈਚਾਲਿਤ ਕਰਨ, ਕੰਮ ਸੌਂਪਣ ਅਤੇ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਗਤੀਸ਼ੀਲ ਕੰਮ-ਪ੍ਰਬੰਧਨ ਲਈ ਤਰੀਕੇ ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ।
- **ਸੰਦਰਭ ਦੀ ਸਮਝ ਅਤੇ ਅਨੁਕੂਲਨ**: ਏਜੰਟਾਂ ਨੂੰ ਸੰਦਰਭ ਸਮਝਣ, ਬਦਲਦੇ ਵਾਤਾਵਰਣ ਮੁਤਾਬਕ ਢਲਣ ਅਤੇ ਰੀਅਲ-ਟਾਈਮ ਜਾਣਕਾਰੀ ਦੇ ਆਧਾਰ 'ਤੇ ਫ਼ੈਸਲੇ ਲੈਣ ਦੀ ਸਮਰੱਥਾ ਦਿੰਦੇ ਹਨ।

ਸੰਖੇਪ ਵਿੱਚ, ਏਜੰਟ ਤੁਹਾਨੂੰ ਹੋਰ ਕੰਮ ਕਰਨ, ਆਟੋਮੇਸ਼ਨ ਨੂੰ ਅਗਲੇ ਪੱਧਰ 'ਤੇ ਲਿਜਾਣ ਅਤੇ ਹੋਰ ਬੁੱਧੀਮਾਨ ਸਿਸਟਮ ਬਣਾਉਣ ਦੇ ਯੋਗ ਕਰਦੇ ਹਨ, ਜੋ ਆਪਣੇ ਵਾਤਾਵਰਣ ਤੋਂ ਸਿੱਖ ਸਕਦੇ ਹਨ ਅਤੇ ਉਸ ਮੁਤਾਬਕ ਢਲ ਸਕਦੇ ਹਨ।

## ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ, ਦੁਹਰਾਉਣਾ ਅਤੇ ਸੁਧਾਰਨਾ ਕਿਵੇਂ ਹੈ?

ਇਹ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦਾ ਖੇਤਰ ਹੈ, ਪਰ ਜ਼ਿਆਦਾਤਰ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਵਿੱਚ ਕੁਝ ਸਾਂਝੀਆਂ ਗੱਲਾਂ ਹਨ, ਜੋ ਤੁਹਾਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ ਅਤੇ ਦੁਹਰਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੀਆਂ ਹਨ—ਜਿਵੇਂ ਮੌਡਿਊਲਰ ਕੰਪੋਨੈਂਟ, ਸਹਿਯੋਗੀ ਟੂਲ ਅਤੇ ਰੀਅਲ-ਟਾਈਮ ਸਿੱਖਿਆ। ਆਓ ਇਨ੍ਹਾਂ ਨੂੰ ਵੇਖੀਏ:

- **ਮੌਡਿਊਲਰ ਕੰਪੋਨੈਂਟ ਵਰਤੋ**: AI SDK ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਕੰਪੋਨੈਂਟ ਦਿੰਦੇ ਹਨ, ਜਿਵੇਂ AI ਅਤੇ ਮੈਮੋਰੀ ਕਨੈਕਟਰ, ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਜਾਂ ਕੋਡ ਪਲੱਗਇਨਾਂ ਰਾਹੀਂ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ, ਪ੍ਰੌਂਪਟ ਟੈਂਪਲੇਟ ਅਤੇ ਹੋਰ ਬਹੁਤ ਕੁਝ।
- **ਸਹਿਯੋਗੀ ਟੂਲਾਂ ਦਾ ਲਾਭ ਲਵੋ**: ਏਜੰਟਾਂ ਨੂੰ ਖ਼ਾਸ ਭੂਮਿਕਾਵਾਂ ਅਤੇ ਕੰਮਾਂ ਨਾਲ ਡਿਜ਼ਾਈਨ ਕਰੋ, ਤਾਂ ਜੋ ਉਹ ਸਹਿਯੋਗੀ ਵਰਕਫਲੋ ਦੀ ਜਾਂਚ ਅਤੇ ਸੁਧਾਰ ਕਰ ਸਕਣ।
- **ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਸਿੱਖੋ**: ਅਜਿਹੇ ਫੀਡਬੈਕ ਲੂਪ ਲਾਗੂ ਕਰੋ ਜਿਨ੍ਹਾਂ ਰਾਹੀਂ ਏਜੰਟ ਪਰਸਪਰ ਕਿਰਿਆਵਾਂ ਤੋਂ ਸਿੱਖਣ ਅਤੇ ਆਪਣਾ ਵਿਹਾਰ ਗਤੀਸ਼ੀਲ ਢੰਗ ਨਾਲ ਬਦਲਣ।

### ਮੌਡਿਊਲਰ ਕੰਪੋਨੈਂਟ ਵਰਤੋ

Microsoft Agent Framework ਵਰਗੇ SDK ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਕੰਪੋਨੈਂਟ ਦਿੰਦੇ ਹਨ, ਜਿਵੇਂ AI ਕਨੈਕਟਰ, ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਅਤੇ ਏਜੰਟ ਪ੍ਰਬੰਧਨ।

**ਟੀਮਾਂ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਸ਼ੁਰੂ ਤੋਂ ਬਣਾਉਣ ਦੀ ਬਜਾਏ ਇਨ੍ਹਾਂ ਕੰਪੋਨੈਂਟਾਂ ਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਜੋੜ ਕੇ ਕਾਰਜਸ਼ੀਲ ਪ੍ਰੋਟੋਟਾਈਪ ਤਿਆਰ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਤੇਜ਼ੀ ਨਾਲ ਪ੍ਰਯੋਗ ਅਤੇ ਦੁਹਰਾਅ ਸੰਭਵ ਹੁੰਦੇ ਹਨ।

**ਅਮਲ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਤੁਸੀਂ ਯੂਜ਼ਰ ਇਨਪੁੱਟ ਵਿੱਚੋਂ ਜਾਣਕਾਰੀ ਕੱਢਣ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਬਣਿਆ ਪਾਰਸਰ, ਡਾਟਾ ਸੰਭਾਲਣ ਅਤੇ ਮੁੜ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਮੈਮੋਰੀ ਮੌਡਿਊਲ ਅਤੇ ਵਰਤੋਂਕਾਰਾਂ ਨਾਲ ਸੰਪਰਕ ਕਰਨ ਲਈ ਪ੍ਰੌਂਪਟ ਜਨਰੇਟਰ ਵਰਤ ਸਕਦੇ ਹੋ—ਇਹ ਸਭ ਕੁਝ ਇਨ੍ਹਾਂ ਕੰਪੋਨੈਂਟਾਂ ਨੂੰ ਸ਼ੁਰੂ ਤੋਂ ਬਣਾਏ ਬਿਨਾਂ।

**ਉਦਾਹਰਨ ਕੋਡ**. ਆਓ ਵੇਖੀਏ ਕਿ ਤੁਸੀਂ Microsoft Agent Framework ਨੂੰ ਕਿਵੇਂ ਵਰਤ ਸਕਦੇ ਹੋ `FoundryChatClient` ਤਾਂ ਜੋ ਮਾਡਲ ਟੂਲ ਕਾਲਿੰਗ ਰਾਹੀਂ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁੱਟ ਦਾ ਜਵਾਬ ਦੇਵੇ:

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

ਇਸ ਉਦਾਹਰਨ ਤੋਂ ਤੁਸੀਂ ਦੇਖ ਸਕਦੇ ਹੋ ਕਿ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁੱਟ ਵਿੱਚੋਂ ਮੁੱਖ ਜਾਣਕਾਰੀ, ਜਿਵੇਂ ਉਡਾਣ ਬੁਕਿੰਗ ਬੇਨਤੀ ਦਾ ਰਵਾਨਗੀ ਸਥਾਨ, ਮੰਜ਼ਿਲ ਅਤੇ ਤਾਰੀਖ, ਕੱਢਣ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਪਾਰਸਰ ਦਾ ਲਾਭ ਕਿਵੇਂ ਲਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਇਹ ਮੌਡਿਊਲਰ ਤਰੀਕਾ ਤੁਹਾਨੂੰ ਉੱਚ-ਪੱਧਰੀ ਤਰਕ 'ਤੇ ਧਿਆਨ ਦੇਣ ਦਿੰਦਾ ਹੈ।

### ਸਹਿਯੋਗੀ ਟੂਲਾਂ ਦਾ ਲਾਭ ਲਵੋ

Microsoft Agent Framework ਵਰਗੇ ਫ੍ਰੇਮਵਰਕ ਕਈ ਅਜਿਹੇ ਏਜੰਟ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਦੇ ਹਨ, ਜੋ ਇਕੱਠੇ ਕੰਮ ਕਰ ਸਕਦੇ ਹਨ।

**ਟੀਮਾਂ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਏਜੰਟਾਂ ਨੂੰ ਖ਼ਾਸ ਭੂਮਿਕਾਵਾਂ ਅਤੇ ਕੰਮਾਂ ਨਾਲ ਡਿਜ਼ਾਈਨ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਉਹ ਸਹਿਯੋਗੀ ਵਰਕਫਲੋ ਦੀ ਜਾਂਚ ਅਤੇ ਸੁਧਾਰ ਕਰਕੇ ਸਮੁੱਚੇ ਸਿਸਟਮ ਦੀ ਕਾਰਜਕੁਸ਼ਲਤਾ ਵਧਾ ਸਕਦੀਆਂ ਹਨ।

**ਅਮਲ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਤੁਸੀਂ ਏਜੰਟਾਂ ਦੀ ਇੱਕ ਟੀਮ ਬਣਾ ਸਕਦੇ ਹੋ, ਜਿਸ ਵਿੱਚ ਹਰੇਕ ਏਜੰਟ ਦਾ ਖ਼ਾਸ ਕੰਮ ਹੋਵੇ, ਜਿਵੇਂ ਡਾਟਾ ਪ੍ਰਾਪਤ ਕਰਨਾ, ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਨਾ ਜਾਂ ਫ਼ੈਸਲੇ ਲੈਣਾ। ਇਹ ਏਜੰਟ ਸਾਂਝਾ ਟੀਚਾ ਹਾਸਲ ਕਰਨ ਲਈ ਸੰਚਾਰ ਅਤੇ ਜਾਣਕਾਰੀ ਸਾਂਝੀ ਕਰ ਸਕਦੇ ਹਨ, ਜਿਵੇਂ ਵਰਤੋਂਕਾਰ ਦੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦੇਣਾ ਜਾਂ ਕੋਈ ਕੰਮ ਪੂਰਾ ਕਰਨਾ।

**ਉਦਾਹਰਨ ਕੋਡ (Microsoft Agent Framework)**:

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

ਪਿਛਲੇ ਕੋਡ ਤੋਂ ਤੁਸੀਂ ਦੇਖ ਸਕਦੇ ਹੋ ਕਿ ਡਾਟਾ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਨ ਲਈ ਇਕੱਠੇ ਕੰਮ ਕਰਨ ਵਾਲੇ ਕਈ ਏਜੰਟਾਂ ਵਾਲਾ ਕੰਮ ਕਿਵੇਂ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ। ਹਰੇਕ ਏਜੰਟ ਇੱਕ ਖ਼ਾਸ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਲੋੜੀਂਦਾ ਨਤੀਜਾ ਹਾਸਲ ਕਰਨ ਲਈ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਤਾਲਮੇਲ ਬਿਠਾ ਕੇ ਕੰਮ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ। ਖ਼ਾਸ ਭੂਮਿਕਾਵਾਂ ਵਾਲੇ ਸਮਰਪਿਤ ਏਜੰਟ ਬਣਾਉਣ ਨਾਲ ਤੁਸੀਂ ਕੰਮ ਦੀ ਕਾਰਜਕੁਸ਼ਲਤਾ ਅਤੇ ਕਾਰਗੁਜ਼ਾਰੀ ਸੁਧਾਰ ਸਕਦੇ ਹੋ।

### ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਸਿੱਖੋ

ਉੱਨਤ ਫ੍ਰੇਮਵਰਕ ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਸੰਦਰਭ ਸਮਝਣ ਅਤੇ ਉਸ ਮੁਤਾਬਕ ਢਲਣ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦਿੰਦੇ ਹਨ।

**ਟੀਮਾਂ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਅਜਿਹੇ ਫੀਡਬੈਕ ਲੂਪ ਲਾਗੂ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਰਾਹੀਂ ਏਜੰਟ ਪਰਸਪਰ ਕਿਰਿਆਵਾਂ ਤੋਂ ਸਿੱਖਦੇ ਅਤੇ ਆਪਣਾ ਵਿਹਾਰ ਗਤੀਸ਼ੀਲ ਢੰਗ ਨਾਲ ਬਦਲਦੇ ਹਨ। ਇਸ ਨਾਲ ਸਮਰੱਥਾਵਾਂ ਵਿੱਚ ਲਗਾਤਾਰ ਸੁਧਾਰ ਅਤੇ ਨਿਖਾਰ ਆਉਂਦਾ ਹੈ।

**ਅਮਲ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਏਜੰਟ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਫੀਡਬੈਕ, ਵਾਤਾਵਰਣ ਦੇ ਡਾਟੇ ਅਤੇ ਕੰਮਾਂ ਦੇ ਨਤੀਜਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਕੇ ਆਪਣਾ ਗਿਆਨ-ਅਧਾਰ ਅੱਪਡੇਟ ਕਰ ਸਕਦੇ ਹਨ, ਫ਼ੈਸਲਾ ਲੈਣ ਵਾਲੇ ਐਲਗੋਰਿਦਮ ਬਦਲ ਸਕਦੇ ਹਨ ਅਤੇ ਸਮੇਂ ਦੇ ਨਾਲ ਕਾਰਗੁਜ਼ਾਰੀ ਸੁਧਾਰ ਸਕਦੇ ਹਨ। ਸਿੱਖਣ ਦੀ ਇਹ ਦੁਹਰਾਓ ਵਾਲੀ ਪ੍ਰਕਿਰਿਆ ਏਜੰਟਾਂ ਨੂੰ ਬਦਲਦੀਆਂ ਸਥਿਤੀਆਂ ਅਤੇ ਵਰਤੋਂਕਾਰਾਂ ਦੀਆਂ ਪਸੰਦਾਂ ਮੁਤਾਬਕ ਢਲਣ ਦੇ ਯੋਗ ਬਣਾਉਂਦੀ ਹੈ, ਜਿਸ ਨਾਲ ਸਮੁੱਚੇ ਸਿਸਟਮ ਦੀ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ ਵਧਦੀ ਹੈ।

## Microsoft Agent Framework ਅਤੇ Microsoft Foundry Agent Service ਵਿਚਕਾਰ ਕੀ ਫ਼ਰਕ ਹਨ?

ਇਨ੍ਹਾਂ ਤਰੀਕਿਆਂ ਦੀ ਤੁਲਨਾ ਕਰਨ ਦੇ ਕਈ ਢੰਗ ਹਨ, ਪਰ ਆਓ ਡਿਜ਼ਾਈਨ, ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਨਿਸ਼ਾਨਾ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਦੇ ਕੁਝ ਮੁੱਖ ਫ਼ਰਕ ਵੇਖੀਏ:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ਏਜੰਟ ਅਤੇ ਬਹੁ-ਏਜੰਟ ਵਰਕਫਲੋ ਬਣਾਉਣ ਲਈ SDK ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। `FoundryChatClient` ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ Foundry ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਨਾਲ ਜੋੜਦਾ ਹੈ; ਇਹ Foundry-ਪ੍ਰਬੰਧਿਤ ਏਜੰਟ ਨਹੀਂ ਬਣਾਉਂਦਾ ਅਤੇ ਨਾ ਹੀ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ ਹੈ। ਕੋਡ ਅਤੇ ਟੂਲ ਕਾਲ ਕਰਨ ਵਾਲੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਚੱਲਦੇ ਹਨ, ਜਦਕਿ Azure ਪਛਾਣ ਕੁੰਜੀ-ਰਹਿਤ ਪਹੁੰਚ ਦਿੰਦੀ ਹੈ।

**ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ**: ਟੂਲ ਵਰਤੋਂ, ਕਈ ਪੜਾਵਾਂ ਵਾਲੇ ਵਰਕਫਲੋ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਏਕੀਕਰਨ ਵਾਲੇ ਹਾਲਾਤਾਂ ਲਈ ਉਤਪਾਦਨ-ਤਿਆਰ AI ਏਜੰਟ ਬਣਾਉਣਾ।

ਇੱਥੇ Microsoft Agent Framework ਦੇ ਕੁਝ ਮਹੱਤਵਪੂਰਨ ਮੁੱਖ ਸੰਕਲਪ ਹਨ:

- **ਏਜੰਟ**. `FoundryChatClient` ਮਾਡਲ ਕਲਾਇੰਟ ਹੈ। ਇਸਨੂੰ ਕਾਲ ਕਰਨ ਨਾਲ `provider.as_agent()` ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ Agent Framework ਏਜੰਟ ਬਣਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਨਾਮ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲ ਸੰਰਚਿਤ ਹੁੰਦੇ ਹਨ। ਏਜੰਟ ਇਹ ਕਰ ਸਕਦਾ ਹੈ:
  - **ਵਰਤੋਂਕਾਰ ਦੇ ਸੁਨੇਹਿਆਂ 'ਤੇ ਕਾਰਵਾਈ** ਅਤੇ ਤੁਹਾਡੇ Foundry ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਜਵਾਬ ਤਿਆਰ ਕਰਨਾ।
  - **ਟੂਲ ਕਾਲ ਕਰਨਾ** ਗੱਲਬਾਤ ਦੇ ਸੰਦਰਭ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੇ ਆਪ।
  - **ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਣਾ** ਜਦੋਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਉਹੀ ਥ੍ਰੈਡ ਮੁੜ ਵਰਤਦੀ ਹੈ।

  ਇੱਥੇ ਏਜੰਟ ਬਣਾਉਣ ਦਾ ਕੋਡ ਸਨਿੱਪਟ ਦਿੱਤਾ ਗਿਆ ਹੈ:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **ਟੂਲ**. ਇਹ ਫ੍ਰੇਮਵਰਕ ਟੂਲਾਂ ਨੂੰ Python ਫੰਕਸ਼ਨਾਂ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਏਜੰਟ ਆਪਣੇ ਆਪ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ। ਏਜੰਟ ਬਣਾਉਂਦੇ ਸਮੇਂ ਟੂਲ ਰਜਿਸਟਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ:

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

- **ਬਹੁ-ਏਜੰਟ ਤਾਲਮੇਲ**. ਤੁਸੀਂ ਵੱਖ-ਵੱਖ ਮਾਹਿਰਤਾ ਵਾਲੇ ਕਈ ਏਜੰਟ ਬਣਾ ਸਕਦੇ ਹੋ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਕੰਮ ਵਿੱਚ ਤਾਲਮੇਲ ਬਿਠਾ ਸਕਦੇ ਹੋ:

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

- **Azure ਪਛਾਣ ਏਕੀਕਰਨ**. ਫ੍ਰੇਮਵਰਕ ਸੁਰੱਖਿਅਤ, ਕੁੰਜੀ-ਰਹਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ `AzureCliCredential` (ਜਾਂ `DefaultAzureCredential`) ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ, ਜਿਸ ਨਾਲ API ਕੁੰਜੀਆਂ ਦਾ ਸਿੱਧਾ ਪ੍ਰਬੰਧਨ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਰਹਿੰਦੀ।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (ਜਿਸਨੂੰ ਪਹਿਲਾਂ Azure AI Agent Service ਕਿਹਾ ਜਾਂਦਾ ਸੀ,) ਏਜੰਟ ਬਣਾਉਣ, ਤੈਨਾਤ ਕਰਨ ਅਤੇ ਸਕੇਲ ਕਰਨ ਲਈ ਇੱਕ ਪ੍ਰਬੰਧਿਤ ਪਲੇਟਫਾਰਮ ਹੈ। ਇਹ ਪ੍ਰੌਂਪਟ ਏਜੰਟ, ਆਵਾਜ਼-ਅਧਾਰਿਤ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਅਤੇ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟਾਂ ਦੇ ਨਾਲ Microsoft Foundry ਦੇ ਸਮਰਥਿਤ ਮਾਡਲਾਂ ਅਤੇ ਟੂਲਾਂ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ।

Foundry ਪਛਾਣ, ਸਕੇਲਿੰਗ ਅਤੇ ਨਿਰੀਖਣਯੋਗਤਾ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। ਤੁਹਾਡੇ ਵੱਲੋਂ ਚੁਣੀ ਗਈ ਏਜੰਟ ਕਿਸਮ ਇਹ ਨਿਰਧਾਰਤ ਕਰਦੀ ਹੈ ਕਿ orchestration ਦਾ ਪ੍ਰਬੰਧ Foundry ਕਰੇਗਾ ਜਾਂ ਤੁਹਾਡਾ ਆਪਣਾ ਏਜੰਟ ਕੋਡ ਚਲਾਏਗਾ।

ਮੁੱਖ Python ਨੋਟਬੁੱਕ ਏਜੰਟ ਨੂੰ ਤੁਹਾਡੇ ਕਰਨਲ ਵਿੱਚ ਚਲਾਉਂਦੀ ਹੈ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦੇ Responses API ਨੂੰ ਬੇਨਤੀਆਂ ਭੇਜਦੀ ਹੈ। ਏਜੰਟ ਨੂੰ ਇਸ ਦੀ ਬਜਾਏ Foundry ਵਿੱਚ ਚਲਾਉਣ ਲਈ, ਪ੍ਰਬੰਧਿਤ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਣਾਓ ਜਾਂ ਆਪਣਾ ਫ੍ਰੇਮਵਰਕ ਕੋਡ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਜੋਂ ਤੈਨਾਤ ਕਰੋ।

### ਪ੍ਰਬੰਧਿਤ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਣਾਓ

ਇਸ ਤੋਂ ਵੱਖਰੇ `provider.as_agent()`, `project.agents.create_version()` ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਵਰਜਨਬੱਧ ਪਰਿਭਾਸ਼ਾ ਸੰਭਾਲਦਾ ਹੈ। ਇਹ ਉਦਾਹਰਨ [ਕੋਰਸ ਸੈਟਅੱਪ](../00-course-setup/README.md)ਵਿੱਚੋਂ ਸੰਰਚਨਾ ਵਰਤਦੀ ਹੈ। ਇਹ ਮੀਨੂ ਸਹਾਇਕ ਨੂੰ ਇੱਕੋ ਗੱਲਬਾਤ ਵਿੱਚ ਦੋ ਸਵਾਲ ਪੁੱਛਦੀ ਹੈ, ਫਿਰ ਬਣਾਈ ਗਈ ਗੱਲਬਾਤ ਅਤੇ ਵਰਜਨ ਨੂੰ ਹਟਾ ਦਿੰਦੀ ਹੈ।

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Microsoft Copilot harness ਨਾਲ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਣਾਓ (ਪ੍ਰੀਵਿਊ)

harness ਇੱਕ **ਨਵੇਂ ਪ੍ਰੌਂਪਟ ਏਜੰਟ**, ਲਈ ਵਿਕਲਪੀ ਰਨਟਾਈਮ ਹੈ, ਏਜੰਟ ਦੀ ਕੋਈ ਹੋਰ ਕਿਸਮ ਨਹੀਂ। [harness ਬਣਾਉਣ ਅਤੇ ਚਲਾਉਣ ਵਾਲਾ ਨਮੂਨਾ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਚਲਾਓ, ਇਸ ਤੋਂ ਬਾਅਦ [ਕੋਰਸ ਸੈਟਅੱਪ](../00-course-setup/README.md)ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ। ਇਹ ਪ੍ਰੋਜੈਕਟ ਐਂਡਪੌਇੰਟ ਅਤੇ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਵਰਤਦਾ ਹੈ `.env`ਇੱਕ ਵਿਲੱਖਣ ਨਾਮ ਵਾਲਾ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ, ਏਜੰਟ-ਸਕੋਪ ਵਾਲੇ Responses ਕਲਾਇੰਟ ਰਾਹੀਂ ਇਸਨੂੰ ਚਲਾਉਂਦਾ ਹੈ, ਫਿਰ ਗੱਲਬਾਤ ਅਤੇ ਏਜੰਟ ਨੂੰ ਮਿਟਾ ਦਿੰਦਾ ਹੈ।

ਇਹ ਨਮੂਨਾ harness ਨੂੰ ਆਪਣੇ ਵੱਖਰੇ ਵਰਕਸਪੇਸ ਵਿੱਚ ਇੱਕ ਕਾਲਪਨਿਕ ਯਾਤਰਾ-ਯੋਜਨਾ ਬਣਾਉਣ ਅਤੇ ਪੜ੍ਹਨ ਲਈ ਕਹਿੰਦਾ ਹੈ। ਅੰਦਰੂਨੀ ਵਰਕਸਪੇਸ ਟੂਲ ਮੂਲ ਰੂਪ ਵਿੱਚ ਚਾਲੂ ਹੁੰਦੇ ਹਨ, ਪਰ ਮਾਡਲ ਅਤੇ ਟੂਲਾਂ ਦੀ ਉਪਲਬਧਤਾ ਪ੍ਰੋਜੈਕਟ ਦੇ ਖੇਤਰ ਅਤੇ ਸੇਵਾ ਨੀਤੀ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ। ਪ੍ਰੋਜੈਕਟ ਨੂੰ **Foundry User**, ਦੀ ਲੋੜ ਹੈ ਅਤੇ ਮਾਡਲ ਅਜਿਹੇ ਖੇਤਰ ਵਿੱਚ ਤਰਕ ਕਰਨ ਅਤੇ ਟੂਲ ਕਾਲ ਕਰਨ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿੱਥੇ harness ਸਮਰਥਿਤ ਹੋਵੇ। ਪ੍ਰੀਵਿਊ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਬਦਲ ਸਕਦੀਆਂ ਹਨ ਅਤੇ Microsoft ਉਤਪਾਦਨ ਲਈ Foundry harness ਪ੍ਰੀਵਿਊ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ ਕਰਦਾ। harness ਲਈ ਸਪਸ਼ਟ ਗੱਲਬਾਤ ਅਤੇ ਏਜੰਟ-ਸਕੋਪ ਵਾਲਾ ਐਂਡਪੌਇੰਟ ਲਾਜ਼ਮੀ ਹੈ; ਇਸ ਦੀ ਥਾਂ ਪ੍ਰੋਜੈਕਟ-ਪੱਧਰੀ Responses ਐਂਡਪੌਇੰਟ ਜਾਂ `previous_response_id`.

### ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਤੈਨਾਤ ਕਰੋ

ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਤੁਹਾਡਾ ਫ੍ਰੇਮਵਰਕ ਕੋਡ Foundry ਵਿੱਚ ਚਲਾਉਂਦਾ ਹੈ। ਉੱਪਰ ਦਿੱਤੀ ਪ੍ਰੌਂਪਟ-ਏਜੰਟ ਉਦਾਹਰਨ ਤੋਂ ਵੱਖ, ਇਸ ਤਰੀਕੇ ਵਿੱਚ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਨੂੰ ਪੈਕੇਜ ਕਰਕੇ ਤੈਨਾਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸ ਲਈ **Foundry Project Manager** ਭੂਮਿਕਾ, ਅਨੁਕੂਲ ਪ੍ਰੋਜੈਕਟ/ਮਾਡਲ ਅਤੇ Application Insights ਵਰਗੀਆਂ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਮੌਜੂਦਾ, ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਬਣਾਉਣ, ਤੈਨਾਤ ਕਰਨ, ਚਲਾਉਣ ਅਤੇ ਸਾਫ਼ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਲਈ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ਅਤੇ ਇਸਦੇ [Microsoft Agent Framework Responses ਨਮੂਨੇ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ਦੀ ਪਾਲਣਾ ਕਰੋ।

ਮੌਜੂਦਾ [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਫ੍ਰੇਮਵਰਕ ਕੋਡ ਸਥਾਨਕ ਤੌਰ 'ਤੇ Responses ਪ੍ਰੋਟੋਕੋਲ ਕਿਵੇਂ ਮੁਹੱਈਆ ਕਰ ਸਕਦਾ ਹੈ; ਆਪਣੇ ਆਪ ਵਿੱਚ ਇਹ Foundry ਤੈਨਾਤੀ ਨਹੀਂ ਹੈ। ਵੇਖੋ [Lesson 16](../16-deploying-scalable-agents/README.md) ਉਤਪਾਦਨ ਤੈਨਾਤੀ ਦੇ ਤਰੀਕਿਆਂ ਲਈ।

### ਮੁੱਖ ਸੰਕਲਪ

- **ਏਜੰਟ ਵਰਜਨ**: Foundry ਵਿੱਚ ਸੰਭਾਲਿਆ ਮਾਡਲ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲ। ਏਜੰਟ ਨੂੰ ਨਾਮ ਨਾਲ ਦਰਸਾਉਣ ਨਾਲ ਸੇਵਾ ਹਰ ਵਾਰੀ ਉਸ ਪਰਿਭਾਸ਼ਾ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੀ ਹੈ।
- **ਗੱਲਬਾਤ**: ਸੇਵਾ-ਪਾਸੇ ਦਾ ਇਤਿਹਾਸ, ਜੋ ਦੋਵੇਂ ਕਾਲਾਂ ਵਿੱਚ ਸਾਂਝਾ ਹੁੰਦਾ ਹੈ। ਇਸਦੀ ID ਮੁੜ ਵਰਤਣ ਨਾਲ ਮੀਨੂ ਸਹਾਇਕ ਸਮਝ ਸਕਦਾ ਹੈ ਕਿ “ਇਹ” ਕਿਸ ਲਈ ਕਿਹਾ ਗਿਆ ਹੈ।
- **ਜਵਾਬ**: ਇੱਕ ਵਾਰੀ ਦੀ ਗੱਲਬਾਤ ਦਾ ਨਤੀਜਾ, ਜਿਸ ਵਿੱਚ ਲਿਖਤ ਅਤੇ ਟੂਲ ਕਾਲ ਸ਼ਾਮਲ ਹੋ ਸਕਦੇ ਹਨ। ਪੜ੍ਹੋ `output_text` ਲਿਖਤੀ ਜਵਾਬ ਲਈ।

ਵੇਖੋ [Microsoft Foundry ਪ੍ਰੌਂਪਟ-ਏਜੰਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ਸੇਵਾ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਅਤੇ ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਉਦਾਹਰਨਾਂ ਲਈ।

**ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ**: Microsoft Foundry Agent Service ਉਹਨਾਂ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਤਿਆਰ ਕੀਤੀ ਗਈ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ, ਸਕੇਲੇਬਲ ਅਤੇ ਲਚਕੀਲੀ AI ਏਜੰਟ ਤੈਨਾਤੀ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

## ਇਨ੍ਹਾਂ ਤਰੀਕਿਆਂ ਵਿੱਚ ਕੀ ਫ਼ਰਕ ਹੈ?
 
ਇਨ੍ਹਾਂ ਵਿੱਚ ਕੁਝ ਮਿਲਾਪ ਜ਼ਰੂਰ ਲੱਗਦਾ ਹੈ, ਪਰ ਡਿਜ਼ਾਈਨ, ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਨਿਸ਼ਾਨਾ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਦੇ ਪੱਖੋਂ ਕੁਝ ਮੁੱਖ ਫ਼ਰਕ ਹਨ:
 
- **Microsoft Agent Framework (MAF)**: AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਉਤਪਾਦਨ-ਤਿਆਰ SDK ਹੈ। ਇਹ ਟੂਲ ਕਾਲਿੰਗ, ਗੱਲਬਾਤ ਪ੍ਰਬੰਧਨ ਅਤੇ Azure ਪਛਾਣ ਏਕੀਕਰਨ ਵਾਲੇ ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਸੁਚਾਰੂ API ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ।
- **Microsoft Foundry Agent Service**: Microsoft Foundry ਵਿੱਚ ਏਜੰਟਾਂ ਲਈ ਇੱਕ ਪਲੇਟਫਾਰਮ ਅਤੇ ਤੈਨਾਤੀ ਸੇਵਾ ਹੈ। ਇਹ Azure OpenAI, Azure AI Search, Bing Search ਅਤੇ ਕੋਡ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਵਰਗੀਆਂ ਸੇਵਾਵਾਂ ਨਾਲ ਅੰਦਰੂਨੀ ਕਨੈਕਟੀਵਿਟੀ ਦਿੰਦੀ ਹੈ।
 
ਹਾਲੇ ਵੀ ਪੱਕਾ ਨਹੀਂ ਕਿ ਕਿਹੜਾ ਚੁਣਨਾ ਹੈ?

### ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ
 
ਆਓ ਕੁਝ ਆਮ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਰਾਹੀਂ ਸਮਝੀਏ ਕਿ ਅਸੀਂ ਤੁਹਾਡੀ ਕਿਵੇਂ ਮਦਦ ਕਰ ਸਕਦੇ ਹਾਂ:
 
> ਸਵਾਲ: ਮੈਂ ਉਤਪਾਦਨ ਲਈ AI ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾ ਰਿਹਾ ਹਾਂ ਅਤੇ ਜਲਦੀ ਸ਼ੁਰੂ ਕਰਨਾ ਚਾਹੁੰਦਾ ਹਾਂ
>

>ਜਵਾਬ: Microsoft Agent Framework ਇੱਕ ਵਧੀਆ ਚੋਣ ਹੈ। ਇਹ `FoundryChatClient` ਰਾਹੀਂ ਇੱਕ ਸਧਾਰਨ, Python-ਸ਼ੈਲੀ ਵਾਲੀ API ਦਿੰਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਤੁਸੀਂ ਕੋਡ ਦੀਆਂ ਕੁਝ ਹੀ ਲਾਈਨਾਂ ਵਿੱਚ ਟੂਲਾਂ ਅਤੇ ਹਦਾਇਤਾਂ ਵਾਲੇ ਏਜੰਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰ ਸਕਦੇ ਹੋ।

>ਸਵਾਲ: ਮੈਨੂੰ Search ਅਤੇ ਕੋਡ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਵਰਗੇ Azure ਏਕੀਕਰਨਾਂ ਨਾਲ ਐਂਟਰਪ੍ਰਾਈਜ਼-ਪੱਧਰ ਦੀ ਤੈਨਾਤੀ ਚਾਹੀਦੀ ਹੈ
>
> ਜਵਾਬ: Microsoft Foundry Agent Service ਸਭ ਤੋਂ ਢੁੱਕਵਾਂ ਹੈ। ਇਹ ਇੱਕ ਪਲੇਟਫਾਰਮ ਸੇਵਾ ਹੈ ਜੋ ਕਈ ਮਾਡਲਾਂ, Azure AI Search, Bing Search ਅਤੇ Azure Functions ਲਈ ਬਿਲਟ-ਇਨ ਸਮਰੱਥਾਵਾਂ ਦਿੰਦੀ ਹੈ। ਇਹ Foundry Portal ਵਿੱਚ ਆਪਣੇ ਏਜੰਟ ਬਣਾਉਣਾ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਵੱਡੇ ਪੱਧਰ 'ਤੇ ਤੈਨਾਤ ਕਰਨਾ ਆਸਾਨ ਬਣਾਉਂਦੀ ਹੈ।
 
> ਸਵਾਲ: ਮੈਂ ਹਾਲੇ ਵੀ ਉਲਝਣ ਵਿੱਚ ਹਾਂ, ਬੱਸ ਮੈਨੂੰ ਇੱਕ ਵਿਕਲਪ ਦੱਸੋ
>
> ਜਵਾਬ: ਆਪਣੇ ਏਜੰਟ ਬਣਾਉਣ ਲਈ Microsoft Agent Framework ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ, ਅਤੇ ਫਿਰ ਜਦੋਂ ਤੁਹਾਨੂੰ ਉਹਨਾਂ ਨੂੰ ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ ਤੈਨਾਤ ਕਰਨ ਅਤੇ ਵੱਡੇ ਪੱਧਰ 'ਤੇ ਚਲਾਉਣ ਦੀ ਲੋੜ ਹੋਵੇ ਤਾਂ Microsoft Foundry Agent Service ਵਰਤੋ। ਇਹ ਤਰੀਕਾ ਤੁਹਾਨੂੰ ਆਪਣੇ ਏਜੰਟ ਦੇ ਤਰਕ 'ਤੇ ਤੇਜ਼ੀ ਨਾਲ ਦੁਹਰਾਅ ਕਰਨ ਦਿੰਦਾ ਹੈ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਤੈਨਾਤੀ ਲਈ ਇੱਕ ਸਪਸ਼ਟ ਰਾਹ ਵੀ ਦਿੰਦਾ ਹੈ।
 
ਆਓ ਮੁੱਖ ਅੰਤਰਾਂ ਦਾ ਸਾਰ ਇੱਕ ਸਾਰਣੀ ਵਿੱਚ ਵੇਖੀਏ:

| ਫਰੇਮਵਰਕ | ਧਿਆਨ | ਮੁੱਖ ਸੰਕਲਪ | ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ਟੂਲ ਕਾਲਿੰਗ ਵਾਲਾ ਸਰਲ ਏਜੰਟ SDK | ਏਜੰਟ, ਟੂਲ, Azure Identity | AI ਏਜੰਟ ਬਣਾਉਣਾ, ਟੂਲ ਦੀ ਵਰਤੋਂ, ਬਹੁ-ਪੜਾਅ ਵਰਕਫਲੋ |
| Microsoft Foundry Agent Service | ਲਚਕੀਲੇ ਮਾਡਲ, ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸੁਰੱਖਿਆ, ਕੋਡ ਜਨਰੇਸ਼ਨ, ਟੂਲ ਕਾਲਿੰਗ | ਮੋਡੀਊਲਰਿਟੀ, ਸਹਿਯੋਗ, ਪ੍ਰਕਿਰਿਆ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ | ਸੁਰੱਖਿਅਤ, ਵੱਡੇ ਪੱਧਰ 'ਤੇ ਚੱਲਣ ਵਾਲੀ ਅਤੇ ਲਚਕੀਲੀ AI ਏਜੰਟ ਤੈਨਾਤੀ |

## Microsoft ਏਜੰਟ ਦੀਆਂ ਕਿਸਮਾਂ ਇੱਕ ਨਜ਼ਰ ਵਿੱਚ

Microsoft ਏਜੰਟਾਂ ਦਾ ਵਰਗੀਕਰਨ ਪਲੇਟਫਾਰਮ ਦੇ ਆਧਾਰ 'ਤੇ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕੋ ਸ਼ਬਦ ਵੱਖ-ਵੱਖ ਚੋਣਾਂ ਲਈ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਇੱਕ ਸਵਾਲ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ: **ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਰਨਟਾਈਮ ਦਾ ਮਾਲਕ ਕੌਣ ਹੈ — Microsoft ਜਾਂ ਤੁਸੀਂ?** ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦਾ ਮਤਲਬ ਹੈ ਫ਼ੈਸਲਾ ਕਰਨਾ ਕਿ ਅੱਗੇ ਕੀ ਹੋਵੇਗਾ: ਮਾਡਲ ਨੂੰ ਕਾਲ ਕਰਨਾ, ਟੂਲ ਵਰਤਣਾ ਜਾਂ ਕੰਮ ਸੌਂਪਣਾ। ਰਨਟਾਈਮ ਉਹ ਵਾਤਾਵਰਣ ਹੈ ਜੋ ਇਹਨਾਂ ਕਦਮਾਂ ਨੂੰ ਪੂਰਾ ਕਰਦਾ ਹੈ।

ਇਸ ਸਵਾਲ ਨੂੰ ਪਾਠ 01 ਵਿੱਚ ਦਿੱਤੀਆਂ ਵਿਹਾਰ-ਆਧਾਰਿਤ ਏਜੰਟ ਕਿਸਮਾਂ ਤੋਂ ਵੱਖ ਰੱਖੋ। ਟੀਚਾ-ਆਧਾਰਿਤ ਯਾਤਰਾ ਸਹਾਇਕ ਕਈ ਵੱਖ-ਵੱਖ Microsoft ਪਲੇਟਫਾਰਮਾਂ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦਾ ਹੈ। ਇੱਥੇ ਤੁਸੀਂ ਇਹ ਚੁਣ ਰਹੇ ਹੋ ਕਿ ਇਸਨੂੰ ਕਿਵੇਂ ਬਣਾਉਣਾ ਅਤੇ ਚਲਾਉਣਾ ਹੈ, ਇਸਦਾ ਟੀਚਾ ਨਹੀਂ ਬਦਲ ਰਹੇ। ਪਹਿਲਾਂ ਇਹ ਫ਼ੈਸਲਾ ਕਰੋ ਕਿ ਏਜੰਟ ਦੇ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਦੇ ਕਿੰਨੇ ਹਿੱਸੇ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਤੁਹਾਨੂੰ ਲੈਣੀ ਹੈ, ਫਿਰ ਪਲੇਟਫਾਰਮ ਦੇ ਵਿਕਲਪਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।

### Microsoft 365 Copilot

ਜੇ ਤੁਹਾਡੇ ਯੂਜ਼ਰ Microsoft 365 Copilot ਵਿੱਚ ਕੰਮ ਕਰਦੇ ਹਨ, ਤਾਂ Copilot ਦੇ ਆਪਣੇ ਇੰਜਣ ਨੂੰ ਵਧਾਉਣ ਅਤੇ ਆਪਣੇ ਇੰਜਣ ਵਾਲੇ ਏਜੰਟ ਨੂੰ ਜੋੜਨ ਵਿੱਚੋਂ ਚੁਣੋ। ਦੋਵੇਂ ਤਰੀਕੇ ਏਜੰਟ ਨੂੰ ਉਸ ਥਾਂ ਉਪਲਬਧ ਕਰਵਾ ਸਕਦੇ ਹਨ ਜਿੱਥੇ ਲੋਕ ਕੰਮ ਕਰਦੇ ਹਨ; ਮਹੱਤਵਪੂਰਨ ਅੰਤਰ ਇਹ ਹੈ ਕਿ ਇਸਦੇ ਮਾਡਲਾਂ ਅਤੇ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਨੂੰ ਕੌਣ ਕੰਟਰੋਲ ਕਰਦਾ ਹੈ।

| ਕਿਸਮ | ਇਹ ਕੀ ਹੈ | ਇਸਨੂੰ ਕੌਣ ਚਲਾਉਂਦਾ ਹੈ | ਇਸ ਨਾਲ ਬਣਾਓ |
| --- | --- | --- | --- |
| ਡਿਕਲੇਰੇਟਿਵ ਏਜੰਟ | Copilot ਦੇ ਆਰਕੇਸਟ੍ਰੇਟਰ ਅਤੇ ਮਾਡਲਾਂ ਵਿੱਚ ਤੁਹਾਡੀਆਂ ਹਦਾਇਤਾਂ, ਗਿਆਨ ਅਤੇ ਕਾਰਵਾਈਆਂ ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ। Microsoft 365 ਦੀ ਸੁਰੱਖਿਆ, ਪਾਲਣਾ ਅਤੇ Responsible AI ਦੀਆਂ ਲੋੜਾਂ ਵਿਰਾਸਤ ਵਿੱਚ ਲੈਂਦਾ ਹੈ। | Microsoft Microsoft 365 ਵਿੱਚ ਇੰਜਣ ਚਲਾਉਂਦਾ ਹੈ। ਵਾਧੂ ਏਜੰਟ ਹੋਸਟਿੰਗ ਦੀ ਲੋੜ ਨਹੀਂ। | Agent Builder ਜਾਂ Copilot Studio; ਸਮਰਥਿਤ ਪ੍ਰੋ-ਕੋਡ ਦ੍ਰਿਸ਼ਾਂ ਲਈ Work IQ Dev Tools ਮੌਜੂਦਾ ਸਿਫ਼ਾਰਸ਼ ਹੈ। |
| ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ | ਗੁੰਝਲਦਾਰ, ਖੁਦਮੁਖਤਿਆਰ ਜਾਂ ਏਜੰਟ-ਤੋਂ-ਏਜੰਟ ਦ੍ਰਿਸ਼ਾਂ ਲਈ ਮਾਡਲ, ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ, ਗਿਆਨ ਅਤੇ ਸਕਿੱਲ ਚੁਣਨ ਦਿੰਦਾ ਹੈ। | ਤੁਹਾਡਾ ਚੁਣਿਆ ਇੰਜਣ Copilot ਦੇ ਬਿਲਟ-ਇਨ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਤੋਂ ਬਾਹਰ ਚੱਲਦਾ ਹੈ। ਕਸਟਮ ਹੱਲਾਂ ਲਈ Microsoft 365 ਤੋਂ ਬਾਹਰ ਹੋਸਟਿੰਗ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ; Copilot Studio ਇੱਕ ਪ੍ਰਬੰਧਿਤ ਵਿਕਲਪ ਦਿੰਦਾ ਹੈ। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

ਸਿਰਫ਼ ਇਸ ਆਧਾਰ 'ਤੇ ਚੋਣ ਨਾ ਕਰੋ ਕਿ ਏਜੰਟ ਕਿਸ ਐਪ ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ। Teams ਜਾਂ Outlook ਦਾ ਅਨੁਭਵ ਹੋਣ ਦਾ ਇਹ ਮਤਲਬ ਨਹੀਂ ਕਿ ਉਹ ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਡਿਕਲੇਰੇਟਿਵ ਏਜੰਟ ਹੈ। ਜੇ ਉਸ ਅਨੁਭਵ ਦੇ ਪਿੱਛੇ ਤੁਹਾਨੂੰ ਆਪਣੇ ਮਾਡਲ ਅਤੇ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ ਹੈ, ਤਾਂ ਇਸਦੀ ਬਜਾਏ ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ ਬਾਰੇ ਸੋਚੋ। ਕਸਟਮ ਇੰਜਣ ਨਾਲ, ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਵੀ ਤੁਹਾਡੀ ਹੈ ਕਿ ਤੁਹਾਡਾ ਹੱਲ ਸੁਰੱਖਿਆ, ਪਾਲਣਾ ਅਤੇ Responsible AI ਦੀਆਂ ਲੋੜਾਂ ਪੂਰੀਆਂ ਕਰਦਾ ਹੈ।

### Microsoft Foundry Agent Service

Azure ਵਿੱਚ, Foundry Agent Service ਕੌਂਫਿਗਰੇਸ਼ਨ ਅਤੇ ਕੋਡ ਵਿਚਕਾਰ ਇਸੇ ਤਰ੍ਹਾਂ ਦੀ ਚੋਣ ਦਿੰਦੀ ਹੈ। ਜਦੋਂ ਹਦਾਇਤਾਂ, ਇੱਕ ਮਾਡਲ ਅਤੇ ਟੂਲ ਤੁਹਾਡੀ ਲੋੜ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹੋਣ ਤਾਂ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਚੁਣੋ। ਜਦੋਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਫਰੇਮਵਰਕ ਅਤੇ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਮੁਹੱਈਆ ਕਰਵਾਉਣ ਦੀ ਲੋੜ ਹੋਵੇ ਤਾਂ ਹੋਸਟਡ ਏਜੰਟ ਚੁਣੋ।

| ਕਿਸਮ | ਇਹ ਕੀ ਹੈ | ਇਸਨੂੰ ਕੌਣ ਚਲਾਉਂਦਾ ਹੈ | ਇਸਨੂੰ ਉਦੋਂ ਚੁਣੋ ਜਦੋਂ |
| --- | --- | --- | --- |
| ਪ੍ਰੌਂਪਟ ਏਜੰਟ | ਮਾਡਲ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲਾਂ ਦੀ ਵਰਜਨ ਕੀਤੀ ਕੌਂਫਿਗਰੇਸ਼ਨ, ਜਿਸਨੂੰ Responses API ਰਾਹੀਂ ਸੱਦਿਆ ਜਾਂਦਾ ਹੈ। | Foundry ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਰਨਟਾਈਮ ਚਲਾਉਂਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਕੋਡ ਤੈਨਾਤ ਕੀਤੇ ਬਿਨਾਂ ਸਭ ਤੋਂ ਤੇਜ਼ ਰਾਹ ਚਾਹੀਦਾ ਹੋਵੇ। |
| Microsoft Copilot harness ਵਾਲਾ ਪ੍ਰੌਂਪਟ ਏਜੰਟ (ਪ੍ਰੀਵਿਊ) | ਇਹੀ ਪ੍ਰੌਂਪਟ-ਏਜੰਟ ਕਿਸਮ, ਜਿਸ ਵਿੱਚ ਵਿਕਲਪਿਕ ਪ੍ਰਬੰਧਿਤ harness ਰਨਟਾਈਮ ਹੈ। | Foundry harness ਅਤੇ ਇਸਦੇ ਅਲੱਗ ਕੀਤੇ ਵਰਕਸਪੇਸ ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਸਮਰਥਿਤ ਬਹੁ-ਪੜਾਅ ਫ਼ਾਈਲ, ਟੂਲ ਜਾਂ ਸਕਿੱਲ ਵਾਲਾ ਕੰਮ ਚਾਹੀਦਾ ਹੋਵੇ ਅਤੇ ਤੁਸੀਂ ਪ੍ਰੀਵਿਊ ਦੀਆਂ ਸੀਮਾਵਾਂ ਸਵੀਕਾਰ ਕਰਦੇ ਹੋ। |
| ਆਵਾਜ਼-ਆਧਾਰਿਤ ਪ੍ਰੌਂਪਟ ਏਜੰਟ | Voice Live ਰਾਹੀਂ ਜੁੜਿਆ ਰੀਅਲ-ਟਾਈਮ ਆਵਾਜ਼ੀ ਏਜੰਟ। | Foundry ਆਵਾਜ਼ੀ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਆਵਾਜ਼ੀ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਹੋਸਟ ਕੀਤੇ ਬਿਨਾਂ ਬੋਲੀ ਰਾਹੀਂ ਗੱਲਬਾਤ ਦੀ ਲੋੜ ਹੋਵੇ। |
| ਹੋਸਟਡ ਏਜੰਟ | ਤੁਹਾਡਾ ਕੋਡ ਅਤੇ ਫਰੇਮਵਰਕ, ਜਿਵੇਂ Microsoft Agent Framework ਜਾਂ LangGraph, ਕੰਟੇਨਰ ਵਿੱਚ ਚੱਲਦੇ ਹਨ। | ਏਜੰਟ ਦੇ ਤਰਕ ਦੀ ਮਾਲਕੀ ਤੁਹਾਡੀ ਹੈ; Foundry ਐਂਡਪੌਇੰਟ, ਪਛਾਣ, ਸਕੇਲਿੰਗ ਅਤੇ ਨਿਗਰਾਨੀ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਆਪਣਾ ਫਰੇਮਵਰਕ, ਸਟੇਟ, ਮਿਡਲਵੇਅਰ ਜਾਂ ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦਾ ਹੋਵੇ। ਕੋਰਸ ਦੇ Agent Framework ਕੋਡ ਲਈ ਇਹੀ ਤੈਨਾਤੀ ਦਾ ਰਾਹ ਹੈ। |

Foundry ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਸੇਵ ਕੀਤਾ ਏਜੰਟ ਹੋਣਾ ਲਾਜ਼ਮੀ ਨਹੀਂ। ਜੇ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਹਰ ਬੇਨਤੀ 'ਤੇ ਮਾਡਲ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲ ਮੁਹੱਈਆ ਕਰਵਾਉਂਦੀ ਹੈ, ਤਾਂ Responses API ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰੋ। ਇਸ ਵਿਕਲਪ ਨੂੰ ਸੇਵ ਕੀਤੇ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਤੋਂ ਵੱਖ ਰੱਖੋ: ਏਜੰਟ ਦੀ ਪਰਿਭਾਸ਼ਾ ਵਰਜਨ ਕੀਤੇ Foundry ਏਜੰਟ ਸਰੋਤ ਦੀ ਬਜਾਏ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ।

> [!NOTE]
> Foundry ਡਿਕਲੇਰੇਟਿਵ ਵਰਕਫਲੋ (ਪ੍ਰੀਵਿਊ) 1 ਦਸੰਬਰ 2026 ਨੂੰ ਰਿਟਾਇਰ ਹੋ ਗਏ। ਇਸਦੀ ਬਜਾਏ Microsoft Agent Framework ਨਾਲ ਕੋਡ-ਆਧਾਰਿਤ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਵਰਤੋ। ਇਸ ਰਿਟਾਇਰਮੈਂਟ ਦਾ ਹੋਸਟਡ ਏਜੰਟਾਂ ਵਿੱਚ ਕੋਡ-ਆਧਾਰਿਤ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ 'ਤੇ ਅਸਰ ਨਹੀਂ ਪੈਂਦਾ। [ਵਰਕਫਲੋ ਮਾਈਗ੍ਰੇਸ਼ਨ ਮਾਰਗਦਰਸ਼ਨ](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) ਵੇਖੋ।

### Microsoft Copilot harness — ਇੱਕ ਰਨਟਾਈਮ, ਨਵੀਂ ਏਜੰਟ ਕਿਸਮ ਨਹੀਂ

Harness ਉਹ ਇੰਜਣ ਹੈ ਜੋ ਮਾਡਲ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਹੁੰਦਾ ਹੈ ਅਤੇ ਏਜੰਟ ਲੂਪ ਚਲਾਉਂਦਾ ਹੈ। **Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ)** ਰਨਟਾਈਮ 'ਤੇ ਅਗਲਾ ਕਦਮ ਤੈਅ ਕਰਦਾ ਹੈ, ਟੂਲਾਂ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ, ਸਕਿੱਲ ਲਾਗੂ ਕਰਦਾ ਹੈ, ਸੈਂਡਬਾਕਸ ਵਿੱਚ ਫ਼ਾਈਲਾਂ ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਕੰਮ ਸਬ-ਏਜੰਟਾਂ ਨੂੰ ਸੌਂਪਦਾ ਹੈ। Microsoft ਉਹ ਲੂਪ ਅਤੇ ਸੈਂਡਬਾਕਸ ਚਲਾਉਂਦਾ ਹੈ; ਤੁਸੀਂ ਗਿਆਨ, ਸਕਿੱਲ ਅਤੇ ਟੂਲ ਮੁਹੱਈਆ ਕਰਦੇ ਹੋ।

**Foundry ਵਿੱਚ (ਪਬਲਿਕ ਪ੍ਰੀਵਿਊ)**, ਜਿਸਦਾ ਐਲਾਨ 28 ਅਕਤੂਬਰ 2026 ਨੂੰ ਕੀਤਾ ਗਿਆ ਸੀ, harness ਪ੍ਰੌਂਪਟ ਏਜੰਟਾਂ ਲਈ ਇੱਕ ਵਿਕਲਪਿਕ ਰਨਟਾਈਮ ਹੈ। ਤੁਹਾਡਾ ਸਰੋਤ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਹੀ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਤੁਸੀਂ ਇਸਨੂੰ ਹਾਲੇ ਵੀ Responses API ਰਾਹੀਂ ਸੱਦਦੇ ਹੋ। ਇਸ ਰਨਟਾਈਮ ਨੂੰ ਚੁਣਨ ਨਾਲ ਤੁਹਾਡਾ ਏਜੰਟ ਹੋਸਟਡ ਏਜੰਟ ਨਹੀਂ ਬਣ ਜਾਂਦਾ।

ਇਹ `SKILL.md` ਵਾਲੇ ਫੋਲਡਰਾਂ ਵਜੋਂ ਪੈਕੇਜ ਕੀਤੇ ਬਿਲਟ-ਇਨ ਫ਼ਾਈਲ-ਸਿਸਟਮ, ਸ਼ੈੱਲ, ਵੈੱਬ-ਫੈਚ ਅਤੇ ਸਬ-ਏਜੰਟ ਟੂਲਾਂ ਦੇ ਨਾਲ ਸਮਰਥਿਤ MCP ਟੂਲ ਅਤੇ ਮੁੜ-ਵਰਤੋਂਯੋਗ ਸਕਿੱਲ ਜੋੜਦਾ ਹੈ। ਹਰ ਗੱਲਬਾਤ ਨੂੰ ਵੱਖਰਾ ਸੈਂਡਬਾਕਸ ਕੀਤਾ ਵਰਕਸਪੇਸ ਮਿਲਦਾ ਹੈ। ਇਸ ਵਿਚਾਰ ਨੂੰ [ਪਾਠ 12 ਵਿੱਚ ਸੰਦਰਭ ਇੰਜੀਨੀਅਰਿੰਗ](../12-context-engineering/README.md) ਨਾਲ ਜੋੜੋ: ਸਕਿੱਲ ਏਜੰਟ ਨੂੰ ਉਸਦੇ ਕੰਮ ਲਈ ਮੁੜ-ਵਰਤੋਂਯੋਗ ਪ੍ਰਕਿਰਿਆਵਾਂ ਅਤੇ ਸਹਾਇਕ ਸੰਦਰਭ ਦਿੰਦੇ ਹਨ।

**Copilot Studio ਵਿੱਚ (ਪ੍ਰੀਵਿਊ)**, harness ਮਿਆਰੀ harness ਦਾ ਵਿਕਲਪ ਹੈ। ਗੱਲਬਾਤ ਦੇ ਸਪਸ਼ਟ ਵਿਸ਼ੇ ਲਿਖਣ ਦੀ ਬਜਾਏ ਏਜੰਟ ਦਾ ਵੇਰਵਾ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਦਿਓ। ਸਕਿੱਲ ਪ੍ਰੌਂਪਟ ਟੂਲਾਂ ਦੀ ਥਾਂ ਲੈਂਦੇ ਹਨ, hooks ਵਿਸ਼ਿਆਂ ਦੀ ਥਾਂ ਲੈਂਦੇ ਹਨ ਅਤੇ ਕੋਡ ਇੰਟਰਪ੍ਰੀਟਰ ਬਿਲਟ-ਇਨ ਹੈ। ਮੈਮੋਰੀ (ਪ੍ਰੀਵਿਊ) ਪਿਛਲੀਆਂ ਗੱਲਬਾਤਾਂ ਤੋਂ ਸੰਦਰਭ ਜੋੜਦੀ ਹੈ; ਮੈਮੋਰੀ ਦੇ ਮੂਲ ਸੰਕਲਪਾਂ ਲਈ [ਪਾਠ 13](../13-agent-memory/README.md) ਵੇਖੋ। ਇਹਨਾਂ ਏਜੰਟਾਂ ਨੂੰ ਬਣਾਉਣ, ਟੈਸਟ ਕਰਨ, ਮੁਲਾਂਕਣ ਕਰਨ ਅਤੇ ਵਰਤਣ 'ਤੇ ਵਰਤੋਂ-ਆਧਾਰਿਤ ਬਿਲਿੰਗ ਰਾਹੀਂ Copilot Credits ਖ਼ਰਚ ਹੋ ਸਕਦੇ ਹਨ।

ਇਸਨੂੰ ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੀਵਿਊ ਦੀਆਂ ਹੱਦਾਂ ਜਾਂਚੋ। Foundry ਵਿੱਚ, ਏਜੰਟ ਬਣਾਉਂਦੇ ਸਮੇਂ ਹੀ harness ਚੁਣੋ; ਤੁਸੀਂ ਮੌਜੂਦਾ ਏਜੰਟ ਨੂੰ ਬਦਲ ਨਹੀਂ ਸਕਦੇ ਅਤੇ ਆਪਣਾ ਮਾਡਲ ਲਿਆਉਣਾ ਸਮਰਥਿਤ ਨਹੀਂ ਹੈ। Copilot Studio ਵਿੱਚ ਵੀ ਤੁਸੀਂ ਬਣਾਉਣ ਵੇਲੇ ਚੋਣ ਕਰਦੇ ਹੋ, ਪਰ ਮੌਜੂਦਾ ਦਸਤਾਵੇਜ਼ੀ ਜਾਣਕਾਰੀ ਮਿਆਰੀ-harness ਏਜੰਟ ਤੋਂ harness-ਆਧਾਰਿਤ ਏਜੰਟ ਬਣਾਉਣ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ; ਵਾਪਸ ਬਦਲਣਾ ਸਮਰਥਿਤ ਨਹੀਂ ਹੈ। ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਦੋਵਾਂ ਪਲੇਟਫਾਰਮਾਂ ਵਿੱਚ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੇ ਇੱਕੋ ਜਿਹੇ ਵਿਕਲਪ ਹਨ। Microsoft ਪ੍ਰੋਡਕਸ਼ਨ ਵਰਕਲੋਡਾਂ ਲਈ Foundry harness ਪ੍ਰੀਵਿਊ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ ਕਰਦਾ।

### ਮੈਨੂੰ ਕਿਹੜਾ ਚੁਣਨਾ ਚਾਹੀਦਾ ਹੈ?

> ਸਵਾਲ: ਮੇਰਾ ਏਜੰਟ Teams ਜਾਂ Outlook ਵਿੱਚ ਹੈ ਅਤੇ ਮੈਂ ਚਾਹੁੰਦਾ ਹਾਂ ਕਿ Microsoft ਸਭ ਕੁਝ ਚਲਾਏ।
>
> ਜਵਾਬ: Microsoft 365 Copilot ਦੇ ਇੰਜਣ ਵਾਲਾ ਡਿਕਲੇਰੇਟਿਵ ਏਜੰਟ ਚੁਣੋ।

> ਸਵਾਲ: ਮੈਨੂੰ Azure ਵਿੱਚ ਸਭ ਤੋਂ ਤੇਜ਼ੀ ਨਾਲ ਤਿਆਰ ਹੋਣ ਵਾਲਾ, ਨਿਯੰਤਰਿਤ ਏਜੰਟ ਚਾਹੀਦਾ ਹੈ।
>
> ਜਵਾਬ: Foundry ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।

> ਸਵਾਲ: ਮੇਰੇ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਨੂੰ ਬਹੁ-ਪੜਾਅ ਫ਼ਾਈਲ, ਟੂਲ ਅਤੇ ਸਕਿੱਲ ਵਾਲਾ ਕੰਮ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਪ੍ਰੀਵਿਊ ਠੀਕ ਹੈ।
>
> ਜਵਾਬ: Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ) ਵਾਲੇ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਾਰੇ ਸੋਚੋ।

> ਸਵਾਲ: ਮੈਨੂੰ ਆਪਣਾ ਫਰੇਮਵਰਕ, ਸਟੇਟ, ਮਿਡਲਵੇਅਰ ਜਾਂ ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦਾ ਹੈ।
>
> ਜਵਾਬ: Foundry ਹੋਸਟਡ ਏਜੰਟ ਚੁਣੋ।

> ਸਵਾਲ: ਮੈਨੂੰ ਆਪਣੇ ਮਾਡਲ ਅਤੇ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦੇ ਹਨ, ਪਰ ਯੂਜ਼ਰ ਏਜੰਟ ਨੂੰ Microsoft 365 Copilot ਵਿੱਚ ਵਰਤਣਗੇ।
>
> ਜਵਾਬ: ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ ਚੁਣੋ।

ਆਮ ਨਿਯਮ: **Microsoft ਨੂੰ ਦਿਮਾਗ ਚਲਾਉਣ ਦੇਣਾ ਚਾਹੁੰਦੇ ਹੋ? ਡਿਕਲੇਰੇਟਿਵ ਜਾਂ ਪ੍ਰੌਂਪਟ ਏਜੰਟ। ਦਿਮਾਗ ਦੀ ਮਾਲਕੀ ਤੁਹਾਨੂੰ ਚਾਹੀਦੀ ਹੈ? ਕਸਟਮ ਇੰਜਣ ਜਾਂ ਹੋਸਟਡ ਏਜੰਟ।** ਇੱਥੇ "ਦਿਮਾਗ" ਦਾ ਮਤਲਬ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਹੈ, ਸਿਰਫ਼ ਮਾਡਲ ਦੀ ਚੋਣ ਨਹੀਂ।

### ਗਿਆਨ ਦੀ ਜਾਂਚ

**1. ਕੀ Microsoft Copilot harness ਇੱਕ ਨਵੀਂ ਏਜੰਟ ਕਿਸਮ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

ਨਹੀਂ। ਇਹ ਰਨਟਾਈਮ ਦੀ ਚੋਣ ਹੈ; Foundry ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਹੀ ਰਹਿੰਦਾ ਹੈ।
</details>

**2. Foundry ਦੀ ਕਿਹੜੀ ਏਜੰਟ ਕਿਸਮ Microsoft Agent Framework ਕੋਡ ਤੈਨਾਤ ਕਰਦੀ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

ਹੋਸਟਡ ਏਜੰਟ।
</details>

**3. Microsoft 365 ਦੀ ਕਿਹੜੀ ਏਜੰਟ ਕਿਸਮ Copilot ਦਾ ਆਪਣਾ ਆਰਕੇਸਟ੍ਰੇਟਰ ਵਰਤਦੀ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

ਡਿਕਲੇਰੇਟਿਵ ਏਜੰਟ।
</details>

## ਕੀ ਮੈਂ ਆਪਣੇ ਮੌਜੂਦਾ Azure ਇਕੋਸਿਸਟਮ ਟੂਲ ਸਿੱਧੇ ਜੋੜ ਸਕਦਾ ਹਾਂ ਜਾਂ ਮੈਨੂੰ ਇਕੱਲੇ ਹੱਲਾਂ ਦੀ ਲੋੜ ਹੈ?

ਜਵਾਬ ਹਾਂ ਹੈ, ਤੁਸੀਂ ਆਪਣੇ ਮੌਜੂਦਾ Azure ਇਕੋਸਿਸਟਮ ਟੂਲ ਸਿੱਧੇ Microsoft Foundry Agent Service ਨਾਲ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਜੋੜ ਸਕਦੇ ਹੋ, ਕਿਉਂਕਿ ਇਸਨੂੰ ਹੋਰ Azure ਸੇਵਾਵਾਂ ਨਾਲ ਬਿਨਾਂ ਰੁਕਾਵਟ ਕੰਮ ਕਰਨ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਉਦਾਹਰਨ ਲਈ, ਤੁਸੀਂ Bing, Azure AI Search ਅਤੇ Azure Functions ਜੋੜ ਸਕਦੇ ਹੋ। Microsoft Foundry ਨਾਲ ਵੀ ਇਸਦਾ ਡੂੰਘਾ ਏਕੀਕਰਨ ਹੈ।

Microsoft Agent Framework ਵੀ `FoundryChatClient` ਅਤੇ Azure identity ਰਾਹੀਂ Azure ਸੇਵਾਵਾਂ ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਤੁਸੀਂ ਆਪਣੇ ਏਜੰਟ ਟੂਲਾਂ ਤੋਂ ਸਿੱਧੇ Azure ਸੇਵਾਵਾਂ ਨੂੰ ਕਾਲ ਕਰ ਸਕਦੇ ਹੋ।

## ਨਮੂਨਾ ਕੋਡ

Foundry ਨੋਟਬੁੱਕ ਲਈ, [ਕੋਰਸ ਸੈਟਅੱਪ ਅਤੇ ਸਾਈਨ-ਇਨ ਜਾਂਚਾਂ](../00-course-setup/README.md#verify-your-setup) ਪੂਰੀਆਂ ਕਰੋ। ਵੱਖਰੀ Azure OpenAI ਨੋਟਬੁੱਕ ਸਿੱਧੇ ਮਾਡਲ ਨੂੰ ਕਾਲ ਕਰਦੀ ਹੈ; ਉੱਥੇ ਸਫ਼ਲਤਾਪੂਰਵਕ ਚੱਲਣ ਨਾਲ ਤੁਹਾਡੇ Foundry ਪ੍ਰੋਜੈਕਟ ਦੀ ਪਹੁੰਚ ਦੀ ਜਾਂਚ ਨਹੀਂ ਹੁੰਦੀ।

- ਪੋਰਟਲ ਅਭਿਆਸ: [Microsoft Foundry ਵਿੱਚ ਏਜੰਟ ਬਣਾਓ](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness (ਪ੍ਰੀਵਿਊ) ਨਾਲ Foundry ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਣਾਓ ਅਤੇ ਸੱਦੋ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [ਹੋਸਟਡ Agent Framework ਏਜੰਟ ਤੈਨਾਤ ਕਰੋ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲਣ, ਦਫ਼ਤਰੀ ਸਮੇਂ ਦੇ ਸੈਸ਼ਨਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਅਤੇ ਆਪਣੇ AI ਏਜੰਟਾਂ ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਲੈਣ ਲਈ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੋ।

## ਹਵਾਲੇ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework ਦੀ ਜਾਣ-ਪਛਾਣ</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot ਦੇ ਡਿਕਲੇਰੇਟਿਵ ਅਤੇ ਕਸਟਮ ਇੰਜਣ ਏਜੰਟਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service ਦੀ ਜਾਣ-ਪਛਾਣ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry ਵਿੱਚ ਪ੍ਰੌਂਪਟ ਏਜੰਟ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">ਹੋਸਟਡ ਏਜੰਟ ਤੈਨਾਤ ਕਰੋ</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework ਹੋਸਟਡ-ਏਜੰਟ ਦਾ ਨਮੂਨਾ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">ਪ੍ਰੌਂਪਟ ਏਜੰਟਾਂ ਨਾਲ Microsoft Copilot harness ਵਰਤੋ (ਪ੍ਰੀਵਿਊ)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry ਵਿੱਚ Microsoft Copilot harness ਦਾ ਐਲਾਨ (28 ਅਕਤੂਬਰ 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio ਵਿੱਚ Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ)</a>

## ਪਿਛਲਾ ਪਾਠ

[AI ਏਜੰਟਾਂ ਅਤੇ ਏਜੰਟ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਨਾਲ ਜਾਣ-ਪਛਾਣ](../01-intro-to-ai-agents/README.md)

## ਅਗਲਾ ਪਾਠ

[ਏਜੈਂਟਿਕ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨਾਂ ਨੂੰ ਸਮਝਣਾ](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->