[![ਬਹੁ-ਏਜੰਟ ਡਿਜ਼ਾਈਨ](../../../translated_images/pa/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(ਇਸ ਪਾਠ ਦਾ ਵੀਡੀਓ ਦੇਖਣ ਲਈ ਉੱਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_
# AI ਏਜੰਟਾਂ ਵਿੱਚ ਮੈਟਾਕੋਗਨੀਸ਼ਨ

## ਜਾਣ-ਪਛਾਣ

ਇਹ [Python ਨੋਟਬੁੱਕ](./code_samples/09-python-agent-framework.ipynb) ਤੁਹਾਡੇ CLI ਸਾਈਨ-ਇਨ ਦੀ ਵਰਤੋਂ ਕਰਕੇ Foundry ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਚੱਲਦੀ ਹੈ। [ਕੋਰਸ ਸੈੱਟਅੱਪ](../00-course-setup/README.md#verify-your-setup)ਦੀ ਪਾਲਣਾ ਕਰੋ; ਹੇਠਾਂ ਇੱਕ ਵੱਖਰੀ ਉਦਾਹਰਨ ਵਿੱਚ ਦਿਖਾਈ API ਕੁੰਜੀ ਨੋਟਬੁੱਕ ਲਈ ਲੋੜੀਂਦੀ ਨਹੀਂ ਹੈ।

AI ਏਜੰਟਾਂ ਵਿੱਚ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਬਾਰੇ ਪਾਠ ਵਿੱਚ ਤੁਹਾਡਾ ਸਵਾਗਤ ਹੈ! ਇਹ ਅਧਿਆਇ ਉਨ੍ਹਾਂ ਸ਼ੁਰੂਆਤੀ ਸਿਖਿਆਰਥੀਆਂ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ ਜੋ ਇਹ ਜਾਣਨ ਲਈ ਉਤਸੁਕ ਹਨ ਕਿ AI ਏਜੰਟ ਆਪਣੀਆਂ ਸੋਚਣ ਦੀਆਂ ਪ੍ਰਕਿਰਿਆਵਾਂ ਬਾਰੇ ਕਿਵੇਂ ਸੋਚ ਸਕਦੇ ਹਨ। ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਮੁੱਖ ਧਾਰਨਾਵਾਂ ਸਮਝ ਲਵੋਗੇ ਅਤੇ AI ਏਜੰਟਾਂ ਦੇ ਡਿਜ਼ਾਈਨ ਵਿੱਚ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਲਾਗੂ ਕਰਨ ਲਈ ਵਿਹਾਰਕ ਉਦਾਹਰਨਾਂ ਨਾਲ ਲੈਸ ਹੋਵੋਗੇ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

1. ਏਜੰਟ ਪਰਿਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਤਰਕ-ਚੱਕਰਾਂ ਦੇ ਪ੍ਰਭਾਵਾਂ ਨੂੰ ਸਮਝਣਾ।
2. ਆਪਣੇ ਆਪ ਨੂੰ ਠੀਕ ਕਰਨ ਵਾਲੇ ਏਜੰਟਾਂ ਦੀ ਮਦਦ ਲਈ ਯੋਜਨਾ ਬਣਾਉਣ ਅਤੇ ਮੁਲਾਂਕਣ ਦੀਆਂ ਤਕਨੀਕਾਂ ਵਰਤਣਾ।
3. ਕਾਰਜ ਪੂਰੇ ਕਰਨ ਲਈ ਕੋਡ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਕਰ ਸਕਣ ਵਾਲੇ ਆਪਣੇ ਏਜੰਟ ਬਣਾਉਣਾ।

## ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਨਾਲ ਜਾਣ-ਪਛਾਣ

ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਉੱਚ-ਪੱਧਰੀ ਬੋਧਾਤਮਕ ਪ੍ਰਕਿਰਿਆਵਾਂ ਨੂੰ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਆਪਣੀ ਹੀ ਸੋਚ ਬਾਰੇ ਸੋਚਣਾ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ। AI ਏਜੰਟਾਂ ਲਈ, ਇਸਦਾ ਅਰਥ ਹੈ ਸਵੈ-ਜਾਗਰੂਕਤਾ ਅਤੇ ਪਿਛਲੇ ਤਜਰਬਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੇ ਕੰਮਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਢਾਲਣ ਦੇ ਯੋਗ ਹੋਣਾ। ਮੈਟਾਕੋਗਨੀਸ਼ਨ, ਜਾਂ “ਸੋਚ ਬਾਰੇ ਸੋਚਣਾ”, ਏਜੰਟ-ਆਧਾਰਿਤ AI ਪ੍ਰਣਾਲੀਆਂ ਦੇ ਵਿਕਾਸ ਵਿੱਚ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਧਾਰਨਾ ਹੈ। ਇਸ ਵਿੱਚ AI ਪ੍ਰਣਾਲੀਆਂ ਦਾ ਆਪਣੀਆਂ ਅੰਦਰੂਨੀ ਪ੍ਰਕਿਰਿਆਵਾਂ ਤੋਂ ਜਾਣੂ ਹੋਣਾ ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਆਪਣੇ ਵਿਹਾਰ ਦੀ ਨਿਗਰਾਨੀ, ਨਿਯਮਨ ਅਤੇ ਢਲਾਅ ਕਰਨਾ ਸ਼ਾਮਲ ਹੈ। ਬਿਲਕੁਲ ਉਸੇ ਤਰ੍ਹਾਂ ਜਿਵੇਂ ਅਸੀਂ ਮਾਹੌਲ ਨੂੰ ਸਮਝਣ ਜਾਂ ਕਿਸੇ ਸਮੱਸਿਆ ਨੂੰ ਦੇਖਣ ਵੇਲੇ ਕਰਦੇ ਹਾਂ। ਇਹ ਸਵੈ-ਜਾਗਰੂਕਤਾ AI ਪ੍ਰਣਾਲੀਆਂ ਨੂੰ ਬਿਹਤਰ ਫ਼ੈਸਲੇ ਕਰਨ, ਗਲਤੀਆਂ ਪਛਾਣਨ ਅਤੇ ਸਮੇਂ ਦੇ ਨਾਲ ਆਪਣੀ ਕਾਰਗੁਜ਼ਾਰੀ ਸੁਧਾਰਨ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੀ ਹੈ—ਇਸ ਤਰ੍ਹਾਂ ਮੁੜ ਟਿਊਰਿੰਗ ਟੈਸਟ ਅਤੇ ਇਸ ਬਹਿਸ ਨਾਲ ਜੁੜਦੀ ਹੈ ਕਿ ਕੀ AI ਕਬਜ਼ਾ ਕਰ ਲਵੇਗਾ।

ਏਜੰਟ-ਆਧਾਰਿਤ AI ਪ੍ਰਣਾਲੀਆਂ ਦੇ ਸੰਦਰਭ ਵਿੱਚ, ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਕਈ ਚੁਣੌਤੀਆਂ ਨਾਲ ਨਜਿੱਠਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ:
- ਪਾਰਦਰਸ਼ਤਾ: ਇਹ ਯਕੀਨੀ ਬਣਾਉਣਾ ਕਿ AI ਪ੍ਰਣਾਲੀਆਂ ਆਪਣੇ ਤਰਕ ਅਤੇ ਫ਼ੈਸਲਿਆਂ ਦੀ ਵਿਆਖਿਆ ਕਰ ਸਕਣ।
- ਤਰਕ: ਜਾਣਕਾਰੀ ਦਾ ਸੰਸ਼ਲੇਸ਼ਣ ਕਰਨ ਅਤੇ ਠੋਸ ਫ਼ੈਸਲੇ ਲੈਣ ਲਈ AI ਪ੍ਰਣਾਲੀਆਂ ਦੀ ਸਮਰੱਥਾ ਵਧਾਉਣਾ।
- ਅਨੁਕੂਲਨ: AI ਪ੍ਰਣਾਲੀਆਂ ਨੂੰ ਨਵੇਂ ਮਾਹੌਲ ਅਤੇ ਬਦਲਦੀਆਂ ਸਥਿਤੀਆਂ ਦੇ ਅਨੁਸਾਰ ਢਲਣ ਦੇਣਾ।
- ਧਾਰਣਾ: ਆਪਣੇ ਮਾਹੌਲ ਤੋਂ ਮਿਲੇ ਡਾਟੇ ਨੂੰ ਪਛਾਣਨ ਅਤੇ ਸਮਝਣ ਵਿੱਚ AI ਪ੍ਰਣਾਲੀਆਂ ਦੀ ਸ਼ੁੱਧਤਾ ਸੁਧਾਰਨਾ।

### ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਕੀ ਹੈ?

ਮੈਟਾਕੋਗਨੀਸ਼ਨ, ਜਾਂ “ਸੋਚ ਬਾਰੇ ਸੋਚਣਾ”, ਇੱਕ ਉੱਚ-ਪੱਧਰੀ ਬੋਧਾਤਮਕ ਪ੍ਰਕਿਰਿਆ ਹੈ ਜਿਸ ਵਿੱਚ ਆਪਣੀਆਂ ਬੋਧਾਤਮਕ ਪ੍ਰਕਿਰਿਆਵਾਂ ਬਾਰੇ ਸਵੈ-ਜਾਗਰੂਕਤਾ ਅਤੇ ਸਵੈ-ਨਿਯਮਨ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ। AI ਦੇ ਖੇਤਰ ਵਿੱਚ, ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਏਜੰਟਾਂ ਨੂੰ ਆਪਣੀਆਂ ਰਣਨੀਤੀਆਂ ਅਤੇ ਕਾਰਵਾਈਆਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਢਾਲਣ ਦੀ ਸਮਰੱਥਾ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਕਰਨ ਅਤੇ ਫ਼ੈਸਲੇ ਲੈਣ ਦੀ ਯੋਗਤਾ ਸੁਧਰਦੀ ਹੈ। ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਨੂੰ ਸਮਝ ਕੇ, ਤੁਸੀਂ ਅਜਿਹੇ AI ਏਜੰਟ ਡਿਜ਼ਾਈਨ ਕਰ ਸਕਦੇ ਹੋ ਜੋ ਨਾ ਸਿਰਫ਼ ਵਧੇਰੇ ਬੁੱਧੀਮਾਨ ਹੋਣ, ਸਗੋਂ ਹੋਰ ਅਨੁਕੂਲ ਅਤੇ ਕੁਸ਼ਲ ਵੀ ਹੋਣ। ਅਸਲ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਵਿੱਚ, ਤੁਸੀਂ AI ਨੂੰ ਆਪਣੇ ਹੀ ਤਰਕ ਬਾਰੇ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਤਰਕ ਕਰਦੇ ਵੇਖੋਗੇ।

ਉਦਾਹਰਨ: “ਮੈਂ ਸਸਤੀਆਂ ਉਡਾਣਾਂ ਨੂੰ ਤਰਜੀਹ ਦਿੱਤੀ ਕਿਉਂਕਿ… ਸ਼ਾਇਦ ਮੈਂ ਸਿੱਧੀਆਂ ਉਡਾਣਾਂ ਨੂੰ ਨਜ਼ਰਅੰਦਾਜ਼ ਕਰ ਰਿਹਾ ਹਾਂ, ਇਸ ਲਈ ਮੈਂ ਮੁੜ ਜਾਂਚ ਕਰਦਾ ਹਾਂ।”
ਇਸ ਗੱਲ ਦਾ ਹਿਸਾਬ ਰੱਖਣਾ ਕਿ ਉਸਨੇ ਕੋਈ ਖ਼ਾਸ ਰਸਤਾ ਕਿਵੇਂ ਜਾਂ ਕਿਉਂ ਚੁਣਿਆ।
- ਇਹ ਨੋਟ ਕਰਨਾ ਕਿ ਪਿਛਲੀ ਵਾਰ ਦੀਆਂ ਉਪਭੋਗਤਾ ਤਰਜੀਹਾਂ 'ਤੇ ਬਹੁਤ ਜ਼ਿਆਦਾ ਨਿਰਭਰ ਹੋਣ ਕਰਕੇ ਉਸ ਤੋਂ ਗਲਤੀਆਂ ਹੋਈਆਂ, ਇਸ ਲਈ ਉਹ ਸਿਰਫ਼ ਅੰਤਿਮ ਸਿਫ਼ਾਰਸ਼ ਹੀ ਨਹੀਂ, ਸਗੋਂ ਆਪਣੀ ਫ਼ੈਸਲਾ-ਲੈਣ ਦੀ ਰਣਨੀਤੀ ਵੀ ਬਦਲਦਾ ਹੈ।
- ਇਸ ਤਰ੍ਹਾਂ ਦੇ ਪੈਟਰਨਾਂ ਦੀ ਜਾਂਚ ਕਰਨਾ: “ਜਦੋਂ ਵੀ ਮੈਂ ਉਪਭੋਗਤਾ ਨੂੰ ‘ਬਹੁਤ ਭੀੜ’ ਕਹਿੰਦੇ ਸੁਣਦਾ ਹਾਂ, ਤਾਂ ਮੈਨੂੰ ਸਿਰਫ਼ ਕੁਝ ਆਕਰਸ਼ਣ ਹਟਾਉਣੇ ਹੀ ਨਹੀਂ ਚਾਹੀਦੇ, ਸਗੋਂ ਇਹ ਵੀ ਸੋਚਣਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਜੇ ਮੈਂ ਹਮੇਸ਼ਾ ਪ੍ਰਸਿੱਧੀ ਦੇ ਆਧਾਰ 'ਤੇ ਦਰਜਾਬੰਦੀ ਕਰਦਾ ਹਾਂ, ਤਾਂ ‘ਪ੍ਰਮੁੱਖ ਆਕਰਸ਼ਣ’ ਚੁਣਨ ਦਾ ਮੇਰਾ ਤਰੀਕਾ ਹੀ ਗਲਤ ਹੈ।”

### AI ਏਜੰਟਾਂ ਵਿੱਚ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਦੀ ਮਹੱਤਤਾ

ਕਈ ਕਾਰਨਾਂ ਕਰਕੇ AI ਏਜੰਟ ਡਿਜ਼ਾਈਨ ਵਿੱਚ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਦੀ ਅਹਿਮ ਭੂਮਿਕਾ ਹੈ:

![ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਦੀ ਮਹੱਤਤਾ](../../../translated_images/pa/importance-of-metacognition.b381afe9aae352f7.webp)

- ਸਵੈ-ਚਿੰਤਨ: ਏਜੰਟ ਆਪਣੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦਾ ਮੁਲਾਂਕਣ ਕਰ ਸਕਦੇ ਹਨ ਅਤੇ ਸੁਧਾਰ ਲਈ ਖੇਤਰ ਪਛਾਣ ਸਕਦੇ ਹਨ।
- ਅਨੁਕੂਲਤਾ: ਏਜੰਟ ਪਿਛਲੇ ਤਜਰਬਿਆਂ ਅਤੇ ਬਦਲਦੇ ਮਾਹੌਲ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੀਆਂ ਰਣਨੀਤੀਆਂ ਬਦਲ ਸਕਦੇ ਹਨ।
- ਗਲਤੀ-ਸੁਧਾਰ: ਏਜੰਟ ਖੁਦਮੁਖਤਿਆਰੀ ਨਾਲ ਗਲਤੀਆਂ ਲੱਭ ਅਤੇ ਠੀਕ ਕਰ ਸਕਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਨਤੀਜੇ ਹੋਰ ਸਟੀਕ ਹੁੰਦੇ ਹਨ।
- ਸਰੋਤ ਪ੍ਰਬੰਧਨ: ਏਜੰਟ ਆਪਣੇ ਕੰਮਾਂ ਦੀ ਯੋਜਨਾ ਬਣਾ ਕੇ ਅਤੇ ਉਨ੍ਹਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰਕੇ ਸਮੇਂ ਅਤੇ ਕੰਪਿਊਟਿੰਗ ਸ਼ਕਤੀ ਵਰਗੇ ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾ ਸਕਦੇ ਹਨ।

## AI ਏਜੰਟ ਦੇ ਹਿੱਸੇ

ਮੈਟਾਕੋਗਨੀਟਿਵ ਪ੍ਰਕਿਰਿਆਵਾਂ ਵਿੱਚ ਜਾਣ ਤੋਂ ਪਹਿਲਾਂ, AI ਏਜੰਟ ਦੇ ਬੁਨਿਆਦੀ ਹਿੱਸਿਆਂ ਨੂੰ ਸਮਝਣਾ ਜ਼ਰੂਰੀ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ AI ਏਜੰਟ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ:

- ਵਿਅਕਤੀਤਵ: ਏਜੰਟ ਦੀ ਸ਼ਖ਼ਸੀਅਤ ਅਤੇ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ, ਜੋ ਇਹ ਨਿਰਧਾਰਤ ਕਰਦੀਆਂ ਹਨ ਕਿ ਉਹ ਉਪਭੋਗਤਾਵਾਂ ਨਾਲ ਕਿਵੇਂ ਗੱਲਬਾਤ ਕਰਦਾ ਹੈ।
- ਟੂਲ: ਉਹ ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਫੰਕਸ਼ਨ ਜੋ ਏਜੰਟ ਕਰ ਸਕਦਾ ਹੈ।
- ਹੁਨਰ: ਏਜੰਟ ਕੋਲ ਮੌਜੂਦ ਗਿਆਨ ਅਤੇ ਮਾਹਰਤਾ।

ਇਹ ਹਿੱਸੇ ਮਿਲ ਕੇ ਇੱਕ “ਮਾਹਰਤਾ ਇਕਾਈ” ਬਣਾਉਂਦੇ ਹਨ ਜੋ ਖ਼ਾਸ ਕੰਮ ਕਰ ਸਕਦੀ ਹੈ।

**ਉਦਾਹਰਨ**:
ਇੱਕ ਯਾਤਰਾ ਏਜੰਟ ਬਾਰੇ ਸੋਚੋ—ਅਜਿਹੀ ਏਜੰਟ ਸੇਵਾ ਜੋ ਨਾ ਸਿਰਫ਼ ਤੁਹਾਡੀ ਛੁੱਟੀ ਦੀ ਯੋਜਨਾ ਬਣਾਉਂਦੀ ਹੈ, ਸਗੋਂ ਅਸਲ-ਸਮੇਂ ਦੇ ਡਾਟੇ ਅਤੇ ਗਾਹਕਾਂ ਦੇ ਪਿਛਲੇ ਯਾਤਰਾ ਤਜਰਬਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣਾ ਰਸਤਾ ਵੀ ਢਾਲਦੀ ਹੈ।

### ਉਦਾਹਰਨ: ਯਾਤਰਾ ਏਜੰਟ ਸੇਵਾ ਵਿੱਚ ਮੈਟਾਕੋਗਨੀਸ਼ਨ

ਕਲਪਨਾ ਕਰੋ ਕਿ ਤੁਸੀਂ AI-ਆਧਾਰਿਤ ਯਾਤਰਾ ਏਜੰਟ ਸੇਵਾ ਡਿਜ਼ਾਈਨ ਕਰ ਰਹੇ ਹੋ। ਇਹ ਏਜੰਟ, “Travel Agent”, ਉਪਭੋਗਤਾਵਾਂ ਨੂੰ ਆਪਣੀਆਂ ਛੁੱਟੀਆਂ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ। ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਸ਼ਾਮਲ ਕਰਨ ਲਈ, Travel Agent ਨੂੰ ਸਵੈ-ਜਾਗਰੂਕਤਾ ਅਤੇ ਪਿਛਲੇ ਤਜਰਬਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੇ ਕੰਮਾਂ ਦਾ ਮੁਲਾਂਕਣ ਅਤੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਤਬਦੀਲੀ ਕਰਨ ਦੀ ਲੋੜ ਹੈ। ਇੱਥੇ ਦੱਸਿਆ ਗਿਆ ਹੈ ਕਿ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਕਿਵੇਂ ਭੂਮਿਕਾ ਨਿਭਾ ਸਕਦਾ ਹੈ:

#### ਮੌਜੂਦਾ ਕੰਮ

ਮੌਜੂਦਾ ਕੰਮ ਉਪਭੋਗਤਾ ਨੂੰ ਪੈਰਿਸ ਦੀ ਯਾਤਰਾ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਨਾ ਹੈ।

#### ਕੰਮ ਪੂਰਾ ਕਰਨ ਦੇ ਕਦਮ

1. **ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਇਕੱਠੀਆਂ ਕਰੋ**: ਉਪਭੋਗਤਾ ਨੂੰ ਉਸ ਦੀਆਂ ਯਾਤਰਾ ਦੀਆਂ ਤਰੀਖਾਂ, ਬਜਟ ਅਤੇ ਦਿਲਚਸਪੀਆਂ ਬਾਰੇ ਪੁੱਛੋ (ਜਿਵੇਂ ਕਿ ਅਜਾਇਬ-ਘਰ, ਖਾਣਾ-ਪੀਣਾ, ਖਰੀਦਦਾਰੀ)ਅਤੇ ਕੋਈ ਖ਼ਾਸ ਲੋੜਾਂ।
2. **ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰੋ**: ਉਡਾਣਾਂ ਦੇ ਵਿਕਲਪ, ਰਿਹਾਇਸ਼ਾਂ, ਆਕਰਸ਼ਣ ਅਤੇ ਰੈਸਟੋਰੈਂਟ ਲੱਭੋ ਜੋ ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹੋਣ।
3. **ਸਿਫ਼ਾਰਸ਼ਾਂ ਤਿਆਰ ਕਰੋ**: ਉਡਾਣਾਂ ਦੇ ਵੇਰਵਿਆਂ, ਹੋਟਲ ਬੁਕਿੰਗਾਂ ਅਤੇ ਸੁਝਾਈਆਂ ਗਈਆਂ ਸਰਗਰਮੀਆਂ ਸਮੇਤ ਵਿਅਕਤੀਗਤ ਯਾਤਰਾ-ਯੋਜਨਾ ਦਿਓ।
4. **ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਬਦੀਲੀ ਕਰੋ**: ਉਪਭੋਗਤਾ ਤੋਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਬਾਰੇ ਫੀਡਬੈਕ ਮੰਗੋ ਅਤੇ ਲੋੜੀਂਦੀਆਂ ਤਬਦੀਲੀਆਂ ਕਰੋ।

#### ਲੋੜੀਂਦੇ ਸਰੋਤ

- ਉਡਾਣਾਂ ਅਤੇ ਹੋਟਲ ਬੁਕਿੰਗਾਂ ਦੇ ਡੇਟਾਬੇਸ ਤੱਕ ਪਹੁੰਚ।
- ਪੈਰਿਸ ਦੇ ਆਕਰਸ਼ਣਾਂ ਅਤੇ ਰੈਸਟੋਰੈਂਟਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ।
- ਪਿਛਲੀਆਂ ਗੱਲਬਾਤਾਂ ਤੋਂ ਉਪਭੋਗਤਾ ਫੀਡਬੈਕ ਡਾਟਾ।

#### ਤਜਰਬਾ ਅਤੇ ਸਵੈ-ਚਿੰਤਨ

Travel Agent ਆਪਣੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਅਤੇ ਪਿਛਲੇ ਤਜਰਬਿਆਂ ਤੋਂ ਸਿੱਖਣ ਲਈ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਵਰਤਦਾ ਹੈ। ਉਦਾਹਰਨ ਲਈ:

1. **ਉਪਭੋਗਤਾ ਫੀਡਬੈਕ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ**: Travel Agent ਇਹ ਪਤਾ ਕਰਨ ਲਈ ਉਪਭੋਗਤਾ ਫੀਡਬੈਕ ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ ਕਿ ਕਿਹੜੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਨੂੰ ਚੰਗਾ ਹੁੰਗਾਰਾ ਮਿਲਿਆ ਅਤੇ ਕਿਹੜੀਆਂ ਨੂੰ ਨਹੀਂ। ਉਹ ਇਸ ਅਨੁਸਾਰ ਆਪਣੀਆਂ ਭਵਿੱਖ ਦੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਢਾਲਦਾ ਹੈ।
2. **ਅਨੁਕੂਲਤਾ**: ਜੇ ਕਿਸੇ ਉਪਭੋਗਤਾ ਨੇ ਪਹਿਲਾਂ ਭੀੜ ਵਾਲੀਆਂ ਥਾਵਾਂ ਨਾ ਪਸੰਦ ਹੋਣ ਬਾਰੇ ਦੱਸਿਆ ਹੋਵੇ, ਤਾਂ Travel Agent ਭਵਿੱਖ ਵਿੱਚ ਰੁਝੇਵਿਆਂ ਵਾਲੇ ਸਮਿਆਂ ਦੌਰਾਨ ਪ੍ਰਸਿੱਧ ਸੈਰ-ਸਪਾਟਾ ਥਾਵਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਨ ਤੋਂ ਬਚੇਗਾ।
3. **ਗਲਤੀ-ਸੁਧਾਰ**: ਜੇ Travel Agent ਨੇ ਪਿਛਲੀ ਬੁਕਿੰਗ ਵਿੱਚ ਕੋਈ ਗਲਤੀ ਕੀਤੀ ਹੋਵੇ, ਜਿਵੇਂ ਕਿ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬੁੱਕ ਹੋ ਚੁੱਕੇ ਹੋਟਲ ਦਾ ਸੁਝਾਅ ਦੇਣਾ, ਤਾਂ ਉਹ ਸਿਫ਼ਾਰਸ਼ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਪਲਬਧਤਾ ਹੋਰ ਧਿਆਨ ਨਾਲ ਜਾਂਚਣਾ ਸਿੱਖਦਾ ਹੈ।

#### ਵਿਹਾਰਕ ਡਿਵੈਲਪਰ ਉਦਾਹਰਨ

ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਸ਼ਾਮਲ ਕਰਨ ਵੇਲੇ Travel Agent ਦਾ ਕੋਡ ਕਿਹੋ ਜਿਹਾ ਹੋ ਸਕਦਾ ਹੈ, ਇਸਦੀ ਇੱਕ ਸਰਲ ਉਦਾਹਰਨ ਇੱਥੇ ਦਿੱਤੀ ਗਈ ਹੈ:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹੈ

- **ਸਵੈ-ਚਿੰਤਨ**: ਏਜੰਟ ਆਪਣੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰ ਸਕਦੇ ਹਨ ਅਤੇ ਸੁਧਾਰ ਲਈ ਖੇਤਰ ਪਛਾਣ ਸਕਦੇ ਹਨ।
- **ਅਨੁਕੂਲਤਾ**: ਏਜੰਟ ਫੀਡਬੈਕ ਅਤੇ ਬਦਲਦੀਆਂ ਸਥਿਤੀਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਰਣਨੀਤੀਆਂ ਬਦਲ ਸਕਦੇ ਹਨ।
- **ਗਲਤੀ-ਸੁਧਾਰ**: ਏਜੰਟ ਖੁਦਮੁਖਤਿਆਰੀ ਨਾਲ ਗਲਤੀਆਂ ਲੱਭ ਅਤੇ ਠੀਕ ਕਰ ਸਕਦੇ ਹਨ।
- **ਸਰੋਤ ਪ੍ਰਬੰਧਨ**: ਏਜੰਟ ਸਮੇਂ ਅਤੇ ਕੰਪਿਊਟਿੰਗ ਸ਼ਕਤੀ ਵਰਗੇ ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾ ਸਕਦੇ ਹਨ।

ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਸ਼ਾਮਲ ਕਰਕੇ, Travel Agent ਹੋਰ ਵਿਅਕਤੀਗਤ ਅਤੇ ਸਟੀਕ ਯਾਤਰਾ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦੇ ਸਕਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਉਪਭੋਗਤਾ ਦਾ ਸਮੁੱਚਾ ਤਜਰਬਾ ਬਿਹਤਰ ਹੁੰਦਾ ਹੈ।

---

## 2. ਏਜੰਟਾਂ ਵਿੱਚ ਯੋਜਨਾ ਬਣਾਉਣਾ

ਯੋਜਨਾ ਬਣਾਉਣਾ AI ਏਜੰਟ ਦੇ ਵਿਹਾਰ ਦਾ ਅਹਿਮ ਹਿੱਸਾ ਹੈ। ਇਸ ਵਿੱਚ ਟੀਚਾ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਲੋੜੀਂਦੇ ਕਦਮਾਂ ਦੀ ਰੂਪਰੇਖਾ ਬਣਾਉਣਾ ਅਤੇ ਮੌਜੂਦਾ ਸਥਿਤੀ, ਸਰੋਤਾਂ ਅਤੇ ਸੰਭਾਵੀ ਰੁਕਾਵਟਾਂ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਣਾ ਸ਼ਾਮਲ ਹੈ।

### ਯੋਜਨਾ ਬਣਾਉਣ ਦੇ ਤੱਤ

- **ਮੌਜੂਦਾ ਕੰਮ**: ਕੰਮ ਨੂੰ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ।
- **ਕੰਮ ਪੂਰਾ ਕਰਨ ਦੇ ਕਦਮ**: ਕੰਮ ਨੂੰ ਸੰਭਾਲਣਯੋਗ ਕਦਮਾਂ ਵਿੱਚ ਵੰਡੋ।
- **ਲੋੜੀਂਦੇ ਸਰੋਤ**: ਲੋੜੀਂਦੇ ਸਰੋਤ ਪਛਾਣੋ।
- **ਤਜਰਬਾ**: ਯੋਜਨਾ ਬਣਾਉਣ ਲਈ ਪਿਛਲੇ ਤਜਰਬਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।

**ਉਦਾਹਰਨ**:
ਇੱਥੇ ਉਹ ਕਦਮ ਦਿੱਤੇ ਗਏ ਹਨ ਜੋ Travel Agent ਨੂੰ ਉਪਭੋਗਤਾ ਦੀ ਯਾਤਰਾ ਦੀ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਯੋਜਨਾ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਲਈ ਚੁੱਕਣੇ ਚਾਹੀਦੇ ਹਨ:

### Travel Agent ਲਈ ਕਦਮ

1. **ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਇਕੱਠੀਆਂ ਕਰੋ**
   - ਉਪਭੋਗਤਾ ਤੋਂ ਉਸ ਦੀਆਂ ਯਾਤਰਾ ਦੀਆਂ ਤਰੀਖਾਂ, ਬਜਟ, ਦਿਲਚਸਪੀਆਂ ਅਤੇ ਕਿਸੇ ਖ਼ਾਸ ਲੋੜ ਬਾਰੇ ਵੇਰਵੇ ਪੁੱਛੋ।
   - ਉਦਾਹਰਨਾਂ: “ਤੁਸੀਂ ਕਦੋਂ ਯਾਤਰਾ ਕਰਨ ਦੀ ਯੋਜਨਾ ਬਣਾ ਰਹੇ ਹੋ?” “ਤੁਹਾਡਾ ਬਜਟ ਕਿੰਨਾ ਹੈ?” “ਛੁੱਟੀਆਂ ਦੌਰਾਨ ਤੁਸੀਂ ਕਿਹੜੀਆਂ ਸਰਗਰਮੀਆਂ ਪਸੰਦ ਕਰਦੇ ਹੋ?”

2. **ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰੋ**
   - ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਢੁੱਕਵੇਂ ਯਾਤਰਾ ਵਿਕਲਪ ਲੱਭੋ।
   - **ਉਡਾਣਾਂ**: ਉਪਭੋਗਤਾ ਦੇ ਬਜਟ ਅਤੇ ਪਸੰਦੀਦਾ ਯਾਤਰਾ ਤਰੀਖਾਂ ਅੰਦਰ ਉਪਲਬਧ ਉਡਾਣਾਂ ਲੱਭੋ।
   - **ਰਿਹਾਇਸ਼ਾਂ**: ਅਜਿਹੇ ਹੋਟਲ ਜਾਂ ਕਿਰਾਏ ਦੀਆਂ ਰਿਹਾਇਸ਼ਾਂ ਲੱਭੋ ਜੋ ਥਾਂ, ਕੀਮਤ ਅਤੇ ਸਹੂਲਤਾਂ ਬਾਰੇ ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੀਆਂ ਹੋਣ।
   - **ਆਕਰਸ਼ਣ ਅਤੇ ਰੈਸਟੋਰੈਂਟ**: ਪ੍ਰਸਿੱਧ ਆਕਰਸ਼ਣ, ਸਰਗਰਮੀਆਂ ਅਤੇ ਖਾਣ-ਪੀਣ ਦੇ ਵਿਕਲਪ ਪਛਾਣੋ ਜੋ ਉਪਭੋਗਤਾ ਦੀਆਂ ਦਿਲਚਸਪੀਆਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹੋਣ।

3. **ਸਿਫ਼ਾਰਸ਼ਾਂ ਤਿਆਰ ਕਰੋ**
   - ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਣਕਾਰੀ ਨੂੰ ਇੱਕ ਵਿਅਕਤੀਗਤ ਯਾਤਰਾ-ਯੋਜਨਾ ਵਿੱਚ ਇਕੱਠਾ ਕਰੋ।
   - ਉਡਾਣਾਂ ਦੇ ਵਿਕਲਪਾਂ, ਹੋਟਲ ਬੁਕਿੰਗਾਂ ਅਤੇ ਸੁਝਾਈਆਂ ਗਈਆਂ ਸਰਗਰਮੀਆਂ ਦੇ ਵੇਰਵੇ ਦਿਓ ਅਤੇ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਸਿਫ਼ਾਰਸ਼ਾਂ ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਅਨੁਸਾਰ ਹੋਣ।

4. **ਉਪਭੋਗਤਾ ਨੂੰ ਯਾਤਰਾ-ਯੋਜਨਾ ਦਿਖਾਓ**
   - ਉਪਭੋਗਤਾ ਦੀ ਸਮੀਖਿਆ ਲਈ ਪ੍ਰਸਤਾਵਿਤ ਯਾਤਰਾ-ਯੋਜਨਾ ਸਾਂਝੀ ਕਰੋ।
   - ਉਦਾਹਰਨ: “ਪੈਰਿਸ ਦੀ ਤੁਹਾਡੀ ਯਾਤਰਾ ਲਈ ਇਹ ਸੁਝਾਈ ਗਈ ਯੋਜਨਾ ਹੈ। ਇਸ ਵਿੱਚ ਉਡਾਣਾਂ ਦੇ ਵੇਰਵੇ, ਹੋਟਲ ਬੁਕਿੰਗਾਂ ਅਤੇ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀਆਂ ਸਰਗਰਮੀਆਂ ਤੇ ਰੈਸਟੋਰੈਂਟਾਂ ਦੀ ਸੂਚੀ ਸ਼ਾਮਲ ਹੈ। ਮੈਨੂੰ ਦੱਸੋ ਕਿ ਤੁਹਾਡਾ ਕੀ ਵਿਚਾਰ ਹੈ!"

5. **ਫੀਡਬੈਕ ਇਕੱਠਾ ਕਰੋ**
   - ਉਪਭੋਗਤਾ ਤੋਂ ਪ੍ਰਸਤਾਵਿਤ ਯਾਤਰਾ-ਯੋਜਨਾ ਬਾਰੇ ਫੀਡਬੈਕ ਮੰਗੋ।
   - ਉਦਾਹਰਨਾਂ: “ਕੀ ਤੁਹਾਨੂੰ ਉਡਾਣਾਂ ਦੇ ਵਿਕਲਪ ਪਸੰਦ ਹਨ?” “ਕੀ ਹੋਟਲ ਤੁਹਾਡੀਆਂ ਲੋੜਾਂ ਲਈ ਢੁੱਕਵਾਂ ਹੈ?” “ਕੀ ਕੋਈ ਸਰਗਰਮੀ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ ਸ਼ਾਮਲ ਜਾਂ ਹਟਾਉਣਾ ਚਾਹੋਗੇ?”

6. **ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਬਦੀਲੀ ਕਰੋ**
   - ਉਪਭੋਗਤਾ ਦੇ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਯਾਤਰਾ-ਯੋਜਨਾ ਵਿੱਚ ਸੋਧ ਕਰੋ।
   - ਉਡਾਣਾਂ, ਰਿਹਾਇਸ਼ਾਂ ਅਤੇ ਸਰਗਰਮੀਆਂ ਦੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਵਿੱਚ ਲੋੜੀਂਦੀਆਂ ਤਬਦੀਲੀਆਂ ਕਰੋ ਤਾਂ ਜੋ ਉਹ ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਨਾਲ ਹੋਰ ਚੰਗੀ ਤਰ੍ਹਾਂ ਮੇਲ ਖਾਣ।

7. **ਅੰਤਿਮ ਪੁਸ਼ਟੀ**
   - ਅੰਤਿਮ ਪੁਸ਼ਟੀ ਲਈ ਉਪਭੋਗਤਾ ਨੂੰ ਸੋਧੀ ਹੋਈ ਯਾਤਰਾ-ਯੋਜਨਾ ਦਿਖਾਓ।
   - ਉਦਾਹਰਨ: “ਮੈਂ ਤੁਹਾਡੇ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਬਦੀਲੀਆਂ ਕਰ ਦਿੱਤੀਆਂ ਹਨ। ਇਹ ਅੱਪਡੇਟ ਕੀਤੀ ਯਾਤਰਾ-ਯੋਜਨਾ ਹੈ। ਕੀ ਸਭ ਕੁਝ ਤੁਹਾਨੂੰ ਠੀਕ ਲੱਗਦਾ ਹੈ?”

8. **ਰਿਜ਼ਰਵੇਸ਼ਨ ਬੁੱਕ ਅਤੇ ਪੱਕੇ ਕਰੋ**
   - ਉਪਭੋਗਤਾ ਵੱਲੋਂ ਯਾਤਰਾ-ਯੋਜਨਾ ਮਨਜ਼ੂਰ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਉਡਾਣਾਂ, ਰਿਹਾਇਸ਼ਾਂ ਅਤੇ ਪਹਿਲਾਂ ਤੋਂ ਯੋਜਨਾਬੱਧ ਸਰਗਰਮੀਆਂ ਦੀ ਬੁਕਿੰਗ ਕਰੋ।
   - ਉਪਭੋਗਤਾ ਨੂੰ ਪੁਸ਼ਟੀ ਦੇ ਵੇਰਵੇ ਭੇਜੋ।

9. **ਲਗਾਤਾਰ ਸਹਾਇਤਾ ਦਿਓ**
   - ਯਾਤਰਾ ਤੋਂ ਪਹਿਲਾਂ ਅਤੇ ਯਾਤਰਾ ਦੌਰਾਨ ਕਿਸੇ ਵੀ ਤਬਦੀਲੀ ਜਾਂ ਵਾਧੂ ਬੇਨਤੀ ਲਈ ਉਪਭੋਗਤਾ ਦੀ ਮਦਦ ਵਾਸਤੇ ਉਪਲਬਧ ਰਹੋ।
   - ਉਦਾਹਰਨ: “ਜੇ ਤੁਹਾਨੂੰ ਆਪਣੀ ਯਾਤਰਾ ਦੌਰਾਨ ਹੋਰ ਕਿਸੇ ਮਦਦ ਦੀ ਲੋੜ ਪਵੇ, ਤਾਂ ਕਿਸੇ ਵੀ ਵੇਲੇ ਮੈਨੂੰ ਬੇਝਿਜਕ ਸੰਪਰਕ ਕਰੋ!"

### ਗੱਲਬਾਤ ਦੀ ਉਦਾਹਰਨ

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. ਸੁਧਾਰਾਤਮਕ RAG ਸਿਸਟਮ

ਪਹਿਲਾਂ, ਆਓ RAG Tool ਅਤੇ ਪਹਿਲਾਂ ਤੋਂ ਸੰਦਰਭ ਲੋਡ ਕਰਨ ਦੇ ਫ਼ਰਕ ਨੂੰ ਸਮਝਣ ਨਾਲ ਸ਼ੁਰੂ ਕਰੀਏ

![RAG ਬਨਾਮ ਸੰਦਰਭ ਲੋਡ ਕਰਨਾ](../../../translated_images/pa/rag-vs-context.9eae588520c00921.webp)

### ਪ੍ਰਾਪਤੀ-ਵਧਾਈ ਪਾਠ-ਉਤਪੱਤੀ (RAG)

RAG, ਪ੍ਰਾਪਤੀ ਪ੍ਰਣਾਲੀ ਨੂੰ ਪਾਠ-ਉਤਪੱਤੀ ਮਾਡਲ ਨਾਲ ਜੋੜਦਾ ਹੈ। ਜਦੋਂ ਕੋਈ ਸਵਾਲ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਪ੍ਰਾਪਤੀ ਪ੍ਰਣਾਲੀ ਕਿਸੇ ਬਾਹਰੀ ਸਰੋਤ ਤੋਂ ਸੰਬੰਧਿਤ ਦਸਤਾਵੇਜ਼ ਜਾਂ ਡਾਟਾ ਲਿਆਉਂਦੀ ਹੈ ਅਤੇ ਇਸ ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਣਕਾਰੀ ਦੀ ਵਰਤੋਂ ਪਾਠ-ਉਤਪੱਤੀ ਮਾਡਲ ਦੇ ਇਨਪੁੱਟ ਨੂੰ ਵਧਾਉਣ ਲਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਇਸ ਨਾਲ ਮਾਡਲ ਹੋਰ ਸਟੀਕ ਅਤੇ ਸੰਦਰਭ ਅਨੁਸਾਰ ਢੁੱਕਵੇਂ ਜਵਾਬ ਤਿਆਰ ਕਰ ਸਕਦਾ ਹੈ।

RAG ਸਿਸਟਮ ਵਿੱਚ, ਏਜੰਟ ਗਿਆਨ-ਅਧਾਰ ਤੋਂ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ ਅਤੇ ਉਸਦੀ ਵਰਤੋਂ ਢੁੱਕਵੇਂ ਜਵਾਬ ਜਾਂ ਕਾਰਵਾਈਆਂ ਤਿਆਰ ਕਰਨ ਲਈ ਕਰਦਾ ਹੈ।

### ਸੁਧਾਰਾਤਮਕ RAG ਪਹੁੰਚ

ਸੁਧਾਰਾਤਮਕ RAG ਪਹੁੰਚ ਗਲਤੀਆਂ ਠੀਕ ਕਰਨ ਅਤੇ AI ਏਜੰਟਾਂ ਦੀ ਸ਼ੁੱਧਤਾ ਸੁਧਾਰਨ ਲਈ RAG ਤਕਨੀਕਾਂ ਦੀ ਵਰਤੋਂ 'ਤੇ ਧਿਆਨ ਦਿੰਦੀ ਹੈ। ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ:

1. **ਪ੍ਰੌਮਪਟਿੰਗ ਤਕਨੀਕ**: ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਏਜੰਟ ਨੂੰ ਦਿਸ਼ਾ ਦੇਣ ਵਾਸਤੇ ਖ਼ਾਸ ਪ੍ਰੌਮਪਟਾਂ ਦੀ ਵਰਤੋਂ।
2. **ਟੂਲ**: ਅਜਿਹੇ ਐਲਗੋਰਿਦਮ ਅਤੇ ਤਰੀਕੇ ਲਾਗੂ ਕਰਨਾ ਜੋ ਏਜੰਟ ਨੂੰ ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਣਕਾਰੀ ਦੀ ਸਾਰਥਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਅਤੇ ਸਟੀਕ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਣ।
3. **ਮੁਲਾਂਕਣ**: ਏਜੰਟ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦਾ ਲਗਾਤਾਰ ਮੁਲਾਂਕਣ ਕਰਨਾ ਅਤੇ ਸ਼ੁੱਧਤਾ ਤੇ ਕੁਸ਼ਲਤਾ ਸੁਧਾਰਨ ਲਈ ਤਬਦੀਲੀਆਂ ਕਰਨਾ।

#### ਉਦਾਹਰਨ: ਖੋਜ ਏਜੰਟ ਵਿੱਚ ਸੁਧਾਰਾਤਮਕ RAG

ਇੱਕ ਅਜਿਹੇ ਖੋਜ ਏਜੰਟ ਬਾਰੇ ਸੋਚੋ ਜੋ ਉਪਭੋਗਤਾ ਦੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਲਈ ਵੈੱਬ ਤੋਂ ਜਾਣਕਾਰੀ ਲਿਆਉਂਦਾ ਹੈ। ਸੁਧਾਰਾਤਮਕ RAG ਪਹੁੰਚ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋ ਸਕਦਾ ਹੈ:

1. **ਪ੍ਰੌਮਪਟਿੰਗ ਤਕਨੀਕ**: ਉਪਭੋਗਤਾ ਦੇ ਇਨਪੁੱਟ ਦੇ ਆਧਾਰ 'ਤੇ ਖੋਜ ਪੁੱਛਗਿੱਛਾਂ ਬਣਾਉਣਾ।
2. **ਟੂਲ**: ਖੋਜ ਨਤੀਜਿਆਂ ਨੂੰ ਦਰਜਾਬੰਦੀ ਦੇਣ ਅਤੇ ਛਾਂਟਣ ਲਈ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਪ੍ਰੋਸੈਸਿੰਗ ਅਤੇ ਮਸ਼ੀਨ ਲਰਨਿੰਗ ਐਲਗੋਰਿਦਮ ਵਰਤਣਾ।
3. **ਮੁਲਾਂਕਣ**: ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਣਕਾਰੀ ਵਿੱਚ ਅਸ਼ੁੱਧੀਆਂ ਪਛਾਣਨ ਅਤੇ ਠੀਕ ਕਰਨ ਲਈ ਉਪਭੋਗਤਾ ਫੀਡਬੈਕ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਨਾ।

### Travel Agent ਵਿੱਚ ਸੁਧਾਰਾਤਮਕ RAG

ਸੁਧਾਰਾਤਮਕ RAG (ਪ੍ਰਾਪਤੀ-ਵਧਾਈ ਪਾਠ-ਉਤਪੱਤੀ) ਅਸ਼ੁੱਧੀਆਂ ਠੀਕ ਕਰਦੇ ਹੋਏ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਤਿਆਰ ਕਰਨ ਦੀ AI ਦੀ ਸਮਰੱਥਾ ਨੂੰ ਵਧਾਉਂਦੀ ਹੈ। ਆਓ ਵੇਖੀਏ ਕਿ Travel Agent ਹੋਰ ਸਟੀਕ ਅਤੇ ਢੁੱਕਵੀਆਂ ਯਾਤਰਾ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦੇਣ ਲਈ ਸੁਧਾਰਾਤਮਕ RAG ਪਹੁੰਚ ਕਿਵੇਂ ਵਰਤ ਸਕਦਾ ਹੈ।

ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ:

- **ਪ੍ਰੌਮਪਟਿੰਗ ਤਕਨੀਕ:** ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਏਜੰਟ ਨੂੰ ਦਿਸ਼ਾ ਦੇਣ ਵਾਸਤੇ ਖ਼ਾਸ ਪ੍ਰੌਮਪਟਾਂ ਦੀ ਵਰਤੋਂ।
- **ਟੂਲ:** ਅਜਿਹੇ ਐਲਗੋਰਿਦਮ ਅਤੇ ਤਰੀਕੇ ਲਾਗੂ ਕਰਨਾ ਜੋ ਏਜੰਟ ਨੂੰ ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਣਕਾਰੀ ਦੀ ਸਾਰਥਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਅਤੇ ਸਟੀਕ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਣ।
- **ਮੁਲਾਂਕਣ:** ਏਜੰਟ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦਾ ਲਗਾਤਾਰ ਮੁਲਾਂਕਣ ਕਰਨਾ ਅਤੇ ਸ਼ੁੱਧਤਾ ਤੇ ਕੁਸ਼ਲਤਾ ਸੁਧਾਰਨ ਲਈ ਤਬਦੀਲੀਆਂ ਕਰਨਾ।

#### Travel Agent ਵਿੱਚ ਸੁਧਾਰਾਤਮਕ RAG ਲਾਗੂ ਕਰਨ ਦੇ ਕਦਮ

1. **ਉਪਭੋਗਤਾ ਨਾਲ ਸ਼ੁਰੂਆਤੀ ਗੱਲਬਾਤ**
   - Travel Agent ਉਪਭੋਗਤਾ ਤੋਂ ਸ਼ੁਰੂਆਤੀ ਤਰਜੀਹਾਂ ਇਕੱਠੀਆਂ ਕਰਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਮੰਜ਼ਿਲ, ਯਾਤਰਾ ਦੀਆਂ ਤਰੀਖਾਂ, ਬਜਟ ਅਤੇ ਦਿਲਚਸਪੀਆਂ।
   - ਉਦਾਹਰਨ:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨਾ**
   - Travel Agent ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਉਡਾਣਾਂ, ਰਿਹਾਇਸ਼ਾਂ, ਆਕਰਸ਼ਣਾਂ ਅਤੇ ਰੈਸਟੋਰੈਂਟਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ।
   - ਉਦਾਹਰਨ:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **ਸ਼ੁਰੂਆਤੀ ਸਿਫ਼ਾਰਸ਼ਾਂ ਤਿਆਰ ਕਰਨਾ**
   - Travel Agent ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਣਕਾਰੀ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੱਕ ਵਿਅਕਤੀਗਤ ਯਾਤਰਾ-ਯੋਜਨਾ ਤਿਆਰ ਕਰਦਾ ਹੈ।
   - ਉਦਾਹਰਨ:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **ਉਪਭੋਗਤਾ ਫੀਡਬੈਕ ਇਕੱਠਾ ਕਰਨਾ**
   - Travel Agent ਉਪਭੋਗਤਾ ਤੋਂ ਸ਼ੁਰੂਆਤੀ ਸਿਫ਼ਾਰਸ਼ਾਂ ਬਾਰੇ ਫੀਡਬੈਕ ਮੰਗਦਾ ਹੈ।
   - ਉਦਾਹਰਨ:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **ਸੁਧਾਰਾਤਮਕ RAG ਪ੍ਰਕਿਰਿਆ**
   - **ਪ੍ਰੌਮਪਟਿੰਗ ਤਕਨੀਕ**: Travel Agent ਉਪਭੋਗਤਾ ਦੇ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਨਵੀਆਂ ਖੋਜ ਪੁੱਛਗਿੱਛਾਂ ਬਣਾਉਂਦਾ ਹੈ।
     - ਉਦਾਹਰਨ:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **ਟੂਲ**: Travel Agent ਨਵੇਂ ਖੋਜ ਨਤੀਜਿਆਂ ਨੂੰ ਦਰਜਾਬੰਦੀ ਦੇਣ ਅਤੇ ਛਾਂਟਣ ਲਈ ਐਲਗੋਰਿਦਮ ਵਰਤਦਾ ਹੈ ਅਤੇ ਉਪਭੋਗਤਾ ਦੇ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਸਾਰਥਕਤਾ ਨੂੰ ਤਰਜੀਹ ਦਿੰਦਾ ਹੈ।
     - ਉਦਾਹਰਨ:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **ਮੁਲਾਂਕਣ**: Travel Agent ਉਪਭੋਗਤਾ ਫੀਡਬੈਕ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਕੇ ਅਤੇ ਲੋੜੀਂਦੀਆਂ ਤਬਦੀਲੀਆਂ ਕਰਕੇ ਆਪਣੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦੀ ਸਾਰਥਕਤਾ ਅਤੇ ਸ਼ੁੱਧਤਾ ਦਾ ਲਗਾਤਾਰ ਮੁਲਾਂਕਣ ਕਰਦਾ ਹੈ।
     - ਉਦਾਹਰਨ:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### ਵਿਹਾਰਕ ਉਦਾਹਰਨ

Travel Agent ਵਿੱਚ ਸੁਧਾਰਾਤਮਕ RAG ਪਹੁੰਚ ਸ਼ਾਮਲ ਕਰਨ ਵਾਲੀ ਸਰਲ Python ਕੋਡ ਉਦਾਹਰਨ ਇੱਥੇ ਦਿੱਤੀ ਗਈ ਹੈ:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### ਪਹਿਲਾਂ ਤੋਂ ਸੰਦਰਭ ਲੋਡ ਕਰਨਾ

ਪਹਿਲਾਂ ਤੋਂ ਸੰਦਰਭ ਲੋਡ ਕਰਨ ਵਿੱਚ ਕਿਸੇ ਪੁੱਛਗਿੱਛ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਮਾਡਲ ਵਿੱਚ ਸੰਬੰਧਿਤ ਸੰਦਰਭ ਜਾਂ ਪਿਛੋਕੜ ਜਾਣਕਾਰੀ ਲੋਡ ਕਰਨੀ ਸ਼ਾਮਲ ਹੈ। ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮਾਡਲ ਨੂੰ ਸ਼ੁਰੂ ਤੋਂ ਹੀ ਇਸ ਜਾਣਕਾਰੀ ਤੱਕ ਪਹੁੰਚ ਹੁੰਦੀ ਹੈ, ਜਿਸ ਨਾਲ ਉਹ ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ ਵਾਧੂ ਡਾਟਾ ਪ੍ਰਾਪਤ ਕੀਤੇ ਬਿਨਾਂ ਹੋਰ ਜਾਣਕਾਰੀਪੂਰਣ ਜਵਾਬ ਤਿਆਰ ਕਰ ਸਕਦਾ ਹੈ।

ਇੱਥੇ Python ਵਿੱਚ ਟ੍ਰੈਵਲ ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਸੰਦਰਭ ਲੋਡ ਕਰਨ ਦੀ ਇੱਕ ਸਰਲ ਉਦਾਹਰਨ ਹੈ:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### ਵਿਆਖਿਆ

1. **ਸ਼ੁਰੂਆਤੀਕਰਨ (`__init__` ਵਿਧੀ)**: ਇਹ `TravelAgent` ਕਲਾਸ ਪੈਰਿਸ, ਟੋਕਿਓ, ਨਿਊਯਾਰਕ ਅਤੇ ਸਿਡਨੀ ਵਰਗੀਆਂ ਪ੍ਰਸਿੱਧ ਮੰਜ਼ਿਲਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਵਾਲੀ ਇੱਕ ਡਿਕਸ਼ਨਰੀ ਪਹਿਲਾਂ ਤੋਂ ਲੋਡ ਕਰਦੀ ਹੈ। ਇਸ ਡਿਕਸ਼ਨਰੀ ਵਿੱਚ ਹਰ ਮੰਜ਼ਿਲ ਲਈ ਦੇਸ਼, ਮੁਦਰਾ, ਭਾਸ਼ਾ ਅਤੇ ਮੁੱਖ ਆਕਰਸ਼ਣਾਂ ਵਰਗੇ ਵੇਰਵੇ ਸ਼ਾਮਲ ਹਨ।

2. **ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨਾ (`get_destination_info` ਵਿਧੀ)**: ਜਦੋਂ ਕੋਈ ਵਰਤੋਂਕਾਰ ਕਿਸੇ ਖ਼ਾਸ ਮੰਜ਼ਿਲ ਬਾਰੇ ਪੁੱਛਦਾ ਹੈ, ਤਾਂ `get_destination_info` ਵਿਧੀ ਪਹਿਲਾਂ ਤੋਂ ਲੋਡ ਕੀਤੀ ਸੰਦਰਭ ਡਿਕਸ਼ਨਰੀ ਵਿੱਚੋਂ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਲਿਆਉਂਦੀ ਹੈ।

ਸੰਦਰਭ ਨੂੰ ਪਹਿਲਾਂ ਤੋਂ ਲੋਡ ਕਰਕੇ, ਟ੍ਰੈਵਲ ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਬਾਹਰੀ ਸਰੋਤ ਤੋਂ ਇਹ ਜਾਣਕਾਰੀ ਰੀਅਲ ਟਾਈਮ ਵਿੱਚ ਪ੍ਰਾਪਤ ਕੀਤੇ ਬਿਨਾਂ ਹੀ ਵਰਤੋਂਕਾਰਾਂ ਦੀਆਂ ਪੁੱਛਗਿੱਛਾਂ ਦਾ ਤੇਜ਼ੀ ਨਾਲ ਜਵਾਬ ਦੇ ਸਕਦੀ ਹੈ। ਇਸ ਨਾਲ ਐਪਲੀਕੇਸ਼ਨ ਹੋਰ ਕੁਸ਼ਲ ਅਤੇ ਜਵਾਬਦੇਹ ਬਣਦੀ ਹੈ।

### ਦੁਹਰਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਟੀਚੇ ਨਾਲ ਯੋਜਨਾ ਦੀ ਸ਼ੁਰੂਆਤ

ਟੀਚੇ ਨਾਲ ਯੋਜਨਾ ਦੀ ਸ਼ੁਰੂਆਤ ਕਰਨ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਇੱਕ ਸਪਸ਼ਟ ਉਦੇਸ਼ ਜਾਂ ਲੋੜੀਂਦਾ ਨਤੀਜਾ ਮਨ ਵਿੱਚ ਰੱਖ ਕੇ ਸ਼ੁਰੂਆਤ ਕਰਨੀ। ਇਸ ਟੀਚੇ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਨਾਲ, ਮਾਡਲ ਇਸਨੂੰ ਦੁਹਰਾਏ ਜਾਣ ਵਾਲੀ ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ ਮਾਰਗਦਰਸ਼ਕ ਸਿਧਾਂਤ ਵਜੋਂ ਵਰਤ ਸਕਦਾ ਹੈ। ਇਸ ਨਾਲ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਮਿਲਦੀ ਹੈ ਕਿ ਹਰ ਦੁਹਰਾਅ ਲੋੜੀਂਦੇ ਨਤੀਜੇ ਦੇ ਨੇੜੇ ਲੈ ਜਾਵੇ, ਜਿਸ ਨਾਲ ਪ੍ਰਕਿਰਿਆ ਹੋਰ ਕੁਸ਼ਲ ਅਤੇ ਕੇਂਦ੍ਰਿਤ ਬਣਦੀ ਹੈ।

ਇੱਥੇ Python ਵਿੱਚ ਟ੍ਰੈਵਲ ਏਜੰਟ ਲਈ ਦੁਹਰਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਟੀਚੇ ਨਾਲ ਯਾਤਰਾ ਯੋਜਨਾ ਦੀ ਸ਼ੁਰੂਆਤ ਕਰਨ ਦੀ ਇੱਕ ਉਦਾਹਰਨ ਹੈ:

### ਸਥਿਤੀ

ਇੱਕ ਟ੍ਰੈਵਲ ਏਜੰਟ ਕਿਸੇ ਗਾਹਕ ਲਈ ਉਸਦੀ ਪਸੰਦ ਮੁਤਾਬਕ ਛੁੱਟੀਆਂ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣਾ ਚਾਹੁੰਦਾ ਹੈ। ਟੀਚਾ ਅਜਿਹਾ ਯਾਤਰਾ-ਪ੍ਰੋਗਰਾਮ ਬਣਾਉਣਾ ਹੈ ਜੋ ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ ਬਜਟ ਦੇ ਆਧਾਰ ’ਤੇ ਉਸਦੀ ਸੰਤੁਸ਼ਟੀ ਨੂੰ ਵੱਧ ਤੋਂ ਵੱਧ ਕਰੇ।

### ਕਦਮ

1. ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ ਬਜਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ।
2. ਇਨ੍ਹਾਂ ਪਸੰਦਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਸ਼ੁਰੂਆਤੀ ਯੋਜਨਾ ਬਣਾਓ।
3. ਗਾਹਕ ਦੀ ਸੰਤੁਸ਼ਟੀ ਵਧਾਉਣ ਲਈ ਯੋਜਨਾ ਨੂੰ ਸੁਧਾਰਦੇ ਹੋਏ ਦੁਹਰਾਓ।

#### Python ਕੋਡ

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### ਕੋਡ ਦੀ ਵਿਆਖਿਆ

1. **ਸ਼ੁਰੂਆਤੀਕਰਨ (`__init__` ਵਿਧੀ)**: ਇਹ `TravelAgent` ਕਲਾਸ ਸੰਭਾਵੀ ਮੰਜ਼ਿਲਾਂ ਦੀ ਇੱਕ ਸੂਚੀ ਨਾਲ ਸ਼ੁਰੂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਨਾਮ, ਲਾਗਤ ਅਤੇ ਗਤੀਵਿਧੀ ਦੀ ਕਿਸਮ ਵਰਗੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ।

2. **ਯੋਜਨਾ ਦੀ ਸ਼ੁਰੂਆਤ (`bootstrap_plan` ਵਿਧੀ)**: ਇਹ ਵਿਧੀ ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ ਬਜਟ ਦੇ ਆਧਾਰ ’ਤੇ ਸ਼ੁਰੂਆਤੀ ਯਾਤਰਾ ਯੋਜਨਾ ਬਣਾਉਂਦੀ ਹੈ। ਇਹ ਮੰਜ਼ਿਲਾਂ ਦੀ ਸੂਚੀ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹੈ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਯੋਜਨਾ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਦੀ ਹੈ ਜੋ ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੀਆਂ ਹਨ ਅਤੇ ਬਜਟ ਅੰਦਰ ਆਉਂਦੀਆਂ ਹਨ।

3. **ਪਸੰਦਾਂ ਨਾਲ ਮੇਲ (`match_preferences` ਵਿਧੀ)**: ਇਹ ਵਿਧੀ ਜਾਂਚਦੀ ਹੈ ਕਿ ਕੋਈ ਮੰਜ਼ਿਲ ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ ਜਾਂ ਨਹੀਂ।

4. **ਯੋਜਨਾ ਨੂੰ ਦੁਹਰਾਉਣਾ (`iterate_plan` ਵਿਧੀ)**: ਇਹ ਵਿਧੀ ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ ਬਜਟ ਦੀਆਂ ਸੀਮਾਵਾਂ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦੇ ਹੋਏ, ਯੋਜਨਾ ਵਿੱਚ ਹਰ ਮੰਜ਼ਿਲ ਨੂੰ ਹੋਰ ਢੁੱਕਵੀਂ ਮੰਜ਼ਿਲ ਨਾਲ ਬਦਲਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਕੇ ਸ਼ੁਰੂਆਤੀ ਯੋਜਨਾ ਨੂੰ ਸੁਧਾਰਦੀ ਹੈ।

5. **ਲਾਗਤ ਦੀ ਗਣਨਾ (`calculate_cost` ਵਿਧੀ)**: ਇਹ ਵਿਧੀ ਮੌਜੂਦਾ ਯੋਜਨਾ ਦੀ ਕੁੱਲ ਲਾਗਤ ਦੀ ਗਣਨਾ ਕਰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਸੰਭਾਵੀ ਨਵੀਂ ਮੰਜ਼ਿਲ ਦੀ ਲਾਗਤ ਵੀ ਸ਼ਾਮਲ ਹੈ।

#### ਵਰਤੋਂ ਦੀ ਉਦਾਹਰਨ

- **ਸ਼ੁਰੂਆਤੀ ਯੋਜਨਾ**: ਟ੍ਰੈਵਲ ਏਜੰਟ ਦਰਸ਼ਨ-ਸੈਰ ਲਈ ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ $2000.
- **ਸੁਧਾਰੀ ਗਈ ਯੋਜਨਾ**: ਟ੍ਰੈਵਲ ਏਜੰਟ ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ ਬਜਟ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖ ਕੇ ਯੋਜਨਾ ਨੂੰ ਦੁਹਰਾਉਂਦਾ ਅਤੇ ਅਨੁਕੂਲ ਬਣਾਉਂਦਾ ਹੈ।

ਸਪਸ਼ਟ ਟੀਚੇ ਨਾਲ ਯੋਜਨਾ ਦੀ ਸ਼ੁਰੂਆਤ ਕਰਕੇ (ਜਿਵੇਂ ਕਿ ਗਾਹਕ ਦੀ ਸੰਤੁਸ਼ਟੀ ਵੱਧ ਤੋਂ ਵੱਧ ਕਰਨਾ) ਅਤੇ ਯੋਜਨਾ ਨੂੰ ਸੁਧਾਰਨ ਲਈ ਦੁਹਰਾਉਂਦੇ ਹੋਏ, ਟ੍ਰੈਵਲ ਏਜੰਟ ਗਾਹਕ ਲਈ ਉਸਦੀ ਪਸੰਦ ਮੁਤਾਬਕ ਅਤੇ ਅਨੁਕੂਲ ਯਾਤਰਾ-ਪ੍ਰੋਗਰਾਮ ਬਣਾ ਸਕਦਾ ਹੈ। ਇਹ ਤਰੀਕਾ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਯਾਤਰਾ ਯੋਜਨਾ ਸ਼ੁਰੂ ਤੋਂ ਹੀ ਗਾਹਕ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ ਬਜਟ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੋਵੇ ਅਤੇ ਹਰ ਦੁਹਰਾਅ ਨਾਲ ਬਿਹਤਰ ਹੁੰਦੀ ਜਾਵੇ।

### ਮੁੜ-ਦਰਜਾਬੰਦੀ ਅਤੇ ਸਕੋਰਿੰਗ ਲਈ LLM ਦਾ ਲਾਭ ਲੈਣਾ

ਵੱਡੇ ਭਾਸ਼ਾ ਮਾਡਲ (LLM) ਪ੍ਰਾਪਤ ਕੀਤੇ ਦਸਤਾਵੇਜ਼ਾਂ ਜਾਂ ਤਿਆਰ ਕੀਤੇ ਜਵਾਬਾਂ ਦੀ ਪ੍ਰਸੰਗਿਕਤਾ ਅਤੇ ਗੁਣਵੱਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰਕੇ ਮੁੜ-ਦਰਜਾਬੰਦੀ ਅਤੇ ਸਕੋਰਿੰਗ ਲਈ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦਾ ਹੈ:

**ਪ੍ਰਾਪਤੀ:** ਸ਼ੁਰੂਆਤੀ ਪ੍ਰਾਪਤੀ ਕਦਮ ਪੁੱਛਗਿੱਛ ਦੇ ਆਧਾਰ ’ਤੇ ਸੰਭਾਵੀ ਦਸਤਾਵੇਜ਼ਾਂ ਜਾਂ ਜਵਾਬਾਂ ਦਾ ਇੱਕ ਸਮੂਹ ਲਿਆਉਂਦਾ ਹੈ।

**ਮੁੜ-ਦਰਜਾਬੰਦੀ:** LLM ਇਨ੍ਹਾਂ ਸੰਭਾਵੀ ਨਤੀਜਿਆਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰਦਾ ਹੈ ਅਤੇ ਉਹਨਾਂ ਦੀ ਪ੍ਰਸੰਗਿਕਤਾ ਤੇ ਗੁਣਵੱਤਾ ਦੇ ਆਧਾਰ ’ਤੇ ਮੁੜ-ਦਰਜਾਬੰਦੀ ਕਰਦਾ ਹੈ। ਇਹ ਕਦਮ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਸਭ ਤੋਂ ਪ੍ਰਸੰਗਿਕ ਅਤੇ ਉੱਚ-ਗੁਣਵੱਤਾ ਵਾਲੀ ਜਾਣਕਾਰੀ ਪਹਿਲਾਂ ਪੇਸ਼ ਕੀਤੀ ਜਾਵੇ।

**ਸਕੋਰਿੰਗ:** LLM ਹਰ ਸੰਭਾਵੀ ਨਤੀਜੇ ਨੂੰ ਸਕੋਰ ਦਿੰਦਾ ਹੈ, ਜੋ ਉਸਦੀ ਪ੍ਰਸੰਗਿਕਤਾ ਅਤੇ ਗੁਣਵੱਤਾ ਦਰਸਾਉਂਦਾ ਹੈ। ਇਸ ਨਾਲ ਵਰਤੋਂਕਾਰ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਜਵਾਬ ਜਾਂ ਦਸਤਾਵੇਜ਼ ਚੁਣਨ ਵਿੱਚ ਮਦਦ ਮਿਲਦੀ ਹੈ।

ਮੁੜ-ਦਰਜਾਬੰਦੀ ਅਤੇ ਸਕੋਰਿੰਗ ਲਈ LLMs ਦਾ ਲਾਭ ਲੈ ਕੇ, ਸਿਸਟਮ ਹੋਰ ਸਹੀ ਅਤੇ ਸੰਦਰਭ ਅਨੁਸਾਰ ਪ੍ਰਸੰਗਿਕ ਜਾਣਕਾਰੀ ਦੇ ਸਕਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਵਰਤੋਂਕਾਰ ਦਾ ਸਮੁੱਚਾ ਅਨੁਭਵ ਬਿਹਤਰ ਹੁੰਦਾ ਹੈ।

ਇੱਥੇ ਇੱਕ ਉਦਾਹਰਨ ਹੈ ਕਿ ਕਿਵੇਂ ਕੋਈ ਟ੍ਰੈਵਲ ਏਜੰਟ ਵੱਡੇ ਭਾਸ਼ਾ ਮਾਡਲ (LLM) ਦੀ ਵਰਤੋਂ ਕਰਕੇ Python ਵਿੱਚ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਯਾਤਰਾ ਮੰਜ਼ਿਲਾਂ ਦੀ ਮੁੜ-ਦਰਜਾਬੰਦੀ ਅਤੇ ਸਕੋਰਿੰਗ ਕਰ ਸਕਦਾ ਹੈ:

#### ਸਥਿਤੀ - ਪਸੰਦਾਂ ਅਨੁਸਾਰ ਯਾਤਰਾ

ਇੱਕ ਟ੍ਰੈਵਲ ਏਜੰਟ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਉਸਨੂੰ ਸਭ ਤੋਂ ਵਧੀਆ ਯਾਤਰਾ ਮੰਜ਼ਿਲਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਨਾ ਚਾਹੁੰਦਾ ਹੈ। LLM ਮੰਜ਼ਿਲਾਂ ਦੀ ਮੁੜ-ਦਰਜਾਬੰਦੀ ਅਤੇ ਸਕੋਰਿੰਗ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰੇਗਾ, ਤਾਂ ਜੋ ਸਭ ਤੋਂ ਪ੍ਰਸੰਗਿਕ ਵਿਕਲਪ ਪੇਸ਼ ਕੀਤੇ ਜਾਣ।

#### ਕਦਮ:

1. ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਇਕੱਠੀਆਂ ਕਰੋ।
2. ਸੰਭਾਵੀ ਯਾਤਰਾ ਮੰਜ਼ਿਲਾਂ ਦੀ ਸੂਚੀ ਪ੍ਰਾਪਤ ਕਰੋ।
3. ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਮੰਜ਼ਿਲਾਂ ਦੀ ਮੁੜ-ਦਰਜਾਬੰਦੀ ਅਤੇ ਸਕੋਰਿੰਗ ਲਈ LLM ਦੀ ਵਰਤੋਂ ਕਰੋ।

ਇੱਥੇ ਦੱਸਿਆ ਗਿਆ ਹੈ ਕਿ Azure OpenAI Services ਦੀ ਵਰਤੋਂ ਲਈ ਪਿਛਲੀ ਉਦਾਹਰਨ ਨੂੰ ਕਿਵੇਂ ਅੱਪਡੇਟ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ:

#### ਲੋੜਾਂ

1. ਤੁਹਾਡੇ ਕੋਲ Azure ਦੀ ਗਾਹਕੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।
2. Azure OpenAI ਸਰੋਤ ਬਣਾਓ ਅਤੇ ਆਪਣੀ API ਕੁੰਜੀ ਪ੍ਰਾਪਤ ਕਰੋ।

#### Python ਕੋਡ ਦੀ ਉਦਾਹਰਨ

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### ਕੋਡ ਦੀ ਵਿਆਖਿਆ - Preference Booker

1. **ਸ਼ੁਰੂਆਤੀਕਰਨ**: ਇਹ `TravelAgent` ਕਲਾਸ ਸੰਭਾਵੀ ਯਾਤਰਾ ਮੰਜ਼ਿਲਾਂ ਦੀ ਇੱਕ ਸੂਚੀ ਨਾਲ ਸ਼ੁਰੂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਨਾਮ ਅਤੇ ਵੇਰਵੇ ਵਰਗੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ।

2. **ਸਿਫ਼ਾਰਸ਼ਾਂ ਪ੍ਰਾਪਤ ਕਰਨਾ (`get_recommendations` ਵਿਧੀ)**: ਇਹ ਵਿਧੀ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਦੇ ਆਧਾਰ ’ਤੇ Azure OpenAI ਸੇਵਾ ਲਈ ਇੱਕ ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰਦੀ ਹੈ ਅਤੇ ਮੁੜ-ਦਰਜਾਬੱਧ ਤੇ ਸਕੋਰ ਕੀਤੀਆਂ ਮੰਜ਼ਿਲਾਂ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ Azure OpenAI API ਨੂੰ HTTP POST ਬੇਨਤੀ ਭੇਜਦੀ ਹੈ।

3. **ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰਨਾ (`generate_prompt` ਵਿਧੀ)**: ਇਹ ਵਿਧੀ Azure OpenAI ਲਈ ਇੱਕ ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ ਮੰਜ਼ਿਲਾਂ ਦੀ ਸੂਚੀ ਸ਼ਾਮਲ ਹੁੰਦੀ ਹੈ। ਇਹ ਪ੍ਰੌਂਪਟ ਮਾਡਲ ਨੂੰ ਦਿੱਤੀਆਂ ਪਸੰਦਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਮੰਜ਼ਿਲਾਂ ਦੀ ਮੁੜ-ਦਰਜਾਬੰਦੀ ਅਤੇ ਸਕੋਰਿੰਗ ਕਰਨ ਲਈ ਮਾਰਗਦਰਸ਼ਨ ਦਿੰਦਾ ਹੈ।

4. **API ਕਾਲ**: ਇਹ `requests` ਲਾਇਬ੍ਰੇਰੀ ਦੀ ਵਰਤੋਂ Azure OpenAI API ਐਂਡਪੌਇੰਟ ਨੂੰ HTTP POST ਬੇਨਤੀ ਭੇਜਣ ਲਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਜਵਾਬ ਵਿੱਚ ਮੁੜ-ਦਰਜਾਬੱਧ ਅਤੇ ਸਕੋਰ ਕੀਤੀਆਂ ਮੰਜ਼ਿਲਾਂ ਹੁੰਦੀਆਂ ਹਨ।

5. **ਵਰਤੋਂ ਦੀ ਉਦਾਹਰਨ**: ਟ੍ਰੈਵਲ ਏਜੰਟ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਇਕੱਠੀਆਂ ਕਰਦਾ ਹੈ (ਜਿਵੇਂ ਕਿ ਦਰਸ਼ਨ-ਸੈਰ ਅਤੇ ਵਿਭਿੰਨ ਸਭਿਆਚਾਰ ਵਿੱਚ ਦਿਲਚਸਪੀ) ਅਤੇ ਯਾਤਰਾ ਮੰਜ਼ਿਲਾਂ ਲਈ ਮੁੜ-ਦਰਜਾਬੱਧ ਤੇ ਸਕੋਰ ਕੀਤੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ Azure OpenAI ਸੇਵਾ ਵਰਤਦਾ ਹੈ।

ਇਸਨੂੰ ਬਦਲਣਾ ਨਾ ਭੁੱਲੋ `your_azure_openai_api_key` ਆਪਣੀ ਅਸਲ Azure OpenAI API ਕੁੰਜੀ ਨਾਲ ਅਤੇ `https://your-endpoint.com/...` ਆਪਣੀ Azure OpenAI ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਅਸਲ ਐਂਡਪੌਇੰਟ URL ਨਾਲ।

ਮੁੜ-ਦਰਜਾਬੰਦੀ ਅਤੇ ਸਕੋਰਿੰਗ ਲਈ LLM ਦਾ ਲਾਭ ਲੈ ਕੇ, ਟ੍ਰੈਵਲ ਏਜੰਟ ਗਾਹਕਾਂ ਨੂੰ ਹੋਰ ਨਿੱਜੀਕ੍ਰਿਤ ਅਤੇ ਪ੍ਰਸੰਗਿਕ ਯਾਤਰਾ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦੇ ਸਕਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਉਨ੍ਹਾਂ ਦਾ ਸਮੁੱਚਾ ਅਨੁਭਵ ਬਿਹਤਰ ਹੁੰਦਾ ਹੈ।

### RAG: ਪ੍ਰੌਂਪਟਿੰਗ ਤਕਨੀਕ ਬਨਾਮ ਟੂਲ

ਪ੍ਰਾਪਤੀ-ਵਧਾਈ ਜਨਰੇਸ਼ਨ (RAG) AI ਏਜੰਟਾਂ ਦੇ ਵਿਕਾਸ ਵਿੱਚ ਪ੍ਰੌਂਪਟਿੰਗ ਤਕਨੀਕ ਅਤੇ ਟੂਲ ਦੋਵੇਂ ਹੋ ਸਕਦਾ ਹੈ। ਇਨ੍ਹਾਂ ਦੋਹਾਂ ਵਿਚਲਾ ਫ਼ਰਕ ਸਮਝਣ ਨਾਲ ਤੁਹਾਨੂੰ ਆਪਣੇ ਪ੍ਰੋਜੈਕਟਾਂ ਵਿੱਚ RAG ਦਾ ਹੋਰ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਢੰਗ ਨਾਲ ਲਾਭ ਲੈਣ ਵਿੱਚ ਮਦਦ ਮਿਲ ਸਕਦੀ ਹੈ।

#### ਪ੍ਰੌਂਪਟਿੰਗ ਤਕਨੀਕ ਵਜੋਂ RAG

**ਇਹ ਕੀ ਹੈ?**

- ਪ੍ਰੌਂਪਟਿੰਗ ਤਕਨੀਕ ਵਜੋਂ, RAG ਵਿੱਚ ਵੱਡੇ ਡੇਟਾ-ਭੰਡਾਰ ਜਾਂ ਡਾਟਾਬੇਸ ਵਿੱਚੋਂ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਖ਼ਾਸ ਪੁੱਛਗਿੱਛਾਂ ਜਾਂ ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰਨਾ ਸ਼ਾਮਲ ਹੈ। ਇਸ ਜਾਣਕਾਰੀ ਦੀ ਵਰਤੋਂ ਫਿਰ ਜਵਾਬ ਜਾਂ ਕਾਰਵਾਈਆਂ ਤਿਆਰ ਕਰਨ ਲਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

**ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ:**

1. **ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰੋ**: ਮੌਜੂਦਾ ਕੰਮ ਜਾਂ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁੱਟ ਦੇ ਆਧਾਰ ’ਤੇ ਚੰਗੀ ਤਰ੍ਹਾਂ ਸੰਰਚਿਤ ਪ੍ਰੌਂਪਟ ਜਾਂ ਪੁੱਛਗਿੱਛਾਂ ਬਣਾਓ।
2. **ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰੋ**: ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਗਿਆਨ-ਆਧਾਰ ਜਾਂ ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਸੰਬੰਧਿਤ ਡਾਟਾ ਖੋਜਣ ਲਈ ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।
3. **ਜਵਾਬ ਤਿਆਰ ਕਰੋ**: ਵਿਆਪਕ ਅਤੇ ਸੁਗਠਿਤ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਲਈ ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਣਕਾਰੀ ਨੂੰ ਜਨਰੇਟਿਵ AI ਮਾਡਲਾਂ ਨਾਲ ਜੋੜੋ।

**ਟ੍ਰੈਵਲ ਏਜੰਟ ਵਿੱਚ ਉਦਾਹਰਨ**:

- ਵਰਤੋਂਕਾਰ ਇਨਪੁੱਟ: "ਮੈਂ ਪੈਰਿਸ ਦੇ ਅਜਾਇਬ-ਘਰ ਦੇਖਣਾ ਚਾਹੁੰਦਾ/ਚਾਹੁੰਦੀ ਹਾਂ।"
- ਪ੍ਰੌਂਪਟ: "ਪੈਰਿਸ ਦੇ ਪ੍ਰਮੁੱਖ ਅਜਾਇਬ-ਘਰ ਲੱਭੋ।"
- ਪ੍ਰਾਪਤ ਕੀਤੀ ਜਾਣਕਾਰੀ: ਲੂਵਰ ਮਿਊਜ਼ੀਅਮ, Musée d'Orsay ਆਦਿ ਬਾਰੇ ਵੇਰਵੇ।
- ਤਿਆਰ ਕੀਤਾ ਜਵਾਬ: "ਪੈਰਿਸ ਦੇ ਕੁਝ ਪ੍ਰਮੁੱਖ ਅਜਾਇਬ-ਘਰ ਇਹ ਹਨ: ਲੂਵਰ ਮਿਊਜ਼ੀਅਮ, Musée d'Orsay ਅਤੇ Centre Pompidou।"

#### ਟੂਲ ਵਜੋਂ RAG

**ਇਹ ਕੀ ਹੈ?**

- ਟੂਲ ਵਜੋਂ, RAG ਇੱਕ ਏਕੀਕ੍ਰਿਤ ਸਿਸਟਮ ਹੈ ਜੋ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਸਵੈਚਾਲਿਤ ਕਰਦਾ ਹੈ। ਇਸ ਨਾਲ ਡਿਵੈਲਪਰਾਂ ਲਈ ਹਰ ਪੁੱਛਗਿੱਛ ਲਈ ਹੱਥੀਂ ਪ੍ਰੌਂਪਟ ਬਣਾਏ ਬਿਨਾਂ ਗੁੰਝਲਦਾਰ AI ਕਾਰਜਕੁਸ਼ਲਤਾਵਾਂ ਲਾਗੂ ਕਰਨਾ ਆਸਾਨ ਹੋ ਜਾਂਦਾ ਹੈ।

**ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ:**

1. **ਏਕੀਕਰਨ**: RAG ਨੂੰ AI ਏਜੰਟ ਦੇ ਢਾਂਚੇ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ, ਤਾਂ ਜੋ ਇਹ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਦੇ ਕੰਮ ਆਪਣੇ ਆਪ ਸੰਭਾਲ ਸਕੇ।
2. **ਸਵੈਚਾਲਨ**: ਇਹ ਟੂਲ ਵਰਤੋਂਕਾਰ ਦਾ ਇਨਪੁੱਟ ਪ੍ਰਾਪਤ ਕਰਨ ਤੋਂ ਲੈ ਕੇ ਅੰਤਿਮ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਤੱਕ ਦੀ ਸਾਰੀ ਪ੍ਰਕਿਰਿਆ ਸੰਭਾਲਦਾ ਹੈ ਅਤੇ ਹਰ ਕਦਮ ਲਈ ਸਪਸ਼ਟ ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਪੈਂਦੀ।
3. **ਕੁਸ਼ਲਤਾ**: ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਸੁਚਾਰੂ ਬਣਾ ਕੇ ਏਜੰਟ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਵਧਾਉਂਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਹੋਰ ਤੇਜ਼ ਅਤੇ ਸਹੀ ਜਵਾਬ ਮਿਲਦੇ ਹਨ।

**ਟ੍ਰੈਵਲ ਏਜੰਟ ਵਿੱਚ ਉਦਾਹਰਨ**:

- ਵਰਤੋਂਕਾਰ ਇਨਪੁੱਟ: "ਮੈਂ ਪੈਰਿਸ ਦੇ ਅਜਾਇਬ-ਘਰ ਦੇਖਣਾ ਚਾਹੁੰਦਾ/ਚਾਹੁੰਦੀ ਹਾਂ।"
- RAG ਟੂਲ: ਅਜਾਇਬ-ਘਰਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਆਪਣੇ ਆਪ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ ਅਤੇ ਜਵਾਬ ਤਿਆਰ ਕਰਦਾ ਹੈ।
- ਤਿਆਰ ਕੀਤਾ ਜਵਾਬ: "ਪੈਰਿਸ ਦੇ ਕੁਝ ਪ੍ਰਮੁੱਖ ਅਜਾਇਬ-ਘਰ ਇਹ ਹਨ: ਲੂਵਰ ਮਿਊਜ਼ੀਅਮ, Musée d'Orsay ਅਤੇ Centre Pompidou।"

### ਤੁਲਨਾ

| ਪਹਿਲੂ                 | ਪ੍ਰੌਂਪਟਿੰਗ ਤਕਨੀਕ                                        | ਟੂਲ                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **ਹੱਥੀਂ ਬਨਾਮ ਸਵੈਚਾਲਿਤ**| ਹਰ ਪੁੱਛਗਿੱਛ ਲਈ ਪ੍ਰੌਂਪਟ ਹੱਥੀਂ ਤਿਆਰ ਕਰਨਾ।               | ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਦੀ ਸਵੈਚਾਲਿਤ ਪ੍ਰਕਿਰਿਆ।       |
| **ਨਿਯੰਤਰਣ**            | ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤੀ ਦੀ ਪ੍ਰਕਿਰਿਆ ’ਤੇ ਵਧੇਰੇ ਨਿਯੰਤਰਣ ਦਿੰਦੀ ਹੈ।             | ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਜਵਾਬ ਤਿਆਰ ਕਰਨ ਨੂੰ ਸੁਚਾਰੂ ਤੇ ਸਵੈਚਾਲਿਤ ਬਣਾਉਂਦਾ ਹੈ।|
| **ਲਚਕਤਾ**        | ਖ਼ਾਸ ਲੋੜਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਮਨਮੁਤਾਬਕ ਪ੍ਰੌਂਪਟ ਬਣਾਉਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦੀ ਹੈ।      | ਵੱਡੇ ਪੱਧਰ ’ਤੇ ਲਾਗੂ ਕਰਨ ਲਈ ਵਧੇਰੇ ਕੁਸ਼ਲ।       |
| **ਜਟਿਲਤਾ**         | ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰਨ ਅਤੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਕਰਨ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।                  | AI ਏਜੰਟ ਦੇ ਢਾਂਚੇ ਵਿੱਚ ਆਸਾਨੀ ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। |

### ਵਿਹਾਰਕ ਉਦਾਹਰਨਾਂ

**ਪ੍ਰੌਂਪਟਿੰਗ ਤਕਨੀਕ ਦੀ ਉਦਾਹਰਨ:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**ਟੂਲ ਦੀ ਉਦਾਹਰਨ:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ

ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ AI ਏਜੰਟ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦਾ ਇੱਕ ਅਹਿਮ ਪੱਖ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਏਜੰਟ ਵੱਲੋਂ ਪ੍ਰਾਪਤ ਅਤੇ ਤਿਆਰ ਕੀਤੀ ਜਾਣਕਾਰੀ ਵਰਤੋਂਕਾਰ ਲਈ ਢੁੱਕਵੀਂ, ਸਹੀ ਅਤੇ ਲਾਭਦਾਇਕ ਹੋਵੇ। ਆਓ, ਵਿਹਾਰਕ ਉਦਾਹਰਨਾਂ ਅਤੇ ਤਕਨੀਕਾਂ ਸਮੇਤ AI ਏਜੰਟਾਂ ਵਿੱਚ ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਦੇ ਤਰੀਕੇ ਵੇਖੀਏ।

#### ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਦੇ ਮੁੱਖ ਸੰਕਲਪ

1. **ਸੰਦਰਭ ਦੀ ਸਮਝ**:
   - ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਤਿਆਰ ਕਰਨ ਲਈ ਏਜੰਟ ਨੂੰ ਵਰਤੋਂਕਾਰ ਦੀ ਪੁੱਛਗਿੱਛ ਦਾ ਸੰਦਰਭ ਸਮਝਣਾ ਚਾਹੀਦਾ ਹੈ।
   - ਉਦਾਹਰਨ: ਜੇ ਵਰਤੋਂਕਾਰ "ਪੈਰਿਸ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਰੈਸਟੋਰੈਂਟ" ਪੁੱਛਦਾ ਹੈ, ਤਾਂ ਏਜੰਟ ਨੂੰ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ—ਜਿਵੇਂ ਖਾਣੇ ਦੀ ਕਿਸਮ ਅਤੇ ਬਜਟ—ਦਾ ਧਿਆਨ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ।

2. **ਸ਼ੁੱਧਤਾ**:
   - ਏਜੰਟ ਵੱਲੋਂ ਦਿੱਤੀ ਜਾਣਕਾਰੀ ਤੱਥਾਂ ਦੇ ਪੱਖੋਂ ਸਹੀ ਅਤੇ ਅੱਪ-ਟੂ-ਡੇਟ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।
   - ਉਦਾਹਰਨ: ਪੁਰਾਣੇ ਜਾਂ ਬੰਦ ਵਿਕਲਪਾਂ ਦੀ ਥਾਂ ਇਸ ਵੇਲੇ ਖੁੱਲ੍ਹੇ ਅਤੇ ਚੰਗੀਆਂ ਸਮੀਖਿਆਵਾਂ ਵਾਲੇ ਰੈਸਟੋਰੈਂਟਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਨਾ।

3. **ਵਰਤੋਂਕਾਰ ਦਾ ਇਰਾਦਾ**:
   - ਸਭ ਤੋਂ ਪ੍ਰਸੰਗਿਕ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ ਏਜੰਟ ਨੂੰ ਪੁੱਛਗਿੱਛ ਪਿੱਛੇ ਵਰਤੋਂਕਾਰ ਦਾ ਇਰਾਦਾ ਸਮਝਣਾ ਚਾਹੀਦਾ ਹੈ।
   - ਉਦਾਹਰਨ: ਜੇ ਵਰਤੋਂਕਾਰ "ਘੱਟ ਬਜਟ ਵਾਲੇ ਹੋਟਲ" ਪੁੱਛਦਾ ਹੈ, ਤਾਂ ਏਜੰਟ ਨੂੰ ਕਿਫ਼ਾਇਤੀ ਵਿਕਲਪਾਂ ਨੂੰ ਤਰਜੀਹ ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ।

4. **ਫੀਡਬੈਕ ਚੱਕਰ**:
   - ਵਰਤੋਂਕਾਰਾਂ ਦਾ ਫੀਡਬੈਕ ਲਗਾਤਾਰ ਇਕੱਠਾ ਕਰਨਾ ਅਤੇ ਉਸਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਨਾ ਏਜੰਟ ਨੂੰ ਪ੍ਰਸੰਗਿਕਤਾ ਦੇ ਮੁਲਾਂਕਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਸੁਧਾਰਨ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ।
   - ਉਦਾਹਰਨ: ਭਵਿੱਖ ਦੇ ਜਵਾਬ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਪਿਛਲੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਬਾਰੇ ਵਰਤੋਂਕਾਰਾਂ ਦੀਆਂ ਰੇਟਿੰਗਾਂ ਅਤੇ ਫੀਡਬੈਕ ਸ਼ਾਮਲ ਕਰਨਾ।

#### ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਦੀਆਂ ਵਿਹਾਰਕ ਤਕਨੀਕਾਂ

1. **ਪ੍ਰਸੰਗਿਕਤਾ ਸਕੋਰਿੰਗ**:
   - ਹਰ ਪ੍ਰਾਪਤ ਆਈਟਮ ਨੂੰ ਇਸ ਆਧਾਰ ’ਤੇ ਪ੍ਰਸੰਗਿਕਤਾ ਸਕੋਰ ਦਿਓ ਕਿ ਉਹ ਵਰਤੋਂਕਾਰ ਦੀ ਪੁੱਛਗਿੱਛ ਅਤੇ ਪਸੰਦਾਂ ਨਾਲ ਕਿੰਨੀ ਚੰਗੀ ਤਰ੍ਹਾਂ ਮੇਲ ਖਾਂਦੀ ਹੈ।
   - ਉਦਾਹਰਨ:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **ਫਿਲਟਰ ਕਰਨਾ ਅਤੇ ਦਰਜਾਬੰਦੀ**:
   - ਗੈਰ-ਪ੍ਰਸੰਗਿਕ ਆਈਟਮਾਂ ਨੂੰ ਹਟਾਓ ਅਤੇ ਬਾਕੀ ਆਈਟਮਾਂ ਨੂੰ ਉਨ੍ਹਾਂ ਦੇ ਪ੍ਰਸੰਗਿਕਤਾ ਸਕੋਰਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਦਰਜਾਬੱਧ ਕਰੋ।
   - ਉਦਾਹਰਨ:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਪ੍ਰੋਸੈਸਿੰਗ (NLP)**:
   - ਵਰਤੋਂਕਾਰ ਦੀ ਪੁੱਛਗਿੱਛ ਸਮਝਣ ਅਤੇ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ NLP ਤਕਨੀਕਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।
   - ਉਦਾਹਰਨ:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **ਵਰਤੋਂਕਾਰ ਫੀਡਬੈਕ ਦਾ ਏਕੀਕਰਨ**:
   - ਦਿੱਤੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਬਾਰੇ ਵਰਤੋਂਕਾਰਾਂ ਦਾ ਫੀਡਬੈਕ ਇਕੱਠਾ ਕਰੋ ਅਤੇ ਭਵਿੱਖ ਦੇ ਪ੍ਰਸੰਗਿਕਤਾ ਮੁਲਾਂਕਣਾਂ ਨੂੰ ਢਾਲਣ ਲਈ ਇਸਦੀ ਵਰਤੋਂ ਕਰੋ।
   - ਉਦਾਹਰਨ:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### ਉਦਾਹਰਨ: ਟ੍ਰੈਵਲ ਏਜੰਟ ਵਿੱਚ ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ

ਇੱਥੇ ਇੱਕ ਵਿਹਾਰਕ ਉਦਾਹਰਨ ਹੈ ਕਿ ਟ੍ਰੈਵਲ ਏਜੰਟ ਯਾਤਰਾ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦੀ ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਿਵੇਂ ਕਰ ਸਕਦਾ ਹੈ:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### ਇਰਾਦੇ ਅਨੁਸਾਰ ਖੋਜ

ਇਰਾਦੇ ਅਨੁਸਾਰ ਖੋਜ ਵਿੱਚ ਵਰਤੋਂਕਾਰ ਦੀ ਪੁੱਛਗਿੱਛ ਪਿੱਛੇ ਲੁਕੇ ਮਕਸਦ ਜਾਂ ਟੀਚੇ ਨੂੰ ਸਮਝਣਾ ਅਤੇ ਉਸਦੀ ਵਿਆਖਿਆ ਕਰਨੀ ਸ਼ਾਮਲ ਹੈ, ਤਾਂ ਜੋ ਸਭ ਤੋਂ ਪ੍ਰਸੰਗਿਕ ਅਤੇ ਲਾਭਦਾਇਕ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਤੇ ਤਿਆਰ ਕੀਤੀ ਜਾ ਸਕੇ। ਇਹ ਤਰੀਕਾ ਸਿਰਫ਼ ਸ਼ਬਦਾਂ ਦੇ ਮੇਲ ਤੋਂ ਅੱਗੇ ਜਾਂਦਾ ਹੈ ਅਤੇ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਅਸਲ ਲੋੜਾਂ ਤੇ ਸੰਦਰਭ ਨੂੰ ਸਮਝਣ ’ਤੇ ਧਿਆਨ ਦਿੰਦਾ ਹੈ।

#### ਇਰਾਦੇ ਅਨੁਸਾਰ ਖੋਜ ਦੇ ਮੁੱਖ ਸੰਕਲਪ

1. **ਵਰਤੋਂਕਾਰ ਦੇ ਇਰਾਦੇ ਨੂੰ ਸਮਝਣਾ**:
   - ਵਰਤੋਂਕਾਰ ਦੇ ਇਰਾਦੇ ਨੂੰ ਤਿੰਨ ਮੁੱਖ ਕਿਸਮਾਂ ਵਿੱਚ ਵੰਡਿਆ ਜਾ ਸਕਦਾ ਹੈ: ਜਾਣਕਾਰੀ-ਸੰਬੰਧੀ, ਨੈਵੀਗੇਸ਼ਨ-ਸੰਬੰਧੀ ਅਤੇ ਲੈਣ-ਦੇਣ-ਸੰਬੰਧੀ।
     - **ਜਾਣਕਾਰੀ-ਸੰਬੰਧੀ ਇਰਾਦਾ**: ਵਰਤੋਂਕਾਰ ਕਿਸੇ ਵਿਸ਼ੇ ਬਾਰੇ ਜਾਣਕਾਰੀ ਲੱਭਦਾ ਹੈ (ਜਿਵੇਂ, "ਪੈਰਿਸ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਜਾਇਬ-ਘਰ ਕਿਹੜੇ ਹਨ?").
     - **ਨੈਵੀਗੇਸ਼ਨ-ਸੰਬੰਧੀ ਇਰਾਦਾ**: ਵਰਤੋਂਕਾਰ ਕਿਸੇ ਖ਼ਾਸ ਵੈੱਬਸਾਈਟ ਜਾਂ ਪੰਨੇ ’ਤੇ ਜਾਣਾ ਚਾਹੁੰਦਾ ਹੈ (ਜਿਵੇਂ, "ਲੂਵਰ ਮਿਊਜ਼ੀਅਮ ਦੀ ਅਧਿਕਾਰਤ ਵੈੱਬਸਾਈਟ").
     - **ਲੈਣ-ਦੇਣ-ਸੰਬੰਧੀ ਇਰਾਦਾ**: ਵਰਤੋਂਕਾਰ ਕੋਈ ਲੈਣ-ਦੇਣ ਕਰਨਾ ਚਾਹੁੰਦਾ ਹੈ, ਜਿਵੇਂ ਉਡਾਣ ਬੁੱਕ ਕਰਨਾ ਜਾਂ ਖਰੀਦਦਾਰੀ ਕਰਨੀ (ਜਿਵੇਂ, "ਪੈਰਿਸ ਲਈ ਉਡਾਣ ਬੁੱਕ ਕਰੋ").

2. **ਸੰਦਰਭ ਦੀ ਸਮਝ**:
   - ਵਰਤੋਂਕਾਰ ਦੀ ਪੁੱਛਗਿੱਛ ਦੇ ਸੰਦਰਭ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਨ ਨਾਲ ਉਸਦੇ ਇਰਾਦੇ ਦੀ ਸਹੀ ਪਛਾਣ ਕਰਨ ਵਿੱਚ ਮਦਦ ਮਿਲਦੀ ਹੈ। ਇਸ ਵਿੱਚ ਪਿਛਲੀਆਂ ਗੱਲਬਾਤਾਂ, ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਅਤੇ ਮੌਜੂਦਾ ਪੁੱਛਗਿੱਛ ਦੇ ਖ਼ਾਸ ਵੇਰਵਿਆਂ ’ਤੇ ਵਿਚਾਰ ਕਰਨਾ ਸ਼ਾਮਲ ਹੈ।

3. **ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਪ੍ਰੋਸੈਸਿੰਗ (NLP)**:
   - ਵਰਤੋਂਕਾਰਾਂ ਵੱਲੋਂ ਦਿੱਤੀਆਂ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਦੀਆਂ ਪੁੱਛਗਿੱਛਾਂ ਨੂੰ ਸਮਝਣ ਅਤੇ ਉਹਨਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰਨ ਲਈ NLP ਤਕਨੀਕਾਂ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਇਸ ਵਿੱਚ ਇਕਾਈ ਪਛਾਣ, ਭਾਵਨਾ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਪੁੱਛਗਿੱਛ ਦੀ ਪਾਰਸਿੰਗ ਵਰਗੇ ਕੰਮ ਸ਼ਾਮਲ ਹਨ।

4. **ਨਿੱਜੀਕਰਨ**:
   - ਵਰਤੋਂਕਾਰ ਦੇ ਇਤਿਹਾਸ, ਪਸੰਦਾਂ ਅਤੇ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ ’ਤੇ ਖੋਜ ਨਤੀਜਿਆਂ ਨੂੰ ਨਿੱਜੀਕ੍ਰਿਤ ਕਰਨ ਨਾਲ ਪ੍ਰਾਪਤ ਜਾਣਕਾਰੀ ਦੀ ਪ੍ਰਸੰਗਿਕਤਾ ਵਧਦੀ ਹੈ।

#### ਵਿਹਾਰਕ ਉਦਾਹਰਨ: ਟ੍ਰੈਵਲ ਏਜੰਟ ਵਿੱਚ ਇਰਾਦੇ ਅਨੁਸਾਰ ਖੋਜ

ਆਓ, ਟ੍ਰੈਵਲ ਏਜੰਟ ਦੀ ਉਦਾਹਰਨ ਰਾਹੀਂ ਵੇਖੀਏ ਕਿ ਇਰਾਦੇ ਅਨੁਸਾਰ ਖੋਜ ਕਿਵੇਂ ਲਾਗੂ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ।

1. **ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਇਕੱਠੀਆਂ ਕਰਨਾ**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **ਉਪਭੋਗਤਾ ਦੇ ਇਰਾਦੇ ਨੂੰ ਸਮਝਣਾ**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **ਸੰਦਰਭ ਬਾਰੇ ਜਾਗਰੂਕਤਾ**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **ਨਤੀਜਿਆਂ ਦੀ ਖੋਜ ਕਰਨਾ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਵਿਅਕਤੀਗਤ ਬਣਾਉਣਾ**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **ਉਦਾਹਰਨ ਵਜੋਂ ਵਰਤੋਂ**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. ਇੱਕ ਟੂਲ ਵਜੋਂ ਕੋਡ ਤਿਆਰ ਕਰਨਾ

ਕੋਡ ਤਿਆਰ ਕਰਨ ਵਾਲੇ ਏਜੰਟ AI ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੋਡ ਲਿਖਦੇ ਅਤੇ ਚਲਾਉਂਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਗੁੰਝਲਦਾਰ ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਹੁੰਦੀਆਂ ਹਨ ਅਤੇ ਕੰਮ ਸਵੈਚਾਲਿਤ ਹੁੰਦੇ ਹਨ।

### ਕੋਡ ਤਿਆਰ ਕਰਨ ਵਾਲੇ ਏਜੰਟ

ਕੋਡ ਤਿਆਰ ਕਰਨ ਵਾਲੇ ਏਜੰਟ ਕੋਡ ਲਿਖਣ ਅਤੇ ਚਲਾਉਣ ਲਈ ਜਨਰੇਟਿਵ AI ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ। ਇਹ ਏਜੰਟ ਵੱਖ-ਵੱਖ ਪ੍ਰੋਗਰਾਮਿੰਗ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਕੋਡ ਤਿਆਰ ਕਰਕੇ ਅਤੇ ਚਲਾ ਕੇ ਗੁੰਝਲਦਾਰ ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਕਰ ਸਕਦੇ ਹਨ, ਕੰਮ ਸਵੈਚਾਲਿਤ ਕਰ ਸਕਦੇ ਹਨ ਅਤੇ ਲਾਭਦਾਇਕ ਜਾਣਕਾਰੀ ਦੇ ਸਕਦੇ ਹਨ।

#### ਵਿਹਾਰਕ ਵਰਤੋਂਆਂ

1. **ਸਵੈਚਾਲਿਤ ਕੋਡ ਤਿਆਰ ਕਰਨਾ**: ਖਾਸ ਕੰਮਾਂ ਲਈ ਕੋਡ ਸਨਿੱਪਟ ਤਿਆਰ ਕਰੋ, ਜਿਵੇਂ ਕਿ ਡੇਟਾ ਵਿਸ਼ਲੇਸ਼ਣ, ਵੈੱਬ ਸਕ੍ਰੇਪਿੰਗ ਜਾਂ ਮਸ਼ੀਨ ਲਰਨਿੰਗ।
2. **RAG ਵਜੋਂ SQL**: ਡੇਟਾਬੇਸਾਂ ਤੋਂ ਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਉਸ ਵਿੱਚ ਤਬਦੀਲੀ ਕਰਨ ਲਈ SQL ਕਵੈਰੀਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।
3. **ਸਮੱਸਿਆ ਹੱਲ ਕਰਨਾ**: ਖਾਸ ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਕਰਨ ਲਈ ਕੋਡ ਬਣਾਓ ਅਤੇ ਚਲਾਓ, ਜਿਵੇਂ ਕਿ ਐਲਗੋਰਿਦਮ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਉਣਾ ਜਾਂ ਡੇਟਾ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਨਾ।

#### ਉਦਾਹਰਨ: ਡੇਟਾ ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ ਕੋਡ ਤਿਆਰ ਕਰਨ ਵਾਲਾ ਏਜੰਟ

ਕਲਪਨਾ ਕਰੋ ਕਿ ਤੁਸੀਂ ਕੋਡ ਤਿਆਰ ਕਰਨ ਵਾਲਾ ਇੱਕ ਏਜੰਟ ਬਣਾ ਰਹੇ ਹੋ। ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰ ਸਕਦਾ ਹੈ:

1. **ਕੰਮ**: ਰੁਝਾਨਾਂ ਅਤੇ ਪੈਟਰਨਾਂ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਇੱਕ ਡੇਟਾਸੈੱਟ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।
2. **ਕਦਮ**:
   - ਡੇਟਾਸੈੱਟ ਨੂੰ ਡੇਟਾ ਵਿਸ਼ਲੇਸ਼ਣ ਟੂਲ ਵਿੱਚ ਲੋਡ ਕਰੋ।
   - ਡੇਟਾ ਨੂੰ ਫਿਲਟਰ ਕਰਨ ਅਤੇ ਇਕੱਠਾ ਕਰਨ ਲਈ SQL ਕਵੈਰੀਆਂ ਤਿਆਰ ਕਰੋ।
   - ਕਵੈਰੀਆਂ ਚਲਾਓ ਅਤੇ ਨਤੀਜੇ ਪ੍ਰਾਪਤ ਕਰੋ।
   - ਵਿਜ਼ੂਅਲਾਈਜ਼ੇਸ਼ਨ ਅਤੇ ਜਾਣਕਾਰੀ ਤਿਆਰ ਕਰਨ ਲਈ ਨਤੀਜਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।
3. **ਲੋੜੀਂਦੇ ਸਰੋਤ**: ਡੇਟਾਸੈੱਟ, ਡੇਟਾ ਵਿਸ਼ਲੇਸ਼ਣ ਟੂਲਾਂ ਅਤੇ SQL ਸਮਰੱਥਾਵਾਂ ਤੱਕ ਪਹੁੰਚ।
4. **ਤਜਰਬਾ**: ਭਵਿੱਖ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣਾਂ ਦੀ ਸ਼ੁੱਧਤਾ ਅਤੇ ਪ੍ਰਸੰਗਿਕਤਾ ਬਿਹਤਰ ਕਰਨ ਲਈ ਪਿਛਲੇ ਵਿਸ਼ਲੇਸ਼ਣਾਂ ਦੇ ਨਤੀਜਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।

### ਉਦਾਹਰਨ: ਟ੍ਰੈਵਲ ਏਜੰਟ ਲਈ ਕੋਡ ਤਿਆਰ ਕਰਨ ਵਾਲਾ ਏਜੰਟ

ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ, ਅਸੀਂ ਟ੍ਰੈਵਲ ਏਜੰਟ ਨਾਮ ਦਾ ਇੱਕ ਕੋਡ ਤਿਆਰ ਕਰਨ ਵਾਲਾ ਏਜੰਟ ਬਣਾਵਾਂਗੇ, ਜੋ ਕੋਡ ਤਿਆਰ ਕਰਕੇ ਅਤੇ ਚਲਾ ਕੇ ਉਪਭੋਗਤਾਵਾਂ ਨੂੰ ਆਪਣੀ ਯਾਤਰਾ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰੇਗਾ। ਇਹ ਏਜੰਟ ਜਨਰੇਟਿਵ AI ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਯਾਤਰਾ ਦੇ ਵਿਕਲਪ ਲੱਭਣ, ਨਤੀਜਿਆਂ ਨੂੰ ਫਿਲਟਰ ਕਰਨ ਅਤੇ ਯਾਤਰਾ-ਸੂਚੀ ਤਿਆਰ ਕਰਨ ਵਰਗੇ ਕੰਮ ਕਰ ਸਕਦਾ ਹੈ।

#### ਕੋਡ ਤਿਆਰ ਕਰਨ ਵਾਲੇ ਏਜੰਟ ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ

1. **ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਇਕੱਠੀਆਂ ਕਰਨਾ**: ਮੰਜ਼ਿਲ, ਯਾਤਰਾ ਦੀਆਂ ਤਾਰੀਖਾਂ, ਬਜਟ ਅਤੇ ਦਿਲਚਸਪੀਆਂ ਵਰਗੀ ਉਪਭੋਗਤਾ ਵੱਲੋਂ ਦਿੱਤੀ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਦਾ ਹੈ।
2. **ਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਕੋਡ ਤਿਆਰ ਕਰਨਾ**: ਉਡਾਣਾਂ, ਹੋਟਲਾਂ ਅਤੇ ਸੈਲਾਨੀ ਆਕਰਸ਼ਣਾਂ ਬਾਰੇ ਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਕੋਡ ਸਨਿੱਪਟ ਤਿਆਰ ਕਰਦਾ ਹੈ।
3. **ਤਿਆਰ ਕੀਤਾ ਕੋਡ ਚਲਾਉਣਾ**: ਅਸਲ-ਸਮੇਂ ਦੀ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਤਿਆਰ ਕੀਤਾ ਕੋਡ ਚਲਾਉਂਦਾ ਹੈ।
4. **ਯਾਤਰਾ-ਸੂਚੀ ਤਿਆਰ ਕਰਨਾ**: ਪ੍ਰਾਪਤ ਕੀਤੇ ਡੇਟਾ ਨੂੰ ਵਿਅਕਤੀਗਤ ਯਾਤਰਾ ਯੋਜਨਾ ਵਿੱਚ ਜੋੜਦਾ ਹੈ।
5. **ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਬਦੀਲੀ ਕਰਨਾ**: ਉਪਭੋਗਤਾ ਤੋਂ ਫੀਡਬੈਕ ਲੈਂਦਾ ਹੈ ਅਤੇ ਨਤੀਜਿਆਂ ਨੂੰ ਸੁਧਾਰਨ ਲਈ ਲੋੜ ਪੈਣ 'ਤੇ ਕੋਡ ਮੁੜ ਤਿਆਰ ਕਰਦਾ ਹੈ।

#### ਕਦਮ-ਦਰ-ਕਦਮ ਲਾਗੂ ਕਰਨਾ

1. **ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਇਕੱਠੀਆਂ ਕਰਨਾ**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **ਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਕੋਡ ਤਿਆਰ ਕਰਨਾ**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **ਤਿਆਰ ਕੀਤਾ ਕੋਡ ਚਲਾਉਣਾ**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **ਯਾਤਰਾ-ਸੂਚੀ ਤਿਆਰ ਕਰਨਾ**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਬਦੀਲੀ ਕਰਨਾ**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### ਵਾਤਾਵਰਣ ਦੀ ਜਾਣਕਾਰੀ ਅਤੇ ਤਰਕ-ਵਿਚਾਰ ਦੀ ਵਰਤੋਂ

ਸਾਰਣੀ ਦੇ ਸਕੀਮਾ ਦੇ ਆਧਾਰ 'ਤੇ ਵਾਤਾਵਰਣ ਦੀ ਜਾਣਕਾਰੀ ਅਤੇ ਤਰਕ-ਵਿਚਾਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਵੈਰੀ ਤਿਆਰ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ।

ਇਹ ਕਰਨ ਦੀ ਇੱਕ ਉਦਾਹਰਨ ਇੱਥੇ ਦਿੱਤੀ ਗਈ ਹੈ:

1. **ਸਕੀਮਾ ਨੂੰ ਸਮਝਣਾ**: ਸਿਸਟਮ ਸਾਰਣੀ ਦੇ ਸਕੀਮਾ ਨੂੰ ਸਮਝੇਗਾ ਅਤੇ ਕਵੈਰੀ ਤਿਆਰ ਕਰਦੇ ਸਮੇਂ ਇਸ ਜਾਣਕਾਰੀ ਨੂੰ ਆਧਾਰ ਵਜੋਂ ਵਰਤੇਗਾ।
2. **ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਬਦੀਲੀ ਕਰਨਾ**: ਸਿਸਟਮ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਵਿੱਚ ਤਬਦੀਲੀ ਕਰੇਗਾ ਅਤੇ ਤਰਕ ਕਰੇਗਾ ਕਿ ਸਕੀਮਾ ਦੇ ਕਿਹੜੇ ਖੇਤਰ ਅੱਪਡੇਟ ਕਰਨ ਦੀ ਲੋੜ ਹੈ।
3. **ਕਵੈਰੀਆਂ ਤਿਆਰ ਕਰਨਾ ਅਤੇ ਚਲਾਉਣਾ**: ਨਵੀਆਂ ਤਰਜੀਹਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਉਡਾਣਾਂ ਅਤੇ ਹੋਟਲਾਂ ਦਾ ਅੱਪਡੇਟ ਕੀਤਾ ਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਸਿਸਟਮ ਕਵੈਰੀਆਂ ਤਿਆਰ ਕਰੇਗਾ ਅਤੇ ਚਲਾਏਗਾ।

ਇੱਥੇ Python ਕੋਡ ਦੀ ਇੱਕ ਅੱਪਡੇਟ ਕੀਤੀ ਉਦਾਹਰਨ ਹੈ, ਜਿਸ ਵਿੱਚ ਇਹ ਸੰਕਲਪ ਸ਼ਾਮਲ ਹਨ:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### ਵਿਆਖਿਆ - ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਬੁਕਿੰਗ

1. **ਸਕੀਮਾ ਬਾਰੇ ਜਾਣਕਾਰੀ**: ਇਹ `schema` ਸ਼ਬਦਕੋਸ਼ ਦੱਸਦਾ ਹੈ ਕਿ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਰਜੀਹਾਂ ਵਿੱਚ ਕਿਵੇਂ ਤਬਦੀਲੀ ਕਰਨੀ ਹੈ। ਇਸ ਵਿੱਚ `favorites` ਅਤੇ `avoid`ਵਰਗੇ ਖੇਤਰ ਹਨ, ਜਿਨ੍ਹਾਂ ਨਾਲ ਸੰਬੰਧਿਤ ਤਬਦੀਲੀਆਂ ਦਿੱਤੀਆਂ ਗਈਆਂ ਹਨ।
2. **ਤਰਜੀਹਾਂ ਵਿੱਚ ਤਬਦੀਲੀ (`adjust_based_on_feedback` ਵਿਧੀ)**: ਇਹ ਵਿਧੀ ਉਪਭੋਗਤਾ ਦੇ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਰਜੀਹਾਂ ਵਿੱਚ ਤਬਦੀਲੀ ਕਰਦੀ ਹੈ।
3. **ਵਾਤਾਵਰਣ-ਆਧਾਰਿਤ ਤਬਦੀਲੀਆਂ (`adjust_based_on_environment` ਵਿਧੀ)**: ਇਹ ਵਿਧੀ ਸਕੀਮਾ ਅਤੇ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਤਬਦੀਲੀਆਂ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰਦੀ ਹੈ।
4. **ਕਵੈਰੀਆਂ ਤਿਆਰ ਕਰਨਾ ਅਤੇ ਚਲਾਉਣਾ**: ਸਿਸਟਮ ਤਬਦੀਲ ਕੀਤੀਆਂ ਤਰਜੀਹਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਉਡਾਣਾਂ ਅਤੇ ਹੋਟਲਾਂ ਦਾ ਅੱਪਡੇਟ ਕੀਤਾ ਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਕੋਡ ਤਿਆਰ ਕਰਦਾ ਹੈ ਅਤੇ ਇਹਨਾਂ ਕਵੈਰੀਆਂ ਨੂੰ ਚਲਾਉਣ ਦੀ ਨਕਲ ਕਰਦਾ ਹੈ।
5. **ਯਾਤਰਾ-ਸੂਚੀ ਤਿਆਰ ਕਰਨਾ**: ਸਿਸਟਮ ਨਵੀਂ ਉਡਾਣ, ਹੋਟਲ ਅਤੇ ਸੈਲਾਨੀ ਆਕਰਸ਼ਣਾਂ ਦੇ ਡੇਟਾ ਦੇ ਆਧਾਰ 'ਤੇ ਅੱਪਡੇਟ ਕੀਤੀ ਯਾਤਰਾ-ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ।

ਸਿਸਟਮ ਨੂੰ ਵਾਤਾਵਰਣ ਬਾਰੇ ਜਾਗਰੂਕ ਬਣਾ ਕੇ ਅਤੇ ਸਕੀਮਾ ਦੇ ਆਧਾਰ 'ਤੇ ਤਰਕ ਕਰਵਾ ਕੇ, ਇਹ ਹੋਰ ਸਟੀਕ ਅਤੇ ਪ੍ਰਸੰਗਿਕ ਕਵੈਰੀਆਂ ਤਿਆਰ ਕਰ ਸਕਦਾ ਹੈ। ਇਸ ਨਾਲ ਯਾਤਰਾ ਲਈ ਬਿਹਤਰ ਸਿਫ਼ਾਰਸ਼ਾਂ ਅਤੇ ਉਪਭੋਗਤਾ ਦਾ ਹੋਰ ਵਿਅਕਤੀਗਤ ਅਨੁਭਵ ਮਿਲਦਾ ਹੈ।

### ਪ੍ਰਾਪਤੀ-ਵਧਾਈ ਜਨਰੇਸ਼ਨ ਲਈ SQL ਦੀ ਵਰਤੋਂ (RAG) ਤਕਨੀਕ

SQL (ਸੰਰਚਿਤ ਕਵੈਰੀ ਭਾਸ਼ਾ) ਡੇਟਾਬੇਸਾਂ ਨਾਲ ਸੰਪਰਕ ਕਰਨ ਲਈ ਇੱਕ ਸ਼ਕਤੀਸ਼ਾਲੀ ਟੂਲ ਹੈ। ਜਦੋਂ ਇਸਨੂੰ ਪ੍ਰਾਪਤੀ-ਵਧਾਈ ਜਨਰੇਸ਼ਨ (RAG) ਪਹੁੰਚ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਤਾਂ SQL ਡੇਟਾਬੇਸਾਂ ਤੋਂ ਸੰਬੰਧਿਤ ਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰਕੇ AI ਏਜੰਟਾਂ ਦੇ ਜਵਾਬਾਂ ਜਾਂ ਕਾਰਵਾਈਆਂ ਨੂੰ ਜਾਣਕਾਰੀ ਦੇ ਸਕਦਾ ਹੈ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਤਿਆਰ ਕਰ ਸਕਦਾ ਹੈ। ਆਓ ਵੇਖੀਏ ਕਿ ਟ੍ਰੈਵਲ ਏਜੰਟ ਦੇ ਸੰਦਰਭ ਵਿੱਚ SQL ਨੂੰ RAG ਤਕਨੀਕ ਵਜੋਂ ਕਿਵੇਂ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ।

#### ਮੁੱਖ ਸੰਕਲਪ

1. **ਡੇਟਾਬੇਸ ਨਾਲ ਸੰਪਰਕ**:
   - SQL ਦੀ ਵਰਤੋਂ ਡੇਟਾਬੇਸਾਂ ਨੂੰ ਕਵੈਰੀ ਕਰਨ, ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਅਤੇ ਡੇਟਾ ਵਿੱਚ ਤਬਦੀਲੀ ਕਰਨ ਲਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।
   - ਉਦਾਹਰਨ: ਯਾਤਰਾ ਡੇਟਾਬੇਸ ਤੋਂ ਉਡਾਣਾਂ ਦੇ ਵੇਰਵੇ, ਹੋਟਲਾਂ ਦੀ ਜਾਣਕਾਰੀ ਅਤੇ ਸੈਲਾਨੀ ਆਕਰਸ਼ਣ ਪ੍ਰਾਪਤ ਕਰਨਾ।

2. **RAG ਨਾਲ ਏਕੀਕਰਨ**:
   - SQL ਕਵੈਰੀਆਂ ਉਪਭੋਗਤਾ ਦੇ ਇਨਪੁੱਟ ਅਤੇ ਤਰਜੀਹਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਤਿਆਰ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।
   - ਪ੍ਰਾਪਤ ਕੀਤੇ ਡੇਟਾ ਦੀ ਵਰਤੋਂ ਫਿਰ ਵਿਅਕਤੀਗਤ ਸਿਫ਼ਾਰਸ਼ਾਂ ਜਾਂ ਕਾਰਵਾਈਆਂ ਤਿਆਰ ਕਰਨ ਲਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

3. **ਗਤੀਸ਼ੀਲ ਕਵੈਰੀ ਤਿਆਰ ਕਰਨਾ**:
   - AI ਏਜੰਟ ਸੰਦਰਭ ਅਤੇ ਉਪਭੋਗਤਾ ਦੀਆਂ ਲੋੜਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਗਤੀਸ਼ੀਲ SQL ਕਵੈਰੀਆਂ ਤਿਆਰ ਕਰਦਾ ਹੈ।
   - ਉਦਾਹਰਨ: ਬਜਟ, ਤਾਰੀਖਾਂ ਅਤੇ ਦਿਲਚਸਪੀਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਨਤੀਜੇ ਫਿਲਟਰ ਕਰਨ ਲਈ SQL ਕਵੈਰੀਆਂ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰਨਾ।

#### ਵਰਤੋਂਆਂ

- **ਸਵੈਚਾਲਿਤ ਕੋਡ ਤਿਆਰ ਕਰਨਾ**: ਖਾਸ ਕੰਮਾਂ ਲਈ ਕੋਡ ਸਨਿੱਪਟ ਤਿਆਰ ਕਰੋ।
- **RAG ਵਜੋਂ SQL**: ਡੇਟਾ ਵਿੱਚ ਤਬਦੀਲੀ ਕਰਨ ਲਈ SQL ਕਵੈਰੀਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।
- **ਸਮੱਸਿਆ ਹੱਲ ਕਰਨਾ**: ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਕਰਨ ਲਈ ਕੋਡ ਬਣਾਓ ਅਤੇ ਚਲਾਓ।

**ਉਦਾਹਰਨ**:
ਇੱਕ ਡੇਟਾ ਵਿਸ਼ਲੇਸ਼ਣ ਏਜੰਟ:

1. **ਕੰਮ**: ਰੁਝਾਨ ਲੱਭਣ ਲਈ ਇੱਕ ਡੇਟਾਸੈੱਟ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।
2. **ਕਦਮ**:
   - ਡੇਟਾਸੈੱਟ ਲੋਡ ਕਰੋ।
   - ਡੇਟਾ ਫਿਲਟਰ ਕਰਨ ਲਈ SQL ਕਵੈਰੀਆਂ ਤਿਆਰ ਕਰੋ।
   - ਕਵੈਰੀਆਂ ਚਲਾਓ ਅਤੇ ਨਤੀਜੇ ਪ੍ਰਾਪਤ ਕਰੋ।
   - ਵਿਜ਼ੂਅਲਾਈਜ਼ੇਸ਼ਨ ਅਤੇ ਜਾਣਕਾਰੀ ਤਿਆਰ ਕਰੋ।
3. **ਸਰੋਤ**: ਡੇਟਾਸੈੱਟ ਤੱਕ ਪਹੁੰਚ, SQL ਸਮਰੱਥਾਵਾਂ।
4. **ਤਜਰਬਾ**: ਭਵਿੱਖ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣਾਂ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਪਿਛਲੇ ਨਤੀਜਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।

#### ਵਿਹਾਰਕ ਉਦਾਹਰਨ: ਟ੍ਰੈਵਲ ਏਜੰਟ ਵਿੱਚ SQL ਦੀ ਵਰਤੋਂ

1. **ਉਪਭੋਗਤਾ ਦੀਆਂ ਤਰਜੀਹਾਂ ਇਕੱਠੀਆਂ ਕਰਨਾ**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL ਕਵੈਰੀਆਂ ਤਿਆਰ ਕਰਨਾ**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL ਕਵੈਰੀਆਂ ਚਲਾਉਣਾ**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **ਸਿਫ਼ਾਰਸ਼ਾਂ ਤਿਆਰ ਕਰਨਾ**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### SQL ਕਵੈਰੀਆਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ

1. **ਉਡਾਣ ਲਈ ਕਵੈਰੀ**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **ਹੋਟਲ ਲਈ ਕਵੈਰੀ**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **ਸੈਲਾਨੀ ਆਕਰਸ਼ਣ ਲਈ ਕਵੈਰੀ**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

ਪ੍ਰਾਪਤੀ-ਵਧਾਈ ਜਨਰੇਸ਼ਨ (RAG) ਤਕਨੀਕ ਦੇ ਹਿੱਸੇ ਵਜੋਂ SQL ਦੀ ਵਰਤੋਂ ਕਰਕੇ, ਟ੍ਰੈਵਲ ਏਜੰਟ ਵਰਗੇ AI ਏਜੰਟ ਸਹੀ ਅਤੇ ਵਿਅਕਤੀਗਤ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦੇਣ ਲਈ ਸੰਬੰਧਿਤ ਡੇਟਾ ਗਤੀਸ਼ੀਲ ਤਰੀਕੇ ਨਾਲ ਪ੍ਰਾਪਤ ਅਤੇ ਵਰਤ ਸਕਦੇ ਹਨ।

### ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਦੀ ਉਦਾਹਰਨ

ਇਸ ਲਈ, ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਨੂੰ ਲਾਗੂ ਕਰਕੇ ਵਿਖਾਉਣ ਲਈ, ਆਓ ਇੱਕ ਸਧਾਰਨ ਏਜੰਟ ਬਣਾਈਏ ਜੋ ਸਮੱਸਿਆ ਹੱਲ ਕਰਦੇ ਸਮੇਂ *ਆਪਣੀ ਫ਼ੈਸਲਾ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ 'ਤੇ ਵਿਚਾਰ ਕਰਦਾ ਹੈ* । ਇਸ ਉਦਾਹਰਨ ਲਈ, ਅਸੀਂ ਇੱਕ ਅਜਿਹਾ ਸਿਸਟਮ ਬਣਾਵਾਂਗੇ ਜਿਸ ਵਿੱਚ ਏਜੰਟ ਹੋਟਲ ਦੀ ਚੋਣ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ, ਪਰ ਫਿਰ ਆਪਣੇ ਤਰਕ ਦਾ ਮੁਲਾਂਕਣ ਕਰਦਾ ਹੈ ਅਤੇ ਗਲਤੀਆਂ ਜਾਂ ਘੱਟ-ਅਨੁਕੂਲ ਚੋਣਾਂ ਹੋਣ 'ਤੇ ਆਪਣੀ ਰਣਨੀਤੀ ਬਦਲਦਾ ਹੈ।

ਅਸੀਂ ਇਸਦੀ ਨਕਲ ਇੱਕ ਸਧਾਰਨ ਉਦਾਹਰਨ ਰਾਹੀਂ ਕਰਾਂਗੇ, ਜਿਸ ਵਿੱਚ ਏਜੰਟ ਕੀਮਤ ਅਤੇ ਗੁਣਵੱਤਾ ਦੇ ਮਿਲੇ-ਜੁਲੇ ਆਧਾਰ 'ਤੇ ਹੋਟਲ ਚੁਣਦਾ ਹੈ, ਪਰ ਆਪਣੇ ਫ਼ੈਸਲਿਆਂ 'ਤੇ "ਵਿਚਾਰ" ਕਰਕੇ ਉਸ ਮੁਤਾਬਕ ਤਬਦੀਲੀ ਕਰਦਾ ਹੈ।

#### ਇਹ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਨੂੰ ਕਿਵੇਂ ਦਰਸਾਉਂਦਾ ਹੈ:

1. **ਸ਼ੁਰੂਆਤੀ ਫ਼ੈਸਲਾ**: ਏਜੰਟ ਗੁਣਵੱਤਾ 'ਤੇ ਪੈਣ ਵਾਲੇ ਅਸਰ ਨੂੰ ਸਮਝੇ ਬਿਨਾਂ ਸਭ ਤੋਂ ਸਸਤਾ ਹੋਟਲ ਚੁਣੇਗਾ।
2. **ਵਿਚਾਰ ਅਤੇ ਮੁਲਾਂਕਣ**: ਸ਼ੁਰੂਆਤੀ ਚੋਣ ਤੋਂ ਬਾਅਦ, ਏਜੰਟ ਉਪਭੋਗਤਾ ਦੇ ਫੀਡਬੈਕ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਜਾਂਚੇਗਾ ਕਿ ਹੋਟਲ ਦੀ ਚੋਣ "ਮਾੜੀ" ਤਾਂ ਨਹੀਂ। ਜੇ ਉਸਨੂੰ ਪਤਾ ਲੱਗਦਾ ਹੈ ਕਿ ਹੋਟਲ ਦੀ ਗੁਣਵੱਤਾ ਬਹੁਤ ਘੱਟ ਸੀ, ਤਾਂ ਉਹ ਆਪਣੇ ਤਰਕ 'ਤੇ ਮੁੜ ਵਿਚਾਰ ਕਰਦਾ ਹੈ।
3. **ਰਣਨੀਤੀ ਵਿੱਚ ਤਬਦੀਲੀ**: ਏਜੰਟ ਆਪਣੇ ਵਿਚਾਰ ਦੇ ਆਧਾਰ 'ਤੇ ਰਣਨੀਤੀ ਬਦਲਦਾ ਹੈ ਅਤੇ "ਸਭ ਤੋਂ ਸਸਤਾ" ਚੁਣਨ ਦੀ ਥਾਂhighest_quality" ਨੂੰ ਚੁਣਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਅਗਲੀਆਂ ਦੁਹਰਾਈਆਂ ਵਿੱਚ ਉਸਦੀ ਫ਼ੈਸਲਾ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਬਿਹਤਰ ਹੁੰਦੀ ਹੈ।

ਇੱਥੇ ਇੱਕ ਉਦਾਹਰਨ ਹੈ:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### ਏਜੰਟਾਂ ਦੀਆਂ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਸਮਰੱਥਾਵਾਂ

ਇੱਥੇ ਮੁੱਖ ਗੱਲ ਏਜੰਟ ਦੀ ਇਹ ਯੋਗਤਾ ਹੈ ਕਿ ਉਹ:
- ਆਪਣੀਆਂ ਪਿਛਲੀਆਂ ਚੋਣਾਂ ਅਤੇ ਫ਼ੈਸਲਾ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਦਾ ਮੁਲਾਂਕਣ ਕਰੇ।
- ਉਸ ਵਿਚਾਰ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੀ ਰਣਨੀਤੀ ਬਦਲੇ, ਅਰਥਾਤ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਨੂੰ ਅਮਲ ਵਿੱਚ ਲਿਆਵੇ।

ਇਹ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਦਾ ਇੱਕ ਸਧਾਰਨ ਰੂਪ ਹੈ, ਜਿਸ ਵਿੱਚ ਸਿਸਟਮ ਅੰਦਰੂਨੀ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ ਆਪਣੀ ਤਰਕ-ਪ੍ਰਕਿਰਿਆ ਬਦਲ ਸਕਦਾ ਹੈ।

### ਨਤੀਜਾ

ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਇੱਕ ਸ਼ਕਤੀਸ਼ਾਲੀ ਟੂਲ ਹੈ, ਜੋ AI ਏਜੰਟਾਂ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਕਾਫ਼ੀ ਵਧਾ ਸਕਦਾ ਹੈ। ਮੈਟਾਕੋਗਨੀਟਿਵ ਪ੍ਰਕਿਰਿਆਵਾਂ ਸ਼ਾਮਲ ਕਰਕੇ, ਤੁਸੀਂ ਹੋਰ ਬੁੱਧੀਮਾਨ, ਅਨੁਕੂਲਨਸ਼ੀਲ ਅਤੇ ਕੁਸ਼ਲ ਏਜੰਟ ਬਣਾ ਸਕਦੇ ਹੋ। AI ਏਜੰਟਾਂ ਵਿੱਚ ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਦੀ ਦਿਲਚਸਪ ਦੁਨੀਆ ਬਾਰੇ ਹੋਰ ਜਾਣਨ ਲਈ ਵਾਧੂ ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ।

### ਮੈਟਾਕੋਗਨੀਸ਼ਨ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਸ਼ਾਮਲ ਹੋਵੋ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਹੋਰ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨੂੰ ਮਿਲਣ, ਆਫ਼ਿਸ ਆਵਰਜ਼ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਅਤੇ AI ਏਜੰਟਾਂ ਬਾਰੇ ਆਪਣੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਲੈਣ ਲਈ।

## ਪਿਛਲਾ ਪਾਠ

[ਮਲਟੀ-ਏਜੰਟ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ](../08-multi-agent/README.md)

## ਅਗਲਾ ਪਾਠ

[ਉਤਪਾਦਨ ਵਿੱਚ AI ਏਜੰਟ](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->