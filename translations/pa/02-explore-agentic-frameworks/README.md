[![AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਦੀ ਪੜਚੋਲ](../../../translated_images/pa/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(ਇਸ ਪਾਠ ਦਾ ਵੀਡੀਓ ਦੇਖਣ ਲਈ ਉੱਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_

# AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਦੀ ਪੜਚੋਲ

AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਸਾਫਟਵੇਅਰ ਪਲੇਟਫਾਰਮ ਹਨ, ਜੋ AI ਏਜੰਟ ਬਣਾਉਣ, ਤੈਨਾਤ ਕਰਨ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰਨ ਨੂੰ ਆਸਾਨ ਬਣਾਉਣ ਲਈ ਤਿਆਰ ਕੀਤੇ ਗਏ ਹਨ। ਇਹ ਫ੍ਰੇਮਵਰਕ ਡਿਵੈਲਪਰਾਂ ਨੂੰ ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਹਿੱਸੇ, ਅਮੂਰਤਤਾਵਾਂ ਅਤੇ ਟੂਲ ਦਿੰਦੇ ਹਨ, ਜੋ ਗੁੰਝਲਦਾਰ AI ਸਿਸਟਮਾਂ ਦੇ ਵਿਕਾਸ ਨੂੰ ਸੁਚਾਰੂ ਬਣਾਉਂਦੇ ਹਨ।

ਇਹ ਫ੍ਰੇਮਵਰਕ AI ਏਜੰਟ ਵਿਕਾਸ ਦੀਆਂ ਆਮ ਚੁਣੌਤੀਆਂ ਲਈ ਮਿਆਰੀ ਤਰੀਕੇ ਮੁਹੱਈਆ ਕਰਵਾ ਕੇ ਡਿਵੈਲਪਰਾਂ ਨੂੰ ਆਪਣੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੇ ਵਿਲੱਖਣ ਪੱਖਾਂ 'ਤੇ ਧਿਆਨ ਦੇਣ ਵਿੱਚ ਮਦਦ ਕਰਦੇ ਹਨ। ਇਹ AI ਸਿਸਟਮ ਬਣਾਉਣ ਵਿੱਚ ਵਿਸਤਾਰਯੋਗਤਾ, ਪਹੁੰਚਯੋਗਤਾ ਅਤੇ ਕਾਰਗੁਜ਼ਾਰੀ ਵਧਾਉਂਦੇ ਹਨ।

## ਜਾਣ-ਪਛਾਣ 

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇ ਸ਼ਾਮਲ ਹੋਣਗੇ:

- AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਕੀ ਹਨ ਅਤੇ ਇਹ ਡਿਵੈਲਪਰਾਂ ਨੂੰ ਕੀ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਂਦੇ ਹਨ?
- ਟੀਮਾਂ ਆਪਣੇ ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦਾ ਜਲਦੀ ਪ੍ਰੋਟੋਟਾਈਪ ਬਣਾਉਣ, ਦੁਹਰਾਅ ਕਰਨ ਅਤੇ ਸੁਧਾਰ ਕਰਨ ਲਈ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰ ਸਕਦੀਆਂ ਹਨ?
- Microsoft ਵੱਲੋਂ ਬਣਾਏ ਫ੍ਰੇਮਵਰਕਾਂ ਅਤੇ ਟੂਲਾਂ ਵਿੱਚ ਕੀ ਅੰਤਰ ਹਨ (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ਅਤੇ <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- ਕੀ ਮੈਂ ਆਪਣੇ ਮੌਜੂਦਾ Azure ਈਕੋਸਿਸਟਮ ਦੇ ਟੂਲ ਸਿੱਧੇ ਜੋੜ ਸਕਦਾ ਹਾਂ, ਜਾਂ ਕੀ ਮੈਨੂੰ ਵੱਖਰੇ ਹੱਲਾਂ ਦੀ ਲੋੜ ਹੈ?
- Microsoft Foundry Agent Service ਕੀ ਹੈ ਅਤੇ ਇਹ ਮੇਰੀ ਕਿਵੇਂ ਮਦਦ ਕਰ ਰਹੀ ਹੈ?
- ਕਿਹੜੀਆਂ Microsoft ਏਜੰਟ ਕਿਸਮਾਂ ਤੁਹਾਡੀਆਂ ਲੋੜਾਂ ਲਈ ਢੁਕਵੀਆਂ ਹਨ, ਅਤੇ Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ) ਰਨਟਾਈਮ ਨੂੰ ਕਿਵੇਂ ਬਦਲਦਾ ਹੈ?

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਟੀਚੇ ਤੁਹਾਨੂੰ ਇਹ ਸਮਝਣ ਵਿੱਚ ਮਦਦ ਕਰਨਾ ਹਨ:

- AI ਵਿਕਾਸ ਵਿੱਚ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਦੀ ਭੂਮਿਕਾ।
- ਬੁੱਧੀਮਾਨ ਏਜੰਟ ਬਣਾਉਣ ਲਈ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਨੀ ਹੈ।
- AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਰਾਹੀਂ ਮਿਲਣ ਵਾਲੀਆਂ ਮੁੱਖ ਸਮਰੱਥਾਵਾਂ।
- Microsoft Agent Framework ਅਤੇ Microsoft Foundry Agent Service ਵਿਚਕਾਰ ਅੰਤਰ।
- ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਰਨਟਾਈਮ ਦਾ ਮਾਲਕ ਕੌਣ ਹੈ, ਇਸ ਆਧਾਰ 'ਤੇ Microsoft ਏਜੰਟ ਕਿਸਮਾਂ ਦੀ ਚੋਣ ਕਿਵੇਂ ਕਰਨੀ ਹੈ, ਅਤੇ ਏਜੰਟ ਕਿਸਮ ਨੂੰ Microsoft Copilot harness ਤੋਂ ਕਿਵੇਂ ਵੱਖਰਾ ਪਛਾਣਨਾ ਹੈ (ਪ੍ਰੀਵਿਊ).

## AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਕੀ ਹਨ ਅਤੇ ਇਹ ਡਿਵੈਲਪਰਾਂ ਨੂੰ ਕੀ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਂਦੇ ਹਨ?

ਰਵਾਇਤੀ AI ਫ੍ਰੇਮਵਰਕ ਤੁਹਾਡੀਆਂ ਐਪਾਂ ਵਿੱਚ AI ਜੋੜਨ ਅਤੇ ਇਨ੍ਹਾਂ ਐਪਾਂ ਨੂੰ ਹੇਠ ਲਿਖੇ ਤਰੀਕਿਆਂ ਨਾਲ ਬਿਹਤਰ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੇ ਹਨ:

- **ਵਿਅਕਤੀਗਤਕਰਨ**: AI ਵਰਤੋਂਕਾਰ ਦੇ ਵਿਹਾਰ ਅਤੇ ਪਸੰਦਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਕੇ ਵਿਅਕਤੀਗਤ ਸਿਫ਼ਾਰਸ਼ਾਂ, ਸਮੱਗਰੀ ਅਤੇ ਅਨੁਭਵ ਦੇ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਨ: Netflix ਵਰਗੀਆਂ ਸਟ੍ਰੀਮਿੰਗ ਸੇਵਾਵਾਂ ਦੇਖਣ ਦੇ ਇਤਿਹਾਸ ਦੇ ਆਧਾਰ 'ਤੇ ਫ਼ਿਲਮਾਂ ਅਤੇ ਸ਼ੋਅ ਸੁਝਾਉਣ ਲਈ AI ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਵਰਤੋਂਕਾਰਾਂ ਦੀ ਸ਼ਮੂਲੀਅਤ ਅਤੇ ਸੰਤੁਸ਼ਟੀ ਵਧਦੀ ਹੈ।
- **ਆਟੋਮੇਸ਼ਨ ਅਤੇ ਕਾਰਗੁਜ਼ਾਰੀ**: AI ਦੁਹਰਾਏ ਜਾਣ ਵਾਲੇ ਕੰਮਾਂ ਨੂੰ ਸਵੈਚਾਲਿਤ ਕਰ ਸਕਦਾ ਹੈ, ਵਰਕਫਲੋ ਨੂੰ ਸੁਚਾਰੂ ਬਣਾ ਸਕਦਾ ਹੈ ਅਤੇ ਕਾਰਜਕਾਰੀ ਕਾਰਗੁਜ਼ਾਰੀ ਸੁਧਾਰ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਨ: ਗਾਹਕ ਸੇਵਾ ਐਪਾਂ ਆਮ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਲਈ AI-ਸੰਚਾਲਿਤ ਚੈਟਬੋਟ ਵਰਤਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਜਵਾਬ ਦੇਣ ਦਾ ਸਮਾਂ ਘਟਦਾ ਹੈ ਅਤੇ ਮਨੁੱਖੀ ਏਜੰਟ ਵਧੇਰੇ ਗੁੰਝਲਦਾਰ ਮੁੱਦਿਆਂ 'ਤੇ ਧਿਆਨ ਦੇ ਸਕਦੇ ਹਨ।
- **ਬਿਹਤਰ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ**: AI ਆਵਾਜ਼ ਪਛਾਣ, ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਪ੍ਰੋਸੈਸਿੰਗ ਅਤੇ ਭਵਿੱਖਬਾਣੀ ਟੈਕਸਟ ਵਰਗੀਆਂ ਬੁੱਧੀਮਾਨ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੇ ਕੇ ਸਮੁੱਚੇ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ ਨੂੰ ਬਿਹਤਰ ਬਣਾ ਸਕਦਾ ਹੈ।
ਉਦਾਹਰਨ: Siri ਅਤੇ Google Assistant ਵਰਗੇ ਵਰਚੁਅਲ ਸਹਾਇਕ ਆਵਾਜ਼ੀ ਕਮਾਂਡਾਂ ਨੂੰ ਸਮਝਣ ਅਤੇ ਉਨ੍ਹਾਂ ਦਾ ਜਵਾਬ ਦੇਣ ਲਈ AI ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਵਰਤੋਂਕਾਰਾਂ ਲਈ ਆਪਣੇ ਡਿਵਾਈਸਾਂ ਨਾਲ ਸੰਚਾਰ ਕਰਨਾ ਆਸਾਨ ਹੋ ਜਾਂਦਾ ਹੈ।

### ਇਹ ਸਭ ਵਧੀਆ ਲੱਗਦਾ ਹੈ, ਹੈ ਨਾ? ਫਿਰ ਸਾਨੂੰ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਦੀ ਲੋੜ ਕਿਉਂ ਹੈ?

AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਸਿਰਫ਼ AI ਫ੍ਰੇਮਵਰਕਾਂ ਤੋਂ ਵੱਧ ਹਨ। ਇਹ ਬੁੱਧੀਮਾਨ ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਤਿਆਰ ਕੀਤੇ ਗਏ ਹਨ, ਜੋ ਖਾਸ ਟੀਚੇ ਹਾਸਲ ਕਰਨ ਵਾਸਤੇ ਵਰਤੋਂਕਾਰਾਂ, ਹੋਰ ਏਜੰਟਾਂ ਅਤੇ ਵਾਤਾਵਰਣ ਨਾਲ ਸੰਚਾਰ ਕਰ ਸਕਦੇ ਹਨ। ਇਹ ਏਜੰਟ ਖੁਦਮੁਖਤਿਆਰ ਵਿਹਾਰ ਦਿਖਾ ਸਕਦੇ ਹਨ, ਫ਼ੈਸਲੇ ਲੈ ਸਕਦੇ ਹਨ ਅਤੇ ਬਦਲਦੀਆਂ ਸਥਿਤੀਆਂ ਅਨੁਸਾਰ ਢਲ ਸਕਦੇ ਹਨ। ਆਓ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਰਾਹੀਂ ਮਿਲਣ ਵਾਲੀਆਂ ਕੁਝ ਮੁੱਖ ਸਮਰੱਥਾਵਾਂ ਵੇਖੀਏ:

- **ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਸਹਿਯੋਗ ਅਤੇ ਤਾਲਮੇਲ**: ਕਈ AI ਏਜੰਟ ਬਣਾਉਣ ਦੇ ਯੋਗ ਬਣਾਉਂਦਾ ਹੈ, ਜੋ ਗੁੰਝਲਦਾਰ ਕੰਮ ਹੱਲ ਕਰਨ ਲਈ ਇਕੱਠੇ ਕੰਮ ਕਰ ਸਕਦੇ ਹਨ, ਸੰਚਾਰ ਕਰ ਸਕਦੇ ਹਨ ਅਤੇ ਤਾਲਮੇਲ ਬਣਾ ਸਕਦੇ ਹਨ।
- **ਕੰਮਾਂ ਦਾ ਆਟੋਮੇਸ਼ਨ ਅਤੇ ਪ੍ਰਬੰਧਨ**: ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਕਈ ਪੜਾਵਾਂ ਵਾਲੇ ਵਰਕਫਲੋ ਸਵੈਚਾਲਿਤ ਕਰਨ, ਕੰਮ ਸੌਂਪਣ ਅਤੇ ਗਤੀਸ਼ੀਲ ਕੰਮ ਪ੍ਰਬੰਧਨ ਲਈ ਢੰਗ ਮੁਹੱਈਆ ਕਰਦਾ ਹੈ।
- **ਸੰਦਰਭ ਦੀ ਸਮਝ ਅਤੇ ਅਨੁਕੂਲਨ**: ਏਜੰਟਾਂ ਨੂੰ ਸੰਦਰਭ ਸਮਝਣ, ਬਦਲਦੇ ਵਾਤਾਵਰਣ ਅਨੁਸਾਰ ਢਲਣ ਅਤੇ ਰੀਅਲ-ਟਾਈਮ ਜਾਣਕਾਰੀ ਦੇ ਆਧਾਰ 'ਤੇ ਫ਼ੈਸਲੇ ਲੈਣ ਦੀ ਸਮਰੱਥਾ ਦਿੰਦਾ ਹੈ।

ਸੰਖੇਪ ਵਿੱਚ, ਏਜੰਟ ਤੁਹਾਨੂੰ ਹੋਰ ਕੰਮ ਕਰਨ, ਆਟੋਮੇਸ਼ਨ ਨੂੰ ਅਗਲੇ ਪੱਧਰ ਤੱਕ ਲਿਜਾਣ ਅਤੇ ਹੋਰ ਬੁੱਧੀਮਾਨ ਸਿਸਟਮ ਬਣਾਉਣ ਦੇ ਯੋਗ ਬਣਾਉਂਦੇ ਹਨ, ਜੋ ਆਪਣੇ ਵਾਤਾਵਰਣ ਤੋਂ ਸਿੱਖ ਸਕਦੇ ਹਨ ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਢਲ ਸਕਦੇ ਹਨ।

## ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦਾ ਜਲਦੀ ਪ੍ਰੋਟੋਟਾਈਪ ਕਿਵੇਂ ਬਣਾਈਏ, ਦੁਹਰਾਅ ਕਿਵੇਂ ਕਰੀਏ ਅਤੇ ਸੁਧਾਰ ਕਿਵੇਂ ਕਰੀਏ?

ਇਹ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦਾ ਖੇਤਰ ਹੈ, ਪਰ ਜ਼ਿਆਦਾਤਰ AI ਏਜੰਟ ਫ੍ਰੇਮਵਰਕਾਂ ਵਿੱਚ ਕੁਝ ਗੱਲਾਂ ਸਾਂਝੀਆਂ ਹਨ, ਜੋ ਤੁਹਾਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ ਅਤੇ ਦੁਹਰਾਅ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੀਆਂ ਹਨ—ਮੋਡੀਊਲਰ ਹਿੱਸੇ, ਸਹਿਯੋਗੀ ਟੂਲ ਅਤੇ ਰੀਅਲ-ਟਾਈਮ ਸਿੱਖਣਾ। ਆਓ ਇਨ੍ਹਾਂ ਨੂੰ ਸਮਝੀਏ:

- **ਮੋਡੀਊਲਰ ਹਿੱਸਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ**: AI SDK ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਹਿੱਸੇ ਦਿੰਦੇ ਹਨ, ਜਿਵੇਂ AI ਅਤੇ ਮੈਮੋਰੀ ਕਨੈਕਟਰ, ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਜਾਂ ਕੋਡ ਪਲੱਗਇਨਾਂ ਰਾਹੀਂ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ, ਪ੍ਰੌਂਪਟ ਟੈਂਪਲੇਟ ਅਤੇ ਹੋਰ ਬਹੁਤ ਕੁਝ।
- **ਸਹਿਯੋਗੀ ਟੂਲਾਂ ਦਾ ਲਾਭ ਲਵੋ**: ਖਾਸ ਭੂਮਿਕਾਵਾਂ ਅਤੇ ਕੰਮਾਂ ਵਾਲੇ ਏਜੰਟ ਡਿਜ਼ਾਈਨ ਕਰੋ, ਤਾਂ ਜੋ ਉਹ ਸਹਿਯੋਗੀ ਵਰਕਫਲੋ ਦੀ ਜਾਂਚ ਅਤੇ ਸੁਧਾਰ ਕਰ ਸਕਣ।
- **ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਸਿੱਖੋ**: ਫੀਡਬੈਕ ਲੂਪ ਲਾਗੂ ਕਰੋ, ਜਿਨ੍ਹਾਂ ਰਾਹੀਂ ਏਜੰਟ ਸੰਚਾਰਾਂ ਤੋਂ ਸਿੱਖਣ ਅਤੇ ਆਪਣੇ ਵਿਹਾਰ ਨੂੰ ਗਤੀਸ਼ੀਲ ਤੌਰ 'ਤੇ ਢਾਲਣ।

### ਮੋਡੀਊਲਰ ਹਿੱਸਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ

Microsoft Agent Framework ਵਰਗੇ SDK ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਹਿੱਸੇ ਦਿੰਦੇ ਹਨ, ਜਿਵੇਂ AI ਕਨੈਕਟਰ, ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਅਤੇ ਏਜੰਟ ਪ੍ਰਬੰਧਨ।

**ਟੀਮਾਂ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਸ਼ੁਰੂ ਤੋਂ ਬਣਾਉਣ ਦੀ ਬਜਾਏ ਇਹ ਹਿੱਸੇ ਜਲਦੀ ਜੋੜ ਕੇ ਕਾਰਜਸ਼ੀਲ ਪ੍ਰੋਟੋਟਾਈਪ ਤਿਆਰ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਤੇਜ਼ੀ ਨਾਲ ਪ੍ਰਯੋਗ ਅਤੇ ਦੁਹਰਾਅ ਕਰਨਾ ਸੰਭਵ ਹੁੰਦਾ ਹੈ।

**ਅਮਲ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਤੁਸੀਂ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁੱਟ ਤੋਂ ਜਾਣਕਾਰੀ ਕੱਢਣ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਬਣਿਆ ਪਾਰਸਰ, ਡਾਟਾ ਸੰਭਾਲਣ ਅਤੇ ਮੁੜ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਮੈਮੋਰੀ ਮੋਡੀਊਲ, ਅਤੇ ਵਰਤੋਂਕਾਰਾਂ ਨਾਲ ਗੱਲਬਾਤ ਕਰਨ ਲਈ ਪ੍ਰੌਂਪਟ ਜਨਰੇਟਰ ਵਰਤ ਸਕਦੇ ਹੋ—ਇਹ ਸਾਰੇ ਹਿੱਸੇ ਸ਼ੁਰੂ ਤੋਂ ਬਣਾਉਣ ਦੀ ਲੋੜ ਨਹੀਂ।

**ਕੋਡ ਦੀ ਉਦਾਹਰਨ**. ਆਓ ਵੇਖੀਏ ਕਿ ਤੁਸੀਂ Microsoft Agent Framework ਨੂੰ ਕਿਵੇਂ ਵਰਤ ਸਕਦੇ ਹੋ `FoundryChatClient` ਤਾਂ ਜੋ ਟੂਲ ਕਾਲਿੰਗ ਰਾਹੀਂ ਮਾਡਲ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁੱਟ ਦਾ ਜਵਾਬ ਦੇਵੇ:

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

ਇਸ ਉਦਾਹਰਨ ਤੋਂ ਤੁਸੀਂ ਵੇਖ ਸਕਦੇ ਹੋ ਕਿ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁੱਟ ਤੋਂ ਮੁੱਖ ਜਾਣਕਾਰੀ, ਜਿਵੇਂ ਉਡਾਣ ਬੁਕਿੰਗ ਬੇਨਤੀ ਦਾ ਰਵਾਨਗੀ ਸਥਾਨ, ਮੰਜ਼ਿਲ ਅਤੇ ਤਾਰੀਖ, ਕੱਢਣ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਪਾਰਸਰ ਦਾ ਲਾਭ ਕਿਵੇਂ ਲਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਇਹ ਮੋਡੀਊਲਰ ਤਰੀਕਾ ਤੁਹਾਨੂੰ ਉੱਚ-ਪੱਧਰੀ ਤਰਕ 'ਤੇ ਧਿਆਨ ਦੇਣ ਦਿੰਦਾ ਹੈ।

### ਸਹਿਯੋਗੀ ਟੂਲਾਂ ਦਾ ਲਾਭ ਲਵੋ

Microsoft Agent Framework ਵਰਗੇ ਫ੍ਰੇਮਵਰਕ ਕਈ ਏਜੰਟ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਦੇ ਹਨ, ਜੋ ਇਕੱਠੇ ਕੰਮ ਕਰ ਸਕਦੇ ਹਨ।

**ਟੀਮਾਂ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਖਾਸ ਭੂਮਿਕਾਵਾਂ ਅਤੇ ਕੰਮਾਂ ਵਾਲੇ ਏਜੰਟ ਡਿਜ਼ਾਈਨ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਉਹ ਸਹਿਯੋਗੀ ਵਰਕਫਲੋ ਦੀ ਜਾਂਚ ਅਤੇ ਸੁਧਾਰ ਕਰ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਸਮੁੱਚੇ ਸਿਸਟਮ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਵਧਾ ਸਕਦੀਆਂ ਹਨ।

**ਅਮਲ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਤੁਸੀਂ ਏਜੰਟਾਂ ਦੀ ਇੱਕ ਟੀਮ ਬਣਾ ਸਕਦੇ ਹੋ, ਜਿਸ ਵਿੱਚ ਹਰ ਏਜੰਟ ਦਾ ਖਾਸ ਕੰਮ ਹੋਵੇ, ਜਿਵੇਂ ਡਾਟਾ ਪ੍ਰਾਪਤੀ, ਵਿਸ਼ਲੇਸ਼ਣ ਜਾਂ ਫ਼ੈਸਲੇ ਲੈਣਾ। ਇਹ ਏਜੰਟ ਇੱਕ ਸਾਂਝਾ ਟੀਚਾ ਹਾਸਲ ਕਰਨ ਲਈ ਸੰਚਾਰ ਕਰ ਸਕਦੇ ਹਨ ਅਤੇ ਜਾਣਕਾਰੀ ਸਾਂਝੀ ਕਰ ਸਕਦੇ ਹਨ, ਜਿਵੇਂ ਵਰਤੋਂਕਾਰ ਦੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦੇਣਾ ਜਾਂ ਕੋਈ ਕੰਮ ਪੂਰਾ ਕਰਨਾ।

**ਕੋਡ ਦੀ ਉਦਾਹਰਨ (Microsoft Agent Framework)**:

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

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਤੁਸੀਂ ਵੇਖ ਸਕਦੇ ਹੋ ਕਿ ਡਾਟਾ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਨ ਲਈ ਕਈ ਏਜੰਟਾਂ ਦੇ ਇਕੱਠੇ ਕੰਮ ਕਰਨ ਵਾਲਾ ਕੰਮ ਕਿਵੇਂ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ। ਹਰ ਏਜੰਟ ਇੱਕ ਖਾਸ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਮਨਚਾਹਾ ਨਤੀਜਾ ਹਾਸਲ ਕਰਨ ਲਈ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਤਾਲਮੇਲ ਬਣਾ ਕੇ ਕੰਮ ਪੂਰਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਖਾਸ ਭੂਮਿਕਾਵਾਂ ਵਾਲੇ ਸਮਰਪਿਤ ਏਜੰਟ ਬਣਾ ਕੇ ਤੁਸੀਂ ਕੰਮ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਅਤੇ ਨਤੀਜਿਆਂ ਨੂੰ ਬਿਹਤਰ ਕਰ ਸਕਦੇ ਹੋ।

### ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਸਿੱਖੋ

ਉੱਨਤ ਫ੍ਰੇਮਵਰਕ ਰੀਅਲ-ਟਾਈਮ ਸੰਦਰਭ ਸਮਝਣ ਅਤੇ ਅਨੁਕੂਲਨ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦਿੰਦੇ ਹਨ।

**ਟੀਮਾਂ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰ ਸਕਦੀਆਂ ਹਨ**: ਟੀਮਾਂ ਫੀਡਬੈਕ ਲੂਪ ਲਾਗੂ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਰਾਹੀਂ ਏਜੰਟ ਸੰਚਾਰਾਂ ਤੋਂ ਸਿੱਖਦੇ ਹਨ ਅਤੇ ਆਪਣੇ ਵਿਹਾਰ ਨੂੰ ਗਤੀਸ਼ੀਲ ਤੌਰ 'ਤੇ ਢਾਲਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਸਮਰੱਥਾਵਾਂ ਵਿੱਚ ਲਗਾਤਾਰ ਸੁਧਾਰ ਅਤੇ ਨਿਖਾਰ ਆਉਂਦਾ ਹੈ।

**ਅਮਲ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ**: ਏਜੰਟ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਫੀਡਬੈਕ, ਵਾਤਾਵਰਣ ਦੇ ਡਾਟਾ ਅਤੇ ਕੰਮਾਂ ਦੇ ਨਤੀਜਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਕੇ ਆਪਣਾ ਗਿਆਨ-ਭੰਡਾਰ ਅੱਪਡੇਟ ਕਰ ਸਕਦੇ ਹਨ, ਫ਼ੈਸਲਾ ਲੈਣ ਵਾਲੇ ਐਲਗੋਰਿਦਮ ਢਾਲ ਸਕਦੇ ਹਨ ਅਤੇ ਸਮੇਂ ਦੇ ਨਾਲ ਕਾਰਗੁਜ਼ਾਰੀ ਸੁਧਾਰ ਸਕਦੇ ਹਨ। ਸਿੱਖਣ ਦੀ ਇਹ ਦੁਹਰਾਈ ਵਾਲੀ ਪ੍ਰਕਿਰਿਆ ਏਜੰਟਾਂ ਨੂੰ ਬਦਲਦੀਆਂ ਸਥਿਤੀਆਂ ਅਤੇ ਵਰਤੋਂਕਾਰਾਂ ਦੀਆਂ ਪਸੰਦਾਂ ਅਨੁਸਾਰ ਢਲਣ ਦੇ ਯੋਗ ਬਣਾਉਂਦੀ ਹੈ, ਜਿਸ ਨਾਲ ਸਮੁੱਚੇ ਸਿਸਟਮ ਦੀ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ ਵਧਦੀ ਹੈ।

## Microsoft Agent Framework ਅਤੇ Microsoft Foundry Agent Service ਵਿਚਕਾਰ ਕੀ ਅੰਤਰ ਹਨ?

ਇਨ੍ਹਾਂ ਤਰੀਕਿਆਂ ਦੀ ਤੁਲਨਾ ਕਰਨ ਦੇ ਕਈ ਢੰਗ ਹਨ, ਪਰ ਆਓ ਡਿਜ਼ਾਈਨ, ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਉਦੇਸ਼ਿਤ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਦੇ ਸੰਦਰਭ ਵਿੱਚ ਕੁਝ ਮੁੱਖ ਅੰਤਰ ਵੇਖੀਏ:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ਏਜੰਟ ਅਤੇ ਬਹੁ-ਏਜੰਟ ਵਰਕਫਲੋ ਬਣਾਉਣ ਲਈ SDK ਮੁਹੱਈਆ ਕਰਦਾ ਹੈ। `FoundryChatClient` ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ Foundry ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਨਾਲ ਜੋੜਦਾ ਹੈ; ਇਹ Foundry ਵੱਲੋਂ ਪ੍ਰਬੰਧਿਤ ਏਜੰਟ ਨਹੀਂ ਬਣਾਉਂਦਾ ਜਾਂ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ। ਕੋਡ ਅਤੇ ਟੂਲ ਕਾਲ ਕਰਨ ਵਾਲੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਚੱਲਦੇ ਹਨ, ਅਤੇ Azure ਪਛਾਣ ਬਿਨਾਂ ਕੁੰਜੀ ਦੇ ਪਹੁੰਚ ਦਿੰਦੀ ਹੈ।

**ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ**: ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ, ਕਈ ਪੜਾਵਾਂ ਵਾਲੇ ਵਰਕਫਲੋ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਏਕੀਕਰਨ ਵਾਲੀਆਂ ਸਥਿਤੀਆਂ ਲਈ ਉਤਪਾਦਨ-ਤਿਆਰ AI ਏਜੰਟ ਬਣਾਉਣਾ।

ਇੱਥੇ Microsoft Agent Framework ਦੇ ਕੁਝ ਮਹੱਤਵਪੂਰਨ ਮੁੱਖ ਸੰਕਲਪ ਹਨ:

- **ਏਜੰਟ**. `FoundryChatClient` ਮਾਡਲ ਕਲਾਇੰਟ ਹੈ। ਇਸਨੂੰ ਕਾਲ ਕਰਨ ਨਾਲ `provider.as_agent()` ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ Agent Framework ਏਜੰਟ ਬਣਦਾ ਹੈ, ਜਿਸ ਲਈ ਨਾਮ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲ ਨਿਰਧਾਰਤ ਹੁੰਦੇ ਹਨ। ਏਜੰਟ ਇਹ ਕਰ ਸਕਦਾ ਹੈ:
  - **ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਸੁਨੇਹਿਆਂ 'ਤੇ ਕਾਰਵਾਈ ਕਰਨਾ** ਅਤੇ ਤੁਹਾਡੇ Foundry ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਜਵਾਬ ਤਿਆਰ ਕਰਨਾ।
  - **ਟੂਲ ਕਾਲ ਕਰਨਾ** ਗੱਲਬਾਤ ਦੇ ਸੰਦਰਭ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੇ ਆਪ।
  - **ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਣਾ** ਜਦੋਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਉਹੀ ਥ੍ਰੈੱਡ ਮੁੜ ਵਰਤਦੀ ਹੈ।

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

- **ਟੂਲ**. ਇਹ ਫ੍ਰੇਮਵਰਕ ਟੂਲਾਂ ਨੂੰ Python ਫੰਕਸ਼ਨਾਂ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਏਜੰਟ ਆਪਣੇ ਆਪ ਚਲਾ ਸਕਦਾ ਹੈ। ਏਜੰਟ ਬਣਾਉਂਦੇ ਸਮੇਂ ਟੂਲ ਰਜਿਸਟਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ:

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

- **ਬਹੁ-ਏਜੰਟ ਤਾਲਮੇਲ**. ਤੁਸੀਂ ਵੱਖ-ਵੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਾਲੇ ਕਈ ਏਜੰਟ ਬਣਾ ਸਕਦੇ ਹੋ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਕੰਮ ਵਿੱਚ ਤਾਲਮੇਲ ਕਰ ਸਕਦੇ ਹੋ:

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

- **Azure ਪਛਾਣ ਏਕੀਕਰਨ**. ਫ੍ਰੇਮਵਰਕ ਵਰਤਦਾ ਹੈ `AzureCliCredential` (ਜਾਂ `DefaultAzureCredential`) ਸੁਰੱਖਿਅਤ, ਬਿਨਾਂ ਕੁੰਜੀ ਵਾਲੇ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ, ਜਿਸ ਨਾਲ API ਕੁੰਜੀਆਂ ਦਾ ਸਿੱਧਾ ਪ੍ਰਬੰਧਨ ਕਰਨ ਦੀ ਲੋੜ ਖ਼ਤਮ ਹੋ ਜਾਂਦੀ ਹੈ।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (ਜਿਸਨੂੰ ਪਹਿਲਾਂ Azure AI Agent Service ਕਿਹਾ ਜਾਂਦਾ ਸੀ) ਏਜੰਟ ਬਣਾਉਣ, ਤੈਨਾਤ ਕਰਨ ਅਤੇ ਵਿਸਤਾਰ ਕਰਨ ਲਈ ਇੱਕ ਪ੍ਰਬੰਧਿਤ ਪਲੇਟਫਾਰਮ ਹੈ। ਇਹ ਪ੍ਰੌਂਪਟ ਏਜੰਟ, ਆਵਾਜ਼-ਆਧਾਰਿਤ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਅਤੇ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ Microsoft Foundry ਦੇ ਸਮਰਥਿਤ ਮਾਡਲ ਅਤੇ ਟੂਲ ਵਰਤੇ ਜਾਂਦੇ ਹਨ।

Foundry ਪਛਾਣ, ਵਿਸਤਾਰਯੋਗਤਾ ਅਤੇ ਨਿਗਰਾਨੀ ਦੀਆਂ ਸਹੂਲਤਾਂ ਦਿੰਦਾ ਹੈ। ਤੁਹਾਡੇ ਵੱਲੋਂ ਚੁਣੀ ਏਜੰਟ ਕਿਸਮ ਨਿਰਧਾਰਤ ਕਰਦੀ ਹੈ ਕਿ Foundry ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰੇਗਾ ਜਾਂ ਤੁਹਾਡਾ ਆਪਣਾ ਏਜੰਟ ਕੋਡ ਚਲਾਏਗਾ।

ਮੁੱਖ Python ਨੋਟਬੁੱਕ ਏਜੰਟ ਨੂੰ ਤੁਹਾਡੇ ਕਰਨਲ ਵਿੱਚ ਚਲਾਉਂਦੀ ਹੈ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦੇ Responses API ਨੂੰ ਬੇਨਤੀਆਂ ਭੇਜਦੀ ਹੈ। ਇਸ ਦੀ ਬਜਾਏ Foundry ਵਿੱਚ ਏਜੰਟ ਚਲਾਉਣ ਲਈ, ਇੱਕ ਪ੍ਰਬੰਧਿਤ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਣਾਓ ਜਾਂ ਆਪਣੇ ਫ੍ਰੇਮਵਰਕ ਕੋਡ ਨੂੰ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਜੋਂ ਤੈਨਾਤ ਕਰੋ।

### ਪ੍ਰਬੰਧਿਤ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਣਾਉਣਾ

ਇਸ ਤੋਂ ਵੱਖਰਾ `provider.as_agent()`, `project.agents.create_version()` ਤੁਹਾਡੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਵਰਜਨ ਵਾਲੀ ਪਰਿਭਾਸ਼ਾ ਸੰਭਾਲਦਾ ਹੈ। ਇਹ ਉਦਾਹਰਨ ਇਸ ਸੰਰਚਨਾ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ [ਕੋਰਸ ਸੈਟਅੱਪ](../00-course-setup/README.md)ਦੀ। ਇਹ ਇੱਕ ਮੀਨੂ ਸਹਾਇਕ ਨੂੰ ਇੱਕੋ ਗੱਲਬਾਤ ਵਿੱਚ ਦੋ ਸਵਾਲ ਪੁੱਛਦੀ ਹੈ, ਫਿਰ ਬਣਾਈ ਗਈ ਗੱਲਬਾਤ ਅਤੇ ਵਰਜਨ ਨੂੰ ਹਟਾ ਦਿੰਦੀ ਹੈ।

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

harness ਇੱਕ **ਨਵੇਂ ਪ੍ਰੌਂਪਟ ਏਜੰਟ**, ਲਈ ਵਿਕਲਪਿਕ ਰਨਟਾਈਮ ਹੈ, ਕੋਈ ਹੋਰ ਏਜੰਟ ਕਿਸਮ ਨਹੀਂ। ਚਲਾਓ [harness ਬਣਾਉਣ ਅਤੇ ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲਾ ਨਮੂਨਾ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ [ਕੋਰਸ ਸੈਟਅੱਪ](../00-course-setup/README.md)ਨੂੰ। ਇਹ ਪ੍ਰੋਜੈਕਟ ਐਂਡਪੌਇੰਟ ਅਤੇ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ `.env`, ਇੱਕ ਵਿਲੱਖਣ ਨਾਮ ਵਾਲਾ ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਬਣਾਉਂਦਾ ਹੈ, ਏਜੰਟ-ਸਕੋਪ ਵਾਲੇ Responses ਕਲਾਇੰਟ ਰਾਹੀਂ ਇਸਨੂੰ ਚਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਫਿਰ ਗੱਲਬਾਤ ਅਤੇ ਏਜੰਟ ਨੂੰ ਮਿਟਾ ਦਿੰਦਾ ਹੈ।

ਇਸ ਨਮੂਨੇ ਵਿੱਚ harness ਨੂੰ ਆਪਣੇ ਵੱਖਰੇ ਵਰਕਸਪੇਸ ਵਿੱਚ ਇੱਕ ਕਾਲਪਨਿਕ ਯਾਤਰਾ-ਸੂਚੀ ਬਣਾਉਣ ਅਤੇ ਪੜ੍ਹਨ ਲਈ ਕਿਹਾ ਜਾਂਦਾ ਹੈ। ਬਿਲਟ-ਇਨ ਵਰਕਸਪੇਸ ਟੂਲ ਮੂਲ ਰੂਪ ਵਿੱਚ ਚਾਲੂ ਹੁੰਦੇ ਹਨ, ਪਰ ਮਾਡਲ ਅਤੇ ਟੂਲਾਂ ਦੀ ਉਪਲਬਧਤਾ ਪ੍ਰੋਜੈਕਟ ਦੇ ਖੇਤਰ ਅਤੇ ਸੇਵਾ ਨੀਤੀ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ। ਪ੍ਰੋਜੈਕਟ ਲਈ ਲੋੜ ਹੈ **Foundry User**, ਅਤੇ ਮਾਡਲ ਨੂੰ harness ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲੇ ਖੇਤਰ ਵਿੱਚ ਤਰਕ ਅਤੇ ਟੂਲ ਕਾਲਿੰਗ ਦੀ ਸਮਰੱਥਾ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਪ੍ਰੀਵਿਊ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਬਦਲ ਸਕਦੀਆਂ ਹਨ, ਅਤੇ Microsoft ਉਤਪਾਦਨ ਲਈ Foundry harness ਪ੍ਰੀਵਿਊ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ ਕਰਦਾ। harness ਲਈ ਸਪਸ਼ਟ ਗੱਲਬਾਤ ਅਤੇ ਏਜੰਟ-ਸਕੋਪ ਵਾਲਾ ਐਂਡਪੌਇੰਟ ਲਾਜ਼ਮੀ ਹੈ; ਇਸ ਦੀ ਥਾਂ ਪ੍ਰੋਜੈਕਟ-ਪੱਧਰੀ Responses ਐਂਡਪੌਇੰਟ ਨਾ ਵਰਤੋ ਜਾਂ `previous_response_id`.

### ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਤੈਨਾਤ ਕਰੋ

ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਤੁਹਾਡੇ ਫ੍ਰੇਮਵਰਕ ਕੋਡ ਨੂੰ Foundry ਵਿੱਚ ਚਲਾਉਂਦਾ ਹੈ। ਉੱਪਰ ਦਿੱਤੀ ਪ੍ਰੌਂਪਟ-ਏਜੰਟ ਉਦਾਹਰਨ ਤੋਂ ਵੱਖਰਾ, ਇਸ ਤਰੀਕੇ ਵਿੱਚ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਨੂੰ ਪੈਕੇਜ ਕਰਕੇ ਤੈਨਾਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸ ਲਈ ਲੋੜ ਹੈ **Foundry Project Manager** ਭੂਮਿਕਾ, ਅਨੁਕੂਲ ਪ੍ਰੋਜੈਕਟ/ਮਾਡਲ ਅਤੇ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ, ਜਿਵੇਂ Application Insights। ਪਾਲਣਾ ਕਰੋ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ਅਤੇ ਇਸਦੇ [Microsoft Agent Framework Responses ਨਮੂਨੇ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ਨੂੰ, ਤਾਂ ਜੋ ਬਣਾਉਣ, ਤੈਨਾਤ ਕਰਨ, ਚਲਾਉਣ ਅਤੇ ਸਾਫ਼ ਕਰਨ ਦਾ ਨਵੀਨਤਮ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਵਰਕਫਲੋ ਮਿਲੇ।

ਮੌਜੂਦਾ [ਪਾਠ 14 ਦਾ LangGraph Responses ਹੋਸਟ](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਫ੍ਰੇਮਵਰਕ ਕੋਡ Responses ਪ੍ਰੋਟੋਕੋਲ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਕਿਵੇਂ ਸੇਵਾ ਦੇ ਸਕਦਾ ਹੈ; ਇਹ ਆਪਣੇ ਆਪ ਵਿੱਚ Foundry ਤੈਨਾਤੀ ਨਹੀਂ ਹੈ। ਵੇਖੋ [ਪਾਠ 16](../16-deploying-scalable-agents/README.md) ਉਤਪਾਦਨ ਤੈਨਾਤੀ ਦੇ ਤਰੀਕਿਆਂ ਲਈ।

### ਮੁੱਖ ਸੰਕਲਪ

- **ਏਜੰਟ ਵਰਜਨ**: Foundry ਵਿੱਚ ਸੰਭਾਲਿਆ ਮਾਡਲ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲ। ਏਜੰਟ ਨੂੰ ਨਾਮ ਨਾਲ ਦਰਸਾਉਣ 'ਤੇ ਸੇਵਾ ਹਰ ਵਾਰੀ ਉਸ ਪਰਿਭਾਸ਼ਾ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ।
- **ਗੱਲਬਾਤ**: ਸੇਵਾ-ਪੱਧਰ ਦਾ ਇਤਿਹਾਸ, ਜੋ ਦੋਵਾਂ ਕਾਲਾਂ ਵਿੱਚ ਸਾਂਝਾ ਹੁੰਦਾ ਹੈ। ਇਸਦੀ ID ਮੁੜ ਵਰਤਣ ਨਾਲ ਮੀਨੂ ਸਹਾਇਕ ਸਮਝ ਸਕਦਾ ਹੈ ਕਿ “ਇਹ” ਕਿਸ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੈ।
- **ਜਵਾਬ**: ਇੱਕ ਵਾਰੀ ਦੀ ਗੱਲਬਾਤ ਦਾ ਨਤੀਜਾ, ਜਿਸ ਵਿੱਚ ਟੈਕਸਟ ਅਤੇ ਟੂਲ ਕਾਲ ਸ਼ਾਮਲ ਹੋ ਸਕਦੇ ਹਨ। ਪੜ੍ਹੋ `output_text` ਟੈਕਸਟ ਜਵਾਬ ਲਈ।

ਵੇਖੋ [Microsoft Foundry ਪ੍ਰੌਂਪਟ-ਏਜੰਟ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ਸੇਵਾ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਅਤੇ ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਲਈ।

**ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ**: Microsoft Foundry Agent Service ਉਹਨਾਂ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਤਿਆਰ ਕੀਤੀ ਗਈ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ, ਵਿਸਤਾਰਯੋਗ ਅਤੇ ਲਚਕਦਾਰ AI ਏਜੰਟ ਤੈਨਾਤੀ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

## ਇਨ੍ਹਾਂ ਤਰੀਕਿਆਂ ਵਿੱਚ ਕੀ ਅੰਤਰ ਹੈ?
 
ਇਹ ਲੱਗ ਸਕਦਾ ਹੈ ਕਿ ਦੋਵਾਂ ਵਿੱਚ ਕੁਝ ਸਮਾਨਤਾ ਹੈ, ਪਰ ਡਿਜ਼ਾਈਨ, ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਉਦੇਸ਼ਿਤ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਦੇ ਸੰਦਰਭ ਵਿੱਚ ਕੁਝ ਮੁੱਖ ਅੰਤਰ ਹਨ:
 
- **Microsoft Agent Framework (MAF)**: AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਉਤਪਾਦਨ-ਤਿਆਰ SDK ਹੈ। ਇਹ ਟੂਲ ਕਾਲਿੰਗ, ਗੱਲਬਾਤ ਪ੍ਰਬੰਧਨ ਅਤੇ Azure ਪਛਾਣ ਏਕੀਕਰਨ ਵਾਲੇ ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਸਰਲ API ਦਿੰਦਾ ਹੈ।
- **Microsoft Foundry Agent Service**: Microsoft Foundry ਵਿੱਚ ਏਜੰਟਾਂ ਲਈ ਇੱਕ ਪਲੇਟਫਾਰਮ ਅਤੇ ਤੈਨਾਤੀ ਸੇਵਾ ਹੈ। ਇਹ Azure OpenAI, Azure AI Search, Bing Search ਅਤੇ ਕੋਡ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਵਰਗੀਆਂ ਸੇਵਾਵਾਂ ਨਾਲ ਬਿਲਟ-ਇਨ ਕਨੈਕਟੀਵਿਟੀ ਦਿੰਦੀ ਹੈ।
 
ਹਾਲੇ ਵੀ ਪੱਕਾ ਨਹੀਂ ਕਿ ਕਿਹੜਾ ਚੁਣਨਾ ਹੈ?

### ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ
 
ਆਓ ਕੁਝ ਆਮ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ 'ਤੇ ਗੱਲ ਕਰਕੇ ਤੁਹਾਡੀ ਮਦਦ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੀਏ:
 
> ਸਵਾਲ: ਮੈਂ ਉਤਪਾਦਨ ਲਈ AI ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾ ਰਿਹਾ ਹਾਂ ਅਤੇ ਜਲਦੀ ਸ਼ੁਰੂ ਕਰਨਾ ਚਾਹੁੰਦਾ ਹਾਂ
>

>ਜਵਾਬ: Microsoft Agent Framework ਇੱਕ ਵਧੀਆ ਚੋਣ ਹੈ। ਇਹ ਇਸ ਰਾਹੀਂ ਸਧਾਰਨ, Python-ਸ਼ੈਲੀ ਵਾਲਾ API ਦਿੰਦਾ ਹੈ `FoundryChatClient` ਜੋ ਤੁਹਾਨੂੰ ਕੋਡ ਦੀਆਂ ਕੁਝ ਹੀ ਲਾਈਨਾਂ ਵਿੱਚ ਟੂਲਾਂ ਅਤੇ ਹਦਾਇਤਾਂ ਵਾਲੇ ਏਜੰਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਦਿੰਦਾ ਹੈ।

>ਸਵਾਲ: ਮੈਨੂੰ Search ਅਤੇ ਕੋਡ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਵਰਗੇ Azure ਏਕੀਕਰਨਾਂ ਨਾਲ ਐਂਟਰਪ੍ਰਾਈਜ਼-ਪੱਧਰੀ ਤੈਨਾਤੀ ਦੀ ਲੋੜ ਹੈ
>
> ਉੱਤਰ: Microsoft Foundry Agent Service ਸਭ ਤੋਂ ਢੁੱਕਵਾਂ ਵਿਕਲਪ ਹੈ। ਇਹ ਇੱਕ ਪਲੇਟਫਾਰਮ ਸੇਵਾ ਹੈ ਜੋ ਕਈ ਮਾਡਲਾਂ, Azure AI Search, Bing Search ਅਤੇ Azure Functions ਲਈ ਬਿਲਟ-ਇਨ ਸਮਰੱਥਾਵਾਂ ਦਿੰਦੀ ਹੈ। ਇਹ Foundry Portal ਵਿੱਚ ਆਪਣੇ ਏਜੰਟ ਬਣਾਉਣਾ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਵੱਡੇ ਪੱਧਰ ’ਤੇ ਡਿਪਲੌਇ ਕਰਨਾ ਆਸਾਨ ਬਣਾਉਂਦੀ ਹੈ।
 
> ਸਵਾਲ: ਮੈਂ ਅਜੇ ਵੀ ਉਲਝਣ ਵਿੱਚ ਹਾਂ, ਬੱਸ ਮੈਨੂੰ ਇੱਕ ਵਿਕਲਪ ਦੱਸੋ
>
> ਉੱਤਰ: ਆਪਣੇ ਏਜੰਟ ਬਣਾਉਣ ਲਈ Microsoft Agent Framework ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ, ਫਿਰ ਜਦੋਂ ਉਨ੍ਹਾਂ ਨੂੰ ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ ਡਿਪਲੌਇ ਅਤੇ ਸਕੇਲ ਕਰਨ ਦੀ ਲੋੜ ਪਵੇ ਤਾਂ Microsoft Foundry Agent Service ਵਰਤੋ। ਇਸ ਤਰੀਕੇ ਨਾਲ ਤੁਸੀਂ ਆਪਣੇ ਏਜੰਟ ਦੇ ਤਰਕ ਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਦੁਹਰਾ ਕੇ ਸੁਧਾਰ ਸਕਦੇ ਹੋ ਅਤੇ ਨਾਲ ਹੀ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਸਪਸ਼ਟ ਰਾਹ ਰੱਖ ਸਕਦੇ ਹੋ।
 
ਆਓ ਮੁੱਖ ਫ਼ਰਕਾਂ ਦਾ ਸਾਰ ਇੱਕ ਸਾਰਣੀ ਵਿੱਚ ਵੇਖੀਏ:

| ਫਰੇਮਵਰਕ | ਧਿਆਨ-ਕੇਂਦਰ | ਮੁੱਖ ਧਾਰਨਾਵਾਂ | ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ਟੂਲ ਕਾਲਿੰਗ ਵਾਲਾ ਸੁਚਾਰੂ ਏਜੰਟ SDK | ਏਜੰਟ, ਟੂਲ, Azure Identity | AI ਏਜੰਟ ਬਣਾਉਣਾ, ਟੂਲ ਦੀ ਵਰਤੋਂ, ਬਹੁ-ਪੜਾਅ ਵਾਲੇ ਵਰਕਫਲੋ |
| Microsoft Foundry Agent Service | ਲਚਕੀਲੇ ਮਾਡਲ, ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸੁਰੱਖਿਆ, ਕੋਡ ਜਨਰੇਸ਼ਨ, ਟੂਲ ਕਾਲਿੰਗ | ਮੋਡਿਊਲੈਰਿਟੀ, ਸਹਿਯੋਗ, ਪ੍ਰਕਿਰਿਆ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ | ਸੁਰੱਖਿਅਤ, ਸਕੇਲੇਬਲ ਅਤੇ ਲਚਕੀਲੀ AI ਏਜੰਟ ਡਿਪਲੌਇਮੈਂਟ |

## ਇੱਕ ਨਜ਼ਰ ਵਿੱਚ Microsoft ਏਜੰਟ ਦੀਆਂ ਕਿਸਮਾਂ

Microsoft ਏਜੰਟਾਂ ਦਾ ਵਰਗੀਕਰਨ ਪਲੇਟਫਾਰਮ ਅਨੁਸਾਰ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕੋ ਸ਼ਬਦ ਵੱਖ-ਵੱਖ ਚੋਣਾਂ ਲਈ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਇਸ ਸਵਾਲ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ: **ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਰਨਟਾਈਮ ਦਾ ਮਾਲਕ ਕੌਣ ਹੈ — Microsoft ਜਾਂ ਤੁਸੀਂ?** ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਦਾ ਮਤਲਬ ਹੈ ਇਹ ਤੈਅ ਕਰਨਾ ਕਿ ਅੱਗੇ ਕੀ ਹੋਵੇਗਾ: ਮਾਡਲ ਨੂੰ ਕਾਲ ਕਰਨਾ, ਟੂਲ ਵਰਤਣਾ ਜਾਂ ਕੰਮ ਕਿਸੇ ਹੋਰ ਨੂੰ ਸੌਂਪਣਾ। ਰਨਟਾਈਮ ਉਹ ਵਾਤਾਵਰਣ ਹੈ ਜੋ ਇਹ ਕਦਮ ਪੂਰੇ ਕਰਦਾ ਹੈ।

ਇਸ ਸਵਾਲ ਨੂੰ ਪਾਠ 01 ਵਿੱਚ ਦਿੱਤੀਆਂ ਵਿਹਾਰ-ਆਧਾਰਿਤ ਏਜੰਟ ਕਿਸਮਾਂ ਤੋਂ ਵੱਖ ਰੱਖੋ। ਟੀਚਾ-ਆਧਾਰਿਤ ਯਾਤਰਾ ਸਹਾਇਕ ਕਈ ਵੱਖ-ਵੱਖ Microsoft ਪਲੇਟਫਾਰਮ ਵਰਤ ਸਕਦਾ ਹੈ। ਇੱਥੇ ਤੁਸੀਂ ਇਹ ਚੁਣ ਰਹੇ ਹੋ ਕਿ ਇਸਨੂੰ ਕਿਵੇਂ ਬਣਾਉਣਾ ਅਤੇ ਚਲਾਉਣਾ ਹੈ, ਇਸਦਾ ਟੀਚਾ ਨਹੀਂ ਬਦਲ ਰਹੇ। ਪਹਿਲਾਂ ਤੈਅ ਕਰੋ ਕਿ ਏਜੰਟ ਦੇ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਤੁਹਾਡੇ ਕਾਬੂ ਵਿੱਚ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਫਿਰ ਪਲੇਟਫਾਰਮ ਵਿਕਲਪਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।

### Microsoft 365 Copilot

ਜੇ ਤੁਹਾਡੇ ਵਰਤੋਂਕਾਰ Microsoft 365 Copilot ਵਿੱਚ ਕੰਮ ਕਰਦੇ ਹਨ, ਤਾਂ Copilot ਦੇ ਆਪਣੇ ਇੰਜਣ ਨੂੰ ਵਧਾਉਣ ਅਤੇ ਆਪਣੇ ਇੰਜਣ ਵਾਲੇ ਏਜੰਟ ਨੂੰ ਜੋੜਨ ਵਿਚਕਾਰ ਚੋਣ ਕਰੋ। ਦੋਵੇਂ ਤਰੀਕੇ ਏਜੰਟ ਨੂੰ ਉੱਥੇ ਲਿਆ ਸਕਦੇ ਹਨ ਜਿੱਥੇ ਲੋਕ ਕੰਮ ਕਰਦੇ ਹਨ; ਅਹਿਮ ਫ਼ਰਕ ਇਹ ਹੈ ਕਿ ਇਸਦੇ ਮਾਡਲਾਂ ਅਤੇ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਨੂੰ ਕੌਣ ਕਾਬੂ ਕਰਦਾ ਹੈ।

| ਕਿਸਮ | ਇਹ ਕੀ ਹੈ | ਇਸਨੂੰ ਕੌਣ ਚਲਾਉਂਦਾ ਹੈ | ਇਸ ਨਾਲ ਬਣਾਓ |
| --- | --- | --- | --- |
| ਘੋਸ਼ਣਾਤਮਕ ਏਜੰਟ | ਤੁਹਾਡੀਆਂ ਹਦਾਇਤਾਂ, ਗਿਆਨ ਅਤੇ ਕਾਰਵਾਈਆਂ ਨੂੰ Copilot ਦੇ ਆਰਕੈਸਟ੍ਰੇਟਰ ਅਤੇ ਮਾਡਲਾਂ ਵਿੱਚ ਜੋੜਦਾ ਹੈ। Microsoft 365 ਦੀਆਂ ਸੁਰੱਖਿਆ, ਪਾਲਣਾ ਅਤੇ Responsible AI ਲੋੜਾਂ ਲਾਗੂ ਹੁੰਦੀਆਂ ਹਨ। | Microsoft Microsoft 365 ਵਿੱਚ ਇੰਜਣ ਚਲਾਉਂਦਾ ਹੈ। ਏਜੰਟ ਹੋਸਟ ਕਰਨ ਦੀ ਵਾਧੂ ਲੋੜ ਨਹੀਂ। | Agent Builder ਜਾਂ Copilot Studio; ਸਮਰਥਿਤ ਪ੍ਰੋ-ਕੋਡ ਸਥਿਤੀਆਂ ਲਈ ਮੌਜੂਦਾ ਸਿਫ਼ਾਰਸ਼ Work IQ Dev Tools ਹੈ। |
| ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ | ਤੁਹਾਨੂੰ ਜਟਿਲ, ਖ਼ੁਦਮੁਖ਼ਤਿਆਰ ਜਾਂ ਏਜੰਟ-ਤੋਂ-ਏਜੰਟ ਸਥਿਤੀਆਂ ਲਈ ਮਾਡਲ, ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ, ਗਿਆਨ ਅਤੇ ਸਕਿੱਲ ਚੁਣਨ ਦਿੰਦਾ ਹੈ। | ਤੁਹਾਡਾ ਚੁਣਿਆ ਇੰਜਣ Copilot ਦੇ ਬਿਲਟ-ਇਨ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਤੋਂ ਬਾਹਰ ਚੱਲਦਾ ਹੈ। ਕਸਟਮ ਹੱਲਾਂ ਨੂੰ Microsoft 365 ਤੋਂ ਬਾਹਰ ਹੋਸਟ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ; Copilot Studio ਇੱਕ ਪ੍ਰਬੰਧਿਤ ਵਿਕਲਪ ਦਿੰਦਾ ਹੈ। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

ਸਿਰਫ਼ ਇਸ ਆਧਾਰ ’ਤੇ ਚੋਣ ਨਾ ਕਰੋ ਕਿ ਏਜੰਟ ਕਿਹੜੀ ਐਪ ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ। Teams ਜਾਂ Outlook ਦਾ ਅਨੁਭਵ ਹੋਣ ਦਾ ਇਹ ਮਤਲਬ ਆਪਣੇ ਆਪ ਨਹੀਂ ਕਿ ਇਹ ਘੋਸ਼ਣਾਤਮਕ ਏਜੰਟ ਹੈ। ਜੇ ਉਸ ਅਨੁਭਵ ਦੇ ਪਿੱਛੇ ਤੁਹਾਨੂੰ ਆਪਣੇ ਮਾਡਲ ਅਤੇ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦੇ ਹਨ, ਤਾਂ ਇਸ ਦੀ ਥਾਂ ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ ਬਾਰੇ ਸੋਚੋ। ਕਸਟਮ ਇੰਜਣ ਨਾਲ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਵੀ ਤੁਹਾਡੀ ਹੁੰਦੀ ਹੈ ਕਿ ਤੁਹਾਡਾ ਹੱਲ ਸੁਰੱਖਿਆ, ਪਾਲਣਾ ਅਤੇ Responsible AI ਦੀਆਂ ਲੋੜਾਂ ਪੂਰੀਆਂ ਕਰਦਾ ਹੈ।

### Microsoft Foundry Agent Service

Azure ਵਿੱਚ, Foundry Agent Service ਸੰਰਚਨਾ ਅਤੇ ਕੋਡ ਵਿਚਕਾਰ ਇਸੇ ਤਰ੍ਹਾਂ ਦੀ ਚੋਣ ਦਿੰਦੀ ਹੈ। ਜਦੋਂ ਹਦਾਇਤਾਂ, ਇੱਕ ਮਾਡਲ ਅਤੇ ਟੂਲ ਤੁਹਾਡੀ ਲੋੜ ਦੱਸਦੇ ਹੋਣ, ਤਾਂ prompt agent ਚੁਣੋ। ਜਦੋਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਫਰੇਮਵਰਕ ਅਤੇ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਦੇਣ ਦੀ ਲੋੜ ਹੋਵੇ, ਤਾਂ hosted agent ਚੁਣੋ।

| ਕਿਸਮ | ਇਹ ਕੀ ਹੈ | ਇਸਨੂੰ ਕੌਣ ਚਲਾਉਂਦਾ ਹੈ | ਇਸਨੂੰ ਉਦੋਂ ਚੁਣੋ ਜਦੋਂ |
| --- | --- | --- | --- |
| Prompt agent | ਮਾਡਲ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲਾਂ ਦੀ ਵਰਜਨਬੱਧ ਸੰਰਚਨਾ, ਜਿਸਨੂੰ Responses API ਰਾਹੀਂ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ। | Foundry ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਰਨਟਾਈਮ ਚਲਾਉਂਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਕੋਡ ਡਿਪਲੌਇ ਕੀਤੇ ਬਿਨਾਂ ਸਭ ਤੋਂ ਤੇਜ਼ ਰਾਹ ਚਾਹੀਦਾ ਹੋਵੇ। |
| Microsoft Copilot harness ਵਾਲਾ prompt agent (ਪ੍ਰੀਵਿਊ) | ਇਹੀ prompt-agent ਕਿਸਮ, ਜਿਸ ਵਿੱਚ ਵਿਕਲਪਕ ਪ੍ਰਬੰਧਿਤ harness ਰਨਟਾਈਮ ਹੈ। | Foundry harness ਅਤੇ ਇਸਦੇ ਅਲੱਗ ਵਰਕਸਪੇਸ ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਸਮਰਥਿਤ ਬਹੁ-ਪੜਾਅ ਫ਼ਾਈਲ, ਟੂਲ ਜਾਂ ਸਕਿੱਲ ਵਾਲਾ ਕੰਮ ਚਾਹੀਦਾ ਹੋਵੇ ਅਤੇ ਪ੍ਰੀਵਿਊ ਦੀਆਂ ਸੀਮਾਵਾਂ ਮਨਜ਼ੂਰ ਹੋਣ। |
| ਆਵਾਜ਼-ਆਧਾਰਿਤ prompt agent | Voice Live ਰਾਹੀਂ ਜੁੜਿਆ ਰੀਅਲ-ਟਾਈਮ ਵੌਇਸ ਏਜੰਟ। | Foundry ਵੌਇਸ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਵੌਇਸ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਹੋਸਟ ਕੀਤੇ ਬਿਨਾਂ ਬੋਲੇ ਗਏ ਸੰਵਾਦ ਚਾਹੀਦੇ ਹੋਣ। |
| Hosted agent | ਤੁਹਾਡਾ ਕੋਡ ਅਤੇ ਫਰੇਮਵਰਕ, ਜਿਵੇਂ Microsoft Agent Framework ਜਾਂ LangGraph, ਕੰਟੇਨਰ ਵਿੱਚ ਚੱਲਦਾ ਹੈ। | ਏਜੰਟ ਦਾ ਤਰਕ ਤੁਹਾਡੇ ਕਾਬੂ ਵਿੱਚ ਹੁੰਦਾ ਹੈ; Foundry ਐਂਡਪੌਇੰਟ, ਪਛਾਣ, ਸਕੇਲਿੰਗ ਅਤੇ ਨਿਗਰਾਨੀ ਦਿੰਦਾ ਹੈ। | ਤੁਹਾਨੂੰ ਆਪਣਾ ਫਰੇਮਵਰਕ, ਸਟੇਟ, ਮਿਡਲਵੇਅਰ ਜਾਂ ਬਹੁ-ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦਾ ਹੋਵੇ। ਕੋਰਸ ਦੇ Agent Framework ਕੋਡ ਲਈ ਇਹ ਡਿਪਲੌਇਮੈਂਟ ਰਾਹ ਹੈ। |

Foundry ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਸੇਵ ਕੀਤਾ ਏਜੰਟ ਲਾਜ਼ਮੀ ਨਹੀਂ। ਜੇ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਹਰ ਬੇਨਤੀ ’ਤੇ ਮਾਡਲ, ਹਦਾਇਤਾਂ ਅਤੇ ਟੂਲ ਦਿੰਦੀ ਹੈ, ਤਾਂ Responses API ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰੋ। ਇਸ ਵਿਕਲਪ ਨੂੰ ਸੇਵ ਕੀਤੇ prompt agent ਤੋਂ ਵੱਖ ਰੱਖੋ: ਏਜੰਟ ਦੀ ਪਰਿਭਾਸ਼ਾ ਵਰਜਨਬੱਧ Foundry agent ਸਰੋਤ ਦੀ ਥਾਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਹੁੰਦੀ ਹੈ।

> [!NOTE]
> Foundry declarative workflows (ਪ੍ਰੀਵਿਊ) 1 ਦਸੰਬਰ 2026 ਨੂੰ ਰਿਟਾਇਰ ਕਰ ਦਿੱਤੇ ਗਏ। ਇਸ ਦੀ ਥਾਂ Microsoft Agent Framework ਨਾਲ ਕੋਡ-ਆਧਾਰਿਤ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਵਰਤੋ। ਇਹ ਰਿਟਾਇਰਮੈਂਟ hosted agents ਵਿੱਚ ਕੋਡ-ਆਧਾਰਿਤ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਨਹੀਂ ਕਰਦੀ। ਵੇਖੋ [ਵਰਕਫਲੋ ਮਾਈਗ੍ਰੇਸ਼ਨ ਬਾਰੇ ਮਾਰਗਦਰਸ਼ਨ](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — ਇੱਕ ਰਨਟਾਈਮ, ਨਵੀਂ ਏਜੰਟ ਕਿਸਮ ਨਹੀਂ

Harness ਮਾਡਲ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦਾ ਇੰਜਣ ਹੈ ਜੋ ਏਜੰਟ ਲੂਪ ਚਲਾਉਂਦਾ ਹੈ। **Microsoft Copilot harness (ਪ੍ਰੀਵਿਊ)** ਰਨਟਾਈਮ ’ਤੇ ਅਗਲਾ ਕਦਮ ਤੈਅ ਕਰਦਾ ਹੈ, ਟੂਲ ਕਾਲ ਕਰਦਾ ਹੈ, ਸਕਿੱਲ ਲਾਗੂ ਕਰਦਾ ਹੈ, ਸੈਂਡਬੌਕਸ ਵਿੱਚ ਫ਼ਾਈਲਾਂ ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਕੰਮ ਸਬਏਜੰਟਾਂ ਨੂੰ ਸੌਂਪਦਾ ਹੈ। Microsoft ਉਹ ਲੂਪ ਅਤੇ ਸੈਂਡਬੌਕਸ ਚਲਾਉਂਦਾ ਹੈ; ਤੁਸੀਂ ਗਿਆਨ, ਸਕਿੱਲ ਅਤੇ ਟੂਲ ਦਿੰਦੇ ਹੋ।

**Foundry ਵਿੱਚ (ਪਬਲਿਕ ਪ੍ਰੀਵਿਊ)**, 28 ਅਕਤੂਬਰ 2026 ਨੂੰ ਐਲਾਨਿਆ ਗਿਆ, harness prompt agents ਲਈ ਇੱਕ ਵਿਕਲਪਕ ਰਨਟਾਈਮ ਹੈ। ਤੁਹਾਡਾ ਸਰੋਤ prompt agent ਹੀ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਤੁਸੀਂ ਇਸਨੂੰ ਹਾਲੇ ਵੀ Responses API ਰਾਹੀਂ ਚਲਾਉਂਦੇ ਹੋ। ਇਹ ਰਨਟਾਈਮ ਚੁਣਨ ਨਾਲ ਤੁਹਾਡਾ ਏਜੰਟ hosted agent ਨਹੀਂ ਬਣ ਜਾਂਦਾ।

ਇਹ ਬਿਲਟ-ਇਨ ਫ਼ਾਈਲ-ਸਿਸਟਮ, ਸ਼ੈੱਲ, ਵੈੱਬ-ਫੈਚ ਅਤੇ ਸਬਏਜੰਟ ਟੂਲ ਜੋੜਦਾ ਹੈ; ਨਾਲ ਹੀ ਸਮਰਥਿਤ MCP ਟੂਲ ਅਤੇ ਫੋਲਡਰਾਂ ਵਜੋਂ ਪੈਕੇਜ ਕੀਤੇ ਮੁੜ-ਵਰਤੋਂਯੋਗ ਸਕਿੱਲ ਵੀ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ `SKILL.md`। ਹਰ ਗੱਲਬਾਤ ਲਈ ਵੱਖਰਾ ਸੈਂਡਬੌਕਸ ਕੀਤਾ ਵਰਕਸਪੇਸ ਮਿਲਦਾ ਹੈ। ਇਸ ਵਿਚਾਰ ਨੂੰ ਇਸ ਨਾਲ ਜੋੜੋ [ਪਾਠ 12 ਵਿੱਚ ਸੰਦਰਭ ਇੰਜੀਨੀਅਰਿੰਗ](../12-context-engineering/README.md): ਸਕਿੱਲ ਏਜੰਟ ਨੂੰ ਆਪਣੇ ਕੰਮ ਲਈ ਮੁੜ-ਵਰਤੋਂਯੋਗ ਕਾਰਜ-ਵਿਧੀਆਂ ਅਤੇ ਸਹਾਇਕ ਸੰਦਰਭ ਦਿੰਦੇ ਹਨ।

**Copilot Studio ਵਿੱਚ (ਪ੍ਰੀਵਿਊ)**, harness ਮਿਆਰੀ harness ਦਾ ਵਿਕਲਪ ਹੈ। ਸਪਸ਼ਟ ਗੱਲਬਾਤੀ ਵਿਸ਼ੇ ਬਣਾਉਣ ਦੀ ਥਾਂ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਏਜੰਟ ਦਾ ਵਰਣਨ ਕਰੋ। ਸਕਿੱਲ prompt ਟੂਲਾਂ ਦੀ ਥਾਂ ਲੈਂਦੇ ਹਨ, hooks ਵਿਸ਼ਿਆਂ ਦੀ ਥਾਂ ਲੈਂਦੇ ਹਨ ਅਤੇ code interpreter ਬਿਲਟ-ਇਨ ਹੈ। ਮੈਮੋਰੀ (ਪ੍ਰੀਵਿਊ) ਪਿਛਲੀਆਂ ਗੱਲਬਾਤਾਂ ਤੋਂ ਸੰਦਰਭ ਜੋੜਦੀ ਹੈ; ਮੈਮੋਰੀ ਦੀਆਂ ਬੁਨਿਆਦੀ ਧਾਰਨਾਵਾਂ ਲਈ ਵੇਖੋ [ਪਾਠ 13](../13-agent-memory/README.md) । ਇਨ੍ਹਾਂ ਏਜੰਟਾਂ ਨੂੰ ਬਣਾਉਣ, ਜਾਂਚਣ, ਮੁਲਾਂਕਣ ਕਰਨ ਅਤੇ ਵਰਤਣ ਲਈ ਵਰਤੋਂ-ਆਧਾਰਿਤ ਬਿਲਿੰਗ ਰਾਹੀਂ Copilot Credits ਖ਼ਰਚ ਹੋ ਸਕਦੇ ਹਨ।

ਚੋਣ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੀਵਿਊ ਦੀਆਂ ਸੀਮਾਵਾਂ ਜਾਂਚੋ। Foundry ਵਿੱਚ ਏਜੰਟ ਬਣਾਉਂਦੇ ਸਮੇਂ ਹੀ harness ਚੁਣੋ; ਮੌਜੂਦਾ ਏਜੰਟ ’ਤੇ ਇਹ ਬਦਲਾਅ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ ਅਤੇ ਆਪਣਾ ਮਾਡਲ ਲਿਆਉਣਾ ਸਮਰਥਿਤ ਨਹੀਂ ਹੈ। Copilot Studio ਵਿੱਚ ਵੀ ਇਹ ਬਣਾਉਣ ਵੇਲੇ ਚੁਣਿਆ ਜਾਂਦਾ ਹੈ, ਪਰ ਮੌਜੂਦਾ ਦਸਤਾਵੇਜ਼ ਮਿਆਰੀ-harness ਏਜੰਟ ਤੋਂ harness-ਸੰਚਾਲਿਤ ਏਜੰਟ ਬਣਾਉਣ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ; ਵਾਪਸ ਤਬਦੀਲੀ ਸਮਰਥਿਤ ਨਹੀਂ। ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਦੋਵੇਂ ਪਲੇਟਫਾਰਮਾਂ ਵਿੱਚ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੇ ਵਿਕਲਪ ਇੱਕੋ ਜਿਹੇ ਹਨ। Microsoft ਪ੍ਰੋਡਕਸ਼ਨ ਵਰਕਲੋਡ ਲਈ Foundry harness ਪ੍ਰੀਵਿਊ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ ਕਰਦਾ।

### ਮੈਨੂੰ ਕਿਹੜਾ ਚੁਣਨਾ ਚਾਹੀਦਾ ਹੈ?

> ਸਵਾਲ: ਮੇਰਾ ਏਜੰਟ Teams ਜਾਂ Outlook ਵਿੱਚ ਹੈ ਅਤੇ ਮੈਂ ਚਾਹੁੰਦਾ ਹਾਂ ਕਿ Microsoft ਸਭ ਕੁਝ ਚਲਾਏ।
>
> ਉੱਤਰ: Microsoft 365 Copilot ਦਾ ਇੰਜਣ ਵਰਤਣ ਵਾਲਾ ਘੋਸ਼ਣਾਤਮਕ ਏਜੰਟ ਚੁਣੋ।

> ਸਵਾਲ: ਮੈਨੂੰ Azure ਵਿੱਚ ਸਭ ਤੋਂ ਤੇਜ਼, ਨਿਯਮਾਂ ਅਨੁਸਾਰ ਚੱਲਣ ਵਾਲਾ ਏਜੰਟ ਚਾਹੀਦਾ ਹੈ।
>
> ਉੱਤਰ: Foundry prompt agent ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।

> ਸਵਾਲ: ਮੇਰੇ prompt agent ਨੂੰ ਬਹੁ-ਪੜਾਅ ਫ਼ਾਈਲ, ਟੂਲ ਅਤੇ ਸਕਿੱਲ ਵਾਲਾ ਕੰਮ ਕਰਨਾ ਹੈ ਅਤੇ ਪ੍ਰੀਵਿਊ ਮਨਜ਼ੂਰ ਹੈ।
>
> ਉੱਤਰ: Microsoft Copilot harness ਵਾਲੇ prompt agent ਬਾਰੇ ਸੋਚੋ (ਪ੍ਰੀਵਿਊ).

> ਸਵਾਲ: ਮੈਨੂੰ ਆਪਣਾ ਫਰੇਮਵਰਕ, ਸਟੇਟ, ਮਿਡਲਵੇਅਰ ਜਾਂ ਬਹੁ-ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦਾ ਹੈ।
>
> ਉੱਤਰ: Foundry hosted agent ਚੁਣੋ।

> ਸਵਾਲ: ਮੈਨੂੰ ਆਪਣੇ ਮਾਡਲ ਅਤੇ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਚਾਹੀਦੇ ਹਨ, ਪਰ ਵਰਤੋਂਕਾਰ ਏਜੰਟ ਨੂੰ Microsoft 365 Copilot ਵਿੱਚ ਵਰਤਣਗੇ।
>
> ਉੱਤਰ: ਕਸਟਮ ਇੰਜਣ ਏਜੰਟ ਚੁਣੋ।

ਆਮ ਨਿਯਮ: **Microsoft ਨੂੰ ਦਿਮਾਗ ਚਲਾਉਣਾ ਹੈ? ਘੋਸ਼ਣਾਤਮਕ ਜਾਂ prompt agent। ਦਿਮਾਗ ਆਪਣੇ ਕਾਬੂ ਵਿੱਚ ਚਾਹੀਦਾ ਹੈ? ਕਸਟਮ ਇੰਜਣ ਜਾਂ hosted agent.** ਇੱਥੇ “ਦਿਮਾਗ” ਦਾ ਮਤਲਬ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਹੈ, ਸਿਰਫ਼ ਮਾਡਲ ਦੀ ਚੋਣ ਨਹੀਂ।

### ਗਿਆਨ-ਜਾਂਚ

**1. ਕੀ Microsoft Copilot harness ਇੱਕ ਨਵੀਂ ਏਜੰਟ ਕਿਸਮ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

ਨਹੀਂ। ਇਹ ਰਨਟਾਈਮ ਦੀ ਚੋਣ ਹੈ; Foundry prompt agent, prompt agent ਹੀ ਰਹਿੰਦਾ ਹੈ।
</details>

**2. ਕਿਹੜੀ Foundry ਏਜੰਟ ਕਿਸਮ Microsoft Agent Framework ਕੋਡ ਡਿਪਲੌਇ ਕਰਦੀ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

Hosted agent।
</details>

**3. ਕਿਹੜੀ Microsoft 365 ਏਜੰਟ ਕਿਸਮ Copilot ਦਾ ਆਪਣਾ ਆਰਕੈਸਟ੍ਰੇਟਰ ਵਰਤਦੀ ਹੈ?**

<details>
<summary>ਜਵਾਬ</summary>

ਘੋਸ਼ਣਾਤਮਕ ਏਜੰਟ।
</details>

## ਕੀ ਮੈਂ ਆਪਣੇ ਮੌਜੂਦਾ Azure ਇਕੋਸਿਸਟਮ ਟੂਲ ਸਿੱਧੇ ਜੋੜ ਸਕਦਾ ਹਾਂ, ਜਾਂ ਮੈਨੂੰ ਵੱਖਰੇ ਹੱਲਾਂ ਦੀ ਲੋੜ ਹੈ?

ਜਵਾਬ ਹਾਂ ਹੈ; ਤੁਸੀਂ ਆਪਣੇ ਮੌਜੂਦਾ Azure ਇਕੋਸਿਸਟਮ ਟੂਲ ਸਿੱਧੇ Microsoft Foundry Agent Service ਨਾਲ ਜੋੜ ਸਕਦੇ ਹੋ, ਖ਼ਾਸ ਕਰਕੇ ਕਿਉਂਕਿ ਇਸਨੂੰ ਹੋਰ Azure ਸੇਵਾਵਾਂ ਨਾਲ ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ। ਉਦਾਹਰਨ ਵਜੋਂ, ਤੁਸੀਂ Bing, Azure AI Search ਅਤੇ Azure Functions ਜੋੜ ਸਕਦੇ ਹੋ। Microsoft Foundry ਨਾਲ ਵੀ ਡੂੰਘਾ ਏਕੀਕਰਨ ਹੈ।

Microsoft Agent Framework ਵੀ Azure ਸੇਵਾਵਾਂ ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਹੁੰਦਾ ਹੈ `FoundryChatClient` ਅਤੇ Azure identity ਰਾਹੀਂ, ਜਿਸ ਨਾਲ ਤੁਸੀਂ ਆਪਣੇ ਏਜੰਟ ਟੂਲਾਂ ਤੋਂ ਸਿੱਧੇ Azure ਸੇਵਾਵਾਂ ਨੂੰ ਕਾਲ ਕਰ ਸਕਦੇ ਹੋ।

## ਨਮੂਨਾ ਕੋਡ

Foundry ਨੋਟਬੁੱਕ ਲਈ, ਪੂਰਾ ਕਰੋ [ਕੋਰਸ ਦੀ ਸੈਟਅੱਪ ਅਤੇ ਸਾਈਨ-ਇਨ ਜਾਂਚ](../00-course-setup/README.md#verify-your-setup)। ਵੱਖਰੀ Azure OpenAI ਨੋਟਬੁੱਕ ਸਿੱਧਾ ਮਾਡਲ ਨੂੰ ਕਾਲ ਕਰਦੀ ਹੈ; ਉੱਥੇ ਸਫਲਤਾਪੂਰਵਕ ਚੱਲਣ ਨਾਲ ਤੁਹਾਡੇ Foundry ਪ੍ਰੋਜੈਕਟ ਤੱਕ ਪਹੁੰਚ ਦੀ ਜਾਂਚ ਨਹੀਂ ਹੁੰਦੀ।

- ਪੋਰਟਲ ਅਭਿਆਸ: [Microsoft Foundry ਵਿੱਚ ਏਜੰਟ ਬਣਾਓ](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness ਨਾਲ Foundry prompt agent ਬਣਾਓ ਅਤੇ ਚਲਾਓ (ਪ੍ਰੀਵਿਊ)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Agent Framework hosted agent ਡਿਪਲੌਇ ਕਰੋ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI ਏਜੰਟ ਫਰੇਮਵਰਕਾਂ ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਜੁੜੋ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲਣ, ਦਫ਼ਤਰੀ ਘੰਟਿਆਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਅਤੇ AI ਏਜੰਟਾਂ ਬਾਰੇ ਆਪਣੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਲੈਣ ਲਈ।

## ਹਵਾਲੇ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework ਬਾਰੇ ਜਾਣਕਾਰੀ</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot ਦੇ ਘੋਸ਼ਣਾਤਮਕ ਅਤੇ ਕਸਟਮ ਇੰਜਣ ਏਜੰਟਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service ਬਾਰੇ ਜਾਣਕਾਰੀ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry ਵਿੱਚ Prompt agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Hosted agent ਡਿਪਲੌਇ ਕਰੋ</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent ਨਮੂਨਾ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Prompt agents ਨਾਲ Microsoft Copilot harness ਵਰਤੋ (ਪ੍ਰੀਵਿਊ)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry ਵਿੱਚ Microsoft Copilot harness ਬਾਰੇ ਐਲਾਨ (28 ਅਕਤੂਬਰ 2026)</a>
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